# Format and Pillar Reconciliation

## Scope and evidence

This reconciliation compares the approved planning values in `content/planning/content_matrix.csv` with each batch manifest, the corresponding generated asset files, and `02_ASSETS` in `assessment/IncuBrix_Official_Workbook_POPULATED.xlsx`. The integration report was used for its file-level inventory and media-type findings. Disputed asset Markdown sources were also checked where needed to distinguish a label difference from a different content angle.

The Batch 1 manifest exists at `content/production/batch_1_linkedin/batch_1_linkedin/batch_1_content.csv`; the shallower path `content/production/batch_1_linkedin/batch_1_content.csv` named in the task does not exist.

Classifications:

- **A — Metadata-only inconsistency:** The delivered content is coherent; its recorded pillar label differs from the approved label or uses a close naming variant.
- **B — Genuine format/content mismatch:** A delivered media type differs from the approved format before any exception is accepted.
- **C — Accepted deviation:** A documented and accepted production adaptation or representation/label difference. An accepted format adaptation is not a defect requiring regeneration.
- **D — Assessment risk:** The deviation from the approved plan may affect rubric scoring, content-pillar coverage, or the expected asset mix.

An entry can have more than one classification. The ten accepted format adaptations are labeled explicitly as **Accepted Production Adaptation** in the table; their pillar/topic discrepancies, where present, remain classified separately. “Delivered format” refers to the actual integrated media, not merely the manifest label. Workbook values below are shown as `format / pillar`; platform is noted where relevant.

## 1. Exact discrepancies

