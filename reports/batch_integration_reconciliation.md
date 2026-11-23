# Executive Summary

The earlier `reports/final_30_assets_audit.csv` classified IB011–IB030 as missing because it searched the project workspace and expected production paths, while the Batch 2 and Batch 3 packages are in `C:\Users\chpar\Downloads` and have not been extracted into the project. They are **produced but not integrated**, not genuinely missing from the machine.

Read-only inspection found:

- The project contains only `content/production/batch_1_linkedin/`; it contains no Batch 2/3 production directory and no Batch 2/3 ZIP.
- Batch 2 is in two ZIP archives: `C:\Users\chpar\Downloads\batch_2_instagram.zip` and a later, different `C:\Users\chpar\Downloads\batch_2_instagram (1).zip`. Both contain IB011–IB020. The later archive includes the requested eight-slide IB017; the older version has six slides.
- Batch 3 is in `C:\Users\chpar\Downloads\batch_3_youtube_shorts.zip` and contains IB021–IB030.
- The ZIPs opened and every entry was read/decompressed without an error. Media files have expected MP4/PNG signatures. This does not independently verify video codec, duration, resolution, or audio audibility.
- Workbook rows for IB011–IB030 have blank `final_file_url` and `source_file_url` fields. Thus they do not contain populated paths pointing to nonexistent files; they lack the paths needed to integrate the packages.
- The earlier audit CSV has a structurally valid 18-column header and parses as 30 rows. Its `video_codec`, `audio_stream`, and `audio_is_audible` headers are in the correct positions. The Batch 2/3 `FALSE` media/source values describe the absent project-root files, not the contents of archives outside the project. The CSV has no archive-existence column.

**Classification:** Batch 2 and Batch 3 are **B: produced but not integrated**, and **D: present in ZIP archives but not extracted**. Some produced format and content-pillar assignments also conflict with the content matrix and workbook (**C: mapping conflict**). No evidence supports classifying these assets as genuinely missing (**A**).

# Batch 1 Location and Status

Batch 1 is present in the project at `content/production/batch_1_linkedin/`. Its assets IB001–IB010 have local media and editable sources referenced by the workbook. The Batch 1 files are not inside the Batch 2/3 archives. The `incubrix_milestone1_v4.zip` in the project is an M1 source-code archive, not a content production package; `workbook_review.zip` contains workbook/review materials, not Batch 2/3 assets.

# Batch 2 Location and Status

Two distinct Batch 2 packages are present outside the project:

| Archive | Modified (UTC) | Size | Entries | IDs | Readability |
|---|---|---:|---:|---|---|
| `C:\Users\chpar\Downloads\batch_2_instagram.zip` | 2026-11-22 03:28:28 | 4,348,593 bytes | 163 | IB011–IB020 | All entries opened and read without an error |
| `C:\Users\chpar\Downloads\batch_2_instagram (1).zip` | 2026-11-22 03:35:28 | 4,647,691 bytes | 171 | IB011–IB020 | All entries opened and read without an error |

Both contain a Batch 2 README, a ten-row `batch_2_content.csv`, authored content, visuals, video/source materials, and editable files. The later archive adds eight entries, all for IB017 slides 7–8: two PNGs, two SVGs, two export PNGs, and two additional editable SVGs. No entries were removed; 27 common entries differ in uncompressed length. The two archives are not interchangeable. The later archive is the only one that contains an eight-slide IB017, but the project has no record declaring which archive is authoritative.

The newer manifest maps IB011–IB015 to videos, IB016–IB018 to carousels, and IB019–IB020 to graphics. This differs from the content matrix/workbook for IB012, IB014, IB017, IB018, IB019, and IB020. Its IB017 media/source paths cover eight slides, but its `visual_direction` still says “6-slide carousel.” The package README likewise still describes IB017 as a six-slide carousel.

The newer ZIP contains 10 MP4 files representing five manifest video assets (the package contains duplicate/export copies), 44 PNGs, and 59 SVGs. MP4 and PNG file signatures checked successfully. This confirms readable media payloads, not that videos decode correctly or satisfy intended technical properties.

# Batch 3 Location and Status

