# Cluster C151: M2 Top Medical-AI L1 Hubs Ring-1 Escalation + 5 Chinese Mega-Hospital Ring-3 Baselines

> **Zero-FP Raw-Evidence Gate**: Every automated alert across JATS XML tables and OOXML Excel workbooks was manually inspected against raw artifacts + live PubMed `esummary` status (`9/9` alert PMIDs `UNRETRACTED`; `0` retracted). All `5` benign automated alerts (ensemble weight tie, MSE loss identity, shared concentration curve grid, bootstrap positive resampling, `q1_hinge === percentile25`) were purged.

## Executive Summary

- **Zero-Overlap Assertions**: `doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0` vs `7,912` DOIs / `1,906` PMIDs / `1,544` PMCIDs (`live_unique_l1_papers_master.csv` + `audit.science` + prior verified/control CSVs + M2 seed IDs).
- **Total Audited Corpus**: **269** OA papers | **44** perf-table papers | **43** Source Data Excel papers (**180** authentic binary workbooks unpacked).
- **Post-QA Verified Outcomes**: **`L1 = 0` (`0.00%`)**, **`L2 = 5` (`1.86%`)**, **`CLEAN = 264/269` (`98.14%`)**.
- **Arm 1 — M2 Ring-1 Escalation (`6` seed hubs; `5` with non-seed OA papers; `M2R1_NingYao` had `0` non-seed OA papers in PMC)**: `69` non-seed OA papers (`11` perf-table, `2` Excel / `8` workbooks) → **L1 Recurrence: `0/6` hubs (`0/5` active hubs, `0.0%`)**; **L2 Recurrence: `1/5` active hubs** (`M2R1_HongGangZheng`: `2/22` ICLAC v14 Table-1 `L2` papers).
- **Arm 2 — 5 Chinese Mega-Hospital Ring-3 Baselines (`1 paper / distinct last-or-corresp PI`, 2022–2026)**: `200` independent PIs (`40` per hospital; `33` perf-table, **`41` Excel papers / `172` workbooks**) → **`0` L1**, **`3` L2** (`1` HMU-2nd `Table 3` accuracy/sens/spec mismatch, `1` SEU-Zhongda `Table 3` 1-column shift/row duplication, `1` CQMU-1st *Nat Commun* ICLAC v14 `LO2/L-02`), **`197/200 = 98.5%` Clean**.

## Per-Hub & Per-Hospital Exact Clean Denominators

| Cohort | Arm | Scanned | Unique PIs | Perf-Table N (L1 / L2 / Clean) | Excel Papers/Files (L1 / L2 / Clean) | ICLAC L2 | Overall Clean % |
|---|---|---:|---:|---|---|---|---|
| `HOSP_CMU_1st` | Arm2_MegaHosp_R3 | 40 | 40 | 6 (0 / 0 / 6) | 12/90 (0 / 0 / 12) | 0 | **100.0%** |
| `HOSP_CQMU_1st` | Arm2_MegaHosp_R3 | 40 | 40 | 5 (0 / 0 / 5) | 9/40 (0 / 0 / 9) | 1 | **97.5%** |
| `HOSP_HMU_2nd` | Arm2_MegaHosp_R3 | 40 | 40 | 8 (0 / 1 / 7) | 5/16 (0 / 0 / 5) | 0 | **97.5%** |
| `HOSP_SEU_Zhongda` | Arm2_MegaHosp_R3 | 40 | 40 | 5 (0 / 1 / 4) | 8/16 (0 / 0 / 8) | 0 | **97.5%** |
| `HOSP_ZZU_1st` | Arm2_MegaHosp_R3 | 40 | 40 | 9 (0 / 0 / 9) | 7/10 (0 / 0 / 7) | 0 | **100.0%** |
| `M2R1_FengWang` | Arm1_M2_R1 | 21 | 15 | 2 (0 / 0 / 2) | 1/7 (0 / 0 / 1) | 0 | **100.0%** |
| `M2R1_HongGangZheng` | Arm1_M2_R1 | 22 | 10 | 1 (0 / 0 / 1) | 0/0 (0 / 0 / 0) | 2 | **90.9%** |
| `M2R1_MingZeng` | Arm1_M2_R1 | 6 | 2 | 0 (0 / 0 / 0) | 0/0 (0 / 0 / 0) | 0 | **100.0%** |
| `M2R1_WeiMeng` | Arm1_M2_R1 | 13 | 8 | 4 (0 / 0 / 4) | 0/0 (0 / 0 / 0) | 0 | **100.0%** |
| `M2R1_YanliNiu` | Arm1_M2_R1 | 7 | 4 | 4 (0 / 0 / 4) | 1/1 (0 / 0 / 1) | 0 | **100.0%** |
| `M2R1_NingYao` | Arm1_M2_R1 | 0 | 0 | 0 (0 / 0 / 0) | 0/0 (0 / 0 / 0) | 0 | **N/A** |

## Verified Unretracted Findings (Post-Zero-FP Gate)