| Asset ID | Approved format | Delivered format | Approved pillar | Delivered pillar | Workbook value | Classification | Recommended action | Assessment impact |
|---|---|---|---|---|---|---|---|---|
| IB002 | Short video | Short video | Product Demonstration | Product Demonstrations | Short video / Product Demonstration | A | Normalize the generated label to the approved singular name; no media change. | Low; only a pluralization difference. |
| IB003 | Graphic | Graphic | Content Strategy | Content Strategy & Growth | Graphic / Content Strategy | A | Use the approved pillar label in generated metadata if the matrix label must match exactly. | Low; source graphic and caption address content strategy. |
| IB006 | Graphic | Graphic | Content Strategy | Content Strategy & Growth | Graphic / Content Strategy | A | Use the approved pillar label in generated metadata if exact taxonomy matching is required. | Low; source graphic addresses platform-specific content strategy. |
| IB007 | Short video | Short video | Product Demonstration | Product Demonstrations | Short video / Product Demonstration | A | Normalize the generated label to the approved singular name; no media change. | Low; naming only. |
| IB010 | Graphic | Graphic | Content Strategy | Content Strategy & Growth | Graphic / Content Strategy | A | Use the approved pillar label in generated metadata if exact taxonomy matching is required. | Low; source graphic addresses repeatable content strategy. |
| IB011 | Short video | Short video | Product Demonstration | Creator Education | Short video / Product Demonstration | A + D | The source is an educational hook/readability Reel, not the planned “one video becomes five pieces” product-awareness concept. Keep Draft; either approve the changed angle and reconcile its pillar, or replace its content with the approved concept. | Medium; platform and format match, but planned topic and pillar coverage do not. |
| IB012 | Carousel | Short video | Creator Education | Content Strategy & Growth | Carousel / Creator Education | Accepted Production Adaptation (format); A (pillar metadata) | Record the planned Carousel and delivered Short video as an accepted adaptation. No regeneration or format relabeling; reconcile the topic/pillar only if the content owner requires exact plan alignment. | Accepted format deviation. Delivered mix meets aggregate minimums; topic/pillar alignment may still affect individual scoring. |
| IB014 | Graphic | Short video | Content Strategy | Product Demonstrations | Graphic / Content Strategy | Accepted Production Adaptation (format); A (pillar metadata) | Record the planned Graphic and delivered Short video as an accepted adaptation. No regeneration or format relabeling; reconcile the topic/pillar only if exact plan alignment is required. | Accepted format deviation. Delivered mix meets aggregate minimums; topic/pillar alignment may still affect individual scoring. |
| IB015 | Short video | Short video | Product Demonstration | Social Proof & Community | Short video / Product Demonstration | D | The source discusses evidence-backed content and trust, not the planned AI-clipping demonstration. Either approve and classify the new angle or align the content to the approved demonstration. | Medium; format matches, but the intended product-awareness topic is absent. |
| IB017 | Short video | Carousel (8 slides) | Creator Education | Content Strategy & Growth | Short video / Creator Education | Accepted Production Adaptation (format); A (pillar metadata) | Record the planned Short video and delivered 8-slide Carousel as an accepted adaptation. No regeneration or format relabeling; retain the verified eight-slide source. | Accepted format deviation. Delivered mix meets aggregate minimums; pillar label is a separate metadata/content-fit question. |
| IB018 | Graphic | Carousel (6 slides) | Content Strategy | Workflow Transformation | Graphic / Content Strategy | Accepted Production Adaptation (format); A (pillar metadata) | Record the planned Graphic and delivered 6-slide Carousel as an accepted adaptation. No regeneration or format relabeling. | Accepted format deviation. Delivered mix meets aggregate minimums; pillar label is a separate metadata/content-fit question. |
| IB019 | Short video | Graphic | Workflow Transformation | Creator Education | Short video / Workflow Transformation | Accepted Production Adaptation (format); A (pillar metadata) | Record the planned Short video and delivered Graphic as an accepted adaptation. No regeneration or format relabeling. | Accepted format deviation. Delivered mix meets aggregate minimums; the content angle and pillar still differ from the approved plan. |
| IB020 | Carousel | Graphic | Product Demonstration | Content Strategy & Growth | Carousel / Product Demonstration | Accepted Production Adaptation (format); A (pillar metadata) | Record the planned Carousel and delivered Graphic as an accepted adaptation. No regeneration or format relabeling. | Accepted format deviation. Delivered mix meets aggregate minimums; the planned product-demonstration angle is not evidenced by the current graphic. |
| IB021 | Short video | Short video | Creator Education | Creator Education | Short video / Creator Education; workbook platform is YouTube Shorts vs matrix YouTube | C | Preserve “YouTube Shorts” in the workbook if required by its dropdown; retain the matrix’s YouTube planning label. | None for format/pillar; this is a platform-label normalization. |
| IB022 | Short video | Short video | Product Demonstration | Product Demonstrations | Short video / Product Demonstration | A | Normalize the generated plural label to the approved singular name. | Low; naming only. |
| IB023 | Short video | Short video | Workflow Transformation | Content Strategy & Growth | Short video / Workflow Transformation | A + D | Reconcile the pillar label only if the Short-hook-vs-title content is accepted; otherwise align its content to the planned editing-workflow topic. | Medium; generated topic is educational strategy rather than the approved workflow topic. |
| IB024 | Short video | Short video | Creator Education | Workflow Transformation | Short video / Creator Education | A + D | Confirm whether the checklist/rework angle is accepted as creator education; if so, use the approved pillar label. Otherwise align it to the approved hook-ideas topic. | Medium; the delivered checklist topic differs from the planned hook-ideas topic. |
| IB025 | Graphic | Short video | Content Strategy | Social Proof & Community | Graphic / Content Strategy | Accepted Production Adaptation (format); D (topic/pillar plan difference) | Record the planned Graphic and delivered Short video as an accepted adaptation. No regeneration or format relabeling; handle the changed topic/pillar separately if required. | Accepted format deviation. Delivered mix meets aggregate minimums; changed topic/pillar may affect individual scoring. |
| IB026 | Graphic | Short video | Creator Education | Creator Education | Graphic / Creator Education | Accepted Production Adaptation (format) | Record the planned Graphic and delivered Short video as an accepted adaptation. No regeneration or format relabeling. | Accepted format deviation. Delivered mix meets aggregate minimums; pillar is aligned. |
| IB027 | Graphic | Short video | Content Strategy | Product Demonstrations | Graphic / Content Strategy | Accepted Production Adaptation (format); D (topic/pillar plan difference) | Record the planned Graphic and delivered Short video as an accepted adaptation. No regeneration or format relabeling; handle the changed topic/pillar separately if required. | Accepted format deviation. Delivered mix meets aggregate minimums; changed topic/pillar may affect individual scoring. |
| IB028 | Short video | Short video | Product Demonstration | Content Strategy & Growth | Short video / Product Demonstration | A + D | The source is CTA strategy rather than a product walkthrough. Approve and reconcile the angle or align the content with the planned product walkthrough. | Medium; format matches, but the planned product-demonstration content is not present. |
| IB029 | Graphic | Short video | Workflow Transformation | Workflow Transformation | Graphic / Workflow Transformation | Accepted Production Adaptation (format) | Record the planned Graphic and delivered Short video as an accepted adaptation. No regeneration or format relabeling. | Accepted format deviation. Delivered mix meets aggregate minimums; pillar is aligned. |
| IB030 | Short video | Short video | Creator Education | Social Proof & Community | Short video / Creator Education | A + D | The integrity/reporting Short can fit creator education, but it differs from the planned content-creation-tips angle. Approve and reconcile the change or align its content to the approved topic. | Medium; format matches, but planned topic and recorded pillar differ. |

