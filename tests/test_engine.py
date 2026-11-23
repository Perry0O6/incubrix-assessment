"""Unit and integration tests for Milestone 1 of the IncuBrix content engine."""

from __future__ import annotations

import csv
import json
import logging
import tempfile
import unittest
from unittest import mock
from pathlib import Path

from src.config_loader import ConfigError, load_config
from src.engine import (
    EngineError,
    _rollback_transaction,
    parse_long_input,
    run_engine,
)
from src.state_store import atomic_write_text
from src.models import APPROVED_ASSET_FORMATS, WORKBOOK_02_ASSETS_COLUMNS, AssetRecord
from src.quality_checker import validate_asset


class TestMilestone1Engine(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp_dir.name)

        self.config_path = self.base / "engine_config.json"
        cfg = {
            "brand_name": "IncuBrix",
            "content_pillars": [
                "Creator Workflow Systems",
                "Repurposing & Distribution",
                "Audience Retention & Hooks",
                "Production Quality & Rights",
            ],
            "platforms": {
                "LinkedIn": {"allowed_formats": ["Carousel", "Graphic"], "max_hashtags": 5},
                "YouTube Shorts": {"allowed_formats": ["Short video"], "max_hashtags": 5},
                "Instagram": {"allowed_formats": ["Short video", "Carousel"], "max_hashtags": 8},
                "X": {"allowed_formats": ["Graphic"], "max_hashtags": 3},
            },
            "utm_config": {
                "base_url": "https://www.incubrix.com/",
                "utm_source": "social_engine",
                "utm_medium": "organic_social",
                "utm_campaign": "test_campaign",
            },
            "paths": {
                "assets_dir": str(self.base / "outputs" / "assets"),
                "calendar_csv": str(self.base / "outputs" / "calendar.csv"),
                "state_file": str(self.base / "state" / "engine_state.json"),
                "log_file": str(self.base / "logs" / "engine.log"),
            },
            "generation": {
                "min_assets_per_input": 10,
                "min_platforms_per_run": 3,
                "default_scheduled_start_date": "2026-11-24",
            },
        }
        self.config_path.write_text(json.dumps(cfg), encoding="utf-8")

        self.input_1 = self.base / "long_input_1.md"
        self.input_1.write_text(
            "# Podcast Repurposing Steps\n"
            "Creators and editors break long episodes into clear segments without guessing metrics.\n\n"
            "# Hook Structure\n"
            "Start with a concrete problem statement in the first two seconds.\n\n"
            "# Rights and Labels\n"
            "Confirm music, image, and AI labeling rules before scheduling posts.\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        logger = logging.getLogger("incubrix_engine")
        for handler in logger.handlers:
            handler.close()
        logger.handlers.clear()
        self.tmp_dir.cleanup()

    def _assert_rollback_and_recovery_succeeds(
        self,
        fail_stage: str,
        existing_assets_before: dict[Path, bytes],
        csv_bytes_before: bytes,
        state_bytes_before: bytes,
        expected_prior_count: int,
        recovery_input: Path,
    ) -> None:
        failed_run = run_engine(
            recovery_input,
            self.config_path,
            refresh=True,
            fail_at=fail_stage,
        )
        self.assertTrue(failed_run.recovered_from_failure)
        self.assertEqual(failed_run.total_assets_in_calendar, expected_prior_count)
        self.assertGreater(failed_run.committed_asset_count, 0)
        self.assertEqual(
            failed_run.rolled_back_asset_count,
            failed_run.committed_asset_count,
        )
        self.assertEqual(failed_run.failed_rollback_asset_count, 0)
        self.assertEqual(failed_run.assets_still_present, 0)
        self.assertTrue(failed_run.staging_cleanup_succeeded)

        assets_dir = self.base / "outputs" / "assets"
        current_asset_names = sorted(p.name for p in assets_dir.iterdir() if p.is_file())
        expected_asset_names = sorted(p.name for p in existing_assets_before)
        self.assertEqual(current_asset_names, expected_asset_names)

        for asset_path, expected_bytes in existing_assets_before.items():
            self.assertTrue(asset_path.exists(), f"Existing asset missing after rollback: {asset_path.name}")
            self.assertEqual(asset_path.read_bytes(), expected_bytes)

        self.assertEqual((self.base / "outputs" / "calendar.csv").read_bytes(), csv_bytes_before)
        self.assertEqual((self.base / "state" / "engine_state.json").read_bytes(), state_bytes_before)

        leftover_parts = list(self.base.rglob("*.part"))
        self.assertEqual(leftover_parts, [])
        staging_dirs = [p for p in self.base.rglob(".tx_stage_*") if p.is_dir()]
        self.assertEqual(staging_dirs, [])

        # Subsequent normal run on recovery_input must succeed cleanly
        subsequent = run_engine(recovery_input, self.config_path, refresh=True)
        self.assertFalse(subsequent.recovered_from_failure)
        self.assertGreaterEqual(subsequent.items_produced, 10)
        self.assertEqual(
            subsequent.total_assets_in_calendar,
            expected_prior_count + subsequent.items_produced,
        )

    def test_normal_input_generates_at_least_10_assets_across_3_plus_platforms(self) -> None:
        summary = run_engine(self.input_1, self.config_path)
        self.assertGreaterEqual(summary.items_produced, 10)
        self.assertEqual(summary.total_assets_in_calendar, summary.items_produced)

        csv_path = self.base / "outputs" / "calendar.csv"
        self.assertTrue(csv_path.exists())
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            self.assertEqual(reader.fieldnames, WORKBOOK_02_ASSETS_COLUMNS)
            rows = list(reader)
        self.assertGreaterEqual(len(rows), 10)
        platforms_used = {r["platform"] for r in rows}
        self.assertGreaterEqual(len(platforms_used), 3)
        for r in rows:
            self.assertNotEqual(r["status"], "Ready")
            self.assertIn(r["format"], APPROVED_ASSET_FORMATS)

    def test_all_approved_asset_formats_are_accepted(self) -> None:
        cfg = json.loads(self.config_path.read_text(encoding="utf-8"))
        cfg["platforms"] = {
            "Platform One": {"allowed_formats": ["Short video"]},
            "Platform Two": {"allowed_formats": ["Carousel"]},
            "Platform Three": {"allowed_formats": ["Graphic"]},
        }
        self.config_path.write_text(json.dumps(cfg), encoding="utf-8")

        loaded = load_config(self.config_path)
        accepted = {
            fmt
            for platform_cfg in loaded["platforms"].values()
            for fmt in platform_cfg["allowed_formats"]
        }
        self.assertEqual(accepted, set(APPROVED_ASSET_FORMATS))

    def test_unsupported_asset_format_is_rejected_with_clear_error(self) -> None:
        cfg = json.loads(self.config_path.read_text(encoding="utf-8"))
        cfg["platforms"]["X"]["allowed_formats"] = ["Post", "Graphic"]
        self.config_path.write_text(json.dumps(cfg), encoding="utf-8")

        with self.assertRaisesRegex(ConfigError, "Unsupported asset format.*Post"):
            load_config(self.config_path)

    def test_empty_input_raises_clear_error(self) -> None:
        empty_file = self.base / "empty.md"
        empty_file.write_text("   \n\n  ", encoding="utf-8")
        with self.assertRaises(EngineError):
            parse_long_input(empty_file)

    def test_invalid_input_raises_clear_error(self) -> None:
        missing_file = self.base / "does_not_exist.md"
        with self.assertRaises(EngineError):
            run_engine(missing_file, self.config_path)

    def test_duplicate_input_does_not_create_duplicate_assets(self) -> None:
        first = run_engine(self.input_1, self.config_path)
        second = run_engine(self.input_1, self.config_path)
        self.assertEqual(second.items_produced, 0)
        self.assertEqual(second.total_assets_in_calendar, first.total_assets_in_calendar)
        self.assertGreaterEqual(second.duplicates_removed, 1)

    def test_refresh_with_new_input_preserves_prior_and_adds_new(self) -> None:
        first = run_engine(self.input_1, self.config_path)
        input_2 = self.base / "long_input_2.md"
        input_2.write_text(
            "# Weekly Editorial Review\n"
            "Small content teams audit drafts against brand voice and CTA clarity.\n\n"
            "# Sign-Up Funnel Notes\n"
            "Connect UTM links to clear onboarding steps for creators.\n",
            encoding="utf-8",
        )
        refreshed = run_engine(input_2, self.config_path, refresh=True)
        self.assertGreaterEqual(refreshed.items_produced, 10)
        self.assertEqual(
            refreshed.total_assets_in_calendar,
            first.total_assets_in_calendar + refreshed.items_produced,
        )

    def test_failure_after_first_asset_written_rolls_back_and_recovers(self) -> None:
        first = run_engine(self.input_1, self.config_path)
        assets_before = {
            p: p.read_bytes()
            for p in (self.base / "outputs" / "assets").iterdir()
            if p.is_file()
        }
        csv_before = (self.base / "outputs" / "calendar.csv").read_bytes()
        state_before = (self.base / "state" / "engine_state.json").read_bytes()

        input_2 = self.base / "long_input_2.md"
        input_2.write_text(
            "# Recovery Stage 1\nTesting rollback after writing first new asset.\n\n"
            "# Recovery Stage 2\nAdditional section to generate full draft set.\n",
            encoding="utf-8",
        )

        self._assert_rollback_and_recovery_succeeds(
            fail_stage="after_first_asset",
            existing_assets_before=assets_before,
            csv_bytes_before=csv_before,
            state_bytes_before=state_before,
            expected_prior_count=first.total_assets_in_calendar,
            recovery_input=input_2,
        )

    def test_failure_during_calendar_replacement_rolls_back_and_recovers(self) -> None:
        first = run_engine(self.input_1, self.config_path)
        assets_before = {
            p: p.read_bytes()
            for p in (self.base / "outputs" / "assets").iterdir()
            if p.is_file()
        }
        csv_before = (self.base / "outputs" / "calendar.csv").read_bytes()
        state_before = (self.base / "state" / "engine_state.json").read_bytes()

        input_2 = self.base / "long_input_2.md"
        input_2.write_text(
            "# Calendar Replace Failure\nSimulating error during calendar.csv replacement.\n\n"
            "# Extra Section\nSecond section for draft generation.\n",
            encoding="utf-8",
        )

        self._assert_rollback_and_recovery_succeeds(
            fail_stage="during_calendar_replace",
            existing_assets_before=assets_before,
            csv_bytes_before=csv_before,
            state_bytes_before=state_before,
            expected_prior_count=first.total_assets_in_calendar,
            recovery_input=input_2,
        )

    def test_failure_during_state_replacement_rolls_back_and_recovers(self) -> None:
        first = run_engine(self.input_1, self.config_path)
        assets_before = {
            p: p.read_bytes()
            for p in (self.base / "outputs" / "assets").iterdir()
            if p.is_file()
        }
        csv_before = (self.base / "outputs" / "calendar.csv").read_bytes()
        state_before = (self.base / "state" / "engine_state.json").read_bytes()

        input_2 = self.base / "long_input_2.md"
        input_2.write_text(
            "# State Replace Failure\nSimulating error during engine_state.json replacement.\n\n"
            "# Extra Section\nSecond section for draft generation.\n",
            encoding="utf-8",
        )

        self._assert_rollback_and_recovery_succeeds(
            fail_stage="during_state_replace",
            existing_assets_before=assets_before,
            csv_bytes_before=csv_before,
            state_bytes_before=state_before,
            expected_prior_count=first.total_assets_in_calendar,
            recovery_input=input_2,
        )

    def test_temporary_file_cleanup_failure_is_reported_and_file_remains(self) -> None:
        target = self.base / "outputs" / "example.txt"
        original_replace = __import__("os").replace

        def replace_with_failure(source: str, destination: str) -> None:
            raise OSError("controlled replace failure")

        cleanup_failures: list[str] = []
        with mock.patch("src.state_store.os.replace", side_effect=replace_with_failure), mock.patch(
            "src.state_store.os.remove", side_effect=OSError("controlled temporary deletion failure")
        ):
            with self.assertRaises(OSError):
                atomic_write_text(target, "test", cleanup_failures=cleanup_failures)

        self.assertTrue(cleanup_failures)
        self.assertTrue(any("Temporary file cleanup failed" in failure for failure in cleanup_failures))
        remaining = list(target.parent.glob(".tmp_*.part"))
        self.assertTrue(remaining)

    def test_staging_directory_cleanup_failure_preserves_original_transaction_error(self) -> None:
        run_engine(self.input_1, self.config_path)
        input_2 = self.base / "long_input_2.md"
        input_2.write_text("# Staging Cleanup\nTest cleanup failure reporting.", encoding="utf-8")

        with mock.patch(
            "src.engine.shutil.rmtree",
            side_effect=OSError("controlled staging cleanup failure"),
        ):
            summary = run_engine(
                input_2,
                self.config_path,
                refresh=True,
                fail_at="after_first_asset",
            )

        self.assertTrue(summary.recovered_from_failure)
        self.assertFalse(summary.staging_cleanup_succeeded)
        self.assertTrue(summary.staging_cleanup_failures)
        self.assertTrue(any(".tx_stage_" in failure for failure in summary.staging_cleanup_failures))
        self.assertTrue(any("Simulated failure after writing first" in warning for warning in summary.warnings))

    def test_rollback_accounting_preserves_committed_and_failed_counts(self) -> None:
        assets_dir = self.base / "outputs" / "assets"
        assets_dir.mkdir(parents=True)
        asset_one = assets_dir / "ASSET-001_draft.md"
        asset_two = assets_dir / "ASSET-002_draft.md"
        asset_one.write_bytes(b"asset one")
        asset_two.write_bytes(b"asset two")

        calendar_path = self.base / "outputs" / "calendar.csv"
        state_path = self.base / "state" / "engine_state.json"
        calendar_path.parent.mkdir(parents=True, exist_ok=True)
        state_path.parent.mkdir(parents=True, exist_ok=True)
        logger = logging.getLogger("rollback_accounting_test")

        original_unlink = Path.unlink

        def unlink_one(self_path: Path, *args: object, **kwargs: object) -> None:
            if self_path == asset_two:
                raise OSError("controlled asset rollback failure")
            original_unlink(self_path, *args, **kwargs)

        with mock.patch.object(Path, "unlink", unlink_one):
            report = _rollback_transaction(
                logger=logger,
                committed_new_assets=[asset_one, asset_two],
                calendar_csv_path=calendar_path,
                prior_calendar_bytes=b"prior calendar",
                state_file_path=state_path,
                prior_state_bytes=b"prior state",
            )

        self.assertEqual(report["rolled_back_asset_count"], 1)
        self.assertEqual(report["failed_rollback_asset_count"], 1)
        self.assertEqual(report["assets_still_present"], 1)
        self.assertTrue(asset_two.exists())
        self.assertFalse(asset_one.exists())

    def test_actual_os_replace_failure_rolls_back_and_preserves_existing_files(self) -> None:
        first = run_engine(self.input_1, self.config_path)
        assets_before = {
            p: p.read_bytes()
            for p in (self.base / "outputs" / "assets").iterdir()
            if p.is_file()
        }
        csv_before = (self.base / "outputs" / "calendar.csv").read_bytes()
        state_before = (self.base / "state" / "engine_state.json").read_bytes()

        input_2 = self.base / "long_input_2.md"
        input_2.write_text(
            "# Real Replacement Failure\nTest a controlled os.replace OSError.\n",
            encoding="utf-8",
        )

        original_replace = __import__("os").replace

        def replace_with_calendar_failure(source: str, destination: str) -> None:
            if Path(destination) == self.base / "outputs" / "calendar.csv":
                raise OSError("controlled os.replace failure")
            original_replace(source, destination)

        with mock.patch("src.engine.os.replace", side_effect=replace_with_calendar_failure):
            summary = run_engine(input_2, self.config_path, refresh=True)

        self.assertTrue(summary.recovered_from_failure)
        self.assertEqual(summary.committed_asset_count, 10)
        self.assertEqual(summary.rolled_back_asset_count, 10)
        self.assertEqual(summary.failed_rollback_asset_count, 0)
        self.assertEqual(summary.assets_still_present, 0)
        self.assertTrue(any("controlled os.replace failure" in warning for warning in summary.warnings))

        for asset_path, expected_bytes in assets_before.items():
            self.assertEqual(asset_path.read_bytes(), expected_bytes)
        self.assertEqual((self.base / "outputs" / "calendar.csv").read_bytes(), csv_before)
        self.assertEqual((self.base / "state" / "engine_state.json").read_bytes(), state_before)

    def test_evidence_paths_must_exist_and_utm_must_be_http_url(self) -> None:
        cfg = json.loads(self.config_path.read_text(encoding="utf-8"))

        rec = AssetRecord(
            asset_id="ASSET-998",
            platform="LinkedIn",
            format="Carousel",
            content_pillar="Creator Workflow Systems",
            hook="Test hook",
            caption="Test caption #CreatorWorkflow",
            cta="Explore the workflow",
            utm_link="https://www.incubrix.com/?utm_source=test",
            final_file_url=str(self.base / "missing_final.mp4"),
            source_file_url=str(self.base / "missing_source.psd"),
            source_input=str(self.input_1),
            rights_checked="Pending",
            ai_label_needed="Review Required",
            scheduled_date="2026-11-24",
            status="Ready",
            claim_verification_status="unverified_source_material",
        )

        status, issues = validate_asset(rec, cfg)

        self.assertNotEqual(status, "Ready")
        self.assertIn("Missing final_file_url/path for readiness", issues)
        self.assertIn("Missing source_file_url/path for readiness", issues)

        # Existing local evidence files must be accepted as evidence paths.
        final_file = self.base / "final.mp4"
        source_file = self.base / "source.psd"
        final_file.write_bytes(b"test final file")
        source_file.write_bytes(b"test source file")

        rec.final_file_url = str(final_file)
        rec.source_file_url = str(source_file)

        status, issues = validate_asset(rec, cfg)

        self.assertNotIn("Missing final_file_url/path for readiness", issues)
        self.assertNotIn("Missing source_file_url/path for readiness", issues)
        self.assertNotEqual(status, "Ready")  # Other readiness gates still apply.

        # UTM must be a real HTTP/HTTPS URL, not an arbitrary string.
        rec.utm_link = "not-a-url"
        status, issues = validate_asset(rec, cfg)

        self.assertIn("Invalid UTM link: not-a-url", issues)
        self.assertNotEqual(status, "Ready")


    def test_asset_quality_validation_blocks_unverified_ready_status(self) -> None:
        cfg = json.loads(self.config_path.read_text(encoding="utf-8"))
        rec = AssetRecord(
            asset_id="ASSET-999",
            platform="LinkedIn",
            format="Carousel",
            content_pillar="Creator Workflow Systems",
            hook="Test hook",
            caption="Test caption #CreatorWorkflow",
            cta="Explore the workflow",
            utm_link="https://www.incubrix.com/?utm_source=test",
            final_file_url="",
            source_file_url="",
            source_input=str(self.input_1),
            rights_checked="Pending",
            ai_label_needed="Review Required",
            scheduled_date="2026-11-24",
            status="Ready",
            claim_verification_status="unverified_source_material",
        )
        status, issues = validate_asset(rec, cfg)
        self.assertNotEqual(status, "Ready")
        self.assertTrue(len(issues) > 0)


if __name__ == "__main__":
    unittest.main()
