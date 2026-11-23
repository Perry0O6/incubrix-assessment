# IncuBrix Assessment — All 30 Content Assets Audit

## Audit scope and evidence boundary

This is a read-only audit of the project state found in the workspace. No assets, workbook, source files, or project outputs were changed. The only files created for this audit are this report and `all_30_assets_audit.csv`.

The audit compared the planning matrix, Batch 1 specifications and manifest, available media and editable sources, the populated official workbook, the M1 output calendar, product evidence and strategy documents, and relevant project/design documentation. The owner-supplied product screenshots are not present locally; product-feature visibility statements are therefore assessed from the existing product observation/evidence documents, not by inspecting those screenshots here. UI visibility is not treated as proof of feature execution.

## 1. Executive Summary

- **Planned assets:** 30, IDs IB001–IB030.
- **Production assets present:** 10, all in Batch 1 (LinkedIn).
- **Production assets missing:** 20 (all of Batch 2 and Batch 3).
- **Assets fully passing all publication gates:** 0.
- **Assets requiring fixes or completion:** 30.
- **Critical issue categories:** 1. Twenty planned assets have no production package, and none of the 30 workbook records is Ready.
- **High issue categories:** 5.
- **Medium issue categories:** 4.
- **Low issue categories:** 1.

The workbook contains all 30 IDs, with 30 unique IDs and 30 unique UTM links. The `02_ASSETS` header has exactly 23 columns in the expected order. All 30 statuses are `Draft`. The 26 non-empty final-media paths and 54 non-empty source paths resolve locally; this path validation does not establish publication readiness or evaluator access.

The workbook matches the planning matrix for platform, format, hook, and CTA across all 30 records (with the documented `YouTube` to `YouTube Shorts` normalization). For Batch 1, manifest platform, format, hook, caption, CTA, and UTM values match the workbook; five pillar labels do not. No exact duplicate hook strings were found in the planning matrix, though the broad repurposing theme recurs across assets and needs distinct creative execution.

Only 10 assets have production specifications and supporting materials. Those assets comprise three videos, three carousels, and four graphics. All three videos are marked DRAFT and need complete media verification. The other 20 assets have workbook planning/draft-template records only: no individual production specifications, final media, or editable production sources were found.

### Finding counts

Counts below are **distinct underlying issue categories**, not counts of every affected asset. The CSV records each asset's highest applicable severity and lists the relevant issue codes.

| Severity | Count | Issue codes |
|---|---:|---|
| CRITICAL | 1 | C1 |
| HIGH | 5 | H1–H5 |
| MEDIUM | 4 | M1–M4 |
| LOW | 1 | L1 |

## 2. Batch Summary

### Batch 1 — LinkedIn (IB001–IB010)

- **Present:** 10/10 authored Markdown specifications and 10/10 manifest records.
- **Visuals:** 3 carousels (19 PNG slides total) and 4 standalone graphics; all 23 PNGs were viewed, and inventory confirmed corresponding SVG sources. The visual system is consistent in palette, typography, spacing, and wordmark treatment.
- **Videos:** IB002, IB004, IB007 have MP4s, scripts/storyboards/captions, scene sources, and project materials. Windows media metadata reports durations of 44, 55, and 50 seconds respectively. All are DRAFT. Resolution, codec, frame rate, audio presence, actual rendered-frame quality, caption clipping, and artifacts could not be verified: `ffprobe`/`ffmpeg` are unavailable, and the local browser could not load the media files.
- **Content:** Specific hooks, captions, CTAs, and relevant hashtags are present in the authored materials. Product-facing copy is explicitly flagged for verification and/or real product footage. The concepts are generally relevant to a professional LinkedIn audience.
- **Gates:** Workbook rights status is `No` and AI label status is `Yes`; none of the assets is ready to publish.
- **Metadata/quality concerns:** Five Batch 1 manifest pillar values differ from the planning matrix/workbook (M1); hashtags appear both in captions and the separate manifest hashtag field (M2); four graphic manifest descriptions say 1080x1350 although the design system and actual PNGs are 1080x1080 (M3).

