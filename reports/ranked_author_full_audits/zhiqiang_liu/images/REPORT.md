# Modality 3: Legal OA Image Forensics Audit — Rank 54: Zhiqiang Liu (刘志强)

- **Subject**: Zhiqiang Liu (刘志强) — Shandong Cancer Hospital / Tianjin Medical University (Physiology & Pathophysiology) / MD Anderson Cancer Center (Lymphoma & Myeloma) / UT Health San Antonio (Pathology)
- **Anchor IDs**: ORCID `0000-0002-0677-8097` (primary anchor), OpenAlex `A5100415088` (**homonym-contaminated**: 353 works included unrelated authors at Shihezi Univ, Xi'an Univ of Sci & Tech, NBER, Central Univ of Finance & Economics, Kunsan National Univ — strictly purged!)
- **Audit Scope**: Legal open-access PDFs downloaded on R2 (`OMP_NUM_THREADS=4`, 4 workers), lossless native-DPI embedded raster extraction via PyMuPDF, automatic composite sub-panel segmentation, 2-stage CV screening (exact SHA-256 + D4 pHash + RootSIFT/RANSAC + Bio-HP-NCC + specialized Western-blot strip HP-NCC), and mandatory high-resolution visual `read_file` verification gate (`MediaResolution="high"`).

## 1. Disambiguation & Exact Clean Denominators

| Stage / Metric | Count | Notes |
|---|---:|---|
| OpenAlex `A5100415088` raw works | 353 | **Severely homonym-polluted**; NOT used unverified |
| ORCID `0000-0002-0677-8097` EuropePMC `AUTHORID` records | 55 | Guaranteed exact author identity |
| Extra strict `ForeName+Aff+Topic` EuropePMC additions | 28 | Filtered down after purging 8 homonyms/non-experimental items |
| Homonyms / unrelated items explicitly purged | 8 | `PMC7930675` (CNN localization), `PMC4643922` (striatal neurodegeneration), `PMC7446277` (thyroid nodule CNN), `PMC5355268` (HPV16 E7), `PMC4224409` (rat trigeminal), `PMC4097262` (case series), `PMC12277822` (consensus), `PMC13740842` (2027) |
| Clean disambiguated PMCID corpus | **48** | 34 ORCID-verified + 14 strict myeloma/hematology affiliation-verified |
| Legal OA (`isOpenAccess=Y`) PMCID papers | **33** | 15 non-OA PMC papers excluded (no paywall/403 bypass) |
| Legal OA PDFs successfully retrieved | **15 / 33** | 18 returned HTTP 403 / non-PDF (cleanly skipped) |
| **Figure-bearing OA papers screened** | **14** | `PMC4645519` is a 1-page conference abstract with 0 images |
| Raw full-DPI embedded figure rasters extracted | **130** | Lossless PDF xref extraction |
| Atomic sub-panels segmented & indexed | **1,173** | 308 `wb_strip`, 132 `wb_or_gray`, 168 `micrograph_color`, 84 `fluorescence`, 480 `photo_or_plot`, 1 `chart_or_text` |
| Intra-paper pairs screened (RootSIFT+RANSAC) | **59,705** | 458 automated alerts (`bio_hp_ncc >= 0.45`, `inliers >= 12`) |
| Intra-paper WB strip pairs screened (HP-NCC D4) | **2,378** | 74 automated alerts (`ncc >= 0.78`) |
| Cross-paper pairs screened (D4 pHash) | **627,628** | 12 shortlist (`dist <= 10`), 2 verified automated alerts |
| **Evidence plates generated & visually inspected (`read_file` high)** | **25** | 2 cross-paper + 23 top intra-paper / WB / secondary biological candidates |
| **Verified `L1` / `L2` image anomalies** | **0 / 14** | **14 / 14 (100.0%) CLEAN** in legally accessible OA PDF subset |

## 2. Screened Figure-Bearing Legal OA Papers (14 / 14 CLEAN)

| PMCID | Year | Journal | Role | Pages | Raw Imgs | Sub-Panels | Visual Result |
|---|---:|---|---|---:|---:|---:|---|
| `PMC3431299` | 2012 | *PLoS One* | middle | 10 | 6 | 26 | CLEAN |
| `PMC3858321` | 2013 | *PLoS One* | first | 13 | 7 | 58 | CLEAN (label FPs ruled out: Plates 05, 08) |
| `PMC3887062` | 2014 | *PLoS One* | first | 11 | 7 | 80 | CLEAN (label FP ruled out: Plate 04) |
| `PMC5833852` | 2018 | *Cell Death & Disease* | last | 12 | 8 | 95 | CLEAN (label, cartoon, paired Hoechst/Nanog FPs ruled out: Plates 07, 18, 23) |
| `PMC7150446` | 2020 | *Journal of Cancer* | last | 8 | 4 | 13 | CLEAN (publisher logo FP ruled out: Plate 01) |
| `PMC7884723` | 2021 | *Nature Communications* | last | 14 | 7 | 118 | CLEAN |
| `PMC7892339` | 2021 | *Oncogene* | last | 11 | 6 | 63 | CLEAN (label FP ruled out: Plate 10) |
| `PMC8767114` | 2021 | *Frontiers in Oncology* | last | 8 | 30 | 124 | CLEAN (WB border/2-band & label FPs ruled out: Plates 19, 20, 24) |
| `PMC8843744` | 2022 | *J. Clin. Investigation* | last | 14 | 7 | 73 | CLEAN |
| `PMC8882236` | 2022 | *Clin. Transl. Medicine* | last | 60 | 18 | 140 | CLEAN (accepted-manuscript duplicate appendix Figures 2, 3, 4, 6, 7, 8, 9 ruled out: Plates 09, 11–14, 16, 17) |
| `PMC9998874` | 2023 | *Nature Communications* | last | 19 | 9 | 150 | CLEAN (single-channel vs Merge & pie-chart legend FPs ruled out: Plates 15, 21, 22) |
| `PMC11108777` | 2024 | *Oncogene* | last | 10 | 7 | 114 | CLEAN (schematic timeline & label FPs ruled out: Plates 02, 03, 06) |
| `PMC11540504` | 2024 | *Journal of Cancer* | middle | 9 | 6 | 71 | CLEAN (publisher logo & schematic timeline FPs ruled out: Plates 01, 02, 25) |
| `PMC11782520` | 2025 | *Nature Communications* | middle | 16 | 8 | 48 | CLEAN |

*(Note: `PMC4645519` [2015, *JITC*] is a 1-page conference abstract with 0 embedded figures; excluded from figure-bearing denominator.)*

## 3. Summary of All 25 Visually Inspected Evidence Plates

Every single automated candidate passed the mandatory local high-resolution `read_file` visual gate and was verified as **BENIGN**:

- **Cross-paper (2 plates)**:
  - `01_cross_PMC11540504_vs_PMC7150446.jpg` (`sha256` exact, `ncc=1.0000`, `inl=158`): *Ivyspring / Journal of Cancer* publisher banner/logo on page 1.
  - `02_cross_PMC11108777_vs_PMC11540504.jpg` (`ncc=0.8767`, `inl=67`): Reused vector mouse-dosing timeline schematic (`0, 21, 24, 27, 30, 33, 36` days) across two 2024 lab papers — schematic template, not experimental data.
- **Intra-paper (23 plates)**:
  - Text/axis/legend labels (`03`, `04`, `05`, `07`, `08`, `10`, `21`, `22`, `24`): Identical font labels (`Lano./RSL3+Lano.`, `ATRA+melphalan`, `Ctrl IgG/αMCP-1`, `Mock`, `Medium/RANKL`, `OBM+ CM^Ctrl`, `INPP4B-OE`, pie-chart legend labels with distinct percentages).
  - Vector schematics/icons (`06`, `18`, `25`): Timeline arrows and pathway icons (`Hdac4/Nanog`).
  - Accepted-manuscript duplicate appendix (`09`, `11`, `12`, `13`, `14`, `16`, `17`): 60-page `PMC8882236` PDF contains two complete copies of Figures 2–9 (pages 41–50 vs 52–59).
  - Paired single-channel fluorescence (`15`, `23`): `HP1γ` vs `Merge` (`PMC9998874` Fig. 6d) and `Hoechst 33342` vs `Nanog` (`PMC5833852` Fig. 7b).
  - WB border + generic 2-band HP-NCC false positives (`19`, `20`): `PMC8767114` Fig. 4 — thick black borders inflated NCC to `0.980`, while CLAHE zoom & 4× Inferno diffmap prove clearly distinct band shapes, angles, and background micro-grain.

## 4. Limitations & Hygiene

- **Legal access boundary**: 15 non-OA PMC papers and 18 OA papers whose publisher endpoints returned HTTP 403 were cleanly skipped (zero paywall/bot-check bypass). Therefore this finding applies strictly to the **14 figure-bearing legally accessible OA PDFs** (`0/14` anomalies, `100.0%` CLEAN).
- **Hygiene**: All bulky temporary PDFs, raw extracted rasters, and sub-panel crops were deleted from R2 after plate generation. Zero `/home/` paths or raw emails appear in this report or companion JSON.
