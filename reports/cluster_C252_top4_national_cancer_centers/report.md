# Cluster C252 — China's Top-4 National Cancer Centers Benchmark (Zero Pre-Subtraction)

- **Total Audited Cohort**: `78/80` distinct last-author PI OA papers (`280` parsed Source Data Excel workbooks, zero pre-subtraction)
- **Post-Hoc Prior-Cluster Overlap**: `20/78` papers (tagged honestly; zero-pre-sub denominators preserved)
- **Live Status (PubMed `esummary` + Crossref API)**: `0` retracted, `2` published Corrections (`PMID 40295483`, `PMID 38331912`)
- **ICLAC v14 Cell-Line Screen (body/methods XML only)**: `0/78` Table-1 undisclosed (`L2_ICLAC`), `0/78` Table-2 (`L3`)
- **Verified Excel Anomalies**: **`1` L1 (`Priority Investigation`)** + **`1` L2 (`Qualified — Alternative Explanations Possible`)**

## Per-Cancer-Center Denominators

| Hub | Institution | Years | N Papers | Excels | Excel L1 | Excel L2 | ICLAC T1 (`L2`) | Retracted | Errata | Clean Denominator | Clean % | Post-hoc Overlap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FUSCC | Fudan University Shanghai Cancer Center | 2024-2026 | 20 | 92 | 0 | 1 | 0 | 0 | 0 | 19/20 | 95.0% | 4 |
| SYSUCC | Sun Yat-sen University Cancer Center | 2025-2026 | 20 | 53 | 0 | 0 | 0 | 0 | 1 | 20/20 | 100.0% | 2 |
| CHCAMS | Cancer Hospital, CAMS / PUMC | 2022-2026 | 18 | 76 | 1 | 0 | 0 | 0 | 1 | 17/18 | 94.4% | 1 |
| TMUCIH | Tianjin Medical University Cancer Institute & Hospital | 2023-2026 | 20 | 59 | 0 | 0 | 0 | 0 | 0 | 20/20 | 100.0% | 13 |

## Verified Findings (Hardened Zero-FP Gate Applied)

### 1. 🔴 L1 — Priority Investigation: `CHCAMS` `PMID 41193425` (`PMC12589638`, `10.1038/s41467-025-64734-y`)
- **PI**: Hezhi Fang (*Nature Communications*, 2025; dual-affiliated Wenzhou Medical University [`fangh@wmu.edu.cn`] & Cancer Hospital, CAMS/PUMC, Beijing)
- **Title**: *The integral membrane protein smim4 modulates redox balance via malate compartmentalization in pancreatic cancer.*
- **Workbook**: `Source Data File.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`, `n_sheets = 20`, `core.creator = 'e13170'`)
- **Live Status**: Unretracted, no erratum/correction (PubMed + Crossref API verified).
- **Quantitative Evidence (Adjacent-Digit Keyboard-Walk Binomial Test, null `8.0%` asc, `8.0%` desc, `16.0%` combined)**:
  - `Fig. 2` (`n=123`): desc = **`51/123 (41.5%, p=4.10e-24)`**, combined adj = **`62/123 (50.4%, p=1.01e-18)`**. Also `Fig. 2B` `SCs:CIII(UQCRC2)` `shSMIM4 #2` (`0.90, 1.32, 1.08`) duplicates `CII(SDHA)` and `SCs:CIVCI(MTCOI)` `shSMIM4 #2` (`1.13, 0.78, 1.03`) duplicates `CIII(UQCRC2)`.
  - `Fig. 7` (`n=243`): desc = **`62/243 (25.5%, p=1.83e-16)`**, combined adj = **`80/243 (32.9%, p=6.28e-11)`**.
  - `Supplementary Fig. 15` (`n=254`): asc = **`57/254 (22.4%, p=1.01e-12)`**, desc = **`50/254 (19.7%, p=2.90e-09)`**, combined adj = **`107/254 (42.1%, p=4.29e-23)`**.
  - **Pooled across all 7 sheets (`n=737`)**: desc = **`175/737 (23.7%, p=6.43e-39)`**, combined adj = **`271/737 (36.8%, p=1.61e-42)`**.
- **Post-hoc Overlap**: `NO` (100% NEW).

### 2. 🟠 L2 — Qualified (Alternative Explanations Possible): `FUSCC` `PMID 40670349` (`PMC12267757`, `10.1038/s41392-025-02306-8`)
- **PI**: Haiquan Chen (*Signal Transduction and Targeted Therapy*, 2025; Fudan University Shanghai Cancer Center)
- **Title**: *Comprehensive genomic and transcriptomic analyses reveal prognostic stratification for esophageal squamous cell carcinoma.*
- **Workbook**: `41392_2025_2306_MOESM3_ESM.xlsx` (`workbook_total_formulas = 20`, `target_range_formulas = 0`, `Sheet1`)
- **Live Status**: Unretracted, no erratum/correction (PubMed + Crossref API verified).
- **Quantitative Evidence**: Two pairs of distinct sample IDs carry bit-identical 20-gene expression vectors (`TP53`, `TTN`, `NOTCH1`, `CSMD3`, `SYNE1`, `KMT2D`, `MUC16`, etc.):
  - `V2:V21` (`LE5_17_E140050_T_F`) ≡ `AI2:AI21` (`LE4_17_E130335_T_F`) (`n=20`, `17` values `>=4 dp`, exact `0.0` diff)
  - `AO2:AO21` (`LE3_3_E130188_T_F`) ≡ `AV2:AV21` (`LE3_15_E130290_T_F`) (`n=20`, `20` values `>=4 dp`, exact `0.0` diff)
- **Qualification**: Without raw patient ID mapping / FASTQ checksums, accidental duplicate sample submission or re-sequenced same-patient specimens cannot be ruled out.
- **Post-hoc Overlap**: `NO` (100% NEW).

## Adversarial FP-Gate Rejections (Representative Benign Alerts Filtered Out)
- `FUSCC 42805981`: `D3` `mean_sq = sum_sq / 3` (ANOVA math) & MetaboAnalyst `Expected = Total * k` (Trap #3/#5).
- `CHCAMS 40234727`: `D4` `β = avg(lo_ci, up_ci)` (symmetric CI midpoint).
- `CHCAMS 38331912`: `D2b` `days / 31` integer-day difference between `PFS_Months` and `OS_Months` (Trap #3; paper also has published 2025 Correction `10.1038/s41467-025-57244-4`).
- `FUSCC 40617815`: IEEE-754 float artifact of 1-dp values (not true >=4-dp mantissa lock).
- `FUSCC 42191692`: LC-MS calibration `Area == Response` (Trap #2/#3).
- `TMUCIH 42151152`, `TMUCIH 42768009`, `CHCAMS 42768014`: Shared reference panels / public cohorts (`GSE60052`, `George's cohort`) / reshaped subsets (Trap #1/#8).
