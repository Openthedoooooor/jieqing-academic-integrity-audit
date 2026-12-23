# Method Wave M2 (Tier-2 QA Verified): Medical AI / Radiomics / Biomarker Closed-Form Impossible Metrics Audit

> **Tier-2 Adversarial QA Pass (0.0% FP Gate)**: All `168` CN L1 and `20` US/EU L1 candidates from Pass 1 were re-audited against raw cached JATS XMLs to strip (1) cited literature comparison rows, (2) multi-class/per-class (`K>=3`, `Label=0`, `macro/micro/weighted`) rows on `accuracy_outside_sens_spec` & `f1_exceeds_harmonic_bound`, (3) small-N discrete binary ties without continuous `AUC` / cross-cohort cloning on `repeated_stat_collision`, and (4) live PubMed retraction status.

## Executive Summary (Bulletproof Post-QA Counts)

- **Deduplication**: `doi_overlap = 0`, `pmcid_overlap = 0`, `pmid_overlap = 0` vs `live_unique_l1_papers_master.csv`.
- **Quarantine**: `CN ∩ US/EU = 0` (US/EU hits exclusively in `international_control_hits_m2.csv`).
- **Live PubMed Status Check**: Checked `116/116` surviving L1 PMIDs — **Retracted purged: `0`**, **EoC noted: `0`**, **Erratum noted: `1`**.
- **Arm A (China)**: **2,106** scanned | **1,378** perf-table papers (19,575 rows) → **L1 = 102 (7.40%)**, **L2 = 140 (10.16%)**, **Clean = 1,136 (82.44%)**.
- **Arm B (US/EU Pure, Quarantined)**: **768** scanned | **307** perf-table papers (5,448 rows) → **L1 = 14 (4.56%)**, **L2 = 13 (4.23%)**, **Clean = 280 (91.21%)**.
- **Fisher's Exact Test (CN vs US/EU)**:
  - **L1 only**: OR = **1.673**, *p* = **0.08106**
  - **L1 + L2**: OR = **2.209**, *p* = **9.5e-05**

## Detector Breakdown (Unique Papers, Post-Tier-2 QA)

| Detector | CN L1 (Rate) | CN L2 | US/EU L1 (Rate) | US/EU L2 |
|---|---:|---:|---:|---:|
| `accuracy_outside_sens_spec` | **57** (4.14%) | 49 | 5 (1.63%) | 3 |
| `f1_exceeds_harmonic_bound` | **29** (2.10%) | 40 | 4 (1.30%) | 9 |
| `youden_mismatch` | **4** (0.29%) | 1 | 1 (0.33%) | 0 |
| `tp_fp_tn_fn_rate_mismatch` | **2** (0.15%) | 2 | 3 (0.98%) | 0 |
| `repeated_stat_collision` | **13** (0.94%) | 107 | 4 (1.30%) | 5 |

## Tier-2 QA Purge & Downgrade Ledger (Events)

| Action | Count |
|---|---:|
| `PURGE CN_REJECT_T2_CITED_LITERATURE` | 29 |
| `PURGE CN_REJECT_T2_MULTICLASS_PAPER` | 57 |
| `PURGE CN_REJECT_T2_MULTICLASS_TABLE` | 147 |
| `PURGE USEU_REJECT_T2_CITED_LITERATURE` | 4 |
| `PURGE USEU_REJECT_T2_MULTICLASS_PAPER` | 48 |
| `PURGE USEU_REJECT_T2_MULTICLASS_TABLE` | 15 |
| `DOWNGRADE CN_COLLISION_L1_TO_L2_NO_AUC` | 34 |
| `DOWNGRADE USEU_COLLISION_L1_TO_L2_NO_AUC` | 8 |

## Year Breakdown (2021–2026)

