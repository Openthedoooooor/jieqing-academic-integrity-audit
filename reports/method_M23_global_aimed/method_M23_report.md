# Methodology Wave M23 (Tier-2 QA Verified): Multi-Country Medical-AI / Radiomics Closed-Form Benchmark

> **Tier-2 Adversarial QA Gate**: All `152` Pass-1 L1 candidate papers were re-fetched directly from AWS S3 PMC OA JATS XML and re-audited with full `rowspan`/`colspan` grid reconstruction, strict non-`SE` header matching, `grid_width` alignment checks, binary-only non-multiclass filtering, non-cited-row filtering, and M2's exact 5-detector schema (`auc_outside_95ci` dropped for 100% comparability). **`88` Pass-1 L1 papers were purged/downgraded as parser/multiclass/cited artifacts.**
> **Quarantine**: All non-China hits remain strictly isolated in `international_control_hits_m23.csv`.

## Primary Regional Benchmark vs M2 China Reference (Post-Tier-2 QA)

| Cohort | Perf-Table N | Rows | L1 (n) | L1 Rate (95% Wilson CI) | Fisher vs CN (L1) | L1+L2 (n) | L1+L2 Rate (95% CI) | Fisher vs CN (L1+L2) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **CN (M2 Ref)** | 1,378 | 19,575 | **102** | **7.40%** (6.14–8.91%) | Reference | **242** | **17.56%** (15.64–19.66%) | Reference |
| *US/EU (M2 Prior)* | 307 | 5,448 | 14 | 4.56% | OR=1.673, *p*=0.0811 | 27 | 8.79% | OR=2.209, *p*=9.5e-5 |
| **US** | 400 | 5,674 | **8** | **2.00%** (1.02–3.90%) | OR=3.917, *p*=1.742e-05 | **33** | **8.25%** (5.93–11.36%) | OR=2.369, *p*=2.118e-06 |
| **EU_UK** | 386 | 5,415 | **12** | **3.11%** (1.79–5.35%) | OR=2.491, *p*=0.001503 | **35** | **9.07%** (6.59–12.35%) | OR=2.136, *p*=2.532e-05 |
| **US_plus_EU_UK** | 786 | 11,089 | **20** | **2.54%** (1.65–3.90%) | OR=3.062, *p*=8.949e-07 | **68** | **8.65%** (6.88–10.82%) | OR=2.249, *p*=5.148e-09 |
| **JP_KR** | 293 | 3,810 | **16** | **5.46%** (3.39–8.69%) | OR=1.384, *p*=0.2608 | **40** | **13.65%** (10.19–18.06%) | OR=1.347, *p*=0.1218 |
| **IN_IR_TR** | 293 | 4,729 | **28** | **9.56%** (6.69–13.46%) | OR=0.757, *p*=0.2291 | **54** | **18.43%** (14.41–23.27%) | OR=0.943, *p*=0.7362 |
| **ALL_NON_CN_M23** | 1,372 | 19,628 | **64** | **4.66%** (3.67–5.91%) | OR=1.634, *p*=0.002961 | **162** | **11.81%** (10.21–13.62%) | OR=1.591, *p*=2.028e-05 |

## Detector Breakdown (Unique Papers, Post-Tier-2 QA)

| Detector | US L1 / L2 | EU_UK L1 / L2 | JP_KR L1 / L2 | IN_IR_TR L1 / L2 |
|---|---:|---:|---:|---:|
| `accuracy_outside_sens_spec` | 2 / 3 | 2 / 3 | 5 / 4 | 15 / 7 |
| `f1_exceeds_harmonic_bound` | 3 / 20 | 6 / 16 | 7 / 18 | 6 / 12 |
| `youden_mismatch` | 0 / 1 | 0 / 0 | 2 / 0 | 1 / 1 |
| `tp_fp_tn_fn_rate_mismatch` | 1 / 0 | 1 / 0 | 3 / 1 | 3 / 0 |
| `repeated_stat_collision` | 2 / 3 | 3 / 6 | 2 / 2 | 3 / 12 |

## Tier-2 QA Purge Events

