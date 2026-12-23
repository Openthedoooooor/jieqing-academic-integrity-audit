# Method Wave M9 — Closed-Form Clinical/Table Consistency Tier-Gradient Audit

> **Target Arm**: China Provincial & Municipal Tertiary Hospitals (`N = 1,200`, 150/province × 8 major provinces: Henan, Shandong, Jiangsu, Zhejiang, Guangdong, Sichuan, Hebei, Hunan; **2020–2026 PMC OA JATS XML**), explicitly excluding M1's Top-12 national flagships, **0% FP Adversarial Verification Gate**, **0 overlap** with M1 (`1,356`), M6 (`1,500`), and `live_unique_l1_papers_master.csv`.

## 1. 3-Tier Gradient Executive Summary & Fisher Exact Tests

| Tier | Cohort | Scanned | `L1` (Severe/Structural) | `L2` (Isolated/Single-Cell) | Total (`L1+L2`) | CLEAN Denominator |
| M9 vs US/EU Top-12 | Exact 7 M1 rules | `L1` only | 19/1200 (1.58%) | 0/456 (0.00%) | inf | **0.003284** |
| M9 vs US/EU Top-12 | Exact 7 M1 rules | `L2` only | 36/1200 (3.00%) | 11/456 (2.41%) | 1.251 | **0.6203762** |
| M9 vs US/EU Top-12 | Exact 7 M1 rules | Total (`L1+L2`) | 55/1200 (4.58%) | 11/456 (2.41%) | 1.943 | **0.0484081** |
| M9 vs China Top-12 | Exact 7 M1 rules | `L1` only | 19/1200 (1.58%) | 12/900 (1.33%) | 1.191 | **0.7166403** |
| M9 vs China Top-12 | Exact 7 M1 rules | `L2` only | 36/1200 (3.00%) | 25/900 (2.78%) | 1.082 | **0.7943446** |
| M9 vs China Top-12 | Exact 7 M1 rules | Total (`L1+L2`) | 55/1200 (4.58%) | 37/900 (4.11%) | 1.12 | **0.6668682** |
| M9 vs US/EU Top-12 | All 8 rules (+Acc) | `L1` only | 21/1200 (1.75%) | 0/456 (0.00%) | inf | **0.0020483** |
| M9 vs US/EU Top-12 | All 8 rules (+Acc) | Total (`L1+L2`) | 64/1200 (5.33%) | 11/456 (2.41%) | 2.279 | **0.011333** |
| M9 vs China Top-12 | All 8 rules (+Acc) | `L1` only | 21/1200 (1.75%) | 12/900 (1.33%) | 1.318 | **0.4834411** |

## 2. Clean Denominators by Province (All 8 Rules)

| Province | Scanned | `L1` | `L2` | Verified | CLEAN | CLEAN % | `L1` % |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Guangdong** | 150 | 1 | 3 | 4 | 146 | 97.33% | 0.67% |
| **Hebei** | 150 | 3 | 6 | 9 | 141 | 94.0% | 2.0% |
| **Henan** | 150 | 4 | 5 | 9 | 141 | 94.0% | 2.67% |
| **Hunan** | 150 | 2 | 7 | 9 | 141 | 94.0% | 1.33% |
| **Jiangsu** | 150 | 2 | 4 | 6 | 144 | 96.0% | 1.33% |
| **Shandong** | 150 | 3 | 6 | 9 | 141 | 94.0% | 2.0% |
| **Sichuan** | 150 | 4 | 5 | 9 | 141 | 94.0% | 2.67% |
| **Zhejiang** | 150 | 2 | 7 | 9 | 141 | 94.0% | 1.33% |

## 3. Clean Denominators by Publication Year

| Year | Scanned | `L1` | `L2` | Verified | CLEAN | CLEAN % | `L1` % |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 145 | 2 | 4 | 6 | 139 | 95.86% | 1.38% |
| 2021 | 164 | 3 | 4 | 7 | 157 | 95.73% | 1.83% |
| 2022 | 174 | 1 | 8 | 9 | 165 | 94.83% | 0.57% |
| 2023 | 171 | 5 | 2 | 7 | 164 | 95.91% | 2.92% |
| 2024 | 163 | 6 | 6 | 12 | 151 | 92.64% | 3.68% |
| 2025 | 183 | 2 | 9 | 11 | 172 | 93.99% | 1.09% |
| 2026 | 200 | 2 | 10 | 12 | 188 | 94.0% | 1.0% |

## 4. All Verified Severe Structural `L1` Cases (21 Papers)