### Batch 2 — Instagram (IB011–IB020)

- **Production package:** MISSING. No per-asset Markdown specs, batch production manifest, final media, or editable sources were found.
- **Workbook content:** Contains brief hook/CTA fields and captions explicitly labelled `DRAFT — NOT PUBLISHED`, followed by generic review reminders. These are planning/draft-template records, not complete Instagram creatives.
- **Visual/platform review:** No first frames, carousel slides, graphic designs, video pacing, or actual mobile readability can be assessed. The planned mix includes video, carousel, and graphic formats, but no corresponding production files exist.
- **Status:** All workbook rows are Draft. None is publishable on current evidence.

### Batch 3 — YouTube Shorts (IB021–IB030)

- **Production package:** MISSING. No per-asset Markdown specs, batch production manifest, final media, or editable sources were found.
- **Workbook content:** Contains brief hook/CTA fields and captions explicitly labelled `DRAFT — NOT PUBLISHED`, followed by generic review reminders. These are not complete scripts or finished Shorts.
- **Platform mismatch:** IB025, IB026, IB027, and IB029 are assigned `Graphic` format under YouTube Shorts. They are not Shorts video deliverables as specified and need a format/platform decision (H3).
- **Status:** All workbook rows are Draft. None is publishable on current evidence.

## 3. Individual Asset Audit

`Content` and `source` refer to authored production specifications where present. For IB011–IB030, a workbook draft-template caption does not count as a complete production content package. “Not verified” means the evidence needed for a positive conclusion is absent; it does not imply a feature or asset is defective.

