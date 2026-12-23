# Cluster C253 — Ring-1 Same-PI & Ring-2 School Escalation on `C250` ZZU Hits (`Chongxin Shan` & `Weihua Chen`, Zhengzhou University)

- **Date**: 2026-12-21
- **Compute**: R2 (`104 CPUs, 503 GiB RAM`); zero heavy CPU/network loops locally on Windows.
- **Seed Exclusion (Zero Double-Counting)**: Strictly excluded both `C250` seed papers from all `C253` counts:
  - `PMC11850603` (`10.1038/s41467-025-57026-y`, `PMID: 39994188`, `Chongxin Shan`)
  - `PMC12254247` (`10.1038/s41467-025-61603-6`, `PMID: 40645968`, `Weihua Chen`)
- **Hardened Guardrails (`SKILL.md` §5)**: API-only live PubMed + Crossref `(DOI ↔ PMID ↔ Title)` verification (`retracted=False, erratum=False`), dual `workbook_total_formulas` vs `target_range_formulas` reporting, verbatim Excel headers, `.zip` ESM unpacking & legacy `.xls` BIFF8 parsing, precision-aware rounding/zero-crossing FP checks, visual inspection of every proof plate, and calibrated investigation-priority grading.

## 1. Per-Hub & Per-Arm Clean Denominators (`30` Papers, `24` Unique PIs, `57` Workbooks)

