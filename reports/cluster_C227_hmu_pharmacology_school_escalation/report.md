# Cluster C227 — Harbin Medical University Dept. of Pharmacology School Escalation

- **Generated**: `2026-12-21T02:02:24Z`
- **Server**: R2 (`104 CPUs / 503 GiB RAM`, 0% local heavy compute)
- **Prior Seeds Strictly Excluded**: `C188` L1 (`PMID 42409820` / `PMC13473089`, `Zhenwei Pan*`, `Yanjie Lu*`, `Baofeng Yang*`), `C196` L2 (`PMID 33483496` / `PMC7822959`, `Zhenwei Pan*`, `Benzhi Cai` 1st, `Yanjie Lu` mid, `Baofeng Yang*`), `C220` L1 (`PMID 39341821` / `PMC11439048`, `Yanjie Lu*`, `Baofeng Yang` mid), `C220` L2 (`PMID 42014700` / `PMC13287685`, `Benzhi Cai*`). Also excluded `C220` clean `PMC13212910` (`Zhimin Du*`, *Nat Commun* 2026) and `C188` L2 `PMC12117116`.

## 1. Headline Result (0.0% FP Gate)

- **Arm 1 (HMU Pharmacology School, strictly non-seed)**: **`1/7 (14.29%)`** verified **new Hard-Core Excel L1** (`PMC11790877` / `PMID 39900896`, *Nat Commun* 2025, `Benzhi Cai*` last, `with_Baofeng_Yang=False`), **`1/7 (14.29%)`** verified **new ICLAC v14 L2** (`PMC10394019` / `PMID 37528093`, *Nat Commun* 2023, `Baofeng Yang` mid, `Yanjie Lu` mid, `L02`), **`5/7`** `scanned_clean`. Additional `129` XML-only non-seed papers screened for ICLAC v14: **`0/129`** true hits (1 numeric FP `PMC8516278` `p=0.222`).
- **Arm 2 (HMU Non-Pharmacology Control, N=20 distinct PIs)**: **`0/20 (0.00%)`** verified **Excel L1**, **`1/20 (5.00%)`** verified **ICLAC v14 L2** (`PMC13136303` / `PMID 41833955`, *Nat Commun* 2026, `Zheng Wang`, `HL7702`), **`19/20`** `scanned_clean`.
- **School-Level Convergence (incl. 4 prior seeds, context only)**: **`3/11 (27.27%)`** Excel-audited Nature Portfolio papers are verified **L1** (`Zhenwei Pan*` 2026, `Yanjie Lu*` 2024, `Benzhi Cai*` 2025 — **three distinct PIs across separate laboratories** inside HMU Dept. of Pharmacology, with independent workbook creators `'张英姿'/'Mie'` vs `'菁'/'WPS_1506341316'`!), and **`6/11 (54.55%)`** are **L1+L2**.

## 2. Per-PI & Per-Arm Denominators