### Accepted production adaptations and distribution

The following ten planned-versus-delivered format differences are formally recorded as **Accepted Production Adaptations**, not defects requiring regeneration: IB012, IB014, IB017, IB018, IB019, IB020, IB025, IB026, IB027, and IB029. The table retains each asset's approved format and delivered format. Acceptance documents the production decision; it does not change the matrix or the workbook's planned-format values.

| Distribution | Approved matrix | Delivered |
|---|---:|---:|
| Short videos | 14 | 18 |
| Carousels | 6 | 6 |
| Graphics | 10 | 6 |
| **Total assets** | **30** | **30** |

| Platform | Delivered assets |
|---|---:|
| LinkedIn | 10 |
| Instagram | 10 |
| YouTube Shorts | 10 |
| **Total** | **30** |

**Assessment format minimums: satisfied by delivered counts.**

- At least 10 short videos: **18 delivered**.
- At least 5 carousels/graphics combined: **12 delivered** (6 carousels + 6 graphics).

- **Accepted Production Adaptations (format):** 10 — IB012, IB014, IB017, IB018, IB019, IB020, IB025, IB026, IB027, IB029. No regeneration is required for these accepted format adaptations.
- **Pillar-label differences:** 20 — IB002, IB003, IB006, IB007, IB010, IB011, IB012, IB014, IB015, IB017, IB018, IB019, IB020, IB022, IB023, IB024, IB025, IB027, IB028, IB030.
- **Platform-label normalization:** IB021–IB030 use `YouTube Shorts` in the generated manifest/workbook while the matrix says `YouTube`. The platform assignment remains the YouTube short-form channel; the workbook label is compatible with its dropdown.
- **Workbook format and pillar values:** They follow the approved matrix for all 30 assets. For the ten accepted adaptations, the workbook continues to record the approved planned format; the delivered media format is preserved separately in this report.

## 2. Which discrepancies require correction

### Format adaptations

The ten format deviations are accepted production adaptations. They are not defects requiring regeneration. Preserve the approved matrix values and delivered media descriptions as separate facts; do not relabel or regenerate media solely to force the delivered distribution to equal the planned distribution. The delivered counts satisfy both specified format minimums: 18 short videos and 12 carousels/graphics combined.

### Pillar discrepancies

The workbook preserves approved pillar values. For close naming variants and content that remains suitable for the approved pillar—especially the Batch 1 naming variants and IB017’s educational mistakes carousel—the smallest remedy is metadata normalization, not media regeneration.

For substantive topic shifts (notably IB011, IB015, IB019, IB020, IB025, IB027, and IB028), changing only the pillar label would not restore the planned topic. The content owner should either approve the revised angle and reconcile metadata or require the content to be aligned to the approved topic. Keep the corresponding assets Draft until that decision is recorded.

## 3. Which discrepancies should remain unchanged

- Keep all workbook format and pillar values aligned with the approved matrix; the accepted adaptations do not authorize changing those planned values.
- Keep the workbook platform value `YouTube Shorts` for IB021–IB030 if required by its data validation; document it as the UI/dropdown representation of the matrix’s `YouTube`.
- Preserve the delivered formats for all ten accepted adaptations. IB017 remains an eight-slide carousel; retain the approved Short video value in the matrix/workbook and record the actual carousel format here.
- Do not normalize a pillar label to the matrix when that would falsely describe the delivered content. Seek approval or align the content first.
- The Batch 1 pillar differences `Product Demonstration` / `Product Demonstrations` and `Content Strategy` / `Content Strategy & Growth` are naming/taxonomy variants, not format defects.

## 4. Smallest possible correction plan

1. **Keep the approved matrix and workbook authoritative.** Do not rewrite planned format values to mirror delivered media.
2. **Retain the accepted production-adaptation record** for IB012, IB014, IB017, IB018, IB019, IB020, IB025, IB026, IB027, and IB029, including both planned and delivered formats.
3. Resolve the 20 pillar-label differences separately: normalize generated metadata where the delivered content genuinely fits the approved pillar; otherwise document the accepted content angle or align the content. Do not change media for a label-only discrepancy.
4. Keep all assets Draft until publication gates are satisfied.

## 5. Does any asset need regeneration?

**No format regeneration is required.** The ten format differences are accepted production adaptations, and the delivered distribution satisfies the assessment minimums (18 short videos; 12 carousels/graphics combined). Preserve the matrix's planned formats and the actual delivered formats as distinct documented values. Pillar and topic differences remain separate reconciliation items; they do not reverse the accepted format decision.
