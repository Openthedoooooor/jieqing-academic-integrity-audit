# Modality 3 Report: Legal OA Image Forensics — Rank 134 Xinhua Zhang (`张新华`)

- **Institution**: Department of Urology, Zhongnan Hospital of Wuhan University
- **ORCID**: `0000-0003-0267-428X` | **OpenAlex**: `A5100380936` *(note: OpenAlex exhibited homonym contamination merging Hebei Medical Univ, Nantong Univ, Yancheng Third People's Hosp, Northeast Agricultural Univ, etc.; strictly bypassed via PubMed EFetch XML + ORCID + co-author firewall)*
- **Seeds**: `10.3389/fonc.2021.630706` (`PMC8103545`, **IMAGE SEED — RE-VERIFIED**) and `10.1038/s41419-022-04522-4` (`PMC8786955`, **BLAST seed — image-clean**)

## 1. Strict Homonym Firewall & Clean Denominators

| Metric | Count | Breakdown |
|---|---:|---|
| Candidate PMIDs discovered | 139 | ORCID + PubMed (`Zhang, Xinhua` / `Xin-Hua`) + WHU/Zhongnan + Albert Einstein/`DiSanto` network |
| PubMed EFetch XML articles parsed | 139 | Full author, affiliation, ORCID, and `CommentsCorrectionsList` check |
| **Rejected homonyms / non-target** | **66** | `no_zhang_xinhua_author`: 56, `homonym_target_aff`: 5, `wrong_or_missing_aff`: 3, `non_strict_forename_unanchored`: 2 |
| **Verified career papers** | **73** | `pre-2022`: **43**, `2022–2026`: **30** |
| **Verified legal OA PMCID papers** | **48** | `pre-2022`: **28**, `2022–2026`: **20**; `last_or_corr`: **40**, `middle`: **5**, `first`: **3** |
| **Readable OA papers harvested (AWS S3)** | **44** | `pre-2022`: **24**, `2022–2026`: **20**; `last_or_corr`: **40**, `middle`: **3**, `first`: **1** |
| Unreadable / no S3 figure files | 4 | `PMC2694216`, `PMC3328089`, `PMC3340899`, `PMC5616035` |
| Native-DPI figures harvested | 389 | Legal AWS S3 `pmc-oa-opendata` |
| Subpanels extracted / feature-indexed | 1,431 / 1,378 | `mixed_photo`: 1,195, `chart_or_plot`: 236 (`53` low-texture skipped) |
| Prior journal notices in OA corpus | 1 | `PMC4998454` (`10.1097/md.0000000000003862`, 2016) has PubMed `ErratumIn` (`PMID 31265618`); `0` Crossref notices |

## 2. 2-Stage CV Screening Summary

- **Intra-paper pairs checked**: `36,755`
- **Cross-paper pairs screened (Stage 1 dHash/HP-NCC)**: `948,753` → **Stage 2 RootSIFT/RANSAC**: `1,624`
- **Total CV candidates**: `192` (`intra_figure`: `162`, `intra_paper_cross_fig`: `26`, `cross_paper`: `4`)
- **Plates rendered & visually inspected (`read_file`, high res)**: `26` candidate plates + `2` dedicated native-DPI verification/zoom plates (`seed_PMC8103545_fig3A_vs_fig6A_diffmap.jpg`, `check_PMC11511810_fig4_fig5_NC_zoom.jpg`)

## 3. Priority Image Seed Re-Verification (`10.3389/fonc.2021.630706` / `PMC8103545`)

- **Live Notice Status**: `CLEAN` (no retraction, erratum, or expression of concern on Crossref or PubMed as of 2026-12-24).
- **Verdict**: **`CONFIRMED_DUPLICATION`** (independently rediscovered blind by 2-stage CV as `plate_11`, score=`0.732`, inliers=`58`, `HP-NCC=0.769`; re-verified at native DPI from AWS S3 `fonc-11-630706-g0003.jpg` [669×522] vs `fonc-11-630706-g0006.jpg` [669×425]).
  1. **Figure 3A → Figure 6A (Down) Pixel-Level Duplication**:
     - Figure 3A (two-gene risk signature OS curve, Y-axis `Survival probability`) is duplicated into Figure 6A-Down (claimed GEPIA2 single-gene `HCST` DFS curve, Y-axis altered to `Survival rate`, X-axis `Time(years)` → `Time (years)`).
     - After anisotropic bounding-box + ECC affine alignment of the KM curve interior: **`Raw-NCC = 0.99281`**, **`HP-NCC = 0.96897`**, **`RGB-NCC = 0.99247`**, **`MAD = 2.60 / 255`** (JPEG compression floor; 4× Inferno diffmap virtually solid black).
     - Identical `p=5.64e-14` and identical 22 risk-table counts: High risk `245 196 146 115 79 46 19 11 2 0 0`; Low risk `246 218 176 148 111 70 43 19 11 4 1`.
  2. **Independent Secondary Discrepancy — Figure 6B (6-Order-of-Magnitude P-Value Mismatch)**:
     - Rendered plot footer in `fonc-11-630706-g0006.jpg`: **`# Events: 92; Global p-value (Log-Rank): 5.7508e-11`**, `AIC: 836.47; Concordance Index: 0.76`.
     - Published XML/PDF caption of Figure 6B: **`5.7508e−05`** (1,000,000× discrepancy!).
  3. **Minor template/typo artifacts**: Figure 3B Y-axis reads `"Ture positive rate"`; Figure 3C heatmap gene label reads `"FGCR2B"`.
- **Plates**: `plates/seed_PMC8103545_fig3A_vs_fig6A_diffmap.jpg`, `plates/seed_PMC8103545_fig3_native.jpg`, `plates/seed_PMC8103545_fig6_native.jpg`, `plates/plate_11_intra_paper_cross_fig_PMC8103545_PMC8103545.jpg`.

## 4. Net-New Full-Career Image Audit Findings (Remaining 43 Readable OA Papers)

- **Net-new confirmed duplications**: **`0`** (`0%` false-positive rate).
- **BLAST Seed `10.1038/s41419-022-04522-4` (`PMC8786955`)**: Image-clean (`plate_20`, `plate_22` visually cleared as distinct BPH-1 vs WPMY-1 experiments and distinct flow cytometry plots).
- **Notable Visually Cleared Candidates**:
  - `cross_paper` `PMC11367987` ↔ `PMC7244086` (`plate_01`–`03`): Distinct flow cytometry scatter clouds & quadrant percentages (shared `PI PE-A`/`FITC-A` axis template).
  - `cross_paper` `PMC3949994` ↔ `PMC4616444` (`plate_04`): Standard PRISMA flowchart templates with distinct numbers (`n=72/8` vs `n=2315/26`).
  - `intra_paper_cross_fig` `PMC11511810` Fig 4 vs Fig 5 (`plate_10`, `plate_15`, plus zoomed `check_PMC11511810_fig4_fig5_NC_zoom.jpg`): High-res diffmap (`MAD=15.16/255`) confirms all Collagen I / α-SMA cell clusters in the `NC` immunofluorescence row are spatially distinct (high `Raw-NCC=0.9333` caused solely by the shared grid/border layout).
  - `PMC8380814` (`plate_18`, `plate_26`): Shared word `"Supplementary"` and legitimate single-channel green vs merged green+DAPI immunofluorescence.
  - `PMC4616444`, `PMC4162615`, `PMC5380255`, `PMC6640086`, `PMC11978649`: Shared meta-analysis table/axis labels, distinct bar charts, or legitimately repeated subgroup data (`0.98 [0.96, 1.00]`).