- Purged/downgraded L1 papers: **`88 / 152`**
- Event-level purge counters: `{'BAD_ROW_LABEL': 586, 'ARTIFACT_LOW_ACC_OR_SE': 45, 'CITED_TABLE_CAPTION': 21, 'CITED_ROW': 64, 'GRID_WIDTH_MISMATCH': 1, 'MULTICLASS_TABLE': 1}`
- Post-hoc M2 overlap: `{'US_L2_in_M2': 1, 'EU_UK_L1_in_M2': 1, 'EU_UK_L2_in_M2': 1}`

## Top 25 Verified Post-QA Non-China L1 Hits (Sample)

| Region | PMCID | Year | Journal | Detector | Table / Row | Evidence |
|---|---|---:|---|---|---|---|
| EU_UK | `PMC10606594` | 2023 | Diagnostics | `f1_exceeds_harmonic_bound` | Table 3 / EfficientNet V2, large | Violates AM-HM theorem: F1=0.674 > AM(P,R)=0.3595 (max=0.669, HM=0.09305, diff=+0.5810). |
| EU_UK | `PMC12511918` | 2025 | Digestive Endoscopy | `f1_exceeds_harmonic_bound` | TABLE 3 / HD‐WLE | Violates AM-HM theorem: F1=0.656 > AM(P,R)=0.5585 (max=0.707, HM=0.51902, diff=+0.1370). |
| EU_UK | `PMC11054181` | 2024 | Pharmaceutics | `tp_fp_tn_fn_rate_mismatch` | Table 1 / Deep Neural Network(DN | Confusion matrix {tp:47, fp:0, tn:50, fn:3} contradicts reported rates by up to 0.1350. |
| EU_UK | `PMC10441478` | 2023 | medRxiv | `f1_exceeds_harmonic_bound` | Table 2. / External Validation (n | Violates AM-HM theorem: F1=0.74 > AM(P,R)=0.685 (max=0.77, HM=0.67445, diff=+0.0655). |
| EU_UK | `PMC13083073` | 2026 | Frontiers in Human Neuroscie | `f1_exceeds_harmonic_bound` | Table 4 / HC–PD-MCI | Violates AM-HM theorem: F1=0.778 > AM(P,R)=0.7225 (max=0.778, HM=0.71824, diff=+0.0598). |
| EU_UK | `PMC11452373` | 2024 | Scientific Reports | `accuracy_outside_sens_spec` | Table 3 / DT | Binary mathematical impossibility: Accuracy=0.9475 strictly outside [Sens,Spec]=[0.8558, 0.89] by 0.0575. |
| EU_UK | `PMC13694631` | 2026 | Journal of Imaging Informati | `f1_exceeds_harmonic_bound` | Table 6 / Clinical and dose feat | Violates AM-HM theorem: F1=0.4286 > AM(P,R)=0.4 (max=0.5, HM=0.375, diff=+0.0536). |
| EU_UK | `PMC13194865` | 2026 | Scientific Reports | `accuracy_outside_sens_spec` | Table 2 / piperacillintazobactam | Binary mathematical impossibility: Accuracy=0.98 strictly outside [Sens,Spec]=[0.28, 0.93] by 0.0500. |
| EU_UK | `PMC12162282` | 2025 | Frontiers in Veterinary Scie | `f1_exceeds_harmonic_bound` | Table 2 / K-NN | Violates AM-HM theorem: F1=0.92 > AM(P,R)=0.885 (max=0.89, HM=0.88497, diff=+0.0350). |
| EU_UK | `PMC11945305` | 2025 | Sensors (Basel, Switzerland) | `repeated_stat_collision` | Table 3 / LightGBM | Verbatim 5-metric vector (>=3 decimals, incl. continuous AUC) duplicated across distinct models/rows: Table 3/LightGBM; Table 3/CatBoost |
| EU_UK | `PMC12472785` | 2025 | Neurology International | `repeated_stat_collision` | Table 2 / Single Model (All Feat | Verbatim 5-metric vector (>=3 decimals, incl. continuous AUC) duplicated across distinct models/rows: Table 2/Single Model (All Features); Table 2/Logistic Regression |
| EU_UK | `PMC10138470` | 2023 | International Journal of Mol | `repeated_stat_collision` | Table 2 / Bagging | Verbatim 5-metric vector (>=3 decimals, incl. continuous AUC) duplicated across distinct models/rows: Table 2/Bagging; Table 2/Boosting |
| IN_IR_TR | `PMC10703010` | 2023 | PeerJ Computer Science | `tp_fp_tn_fn_rate_mismatch` | Table 4 / RF | Confusion matrix {tp:1, fp:70, tn:1, fn:0} contradicts reported rates by up to 0.9659. |
| IN_IR_TR | `PMC11756417` | 2025 | Scientific Reports | `tp_fp_tn_fn_rate_mismatch` | Table 4 / MLPC | Confusion matrix {tp:1421, fp:1502, tn:2151, fn:2232} contradicts reported rates by up to 0.2916. |
| IN_IR_TR | `PMC13702976` | 2026 | Diagnostics | `youden_mismatch` | Table 3 / Gradient Boosting | Youden index mismatch: reported=0.512 vs Sens+Spec-1=0.238 (diff=0.2740). |
| IN_IR_TR | `PMC13630883` | 2026 | Odontology | `accuracy_outside_sens_spec` | Table 2 / Midline | Binary mathematical impossibility: Accuracy=0.8 strictly outside [Sens,Spec]=[0.58, 0.58] by 0.2200. |
| IN_IR_TR | `PMC12630858` | 2025 | Scientific Reports | `accuracy_outside_sens_spec` | Table 5 / U-Net | Binary mathematical impossibility: Accuracy=0.9558 strictly outside [Sens,Spec]=[0.7366, 0.7693] by 0.1865. |
| IN_IR_TR | `PMC11707470` | 2024 | Cardiovascular Diagnosis and | `accuracy_outside_sens_spec` | Table 1 / NB | Binary mathematical impossibility: Accuracy=0.593 strictly outside [Sens,Spec]=[0.779, 0.867] by 0.1860. |
| IN_IR_TR | `PMC9356836` | 2022 | Computational Intelligence a | `f1_exceeds_harmonic_bound` | Table 4 / Decision tree | Violates AM-HM theorem: F1=0.9281 > AM(P,R)=0.782 (max=0.9322, HM=0.75315, diff=+0.1749). |
| IN_IR_TR | `PMC11504349` | 2024 | Biomedicines | `accuracy_outside_sens_spec` | Table 4 / Oropharynx | Binary mathematical impossibility: Accuracy=0.95 strictly outside [Sens,Spec]=[0.49, 0.78] by 0.1700. |
| IN_IR_TR | `PMC11629498` | 2024 | Biology Direct | `accuracy_outside_sens_spec` | Table 4 / XGB | Binary mathematical impossibility: Accuracy=0.75 strictly outside [Sens,Spec]=[0.5, 0.62] by 0.1300. |
| IN_IR_TR | `PMC12366306` | 2025 | BMC Medical Informatics and  | `tp_fp_tn_fn_rate_mismatch` | Table 2 / XGBoost | Confusion matrix {tp:12, fp:4, tn:18, fn:9} contradicts reported rates by up to 0.1094. |
| IN_IR_TR | `PMC8860231` | 2022 | Frontiers in Public Health | `accuracy_outside_sens_spec` | Table 3 / Islam and Zhang (24) | Binary mathematical impossibility: Accuracy=0.953 strictly outside [Sens,Spec]=[0.714, 0.844] by 0.1090. |
| IN_IR_TR | `PMC13545760` | 2026 | BMC Emergency Medicine | `accuracy_outside_sens_spec` | Table 3 / Queen of Hearts vs. Sp | Binary mathematical impossibility: Accuracy=0.344 strictly outside [Sens,Spec]=[0.016, 0.25] by 0.0940. |
| IN_IR_TR | `PMC12858887` | 2026 | Scientific Reports | `accuracy_outside_sens_spec` | Table 4 / Normal vs. Pneumonia | Binary mathematical impossibility: Accuracy=0.9104 strictly outside [Sens,Spec]=[0.9905, 1.0] by 0.0801. |