| Arm | Hub | Scope & Exclusions | Years | Scanned | Unique PIs | Workbooks | New L1 | New L2 | Clean | New L1 % | Mechanism (`1X` / `SYNTH`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Arm1_R1` | `ChongxinShan_R1` | Chongxin Shan (ZZU, non-seed) | 2020–2026 | 6 | 1 | 10 | 0 | **1** | 5 | 0.00% | `1 / 0` |
| `Arm1_R1` | `WeihuaChen_R1` | Weihua Chen (ZZU Chem/Energy, excl. HUST namesakes) | 2020–2026 | 2 | 1 | 12 | 0 | 0 | 2 | 0.00% | `0 / 0` |
| **Arm1 Subtotal** | **Ring-1 Same-PI** | Both non-seed PI cohorts | 2020–2026 | **8** | **2** | **22** | **0** | **1** | **7** | **0.00%** | **`1 / 0`** |
| `Arm2_R2` | `ZZU_Physics_R2` | ZZU School of Physics (excl. Shan) | 2022–2026 | 3 | 3 | 6 | 0 | 0 | 3 | 0.00% | `0 / 0` |
| `Arm2_R2` | `ZZU_ChemMat_R2` | ZZU Chemistry / Materials (excl. Chen & Shan) | 2022–2026 | 19 | 19 | 29 | **2** | **1** | 16 | **10.53%** | `2 / 1` |
| **Arm2 Subtotal** | **Ring-2 School** | Distinct non-seed last authors (zero pre-sub) | 2022–2026 | **22** | **22** | **35** | **2** | **1** | **19** | **9.09%** | **`2 / 1`** |
| **TOTAL** | **`C253_ALL`** | **All non-seed arms combined** | 2020–2026 | **30** | **24** | **57** | **2** | **2** | **26** | **6.67%** | **`3 / 1`** |

> **Denominator transparency**: Under strict EuropePMC OA + PMC XML affiliation locks, `ChongxinShan_R1` yielded 6 non-seed Source Data papers (10 `.xlsx`, including 1 `.zip` bundle unpacked), `WeihuaChen_R1` yielded 2 non-seed papers with **12 `.xlsx` workbooks unpacked from Springer Nature `.zip` ESM bundles** (`PMC10287750`, `PMC13350880`; HUST/bioinformatics namesakes strictly excluded), `ZZU_Physics_R2` exhausted all 3 matching non-seed distinct-PI OA Source Data papers (6 `.xlsx`), and `ZZU_ChemMat_R2` yielded 19/20 non-seed distinct-PI papers (29 `.xlsx`/`.xls`).

## 2. Priority Investigation Findings (`L1`, `N = 2` — Both in `ZZU_ChemMat_R2`)

### L1 Hit #1 — `PMC9256667` (`ZZU_ChemMat_R2`, `Miao Du`, `last_author`)
- **Citation**: *Nature Communications* (2022) | `DOI: 10.1038/s41467-022-31561-4` | `PMID: 35790749` | `retracted=False`, `erratum=False`
- **Title**: *Bixbyite-type Ln2O3 as promoters of metallic Ni for alkaline electrocatalytic hydrogen evolution*
- **File**: `41467_2022_31561_MOESM3_ESM.xlsx` (`Sheet: 'Figure 2d'`)
- **Formula Separation**: `workbook_total_formulas = 0` | `target_range_formulas = 0`
- **Mechanism**: **`EXACT_1X_CLONE`**
- **Quantitative Finding**:
  - Verbatim headers: `Q1='Ni/Sm2O3'` (`Q` = overpotential, `R` = TOF) vs `S1='Ni'` (`S` = overpotential, `T` = TOF).
  - Across all `n = 120` rows (`R2:R121` vs `T2:T121`): **`120 / 120` (100.0%) Y-values are bit-for-bit identical (`diff = 0.0`, irregular 8–10 dp floats such as `-0.00847296`, `-0.006573312`, `-0.005779584`)**, while **all `120 / 120` X-axis overpotential coordinates (`Q` vs `S`) differ** (`Q[k] - S[k]` spans `[-49.9150, -0.0235] mV`).
- **Evidence**: [PMC9256667_Fig2d_NiSm2O3_vs_Ni_ExactY_Clone.jpg](file:///d:/coding/论文审查/reports/cluster_C253_zzu_shan_chen_r1_r2/evidence/PMC9256667_Fig2d_NiSm2O3_vs_Ni_ExactY_Clone.jpg) (visually verified).

### L1 Hit #2 — `PMC10119309` (`ZZU_ChemMat_R2`, `Qun Xu`, `last_author`)
- **Citation**: *Nature Communications* (2023) | `DOI: 10.1038/s41467-023-38012-8` | `PMID: 37080974` | `retracted=False`, `erratum=False`
- **Title**: *Strong ferromagnetism of g-C3N4 achieved by atomic manipulation*
- **File**: `41467_2023_38012_MOESM3_ESM.zip::XPS.xlsx`
- **Formula Separation**: `workbook_total_formulas = 0` | `target_range_formulas = 0`
- **Mechanism**: **`EXACT_1X_CLONE`**
- **Quantitative Finding**:
  - Two distinct synthesis-pressure sheets — `'B-C3N4-20 MPa'` (`AL5='O1s'`, `AO5:AS5`) vs `'B-C3N4-16 MPa'` (`AC1:AG1`) — share **bit-for-bit identical** fitted XPS deconvolution arrays across all 5 columns and all `112` binding-energy rows (**`560 / 560` exact numbers, `diff = 0.0`**):
    - `Peak Sum` (`AO` vs `AC`): `112/112` exact
    - `Background` (`AP` vs `AD`): `112/112` exact
    - `Peak 1` (`AQ` vs `AE`): `112/112` exact
    - `Peak 2` (`AR` vs `AF`): `112/112` exact
    - `Peak 3` (`AS` vs `AG`): `112/112` exact
- **Evidence**: [PMC10119309_XPS_20MPa_vs_16MPa_ExactClone.jpg](file:///d:/coding/论文审查/reports/cluster_C253_zzu_shan_chen_r1_r2/evidence/PMC10119309_XPS_20MPa_vs_16MPa_ExactClone.jpg) (visually verified).

## 3. Qualified / Secondary Findings (`L2`, `N = 2`)

- **`PMC13216274` (`ChongxinShan_R1`, `Chongxin Shan`, `last_author`)** — *Nat Commun* 2026 | `DOI: 10.1038/s41467-026-71355-6` | `PMID: 41927552` | `retracted=False`, `erratum=False` | `wb_total_formulas=0`, `target_range_formulas=0`. Mechanism: `EXACT_1X_CLONE` (sample-label swap). In `41467_2026_71355_MOESM3_ESM.xlsx`, XRD curves `DC-1` and `DC-3` are inverted between `Fig. 2f` and `Fig. S1` (`Fig. 2f!B4='DC-1' == Fig. S1!F4='DC-3'`, `8,998/8,998`; `Fig. 2f!D4='DC-3' == Fig. S1!D4='DC-1'`, `8,998/8,998`; `DC-2` matches identically). Strictly graded `L2`. [Evidence JPG](file:///d:/coding/论文审查/reports/cluster_C253_zzu_shan_chen_r1_r2/evidence/PMC13216274_Fig2f_vs_FigS1_DC1_DC3_Swap_L2.jpg).
- **`PMC13575217` (`ZZU_ChemMat_R2`, `Jia-Nan Zhang`, `last_author`)** — *Nat Commun* 2026 | `DOI: 10.1038/s41467-026-76420-8` | `PMID: 42736276` | `retracted=False`, `erratum=False` | `wb_total_formulas=0`, `target_range_formulas=0`. Mechanism: `SYNTHETIC_SCALAR_AFFINE_SHIFT_OR_FORMULA`. In `41467_2026_76420_MOESM6_ESM.xls` (`Sheet: 'Fig S49'`, `AC1='Fif S49e'`), unlabeled adjacent LSV columns `AD` and `AE` satisfy `AE / AD = 4/3 = 1.333333` across `1,183 / 1,200` rows within `±1e-4` (residual spike is purely the zero-crossing). Strictly graded `L2` because `1 / 0.75 = 4/3` could reflect undisclosed `0.75 cm²` electrode-area normalization. [Evidence JPG](file:///d:/coding/论文审查/reports/cluster_C253_zzu_shan_chen_r1_r2/evidence/PMC13575217_FigS49_AD_AE_4thirds_Ratio.jpg).

## 4. Key Benign FP Exclusions (Verified `CLEAN`)

- **`PMC13350880` (`WeihuaChen_R1`, `Weihua Chen`, `Nat Commun` 2026)**: Midpoint alerts on `1i` and `S7` were a precision-threshold artifact (`1e-5` tolerance swallowed currents on the `1e-6 A/cm²` scale).
- **`PMC10154325` (`ZZU_ChemMat_R2`, `Siyu Lu`, `Nat Commun` 2023)**: `Figure_3a` ratio `1.650165×` converts `j (mA cm⁻²)` to `j (mA mg_Ru⁻¹)` (benign catalyst-loading normalization).
- **`PMC12518808` / `PMC12592413` / `PMC13493775` / `PMC10006417` / `PMC12923899`**: Exact matches were shared x-axis grids (`Wavelength`, `Frequency`, `2θ`, `R`), same-sample main-vs-SI re-plots, or explicit `Fitted Y` curves.
