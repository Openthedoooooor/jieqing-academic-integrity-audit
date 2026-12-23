# Cluster C259 — Final 4 Major 985/C9 Engineering-Materials Giants Clean-Denominator Control

**Scope**: `XJTU (西安交通大学, excl. XJTLU)` / `NWPU (西北工业大学)` / `BIT (北京理工大学, excl. BJUT)` / `UESTC (电子科技大学)` — **`N = 60` (`15` per hub)**, `2023–2026` *Nature Communications / Communications* OA Source Data Excel, **1 paper per distinct last-author PI**, executed on **R2** with **zero pre-subtraction** and post-hoc overlap tagging against `live_unique_l1_papers_master.csv`.

## 1. Per-Hub Clean Denominators & Mechanism Split

| Hub | Institution | `N` | L1 Total (`New` / `Overlap`) | L2 | Clean | L1 Rate | `EXACT_1X_CLONE` | `SYNTHETIC` | Post-Hoc Overlap Tags |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **XJTU** | Xi'an Jiaotong University (excl. XJTLU) | 15 | **2** (`1` / `1`) | 0 | 13 | 13.33% | 2 | 0 | `PMC13365428` (`cluster_C3_xjtu_li`) |
| **NWPU** | Northwestern Polytechnical University | 15 | **0** (`0` / `0`) | 0 | 15 | 0.00% | 0 | 0 | NONE |
| **BIT** | Beijing Institute of Technology (excl. BJUT) | 15 | **0** (`0` / `0`) | 0 | 15 | 0.00% | 0 | 0 | NONE |
| **UESTC** | Univ. Electronic Sci. & Tech. of China | 15 | **1** (`0` / `1`) | 0 | 14 | 6.67% | 1 | 0 | `PMC13284245` (`cluster_C118_ecust_uestc_swu_seu_bnu_r1`) |
| **TOTAL** | **All 4 Hubs Combined** | **60** | **3** (`1` / `2`) | **0** | **57** | **5.00%** | **3** | **0** | `2/60` overlaps (`C3`, `C118`) |

- **Live Crossref/PubMed Status**: `60/60` API-locked, `60/60 CLEAN` (`0` retracted, `0` correction).
- **Investigation-Tier Calibration**: All 3 anomalies are classified as **`🔴 Priority Investigation`** (reproducible quantitative anomalies in published Source Data Excel workbooks; no claim of intentional misconduct without lab notebooks/raw instrument files/author response).

## 2. Verified `L1` Findings (`3` Total: `1` NEW + `2` Post-Hoc Overlap Re-Verified)

1. **`🔴 Priority Investigation` [NEW] — `XJTU` | `PMC13376943` (`PMID: 42106339`, `DOI: 10.1038/s41467-026-72420-w`, *Nature Communications*, 2026, Renyi Shi)**
   - **Mechanism**: `EXACT_1X_CLONE` (`wb_total_formulas = 0`, `target_range_formulas = 0`).
   - **Artifact**: `41467_2026_72420_MOESM3_ESM.xlsx`, sheet `'Figure 6 '` (`Figure 6b` fluorescence spectra).
   - **Exact Finding**: Column `D` (verbatim header `'LaCoO3'`, `D3:D383`) and Column `F` (verbatim header `'LCFO'`, `F3:F383`) are **381/381 bit-for-bit identical** across `320–700 nm` (`max|Δ| = 0.0e+00`, `mean_dp = 4.9`, stochastic photon-counting noise spanning `-4,500` to `+9,500` a.u.).
   - **Evidence Plate**: [PMC13376943_Fig6b_LaCoO3_vs_LCFO.jpg](file:///d:/coding/论文审查/reports/cluster_C259_xjtu_nwpu_bit_uestc/evidence/PMC13376943_Fig6b_LaCoO3_vs_LCFO.jpg) (visually inspected).

2. **`🔴 Priority Investigation` [Post-Hoc Overlap: `cluster_C3_xjtu_li`] — `XJTU` | `PMC13365428` (`PMID: 42098154`, `DOI: 10.1038/s41467-026-72821-x`, *Nature Communications*, 2026, Ning Huang)**
   - **Mechanism**: `EXACT_1X_CLONE` (`wb_total_formulas = 10` [only time-step `A5=A4+5` formulas], `target_range_formulas = 0`).
   - **Artifact**: `41467_2026_72821_MOESM4_ESM.xlsx`, sheets `'Fig. 3j'` and `'Fig. S4i'`.
   - **Exact Finding**: `6` consecutive FRAP droplet pairs (`droplet#12..17` `M2:R30` vs `droplet#26..31` `AA2:AF30`) are each **29/29 bit-for-bit identical** (`mean_dp = 5.55–5.76`), plus `Fig. S4i` `WT#6 == WT#7` (**19/19 identical**, `mean_dp = 6.47`).
   - **Evidence Plate**: [PMC13365428_Fig3j_droplet_clones.jpg](file:///d:/coding/论文审查/reports/cluster_C259_xjtu_nwpu_bit_uestc/evidence/PMC13365428_Fig3j_droplet_clones.jpg) (visually inspected).

3. **`🔴 Priority Investigation` [Post-Hoc Overlap: `cluster_C118_ecust_uestc_swu_seu_bnu_r1`] — `UESTC` | `PMC13284245` (`PMID: 42014404`, `DOI: 10.1038/s41467-026-72215-z`, *Nature Communications*, 2026, Fan Dong)**
   - **Mechanism**: `EXACT_1X_CLONE` (`wb_total_formulas = 0`, `target_range_formulas = 0`).
   - **Exact Finding**: Re-verified prior C118 `exact_block_copy` across `41467_2026_72215_MOESM9_ESM.xlsx` (`25` cross-sheet exact curve clones).

## 3. Notable Benign False-Positive Traps Rejected During Zero-FP Gate
- **`PMC13249880` (`UESTC`, Yuan Lin)**: `19` raw `ZERO_FORMULA_1D_AFFINE` alerts (`r=1.0`, `y=1.60000228x`) were caused by a **single leverage outlier row (`r3`: Temperature `50` vs `80` °C)** above 50 actual `~0.0001` mA current readings. Rejected 100%.
- **`PMC13407897` (`NWPU`, Xuetao Gan)**: `PARTIAL_GROUP_FIXED_DELTA` (`+0.4667`) in `Fig. 4d` was the **autocorrelator delay-time x-axis spacing** between adjacent QNPD units. Rejected 100%.
- **`PMC13153403` / `PMC13469624` / `PMC13796942` / `PMC13870270`**: Standard Hartree→eV (`*27.2114`), `% normalization`, `TPM/ppm`, and `clusterProfiler` `pi0`-scaled `qvalue` formulas. Rejected 100%.
- **`PMC13388974` (`UESTC`, Xin Jiang)**: Shared `WT` control curve across `Fig. 1b/2e/3f/5f` (Benign Trap #1). Rejected 100%.
