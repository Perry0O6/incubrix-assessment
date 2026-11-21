"""Atomic state persistence, deduplication, and refresh support for the IncuBrix engine."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
from pathlib import Path
from typing import Any

from src.models import AssetRecord


def compute_content_fingerprint(
    platform: str,
    fmt: str,
    pillar: str,
    hook: str,
    caption: str,
    cta: str,
) -> str:
    """Create a deterministic SHA-256 fingerprint for deduplicating generated drafts."""
    normalized = "|".join(
        part.strip().lower()
        for part in (platform, fmt, pillar, hook, caption, cta)
    )
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:16]


def compute_input_digest(text: str) -> str:
    """Compute a deterministic digest of normalized input text."""
    normalized = "\n".join(line.strip() for line in text.strip().splitlines() if line.strip())
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:16]


def atomic_write_text(
    target_path: str | Path,
    content: str,
    encoding: str = "utf-8",
    cleanup_failures: list[str] | None = None,
) -> None:
    """Write text atomically using a temporary file in the same directory and os.replace."""
    target = Path(target_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp_", suffix=".part", dir=str(target.parent))
    try:
        with os.fdopen(fd, "w", encoding=encoding, newline="") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, target)
    except Exception:
        if os.path.exists(tmp_name):
            try:
                os.remove(tmp_name)
            except OSError as cleanup_exc:
                message = f"Temporary file cleanup failed for '{tmp_name}': {cleanup_exc}"
                if cleanup_failures is not None:
                    cleanup_failures.append(message)
        raise


def atomic_write_bytes(
    target_path: str | Path,
    data: bytes,
    cleanup_failures: list[str] | None = None,
) -> None:
    """Write raw bytes atomically using a temporary file in the same directory and os.replace."""
    target = Path(target_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp_", suffix=".part", dir=str(target.parent))
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, target)
    except Exception:
        if os.path.exists(tmp_name):
            try:
                os.remove(tmp_name)
            except OSError as cleanup_exc:
                message = f"Temporary file cleanup failed for '{tmp_name}': {cleanup_exc}"
                if cleanup_failures is None:
                    cleanup_failures = []
                cleanup_failures.append(message)
        raise


class StateStore:
    """Manages engine state across runs, supporting deduplication and non-destructive refresh."""

    def __init__(self, state_path: str | Path) -> None:
        self.state_path = Path(state_path)
        self.data: dict[str, Any] = {
            "processed_inputs": [],
            "seen_fingerprints": [],
            "assets": [],
        }

    def load(self) -> dict[str, Any]:
        """Load state from disk if present; raise ValueError if JSON is corrupted."""
        if not self.state_path.exists():
            return self.data

        raw = self.state_path.read_text(encoding="utf-8")
        parsed = json.loads(raw)
        if not isinstance(parsed, dict):
            raise ValueError("Engine state file must contain a JSON object.")

        self.data = {
            "processed_inputs": list(parsed.get("processed_inputs", [])),
            "seen_fingerprints": list(parsed.get("seen_fingerprints", [])),
            "assets": list(parsed.get("assets", [])),
        }
        return self.data

    def serialize_json(self) -> str:
        """Serialize current state dictionary to formatted JSON text."""
        return json.dumps(self.data, indent=2, ensure_ascii=False) + "\n"

    def save_atomic(self) -> None:
        """Atomically persist current state to disk."""
        atomic_write_text(self.state_path, self.serialize_json(), encoding="utf-8")

    def has_input_digest(self, digest: str) -> bool:
        """Check whether an identical normalized input has already been processed."""
        return any(entry.get("digest") == digest for entry in self.data["processed_inputs"])

    def record_input_digest(self, digest: str, source_label: str, run_type: str) -> None:
        """Record processed input metadata."""
        self.data["processed_inputs"].append(
            {
                "digest": digest,
                "source_label": source_label,
                "run_type": run_type,
            }
        )

    def has_fingerprint(self, fingerprint: str) -> bool:
        """Check whether an asset with the same content fingerprint already exists."""
        seen = set(self.data["seen_fingerprints"])
        if fingerprint in seen:
            return True
        return any(item.get("content_fingerprint") == fingerprint for item in self.data["assets"])

    def next_asset_id(self) -> str:
        """Generate the next sequential unique asset ID (e.g., ASSET-001)."""
        existing_ids = {
            str(item.get("asset_id", ""))
            for item in self.data["assets"]
            if str(item.get("asset_id", "")).strip()
        }
        counter = len(existing_ids) + 1
        while True:
            candidate = f"ASSET-{counter:03d}"
            if candidate not in existing_ids:
                return candidate
            counter += 1

    def add_asset(self, record: AssetRecord) -> None:
        """Append a new asset record to state."""
        if not record.content_fingerprint:
            record.content_fingerprint = compute_content_fingerprint(
                record.platform,
                record.format,
                record.content_pillar,
                record.hook,
                record.caption,
                record.cta,
            )
        self.data["seen_fingerprints"].append(record.content_fingerprint)
        self.data["assets"].append(
            {
                **record.to_csv_row(),
                "content_fingerprint": record.content_fingerprint,
                "claim_verification_status": record.claim_verification_status,
                "validation_issues": list(record.validation_issues),
            }
        )

    def all_assets(self) -> list[dict[str, Any]]:
        """Return all stored asset dictionaries in order."""
        return list(self.data["assets"])
