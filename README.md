# IncuBrix 2027 Growth Engineer (Option 2) — Content Engine (Milestone 1)

## Project Purpose
This repository contains the Milestone 1 foundation of the IncuBrix Option 2 social media content engine. It reads a long-form input file, extracts sections, generates at least 10 platform-specific content drafts across at least 3 platforms, validates basic fields and readiness rules, deduplicates repeated runs, supports non-destructive refresh on new inputs, logs errors/recovery, and exports `outputs/calendar.csv` matching the exact 23 columns of `02_ASSETS` in the official submission workbook.

## Requirements
- Python `3.12` (uses only the Python standard library; no third-party packages required for Milestone 1).
- No secrets, API keys, or passwords stored in code or configuration.

## Installation
1. Open Windows PowerShell in your project folder (`C:\Users\chpar\Documents\IncuBrix_Assessment`).
2. Ensure your Python `3.12` virtual environment (`.venv`) is activated:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   python --version
   ```

## One Clear Command to Run the Engine
```powershell
python -m src.engine --input inputs/sample_long_input.md
```

## How to Provide an Input
Pass any `.md` or `.txt` long-form file via `--input`:
```powershell
python -m src.engine --input path\to\your_input.md
```

## How Outputs Are Generated
- **Draft files**: Saved to `outputs/assets/` (`ASSET-XXX_draft.md`).
- **Calendar CSV**: Saved atomically to `outputs/calendar.csv` using the exact 23 columns of `02_ASSETS` (`asset_id` through `completeness_check`).
- **Engine state & logs**: Stored in `state/engine_state.json` and `logs/engine.log`.
- **Draft vs. Ready rule**: Generated items start as `Draft` or `Needs Review`—never `Ready`—until product claims are verified, final/source files exist, and rights/AI checks are completed.

## How Refresh Works
- Re-running the same input without `--refresh` detects the duplicate input and skips creating duplicate assets.
- Running with `--refresh` on a new input appends non-duplicate assets while preserving previously generated assets and earlier `calendar.csv` rows.

## Approved Asset Formats
The engine accepts only `Short video`, `Carousel`, and `Graphic`. Configuration is validated centrally; unsupported values such as `Post` produce a clear configuration error and prevent generation.

## Transaction Failure Injection Stages
For controlled rollback testing, the engine supports these stages:
- `after_first_asset`: simulates a failure immediately after the first staged new asset is copied into `outputs/assets`.
- `during_calendar_replace`: simulates a failure before `outputs/calendar.csv` is atomically replaced.
- `during_state_replace`: simulates a failure after `outputs/calendar.csv` is replaced but before `engine_state.json` is atomically replaced.

At each stage, the transaction attempts to remove newly committed assets and restore the previous calendar and state bytes while cleaning staged files.

## How Tests Are Run
```powershell
python -m unittest discover -s tests -v
```

## Limitations (Milestone 1 Scope)
- Milestone 1 is an engine foundation and demonstration only; it does **not** yet provide all 30+ final assessment assets, final edited media/source files, real product observations, competitor audit metrics, real-audience test results, or a completed workbook.
- Source text is treated as **unverified source material** until manually verified against the actual IncuBrix product.

## How to Reproduce the Demonstration
1. Run the normal engine command on `inputs/sample_long_input.md`.
2. Re-run the same command to observe duplicate-input protection.
3. Run with `--refresh` on a second input file to verify non-destructive addition.
4. Run with `--simulate-failure` to verify error logging and atomic preservation of existing state and `calendar.csv`.
