# Batch Integration Report

**Scope:** Integration of Batch 2 (IB011–IB020) and Batch 3 (IB021–IB030) into the existing IncuBrix project.  
**State:** Integration and file-level validation complete. All assets remain Draft.

## 1. Integration summary

- Extracted Batch 2 (171 files) to `content/production/batch_2_instagram/` and Batch 3 (194 files) to `content/production/batch_3_youtube_shorts/`.
- The original ZIP archives remain in Downloads and were not altered:
  - Batch 2 SHA-256: `29F4073718B31D1A4EC39C0992A29245CD12CF09B323130C244A6E9F469FC5AC`
  - Batch 3 SHA-256: `ACE95BA0F76C70D2F93AB0B5DA113D5EA489D80A7E12E134FDE7B66A7A0B8B72`
- No destination collisions were found before extraction. No Batch 1 production files were changed.
- The project now has a Markdown content source and workbook record for every ID IB001–IB030.
- The populated workbook now has local media and editable-source paths for all 30 assets. Every referenced file exists; all paths are project-root-relative.
- Workbook statuses remain Draft for all 30 assets. No publication metrics, test results, or unverified production-tool attribution were added.
- Batch 2's factual manifest metadata was corrected for canonical format labels, IB017's eight-slide count, and measured exported-video durations. Batch 3's format labels were normalized to `Short video`.
- The content matrix remains the planning authority. Production-vs-plan format and pillar conflicts are reported below rather than silently changing the content strategy.

## 2. Batch 2 integration details

Integrated package root: `content/production/batch_2_instagram/`

- 10 asset Markdown files: `content/IB011.md` through `content/IB020.md`.
- 10 manifest rows in `batch_2_content.csv`; all IDs are unique.
- 5 rendered MP4s, 3 carousels, and 2 single-image graphics are present in the package.
- The carousel slide inventories are IB016 (6), IB017 (8), and IB018 (6). IB017 has eight PNG slides and eight corresponding SVG files. Its batch manifest and README now state eight slides.
- Each of IB011–IB015 has a `captions.srt` and supporting captions, script, storyboard, voiceover, and README files. Editable visual sources include a project specification and three scene SVGs, with a second project-spec copy in `editable_sources/`.
- IB016–IB018 have matching slide PNG/SVG sets; IB019–IB020 have final PNGs and editable SVGs.
- The five video exports are 1080×1920 H.264 MP4s with AAC audio tracks. Measured durations are IB011 25.98s, IB012 31.97s, IB013 33.97s, IB014 39.98s, and IB015 39.98s. Each is under 60 seconds.
- The CSV's duration descriptions now use the measured whole-second values: IB011 26s, IB012 32s, IB013 34s, IB014 40s, and IB015 40s. The per-video `project_spec.json` files were not changed; their planned `duration_sec` values remain 28, 32, 35, 40, and 42 seconds respectively. The difference between target duration and rendered duration is noted rather than editing the source project specifications.
- All 10 Batch 2 records remain Draft. Video audio tracks were found at the container level, but actual audibility was not tested.

## 3. Batch 3 integration details

Integrated package root: `content/production/batch_3_youtube_shorts/`

- 10 asset Markdown files: `content/IB021.md` through `content/IB030.md`.
- 10 manifest rows in `batch_3_content.csv`; IDs and UTM content IDs are unique. Format labels are normalized to `Short video`.
- The package contains 10 final exports, 10 per-asset project folders, 10 caption files, 10 transcripts, 10 voiceover scripts, 10 storyboards, project specifications, scene SVGs, and the shared build script at `editable_sources/build_batch3_youtube_shorts.py`.
- All 10 final exports are 1080×1920 H.264 MP4s under 60 seconds with AAC audio tracks. Measured durations are IB021 25.98s, IB022 29.98s, IB023 27.98s, IB024 31.97s, and IB025–IB030 31.97s each. The corresponding project specifications declare 26, 30, 28, or 32 seconds, consistent with the measured duration to the nearest second.
- The Batch 3 README identifies the AAC tracks as silent pending voiceover mixing. The audio stream is present, but audible signal was not decoded or listened to; do not treat stream presence as proof of audible audio.
- All 10 Batch 3 records remain Draft. The workbook's editable-source links cover each asset's project specification and three scene SVGs. Associated captions, scripts, storyboards, transcripts, voiceover files, and the shared build script are included in the package, under each asset's `videos/IBxxx/` folder and `editable_sources/`, but are not all repeated in the workbook source-path cell.

## 4. IB001–IB030 inventory

