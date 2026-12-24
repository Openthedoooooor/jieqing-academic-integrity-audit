# Xiaochun Bai (白晓春) — Full-Career Legal OA Image Forensics Audit

- **Canonical Author**: Xiaochun Bai (`ORCID: 0000-0001-9631-4781`, `OpenAlex: A5100636559`)
- **Institution**: Third Affiliated Hospital of Southern Medical University (南方医科大学第三附属医院)
- **Audit Date**: 2026-12-24
- **Access Scope**: Strictly legal Open Access only (`AWS S3 pmc-oa-opendata` + direct HTTP-200 OA publisher PDFs; zero paywall/403/anti-bot bypasses).

## 1. Corpus & Denominators

| Metric | Count |
|---|---:|
| Disambiguated main career papers (`2002–2026`) | **274** |
| Homonyms purged | **1** |
| Standalone Erratum / Correction / Notice records (FP-8/FP-9) | **12** |
| Existing Retracted papers | **0** |
| Existing Expression of Concern (EOC) papers | **1** (`10.1302/2046-3758.144.bjr-2024-0327.r1`, `PMC12002088`, middle author `8/11`) |
| Legal OA/PMCID targets attempted | **192** |
| Legal OA PDFs downloaded | **121** (`82` S3, `25` cached, `6` Nature, `6` eLife, `2` OA URL) |
| OA PDFs with valid non-boilerplate panels | **117** |
| Extracted atomic sub-panels / native rasters | **12,177** (`540` cross-paper boilerplate purged → **11,637** valid) |
| Pairwise RootSIFT + RANSAC + NCC checks (`orig` + `hflip` + rotations) | **207,564** (`93,608` intra-paper + `113,956` cross-paper BoVW top-K) |
| Raw CV hits (`inliers ≥ 14/16`, `NCC ≥ 0.55`, `HP-NCC ≥ 0.55`) | **3,084** (heavily dominated by same-paper eLife `.sa2/.sa3` version duplicates & benign template/channel matches) |
| Top candidate Inferno diffmap plates visually inspected | **18** (`10` intra-paper retained in `plates/`; `8` cross-version eLife duplicates removed) |

## 2. Final Visually Verified Verdicts (`0%` Visual False Positives)

- **🔴 Hard Cross-Treatment / Fraudulent Image Fabrication (`L1`)**: **0 / 117**
- **🟠 Qualified — Undisclosed Same-Condition Control-Image Reuse (`L2`)**: **2 / 117**
- **🟢 Clean within audited OA image corpus**: **115 / 117 (98.3%)**

### Qualified `L2` Finding #1 — `10.7554/elife.81792` (*eLife* 2023, `PMC9848388`, `PMID: 36622102`)
- **Title**: *Kindlin-2 inhibits TNF/NF-κB-Caspase 8 pathway in hepatocytes to maintain liver development and function.*
- **Author Role**: Corresponding author (`12/13`, non-last).
- **Panels**: **Figure 5d (`con`, H/E, p.10)** vs **Figure 6d (`con`, H/E, p.12)** — also mirrored in the `.sa2` PDF (`plate_13`).
- **Metrics**: `inliers = 292`, `inlier_ratio = 1.000`, `NCC = 0.940`, `HP-NCC = 0.931`, `scale = 1.004×`, `rot = 0.0°`, `overlap = 77,682 px`.
- **Visual & Context Verification**: Inspected `plate_12_intra_PMC9848388_vs_PMC9848388.jpg`, `context_pages/PMC9848388_p10.jpg`, and `context_pages/PMC9848388_p12.jpg`. The two `con` liver H&E micrographs are identical with no shared-control disclosure in the Figure 6 caption, even though surrounding staining panels (F4/80, Ki67, CK19, α-Sma, TUNEL) and bar plots represent distinct cohorts (`N=6` in Fig. 5 vs `N=8` in Fig. 6). Because both panels represent the `con` control condition, this is calibrated strictly as **`L2` (Undisclosed Control-Image Reuse)**. (Prior status: unretracted, no linked erratum; note this DOI already appeared separately in the prior Source Data Excel `L1` tally.)

### Qualified `L2` Finding #2 — `10.1038/s41385-018-0018-3` (*Mucosal Immunology* 2018, `PMID: 30082707`)
- **Title**: *Colonic epithelial mTORC1 promotes ulcerative colitis through COX-2-mediated Th17 responses.*
- **Author Role**: Last & corresponding author (`18/18`).
- **Panels**: **Figure 2f (`WT`, `DSS`, H&E, p.4)** vs **Figure 4c (`WT+DSS`, `Control`, H&E, p.6)**.
- **Metrics**: `inliers = 200`, `inlier_ratio = 1.000`, `NCC = 0.982`, `HP-NCC = 0.954`, `scale = 0.676×`, `rot = 0.0°`, `overlap = 51,300 px`.
- **Visual & Context Verification**: Inspected `plate_14_intra_pmid_30082707_vs_pmid_30082707.jpg`, `context_pages/pmid_30082707_p4.jpg`, and `context_pages/pmid_30082707_p6.jpg`. The Figure 4c `WT+DSS Control` image is a `0.676×` cropped/rescaled view of the exact same colonic H&E micrograph from Figure 2f (near-zero residual in the Inferno diffmap across overlapping crypts; only scale bars shift). No shared-control disclosure appears in the Figure 4 caption. Because both panels represent the `WT+DSS` control condition, this is calibrated strictly as **`L2` (Undisclosed Cropped/Rescaled Control-Image Reuse)**. (Prior status: unretracted, no linked erratum.)

## 3. Benign Candidates Rejected After Visual Inspection

| Plate | Paper / Scope | Benign Reason |
|---|---|---|
| `plate_01`–`plate_08` (removed) | eLife `.sa2/.sa3` vs `PMC` | Same-paper version/peer-review duplicates |
| `plate_09` | `10.1038/s41413-018-0041-8` | Duplicate PDF xref/transparency layer on same page |
| `plate_10`, `plate_11` | `10.21037/atm-21-5583` | Single-channel green fluorescence vs multi-channel Merge |
| `plate_15` | `10.64898/2026.07.05.736555` | Identical stacked-bar legend (`HSCs`..`ProEryth`) |
| `plate_16` | `10.1038/s41593-026-02422-w` | Different Morris Water Maze trajectories sharing tracking template |
| `plate_17` | `10.1038/s43587-021-00165-w` | Different bar+dot plots sharing Prism color/axis template |
| `plate_18` | `10.3389/fcell.2021.653724` | Repeated rotated text label (`OE-SPTBN1`) |

## 4. Prior Notices Logged Separately (FP-8 & FP-9)

- **Retracted**: `0`
- **Expression of Concern (EOC)**: `1` — `10.1302/2046-3758.144.bjr-2024-0327.r1` (`PMC12002088`, *Bone and Joint Research* 2025, author pos `8/11`, non-corresponding).
- **Published Corrections / Errata (`12` notices across `2022–2026`)**: logged separately in `image_verdicts.json` (including corrections for `10.1038/s41413-018-0041-8`, `10.1038/s41467-021-26302-y`, `10.1038/s41413-022-00211-2`, `10.1038/s41413-022-00204-1`, `10.7554/elife.83069`, `10.1038/s43587-022-00285-x`, `10.1016/j.biopha.2022.113566`, `10.1016/j.jgg.2020.11.005`, `10.1093/biolre/ioac104`, `10.1021/acsami.3c05861`, `10.1038/s41419-026-08784-0`, `10.1007/s10549-026-07918-4`).