| Hub / Core PI | Arm | New Excel | First | Last | Middle | w/ Baofeng Yang | New L1 | New L2 | Clean | Prior Seed L1 | Prior Seed L2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Yanjie Lu (吕延杰)` | `Arm1_Core_PI` | 2 | 0 | 0 | 2 | 2 | **0** | **1** | 1 | 2 | 1 |
| `Baofeng Yang (杨宝峰)` | `Arm1_Core_PI` | 3 | 0 | 1 | 2 | 3 | **0** | **1** | 2 | 2 | 1 |
| `Benzhi Cai (蔡本志)` | `Arm1_Core_PI` | 2 | 0 | 1 | 1 | 0 | **1** | **0** | 1 | 0 | 2 |
| `Haihai Liang (梁海海)` | `Arm1_Core_PI` | 3 | 0 | 0 | 3 | 1 | **0** | **0** | 3 | 0 | 0 |
| `Hongli Shan (单宏丽)` | `Arm1_Core_PI` | 1 | 0 | 0 | 1 | 1 | **0** | **0** | 1 | 0 | 0 |
| `Zhimin Du (杜智敏)` | `Arm1_Core_PI` | 0 | 0 | 0 | 0 | 0 | **0** | **0** | 0 | 0 | 0 |
| `HMU Pharmacology School (Deduplicated Non-Seed Excel)` | `Arm1_Total` | 7 |  |  |  | 3 | **1** | **1** | 5 | 2 | 2 |
| `HMU Non-Pharmacology Control (Distinct PIs)` | `Arm2_Total` | 20 |  |  |  | 0 | **0** | **1** | 19 | 0 | 0 |

## 3. Verified New Hits (0.0% FP)

### `C227-H01` — **L1 (Excel Hard-Core)** — `PMID=39900896` | `PMC11790877` | *Nature Communications* (2025)
- **DOI**: `10.1038/s41467-025-56384-x` | **Core PI**: `Benzhi Cai` (`last`, `with_Baofeng_Yang=False`)
- **File**: `41467_2025_56384_MOESM4_ESM.xlsx` (`<f> = 0` across all 117 sheets XML; `creator='菁'`, `lastModifiedBy='WPS_1506341316'`)
- **Evidence**: Across **two physically distinct proliferation assays**, `fig7c` (`Ki67`, `AR-Neo+shWdr75-EV`, `G5:G9`) and `fig7d` (`EdU`, `AR-Neo+shWdr75-EV`, `F6:F10`) contain **5/5 consecutive values identical to 9 decimal places** (`2.524502525, 3.074127368, 2.828065134, 3.482008862, 3.450554652`; $P < 10^{-40}$). Internal negative control: the other 3 groups in the exact same two sheets (`Ctl`, `AR-Neo-EV`, `AR-Neo+shNC-EV`) share `0/5` matches. Zero disclosure in PMC XML.
- **Crossref Status**: retracted=`False`, erratum=`False`.

### `C227-H02` — **L2 (ICLAC v14 Table 1)** — `PMID=37528093` | `PMC10394019` | *Nature Communications* (2023)
- **DOI**: `10.1038/s41467-023-40327-5` | **Core PIs**: `Baofeng Yang` (`middle`), `Yanjie Lu` (`middle`), `with_Baofeng_Yang=True`
- **Evidence**: Undisclosed experimental use of HeLa-contaminated **`L02`** (`HL-7702 / L-02`, `ICLAC-00161`) 6 times (MS, volcano plot, heatmap) with zero mention of HeLa, misidentification, contamination, ICLAC, or STR.

### `C227-H03` — **L2 (ICLAC v14 Table 1, Arm 2 Control)** — `PMID=41833955` | `PMC13136303` | *Nature Communications* (2026)
- **DOI**: `10.1038/s41467-026-70583-0` | **Core PI**: `Zheng Wang` (Non-Pharmacology Control)
- **Evidence**: Undisclosed experimental use of HeLa-contaminated **`HL7702`** (`ICLAC-00161`) described as a 'normal liver cell line' (Supplementary Fig. 9b), **accompanied by a false authentication claim** (*"none of the cell lines employed in our study were listed in the database of commonly misidentified cell lines maintained by the International Cell Line Authentication Committee and NCBI Biosample"*).

## 4. Exact Fisher Exact Tests (HMU Pharmacology School vs HMU Non-Pharmacology)

| Comparison | Contingency Table | Odds Ratio | Two-Sided *P* | One-Sided *P* (greater) |
|---|---|---:|---:|---:|
| **New-Only Excel L1** (`1/7` vs `0/20`) | `[[1,6],[0,20]]` | `∞` | `0.2593` | `0.2593` |
| **New-Only L1+L2** (`2/7` vs `1/20`) | `[[2,5],[1,19]]` | `7.60` | `0.1556` | `0.1556` |
| **School-Wide incl. 4 Seeds, Excel L1** (`3/11` vs `0/20`) | `[[3,8],[0,20]]` | `∞` | **`0.0367`** | **`0.0367`** |
| **School-Wide incl. 4 Seeds, L1+L2** (`6/11` vs `1/20`) | `[[6,5],[1,19]]` | **`22.80`** | **`0.0036`** | **`0.0036`** |

## 5. False Positives Ruled Out (Symmetric 0.0% FP Discipline)

- **Arm 1**: `PMC11294447` (`Haihai Liang` mid, FUMA/ANNOVAR GWAS LD-proxy SNP tables), `PMC9293912` (`Baofeng Yang`/`Yanjie Lu`/`Hongli Shan` mid, GraphPad Prism Tukey summary rows), `PMC8516278` (`p=0.222` clinical table vs ICLAC `222`).
- **Arm 2**: `PMC13128965` (`222` randomized patient count vs ICLAC `222`), `PMC12913728` (Kaplan-Meier PFS vs subgroup forest plot of same subjects), `PMC12644673` (R `ggtree` phylogenetic/GO tree layout coordinates), `PMC13369925` (`y=-x+1` complementary proportions), `PMC13768188` (`y=100x-100` percentage change), `PMC12796250` (UV-vis spectra at adjacent wavelengths; `pH 6.8` reference curve shared between Fig. 4c and Supplementary Fig. 17).