| ID | Platform / Format | Content | Visual / Video | Editable Source | Product Accuracy | Brand | Platform Fit | Status | Issues |
|---|---|---|---|---|---|---|---|---|---|
| IB001 | LinkedIn / Carousel | Authored 6-slide educational repurposing narrative; clear save/explore CTA | 6 PNG slides viewed; clean, consistent system | Markdown spec and 6 SVGs present | Generic workflow framing; verify any implied IncuBrix process | Consistent wordmark, palette, and type | Good LinkedIn carousel concept; badge/step numbering could be clearer | Draft; gates incomplete | H1; L1 |
| IB002 | LinkedIn / Short video | Authored caption/script; product workflow claims flagged for verification | MP4 present; 44s shell duration; rendered frames and stream details unverified | Script, storyboard, captions, voiceover, scene SVGs, project materials | Clip-generation/process claims need actual product recording and verification | Consistent conceptual visual system; no real product UI verified | Professional concept; vertical video is not frame-checked | Draft; not approved | H1; H2; H4; M2 |
| IB003 | LinkedIn / Graphic | Authored practical repurposing message and save CTA | 1080x1080 PNG viewed | Markdown spec and SVG present | General workflow benefit is not a measured IncuBrix result; verify before use | Consistent | Suitable standalone LinkedIn graphic | Draft; gates incomplete | H1; M2; M3 |
| IB004 | LinkedIn / Short video | Authored human-editorial-judgment narrative; copy carries verification caveat | MP4 present; 55s shell duration; rendered frames and stream details unverified | Script, storyboard, captions, scene SVGs, project materials | Automation/product implication needs evidence; any UI requires real screen recording | Consistent conceptual visual system | Suitable professional topic; actual cut/pacing unverified | Draft; not approved | H1; H2; H4; M2 |
| IB005 | LinkedIn / Carousel | Authored five-mistake checklist and CTA | 7 PNG slides viewed; consistent visual treatment | Markdown spec and 7 SVGs present | Educational framing; avoid implying product-specific outcomes | Consistent | Suitable LinkedIn carousel; final copy/readability still needs human review | Draft; gates incomplete | H1; M2 |
| IB006 | LinkedIn / Graphic | Authored platform-adaptation message and CTA | 1080x1080 PNG viewed | Markdown spec and SVG present | General platform-performance statement is flagged for verification | Consistent | Suitable standalone LinkedIn graphic | Draft; gates incomplete | H1; M2; M3 |
| IB007 | LinkedIn / Short video | Authored workflow walkthrough concept; product UI caveat included | MP4 present; 50s shell duration; rendered frames and stream details unverified | Script, storyboard, captions, scene SVGs, project materials | “Publish-ready” workflow/product implications require substantiation and real UI recording | Consistent conceptual visual system | Suitable topic, but walkthrough execution not confirmed | Draft; not approved | H1; H2; H4; M2 |
| IB008 | LinkedIn / Carousel | Authored staged-workflow narrative and engagement prompt | 6 PNG slides viewed; consistent visual treatment | Markdown spec and 6 SVGs present | General workflow benefit; do not turn into a quantified product claim | Consistent | Suitable LinkedIn carousel | Draft; gates incomplete | H1; M2 |
| IB009 | LinkedIn / Graphic | Authored hook-writing tip and save CTA | 1080x1080 PNG viewed | Markdown spec and SVG present | The “first three seconds” framing is not supported by project performance evidence; caveat is present | Consistent | Suitable standalone LinkedIn tip | Draft; gates incomplete | H1; M2; M3 |
| IB010 | LinkedIn / Graphic | Authored content-consistency message and CTA | 1080x1080 PNG viewed | Markdown spec and SVG present | Sustainability benefit is general, not a verified IncuBrix result | Consistent | Suitable standalone LinkedIn graphic | Draft; gates incomplete | H1; M2; M3 |
| IB011 | Instagram / Short video | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable; no production to verify | Not assessable | Concept is plausible; no Instagram-first creative to review | Missing production; workbook status Draft | C1; H1 |
| IB012 | Instagram / Carousel | Workbook hook and generic draft-template caption only | Missing; no carousel slides | Missing | Not assessable | Not assessable | Carousel concept may suit Instagram; no first slide or mobile sequence exists | Missing production; workbook status Draft | C1; H1 |
| IB013 | Instagram / Short video | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | No Reel pacing, opening frame, or creative exists to assess | Missing production; workbook status Draft | C1; H1 |
| IB014 | Instagram / Graphic | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | No graphic or Instagram-native treatment exists | Missing production; workbook status Draft | C1; H1 |
| IB015 | Instagram / Short video | Hook implies AI clip selection; no authored production script | Missing | Missing | AI clip-identification claim is unverified; no execution evidence | Not assessable | No Reel exists to assess | Missing production; workbook status Draft | C1; H1; H2 |
| IB016 | Instagram / Carousel | Workbook hook and generic draft-template caption only | Missing; no carousel slides | Missing | Not assessable | Not assessable | No hook slide or carousel sequence exists | Missing production; workbook status Draft | C1; H1 |
| IB017 | Instagram / Short video | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | No short-form pacing or edit exists | Missing production; workbook status Draft | C1; H1 |
| IB018 | Instagram / Graphic | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | No visual treatment exists to assess | Missing production; workbook status Draft | C1; H1 |
| IB019 | Instagram / Short video | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | No short-form creative exists | Missing production; workbook status Draft | C1; H1 |
| IB020 | Instagram / Carousel | Workbook hook and generic draft-template caption only | Missing; no carousel slides | Missing | Product workflow not assessable | Not assessable | No walkthrough sequence exists | Missing production; workbook status Draft | C1; H1 |
| IB021 | YouTube Shorts / Short video | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | No vertical video or opening-seconds hook execution exists | Missing production; workbook status Draft | C1; H1 |
| IB022 | YouTube Shorts / Short video | Hook implies long-form-to-clips product workflow; no authored script | Missing | Missing | Product clipping claim is unverified | Not assessable | No Short exists to assess | Missing production; workbook status Draft | C1; H1; H2 |
| IB023 | YouTube Shorts / Short video | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | No short pacing or vertical edit exists | Missing production; workbook status Draft | C1; H1 |
| IB024 | YouTube Shorts / Short video | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | No Short exists to assess | Missing production; workbook status Draft | C1; H1 |
| IB025 | YouTube Shorts / Graphic | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | `Graphic` is not a YouTube Shorts video deliverable | Missing production; workbook status Draft | C1; H1; H3 |
| IB026 | YouTube Shorts / Graphic | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | `Graphic` is not a YouTube Shorts video deliverable | Missing production; workbook status Draft | C1; H1; H3 |
| IB027 | YouTube Shorts / Graphic | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | `Graphic` is not a YouTube Shorts video deliverable | Missing production; workbook status Draft | C1; H1; H3 |
| IB028 | YouTube Shorts / Short video | Hook proposes a product walkthrough; no authored script | Missing | Missing | Product walkthrough claims cannot be verified without a real execution | Not assessable | No Short or beginning/middle/end to assess | Missing production; workbook status Draft | C1; H1; H2 |
| IB029 | YouTube Shorts / Graphic | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | `Graphic` is not a YouTube Shorts video deliverable | Missing production; workbook status Draft | C1; H1; H3 |
| IB030 | YouTube Shorts / Short video | Workbook hook and generic draft-template caption only | Missing | Missing | Not assessable | Not assessable | No vertical creative exists to assess | Missing production; workbook status Draft | C1; H1 |