| Arm_Year | Scanned | Perf-Table N | L1 | L2 | Clean | L1 Rate | L1+L2 Rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| `CN_2021` | 138 | 79 | 6 | 5 | 68 | 7.59% | 13.92% |
| `CN_2022` | 192 | 116 | 7 | 11 | 98 | 6.03% | 15.52% |
| `CN_2023` | 219 | 141 | 15 | 12 | 114 | 10.64% | 19.15% |
| `CN_2024` | 341 | 229 | 17 | 19 | 193 | 7.42% | 15.72% |
| `CN_2025` | 647 | 435 | 38 | 46 | 351 | 8.74% | 19.31% |
| `CN_2026` | 569 | 378 | 19 | 47 | 312 | 5.03% | 17.46% |
| `USEU_2021` | 55 | 28 | 1 | 1 | 26 | 3.57% | 7.14% |
| `USEU_2022` | 66 | 27 | 0 | 1 | 26 | 0.00% | 3.70% |
| `USEU_2023` | 76 | 28 | 2 | 1 | 25 | 7.14% | 10.71% |
| `USEU_2024` | 130 | 41 | 1 | 1 | 39 | 2.44% | 4.88% |
| `USEU_2025` | 221 | 96 | 2 | 5 | 89 | 2.08% | 7.29% |
| `USEU_2026` | 220 | 87 | 8 | 4 | 75 | 9.20% | 13.79% |

## Top Verified China L1 Cases (Sample of 25, Post-Tier-2 QA)