The Batch 3 package is at `C:\Users\chpar\Downloads\batch_3_youtube_shorts.zip` (5,377,649 bytes; modified 2026-11-22 03:42:50 UTC). It opens with 194 entries covering exactly IB021–IB030. Every entry was opened and read without an error. Its README, ten-row `batch_3_content.csv`, per-asset content, video/project materials, editable SVGs, captions, transcripts, voiceover text, and build script are inside the archive.

The manifest maps each asset to `exports/IBnnn.mp4` and `videos/IBnnn/project_spec.json`; source/editable material also exists in the `editable_sources/` and `videos/IBnnn/visual_assets/source/` package paths. The archive has 20 MP4 entries (an export and a video-folder copy for each ID), 60 SVGs, 30 PNGs, and ten SRT files. MP4 and PNG signatures checked successfully. The manifest lists durations from 26 to 32 seconds and marks all ten assets `Draft`; those duration values are manifest values, not independent probing results.

The README explicitly says the MP4 audio tracks use silent AAC pending recorded/cleared voiceover mixing. No local `ffprobe`, `ffmpeg`, or `mediainfo` tool was available, so codec, dimensions, duration, track contents, and audibility were not independently probed or listened to. Do not treat the README or a valid MP4 signature as an audio or video quality test.

The Batch 3 manifest assigns all ten assets the format `YouTube Short`, while the content matrix and workbook assign IB025, IB026, IB027, and IB029 the format `Graphic`. Pillar conflicts also exist: the manifest and matrix differ for IB025, IB027, IB028, and IB030.

# Expected vs Actual Directory Structure

The project currently has:

```text
content/production/
└── batch_1_linkedin/
    └── ...
```

The expected integration destinations, inferred from the existing batch naming convention, are:

```text
content/production/
├── batch_2_instagram/
│   └── package content from batch_2_instagram.zip
└── batch_3_youtube_shorts/
    └── package content from batch_3_youtube_shorts.zip
```

The actual Batch 2/3 files remain under `C:\Users\chpar\Downloads` inside ZIP archives whose internal roots are respectively `batch_2_instagram/` and `batch_3_youtube_shorts/`. Neither archive is currently in the project, and neither package has been extracted there. The internal Batch 2/3 manifest paths are relative to their package roots, not paths that resolve from the project root.

# Workbook Path Mismatches

The official workbook’s `02_ASSETS` headers include `final_file_url` and `source_file_url` (columns I and J). Both cells are blank for every row IB011–IB030. The content matrix has no media/source path columns. Therefore:

- No populated workbook media/source path for IB011–IB030 points to a nonexistent file; those workbook paths are empty.
- The files and source materials do exist inside the ZIPs, but a workbook consumer cannot reach them through the current blank cells.
- Batch 2 provides `final_media_path` and `source_file_path` values relative to its ZIP root. Batch 3 provides `export_path` and `source_path` values relative to its ZIP root. These have not been converted to project-root-relative workbook paths.
- Batch 1’s populated workbook mappings are local. This reconciliation found no reason to classify the Batch 2/3 issue as broken populated paths; it is missing path integration.

The prior audit CSV has the requested header structure: 18 columns, with `video_codec` at column 9, `audio_stream` at column 10, and `audio_is_audible` at column 11. It imports as 30 rows with 30 unique IDs. Those headers are not malformed, and the quoted IB017 format cell parses as one field. `UNKNOWN` values are syntactically valid, though the CSV is incomplete as an inventory of files outside the workspace: it has no `zip_exists` or archive-path fields.

# Missing vs Unintegrated Assets

| Classification | Finding |
|---|---|
| A — Genuinely missing | **Not established for IB011–IB030.** Each ID is present in the matching external archive; each has packaged media and editable source material. |
| B — Produced but not integrated | **Yes, IB011–IB030.** The packages are outside the project root, and workbook media/source path fields are blank. |
| C — Present but incorrectly mapped | **Yes, in planning metadata.** Batch 2 format conflicts affect IB012, IB014, IB017, IB018, IB019, and IB020. Batch 3 format conflicts affect IB025, IB026, IB027, and IB029. Pillar mismatches are also listed above. |
| D — Present in ZIP but not extracted | **Yes, IB011–IB030.** Both batches are still packaged in Downloads ZIP files. |

These are integration findings, not publication approval. All assets remain Draft. Batch 3’s package documentation says the AAC tracks are silent, so those videos require recorded/cleared voiceover before any audio-dependent publication approval.

