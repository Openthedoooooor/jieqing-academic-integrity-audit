# Full-Career Legal OA Image Forensics Report — Zhuo-Wei Hu (CAMS IMM)

- **Mission**: `CAMS-HU-3` (CV screening + visual verification via `read_file`, 0.0% visual FP, legal OA only)
- **Compute**: Heavy harvesting & SIFT/pHash/FLANN forensics executed on remote server (4-thread cap); compact plates visually verified locally.

## 1. Clean Denominator & Coverage
| Metric | Count |
|---|---:|
| Disambiguated EuropePMC career papers (CAMS IMM) | **113** |
| Papers with PMCID (2009–2025) | **49** |
| Legal OA PDFs downloaded directly from publishers | **24** |
| **OA image-bearing papers scanned (`oa_image_papers_scanned`)** | **22** |
| Unretracted, uncorrected image-bearing OA papers | **17** |
| Native embedded raster images extracted | **369** |
| Images passing texture/keypoint gate (SIFT + pHash) | **363** |
| Images screened in all-pairs cross-paper FLANN SIFT | **272** |
| PMCID papers without legal direct OA PDF (`UNVERIFIABLE_NO_RAW_ARTIFACT`) | **25** |

> **Legal OA Note**: `pmc/utils/oa/oa.fcgi` returned HTTP 404 and `europepmc.org/articles/...` returned Cloudflare 403; neither was bypassed. All 24 PDFs were obtained directly via HTTP 200 publisher OA endpoints (`nature.com`, `journals.plos.org`, `frontiersin.org`, `link.springer.com`).

## 2. Final Verdict Summary
- **`CONFIRMED_PRIORITY_L1` (unretracted, uncorrected visual duplication)**: **0**
- **`QUALIFIED_L1_ALT_POSSIBLE`**: **0**
- **`ALREADY_RETRACTED`**: **2**
  - `PMC5436221` (2017, *Nature Communications*, `10.1038/ncomms15207`) — **Positive control detected by CV!** Fig. 3e `PBS` vs `Kyn` flow cytometry dot plots (`PMC5436221_p05_x411` vs `PMC5436221_p05_x473`, two separate embedded objects; SIFT `inliers=18`, `NCC=0.824`, full-image Pearson `r=0.7010`, `MAE=7.26/255`) share matching outlier dot positions despite different printed labels (`S:42%, G0/G1:49%` vs `S:21%, G0/G1:65%`). Already retracted **2025-10-07** (`10.1038/s41467-025-64654-x`). Plate: [EVIDENCE_PMC5436221_Fig3e_Flow.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/zhuowei_hu/images/plates/EVIDENCE_PMC5436221_Fig3e_Flow.jpg).
  - `PMC2716531` (2009, *PLoS ONE*, `10.1371/journal.pone.0006520`) — Already retracted **2025-06-18** (`10.1371/journal.pone.0326513`).
- **`ALREADY_CORRECTED_OR_EOC`**: **1** (`PMC3396603`, 2012, *PLoS ONE*, Correction `10.1371/annotation/e82f77a8-3d29-44be-a9ef-7abc6c7e584a`; no image duplication detected). *Also noted outside the 22 PDF-scanned set*: `PMC4835977` (2016 *Autophagy* guideline, Erratum `10.1080/15548627.2016.1147886`).
- **Acquitted CV candidates (`RETRACT_CLAIM_FP`)**: All remaining **153 − 1 = 152** CV candidates (`127` intra-image, `24` intra-paper, `2` cross-paper; `59` strictly non-overlapping `IoU < 0.05` intra-image hits) were resolved by visual inspection across 11 contact sheets and 6 high-resolution close-up plates.

## 3. Critical Red-Team False-Positive Save
- **`PMC6915745` (2019, *Nature Communications*, `10.1038/s41467-019-13700-6`) Fig. 5g `Input: His` (`PMC6915745_p07_x307`, hit `I11`, `inliers=17`, `NCC=0.934`)**:
  - At first glance on the cropped comparison sheet, the two 5-lane blot regions appeared nearly identical with a matching dust speck.
  - Bounding-box coordinate verification on the full native image (`FULLBOX_I11`, width = 244 px) revealed `box1 = [49, 284, 240, 554]` and `box2 = [0, 285, 194, 552]` — a **145-px self-overlap caused by a 1-lane horizontal shift (`dx = 49 px`)** on the same periodic 5-lane gel. Properly acquitted as **`RETRACT_CLAIM_FP`** and excluded from L1.
- Other acquitted classes: fluorescence channel overlays/merges (FP-8: `PMC4557121`, `PMC7374170`, `PMC4897183`, `PMC10132857`), distinct Western blot bands (`PMC7374170` `p04_x135`, `p07_x256/x258/x260`; `PMC6915745` `p07_x305`), chemical structures, mouse schematics, and repeated chart axes/legends/text labels (`X01`, `X02`, `P01..P21`, `I02..I28`).

## 4. Limitations
- **25 of 49 PMCID papers** (notably *Autophagy*, *Oncotarget*, *Acta Pharmaceutica Sinica B*, *JAHA*, *Cancer Medicine*, *JCI*) and **64 non-PMCID papers** (Chinese journals and paywalled international venues) could not be fetched legally as raw PDFs/figures from R1. They are recorded strictly as `UNVERIFIABLE_NO_RAW_ARTIFACT` (neither accused nor acquitted).

## 5. Artifacts
- [image_verdicts.json](file:///d:/coding/论文审查/reports/cams_full_career_audits/zhuowei_hu/images/image_verdicts.json)
- [summary.json](file:///d:/coding/论文审查/reports/cams_full_career_audits/zhuowei_hu/images/summary.json)
- [EVIDENCE_PMC5436221_Fig3e_Flow.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/zhuowei_hu/images/plates/EVIDENCE_PMC5436221_Fig3e_Flow.jpg)
- [SHEET_FINAL_CHECK.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/zhuowei_hu/images/plates/SHEET_FINAL_CHECK.jpg)