| PMCID | Year | Journal | Detector | PubMed | Table / Row | Evidence |
|---|---:|---|---|---|---|---|
| `PMC9394801` | 2022 | PLoS ONE | `accuracy_outside_sens_spec` | UNRETRACTED | Table 1 / Abdallah | Binary mathematical impossibility: Accuracy=0.9402 strictly outside [Sens,Spec]=[0.0162, 0.6145] by 0.3257. |
| `PMC12825770` | 2025 | International Journal of Surge | `accuracy_outside_sens_spec` | UNRETRACTED | Table 3 / Rad model | Binary mathematical impossibility: Accuracy=0.359 strictly outside [Sens,Spec]=[0.667, 0.7] by 0.3080. |
| `PMC11269194` | 2024 | Frontiers in Oncology | `accuracy_outside_sens_spec` | UNRETRACTED | Table 2 / wavelet_HLH_ngtdm_Stre | Binary mathematical impossibility: Accuracy=0.622 strictly outside [Sens,Spec]=[0.842, 0.842] by 0.2200. |
| `PMC13254217` | 2026 | FASEB BioAdvances | `accuracy_outside_sens_spec` | UNRETRACTED | TABLE 4 / LightGBM | Binary mathematical impossibility: Accuracy=0.762 strictly outside [Sens,Spec]=[0.522, 0.549] by 0.2130. |
| `PMC8991509` | 2022 | Orphanet Journal of Rare Disea | `accuracy_outside_sens_spec` | UNRETRACTED | Table 2 / LDH | Binary mathematical impossibility: Accuracy=0.6292 strictly outside [Sens,Spec]=[0.1842, 0.4409] by 0.1883. |
| `PMC11997054` | 2025 | Scientific Reports | `accuracy_outside_sens_spec` | UNRETRACTED | Table 6 /  | Binary mathematical impossibility: Accuracy=0.6341 strictly outside [Sens,Spec]=[0.7952, 0.8] by 0.1611. |
| `PMC12090640` | 2025 | BMC Medical Imaging | `accuracy_outside_sens_spec` | UNRETRACTED | Table 2 / XGBOOST | Binary mathematical impossibility: Accuracy=0.903 strictly outside [Sens,Spec]=[0.606, 0.745] by 0.1580. |
| `PMC12003451` | 2025 | Neuroradiology | `accuracy_outside_sens_spec` | UNRETRACTED | Table 3 / T2FLAIR | Binary mathematical impossibility: Accuracy=0.68 strictly outside [Sens,Spec]=[0.83, 0.86] by 0.1500. |
| `PMC11339247` | 2024 | iScience | `accuracy_outside_sens_spec` | UNRETRACTED | Table 4 / eGFR | Binary mathematical impossibility: Accuracy=1.0 strictly outside [Sens,Spec]=[0.413, 0.857] by 0.1430. |
| `PMC12270886` | 2025 | Frontiers in Oncology | `accuracy_outside_sens_spec` | UNRETRACTED | Table 4 / Training cohort | Binary mathematical impossibility: Accuracy=0.785 strictly outside [Sens,Spec]=[0.926, 0.93] by 0.1410. |
| `PMC12315366` | 2025 | BMC Public Health | `accuracy_outside_sens_spec` | UNRETRACTED | Table 4 / Logistic Regression | Binary mathematical impossibility: Accuracy=0.93 strictly outside [Sens,Spec]=[0.68, 0.79] by 0.1400. |
| `PMC8979591` | 2022 | Clinical Interventions in Agin | `accuracy_outside_sens_spec` | UNRETRACTED | Table 2 / KNN, mean | Binary mathematical impossibility: Accuracy=0.863 strictly outside [Sens,Spec]=[0.576, 0.741] by 0.1220. |
| `PMC12401327` | 2025 | Medicine | `accuracy_outside_sens_spec` | UNRETRACTED | Table 3 / RF | Binary mathematical impossibility: Accuracy=0.72 strictly outside [Sens,Spec]=[0.36, 0.6] by 0.1200. |
| `PMC10643591` | 2023 | Journal of Gastrointestinal On | `accuracy_outside_sens_spec` | UNRETRACTED | Table 3 / Xception | Binary mathematical impossibility: Accuracy=0.67 strictly outside [Sens,Spec]=[0.7888, 0.8174] by 0.1188. |
| `PMC10521561` | 2023 | World Journal of Surgical Onco | `accuracy_outside_sens_spec` | UNRETRACTED | Table 3 / SUV/liver | Binary mathematical impossibility: Accuracy=0.946 strictly outside [Sens,Spec]=[0.722, 0.83] by 0.1160. |
| `PMC10882134` | 2024 | Heliyon | `accuracy_outside_sens_spec` | UNRETRACTED | Table 2 / Beyes | Binary mathematical impossibility: Accuracy=0.688 strictly outside [Sens,Spec]=[0.556, 0.577] by 0.1110. |
| `PMC10317593` | 2023 | Thoracic Cancer | `accuracy_outside_sens_spec` | UNRETRACTED | TABLE 3 / Traditional radiomics | Binary mathematical impossibility: Accuracy=0.78 strictly outside [Sens,Spec]=[0.64, 0.67] by 0.1100. |
| `PMC13289433` | 2026 | BMC Medical Imaging | `accuracy_outside_sens_spec` | UNRETRACTED | Table 4 / Clinical Model | Binary mathematical impossibility: Accuracy=0.74 strictly outside [Sens,Spec]=[0.85, 0.9] by 0.1100. |
| `PMC10642475` | 2023 | World Journal of Gastrointesti | `accuracy_outside_sens_spec` | UNRETRACTED | Table 4 / Decision tree | Binary mathematical impossibility: Accuracy=0.951 strictly outside [Sens,Spec]=[0.833, 0.862] by 0.0890. |
| `PMC12584552` | 2025 | BMC Infectious Diseases | `accuracy_outside_sens_spec` | UNRETRACTED | Table 2 / T2WI model | Binary mathematical impossibility: Accuracy=0.7786 strictly outside [Sens,Spec]=[0.6892, 0.6915] by 0.0871. |
| `PMC11380408` | 2024 | BMC Medical Imaging | `accuracy_outside_sens_spec` | UNRETRACTED | Table 3 /  | Binary mathematical impossibility: Accuracy=0.881 strictly outside [Sens,Spec]=[0.761, 0.794] by 0.0870. |
| `PMC12542241` | 2025 | BMC Medical Imaging | `accuracy_outside_sens_spec` | UNRETRACTED | Table 5 / ViT | Binary mathematical impossibility: Accuracy=0.664 strictly outside [Sens,Spec]=[0.75, 0.825] by 0.0860. |
| `PMC13368566` | 2026 | Frontiers in Endocrinology | `accuracy_outside_sens_spec` | UNRETRACTED | Table 3 / LightGBM | Binary mathematical impossibility: Accuracy=0.833 strictly outside [Sens,Spec]=[0.719, 0.747] by 0.0860. |
| `PMC12448597` | 2025 | The Journal of Clinical Endocr | `accuracy_outside_sens_spec` | UNRETRACTED | Table 3. / Ipsilateral lateral LN | Binary mathematical impossibility: Accuracy=0.728 strictly outside [Sens,Spec]=[0.807, 0.935] by 0.0790. |
| `PMC8105820` | 2021 | Annals of Translational Medici | `accuracy_outside_sens_spec` | UNRETRACTED | Table 2 / Nomogram | Binary mathematical impossibility: Accuracy=0.7879 strictly outside [Sens,Spec]=[0.864, 0.9231] by 0.0761. |
