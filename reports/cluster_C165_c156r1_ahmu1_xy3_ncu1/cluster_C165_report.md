# Cluster C165 Forensic Integrity Audit Report

**Scope**: C156 Ring-1 Escalation (*Fudan / Shanghai Inst Cardio* **Xiangdong Yang*** + *Xuzhou Medical Univ* **Cheng Xiao***) + 3 Unaudited Regional Flagship Teaching Hospitals Ring-3 Baselines (**First Affil Hosp of Anhui Medical Univ**, **Third Xiangya Hospital of CSU**, **First Affil Hosp of Nanchang Univ**).

- **Compute node**: R2 (`max 6 threads`, `~/audit_C165/`)
- **Retrieval**: Batched NCBI E-utilities (`esearch`/`efetch`/`elink`, `db=pmc` & `db=pubmed`) + direct Springer Nature / BMC / PLOS / JCI OA Source Data
- **Global exclusion set**: **39,264 DOIs**, **33,273 PMIDs**, **20,523 PMCIDs** (including all C156 seeds, `live_unique_l1_papers_master.csv`, and `audit.science` `findings_all_dedup.csv`). Programmatic overlap: **`doi_overlap = 0`, `pmid_overlap = 0`**.
- **Detectors**: Full 12-detector OOXML Excel suite (`<f>` raw inspection, `.zip/.rar/.7z` unpacked) + `seeded_stream_affine` + `fractional_tail_null_scored` + `any_position_midpoint` + closed-form clinical XML rules + ICLAC v14 Table-1/2 + live PubMed `esummary` status check (**0.0% FP after raw-evidence gate**).

## Executive Summary

- **Arm 1 — C156 Ring-1 Escalation (2020–2026)**:
  - **`Cheng Xiao*` (Xuzhou Medical Univ)**: **1/4 open-Excel papers (`25.00%`) = HARD VERIFIED `L1`!** **`PMC12084612`** (`PMID 40379709`, *Nature Communications* 2025, `UNRETRACTED_0_ERRATA`) — **2nd independent hard L1 paper** for this senior PI (exact same `core.xml lastModifiedBy='Cheng Xiao'` and multi-decimal cross-condition cloning signature as C156 seed `PMC13432146` *PLOS Biology* 2026!).
  - **`Xiangdong Yang*` (Fudan / Shanghai Inst Cardio)**: `0/2` open-Excel L1 (`2/2 = 100.0%` CLEAN; `16` OA XMLs audited; Proteome Discoverer normalized==raw reference sample `F1` in `PMC13254370` verified benign).
- **Arm 2 — 3 Regional Flagship Hospitals Ring-3 Baselines (2022–2026, distinct primary-last PIs)**:
  - **Combined Excel L1**: **`0/48` (`0.00%`, Wilson 95% CI `0.00–7.41%`)**; **Excel/Stat L2**: **`1/48` (`2.08%`)** (`PMC11294352`, AHMU1); **Excel CLEAN**: **`47/48` (`97.92%`)**.
  - **ICLAC v14 Table-1 (strictly harmonized as `L2`)**: **`10/180` (`5.56%`)** OA XMLs — **AHMU1 `3/68` (`4.41%`)**, **XY3 `1/66` (`1.52%`)**, **NCU1 `6/46` (`13.04%`)** — including **2 STR Authentication Paradox papers** (`PMC12917288` AHMU1; `PMC12869945` NCU1).
  - **Closed-form clinical XML**: `0/180` confirmed hits (1 automated regex alert `PMC10042839` `'Stage 1/59 (56.2%)'` verified benign FP).

## Per-Hub Exact Clean Denominators

