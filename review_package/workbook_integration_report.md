# Workbook Integration Validation Report

## Result

**PASS** — populated 30 unique asset rows and the five product observations plus three social opportunities. The original workbook is unchanged.

## Asset summary

- Asset rows populated: 30
- Platform distribution:
- Instagram: 10
- LinkedIn: 10
- YouTube: 10
- Format distribution:
- Carousel: 6
- Graphic: 10
- Short video: 14
- Assets with actual local final media files: 10
- Assets with existing editable/source files: 10
- Draft assets: 30
- Ready assets: 0
- Missing fields under the official completeness formula's required-field checks: 70
- Missing core draft-content fields: 0

The official formula-required missing-field count includes fields intentionally left blank because no evidence exists (final media, editable production source, or scheduled date). Those values were not invented. Metrics, publication URLs, and dates also remain blank because no publication evidence was found.

## Workbook integrity

- 02_ASSETS schema: PASS — exact 23-column header order validated before writing.
- Formula preservation: PASS — 316 formula cells were preserved exactly; 300 formulas in columns V/W were unchanged.
- Original workbook SHA-256 unchanged: PASS
- Formula-bearing duplicate/completeness checks remain formulas; open the workbook in Excel/compatible software to recalculate their displayed results.
- Status policy: all 30 assets are Draft; no asset was marked Ready.
- Rights/AI gates: rights_checked is No and ai_label_needed is Yes for every asset.
- Existing video renders are in folders named final, but their production READMEs mark them DRAFT; media presence is not approval.

## Issues and limitations

- Platform constraint: YouTube was retained from the source matrix. The unchanged workbook dropdown offers YouTube Shorts, not YouTube; the workbook may flag these values during manual dropdown validation.
- Only 10 assets have local exported final media; the remaining assets have no final media path.
- Only 10 assets have existing editable/source materials; later planned assets do not have production files.
- Local files do not establish publication, rights clearance, or readiness. No publication URLs or performance metrics were populated.
- Missing-field definition: count of blank cells among the official completeness formula's required fields for the 30 populated rows; the separate core-content count is 0.
- Asset workbook rows used: 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34.
