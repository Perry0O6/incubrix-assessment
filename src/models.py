"""Data models for the IncuBrix Option 2 content engine."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


# Exact 23 column names verified from worksheet 02_ASSETS in the official workbook.
WORKBOOK_02_ASSETS_COLUMNS: list[str] = [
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

VALID_STATUSES: set[str] = {"Draft", "Needs Review", "Ready", "Rejected"}
APPROVED_ASSET_FORMATS: frozenset[str] = frozenset({"Short video", "Carousel", "Graphic"})


@dataclass
class InputSection:
    """A structured section extracted from a long-form source input."""

    section_index: int
    heading: str
    body: str
    source_input: str
    has_unverified_claims: bool = True


@dataclass
class AssetRecord:
    """Represents a single content asset aligned to the 02_ASSETS workbook schema."""

    asset_id: str
    platform: str
    format: str
    content_pillar: str
    hook: str
    caption: str
    cta: str
    utm_link: str
    final_file_url: str = ""
    source_file_url: str = ""
    source_input: str = ""
    tools_used: str = ""
    rights_checked: str = "Pending"
    ai_label_needed: str = "Review Required"
    scheduled_date: str = ""
    test_published_url: str = ""
    impressions_or_views: str = ""
    engagement_rate: str = ""
    clicks: str = ""
    status: str = "Draft"
    notes: str = ""
    duplicate_check: str = ""
    completeness_check: str = ""
    # Internal metadata used for deduplication and validation (not exported as extra CSV columns)
    content_fingerprint: str = ""
    claim_verification_status: str = "unverified_source_material"
    validation_issues: list[str] = field(default_factory=list)

    def to_csv_row(self) -> dict[str, Any]:
        """Serialize strictly to the 23 official 02_ASSETS column names."""
        return {
            "asset_id": self.asset_id,
            "platform": self.platform,
            "format": self.format,
            "content_pillar": self.content_pillar,
            "hook": self.hook,
            "caption": self.caption,
            "cta": self.cta,
            "utm_link": self.utm_link,
            "final_file_url": self.final_file_url,
            "source_file_url": self.source_file_url,
            "source_input": self.source_input,
            "tools_used": self.tools_used,
            "rights_checked": self.rights_checked,
            "ai_label_needed": self.ai_label_needed,
            "scheduled_date": self.scheduled_date,
            "test_published_url": self.test_published_url,
            "impressions_or_views": self.impressions_or_views,
            "engagement_rate": self.engagement_rate,
            "clicks": self.clicks,
            "status": self.status,
            "notes": self.notes,
            "duplicate_check": self.duplicate_check,
            "completeness_check": self.completeness_check,
        }


@dataclass
class RunSummary:
    """Summary metrics for an engine execution."""

    run_type: str
    input_source: str
    input_size_chars: int
    items_produced: int
    items_needs_review: int
    items_draft: int
    items_ready: int
    items_rejected: int
    duplicates_removed: int
    total_assets_in_calendar: int
    runtime_minutes: float
    recovered_from_failure: bool = False
    warnings: list[str] = field(default_factory=list)
    committed_asset_count: int = 0
    rolled_back_asset_count: int = 0
    failed_rollback_asset_count: int = 0
    assets_still_present: int = 0
    temp_cleanup_failures: list[str] = field(default_factory=list)
    staging_cleanup_failures: list[str] = field(default_factory=list)
    staging_cleanup_succeeded: bool = True
