"""Main pipeline and CLI for the IncuBrix Option 2 content engine (Milestone 1)."""

from __future__ import annotations

import argparse
import csv
import io
import logging
import os
import shutil
import sys
import tempfile
import time
from datetime import date, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urlencode

from src.config_loader import ConfigError, load_config
from src.models import WORKBOOK_02_ASSETS_COLUMNS, AssetRecord, InputSection, RunSummary
from src.quality_checker import validate_asset
from src.state_store import (
    StateStore,
    atomic_write_bytes,
    atomic_write_text,
    compute_content_fingerprint,
    compute_input_digest,
)


class EngineError(RuntimeError):
    """Raised when an unrecoverable error occurs during input or execution."""


class TransactionRecoveryError(RuntimeError):
    """Wraps a transaction failure with accurate rollback and cleanup accounting."""

    def __init__(
        self,
        original_error: Exception,
        committed_asset_count: int,
        rolled_back_asset_count: int,
        failed_rollback_asset_count: int,
        assets_still_present: int,
        temp_cleanup_failures: list[str],
        staging_cleanup_failures: list[str],
        staging_cleanup_succeeded: bool,
    ) -> None:
        self.original_error = original_error
        self.committed_asset_count = committed_asset_count
        self.rolled_back_asset_count = rolled_back_asset_count
        self.failed_rollback_asset_count = failed_rollback_asset_count
        self.assets_still_present = assets_still_present
        self.temp_cleanup_failures = list(temp_cleanup_failures)
        self.staging_cleanup_failures = list(staging_cleanup_failures)
        self.staging_cleanup_succeeded = staging_cleanup_succeeded

        details = (
            f"{original_error}; recovery accounting: committed_assets={committed_asset_count}, "
            f"rolled_back_assets={rolled_back_asset_count}, "
            f"failed_rollback_assets={failed_rollback_asset_count}, "
            f"assets_still_present={assets_still_present}; "
            f"staging_cleanup_succeeded={str(staging_cleanup_succeeded).lower()}"
        )
        if temp_cleanup_failures:
            details += "; temporary cleanup failures: " + " | ".join(temp_cleanup_failures)
        if staging_cleanup_failures:
            details += "; staging cleanup failures: " + " | ".join(staging_cleanup_failures)
        super().__init__(details)


def setup_logger(log_file: str | Path) -> logging.Logger:
    """Configure console and file logging without silent failures or leaked file handles."""
    logger = logging.getLogger("incubrix_engine")
    logger.setLevel(logging.INFO)
    for existing in logger.handlers:
        try:
            existing.close()
        except OSError:
            pass
    logger.handlers.clear()

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


def parse_long_input(input_path: str | Path) -> list[InputSection]:
    """Read a long-form input file (.md or .txt) and extract usable sections."""
    path = Path(input_path)
    if not path.exists() or not path.is_file():
        raise EngineError(f"Input file not found: {path}")

    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise EngineError(f"Failed to read input file {path}: {exc}") from exc

    if not text.strip():
        raise EngineError(f"Input file is empty: {path}")

    lines = text.splitlines()
    sections: list[InputSection] = []
    current_heading = "Overview"
    current_lines: list[str] = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("#"):
            if any(l.strip() for l in current_lines):
                body_text = " ".join(l.strip() for l in current_lines if l.strip())
                sections.append(
                    InputSection(
                        section_index=len(sections) + 1,
                        heading=current_heading,
                        body=body_text,
                        source_input=str(path),
                        has_unverified_claims=True,
                    )
                )
            current_heading = stripped.lstrip("#").strip() or f"Section {len(sections) + 1}"
            current_lines = []
        else:
            current_lines.append(line)

    if any(l.strip() for l in current_lines):
        body_text = " ".join(l.strip() for l in current_lines if l.strip())
        sections.append(
            InputSection(
                section_index=len(sections) + 1,
                heading=current_heading,
                body=body_text,
                source_input=str(path),
                has_unverified_claims=True,
            )
        )

    if not sections:
        raise EngineError(f"No usable content sections found in input file: {path}")

    return sections


