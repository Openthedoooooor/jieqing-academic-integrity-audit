# Cluster C153 Report — Ring-1 Escalation of M5's 4 *Nat Commun* Hubs & Flagship Chemistry/Materials Wave-2

**Date**: 2026-12-20 | **Compute**: R1 (`~/audit_C153_materials_chem_w2/`, max 6 threads) | **Overlap vs Prior Audits**: `doi_overlap = 0` (`37,413` excluded DOIs incl. master L1, `audit.science`, M5) | **Verified FP Rate**: `0.0%`

## 1. Exact Clean Denominators

| Cohort | Manifest | Scanned (`>=1` wb) | Workbooks (incl. `.zip`/`.xls`) | Clean | **`L1`** | **`L2`** | **`L1` Rate** |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Arm 1 — Ring-1 (4 M5 Hubs, non-seed)** | 16 | **16** | 54 | 14 | **1** | **1** | **6.25%** (`12.50%` L1+L2) |
| **Arm 2 — Flagship Chem/Catal/Energy/Mat W2** | 115 | **113** | 598 | 111 | **2** | **0** | **1.77%** |
| **Combined C153** | 131 | **129** | **652** | **125** (`96.90%`) | **3** | **1** | **2.33%** |

### Per-Hub & Per-Journal Breakdown

| Arm | Hub / Journal | Scanned | Workbooks | Role (Last / Co-Sen / Mid) | Clean | L1 | L2 | Clean % |
|---|---|---:|---:|---|---:|---:|---:|---:|
| arm1_ring1 | `R1_BUCEA_ChongChenWang` | 2 | 2 | 2 / 0 / 0 | 2 | **0** | 0 | 100.00% |
| arm1_ring1 | `R1_Donghua_HongzhiWang` | 9 | 18 | 4 / 0 / 5 | 8 | **0** | 1 | 88.89% |
| arm1_ring1 | `R1_Guizhou_SongYang` | 4 | 33 | 0 / 2 / 2 | 3 | **1** | 0 | 75.00% |
| arm1_ring1 | `R1_Nankai_YushengLi` | 1 | 1 | 0 / 0 / 1 | 1 | **0** | 0 | 100.00% |
| arm2_flagship_w2 | `W2_Nature_Catalysis` | 22 | 121 | 22 / 0 / 0 | 21 | **1** | 0 | 95.45% |
| arm2_flagship_w2 | `W2_Nature_Chemistry` | 17 | 129 | 18 / 0 / 0 | 16 | **1** | 0 | 94.12% |
| arm2_flagship_w2 | `W2_Nature_Communications` | 11 | 15 | 11 / 0 / 0 | 11 | **0** | 0 | 100.00% |
| arm2_flagship_w2 | `W2_Nature_Energy` | 18 | 97 | 18 / 0 / 0 | 18 | **0** | 0 | 100.00% |
| arm2_flagship_w2 | `W2_Nature_Nanotechnology` | 16 | 91 | 16 / 0 / 0 | 16 | **0** | 0 | 100.00% |
| arm2_flagship_w2 | `W2_Nature_Sustainability` | 12 | 57 | 12 / 0 / 0 | 12 | **0** | 0 | 100.00% |
| arm2_flagship_w2 | `W2_Nature_Synthesis` | 17 | 88 | 18 / 0 / 0 | 17 | **0** | 0 | 100.00% |

## 2. Verified New Findings (All Unretracted, `updated-by = None`, Visually Confirmed Against Published PDFs)