## 4. Critical and High-Priority Issues

### C1 — CRITICAL: 20 planned assets lack production packages; no assets are Ready

- **Affected:** IB011–IB030; overall 30-asset submission.
- **Evidence:** Only `content/production/batch_1_linkedin/` contains production specs and media. Batch 2/3 production directories and assets are absent. Workbook `02_ASSETS` contains 30 Draft rows, but IB011–IB030 captions are explicitly draft-template text and their final/source paths are blank.
- **Impact:** The 30-asset production requirement and 30 ready-to-publish requirement are not met.
- **Required correction:** Produce and review full content, visual/video, editable-source, platform-specific, and asset-evidence packages for IB011–IB030; complete all gates for every asset before changing status.

### H1 — HIGH: Rights and AI disclosure gates are incomplete

- **Affected:** IB001–IB030.
- **Evidence:** Populated workbook shows `rights_checked = No` and `ai_label_needed = Yes` for the asset records; all statuses are Draft. Batch 1 README requires human rights and AI-disclosure review.
- **Impact:** No asset has evidence of rights clearance or completed AI-label handling.
- **Required correction:** Confirm rights for all media and determine/apply required AI disclosure before approval or scheduling.

### H2 — HIGH: Product demonstration claims require real footage and execution evidence

- **Affected:** Primarily IB002, IB004, IB007; the planned hooks for IB015, IB022, and IB028 also imply product functionality.
- **Evidence:** Batch 1 specifications explicitly require real IncuBrix screen recording for product UI and mark workflow claims for verification. The M2 product evidence documents screenshot-visible controls, not successful feature execution. No finished real-product walkthrough was evidenced.
- **Impact:** A visible control or conceptual animation cannot prove the claimed product workflow works.
- **Required correction:** Capture genuine product footage, test each named workflow, and narrow or remove claims not supported by the observed behavior.

### H3 — HIGH: Four planned YouTube Shorts are specified as Graphics

- **Affected:** IB025, IB026, IB027, IB029.
- **Evidence:** `content_matrix.csv` and workbook format values identify these YouTube Shorts records as `Graphic`.
- **Impact:** These do not satisfy a YouTube Shorts video deliverable and are not platform-fit as specified.
- **Required correction:** Convert each to a verified vertical short-video concept or explicitly reassign the asset to a suitable platform and format, with the assessment owner’s approval.

### H4 — HIGH: Final video quality is not fully verified