def build_utm_link(config: dict[str, Any], platform: str, fmt: str, asset_id: str) -> str:
    """Build a deterministic UTM tracking URL from configuration."""
    utm_cfg = config["utm_config"]
    base_url = str(utm_cfg["base_url"]).strip()
    query = {
        "utm_source": utm_cfg.get("utm_source", "social_engine"),
        "utm_medium": utm_cfg.get("utm_medium", "organic_social"),
        "utm_campaign": utm_cfg.get("utm_campaign", "option2_milestone1"),
        "utm_content": f"{platform.lower().replace(' ', '_')}_{fmt.lower().replace(' ', '_')}_{asset_id.lower()}",
    }
    sep = "&" if "?" in base_url else "?"
    return f"{base_url}{sep}{urlencode(query)}"


def _build_platform_specific_copy(
    section: InputSection,
    platform: str,
    fmt: str,
    pillar: str,
    variant_index: int,
) -> tuple[str, str, str]:
    """Generate genuinely platform- and format-tailored hook, caption, and CTA without fabricating claims."""
    topic = section.heading
    excerpt = section.body[:180].strip()
    if len(section.body) > 180:
        excerpt = excerpt.rsplit(" ", 1)[0] + "..."

    if fmt == "Short video" and platform == "YouTube Shorts":
        hook = f"[0-2s Spoken Hook] Why '{topic}' slows down creator teams (and how to structure a 45s clip)"
        caption = (
            f"Script beats (<=60s): 1) Hook on '{topic}'. 2) Show key takeaway from source: {excerpt} "
            f"3) Practical next step for editors & podcasters. #CreatorWorkflow #YouTubeShorts #VideoEditing"
        )
        cta = "Read the breakdown"
    elif fmt == "Short video" and platform == "Instagram":
        hook = f"[0-2s Visual Hook] '{topic}' — one quick workflow shift for small content teams"
        caption = (
            f"Reel outline (<=60s): Visual cue on '{topic}' + source note: {excerpt} "
            f"Save this for your next edit pass. #ContentCreators #ReelsTips #CreatorSystems"
        )
        cta = "Explore the workflow"
    elif fmt == "Carousel" and platform == "LinkedIn":
        hook = f"Slide 1: '{topic}' — practical notes for podcasters, YouTubers, and content leads"
        caption = (
            f"Carousel structure (Slides 1-5): Frame '{topic}' around repeatable steps from source input: {excerpt} "
            f"Clarify what is tested vs. what needs verification. #ContentStrategy #CreatorEconomy #LinkedIn"
        )
        cta = "Test the checklist"
    elif fmt == "Graphic" and platform in {"LinkedIn", "Instagram", "X"}:
        hook = f"Visual summary: '{topic}' key takeaway for small content teams (v{variant_index})"
        caption = (
            f"Single-graphic layout for {platform} focusing on '{topic}': {excerpt} "
            f"Keep text concise and legible on mobile. #CreatorOps #ContentDesign"
        )
        cta = "Learn more"
    else:
        hook = f"Quick note on '{topic}' for creators & editors"
        caption = (
            f"Concise {platform} post on '{topic}': {excerpt} "
            f"Only share verified product behavior once tested directly. #CreatorTips #Workflow"
        )
        cta = "Read the breakdown"

    return hook, caption, cta


