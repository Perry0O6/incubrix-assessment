#!/usr/bin/env python3
"""Populate the official IncuBrix assessment workbook from project evidence."""

from __future__ import annotations

import csv
import hashlib
import os
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[1]
WORKBOOK_PATH = ROOT / "assessment" / "IncuBrix_Official_Workbook.xlsx"
BACKUP_PATH = ROOT / "assessment" / "IncuBrix_Official_Workbook_BACKUP.xlsx"
OUTPUT_PATH = ROOT / "assessment" / "IncuBrix_Official_Workbook_POPULATED.xlsx"
REPORT_PATH = ROOT / "reports" / "workbook_integration_report.md"
MATRIX_PATH = ROOT / "content" / "planning" / "content_matrix.csv"
DETAIL_PATH = (
    ROOT
    / "content"
    / "production"
    / "batch_1_linkedin"
    / "batch_1_linkedin"
    / "batch_1_content.csv"
)
PRODUCT_RESEARCH_PATH = ROOT / "research" / "product_observations.md"
OPPORTUNITIES_PATH = ROOT / "research" / "strategy" / "social_opportunities.md"
SOCIAL_AUDIT_PATH = ROOT / "research" / "social_accounts" / "incubrix_social_audit.md"
COMPETITOR_AUDIT_PATH = ROOT / "research" / "competitors" / "competitor_audit.md"

ASSET_HEADERS = [
    "asset_id",
    "platform",
    "format",
    "content_pillar",
    "hook",
    "caption",
    "cta",
    "utm_link",
    "final_file_url",
    "source_file_url",
    "source_input",
    "tools_used",
    "rights_checked",
    "ai_label_needed",
    "scheduled_date",
    "test_published_url",
    "impressions_or_views",
    "engagement_rate",
    "clicks",
    "status",
    "notes",
    "duplicate_check",
    "completeness_check",
]
APPROVED_FORMATS = {"Short video", "Carousel", "Graphic"}
PLATFORM_NORMALIZATION = {"YouTube": "YouTube Shorts"}
BATCH_1_ASSET_IDS = {f"IB{number:03d}" for number in range(1, 11)}
ASSET_TOOLS_USED = (
    "Gemini Student Pro (content generation/production); ChatGPT "
    "(research, strategy, prompts, review, verification)"
)
TOOLS_DATA_DISCLOSURE = (
    "AI assistance: Gemini Student Pro for content/code production and Batch 1 "
    "generation; ChatGPT for research, strategy, architecture, prompts, technical "
    "review, verification, and project supervision; GitHub Copilot for local coding "
    "assistance and auditing, including workbook integration. Project automation: "
    "Python 3.12; openpyxl for workbook processing; Python unittest is the "
    "documented testing framework. Research sources: IncuBrix public website, public "
    "LinkedIn information, competitor websites and LinkedIn profiles, and the "
    "documented benchmark source."
)
ASSET_START_ROW = 5
INSIGHT_REQUIRED_HEADERS = [
    "#",
    "Product area",
    "What happened",
    "What worked or was difficult",
    "Evidence URL / file",
    "Why it matters for growth",
]
OPPORTUNITY_REQUIRED_HEADERS = [
    "Rank",
    "Opportunity",
    "Evidence",
    "Expected impact",
    "How to measure",
    "30-day target",
]
FORMULA_REQUIRED_ASSET_FIELDS = [
    "platform",
    "format",
    "content_pillar",
    "hook",
    "caption",
    "cta",
    "utm_link",
    "final_file_url",
    "source_file_url",
    "rights_checked",
    "scheduled_date",
    "status",
]
CORE_DRAFT_FIELDS = [
    "asset_id",
    "platform",
    "format",
    "content_pillar",
    "hook",
    "caption",
    "cta",
    "utm_link",
    "source_input",
    "rights_checked",
    "ai_label_needed",
    "status",
    "notes",
]


class IntegrationError(Exception):
    """Raised when an input or workbook invariant does not pass validation."""


def _read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise IntegrationError(f"CSV has no header row: {path.relative_to(ROOT)}")
        return list(reader.fieldnames), list(reader)


def _normalize_source_path(value: str) -> Path:
    parts = value.strip().replace("\\", "/").split("/")
    if not value.strip() or any(part in {"", ".", ".."} for part in parts):
        raise IntegrationError(f"Invalid project-relative source path: {value!r}")
    path = ROOT.joinpath(*parts).resolve()
    if ROOT not in path.parents:
        raise IntegrationError(f"Source path escapes the project root: {value!r}")
    return path