- **Affected:** IB002, IB004, IB007.
- **Evidence:** Windows media metadata reports 44s, 55s, and 50s; these are all <=60 seconds. `ffprobe`/`ffmpeg` were unavailable and local-browser loading failed, so resolution, aspect ratio, codec, frame rate, audio, rendered frames, blank frames, artifacts, and caption clipping could not be confirmed.
- **Impact:** Duration alone does not establish that the video is technically valid or visually publishable.
- **Required correction:** Inspect each actual rendered video with a media probe and frame-by-frame playback; document resolution, aspect, codec, frame rate, audio, readability, and artifact results.

### H5 — HIGH: Required campaign evidence/deliverables are missing

- **Affected:** Overall assessment.
- **Evidence:** The project inventory contains no real audience-test results, 30-day launch kit, <=5-minute product walkthrough, or <=8-minute technical demo. No scheduler-ready 30-asset calendar exists.
- **Impact:** These assessment components cannot be marked complete.
- **Required correction:** Create and validate the missing deliverables and retain evidence of audience testing and timing.

## 5. Systemic Issues

### M1 — MEDIUM: Batch 1 pillar metadata is inconsistent

The production manifest differs from the planning matrix and workbook for five assets:

| Asset | Planning matrix / workbook | Batch 1 manifest |
|---|---|---|
| IB002 | Product Demonstration | Product Demonstrations |
| IB003 | Content Strategy | Content Strategy & Growth |
| IB006 | Content Strategy | Content Strategy & Growth |
| IB007 | Product Demonstration | Product Demonstrations |
| IB010 | Content Strategy | Content Strategy & Growth |

Normalize the manifest to the approved pillar names or document an approved mapping.

### M2 — MEDIUM: Hashtags are duplicated across two content fields

All 10 Batch 1 manifest captions contain hashtags, and the same hashtags are also in the separate `hashtags` field. If a publishing workflow combines the fields, tags can appear twice. Choose one canonical storage convention and verify the exported caption.

### M3 — MEDIUM: Four graphic dimensions in the manifest conflict with actual artwork

The Batch 1 manifest descriptions for IB003, IB006, IB009, and IB010 specify 1080x1350, while the actual PNGs are 1080x1080 and the design system specifies 1080x1080 for standalone graphics. The artifacts match the design system; update the outdated manifest descriptions before handoff.

### M4 — MEDIUM: M1 engine calendar is not the assessment campaign schedule

`outputs/calendar.csv` exists as an M1 demonstration output, but its generated IDs use the `ASSET-...` pattern rather than IB001–IB030 and it does not represent a scheduled 30-asset campaign. The populated workbook has blank scheduled dates. The calendar is therefore not a scheduler-ready export for this assessment.

### L1 — LOW: Carousel slide badge labels could be clearer

In the IB001 carousel, the page counter identifies slide position while inner step labels identify workflow-step position; the displayed “STEP” badge and title can be read as conflicting numbers. Clarify the badge label (for example, make it clearly a slide counter) during the next design pass.

### Brand and visual consistency

The seven available graphic/carousel assets use the documented palette and typography consistently. The design system explicitly states that no official logo file is present and uses a typographic IncuBrix wordmark instead; this is transparent, but official brand approval of that treatment is not evidenced. No brand conclusion can be made for the 20 missing creatives.

## 6. Assessment Requirement Checklist