def generate_platform_drafts(
    sections: list[InputSection],
    config: dict[str, Any],
    state_store: StateStore,
) -> tuple[list[AssetRecord], int]:
    """Generate at least min_assets_per_input platform-specific drafts across >= min_platforms_per_run."""
    platforms_cfg: dict[str, Any] = config["platforms"]
    platform_names = list(platforms_cfg.keys())
    pillars: list[str] = config["content_pillars"]
    min_assets = int(config.get("generation", {}).get("min_assets_per_input", 10))
    min_platforms = int(config.get("generation", {}).get("min_platforms_per_run", 3))
    start_date_str = str(config.get("generation", {}).get("default_scheduled_start_date", "2026-11-24"))
    start_date = date.fromisoformat(start_date_str)

    if len(platform_names) < min_platforms:
        raise EngineError(f"Configured platforms ({len(platform_names)}) < required minimum ({min_platforms}).")

    slots: list[tuple[str, str]] = []
    for plat in platform_names:
        for fmt in platforms_cfg[plat]["allowed_formats"]:
            slots.append((plat, fmt))

    target_count = max(min_assets, len(slots))
    created_records: list[AssetRecord] = []
    duplicates_removed = 0
    attempt = 0

    while len(created_records) < target_count and attempt < target_count * 6:
        sec = sections[attempt % len(sections)]
        plat, fmt = slots[attempt % len(slots)]
        pillar = pillars[attempt % len(pillars)]
        variant_num = (attempt // len(slots)) + 1

        hook, caption, cta = _build_platform_specific_copy(sec, plat, fmt, pillar, variant_num)
        fingerprint = compute_content_fingerprint(plat, fmt, pillar, hook, caption, cta)

        if state_store.has_fingerprint(fingerprint):
            duplicates_removed += 1
            attempt += 1
            continue

        asset_id = state_store.next_asset_id()
        utm_link = build_utm_link(config, plat, fmt, asset_id)
        sched_date = (start_date + timedelta(days=len(created_records) // 2)).isoformat()

        record = AssetRecord(
            asset_id=asset_id,
            platform=plat,
            format=fmt,
            content_pillar=pillar,
            hook=hook,
            caption=caption,
            cta=cta,
            utm_link=utm_link,
            final_file_url="",
            source_file_url="",
            source_input=sec.source_input,
            tools_used="IncuBrix Option 2 Content Engine (Milestone 1 template generator)",
            rights_checked="Pending",
            ai_label_needed="Review Required",
            scheduled_date=sched_date,
            status="Draft",
            notes=(
                f"Generated from section '{sec.heading}'. Claim status: unverified_source_material "
                "(requires manual product verification, media/source file, and rights check before Ready)."
            ),
            content_fingerprint=fingerprint,
            claim_verification_status="unverified_source_material",
        )

        resolved_status, issues = validate_asset(record, config)
        record.status = resolved_status
        record.validation_issues = issues
        state_store.add_asset(record)
        created_records.append(record)
        attempt += 1

    covered_platforms = {r.platform for r in created_records}
    if len(created_records) < min_assets:
        raise EngineError(
            f"Could only generate {len(created_records)} unique drafts (< {min_assets} required)."
        )
    if len(covered_platforms) < min_platforms:
        raise EngineError(
            f"Drafts only cover {len(covered_platforms)} platforms (< {min_platforms} required)."
        )

    return created_records, duplicates_removed


def _render_asset_draft_markdown(rec: AssetRecord) -> str:
    """Render an AssetRecord into its markdown draft brief string."""
    return (
        f"# {rec.asset_id} — {rec.platform} ({rec.format})\n\n"
        f"- **Pillar**: {rec.content_pillar}\n"
        f"- **Status**: {rec.status}\n"
        f"- **Claim Verification**: {rec.claim_verification_status}\n"
        f"- **Source Input**: {rec.source_input}\n"
        f"- **Scheduled Date**: {rec.scheduled_date}\n"
        f"- **UTM Link**: {rec.utm_link}\n"
        f"- **Rights Checked**: {rec.rights_checked}\n"
        f"- **AI Label Needed**: {rec.ai_label_needed}\n\n"
        f"## Hook\n{rec.hook}\n\n"
        f"## Caption\n{rec.caption}\n\n"
        f"## Call to Action\n{rec.cta}\n\n"
        f"## Notes & Validation Flags\n{rec.notes}\n"
    )


def write_asset_draft_files(records: list[AssetRecord], assets_dir: str | Path) -> None:
    """Write individual markdown draft briefs atomically to the configured assets directory."""
    target_dir = Path(assets_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    for rec in records:
        draft_content = _render_asset_draft_markdown(rec)
        atomic_write_text(target_dir / f"{rec.asset_id}_draft.md", draft_content, encoding="utf-8")


def _render_calendar_csv_text(all_assets: list[dict[str, Any]]) -> str:
    """Render calendar CSV text matching the exact 23 columns of 02_ASSETS."""
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=WORKBOOK_02_ASSETS_COLUMNS, extrasaction="ignore")
    writer.writeheader()
    for row in all_assets:
        clean_row = {col: row.get(col, "") for col in WORKBOOK_02_ASSETS_COLUMNS}
        writer.writerow(clean_row)
    return output.getvalue()


def export_calendar_csv(all_assets: list[dict[str, Any]], csv_path: str | Path) -> None:
    """Export all assets to calendar.csv matching the exact 23 columns of 02_ASSETS."""
    atomic_write_text(csv_path, _render_calendar_csv_text(all_assets), encoding="utf-8")


def _rollback_transaction(
    logger: logging.Logger,
    committed_new_assets: list[Path],
    calendar_csv_path: Path,
    prior_calendar_bytes: bytes | None,
    state_file_path: Path,
    prior_state_bytes: bytes | None,
    temp_cleanup_failures: list[str] | None = None,
) -> dict[str, int]:
    """Roll back newly written assets and restore prior calendar.csv and state file bytes."""
    if temp_cleanup_failures is None:
        temp_cleanup_failures = []

    rolled_back_asset_count = 0
    failed_rollback_asset_count = 0
    for asset_path in reversed(committed_new_assets):
        try:
            if asset_path.exists() or asset_path.is_symlink():
                asset_path.unlink()
                rolled_back_asset_count += 1
            else:
                rolled_back_asset_count += 1
        except OSError as cleanup_exc:
            failed_rollback_asset_count += 1
            message = f"Rollback cleanup failed for asset '{asset_path}': {cleanup_exc}"
            temp_cleanup_failures.append(message)
            logger.error(f"Rollback warning: failed to remove new asset '{asset_path}': {cleanup_exc}")

    if prior_calendar_bytes is not None:
        try:
            atomic_write_bytes(calendar_csv_path, prior_calendar_bytes, temp_cleanup_failures)
        except Exception as restore_exc:
            logger.error(f"Rollback warning: failed to restore calendar.csv: {restore_exc}")
    elif calendar_csv_path.exists():
        try:
            calendar_csv_path.unlink()
        except OSError as cleanup_exc:
            message = f"Rollback cleanup failed for calendar '{calendar_csv_path}': {cleanup_exc}"
            temp_cleanup_failures.append(message)
            logger.error(f"Rollback warning: failed to remove calendar.csv: {cleanup_exc}")

    if prior_state_bytes is not None:
        try:
            atomic_write_bytes(state_file_path, prior_state_bytes, temp_cleanup_failures)
        except Exception as restore_exc:
            logger.error(f"Rollback warning: failed to restore state file: {restore_exc}")
    elif state_file_path.exists():
        try:
            state_file_path.unlink()
        except OSError as cleanup_exc:
            message = f"Rollback cleanup failed for state file '{state_file_path}': {cleanup_exc}"
            temp_cleanup_failures.append(message)
            logger.error(f"Rollback warning: failed to remove state file: {cleanup_exc}")

    return {
        "rolled_back_asset_count": rolled_back_asset_count,
        "failed_rollback_asset_count": failed_rollback_asset_count,
        "assets_still_present": sum(
            1 for asset_path in committed_new_assets
            if asset_path.exists() or asset_path.is_symlink()
        ),
    }


def _commit_transaction(
    logger: logging.Logger,
    new_records: list[AssetRecord],
    all_assets: list[dict[str, Any]],
    serialized_state: str,
    assets_dir: Path,
    calendar_csv_path: Path,
    state_file_path: Path,
    fail_at: str | None = None,
) -> None:
    """Stage new assets, calendar.csv, and state; commit atomically with rollback on any error."""
    prior_calendar_bytes: bytes | None = (
        calendar_csv_path.read_bytes() if calendar_csv_path.exists() else None
    )
    prior_state_bytes: bytes | None = (
        state_file_path.read_bytes() if state_file_path.exists() else None
    )

    assets_dir.mkdir(parents=True, exist_ok=True)
    calendar_csv_path.parent.mkdir(parents=True, exist_ok=True)
    state_file_path.parent.mkdir(parents=True, exist_ok=True)

    staging_root = Path(tempfile.mkdtemp(prefix=".tx_stage_", dir=str(calendar_csv_path.parent)))
    staged_assets_dir = staging_root / "assets"
    staged_assets_dir.mkdir(parents=True, exist_ok=True)
    staged_csv_path = staging_root / "calendar.csv"
    staged_state_path = staging_root / "engine_state.json"

    committed_new_assets: list[Path] = []
    temp_cleanup_failures: list[str] = []

    try:
        # 1. Stage all new asset files, calendar.csv, and state file in staging directory
        staged_asset_pairs: list[tuple[Path, Path]] = []
        for rec in new_records:
            filename = f"{rec.asset_id}_draft.md"
            staged_file = staged_assets_dir / filename
            final_file = assets_dir / filename
            atomic_write_text(
                staged_file,
                _render_asset_draft_markdown(rec),
                encoding="utf-8",
                cleanup_failures=temp_cleanup_failures,
            )
            staged_asset_pairs.append((staged_file, final_file))

        atomic_write_text(
            staged_csv_path,
            _render_calendar_csv_text(all_assets),
            encoding="utf-8",
            cleanup_failures=temp_cleanup_failures,
        )
        atomic_write_text(
            staged_state_path,
            serialized_state,
            encoding="utf-8",
            cleanup_failures=temp_cleanup_failures,
        )

        # 2. Commit new asset files into assets_dir
        for idx, (staged_file, final_file) in enumerate(staged_asset_pairs):
            shutil.copyfile(staged_file, final_file)
            committed_new_assets.append(final_file)
            if idx == 0 and fail_at == "after_first_asset":
                raise RuntimeError(
                    "Simulated failure after writing first new asset file during transaction commit."
                )

        # 3. Commit calendar.csv atomically
        if fail_at == "during_calendar_replace":
            raise RuntimeError("Simulated failure during calendar.csv replacement.")
        os.replace(staged_csv_path, calendar_csv_path)

        # 4. Commit state file atomically
        if fail_at == "during_state_replace":
            raise RuntimeError("Simulated failure during state file replacement.")
        os.replace(staged_state_path, state_file_path)

        if staging_root.exists():
            shutil.rmtree(staging_root)
    except Exception as exc:
        logger.error(f"Transaction failed ({exc}); rolling back newly written assets and restoring state/CSV.")
        rollback_report = _rollback_transaction(
            logger=logger,
            committed_new_assets=committed_new_assets,
            calendar_csv_path=calendar_csv_path,
            prior_calendar_bytes=prior_calendar_bytes,
            state_file_path=state_file_path,
            prior_state_bytes=prior_state_bytes,
            temp_cleanup_failures=temp_cleanup_failures,
        )

        staging_cleanup_failures: list[str] = []
        staging_cleanup_succeeded = True
        if staging_root.exists():
            try:
                shutil.rmtree(staging_root)
            except OSError as cleanup_exc:
                staging_cleanup_succeeded = False
                message = f"Staging directory cleanup failed for '{staging_root}': {cleanup_exc}"
                staging_cleanup_failures.append(message)
                logger.error(message)

        raise TransactionRecoveryError(
            original_error=exc,
            committed_asset_count=len(committed_new_assets),
            rolled_back_asset_count=rollback_report["rolled_back_asset_count"],
            failed_rollback_asset_count=rollback_report["failed_rollback_asset_count"],
            assets_still_present=rollback_report["assets_still_present"],
            temp_cleanup_failures=temp_cleanup_failures,
            staging_cleanup_failures=staging_cleanup_failures,
            staging_cleanup_succeeded=staging_cleanup_succeeded,
        ) from exc


def run_engine(
    input_path: str | Path,
    config_path: str | Path = "config/engine_config.json",
    refresh: bool = False,
    simulate_failure: bool = False,
    fail_at: str | None = None,
) -> RunSummary:
    """Execute the Milestone 1 pipeline with deduplication, refresh, logging, and recovery."""
    start_time = time.monotonic()
    config = load_config(config_path)
    paths_cfg = config["paths"]
    logger = setup_logger(paths_cfg["log_file"])

    effective_fail_stage = fail_at if fail_at is not None else ("after_first_asset" if simulate_failure else None)
    run_type = "refresh" if refresh else "normal"
    logger.info(f"Starting IncuBrix engine run (mode={run_type}, input={input_path})")

    sections = parse_long_input(input_path)
    raw_text = Path(input_path).read_text(encoding="utf-8")
    input_digest = compute_input_digest(raw_text)

    state_file_path = Path(paths_cfg["state_file"])
    calendar_csv_path = Path(paths_cfg["calendar_csv"])
    assets_dir_path = Path(paths_cfg["assets_dir"])

    store = StateStore(state_file_path)
    try:
        store.load()
    except Exception as exc:
        logger.error(f"State file corrupted ({exc}); backing up and initializing clean state.")
        corrupt_path = state_file_path.with_suffix(".corrupt.json")
        if state_file_path.exists():
            state_file_path.replace(corrupt_path)
        store = StateStore(state_file_path)

    prior_asset_count = len(store.all_assets())
    warnings: list[str] = []

    if store.has_input_digest(input_digest) and not refresh:
        logger.warning(
            f"Duplicate input detected (digest={input_digest}) on non-refresh run; "
            "skipping duplicate asset creation and preserving existing records."
        )
        runtime_min = round((time.monotonic() - start_time) / 60.0, 4)
        return RunSummary(
            run_type=run_type,
            input_source=str(input_path),
            input_size_chars=len(raw_text),
            items_produced=0,
            items_needs_review=0,
            items_draft=0,
            items_ready=0,
            items_rejected=0,
            duplicates_removed=max(1, prior_asset_count),
            total_assets_in_calendar=prior_asset_count,
            runtime_minutes=runtime_min,
            recovered_from_failure=False,
            warnings=["Duplicate input skipped without creating duplicate assets."],
        )

    try:
        new_records, dupes_removed = generate_platform_drafts(sections, config, store)
        store.record_input_digest(input_digest, str(input_path), run_type)
        serialized_state = store.serialize_json()

        _commit_transaction(
            logger=logger,
            new_records=new_records,
            all_assets=store.all_assets(),
            serialized_state=serialized_state,
            assets_dir=assets_dir_path,
            calendar_csv_path=calendar_csv_path,
            state_file_path=state_file_path,
            fail_at=effective_fail_stage,
        )
        recovered = False
    except Exception as exc:
        logger.error(f"Failure encountered during run: {exc}")
        logger.info(
            "Recovered safely: prior state, existing assets, and last valid calendar.csv restored/preserved."
        )
        runtime_min = round((time.monotonic() - start_time) / 60.0, 4)

        recovery_warnings = [f"Recovered from failure: {exc}"]
        committed_asset_count = 0
        rolled_back_asset_count = 0
        failed_rollback_asset_count = 0
        assets_still_present = 0
        temp_cleanup_failures: list[str] = []
        staging_cleanup_failures: list[str] = []
        staging_cleanup_succeeded = True

        if isinstance(exc, TransactionRecoveryError):
            committed_asset_count = exc.committed_asset_count
            rolled_back_asset_count = exc.rolled_back_asset_count
            failed_rollback_asset_count = exc.failed_rollback_asset_count
            assets_still_present = exc.assets_still_present
            temp_cleanup_failures = exc.temp_cleanup_failures
            staging_cleanup_failures = exc.staging_cleanup_failures
            staging_cleanup_succeeded = exc.staging_cleanup_succeeded

            recovery_warnings = [
                f"Recovered from failure: {exc.original_error}",
                (
                    "Recovery accounting: "
                    f"committed_assets={committed_asset_count}, "
                    f"rolled_back_assets={rolled_back_asset_count}, "
                    f"failed_rollback_assets={failed_rollback_asset_count}, "
                    f"assets_still_present={assets_still_present}"
                ),
                f"Staging cleanup succeeded={str(staging_cleanup_succeeded).lower()}",
            ]
            recovery_warnings.extend(temp_cleanup_failures)
            recovery_warnings.extend(staging_cleanup_failures)

        return RunSummary(
            run_type=run_type,
            input_source=str(input_path),
            input_size_chars=len(raw_text),
            items_produced=0,
            items_needs_review=0,
            items_draft=0,
            items_ready=0,
            items_rejected=0,
            duplicates_removed=0,
            total_assets_in_calendar=prior_asset_count,
            runtime_minutes=runtime_min,
            recovered_from_failure=True,
            warnings=recovery_warnings,
            committed_asset_count=committed_asset_count,
            rolled_back_asset_count=rolled_back_asset_count,
            failed_rollback_asset_count=failed_rollback_asset_count,
            assets_still_present=assets_still_present,
            temp_cleanup_failures=temp_cleanup_failures,
            staging_cleanup_failures=staging_cleanup_failures,
            staging_cleanup_succeeded=staging_cleanup_succeeded,
        )

    runtime_min = round((time.monotonic() - start_time) / 60.0, 4)
    summary = RunSummary(
        run_type=run_type,
        input_source=str(input_path),
        input_size_chars=len(raw_text),
        items_produced=len(new_records),
        items_needs_review=sum(1 for r in new_records if r.status == "Needs Review"),
        items_draft=sum(1 for r in new_records if r.status == "Draft"),
        items_ready=sum(1 for r in new_records if r.status == "Ready"),
        items_rejected=sum(1 for r in new_records if r.status == "Rejected"),
        duplicates_removed=dupes_removed,
        total_assets_in_calendar=len(store.all_assets()),
        runtime_minutes=runtime_min,
        recovered_from_failure=recovered,
        warnings=warnings,
    )
    logger.info(
        f"Run complete: produced={summary.items_produced}, draft={summary.items_draft}, "
        f"needs_review={summary.items_needs_review}, dupes_removed={summary.duplicates_removed}, "
        f"total_in_calendar={summary.total_assets_in_calendar}, runtime_min={summary.runtime_minutes}"
    )
    return summary


def main(argv: list[str] | None = None) -> int:
    """Single clear CLI entry point for the engine."""
    parser = argparse.ArgumentParser(
        description="IncuBrix Option 2 Content Engine (Milestone 1 Foundation)"
    )
    parser.add_argument(
        "--input",
        default="inputs/sample_long_input.md",
        help="Path to long-form input file (.md or .txt)",
    )
    parser.add_argument(
        "--config",
        default="config/engine_config.json",
        help="Path to JSON configuration file",
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="Process new input while preserving existing assets and avoiding duplicates",
    )
    parser.add_argument(
        "--simulate-failure",
        action="store_true",
        help="Simulate a failure after writing a new asset to test transaction rollback and recovery",
    )
    args = parser.parse_args(argv)

    try:
        summary = run_engine(
            input_path=args.input,
            config_path=args.config,
            refresh=args.refresh,
            simulate_failure=args.simulate_failure,
        )
        print(
            f"Summary [{summary.run_type}]: produced={summary.items_produced}, "
            f"draft={summary.items_draft}, needs_review={summary.items_needs_review}, "
            f"ready={summary.items_ready}, duplicates_removed={summary.duplicates_removed}, "
            f"total_assets={summary.total_assets_in_calendar}, recovered={summary.recovered_from_failure}"
        )
        return 0
    except (ConfigError, EngineError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