| Hub | Arm | Distinct PIs (Excel) | OA XML | Open-Excel Papers | Workbooks Parsed | Numeric Cells | Formulas | Excel L1 (%) [95% CI] | Excel/Stat L2 | Excel Clean (%) | ICLAC T1 L2 / XML (%) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Fudan / Shanghai Inst Cardio — Xiangdong Yang* (杨向东)** | Arm 1: C156 Ring-1 | 1 | 16 | 2 | 5 | 954 | 0 | **0/2 (0.00%)** [0.00–65.76] | 0 | 2/2 (100.00%) | 0/16 (0.00%) |
| **Xuzhou Medical Univ — Cheng Xiao* (肖诚)** | Arm 1: C156 Ring-1 | 1 | 23 | 4 | 4 | 31,455 | 699 | **1/4 (25.00%)** [4.56–69.94] | 0 | 3/4 (75.00%) | 0/23 (0.00%) |
| **First Affil Hosp of Anhui Medical Univ (安医大一附院)** | Arm 2: Regional Hospital Ring-3 | 20 | 68 | 20 | 28 | 328,068 | 2 | **0/20 (0.00%)** [0.00–16.11] | 1 | 19/20 (95.00%) | 3/68 (4.41%) |
| **Third Xiangya Hospital of CSU (中南大学湘雅三医院)** | Arm 2: Regional Hospital Ring-3 | 16 | 66 | 16 | 32 | 1,310,433 | 2,782 | **0/16 (0.00%)** [0.00–19.36] | 0 | 16/16 (100.00%) | 1/66 (1.52%) |
| **First Affil Hosp of Nanchang Univ (南昌大学一附院)** | Arm 2: Regional Hospital Ring-3 | 12 | 46 | 12 | 26 | 1,162,837 | 0 | **0/12 (0.00%)** [0.00–24.25] | 0 | 12/12 (100.00%) | 6/46 (13.04%) |
| **Arm 1 Subtotal (C156 Ring-1: Fudan X. Yang + XZHMU C. Xiao)** | Aggregate Arm 1 | 2 | 39 | 6 | 9 | 32,409 | 699 | **1/6 (16.67%)** [3.01–56.35] | 0 | 5/6 (83.33%) | 0/39 (0.00%) |
| **Arm 2 Subtotal (3 Regional Flagship Hospitals Ring-3)** | Aggregate Arm 2 | 48 | 180 | 48 | 86 | 2,801,338 | 2,784 | **0/48 (0.00%)** [0.00–7.41] | 1 | 47/48 (97.92%) | 10/180 (5.56%) |
| **Cluster C165 Grand Total (0% Overlap)** | Grand Total | 50 | 219 | 54 | 95 | 2,833,747 | 3,483 | **1/54 (1.85%)** [0.33–9.77] | 1 | 52/54 (96.30%) | 10/219 (4.57%) |

## Hard Verified L1 Finding — Raw OOXML Evidence

### `PMC12084612` (`PMID 40379709`, *Nature Communications* 2025) — `Cheng Xiao*` (Xuzhou Medical Univ)
- **DOI**: `10.1038/s41467-025-59857-1` | **Role**: Corresponding / last author | **Status**: `UNRETRACTED_0_ERRATA`
- **Title**: *A ventral pallidum-locus coeruleus-lateral hypothalamus pathway modulates brain arousal in freely behaving and isoflurane-anesthetized male mice*
- **Artifact**: `41467_2025_59857_MOESM4_ESM.xlsx`, sheet **`Fig 4`**, `docProps/core.xml`: `creator='Xiangying Xu'`, **`lastModifiedBy='Cheng Xiao'`**, `modified='2025-04-19T02:47:36Z'`.
- **Proof**: All **15/15 consecutive 5-decimal values** (`M3:M17`, raw `<f> == None`, labeled **`GCaMP6 / NOR`**) are bit-identically cloned into independent behavioral assay **`Fig.4t GCaMP6 / Social`** (`AA3:AA17`, raw `<f> == None`):
  `5.16366, 6.83139, 5.21296, 4.48102, 4.15216, 6.19226, 8.70452, 4.46718, 7.91169, 4.50729, 4.96710, 9.74956, 5.11082, 3.44168, 3.22165`.
- Both columns feed live `AVERAGE()` formulas (`M19 = AVERAGE(M3:M17) = 5.6076626666...`, `AA19 = AVERAGE(AA3:AA17) = 5.6076626666...`), while all other 6 columns (`Rearing`, `NOR`, `Airpuff`, and `eYFP` controls) differ completely.
- **Pattern**: **2nd independent unretracted hard L1 paper** for `Cheng Xiao*` (matching C156 seed `PMC13432146` *PLOS Biology* 2026 `16/16` 6-dp cross-condition clone with identical `lastModifiedBy='Cheng Xiao'`).

## Verified L2 Findings (Strictly Harmonized — 0% Inflation of L1)

