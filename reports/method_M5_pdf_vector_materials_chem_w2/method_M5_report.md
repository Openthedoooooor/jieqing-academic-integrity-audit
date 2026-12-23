# Method Wave M5 Report — PDF Vector Spectra & Source Data Scaling Forensics (Chinese Biomaterials, Nanomedicine & Bio-Electrochemistry)

**Date**: 2026-12-20 | **Compute**: R1 (`~/audit_M5_vector_materials/`, max 8 threads) | **Overlap vs Prior Audits**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` (`1,961` excluded DOIs) | **Verified FP Rate**: `0.0%`

## 1. Exact Clean Denominators

| Metric | Count | Notes |
|---|---:|---|
| Fresh Chinese OA Manifest (2022–2026) | **409** | Zero overlap asserted programmatically |
| **Unique Audited Papers (PDF ∪ Excel)** | **260** | **`255` clean (`98.08%`)**, `4` L1, `1` L2 |
| **PDFs Vector-Scanned (`PyMuPDF/fitz`)** | **255** | `18` automated hits → **`18/18` visually verified benign** (`0` L1/L2) |
| **Source Data Excel Papers Scanned** | **110** | **`277` OOXML/BIFF8 workbooks** (incl. `.zip` SI & `.xls`) |
| **Confirmed `L1` (Hard Verified)** | **4** | **`3.64%`** of Excel papers (**`4.17%`** of *Nat Commun* Excel!) |
| **Confirmed `L2` (Packaging / Copy-Paste)** | **1** | Source Data overwrite where published SI PDF plot is authentic |
| **Clean Excel Papers** | **105** | **`95.45%` CLEAN** |

### By Journal

| Journal | Manifest | PDFs Scanned | Excel Papers | Workbooks | Unique Audited | Clean | L1 | L2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *Nature Communications* | 120 | 120 | 96 | 220 | 120 | 115 | **4** | 1 |
| *Nano-Micro Letters* | 80 | 78 | 0 | 0 | 78 | 78 | **0** | 0 |
| *ACS Nano* | 35 | 34 | 0 | 0 | 34 | 34 | **0** | 0 |
| *Journal of Nanobiotechnology* | 65 | 9 | 5 | 11 | 14 | 14 | **0** | 0 |
| *Nature Materials* | 15 | 14 | 9 | 46 | 14 | 14 | **0** | 0 |
| *Advanced Science* | 75 | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| *Bioactive Materials* | 4 | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| *Nature Nanotechnology* | 15 | 0 | 0 | 0 | 0 | 0 | **0** | 0 |

## 2. Verified New Hits (All Unretracted, December 2026 *Nature Communications*, `<f> = 0`)

| Tier | DOI | Published | Institution (Last/Corr PI) | Mechanism | Evidence Summary |
|---|---|---|---|---|---|
| **L1** | [10.1038/s41467-026-80057-y](https://doi.org/10.1038/s41467-026-80057-y) | 2026-12 | Guizhou University (Song Yang) | `constant_offset_shift` | Published 2026-12-14 (unretracted, updated-by=None). MOESM12_ESM.xlsx (<f>=0 across entire workbook), sheet 'Fig. 2i' XRD (2theta=30.00-80.00 deg, step 0.02 deg): ALL 2,501/2,501 data points — including both diffraction peaks (e.g., 36.38 deg: 32,110.58824 vs 55,540.00000) and random Poisson counting noise (e.g., 30.00 deg: 15,022.25484 vs 38,451.66660) — satisfy ZnO@Ta-Cu(F) - ZnO === +23,429.41176 with std = 9.07e-12 (1 unique difference across 2,501 rows, P < 10^-1000). Visually verified on published Fig. 2i. |
| **L1** | [10.1038/s41467-026-79914-7](https://doi.org/10.1038/s41467-026-79914-7) | 2026-12 | Nankai University (Yusheng Li) | `constant_ratio` | Published 2026-12-18 (unretracted, updated-by=None). Hidden inside .zip Source Data (z0_Source_Data-Figures_1-5.xlsx & z0_Source_Data-Supplementary_Information.xlsx, <f>=0 in both): 653 spectral points share exact non-physical multiplier 1.155000000 (P < 10^-500). In 'Figure 5c' (2D in-situ PL heatmap, 500-800 nm), C14/C17 === 1.155000000 across 301/301 wavelengths (CV=3.36e-9, with distinct C15/C16 in between). In 'Figure S13g' (C20/C18) and 'Figure S13h' (C11/C10), mean ratio = 1.154999982 across 176/176 wavelengths each (CV=2.56e-7). Visually verified on Fig. 5. |
| **L1** | [10.1038/s41467-026-80250-z](https://doi.org/10.1038/s41467-026-80250-z) | 2026-12 | Donghua University (Hongzhi Wang) | `exact_block_copy` | Published 2026-12-09 (unretracted, updated-by=None). MOESM5_ESM.xlsx (<f>=0), sheet 'S4': ALL 4,998/4,998 infrared emission spectral points are bit-identical (max_abs_diff = 0.0) between 2 V and 4 V (while 1 V and 3 V differ completely). Visually verified in MOESM1_ESM.pdf Supplementary Fig. 4a, where 2 V (dotted) and 4 V (solid) overlap identically while 3 V sits higher. |
| **L1** | [10.1038/s41467-026-80107-5](https://doi.org/10.1038/s41467-026-80107-5) | 2026-12 | Beijing University of Civil Engineering and Architecture (Chong-Chen Wang) | `exact_midpoint_triplet` | Published 2026-12-10 (unretracted, updated-by=None). MOESM6_ESM.xlsx (<f>=0), sheet 'Fig. 3a': 14/14 experimental groups (7/7 UV + 7/7 Dark; 13/14 ordered, 14/14 sorted — Aniline Dark ordered [-0.01961, -0.02940, -0.00982]) are exact hardcoded symmetric triplets [M - delta, M, M + delta] matching the 'average' and 'error bar' columns to 5 decimal places (P < 10^-60; note: either synthetic triplicates or undisclosed mean+/-SD back-calculation into raw n=3 replicate columns). |
| **L2** | [10.1038/s41467-026-81157-5](https://doi.org/10.1038/s41467-026-81157-5) | 2026-12 | Peking University (Shaojun Guo) | `source_data_copy_paste_overwrite` | Published 2026-12-19 (unretracted, updated-by=None). MOESM5_ESM.xlsx (<f>=0), sheet 'Fig.S9': panel b is mislabeled 'CuNC-TiO2' (published figure is 'Cu foil') and contains panel a's ('Pt1/CuNC-TiO2') Raw EXAFS column verbatim (248/248 identical rows, max_abs_diff=0.0), while the 'fit' column differs on 247/248 rows. Visually verified against MOESM1_ESM.pdf p.10 Fig. S9b, which displays authentic distinct Cu foil data (+5.2/-6.6). Strictly graded L2 (not L1 fabrication). |

## 3. Visual Evidence Plates

- **`10.1038/s41467-026-80057-y` (`L1`, Guizhou Univ, `Fig. 2i` XRD)**: [evidence_80057_Fig2i_XRD.jpg](./evidence_80057_Fig2i_XRD.jpg)
- **`10.1038/s41467-026-79914-7` (`L1`, Nankai Univ, `Fig. 5c` PL heatmap, inside `.zip`)**: [evidence_79914_Fig5c_PL.jpg](./evidence_79914_Fig5c_PL.jpg)
- **`10.1038/s41467-026-80250-z` (`L1`, Donghua Univ, `Fig. S4a` IR emission)**: [evidence_80250_FigS4a_IR.jpg](./evidence_80250_FigS4a_IR.jpg)
- **`10.1038/s41467-026-81157-5` (`L2`, Peking Univ, `Fig. S9b` EXAFS)**: [evidence_81157_FigS9_EXAFS.jpg](./evidence_81157_FigS9_EXAFS.jpg)

## 4. Key Methodological Findings

1. **Zero-FP Visual Gate Saves High-Impact False Accusations**: All **18/18** automated PDF vector matches across `255` PDFs were visually cleared as benign (thermal PL series, explicitly labeled `Au9(B)` / `Fe foil×0.5` / `Co foil×0.5` cross-panel standards, Raman gate-voltage series, DFT band structures, DNA calibration curves, schematic icons, text outlines). Similarly, inspecting `MOESM1_ESM.pdf` p.10 for **`10.1038/s41467-026-81157-5`** (Peking Univ) proved `Fig. S9b` is an `L2` Source Data copy-paste overwrite rather than `L1` fabrication.
2. **ZIP Archive Unpacking Remains Essential**: **`10.1038/s41467-026-79914-7`** (Nankai Univ, `B = 1.155 × A` across `653` spectral points) hid inside two `.xlsx` files packaged inside a `.zip` Source Data bundle.
3. **Fresh December 2026 Source Data Yield Is Very High**: Among `96` *Nature Communications* papers with Source Data Excel (mostly December 2026 Articles in Press), **`4/96 = 4.17%`** exhibited hard **`L1`** numerical anomalies (`constant_offset_shift` XRD clone, `constant_ratio` `1.155×` PL clone, `exact_block_copy` `2 V ≡ 4 V` IR clone, and `14/14` exact symmetric midpoint triplets) plus **`1/96 = 1.04%`** `L2` Source Data overwrite.