| Requirement | Status | Evidence / reason |
|---|---|---|
| 30 ready-to-publish assets | MISSING | 30 workbook rows are Draft; only 10 production packages exist; rights and AI-label gates remain open. |
| 10+ short videos | MISSING | Workbook plans 14 short videos, but only 3 MP4s exist; no evidence supports 10 finished, verified videos. |
| 5+ carousels/graphics | PARTIAL | 3 carousels and 4 graphics exist (7 visual assets); they remain drafts and need review. |
| Platform-specific content | PARTIAL | Batch 1 has LinkedIn-specific specifications; Instagram/YouTube rows are workbook-only templates. Four Shorts are specified as Graphics. |
| Hook, caption, hashtags, CTA, UTM | PARTIAL | Authored and present for Batch 1; later captions are generic templates and lack authored creative/hashtags. Workbook has 30 unique UTM links. |
| Editable source | PARTIAL | Editable sources exist for the 10 Batch 1 assets; absent for IB011–IB030. |
| Content engine | PARTIAL | M1 engine/configuration and a demo calendar exist; they do not establish production of the final 30 campaign assets. |
| Brand checks | PARTIAL | Available 7 static visuals follow a consistent design system; full campaign and official brand approval are not evidenced. |
| Scheduler-ready export | MISSING | `outputs/calendar.csv` is an M1 ASSET-ID demo, not an IB001–IB030 schedule; workbook scheduled dates are blank. |
| Audience test | MISSING | No real-audience test evidence found. |
| 30-day launch kit | MISSING | No launch kit found. |
| Product walkthrough <=5 minutes | MISSING | No assessment walkthrough recording found. |
| Technical demo <=8 minutes | MISSING | No assessment technical demo recording found. |
| Official workbook | PARTIAL | Populated workbook exists with the exact 23-column `02_ASSETS` schema, 30 unique IDs, 30 unique UTMs, and locally resolving paths for populated media/source fields; 20 content packages are absent and all entries remain Draft. |
| `calendar.csv` | PARTIAL | File exists as an M1 demo output; it is not the final campaign schedule. |

## 7. Final Fix Queue

1. **Critical — C1:** Produce complete, platform-native, editable packages for IB011–IB030; do not change statuses to Ready until all gates pass.
2. **High — H1:** Complete and evidence rights checks and AI-label decisions for every asset.
3. **High — H2:** Verify product workflows and replace conceptual UI with real product screen recordings for product-claim assets.
4. **High — H3:** Resolve the four YouTube Shorts `Graphic` assignments (IB025, IB026, IB027, IB029).
5. **High — H4:** Probe and inspect actual rendered frames for IB002, IB004, and IB007; document all requested media properties and visual/audio checks.
6. **High — H5:** Produce the missing audience test, 30-day launch kit, <=5-minute product walkthrough, <=8-minute technical demo, and campaign schedule.
7. **Medium — M1:** Normalize the five inconsistent Batch 1 pillar labels.
8. **Medium — M2:** Remove duplicate hashtag storage or verify the final export does not duplicate hashtags.
9. **Medium — M3:** Correct standalone-graphic dimension descriptions for IB003, IB006, IB009, and IB010.
10. **Medium — M4:** Build a campaign calendar keyed to IB IDs with approved schedule dates and confirm its export schema.
11. **Low — L1:** Clarify slide counter versus workflow-step badges in IB001.

## 8. Final Submission Readiness

**NOT READY.** The workbook and Batch 1 production files are useful draft materials, but 20 assets have no production package, all 30 records are Draft, no rights or AI-label gate is complete, and key assessment evidence/deliverables are missing. Three videos meet the observed duration limit, but their rendered frames and required technical properties remain unverified. The project should not represent these assets as ready to publish.

## Files and evidence inspected

- `content/planning/content_matrix.csv`
- `content/production/batch_1_linkedin/batch_1_linkedin/IB001.md` through `IB010.md`
- `content/production/batch_1_linkedin/batch_1_linkedin/batch_1_content.csv` and its backup
- `content/production/batch_1_linkedin/batch_1_linkedin/README.md`
- `content/production/batch_1_linkedin/batch_1_linkedin/visuals/design_system.md`
- All 23 Batch 1 PNG visuals; the corresponding static SVG source files were confirmed by inventory
- IB002, IB004, and IB007 video packages, including available MP4s and source materials
- `assessment/IncuBrix_Official_Workbook_POPULATED.xlsx`
- `reports/workbook_integration_report.md`
- `research/product_observations.md`, `research/product_evidence_register.md`, and relevant strategy documents
- `config/engine_config.json`, relevant source/test documentation, `outputs/calendar.csv`, and generated M1 output inventory
- `README.md` and `.gitignore`

No tests were run. No project files outside the two audit reports were modified during this audit.