| PMCID | PMID | Province | Year | Journal | Rule | Verified Finding |
|---|---|---|---|---|---|---|
| PMC10319347 | 37408729 | Hebei | 2023 | Diabetes, Metabolic Syndrome and Obesity | `accuracy_outside_sens_spec` | Table 3 ML validation comparison reports 2 models with Accuracy strictly below both Sens and Spec (AdaBoost: Sens=0.765, Spec=0.686, Acc=0.667; SVM: Sens=0.655, Spec=0.655, Acc=0.621). |
| PMC11001318 | 38059492 | Hebei | 2023 | Renal Failure | `accuracy_outside_sens_spec` | Table 2 CXR diagnostic table contains 2 rows where Accuracy lies far outside [Sensitivity, Specificity] (Position 2: Sens=83.72%, Spec=83.72%, Acc=71.25%, gap=12.47 pp; Position 3: Sens=38.18%, Spec=72.38%, Acc=88.18%, gap=15.80 pp). |
| PMC12905076 | 41696084 | Hunan | 2026 | Digital Health | `effect_outside_ci` | Table 2 single-factor logistic regression has 2 OR estimates wildly outside their own 95% CIs (NLR q1: OR=1.15 [0.06-0.21], gap=0.94, p<0.001; ESR q2: OR=1.03 [0.02-0.04], gap=0.99, p<0.001). |
| PMC7524199 | 33061602 | Sichuan | 2020 | Cancer Management and Research | `effect_outside_ci` | Table 4 Univariate Cox regression has 4 separate HR estimates strictly outside their own 95% CIs (TNM stage: 3.343 [2.009-2.163]; Invasion depth: 0.001 [2.321-4.125]; Distant metastasis: 3.877 [1.491-3.462]; miR-210: 2.879 [1.340-2.714]). |
| PMC8166888 | 34059762 | Sichuan | 2021 | Scientific Reports | `effect_outside_ci` | Table 2 d-Dimer row reports OR strictly outside its own 95% CI in BOTH Univariate (1.941 [1.23-1.892], p<0.000) and Multivariate (1.276 [1.034-1.133], p=0.005) models. |
| PMC9739063 | 36510493 | Shandong | 2022 | Journal of Inflammation Research | `effect_outside_ci` | Table 5 logistic regression uric acid row reports OR=0.338 (95% CI 0.999-1.003) strictly outside its CI alongside an impossible p-value of 1.001 (>1.0, structural table-shift corruption). |
| PMC11106916 | 38774623 | Hebei | 2024 | Journal of Multidisciplinary Healthcare | `fraction_pct_mismatch` | Table 2 (Total n=75, ICU-AW n=35, Non-ICU-AW n=40) has 12 count-percentage contradictions (e.g., Male: 22+30=52 != 49, 30 [67.5%] vs exact 75.0%; Sepsis: 27 [84.3%] vs 77.1%, 7 [16.2%] vs 17.5%; Operation history: 20 [62.5%] vs 57.1%). |
| PMC11169322 | 38866951 | Henan | 2024 | Insights into Imaging | `fraction_pct_mismatch` | Table 1 contains 17 explicit k/N (p%) contradictions in clinical baseline distributions (e.g., Female: 14/29 [42.3%] vs exact 48.28%; age >=30: 14/29 [42.3%] vs 48.28%; tumor size 5-10 cm: 9/29 [38.1%] vs 31.03%; >=10 cm: 8/29 [19.0%] vs 27.59%). |
| PMC11335481 | 39171326 | Jiangsu | 2024 | Frontiers in Cardiovascular Medicine | `fraction_pct_mismatch` | Table 1 POD (n=32) abruptly switches percentage denominator mid-table across 4 comorbidity rows (Hypertension: 24 [24.7%] vs exact 75.0%, 50.3 pp off; Hyperlipidemia: 9 [6.9%] vs 28.1%; Diabetes: 11 [8.5%] vs 34.4%; Cerebrovascular disease: 19 [14.6%] vs 59.4%). |
| PMC8408113 | 34476006 | Sichuan | 2021 | Journal of Cancer | `fraction_pct_mismatch` | Table 2 has 12 count-percentage contradictions across both groups (Early BMI>=24: 46/85 [65.1%] vs exact 54.1%, sum=111.0%; Advanced G1: 123/140 [54.7%] vs exact 87.9%; G2/G3: 17/140 [45.3%] vs exact 12.1%). |
| PMC10149777 | 37139241 | Jiangsu | 2023 | Breast Cancer : Targets and Therapy | `regression_exp_beta` | Table 2 Cox regression contains 2 exp(beta)!=OR contradictions consistent with factor-of-10 decimal shifts in beta (Age: beta=-0.13, OR=0.987 vs exp=0.878; MRM: beta=-0.26, OR=0.974 vs exp=0.771). |
| PMC11081976 | 38157103 | Zhejiang | 2023 | Neurological Sciences | `regression_exp_beta` | Table 4 multivariate logistic regression is mathematically broken across ALL 5 rows: 4 exp(beta)!=OR contradictions AND 4 ORs strictly outside their own 95% CIs (Stent diameter: beta=0.061, OR=2.067 [0.032-1.102]; Stent length: beta=0.067, OR=1.899 [1.116-2.237], p=0.000; LDL: OR=0.768 [1.228-3.337]; TG: beta=0.051, OR=0.882 [0.147-0.450]; ET-1: beta=0.007, OR=1.502 [0.042-0.212]). |
| PMC11882235 | 40051668 | Sichuan | 2025 | Cardiology Research | `regression_exp_beta` | Table 3 multivariate logistic regression FPG row simultaneously violates exp(beta)=OR (beta=0.89, exp=2.435 vs reported OR=1.12) AND places OR strictly outside its own 95% CI (1.12 [1.61-3.67], p=0.015*). |
| PMC13193851 | 42181768 | Henan | 2026 | Frontiers in Molecular Biosciences | `regression_exp_beta` | TABLE 5 reports 2 sign-flipped exp(B)!=HR contradictions (APACHE II: B=0.061, HR=0.941 vs exp=1.063; GDF-15: B=1.021, HR=0.360 vs exp=2.776, 7.7x opposite direction!) plus TABLE 3 GDF-15 Youden mismatch (Sens=80.75%, Spec=81.82%, reported 0.569 vs exact 0.626). |
| PMC8077841 | 33902502 | Henan | 2021 | BMC Cancer | `regression_exp_beta` | Table 2 reports 3 exp(beta)!=OR contradictions across Models 1 and 2 (No. of positive SLN M1: beta=1.342, OR=2.740 vs exp=3.827; M2: beta=1.376, OR=2.786 vs exp=3.959; CEA M2: beta=0.898, OR=2.128 vs exp=2.455). |
| PMC11605276 | 39619420 | Henan | 2025 | Oncology Letters | `statcheck_p` | Main text reports Kep AUC comparison Z=1.340, P<0.05 (exact two-tailed p=0.180, one-tailed p=0.090 — decision-flipping statcheck error). |
| PMC7315287 | 32626736 | Shandong | 2020 | BioMed Research International | `statcheck_p` | Main text contains 2 severe statcheck contradictions: Z=0.841, P=0.037 (exact two-tailed p=0.400, decision flip!) and Z=5.133, P=0.029 (exact two-tailed p=2.85e-7, 5 orders of magnitude off). |
| PMC10034315 | 36967760 | Guangdong | 2023 | Frontiers in Endocrinology | `youden_mismatch` | Table 4 reports severely inconsistent Youden Index on both XGBoost ML rows (Training N=735: Sens=0.408, Spec=0.992, reported Youden=0.783 vs exact 0.400, d=0.383; Testing N=190: Sens=0.250, Spec=0.974, reported 0.697 vs exact 0.224, d=0.473). |
| PMC11416771 | 39309070 | Shandong | 2024 | Infection and Drug Resistance | `youden_mismatch` | Table 4 miscomputes Youden Index as Sens - Spec (instead of Sens + Spec - 1) across ALL 8 biomarker rows (e.g., Lactate: Sens=64.70%, Spec=0.00%, reported Youden=0.647 vs exact -0.353; Procalcitonin: Sens=100.00%, Spec=5.90%, reported 0.941 vs exact 0.059). |
| PMC11441861 | 39331897 | Zhejiang | 2024 | Medicine | `youden_mismatch` | Table 4 contains 4 severe Youden Index violations across both sexes (e.g., Males MCHC: Sens=1.00, Spec=0.86, reported Youden=0.09 vs exact 0.86; Males RDW-CV: Sens=0.57, Spec=1.00, reported 0.06 vs exact 0.57; Females RET#: 0.42+0.58-1=0.00 vs reported 0.49). |
| PMC11549067 | 39516393 | Hunan | 2024 | Discover Oncology | `youden_mismatch` | Table 2 reports 3 Youden Index contradictions in the Healthy-Benign panel (MAR-AA: Sens=0.697, Spec=0.580, reported 0.301 vs exact 0.277; AAR-AA: 0.287 vs 0.232; MAR-ADP: 0.206 vs 0.139). |

## 5. Anti-FP Governance & Segregation

- **Zero-overlap assertions**: `m1_overlap == 0`, `m6_overlap == 0`, `master_csv_overlap == 0`, `internal_dup == 0`.
- **Live PubMed `esummary` status check** (144/144 raw flagged PMIDs): **1 retracted** (`PMC8970852`, Hunan 2022, *J Healthc Eng*) and **1 erratum-linked** (`PMC13151372`, Sichuan 2026, *Cardiovasc Diabetol*) — strictly segregated and excluded from verified counts.
- **Parser traps rejected**: superscript footnotes glued to header N (`n=75¹` → `751`), `%` header unit mis-scaling (`0.96` → `0.0096`), NHANES survey-weighted percentages (`PMC12065745`), nodule-level denominators (`PMC12260339`), row-total/combined-N formatting (`PMC9582120`), colspan-shifted headers (`PMC11246476`, `PMC11961277`).
