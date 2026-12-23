# Cluster C239: C232 Escalation Audit (Ring-1 Same-PI Non-Seed + Ring-3 BUAA Independent Baseline)

- **Server**: R2 (104 CPUs) | **Parent Cluster**: `C232` (`BUAA` `2/20 = 10.0%`, `NUAA` `1/20 = 5.0%`, `ECNU` `1/20 = 5.0%`)
- **Strict Exclusions**: All `4` C232 seed papers (`PMC12868616`, `PMC13408150`, `PMC13454346`, `PMC13106720`), all `68` C232 PMCIDs, and all **`20` C232 BUAA last-author PIs** (caught & replaced spelling variant `Yongbiao Zhang` `PMC13601536` → `Shiteng Zhao` `PMC13280498`).
- **Totals**: **`24` papers scanned** (`86` workbooks: `84` `.xlsx`/`.xlsm` + `2` `.xls`) → **`23` clean**, **`0` confirmed L1 (`0.0%`)**, **`1` confirmed L2 (`Source Data Excel` copy-paste discrepancy)**, **`0` Crossref retractions/errata**.

## Exact Per-Arm & Per-Hub Denominators

| Arm | Hub | Target PI / Cohort | Institution | Year | Scanned | Roles (`L/CC/Co`) | Workbooks | Clean | L1 | L2 | L1 Rate | Errata |
| :--- | :--- | :--- | :--- | :---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Arm 1** | `PI_GSWang_BUAA` | Guang-Sheng Wang | Beihang Univ. | 2019–2026 | **2** | 2/0/0 | 2 | 2 | **0** | 0 | **0.0%** | 0 |
| **Arm 1** | `PI_YiDu_BUAA` | Yi Du | Beihang Univ. | 2019–2026 | **1** | 0/0/1 | 1 | 1 | **0** | 0 | **0.0%** | 0 |
| **Arm 1** | `PI_YingguangLi_NUAA` | Yingguang Li | NUAA | 2019–2026 | **0** | 0/0/0 | 0 | 0 | **0** | 0 | — | 0 |
| **Arm 1** | `PI_DiLi_ECNU` | Di Li | ECNU | 2019–2026 | **1** | 0/0/1 | 1 | 1 | **0** | 0 | **0.0%** | 0 |
| **Arm 2** | `BUAA_R3` | 20 Distinct BUAA PIs | Beihang Univ. | 2022–2026 | **20** | 14/6/0 | 82 | 19 | **0** | **1** | **0.0%** | 0 |

## Verified Findings (0.0% FP Discipline)

### L1 Findings: **0**
Neither Arm 1 (`0/4`) nor Arm 2 (`0/20`) yielded a confirmed published-figure **L1** fabrication/cloning hit. Combined across **C232 + C239**, Beihang University's independent *Nature Communications* baseline is now **`2/40 (5.0%)`** (`2/20` in C232 + `0/20` in C239).

### L2 Finding: **1** (`Source Data Excel` Packaging / Copy-Paste Discrepancy)
- **`[BUAA_R3] PMC10598018`** (`10.1038/s41467-023-42053-4`, 2023 *Nature Communications*, **Shaoting Tang**, Beihang University)
  - Workbook: `41467_2023_42053_MOESM3_ESM.xlsx` (`<f>=0` across entire workbook)
  - Location: `Fig. S3!D (R_middle)` vs `Fig. S3!E (R_bottom)`
  - Finding: **1,000/1,000** brain regions are bit-for-bit identical to **15 decimal places** (`max_dev = 0.000e+00`, `unique_vals = 998`, $P < 10^{-300}$), both giving `min=0.118, max=0.486, Pearson r=-0.4094`, whereas `R_top` is distinct (`0/1000` matches, `min=0.060, max=0.485, r=-0.2390`).
  - **Visual Verification ([PMC10598018_figS3_p7-07.jpg](file:///d:/coding/%E8%AE%BA%E6%96%87%E5%AE%A1%E6%9F%A5/reports/cluster_C239_c232_buaa_nuaa_ecnu_r1/evidence/PMC10598018_figS3_p7-07.jpg))**: The published PDF Supplementary Fig. S3 displays **three genuinely distinct subjects** — Top (`[0.06, 0.48]`, $\rho = -0.24$), Middle (`[0.12, 0.49]`, $\rho = -0.41$, $P = 0.002$), Bottom (`[0.08, 0.63]`, $\rho = -0.62$, $P = 0.000$). Consequently, this is strictly downgraded from **L1 → L2** (Source Data Excel column copy-paste error, **not** a cloned published figure).

## Key Benign False-Positive Traps Explicitly Eliminated
1. **`[PI_GSWang_BUAA] PMC12949119` (`figure 2.A`/`2.B`, `.xls`)**: `const_ratio_affine` `slope=0.8000000` is the exact XRD `2 Theta` step-grid ratio (`0.01228°/0.01535°`); Intensity columns are completely independent.
2. **`[PI_DiLi_ECNU] PMC11224317`**: `54` `EXACT_CURVE_CLONE` hits are benign XPS single-peak deconvolution fits (fit envelope == single peak) plus `Control`/`MPA`/`MPA-PEAI` reference re-plots across Supplementary Figs. 5, 16, 17, 19, 20.
3. **`[BUAA_R3] PMC9135695` (`Figure 5d`)**: Sparse `g_Fe-N(r)` radial distribution function (`184/199` exact zeros; non-zero peaks differ sharply, `max_dev=1119`).
4. **`[BUAA_R3] PMC11079074` (`Supp. Fig. 9`)**: Smoothly varying ratio (`0.92497`–`0.93246`, 100 unique 6-dp ratios), not a constant shift; ICLAC `'222'` alert is a numeric match to `NVD (222.6 mV cm-2 K-1)`.
5. **`[BUAA_R3] PMC11511858`, `PMC13457886`, `PMC11006672`, `PMC13616967`, `PMC13830783`, `PMC13785676`**: Cohort `age` columns, duplicate summary sheets, alternate variable labels, RGB reference re-plots, `V+` voltage x-axis grids, and theorem-verification exact `0.25` theoretical identities.

## Evidence
- `evidence/PMC10598018_figS3_p7-07.jpg` (300-DPI visual verification confirming L2 downgrade)