| Tier | Modality | Hub | PMCID | PMID | Year | Journal | PI | STR Paradox | Summary |
|---|---|---|---|---|---|---|---|---|---|
| `L2` | `excel_stat` | `arm2_ahmu1` | `PMC11294352` | `39090256` | 2024 | *Scientific Reports* | Mingzhen Yang | no | Conservative L2 statistical reporting defect: adj.P.Val (col F) is 100.00% bit-identical to unadjusted P.Value (col E) across all 3 DEG sheets: Table S3 (4,279/4,279 rows), Table S4 (2,889/2,889 rows), and Table S5 (2,195/2,195 rows; total 9,363/9,363). core.xml creator='ROG', lastModifiedBy='小蒲同学'. |
| `L2` | `iclac_v14` | `arm2_ahmu1` | `PMC12917288` | `41622291` | 2026 | *Scientific Reports* | Minzhi Sun | yes | ICLAC v14 Table-1 misidentified cell lines (MGC-803 & SGC-7901 -> HeLa; MKN-28 -> MKN-74) with STR Authentication Paradox: claims 'obtained from ATCC, authenticated by STR profiling'. |
| `L2` | `iclac_v14` | `arm2_ahmu1` | `PMC12572136` | `41162582` | 2025 | *Scientific Reports* | Wenbin Wang | no | ICLAC v14 Table-1 misidentified gastric cancer cell lines MGC-803 & SGC-7901 (HeLa contaminant). |
| `L2` | `iclac_v14` | `arm2_ahmu1` | `PMC12325994` | `40764649` | 2025 | *Scientific Reports* | Zhiwei Peng | no | ICLAC v14 Table-1 misidentified gastric cancer cell lines BGC-823 & MGC-803 (HeLa contaminant). |
| `L2` | `iclac_v14` | `arm2_xy3` | `PMC12612043` | `41224952` | 2025 | *Scientific Reports* | Fen Wang | no | ICLAC v14 Table-1 misidentified gastric cancer cell line SGC-7901 (HeLa contaminant). |
| `L2` | `iclac_v14` | `arm2_ncu1` | `PMC12869945` | `41495799` | 2026 | *Journal of Translational Medicine* | Bentong Yu | yes | ICLAC v14 Table-1 misidentified cell line ECA-109 (HeLa contaminant) with STR Authentication Paradox: claims 'All cell lines were authenticated by STR profiling'. |
| `L2` | `iclac_v14` | `arm2_ncu1` | `PMC10863176` | `38351014` | 2024 | *Journal of Translational Medicine* | Xu Shu | no | ICLAC v14 Table-1 misidentified gastric cancer cell lines BGC-823 & SGC-7901 (HeLa contaminant). |
| `L2` | `iclac_v14` | `arm2_ncu1` | `PMC9792463` | `36572736` | 2022 | *Scientific Reports* | Xuan Zhu | no | ICLAC v14 Table-1 misidentified hepatocyte cell line LO2 / HL-7702 (HeLa contaminant). |
| `L2` | `iclac_v14` | `arm2_ncu1` | `PMC10944813` | `38493426` | 2024 | *Cellular and Molecular Life Sciences* | Jun Deng | no | ICLAC v14 Table-1 misidentified cell lines BGC-823 (HeLa) & MKN-28 (MKN-74). |
| `L2` | `iclac_v14` | `arm2_ncu1` | `PMC9887891` | `36717783` | 2023 | *BMC Cancer* | Jiangnan Zhang | no | ICLAC v14 Table-1 misidentified gastric cancer cell lines BGC-823, MGC-803, & SGC-7901 (HeLa contaminant). |
| `L2` | `iclac_v14` | `arm2_ncu1` | `PMC8939149` | `35313850` | 2022 | *BMC Cancer* | Hui Xiong | no | ICLAC v14 Table-1 misidentified HCC cell line BEL-7404 (HeLa contaminant). |

## Xiangya 1st / 2nd / 3rd + CSU Basic 4-Arm Comparison

| Arm | Open-Excel Papers | Verified Excel L1 | L1 Rate | ICLAC T1 L2 |
|---|---:|---:|---:|---|
| **Xiangya 1st Hospital (C95-B2 Ring-3)** | 20 | 2 | 10.00% | 2/20 (10.00%) |
| **Xiangya 2nd Hospital (C76-A1 + C95-A4)** | 8 | 1 | 12.50% | 0/86 XML |
| **Xiangya 3rd Hospital (C165 Ring-3 — NEW)** | 16 | **0** | **0.00%** | 1/66 (1.52%) |
| **CSU / Xiangya mixed hub (C54-C)** | 25 | 2 | 8.00% | 0/14 XML |

## Key False-Positive Rejections (0% FP Gate)

- `PMC13254370` (*STTT* 2026, `Xiangdong Yang*`): Proteome Discoverer single-reference sample `F1` normalized == raw.
- `PMC12528477` (AHMU1): Seurat scRNA-seq `pct.1/pct.2` rounding + `p_val`.
- `PMC12370938` (XY3): MR identity `beta = (lo_ci + up_ci) / 2`.
- `PMC11246510` (NCU1): PyRadiomics `Mask-interpolated_Mean == original_firstorder_Mean` & ICC distribution.
- `PMC9583573` (XY3): `Table S3` is a filtered summary subset of `Table S12` full MR results.
- `PMC13186995` (Cheng Xiao*): Complementary percentages (`E + C = 100%`).
- `PMC11685593` (XY3): Random Forest `Vote0 + Vote1 = 1` & `IndexValue = Vote0 - Vote1`.
- `PMC12216405` (AHMU1): Chance `+1.0` adjacent diffs across 1dp clinical columns.
- `PMC13342565` (XY3): Excel fractional-day timestamps (`1 min = 0.00069444`).
- `PMC11746978` (AHMU1) & `PMC9903609` (NCU1): Storey `qvalue = π₀ * p.adjust`.
- `PMC9755217` & `PMC13187426` (Cheng Xiao*): von Frey filament discrete up-down log-step values.
- `PMC13677739` (AHMU1) & `PMC12783646` (XY3): Sparse 3dp random midpoints in OD tables.
- `PMC10042839` (XY3 XML): `'Stage 1/59 (56.2%)'` regex artifact (actual `59/105 = 56.2%`).
- `PMC12084612` `Fig 3 <-> Fig. S5` (Cheng Xiao*): Legitimate shared plot of same 3 mice (`Mouse1/2/3`).