| Tier | Cohort | Modality | PMCID | Year | Journal | PI (Role) | Detector | PubMed | Evidence |
|---|---|---|---|---:|---|---|---|---|---|
| **L2** | `HOSP_SEU_Zhongda` | M2_ClosedForm_XML | `PMC13846323` | 2026 | BMC Pulmonary Medicine | Zhenhua Zhao (corresponding/last) | `table_colshift_or_rowdup` | UNRETRACTED | Table 3 GaussianNB Temporal validation row shifts left 1 column (drops AUC=0.691, appends 0.727) duplicating SGD Temporal validation row above it (1.000,0.400,0.812,0.880,0.786,1.000,0.000,0.214,0.600). Conservatively L2 (typesetting shift vs copy-paste ambiguous). |
| **L2** | `M2R1_HongGangZheng` | ICLAC_v14 | `PMC10593453` | 2023 | Frontiers in Oncology | Honggang Zheng (corresponding/last) | `iclac_table1_cell_line` | UNRETRACTED | ICLAC v14 Table-1 misidentified cell line(s) detected: Eca-109, SGC-7901 (auth/STR claimed=False). Harmonized strictly as L2. |
| **L2** | `M2R1_HongGangZheng` | ICLAC_v14 | `PMC11637861` | 2024 | Frontiers in Pharmacology | Honggang Zheng (corresponding/last) | `iclac_table1_cell_line` | UNRETRACTED | ICLAC v14 Table-1 misidentified cell line(s) detected: SMMC-7721 (auth/STR claimed=False). Harmonized strictly as L2. |
| **L2** | `HOSP_CQMU_1st` | ICLAC_v14 | `PMC13478391` | 2026 | Nature Communications | Weixian Chen (corresponding/last) | `iclac_table1_cell_line` | UNRETRACTED | ICLAC v14 Table-1 misidentified cell line(s) detected: LO2/L-02 (auth/STR claimed=False). Harmonized strictly as L2. |
| **L2** | `HOSP_HMU_2nd` | M2_ClosedForm_XML | `PMC13730968` | 2026 | Frontiers in Ophthalmology | Huiping Yuan (corresponding/last) | `accuracy_outside_sens_spec` | UNRETRACTED | Table 3: All 4 ML models report Accuracy below min(Sens,Spec) (RF: 0.9217 vs [0.9476,0.9551], Δ=-0.0259; LR: 0.9130 vs [0.9365,0.9521]; ANN: 0.9130 vs [0.9281,0.9588]; SVM: 0.9478 vs [0.9577,0.9710]), while glaucoma specialists sit inside. Conservatively L2 (possible macro/weighted metric or multi-stage POAG definition). |

## Adversarial Zero-FP Adjudication Ledger (Purged / Downgraded Alerts)

| PMCID | Detector | Action | Raw-Evidence Rationale |
|---|---|---|---|
| `PMC13591314` | `repeated_stat_collision` | `PURGED_FP` | SV vs WAE ensemble voting weights on N=536 training set; distinct log-loss (0.533 vs 0.534) & internal-val AUROC (0.812 vs 0.813). |
| `PMC13846323` | `accuracy_outside_sens_spec` | `DOWNGRADED_L1_TO_L2` | Ambiguous publisher typesetting 1-column left shift vs author copy-paste of adjacent SGD row. |
| `PMC13846323` | `f1_exceeds_harmonic_bound` | `MERGED_DOWNGRADED_TO_L2` | Single row-shift/copy artifact (GaussianNB Temporal validation copies SGD row above it shifted left 1 column); merged into 1 L2 record. |
| `PMC10593453` | `iclac_table1_cell_line` | `KEPT_L2` | Confirmed ICLAC v14 Table-1 cell line in wet-lab Methods/Results (no STR/auth claim). |
| `PMC11637861` | `iclac_table1_cell_line` | `KEPT_L2` | Confirmed ICLAC v14 Table-1 cell line in wet-lab Methods/Results (no STR/auth claim). |
| `PMC13478391` | `iclac_table1_cell_line` | `KEPT_L2` | Confirmed ICLAC v14 Table-1 cell line in wet-lab Methods/Results (no STR/auth claim). |
| `PMC13478391` | `excel_exact_highdp_clone` | `PURGED_FP` | Benign shared X-axis concentration grid (0.5, 0.50383, 0.50769...) for fitted curve. |
| `PMC13730968` | `accuracy_outside_sens_spec` | `KEPT_L2` | Confirmed raw Table 3 discrepancy; conservatively L2. |
| `PMC13487157` | `excel_exact_highdp_clone` | `PURGED_FP` | Benign mathematical identity: val_loss === val_mse under MSE loss training. |
| `PMC13646268` | `excel_exact_highdp_clone` | `PURGED_FP` | Benign overlapping bootstrap/resampling positive-class distributions across sub-panels. |
| `PMC13782591` | `excel_exact_highdp_clone` | `PURGED_FP` | Benign identical quartile definition: q1_hinge === percentile25. |