def _relative_path(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def _validate_project_paths(paths: list[str], field: str, asset_id: str) -> None:
    for value in paths:
        candidate = value.strip()
        if not candidate or Path(candidate).is_absolute() or urlsplit(candidate).scheme:
            raise IntegrationError(
                f"{field} for {asset_id} must contain project-relative paths, "
                f"not URLs or absolute paths: {value!r}"
            )
        normalized = candidate.replace("\\", "/")
        if any(part in {"", ".", ".."} for part in normalized.split("/")):
            raise IntegrationError(
                f"{field} for {asset_id} contains an unsafe project-relative path: {value!r}"
            )
        resolved = (ROOT / Path(*normalized.split("/"))).resolve()
        if ROOT not in resolved.parents:
            raise IntegrationError(
                f"{field} for {asset_id} resolves outside the project root: {value!r}"
            )
        if not resolved.is_file():
            raise IntegrationError(
                f"{field} for {asset_id} references a missing or non-file path: "
                f"{value!r}"
            )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _markdown_section(text: str, heading: str) -> str:
    pattern = rf"^### {re.escape(heading)}\s*\n(.*?)(?=^### |^## |\Z)"
    match = re.search(pattern, text, flags=re.MULTILINE | re.DOTALL)
    if not match:
        raise IntegrationError(f"Expected markdown section is missing: {heading}")
    return match.group(1).strip()


def _clean_markdown(text: str) -> str:
    lines = []
    for line in text.splitlines():
        line = re.sub(r"^\s*[-*]\s+", "", line.strip())
        line = re.sub(r"\s+", " ", line)
        if line:
            lines.append(line)
    return " ".join(lines)


def _parse_product_observations(text: str) -> list[dict[str, str]]:
    matches = list(
        re.finditer(r"^## Observation \d+ — (.+)$", text, flags=re.MULTILINE)
    )
    if len(matches) != 5:
        raise IntegrationError(
            f"Expected exactly 5 product observations; found {len(matches)}"
        )

    observations = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        block = text[match.end() : end]
        feature = _clean_markdown(_markdown_section(block, "Feature"))
        description = _clean_markdown(
            _markdown_section(block, "What the website describes")
        )
        useful = _clean_markdown(_markdown_section(block, "What appears useful"))
        limitation = _clean_markdown(_markdown_section(block, "Limitation"))
        status = "Coming soon" if "Coming soon" in block else "not independently tested"
        observations.append(
            {
                "area": feature,
                "happened": (
                    f"Public website description: {description} "
                    "This is publicly documented information, not firsthand testing."
                ),
                "difficulty": (
                    f"Potential usefulness (not tested): {useful} "
                    f"Limitation: {limitation}"
                ),
                "growth": (
                    "Potential growth relevance only: validate the feature and workflow "
                    f"in Creator Studio before making performance claims ({status})."
                ),
            }
        )
    return observations


def _parse_opportunities(text: str) -> list[dict[str, str]]:
    matches = list(
        re.finditer(r"^## Opportunity \d+ — (.+)$", text, flags=re.MULTILINE)
    )
    if len(matches) != 3:
        raise IntegrationError(
            f"Expected exactly 3 social opportunities; found {len(matches)}"
        )

    measurement_suggestions = [
        "Proposed: track asset completion, saves/shares, qualified clicks, and signup conversion; establish a baseline first.",
        "Proposed: track demo completion, saves/shares, qualified clicks, and signup conversion; no current results are claimed.",
        "Proposed: track reach, saves/shares, profile visits, and qualified signup clicks; establish a baseline first.",
    ]
    results = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        block = text[match.start() : end]
        opportunity = _clean_markdown(_markdown_section(block, "Opportunity"))
        primary_outcome = _clean_markdown(
            _markdown_section(block, "Primary outcome")
        )
        evidence = _clean_markdown(_markdown_section(block, "Evidence"))
        results.append(
            {
                "opportunity": opportunity,
                "evidence": (
                    f"{evidence} Source: {OPPORTUNITIES_PATH.relative_to(ROOT).as_posix()}"
                ),
                "impact": f"Potential impact (research-draft statement): {primary_outcome}",
                "measure": measurement_suggestions[index],
                "target": (
                    "Draft: verify account access and record a baseline in week 1; "
                    "set a numeric 30-day target only after reviewing that baseline."
                ),
            }
        )
    return results


def _media_paths(asset_id: str, asset_format: str) -> tuple[list[str], list[str]]:
    visuals = (
        ROOT
        / "content"
        / "production"
        / "batch_1_linkedin"
        / "batch_1_linkedin"
        / "visuals"
        / asset_id
    )
    video_dir = ROOT / "content" / "production" / "batch_1_linkedin" / "videos" / asset_id

    if asset_format == "Carousel":
        final_files = sorted(visuals.glob("*.png"))
    elif asset_format == "Graphic":
        final_files = [visuals / "final.png"] if (visuals / "final.png").is_file() else []
    else:
        video_extensions = {".mp4", ".mov", ".m4v", ".webm"}
        final_files = sorted(
            file
            for file in video_dir.rglob("*")
            if file.is_file() and file.suffix.lower() in video_extensions
        ) if video_dir.exists() else []

    source_files: list[Path] = []
    for folder in (visuals, video_dir):
        if folder.exists():
            source_files.extend(
                file
                for file in folder.rglob("*")
                if file.is_file() and file.suffix.lower() in {".svg", ".md", ".csv", ".srt", ".txt"}
            )
    source_files = sorted(set(source_files))
    return (
        [_relative_path(path) for path in final_files],
        [_relative_path(path) for path in source_files],
    )


def _make_utm(platform: str, asset_id: str) -> str:
    from urllib.parse import quote

    normalized_platform = _normalize_platform(platform)
    return (
        "https://incubrix.com/?"
        f"utm_source={quote(normalized_platform.lower().replace(' ', '_'))}"
        "&utm_medium=social&utm_campaign=incubrix_content_engine"
        f"&utm_content={quote(asset_id)}"
    )


def _normalize_platform(source_platform: str) -> str:
    return PLATFORM_NORMALIZATION.get(source_platform.strip(), source_platform.strip())


def _validate_asset_platforms(
    assets: list[dict[str, Any]], allowed_platforms: set[str]
) -> None:
    for asset in assets:
        platform = asset["platform"]
        if platform not in allowed_platforms:
            raise IntegrationError(
                f"Platform {platform!r} for {asset['asset_id']} is not allowed by "
                "the official 02_ASSETS dropdown"
            )

        query = parse_qs(urlsplit(asset["utm_link"]).query)
        expected_source = platform.lower().replace(" ", "_")
        if query.get("utm_source") != [expected_source]:
            raise IntegrationError(
                f"UTM source for {asset['asset_id']} must be {expected_source!r}"
            )
        if query.get("utm_content") != [asset["asset_id"]]:
            raise IntegrationError(
                f"UTM link for {asset['asset_id']} must include its asset ID"
            )

    links = [asset["utm_link"] for asset in assets]
    if len(links) != len(set(links)):
        raise IntegrationError("UTM links must be unique across all assets")


def _cell_snapshot(wb: Any) -> dict[tuple[str, str], tuple[Any, str]]:
    return {
        (ws.title, cell.coordinate): (cell.value, cell.data_type)
        for ws in wb.worksheets
        for cell in ws._cells.values()
        if cell.value is not None
    }


def _formula_snapshot(wb: Any) -> dict[tuple[str, str], str]:
    return {
        (ws.title, cell.coordinate): cell.value
        for ws in wb.worksheets
        for cell in ws._cells.values()
        if cell.data_type == "f"
    }


def _style_snapshot(wb: Any) -> dict[tuple[str, str], tuple[int, ...] | None]:
    return {
        (ws.title, cell.coordinate): (
            tuple(cell._style) if cell.has_style and cell._style is not None else None
        )
        for ws in wb.worksheets
        for cell in ws._cells.values()
    }


def _validation_snapshot(wb: Any) -> dict[str, tuple[str, ...]]:
    return {
        ws.title: tuple(
            repr(
                (
                    rule.type,
                    rule.formula1,
                    rule.formula2,
                    str(rule.sqref),
                    rule.operator,
                    rule.allow_blank,
                    rule.errorStyle,
                    rule.error,
                    rule.prompt,
                    rule.showErrorMessage,
                    rule.showInputMessage,
                )
            )
            for rule in ws.data_validations.dataValidation
        )
        for ws in wb.worksheets
    }


def _conditional_format_snapshot(wb: Any) -> dict[str, tuple[str, ...]]:
    result: dict[str, tuple[str, ...]] = {}
    for ws in wb.worksheets:
        entries = []
        for cell_range in ws.conditional_formatting:
            rules = ws.conditional_formatting[cell_range]
            entries.append(
                repr(
                    (
                        str(cell_range),
                        tuple(
                            (
                                rule.type,
                                tuple(rule.formula or []),
                                rule.operator,
                                rule.dxfId,
                                rule.priority,
                                rule.stopIfTrue,
                            )
                            for rule in rules
                        ),
                    )
                )
            )
        result[ws.title] = tuple(entries)
    return result


def _asset_rows(
    matrix_rows: list[dict[str, str]],
    detail_rows: dict[str, dict[str, str]],
) -> list[dict[str, Any]]:
    result = []
    used_utms: set[str] = set()
    seen_ids: set[str] = set()
    for row in matrix_rows:
        asset_id = row["asset_id"].strip()
        if not asset_id or asset_id in seen_ids:
            raise IntegrationError(f"Missing or duplicate asset ID in matrix: {asset_id!r}")
        seen_ids.add(asset_id)

        asset_format = row["format"].strip()
        if asset_format not in APPROVED_FORMATS:
            raise IntegrationError(
                f"Unsupported format {asset_format!r} for {asset_id}; "
                f"approved formats are {sorted(APPROVED_FORMATS)}"
            )
        detail = detail_rows.get(asset_id)
        source_platform = row["platform"].strip()
        platform = _normalize_platform(source_platform)
        if detail and (
            _normalize_platform(detail["platform"].strip()) != platform
            or detail["format"].strip() != asset_format
        ):
            raise IntegrationError(
                f"Batch content conflicts with the planning matrix for {asset_id}"
            )

        final_paths, source_paths = _media_paths(asset_id, asset_format)
        if detail:
            caption = detail.get("caption", "").strip()
            hashtags = detail.get("hashtags", "").strip()
            if hashtags and hashtags not in caption:
                caption = f"{caption}\n\n{hashtags}".strip()
            utm = detail.get("utm_link", "").strip() or _make_utm(
                platform, asset_id
            )
            source_reference = detail.get("source_file", "").strip()
            if source_reference:
                source_path = _normalize_source_path(source_reference)
                if source_path.is_file():
                    source_paths = [_relative_path(source_path)]
                elif not source_path.exists():
                    raise IntegrationError(
                        f"source_file_url for {asset_id} references a missing path: "
                        f"{source_reference!r}"
                    )
        else:
            caption = (
                f"DRAFT — NOT PUBLISHED: {row['hook'].strip()}\n"
                f"Draft concept based on the content matrix topic "
                f"“{row['topic'].strip()}”. Review product claims, visuals, "
                "rights, and copy before publication."
            )
            utm = _make_utm(platform, asset_id)
            source_paths = []

        _validate_project_paths(final_paths, "final_file_url", asset_id)
        _validate_project_paths(source_paths, "source_file_url", asset_id)

        if not caption:
            raise IntegrationError(f"Caption is empty for {asset_id}")
        if utm in used_utms:
            raise IntegrationError(f"UTM link is duplicated for {asset_id}")
        used_utms.add(utm)

        notes = [
            "Draft only; not scheduled or published.",
            "Rights are unverified; AI disclosure review is required.",
            f"Planned topic from content matrix: {row['topic'].strip()}.",
        ]
        if detail and detail.get("notes", "").strip():
            notes.append(f"Production notes: {detail['notes'].strip()}")
        if final_paths:
            notes.append(
                "Local exported media exists; the content remains Draft, and file "
                "existence does not establish rights clearance or publication readiness."
            )
        else:
            notes.append("No final media file exists; production is still required.")
        if source_paths:
            notes.append("Editable/source materials are available at the linked path(s).")
        else:
            notes.append("No asset-level editable source file was found.")
        if source_platform == "YouTube":
            notes.append(
                "Source matrix platform: YouTube; workbook platform: YouTube Shorts "
                "for compatibility with the unchanged workbook dropdown and the "
                "planned short-form format."
            )

        result.append(
            {
                "asset_id": asset_id,
                "platform": platform,
                "format": asset_format,
                "content_pillar": row["pillar"].strip(),
                "hook": row["hook"].strip(),
                "caption": caption,
                "cta": (detail or {}).get("cta", "").strip() or row["cta"].strip(),
                "utm_link": utm,
                "final_file_url": "; ".join(final_paths),
                "source_file_url": "; ".join(source_paths),
                "source_input": (
                    _relative_path(DETAIL_PATH) if detail else _relative_path(MATRIX_PATH)
                ),
                "tools_used": (
                    ASSET_TOOLS_USED if asset_id in BATCH_1_ASSET_IDS else ""
                ),
                "rights_checked": "No",
                "ai_label_needed": "Yes",
                "scheduled_date": "",
                "test_published_url": "",
                "impressions_or_views": "",
                "engagement_rate": "",
                "clicks": "",
                "status": "Draft",
                "notes": " ".join(notes),
            }
        )

    if len(result) != 30:
        raise IntegrationError(f"Expected 30 matrix rows; found {len(result)}")
    if not set(detail_rows).issubset(seen_ids):
        raise IntegrationError("Batch content contains IDs not present in the matrix")
    return result


def _require_files() -> list[str]:
    required = [
        WORKBOOK_PATH,
        MATRIX_PATH,
        DETAIL_PATH,
        PRODUCT_RESEARCH_PATH,
        OPPORTUNITIES_PATH,
        SOCIAL_AUDIT_PATH,
        COMPETITOR_AUDIT_PATH,
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    if missing:
        raise IntegrationError("Required input file(s) missing: " + ", ".join(missing))
    return [str(path.relative_to(ROOT)) for path in required]


def _validate_workbook(wb: Any) -> set[str]:
    for sheet_name in ("01_INSIGHT", "02_ASSETS"):
        if sheet_name not in wb.sheetnames:
            raise IntegrationError(f"Required worksheet is missing: {sheet_name}")
    asset_ws = wb["02_ASSETS"]
    actual_headers = [asset_ws.cell(4, col).value for col in range(1, 24)]
    if actual_headers != ASSET_HEADERS:
        raise IntegrationError(
            "02_ASSETS header row does not match the official 23-column schema: "
            f"{actual_headers!r}"
        )
    insight_ws = wb["01_INSIGHT"]
    actual_insight = [insight_ws.cell(5, col).value for col in range(1, 7)]
    actual_opportunities = [insight_ws.cell(13, col).value for col in range(1, 7)]
    if actual_insight != INSIGHT_REQUIRED_HEADERS:
        raise IntegrationError("01_INSIGHT product-observation headers do not match")
    if actual_opportunities != OPPORTUNITY_REQUIRED_HEADERS:
        raise IntegrationError("01_INSIGHT opportunity headers do not match")
    if asset_ws.max_row < ASSET_START_ROW + 29:
        raise IntegrationError("02_ASSETS does not have 30 available asset rows")
    platform_rule = next(
        (
            rule
            for rule in asset_ws.data_validations.dataValidation
            if "B5:B154" in str(rule.sqref) and rule.type == "list"
        ),
        None,
    )
    if platform_rule is None or not platform_rule.formula1:
        raise IntegrationError("02_ASSETS platform dropdown validation is missing")
    formula = platform_rule.formula1.strip().strip('"')
    if formula.startswith("="):
        raise IntegrationError(
            "02_ASSETS platform dropdown must be a directly inspectable list"
        )
    allowed_platforms = {value.strip() for value in formula.split(",") if value.strip()}
    if not allowed_platforms:
        raise IntegrationError("02_ASSETS platform dropdown contains no values")
    return allowed_platforms


def _write_cell(ws: Any, row: int, column: int, value: Any) -> None:
    cell = ws.cell(row, column)
    if cell.data_type == "f":
        raise IntegrationError(
            f"Refusing to overwrite formula in {ws.title}!{cell.coordinate}"
        )
    cell.value = value


def _assign_asset_rows(ws: Any, assets: list[dict[str, Any]]) -> list[int]:
    existing: dict[str, int] = {}
    empty_rows: list[int] = []
    for row in range(ASSET_START_ROW, ws.max_row + 1):
        asset_id = ws.cell(row, 1).value
        if asset_id:
            key = str(asset_id).strip()
            if key in existing:
                raise IntegrationError(f"Duplicate asset ID already in workbook: {key}")
            existing[key] = row
        elif all(ws.cell(row, col).value is None for col in range(1, 22)):
            empty_rows.append(row)

    target_rows = []
    for asset in assets:
        asset_id = asset["asset_id"]
        row = existing.get(asset_id)
        if row is None:
            if not empty_rows:
                raise IntegrationError(f"No blank asset row available for {asset_id}")
            row = empty_rows.pop(0)
        target_rows.append(row)
        for column, header in enumerate(ASSET_HEADERS[:21], start=1):
            _write_cell(ws, row, column, asset.get(header, ""))
    return target_rows


def _populate_insights(
    wb: Any, product_observations: list[dict[str, str]], opportunities: list[dict[str, str]]
) -> None:
    ws = wb["01_INSIGHT"]
    evidence = (
        "research/product_observations.md; official public website cited there: "
        "https://incubrix.com/ (public descriptions only; not independently tested)"
    )
    for index, item in enumerate(product_observations):
        row = 6 + index
        values = [
            index + 1,
            item["area"],
            item["happened"],
            item["difficulty"],
            evidence,
            item["growth"],
        ]
        for column, value in enumerate(values, start=1):
            _write_cell(ws, row, column, value)

    for index, item in enumerate(opportunities):
        row = 14 + index
        values = [
            index + 1,
            item["opportunity"],
            item["evidence"],
            item["impact"],
            item["measure"],
            item["target"],
        ]
        for column, value in enumerate(values, start=1):
            _write_cell(ws, row, column, value)


def _populate_tools_disclosure(wb: Any) -> None:
    if "00_START" not in wb.sheetnames:
        raise IntegrationError("Required worksheet is missing: 00_START")
    _write_cell(wb["00_START"], 16, 2, TOOLS_DATA_DISCLOSURE)


def _build_report(
    assets: list[dict[str, Any]],
    target_rows: list[int],
    formula_count: int,
    formula_vw_count: int,
    original_hash: str,
    workbook_hash_after: str,
    changed_cells: list[str],
    backup_hash_before: str,
    backup_hash_after: str,
) -> str:
    platforms = Counter(asset["platform"] for asset in assets)
    formats = Counter(asset["format"] for asset in assets)
    final_count = sum(bool(asset["final_file_url"]) for asset in assets)
    source_count = sum(bool(asset["source_file_url"]) for asset in assets)
    ready_count = sum(asset["status"] == "Ready" for asset in assets)
    draft_count = sum(asset["status"] == "Draft" for asset in assets)
    missing_fields = sum(
        not str(asset.get(field, "")).strip()
        for asset in assets
        for field in FORMULA_REQUIRED_ASSET_FIELDS
    )
    missing_core_fields = sum(
        not str(asset.get(field, "")).strip()
        for asset in assets
        for field in CORE_DRAFT_FIELDS
    )
    final_path_count = sum(
        len(asset["final_file_url"].split("; "))
        for asset in assets
        if asset["final_file_url"]
    )
    source_path_count = sum(
        len(asset["source_file_url"].split("; "))
        for asset in assets
        if asset["source_file_url"]
    )
    platform_lines = "\n".join(
        f"- {platform}: {count}" for platform, count in sorted(platforms.items())
    )
    format_lines = "\n".join(
        f"- {asset_format}: {count}"
        for asset_format, count in sorted(formats.items())
    )
    return f"""# Workbook Integration Validation Report

## Result

**PASS** — populated {len(assets)} unique asset rows and the five product observations plus three social opportunities. The original workbook is unchanged.

## Asset summary

- Asset rows populated: {len(assets)}
- Platform normalization: source matrix platform **YouTube** → workbook platform **YouTube Shorts** for workbook dropdown compatibility and the planned short-form format.
- Platform distribution:
{platform_lines}
- Format distribution:
{format_lines}
- Assets with actual local final media files: {final_count}
- Assets with existing editable/source files: {source_count}
- Local final paths validated from project root: {final_path_count}
- Local source paths validated from project root: {source_path_count}
- Draft assets: {draft_count}
- Ready assets: {ready_count}
- Missing fields under the official completeness formula's required-field checks: {missing_fields}
- Missing core draft-content fields: {missing_core_fields}

The official formula-required missing-field count includes fields intentionally left blank because no evidence exists (final media, editable production source, or scheduled date). Those values were not invented. Metrics, publication URLs, and dates also remain blank because no publication evidence was found.

## Tools and data sources disclosure

- `00_START!B16`: {TOOLS_DATA_DISCLOSURE}
- `tools_used` for IB001–IB010: `{ASSET_TOOLS_USED}`
- `tools_used` for IB011–IB030 remains blank because the project evidence does not confirm their specific production workflow or tools.
- Fields populated by this update: `00_START!B16` and `02_ASSETS!L5:L14`.
- Observed cell-value changes compared with the prior populated workbook: {", ".join(changed_cells) if changed_cells else "none on this rerun"}; changes are restricted to the fields above.
- Disclosure verification: PASS — exact disclosure and asset-level values verified; no other workbook cell values changed.

## Workbook integrity

- 02_ASSETS schema: PASS — exact 23-column header order validated before writing.
- Platform dropdown validation: PASS — all populated platform values match the unchanged official dropdown.
- Source content matrix: PASS — original CSV remains unchanged.
- Formula preservation: PASS — {formula_count} formula cells were preserved exactly; {formula_vw_count} formulas in columns V/W were unchanged.
- Original workbook SHA-256 unchanged: {"PASS" if original_hash == workbook_hash_after else "FAIL"}
- Existing workbook backup preserved and matches the original: {"PASS" if backup_hash_before == backup_hash_after == original_hash else "FAIL"}
- Formula-bearing duplicate/completeness checks remain formulas; open the workbook in Excel/compatible software to recalculate their displayed results.
- Status policy: all {len(assets)} assets are Draft; no asset was marked Ready.
- Rights/AI gates: rights_checked is No and ai_label_needed is Yes for every asset.
- Existing video renders are in folders named final, but their production READMEs mark them DRAFT; media presence is not approval.
- Path validation: PASS — every generated path is project-root-relative, resolves to a file, and is not a URL or absolute path.

## Asset path convention and delivery

- `final_file_url` and `source_file_url` contain local project-root-relative paths, not externally accessible web URLs.
- When a cell lists multiple files, paths are separated by semicolons.
- Deliver the workbook together with the complete project bundle, preserving every referenced folder and file path.
- The evaluator must resolve each path from the project root.
- File existence does not imply publication readiness or rights clearance.
- The official workbook completeness formulas only check whether required cells are non-empty; they do not verify that a file exists or is accessible.

## Issues and limitations

- Only {final_count} assets have local exported final media; the remaining assets have no final media path.
- Only {source_count} assets have existing editable/source materials; later planned assets do not have production files.
- Local files do not establish publication, rights clearance, or readiness. No publication URLs or performance metrics were populated.
- Paths are locally validated against this project root only. The evaluator's copy will resolve them only if the submitted bundle preserves the referenced structure.
- The formulas are intentionally unchanged and do not test local path existence or external evaluator access.
- Missing-field definition: count of blank cells among the official completeness formula's required fields for the 30 populated rows; the separate core-content count is {missing_core_fields}.
- Asset workbook rows used: {", ".join(str(row) for row in target_rows)}.
"""


def run() -> int:
    try:
        required_files = _require_files()
        original_hash = _sha256(WORKBOOK_PATH)
        matrix_hash = _sha256(MATRIX_PATH)
        if BACKUP_PATH.exists():
            if _sha256(BACKUP_PATH) != original_hash:
                raise IntegrationError(
                    "Existing workbook backup differs from the original; refusing to overwrite it"
                )
        else:
            shutil.copy2(WORKBOOK_PATH, BACKUP_PATH)
            if _sha256(BACKUP_PATH) != original_hash:
                raise IntegrationError("Workbook backup verification failed")

        matrix_headers, matrix_rows = _read_csv(MATRIX_PATH)
        if matrix_headers != [
            "asset_id",
            "platform",
            "format",
            "pillar",
            "topic",
            "hook",
            "objective",
            "cta",
            "status",
        ]:
            raise IntegrationError("Content matrix headers do not match the expected schema")
        detail_headers, detail_list = _read_csv(DETAIL_PATH)
        expected_detail_headers = {
            "asset_id",
            "platform",
            "format",
            "hook",
            "caption",
            "hashtags",
            "cta",
            "utm_link",
            "source_file",
            "rights_checked",
            "ai_label_needed",
            "status",
            "notes",
        }
        if not expected_detail_headers.issubset(detail_headers):
            raise IntegrationError("Batch content CSV is missing expected content fields")
        detail_rows = {row["asset_id"].strip(): row for row in detail_list}
        if len(detail_rows) != len(detail_list):
            raise IntegrationError("Batch content CSV contains duplicate asset IDs")

        assets = _asset_rows(matrix_rows, detail_rows)
        product_observations = _parse_product_observations(
            PRODUCT_RESEARCH_PATH.read_text(encoding="utf-8-sig")
        )
        opportunities = _parse_opportunities(
            OPPORTUNITIES_PATH.read_text(encoding="utf-8-sig")
        )

        wb = load_workbook(WORKBOOK_PATH, data_only=False)
        allowed_platforms = _validate_workbook(wb)
        _validate_asset_platforms(assets, allowed_platforms)
        original_sheetnames = list(wb.sheetnames)
        original_formulas = _formula_snapshot(wb)
        original_styles = _style_snapshot(wb)
        original_validations = _validation_snapshot(wb)
        original_conditional_formats = _conditional_format_snapshot(wb)
        original_cells = _cell_snapshot(wb)
        backup_hash_before = _sha256(BACKUP_PATH)
        previous_output_cells = (
            _cell_snapshot(load_workbook(OUTPUT_PATH, data_only=False))
            if OUTPUT_PATH.is_file()
            else None
        )

        asset_ws = wb["02_ASSETS"]
        target_rows = _assign_asset_rows(asset_ws, assets)
        insight_targets = {
            ("01_INSIGHT", f"{column}{row}")
            for row in list(range(6, 11)) + list(range(14, 17))
            for column in "ABCDEF"
        }
        _populate_insights(wb, product_observations, opportunities)
        _populate_tools_disclosure(wb)
        asset_targets = {
            ("02_ASSETS", f"{column}{row}")
            for row in target_rows
            for column in (
                "A",
                "B",
                "C",
                "D",
                "E",
                "F",
                "G",
                "H",
                "I",
                "J",
                "K",
                "L",
                "M",
                "N",
                "O",
                "P",
                "Q",
                "R",
                "S",
                "T",
                "U",
            )
        }
        target_cells = insight_targets | asset_targets | {("00_START", "B16")}

        output_fd, temp_name = tempfile.mkstemp(
            prefix="IncuBrix_Official_Workbook_", suffix=".xlsx", dir=OUTPUT_PATH.parent
        )
        os.close(output_fd)
        temp_path = Path(temp_name)
        try:
            wb.save(temp_path)
            check = load_workbook(temp_path, data_only=False)
            if list(check.sheetnames) != original_sheetnames:
                raise IntegrationError("Worksheet names changed during save")
            if _formula_snapshot(check) != original_formulas:
                raise IntegrationError("Workbook formulas changed during save")
            if _style_snapshot(check) != original_styles:
                raise IntegrationError("Workbook formatting changed during save")
            if _validation_snapshot(check) != original_validations:
                raise IntegrationError("Workbook data validation rules changed during save")
            if _conditional_format_snapshot(check) != original_conditional_formats:
                raise IntegrationError("Workbook conditional formatting changed during save")
            after_cells = _cell_snapshot(check)
            changed_cells: list[str] = []
            if previous_output_cells is not None:
                changed_keys = {
                    key
                    for key in set(previous_output_cells) | set(after_cells)
                    if previous_output_cells.get(key) != after_cells.get(key)
                }
                batch_1_rows = [
                    row
                    for row, asset in zip(target_rows, assets)
                    if asset["asset_id"] in BATCH_1_ASSET_IDS
                ]
                allowed_changes = {("00_START", "B16")} | {
                    ("02_ASSETS", f"L{row}") for row in batch_1_rows
                }
                unexpected_changes = changed_keys - allowed_changes
                if unexpected_changes:
                    formatted = ", ".join(
                        f"{sheet}!{cell}"
                        for sheet, cell in sorted(unexpected_changes)
                    )
                    raise IntegrationError(
                        "Unexpected workbook cell changes during regeneration: "
                        + formatted
                    )
                changed_cells = [
                    f"{sheet}!{cell}" for sheet, cell in sorted(changed_keys)
                ]
            for key, old_value in original_cells.items():
                if key not in target_cells and after_cells.get(key) != old_value:
                    raise IntegrationError(
                        f"Non-target workbook cell changed unexpectedly: {key[0]}!{key[1]}"
                    )
            for row in target_rows:
                if check["02_ASSETS"].cell(row, 22).value != original_formulas.get(
                    ("02_ASSETS", f"V{row}")
                ):
                    raise IntegrationError(f"V-column formula changed in asset row {row}")
                if check["02_ASSETS"].cell(row, 23).value != original_formulas.get(
                    ("02_ASSETS", f"W{row}")
                ):
                    raise IntegrationError(f"W-column formula changed in asset row {row}")

            _validate_asset_platforms(
                [
                    {
                        "asset_id": check["02_ASSETS"].cell(row, 1).value,
                        "platform": check["02_ASSETS"].cell(row, 2).value,
                        "utm_link": check["02_ASSETS"].cell(row, 8).value,
                    }
                    for row in target_rows
                ],
                allowed_platforms,
            )
            if any(check["02_ASSETS"].cell(row, 20).value != "Draft" for row in target_rows):
                raise IntegrationError("A populated asset was not left in Draft status")
            if check["00_START"]["B16"].value != TOOLS_DATA_DISCLOSURE:
                raise IntegrationError("Tools/data sources disclosure was not populated")
            for row, asset in zip(target_rows, assets):
                expected_tools = (
                    ASSET_TOOLS_USED
                    if asset["asset_id"] in BATCH_1_ASSET_IDS
                    else ""
                )
                if (check["02_ASSETS"].cell(row, 12).value or "") != expected_tools:
                    raise IntegrationError(
                        f"Unexpected tools_used value for {asset['asset_id']}"
                    )

            os.replace(temp_path, OUTPUT_PATH)
        finally:
            if temp_path.exists():
                temp_path.unlink()

        if _sha256(WORKBOOK_PATH) != original_hash:
            raise IntegrationError("Original workbook changed unexpectedly")
        if _sha256(BACKUP_PATH) != original_hash:
            raise IntegrationError("Workbook backup no longer matches the original")
        backup_hash_after = _sha256(BACKUP_PATH)
        if backup_hash_before != backup_hash_after:
            raise IntegrationError("Workbook backup changed during integration")
        if _sha256(MATRIX_PATH) != matrix_hash:
            raise IntegrationError("Content matrix changed unexpectedly")

        formula_vw_count = sum(
            sheet == "02_ASSETS" and coordinate[0] in {"V", "W"}
            for sheet, coordinate in original_formulas
        )
        report = _build_report(
            assets,
            target_rows,
            len(original_formulas),
            formula_vw_count,
            original_hash,
            _sha256(WORKBOOK_PATH),
            changed_cells,
            backup_hash_before,
            backup_hash_after,
        )
        REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
        REPORT_PATH.write_text(report, encoding="utf-8")
        print(
            "PASS: populated workbook created; "
            f"{len(assets)} assets, {sum(bool(a['final_file_url']) for a in assets)} "
            "with final media, 0 Ready; original workbook and formulas preserved."
        )
        print(f"Workbook: {OUTPUT_PATH.relative_to(ROOT)}")
        print(f"Backup: {BACKUP_PATH.relative_to(ROOT)}")
        print(f"Report: {REPORT_PATH.relative_to(ROOT)}")
        print(f"Inputs verified: {len(required_files)}")
        return 0
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(run())