# Exact Integration Requirements

1. Select and record the authoritative Batch 2 archive. The later `(1)` archive contains eight-slide IB017; the earlier archive has six slides. The later archive’s CSV/README still says six slides, so reconcile that metadata with the eight PNG and SVG slide pairs.
2. Resolve the format assignments against an approved source of truth before writing workbook paths: Batch 2 differs on IB012, IB014, IB017, IB018, IB019, and IB020; Batch 3 differs on IB025, IB026, IB027, and IB029.
3. Reconcile the Batch 2 and Batch 3 content-pillar labels with the matrix/workbook. Batch 2 mismatches: IB012, IB014, IB015, IB017, IB018, IB019, IB020. Batch 3 mismatches: IB025, IB027, IB028, IB030.
4. Integrate the selected package roots under `content/production/` without introducing an accidental extra nested batch folder. Preserve the package’s content, export, caption, editable-source, project-spec, and build-script structure.
5. Populate workbook `final_file_url` and `source_file_url` from the selected manifests, using project-root-relative paths and pointing to actual packaged exports and editable sources. Validate every mapped path after integration.
6. Reconcile the audit CSV’s `media_exists` and `editable_source_exists` against integrated project paths; retain a distinction between an absent project-root file and an archive-contained file. Keep all statuses Draft and audio evidence unresolved until actual media and audio are reviewed.

# Asset-Level Reconciliation

`expected_path` for Batch 2/3 shows the intended project batch directory inferred from the project convention; the workbook path cells are currently blank. `actual_path` identifies the archive and representative manifest media/source paths. In archive paths, `!/` separates the ZIP file from its internal member path. For Batch 2, the listed common media paths occur in both ZIP versions; IB017 specifically points to the later `(1)` archive.