| Tier | Arm | DOI | Published | Journal | PI / Institution (Role) | Mechanism | Evidence |
|---|---|---|---|---|---|---|---|
| **L1** | arm1_ring1 (R1_Guizhou_SongYang) | [10.1038/s41467-026-80194-4](https://doi.org/10.1038/s41467-026-80194-4) | 2026 | *Nature Communications* | Guizhou University (Center for R&D of Fine Chemicals) (Heng Zhang (last); Heng Zhou (first); Song Yang (middle co-author); middle_coauthor (target hub Song Yang); Heng Zhang last) | `constant_ratio` | [evidence_80194_Fig4j_MS.jpg](./evidence_80194_Fig4j_MS.jpg) |
| **L1** | arm2_flagship_w2 (W2_Nature_Chemistry) | [10.1038/s41557-026-02283-7](https://doi.org/10.1038/s41557-026-02283-7) | 2026 | *Nature Chemistry* | University of Science and Technology of China (USTC) (Shu-Hong Yu; last/corresponding) | `exact_block_copy` | [evidence_2283_FigS25_gCD.jpg](./evidence_2283_FigS25_gCD.jpg) |
| **L1** | arm2_flagship_w2 (W2_Nature_Catalysis) | [10.1038/s41929-026-01624-6](https://doi.org/10.1038/s41929-026-01624-6) | 2026 | *Nature Catalysis* | Department of Chemistry, Zijingang Campus, Zhejiang University, Hangzhou, China (Qi Wu; last/corresponding) | `exact_block_copy` | [evidence_1624_FigS7_UVVis.jpg](./evidence_1624_FigS7_UVVis.jpg) |
| **L2** | arm1_ring1 (R1_Donghua_HongzhiWang) | [10.1038/s41467-025-64955-1](https://doi.org/10.1038/s41467-025-64955-1) | 2025 | *Nature Communications* | Donghua University (Hongzhi Wang; last/corresponding) | `source_data_copy_paste_overwrite` | [evidence_64955_FigS22b_EC.jpg](./evidence_64955_FigS22b_EC.jpg) |

## 3. Detailed Forensic Notes & Visual Evidence

### L1 — `10.1038/s41467-026-80194-4` (*Nature Communications*, 2026)
- **Attribution**: Heng Zhang (last); Heng Zhou (first); Song Yang (middle co-author) — Guizhou University (Center for R&D of Fine Chemicals) (`middle_coauthor (target hub Song Yang); Heng Zhang last`)
- **Summary**: Published 2026-12-07 (unretracted, updated-by=None). MOESM6_ESM.xlsx (<f>=0), sheet 'Fig. 4j' (Co3O4 Mott-Schottky plot, -0.80 to +0.56 V): ALL 69/69 data points satisfy C^-2(1000 Hz) / C^-2(2000 Hz) === 0.87999990 (std=1.104e-6, CV=1.255e-6; 54/69 rows match round(0.88 * 2000 Hz, -3) identically), vs internal negative control Fig. 4i (BWO: CV=1.751e-2, 14,000x larger variance!) and 3000 Hz/2000 Hz in Fig. 4j (CV=2.893e-2). Multiplying by constant 0.88 forces the flat-band x-intercept (-1.09 V) to match identically. Additionally, both Fig. 4i (BWO, -0.50 V) and Fig. 4j (Co3O4, -0.80 V) start with identical 3000 Hz value 657,174,000. Visually verified on published PDF Fig. 4j. Fair attribution: Song Yang is middle co-author; same Guizhou Univ lab (Center for R&D of Fine Chemicals) as M5 L1 10.1038/s41467-026-80057-y.
- **Visual Plate**: [evidence_80194_Fig4j_MS.jpg](./evidence_80194_Fig4j_MS.jpg)

### L1 — `10.1038/s41557-026-02283-7` (*Nature Chemistry*, 2026)
- **Attribution**: Shu-Hong Yu — University of Science and Technology of China (USTC) (`last/corresponding`)
- **Summary**: Published 2026-11-27 (unretracted, updated-by=None). MOESM2_ESM.xlsx (<f>=0), sheet 'FigS25' (Supplementary Fig. 25, mirror-symmetric MCD and g_CD spectra of Fe3O4@SiO2-ThT with 2 nm, 5 nm, and 10 nm SiO2 shells across 0-1.4 T): while all three MCD datasets (C2-C12, C29-C39, C56-C66) and the 5 nm g_CD dataset (C42-C52) are distinct, ALL 11/11 g_CD columns for 10 nm (C69-C79) are bit-identical 2,001-row clones (22,011 identical cells, max_abs_diff=0.0, including baseline noise 7.07104e-5, 8.72715e-5, 9.10052e-5 and carried-over typo '1.4 T-Fe3O4 (15 nm)@SiO2(5 nm)-ThT') of the 2 nm g_CD columns (C15-C25). Visually verified on MOESM1_ESM.pdf p.28 Supplementary Fig. 25, where red panel c (10 nm g_CD) visibly reproduces orange/brown panel a (2 nm g_CD).
- **Visual Plate**: [evidence_2283_FigS25_gCD.jpg](./evidence_2283_FigS25_gCD.jpg)

### L1 — `10.1038/s41929-026-01624-6` (*Nature Catalysis*, 2026)
- **Attribution**: Qi Wu — Department of Chemistry, Zijingang Campus, Zhejiang University, Hangzhou, China (`last/corresponding`)
- **Summary**: Published 2026-10-30 (unretracted, updated-by=None). MOESM4_ESM.xls (BIFF8), sheet 'Supplementary_Fig7' (UV-vis absorbance spectra, 700.0-202.5 nm, 996 wavelengths): three supposedly distinct solutions — 'NADP+' (C3), 'NADP++2a' (C5), and '2a' (C8) — are bit-identical across ALL 996/996 wavelengths (max_abs_diff=0.0 for NADP+ vs NADP++2a, 9.97e-18 for 2a), including random instrument baseline noise (-0.0046, -0.0047, -0.0046, -0.0046, -0.0046, -0.0044) and the 280-300 nm UV shoulder. Visually verified on MOESM1_ESM.pdf p.9 Supplementary Fig. 7, where the legend plots all three curves identically superimposed.
- **Visual Plate**: [evidence_1624_FigS7_UVVis.jpg](./evidence_1624_FigS7_UVVis.jpg)

### L2 — `10.1038/s41467-025-64955-1` (*Nature Communications*, 2025)
- **Attribution**: Hongzhi Wang — Donghua University (`last/corresponding`)
- **Summary**: Published 2025-11-12 (unretracted, updated-by=None). MOESM6_ESM.xlsx (<f>=0), sheet 'S22' (panel S22b, 380-1100 nm): 'After cycling: Bleached' (C11) and 'After cycling: Colored' (C12) are bit-identical across 721/721 rows (max_abs_diff=0.0, e.g., [5.2, 5.0, 4.8, 4.6, 4.4]). Visually verified against MOESM1_ESM.pdf p.14 Supplementary Fig. 22b, which displays authentic distinct red solid ('Bleached', ~70% peak) and red dashed ('Colored', ~25% peak) curves. Strictly graded L2 (Source Data copy-paste overwrite, not L1 fabrication).
- **Visual Plate**: [evidence_64955_FigS22b_EC.jpg](./evidence_64955_FigS22b_EC.jpg)

## 4. Zero-False-Positive Rejection Highlights

- **XPS Shirley background/envelope `decimal_tail_lock`**: dozens of alerts across Arm 1 & Arm 2 (`Ni2p`, `Co2p`, `Bi4f`, `Cu+`, `Mo4+`) verified as benign XPS deconvolution exports.
- **Theoretical / physical formulas**: *Nat Catal* `1601-z` (`EE = 1.18/V × FE` grid lines), `1650-4` (COMSOL boundary-layer stoichiometry), *Nat Chem* `2275-7` (`0.75 × CE` capacity), *Nat Nanotechnol* `2309-8` (voltage x-axis scaling), *Nat Synthesis* `1203-4` & *Nat Commun* `80234-z` (NMR/DOS x-axis shifts), *Nat Commun* `66045-8` (`Time (s)` oscilloscope stacking offsets).
- **Smooth 2D contour maps & exponential fits**: *Nat Commun* `51525-0` (EXAFS wavelet transform grid), `79294-y` (TRPL decay fits), `79598-z` (`Point` vs `Line` fits).
- **Fair Role Attribution**: On `10.1038/s41467-026-80194-4` (`L1`), Guizhou Univ `Song Yang` is a **middle co-author** (first: `Heng Zhou`; last: `Heng Zhang`), though from the **exact same lab** (`Center for R&D of Fine Chemicals of Guizhou University`) as M5's `L1` `10.1038/s41467-026-80057-y`. On `10.1038/s41467-025-64955-1` (`L2`), the published PDF `Supplementary Fig. 22b` is authentic; only the Source Data Excel overwrote `Colored` with `Bleached`.