All paths below are relative to the project root. Slide ranges denote each numbered file in the inclusive range; all referenced files were individually resolved during path validation. “Workbook format” is the planning format retained in `02_ASSETS`; “delivered media” describes the files actually mapped.

| ID | Batch / platform | Workbook format | Delivered media | Content Markdown | Workbook media path(s) | Workbook editable-source path(s) | Status |
|---|---|---|---|---|---|---|---|
| IB001 | 1 / LinkedIn | Carousel | 6-slide carousel | `content/production/batch_1_linkedin/batch_1_linkedin/IB001.md` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB001/slide_01.png–slide_06.png` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB001/slide_01.svg–slide_06.svg` | Draft |
| IB002 | 1 / LinkedIn | Short video | MP4 | `content/production/batch_1_linkedin/batch_1_linkedin/IB002.md` | `content/production/batch_1_linkedin/videos/IB002/visual_assets/final/IB002_final.mp4` | `content/production/batch_1_linkedin/videos/IB002/{captions.srt,captions.txt,README.md,script.md,storyboard.csv,voiceover.txt}` and `.../visual_assets/source/scene_01.svg–scene_05.svg` | Draft |
| IB003 | 1 / LinkedIn | Graphic | PNG graphic | `content/production/batch_1_linkedin/batch_1_linkedin/IB003.md` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB003/final.png` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB003/source.svg` | Draft |
| IB004 | 1 / LinkedIn | Short video | MP4 | `content/production/batch_1_linkedin/batch_1_linkedin/IB004.md` | `content/production/batch_1_linkedin/videos/IB004/visual_assets/final/IB004_final.mp4` | `content/production/batch_1_linkedin/videos/IB004/{captions.srt,captions.txt,README.md,script.md,storyboard.csv,voiceover.txt}` and `.../visual_assets/source/scene_01.svg–scene_04.svg` | Draft |
| IB005 | 1 / LinkedIn | Carousel | 7-slide carousel | `content/production/batch_1_linkedin/batch_1_linkedin/IB005.md` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB005/slide_01.png–slide_07.png` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB005/slide_01.svg–slide_07.svg` | Draft |
| IB006 | 1 / LinkedIn | Graphic | PNG graphic | `content/production/batch_1_linkedin/batch_1_linkedin/IB006.md` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB006/final.png` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB006/source.svg` | Draft |
| IB007 | 1 / LinkedIn | Short video | MP4 | `content/production/batch_1_linkedin/batch_1_linkedin/IB007.md` | `content/production/batch_1_linkedin/videos/IB007/visual_assets/final/IB007_final.mp4` | `content/production/batch_1_linkedin/videos/IB007/{captions.srt,captions.txt,README.md,script.md,storyboard.csv,voiceover.txt}` and `.../visual_assets/source/scene_01.svg–scene_04.svg` | Draft |
| IB008 | 1 / LinkedIn | Carousel | 6-slide carousel | `content/production/batch_1_linkedin/batch_1_linkedin/IB008.md` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB008/slide_01.png–slide_06.png` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB008/slide_01.svg–slide_06.svg` | Draft |
| IB009 | 1 / LinkedIn | Graphic | PNG graphic | `content/production/batch_1_linkedin/batch_1_linkedin/IB009.md` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB009/final.png` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB009/source.svg` | Draft |
| IB010 | 1 / LinkedIn | Graphic | PNG graphic | `content/production/batch_1_linkedin/batch_1_linkedin/IB010.md` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB010/final.png` | `content/production/batch_1_linkedin/batch_1_linkedin/visuals/IB010/source.svg` | Draft |
| IB011 | 2 / Instagram | Short video | MP4 | `content/production/batch_2_instagram/content/IB011.md` | `content/production/batch_2_instagram/videos/IB011/visual_assets/final/IB011_final.mp4` | `content/production/batch_2_instagram/videos/IB011/visual_assets/source/{project_spec.json,scene_01.svg–scene_03.svg}` and `content/production/batch_2_instagram/editable_sources/IB011_project_spec.json` | Draft |
| IB012 | 2 / Instagram | Carousel | MP4 video | `content/production/batch_2_instagram/content/IB012.md` | `content/production/batch_2_instagram/videos/IB012/visual_assets/final/IB012_final.mp4` | `content/production/batch_2_instagram/videos/IB012/visual_assets/source/{project_spec.json,scene_01.svg–scene_03.svg}` and `content/production/batch_2_instagram/editable_sources/IB012_project_spec.json` | Draft |
| IB013 | 2 / Instagram | Short video | MP4 | `content/production/batch_2_instagram/content/IB013.md` | `content/production/batch_2_instagram/videos/IB013/visual_assets/final/IB013_final.mp4` | `content/production/batch_2_instagram/videos/IB013/visual_assets/source/{project_spec.json,scene_01.svg–scene_03.svg}` and `content/production/batch_2_instagram/editable_sources/IB013_project_spec.json` | Draft |
| IB014 | 2 / Instagram | Graphic | MP4 video | `content/production/batch_2_instagram/content/IB014.md` | `content/production/batch_2_instagram/videos/IB014/visual_assets/final/IB014_final.mp4` | `content/production/batch_2_instagram/videos/IB014/visual_assets/source/{project_spec.json,scene_01.svg–scene_03.svg}` and `content/production/batch_2_instagram/editable_sources/IB014_project_spec.json` | Draft |
| IB015 | 2 / Instagram | Short video | MP4 | `content/production/batch_2_instagram/content/IB015.md` | `content/production/batch_2_instagram/videos/IB015/visual_assets/final/IB015_final.mp4` | `content/production/batch_2_instagram/videos/IB015/visual_assets/source/{project_spec.json,scene_01.svg–scene_03.svg}` and `content/production/batch_2_instagram/editable_sources/IB015_project_spec.json` | Draft |
| IB016 | 2 / Instagram | Carousel | 6-slide carousel | `content/production/batch_2_instagram/content/IB016.md` | `content/production/batch_2_instagram/carousels/IB016/slide_01.png–slide_06.png` | `content/production/batch_2_instagram/editable_sources/IB016_slide_01.svg–IB016_slide_06.svg` | Draft |
| IB017 | 2 / Instagram | Short video | 8-slide carousel | `content/production/batch_2_instagram/content/IB017.md` | `content/production/batch_2_instagram/carousels/IB017/slide_01.png–slide_08.png` | `content/production/batch_2_instagram/editable_sources/IB017_slide_01.svg–IB017_slide_08.svg` | Draft |
| IB018 | 2 / Instagram | Graphic | 6-slide carousel | `content/production/batch_2_instagram/content/IB018.md` | `content/production/batch_2_instagram/carousels/IB018/slide_01.png–slide_06.png` | `content/production/batch_2_instagram/editable_sources/IB018_slide_01.svg–IB018_slide_06.svg` | Draft |
| IB019 | 2 / Instagram | Short video | PNG graphic | `content/production/batch_2_instagram/content/IB019.md` | `content/production/batch_2_instagram/graphics/IB019/final.png` | `content/production/batch_2_instagram/editable_sources/IB019_source.svg` | Draft |
| IB020 | 2 / Instagram | Carousel | PNG graphic | `content/production/batch_2_instagram/content/IB020.md` | `content/production/batch_2_instagram/graphics/IB020/final.png` | `content/production/batch_2_instagram/editable_sources/IB020_source.svg` | Draft |
| IB021 | 3 / YouTube Shorts | Short video | MP4 | `content/production/batch_3_youtube_shorts/content/IB021.md` | `content/production/batch_3_youtube_shorts/exports/IB021.mp4` | `content/production/batch_3_youtube_shorts/videos/IB021/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB021_project_spec.json,IB021_scene_01.svg–IB021_scene_03.svg}` | Draft |
| IB022 | 3 / YouTube Shorts | Short video | MP4 | `content/production/batch_3_youtube_shorts/content/IB022.md` | `content/production/batch_3_youtube_shorts/exports/IB022.mp4` | `content/production/batch_3_youtube_shorts/videos/IB022/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB022_project_spec.json,IB022_scene_01.svg–IB022_scene_03.svg}` | Draft |
| IB023 | 3 / YouTube Shorts | Short video | MP4 | `content/production/batch_3_youtube_shorts/content/IB023.md` | `content/production/batch_3_youtube_shorts/exports/IB023.mp4` | `content/production/batch_3_youtube_shorts/videos/IB023/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB023_project_spec.json,IB023_scene_01.svg–IB023_scene_03.svg}` | Draft |
| IB024 | 3 / YouTube Shorts | Short video | MP4 | `content/production/batch_3_youtube_shorts/content/IB024.md` | `content/production/batch_3_youtube_shorts/exports/IB024.mp4` | `content/production/batch_3_youtube_shorts/videos/IB024/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB024_project_spec.json,IB024_scene_01.svg–IB024_scene_03.svg}` | Draft |
| IB025 | 3 / YouTube Shorts | Graphic | MP4 | `content/production/batch_3_youtube_shorts/content/IB025.md` | `content/production/batch_3_youtube_shorts/exports/IB025.mp4` | `content/production/batch_3_youtube_shorts/videos/IB025/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB025_project_spec.json,IB025_scene_01.svg–IB025_scene_03.svg}` | Draft |
| IB026 | 3 / YouTube Shorts | Graphic | MP4 | `content/production/batch_3_youtube_shorts/content/IB026.md` | `content/production/batch_3_youtube_shorts/exports/IB026.mp4` | `content/production/batch_3_youtube_shorts/videos/IB026/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB026_project_spec.json,IB026_scene_01.svg–IB026_scene_03.svg}` | Draft |
| IB027 | 3 / YouTube Shorts | Graphic | MP4 | `content/production/batch_3_youtube_shorts/content/IB027.md` | `content/production/batch_3_youtube_shorts/exports/IB027.mp4` | `content/production/batch_3_youtube_shorts/videos/IB027/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB027_project_spec.json,IB027_scene_01.svg–IB027_scene_03.svg}` | Draft |
| IB028 | 3 / YouTube Shorts | Short video | MP4 | `content/production/batch_3_youtube_shorts/content/IB028.md` | `content/production/batch_3_youtube_shorts/exports/IB028.mp4` | `content/production/batch_3_youtube_shorts/videos/IB028/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB028_project_spec.json,IB028_scene_01.svg–IB028_scene_03.svg}` | Draft |
| IB029 | 3 / YouTube Shorts | Graphic | MP4 | `content/production/batch_3_youtube_shorts/content/IB029.md` | `content/production/batch_3_youtube_shorts/exports/IB029.mp4` | `content/production/batch_3_youtube_shorts/videos/IB029/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB029_project_spec.json,IB029_scene_01.svg–IB029_scene_03.svg}` | Draft |
| IB030 | 3 / YouTube Shorts | Short video | MP4 | `content/production/batch_3_youtube_shorts/content/IB030.md` | `content/production/batch_3_youtube_shorts/exports/IB030.mp4` | `content/production/batch_3_youtube_shorts/videos/IB030/project_spec.json` and `content/production/batch_3_youtube_shorts/editable_sources/{IB030_project_spec.json,IB030_scene_01.svg–IB030_scene_03.svg}` | Draft |

## 5. Workbook changes

Updated `assessment/IncuBrix_Official_Workbook_POPULATED.xlsx` and created the requested pre-edit backup:

- Backup: `assessment/IncuBrix_Official_Workbook_POPULATED_PRE_BATCH_INTEGRATION_20261122.xlsx`
- Backup SHA-256: `2586C6DC0AF4C88334C268307BDAACE7845E478D7615FE6C203847909C539EC3`
- Updated workbook SHA-256: `566024C222EEF46CDB8172620579186B13C1C82F0C1D5DCC0F4D775153B8A5F3`

Integration results:

- 30 unique asset records are present, with 10 each for LinkedIn, Instagram, and YouTube Shorts.
- For IB011–IB030, media paths, editable visual-source paths, hooks, captions, CTAs, and UTMs were populated from the production package. Platform/format/pillar planning fields were retained from the matrix. The workbook uses “YouTube Shorts” to match its dropdown where the planning matrix says “YouTube”.
- 63 media references and 151 editable-source references resolve to existing files. All 30 rows have at least one media and one editable-source path. There are no duplicate file references, broken paths, duplicate UTMs, or missing files.
- All 30 rows remain Draft. `rights_checked` remains `No` and `ai_label_needed` remains `Yes`; publication dates, metrics, and test results were not invented.
- The workbook edit was limited to `xl/worksheets/sheet3.xml`. All 300 formulas compare equal to the backup, and all five data-validation rules are unchanged.
- The format distribution in the workbook remains the planned 14 short videos, 6 carousels, and 10 graphics. The media actually delivered is 18 short videos, 6 carousels, and 6 graphics. Ten IDs have a planning-vs-delivered format conflict (see below); the workbook has not been silently reclassified.

## 6. Path validation results

| Check | Result |
|---|---:|
| Asset records | 30 |
| Media paths populated | 30 assets; 63 file references |
| Media files exist | 63 / 63 |
| Editable source paths populated | 30 assets; 151 file references |
| Editable source files exist | 151 / 151 |
| Broken paths | 0 |
| Duplicate file references | 0 |
| Unique UTM links | 30 / 30 |
| Draft status values | 30 / 30 |
| Content Markdown files located | 30 / 30 |

All paths are project-root-relative. They resolve in this working project; the submitted project bundle must preserve the same directory structure for these links to resolve elsewhere.

## 7. Media validation results

Validation was performed on the actual integrated files, not only manifest filenames.

- **Videos:** 18 workbook-mapped MP4 files were inspected at the ISO-BMFF container/track-metadata level. All have an MP4 `ftyp` signature, H.264/AVC video track, 1080×1920 dimensions, and an AAC audio track. All measured durations are under 60 seconds. Batch 3 exports are consistent with their project-spec durations to the nearest second.
- **Audio limitation:** No audio decoder or media-analysis tool was available for perceptual/waveform validation. An AAC track does not prove audible audio. Batch 3's package README explicitly says its tracks are silent pending voiceover mixing. Batch 2 and Batch 1 audibility also remains unverified.
- **PNG:** All 97 integrated PNG files passed the PNG signature check. Dimensions found: 63 at 1080×1350, 30 at 1080×1920, and 4 at 1080×1080.
- **SVG:** All 155 SVG files parsed as XML.
- **Carousels:** Six delivered carousel folders were counted and their numbered PNG/SVG pairs were checked. Slide counts: IB001 6, IB005 7, IB008 6, IB016 6, IB017 8, and IB018 6.
- These checks establish file signatures, parseability, dimensions, and container metadata only. They do not establish that every video frame decodes cleanly, that visuals are aesthetically correct, or that audio is audible. No full playback or visual-design review was performed for this integration task.

## 8. Remaining discrepancies

### Planning format versus delivered media

The content matrix remains authoritative, but the final media does not match the planned format for these ten assets:

| ID | Planned/workbook format | Delivered media |
|---|---|---|
| IB012 | Carousel | Short video |
| IB014 | Graphic | Short video |
| IB017 | Short video | Carousel (8 slides) |
| IB018 | Graphic | Carousel (6 slides) |
| IB019 | Short video | Graphic |
| IB020 | Carousel | Graphic |
| IB025 | Graphic | Short video |
| IB026 | Graphic | Short video |
| IB027 | Graphic | Short video |
| IB029 | Graphic | Short video |

Accordingly, planned counts are 14 short videos, 6 carousels, and 10 graphics; delivered counts are 18 short videos, 6 carousels, and 6 graphics. The actual media paths exist, but the workbook's format values describe the approved plan rather than the delivered file type. These conflicts need a content-owner decision before final workbook sign-off.

### Pillar and platform labels

The production manifest pillar differs from the planning matrix for 20 IDs:

- Batch 1: IB002, IB003, IB006, IB007, IB010.
- Batch 2: IB011, IB012, IB014, IB015, IB017, IB018, IB019, IB020.
- Batch 3: IB022, IB023, IB024, IB025, IB027, IB028, IB030.

Some differences are naming variants (for example, “Product Demonstration” vs “Product Demonstrations” and “Content Strategy” vs “Content Strategy & Growth”); others change the assigned pillar. The workbook retains matrix values. Batch 3 uses “YouTube Shorts” in its manifest/workbook while the matrix says “YouTube”; this is a label normalization for the workbook dropdown, not a platform-count discrepancy.

### Other metadata and evidence limitations

- Batch 2 exported durations differ from the original project-spec targets for IB011, IB013, and IB015. The batch manifest now reflects measured exports rounded to whole seconds; those project specifications remain unmodified.
- The Batch 1 production CSV has blank `final_media_path` and `source_file_path` columns. The workbook paths for its 10 assets are populated and all resolve.
- The workbook's Batch 3 editable-source links point to each asset's project spec and scene SVGs. Per-asset captions, scripts, storyboards, transcripts, and voiceover files, plus the shared build script, exist in the package but are not all listed in the workbook source-path cells.
- The pre-existing `reports/workbook_integration_report.md` predates this integration and says only 10 assets have local media. It was not changed; this report contains the current path-validation results.
- Rights clearance, actual product behavior, AI disclosure application, and any product-recording placeholders remain unverified. Workbook rights and AI fields deliberately remain `No` and `Yes`, respectively; assets remain Draft.

## 9. Remaining publication blockers

1. Resolve the ten planned-format versus delivered-media conflicts with the content owner; then update the planning matrix and workbook together if the plan is formally changed.
2. Resolve the pillar assignments and naming differences against the approved matrix.
3. Add/mix and verify audible voiceover for Batch 3; verify audio for the other video batches before any release.
4. Verify all product claims, complete required real IncuBrix recordings, clear media rights, and apply/review AI disclosures.
5. Keep all records Draft until the required publication gates are completed. No asset is represented here as Ready or publication-ready.
6. Preserve the integrated project-relative paths when packaging the project for evaluation.

No Git commit was created. No production ZIP was modified. The workbook backup remains available alongside the updated workbook.