| asset_id | batch | expected_path | actual_path | media_exists | editable_source_exists | zip_exists | integration_status | issue |
|---|---|---|---|---|---|---|---|---|
| IB001 | 1 | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB001/` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB001/slide_01..06.png` and corresponding `.svg` files | Yes | Yes | No | Integrated in project | Draft; workbook path resolves locally |
| IB002 | 1 | `content/production/batch_1_linkedin/videos/IB002/` | `content/production/batch_1_linkedin/videos/IB002/visual_assets/final/IB002_final.mp4`; source `visual_assets/source/project_spec.json` and `scene_*.svg` | Yes | Yes | No | Integrated in project | Draft; local video technical/audio checks remain separate |
| IB003 | 1 | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB003/` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB003/final.png` and `source.svg` | Yes | Yes | No | Integrated in project | Draft; workbook path resolves locally |
| IB004 | 1 | `content/production/batch_1_linkedin/videos/IB004/` | `content/production/batch_1_linkedin/videos/IB004/visual_assets/final/IB004_final.mp4`; source `visual_assets/source/project_spec.json` and `scene_*.svg` | Yes | Yes | No | Integrated in project | Draft; local video technical/audio checks remain separate |
| IB005 | 1 | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB005/` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB005/slide_01..07.png` and corresponding `.svg` files | Yes | Yes | No | Integrated in project | Draft; workbook path resolves locally |
| IB006 | 1 | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB006/` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB006/final.png` and `source.svg` | Yes | Yes | No | Integrated in project | Draft; workbook path resolves locally |
| IB007 | 1 | `content/production/batch_1_linkedin/videos/IB007/` | `content/production/batch_1_linkedin/videos/IB007/visual_assets/final/IB007_final.mp4`; source `visual_assets/source/project_spec.json` and `scene_*.svg` | Yes | Yes | No | Integrated in project | Draft; local video technical/audio checks remain separate |
| IB008 | 1 | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB008/` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB008/slide_01..06.png` and corresponding `.svg` files | Yes | Yes | No | Integrated in project | Draft; workbook path resolves locally |
| IB009 | 1 | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB009/` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB009/final.png` and `source.svg` | Yes | Yes | No | Integrated in project | Draft; workbook path resolves locally |
| IB010 | 1 | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB010/` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB010/final.png` and `source.svg` | Yes | Yes | No | Integrated in project | Draft; workbook path resolves locally |
| IB011 | 2 | `content/production/batch_2_instagram/` (workbook blank) | `Downloads\batch_2_instagram.zip!/batch_2_instagram/videos/IB011/visual_assets/final/IB011_final.mp4`; project spec/SVG sources | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Workbook path blank; matrix format matches |
| IB012 | 2 | `content/production/batch_2_instagram/` (workbook blank) | `Downloads\batch_2_instagram.zip!/batch_2_instagram/videos/IB012/visual_assets/final/IB012_final.mp4`; project spec/SVG sources | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Package video conflicts with matrix/workbook Carousel |
| IB013 | 2 | `content/production/batch_2_instagram/` (workbook blank) | `Downloads\batch_2_instagram.zip!/batch_2_instagram/videos/IB013/visual_assets/final/IB013_final.mp4`; project spec/SVG sources | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Workbook path blank; matrix format matches |
| IB014 | 2 | `content/production/batch_2_instagram/` (workbook blank) | `Downloads\batch_2_instagram.zip!/batch_2_instagram/videos/IB014/visual_assets/final/IB014_final.mp4`; project spec/SVG sources | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Package video conflicts with matrix/workbook Graphic |
| IB015 | 2 | `content/production/batch_2_instagram/` (workbook blank) | `Downloads\batch_2_instagram.zip!/batch_2_instagram/videos/IB015/visual_assets/final/IB015_final.mp4`; project spec/SVG sources | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Workbook path blank; matrix format matches |
| IB016 | 2 | `content/production/batch_2_instagram/` (workbook blank) | `Downloads\batch_2_instagram.zip!/batch_2_instagram/carousels/IB016/slide_01..06.png` and `.svg` | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Workbook path blank; matrix format matches |
| IB017 | 2 | `content/production/batch_2_instagram/` (workbook blank) | Newer ZIP: `.../carousels/IB017/slide_01..08.png` and `.svg`; editable slide sources included | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Eight slides exist only in newer ZIP; matrix says Short video; manifest visual direction says six slides |
| IB018 | 2 | `content/production/batch_2_instagram/` (workbook blank) | `Downloads\batch_2_instagram.zip!/batch_2_instagram/carousels/IB018/slide_01..06.png` and `.svg` | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Package carousel conflicts with matrix/workbook Graphic |
| IB019 | 2 | `content/production/batch_2_instagram/` (workbook blank) | `Downloads\batch_2_instagram.zip!/batch_2_instagram/graphics/IB019/final.png` and `source.svg` | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Package graphic conflicts with matrix/workbook Short video |
| IB020 | 2 | `content/production/batch_2_instagram/` (workbook blank) | `Downloads\batch_2_instagram.zip!/batch_2_instagram/graphics/IB020/final.png` and `source.svg` | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Package graphic conflicts with matrix/workbook Carousel |
| IB021 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB021.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Draft; README reports silent AAC; no independent probe |
| IB022 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB022.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Draft; README reports silent AAC; no independent probe |
| IB023 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB023.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Draft; README reports silent AAC; no independent probe |
| IB024 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB024.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Draft; README reports silent AAC; no independent probe |
| IB025 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB025.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Package YouTube Short conflicts with matrix/workbook Graphic; pillar differs |
| IB026 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB026.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Package YouTube Short conflicts with matrix/workbook Graphic |
| IB027 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB027.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Package YouTube Short conflicts with matrix/workbook Graphic; pillar differs |
| IB028 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB028.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Draft; package pillar differs from matrix |
| IB029 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB029.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Package YouTube Short conflicts with matrix/workbook Graphic |
| IB030 | 3 | `content/production/batch_3_youtube_shorts/` (workbook blank) | `Downloads\batch_3_youtube_shorts.zip!/batch_3_youtube_shorts/exports/IB030.mp4`; project spec and scene SVGs | Yes, in ZIP | Yes, in ZIP | Yes | Packaged outside project | Draft; package pillar differs from matrix |

# Recommended Next Step

Before any integration, designate the authoritative Batch 2 ZIP (the later archive contains IB017’s extra slides), resolve the Batch 2/3 format and pillar conflicts with the approved matrix, and correct the IB017 slide-count description. Then extract the chosen package roots under `content/production/`, map their actual media and editable-source paths into the workbook, and rerun path and asset reconciliation. Keep all assets Draft; address the documented silent Batch 3 audio and perform independent media verification before publication.
