"""Configuration loader and validator for the IncuBrix Option 2 content engine."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.models import APPROVED_ASSET_FORMATS


class ConfigError(ValueError):
    """Raised when configuration is missing or invalid."""


def load_config(config_path: str | Path) -> dict[str, Any]:
    """Load and validate JSON configuration from disk."""
    path = Path(config_path)
    if not path.exists() or not path.is_file():
        raise ConfigError(f"Configuration file not found: {path}")

    try:
        raw_text = path.read_text(encoding="utf-8")
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ConfigError(f"Invalid JSON in configuration file {path}: {exc}") from exc
    except OSError as exc:
        raise ConfigError(f"Unable to read configuration file {path}: {exc}") from exc

    if not isinstance(data, dict):
        raise ConfigError("Top-level configuration must be a JSON object.")

    brand_name = str(data.get("brand_name", "")).strip()
    if not brand_name:
        raise ConfigError("Configuration missing required 'brand_name'.")

    pillars = data.get("content_pillars")
    if not isinstance(pillars, list) or not (4 <= len(pillars) <= 6):
        raise ConfigError("Configuration 'content_pillars' must be a list of 4 to 6 pillars.")

    platforms = data.get("platforms")
    if not isinstance(platforms, dict) or len(platforms) < 3:
        raise ConfigError("Configuration 'platforms' must define at least 3 platforms.")

    for plat_name, plat_cfg in platforms.items():
        if not isinstance(plat_cfg, dict):
            raise ConfigError(f"Platform config for '{plat_name}' must be an object.")
        allowed = plat_cfg.get("allowed_formats")
        if not isinstance(allowed, list) or not allowed:
            raise ConfigError(f"Platform '{plat_name}' must specify non-empty 'allowed_formats'.")
        if not all(isinstance(fmt, str) for fmt in allowed):
            raise ConfigError(
                f"Platform '{plat_name}' allowed_formats must contain only strings."
            )
        unsupported_formats = sorted(set(allowed) - APPROVED_ASSET_FORMATS)
        if unsupported_formats:
            unsupported = ", ".join(repr(fmt) for fmt in unsupported_formats)
            approved = ", ".join(sorted(APPROVED_ASSET_FORMATS))
            raise ConfigError(
                f"Unsupported asset format(s) for platform '{plat_name}': {unsupported}. "
                f"Approved formats are: {approved}."
            )

    utm_cfg = data.get("utm_config")
    if not isinstance(utm_cfg, dict) or not str(utm_cfg.get("base_url", "")).strip():
        raise ConfigError("Configuration 'utm_config.base_url' is required.")

    paths_cfg = data.get("paths")
    if not isinstance(paths_cfg, dict):
        raise ConfigError("Configuration 'paths' section is required.")

    for key in ("assets_dir", "calendar_csv", "state_file", "log_file"):
        if not str(paths_cfg.get(key, "")).strip():
            raise ConfigError(f"Configuration missing required path '{key}'.")

    return data
