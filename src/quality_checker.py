"""Asset validation and readiness gatekeeping for the IncuBrix Option 2 engine."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Any
from urllib.parse import urlparse

from src.models import VALID_STATUSES, AssetRecord

HASHTAG_PATTERN = re.compile(r"#[A-Za-z][A-Za-z0-9_]*")
FORBIDDEN_FABRICATION_PATTERNS = [
    re.compile(r"\b\d+%\s+(more|increase|lift|growth|conversion|engagement)\b", re.IGNORECASE),
    re.compile(r"\b(testimonial|verified customer says|guaranteed \d+x)\b", re.IGNORECASE),
]


def _is_valid_url(value: str) -> bool:
    cleaned = value.strip()
    if not cleaned:
        return False

    parsed = urlparse(cleaned)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def _is_valid_evidence_url_or_path(value: str) -> bool:
    cleaned = value.strip()
    if not cleaned:
        return False

    if _is_valid_url(cleaned):
        return True

    # Local evidence must point to an existing file.
    try:
        return Path(cleaned).is_file()
    except (OSError, ValueError):
        return False


def validate_asset(record: AssetRecord, config: dict[str, Any]) -> tuple[str, list[str]]:
    """Validate an asset record and return (resolved_status, issues).

    Important gatekeeping rule:
    A draft is NEVER marked 'Ready' unless all core checks pass AND product claims
    are explicitly verified AND final/source evidence and rights checks are complete.
    """
    issues: list[str] = []
    platforms_cfg: dict[str, Any] = config.get("platforms", {})
    pillars_cfg: list[str] = config.get("content_pillars", [])

    # 1. Required fields
    required_text_fields = {
        "asset_id": record.asset_id,
        "platform": record.platform,
        "format": record.format,
        "content_pillar": record.content_pillar,
        "hook": record.hook,
        "caption": record.caption,
        "cta": record.cta,
        "utm_link": record.utm_link,
        "source_input": record.source_input,
    }
    for field_name, val in required_text_fields.items():
        if not str(val).strip():
            issues.append(f"Missing required field: {field_name}")

    # 2. Platform and format compatibility
    if record.platform not in platforms_cfg:
        issues.append(f"Unsupported platform '{record.platform}'")
    else:
        allowed_formats = platforms_cfg[record.platform].get("allowed_formats", [])
        if record.format not in allowed_formats:
            issues.append(
                f"Format '{record.format}' is not compatible with platform '{record.platform}' "
                f"(allowed: {', '.join(allowed_formats)})"
            )

    if pillars_cfg and record.content_pillar not in pillars_cfg:
        issues.append(f"Content pillar '{record.content_pillar}' not in configured pillars")

    # 3. Hashtags presence and platform limit
    hashtags = HASHTAG_PATTERN.findall(record.caption)
    if not hashtags:
        issues.append("Caption is missing hashtags")
    elif record.platform in platforms_cfg:
        max_tags = platforms_cfg[record.platform].get("max_hashtags")
        if isinstance(max_tags, int) and len(hashtags) > max_tags:
            issues.append(f"Too many hashtags ({len(hashtags)} > {max_tags}) for {record.platform}")

    # 4. UTM tracking link validation
    if record.utm_link and not _is_valid_url(record.utm_link):
        issues.append(f"Invalid UTM link: {record.utm_link}")
    elif record.utm_link and "utm_" not in record.utm_link:
        issues.append("UTM link missing utm_* query parameters")

    # 5. Brand voice & anti-fabrication / claim verification checks
    combined_copy = f"{record.hook} {record.caption} {record.cta}"
    for pattern in FORBIDDEN_FABRICATION_PATTERNS:
        if pattern.search(combined_copy):
            issues.append("Copy contains unverified metric/testimonial phrasing")

    claims_verified = record.claim_verification_status == "verified_in_product"
    if not claims_verified:
        issues.append("Unverified source claims require manual verification before 'Ready'")

    # 6. Rights & AI disclosure checks
    rights_ok = record.rights_checked.strip().lower() in {"yes", "verified", "cleared"}
    if not rights_ok:
        issues.append("Rights check not yet verified")

    ai_label_explicit = record.ai_label_needed.strip().lower() in {"yes", "no", "labelled", "not_needed"}
    if not ai_label_explicit:
        issues.append("AI label decision not explicitly set")

    # 7. Final file & editable source evidence required for 'Ready'
    has_final_file = _is_valid_evidence_url_or_path(record.final_file_url)
    has_source_file = _is_valid_evidence_url_or_path(record.source_file_url)
    if not has_final_file:
        issues.append("Missing final_file_url/path for readiness")
    if not has_source_file:
        issues.append("Missing source_file_url/path for readiness")

    # Determine status carefully
    requested_status = record.status if record.status in VALID_STATUSES else "Draft"
    if requested_status == "Rejected":
        return "Rejected", issues

    # In Milestone 1, drafts without full verification, rights clearance, and final/source files
    # stay 'Draft' (when clean draft structure) or 'Needs Review' (when issues exist), never 'Ready'.
    if requested_status == "Ready" and issues:
        return "Needs Review", issues

    if requested_status == "Ready" and not issues and claims_verified and rights_ok and has_final_file and has_source_file:
        return "Ready", issues

    # Distinguish pure draft from item needing review
    non_readiness_only_issues = [
        i
        for i in issues
        if i
        not in {
            "Unverified source claims require manual verification before 'Ready'",
            "Rights check not yet verified",
            "Missing final_file_url/path for readiness",
            "Missing source_file_url/path for readiness",
        }
    ]
    if non_readiness_only_issues:
        return "Needs Review", issues

    return "Draft", issues

