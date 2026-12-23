# Method Wave M12: 5 High-Volume Clinical Specialties — Closed-Form Math + Within-Paper RCT Row-Cloning Audit (2020–2026)

## Executive Summary

- **Stratified Fresh Cohort (`N = 1,250`, 2020–2026 PMC OA with `<table-wrap>` tables, 0 overlap with master L1, `audit.science`, M1, M2, M6, M9, M11)**:
  - **Arm A (China)**: **`1,000` papers** (`200` per specialty)
  - **Arm B (US/EU Pure External Control — STRICTLY QUARANTINED)**: **`250` papers** (`50` per specialty; zero China/HK/Macau/Taiwan affiliation tokens)
- **Exclusion Pool**: `9,146` PMIDs / `14,761` PMCIDs / `15,165` DOIs (`overlap == 0` programmatically asserted; `retracted == 0` confirmed live via NCBI PubMed `esummary`).
- **Automated Triage → 0% FP Raw-XML Verification Gate**: `107` raw flagged papers (`91` China, `16` US/EU; `387` raw alerts) manually inspected against raw XML tables, captions, footnotes, and headers.
- **Overall Verified Findings (Unretracted)**:
  - **China (`N = 1,000`)**: **`8` L1** (`0.80%`, 95% CI (0.41, 1.57)) + **`15` L2** = **`23` L1+L2** (`2.30%`, 95% CI (1.54, 3.43)) | **`977/1,000 = 97.70%` CLEAN**
  - **US/EU Pure Control (`N = 250`, Quarantined)**: **`1` L1** (`0.40%`, 95% CI (0.07, 2.23)) + **`6` L2** = **`7` L1+L2** (`2.80%`, 95% CI (1.36, 5.67)) | **`243/250 = 97.20%` CLEAN**
  - **Two-Sided Fisher's Exact Test (China vs US/EU)**:
    - `L1 only`: **OR = 2.008**, *p* = **0.6969**
    - `L1 + L2 combined`: **OR = 0.817**, *p* = **0.6447**

> **Key Methodological Interpretation**: Because this audit applies **identical closed-form math + within-paper row-cloning rules symmetrically** to both arms, it confirms that **statistical reporting errors & occasional row copy-paste defects occur in both China (`0.80%` L1 / `2.30%` L1+L2) and US/EU (`0.40%` L1 / `2.80%` L1+L2)** OA clinical literature — with **no statistically significant China excess in aggregate (*p* = 0.6969 for L1; *p* = 0.6447 for L1+L2)**, while surfacing **8 irrefutable, unretracted China `L1` defects** (concentrated in **Obstetrics & Gynecology: `2.00%` L1 / `5.00%` L1+L2**) and **1 quarantined EU `L1` row clone**.

## Per-Specialty Prevalence & Clean Denominators

| Specialty | China N | CN L1 | CN L2 | CN L1+L2 | CN CLEAN | US/EU N | EU L1 | EU L2 | EU L1+L2 | EU CLEAN | Fisher *p* (L1) | Fisher *p* (L1+L2) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Anesthesiology | 200 | 2 (1.00%) | 1 | 3 (1.50%) | 197/200 (98.50%) | 50 | 0 (0.00%) | 2 | 2 (4.00%) | 48/50 (96.00%) | 1.0000 | 0.2619 |
| Orthopedics | 200 | 1 (0.50%) | 2 | 3 (1.50%) | 197/200 (98.50%) | 50 | 0 (0.00%) | 1 | 1 (2.00%) | 49/50 (98.00%) | 1.0000 | 1.0000 |
| Obs & Gyn | 200 | 4 (2.00%) | 6 | 10 (5.00%) | 190/200 (95.00%) | 50 | 0 (0.00%) | 2 | 2 (4.00%) | 48/50 (96.00%) | 0.5867 | 1.0000 |
| Nursing & Rehab | 200 | 0 (0.00%) | 3 | 3 (1.50%) | 197/200 (98.50%) | 50 | 1 (2.00%) | 1 | 2 (4.00%) | 48/50 (96.00%) | 0.2000 | 0.2619 |
| Dentistry | 200 | 1 (0.50%) | 3 | 4 (2.00%) | 196/200 (98.00%) | 50 | 0 (0.00%) | 0 | 0 (0.00%) | 50/50 (100.00%) | 1.0000 | 0.5867 |

## Year-Stratified Clean Denominators (2020–2026)

| Year | China N | CN L1 | CN L2 | CN CLEAN | US/EU N | EU L1 | EU L2 | EU CLEAN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 120 | 0 | 3 | 117/120 (97.5%) | 30 | 0 | 0 | 30/30 (100.0%) |
| 2021 | 138 | 1 | 0 | 137/138 (99.3%) | 33 | 0 | 2 | 31/33 (93.9%) |
| 2022 | 144 | 2 | 2 | 140/144 (97.2%) | 40 | 0 | 2 | 38/40 (95.0%) |
| 2023 | 158 | 1 | 2 | 155/158 (98.1%) | 41 | 0 | 0 | 41/41 (100.0%) |
| 2024 | 171 | 2 | 3 | 166/171 (97.1%) | 38 | 0 | 1 | 37/38 (97.4%) |
| 2025 | 162 | 1 | 2 | 159/162 (98.1%) | 44 | 0 | 1 | 43/44 (97.7%) |
| 2026 | 107 | 1 | 3 | 103/107 (96.3%) | 24 | 1 | 0 | 23/24 (95.8%) |

## Top Verified China `L1` Findings (`N = 8`, Unretracted, Zero-FP Raw-XML Verified)

| # | Specialty | PMCID | PMID | Year | Journal | Rule | Verified Defect |
|---:|---|---|---|---:|---|---|---|
| 1 | Anesthesiology | PMC11055234 | 38678209 | 2024 | BMC Anesthesiology | `within_paper_row_clone:multi_decimal_row` | Table 2 verbatim 8-decimal row clone across unrelated anesthetic drugs: 'Intraoperative Sufentanil (ug)' = '18.15(2.90) | 17.80(1.95) | 18.17(2.21) | 18.16(1.93)' duplicated verbatim as 'Intraoperative Etomidate (mg)' across all 4 trial arms. |
| 2 | Anesthesiology | PMC13529475 | 42682420 | 2026 | Frontiers in Oncology | `within_paper_row_clone:multi_decimal_row` | Table 9 verbatim 6-decimal row clone across two distinct genes: 'EGR1 mRNA' and 'VEFGA mRNA' share identical raw p=0.010162, effect size 0.3862 (0.1199, 0.6525), and BH-FDR q=0.005865. |
| 3 | Orthopedics | PMC11145806 | 38831270 | 2024 | BMC Anesthesiology | `effect_outside_ci:ratio_outside_ci` | Table 4 contains two impossible CIs in one 4-row table: (1) 'rescue analgesia requirement' 2(5.7%) vs 9(22.9%) reports RR=0.22 (95% CI 1.03-1.57, p=0.045) — point estimate outside inverted CI; (2) 'Remifentanil (mg)' reports MD=-0.17 (-0.30, -0.35) — upper bound below both lower bound and point estimate. |
| 4 | Obs & Gyn | PMC9511707 | 36172051 | 2022 | Drug Design, Development and Therapy | `within_paper_row_clone:meansd_or_num_diff_p` | Table 2 verbatim 3-group Mean±SD clone across physiologically distinct blood-gas analytes with conflicting p-values: 'BE (mmol/L)' (-0.83±1.56 | -0.56±1.71 | 0.13±1.4 | P=0.09) copied into 'HCO3 (mmol/L)' (-0.83±1.56 | -0.56±1.71 | 0.13±1.4 | P=0.23). True HCO3- is ~22-23 mmol/L (cf. row t06 in same table). |
| 5 | Obs & Gyn | PMC9589269 | 36300123 | 2022 | Frontiers in Immunology | `within_paper_row_clone:meansd_or_num_diff_p` | Cross-table verbatim Mean±SD clone between Table 2 (coagulation) and Table 3 (blood gas/liver-kidney) with contradictory significance: Preop '13.27±1.68 | 13.80±1.74' reports p=0.091 (T2) vs p=0.412 (T3); 24h postop '13.66±0.69 | 14.97±2.26' reports p=0.0001* (T2) vs p=0.315 (T3). |
| 6 | Obs & Gyn | PMC11806823 | 39923027 | 2025 | BMC Anesthesiology | `regression_exp_beta:exp_beta_vs_or_hr` | Logistic regression Tables 2 & 3 contain 4 sign-flipped/reciprocal beta-to-OR rows (e.g., smoking beta=-0.293 vs OR=1.341 [exp=-0.293=0.746]; PONV beta=0.780 vs OR=0.458 [exp=2.181]) PLUS 1 non-reciprocal impossibility in Table 3 (beta=2.061, OR=9.515 vs exact exp(2.061)=7.854). |
| 7 | Obs & Gyn | PMC8132410 | 34011324 | 2021 | BMC Surgery | `regression_exp_beta:exp_beta_vs_or_hr` | Table 5 logistic regression violates OR=exp(beta) AND Wald CI exp(beta±1.96*SE) in ALL 5/5 rows (e.g., Age>=30y: beta=0.85, SE=0.23, OR=4.18 [1.23-7.09], p=0.018 vs true exp(0.85)=2.340 [1.49-3.67], p=0.00022; BMI>=24: beta=0.99, SE=0.13, OR=2.39 vs true 2.691). |
| 8 | Dentistry | PMC10251555 | 37291538 | 2023 | BMC Oral Health | `regression_exp_beta:exp_beta_vs_or_hr` | Multiple logistic regression Tables 5 & 7 violate OR=exp(B) AND Wald CIs across 11 rows (e.g., Occasional brushing: B=0.54, SE=0.14, OR=1.87 [1.54-2.60] vs true exp(0.54)=1.716 [1.30-2.26]; CS delivery: B=0.38, SE=0.03, OR=1.43 [1.10-2.83] vs true exp(0.38)=1.462 [1.38-1.55]). |

## All Verified China `L2` Findings (`N = 15`, Unretracted)

| # | Specialty | PMCID | PMID | Year | Journal | Rule | Verified Defect |
|---:|---|---|---|---:|---|---|---|
| 1 | Anesthesiology | PMC13491793 | 42288758 | 2026 | BMC Anesthesiology | `effect_outside_ci:ratio_outside_ci` | Main text reports maintenance hypotension 'Risk ratio: 1.42, 95%CI 1.51-1.76, P < 0.001'; point estimate 1.42 lies strictly outside its reported 95% CI [1.51, 1.76]. |
| 2 | Orthopedics | PMC6966958 | 31998728 | 2020 | Frontiers in Medicine | `statcheck_p:F_decision_flip` | Two F-test decision-flip errors in Results: F(1,48)=3.459 reported p=0.035 (exact p=0.0690) and F(1,48)=3.669 reported p=0.029 (exact p=0.0614), flipping both key interaction effects from non-significant to significant. |
| 3 | Orthopedics | PMC10079483 | 37027013 | 2023 | European Journal of Trauma and Emergency Surgery | `arm_sum_mismatch:header_total_vs_arms` | Table 1 reports Overall N=34,893 (Male 19,328 + Female 15,565 = 34,893), but the 5 Caprini risk subgroup column headers sum to 34,883 (15,931+9,049+3,149+4,479+2,275), leaving 10 patients unaccounted for. |
| 4 | Obs & Gyn | PMC7566491 | 33060690 | 2020 | Scientific Reports | `regression_exp_beta:exp_beta_vs_or_hr` | Table 4 Model 2 logistic regression has two beta vs exp(beta) mismatches: 'Lateral branch' beta=0.1 vs OR=2.99 (exp(0.1)=1.105; likely dropped digit) and 'severity of niche' beta=1.4 vs OR=6.15 (exp(1.4)=4.055). |
| 5 | Obs & Gyn | PMC10280010 | 37347107 | 2023 | Frontiers in Endocrinology | `effect_outside_ci:ratio_outside_ci` | Main text reports 'aOR 1.16; 95%CI 1.31-7.01' for placental disorders between mNC-FET and natural conception; point estimate 1.16 lies strictly outside its 95% CI [1.31, 7.01]. |
| 6 | Obs & Gyn | PMC11654184 | 39690412 | 2024 | Reproductive Health | `effect_outside_ci:ratio_outside_ci` | Main text reports 'OR = 0.021, 95%CI 0.031, 0.100' for breastfeeding initiation success; point estimate 0.021 lies strictly outside its 95% CI [0.031, 0.100]. |
| 7 | Obs & Gyn | PMC12448504 | 40979343 | 2025 | Journal of Education and Health Promotion | `statcheck_p:z_magnitude_10x` | Results report 'Z = 7.596, P = 0.006' for student satisfaction (96.5% vs 80%); exact two-sided p-value for Z=7.596 is 3.05e-14 (8-order-of-magnitude discrepancy). |
| 8 | Obs & Gyn | PMC12359865 | 40826373 | 2025 | Diabetology & Metabolic Syndrome | `fraction_pct_mismatch:explicit_k_over_N_cell` | Table 1 explicit fraction cell reports '330/450 (77.5%)' (exact 73.33%, +4.17 pp error; likely copied 77.5% from adjacent column 231/298). |
| 9 | Obs & Gyn | PMC13108464 | 42038457 | 2026 | PeerJ | `fraction_pct_mismatch:explicit_k_over_N_cell` | Table 7 explicit fraction cell reports '86/112 (77.7%)' (exact 76.79%, +0.91 pp mismatch). |
| 10 | Nursing & Rehab | PMC9024364 | 35464315 | 2022 | Frontiers in Neuroscience | `statcheck_p:z_decision_flip` | Three Z-test decision flips in Results: Z=0.5835 reported P=0.024 (exact p=0.560), Z=0.7964 reported P=0.035 (exact p=0.426), and Z=0.7934 reported P=0.028 (exact p=0.428) — likely Fisher-z or mislabelled test statistic reported as Z. |
| 11 | Nursing & Rehab | PMC9008330 | 35431792 | 2022 | Frontiers in Neuroscience | `statcheck_p:F_decision_flip` | Results report TIME main effect F(2,13)=3.317, P=0.046; exact p-value is 0.0686 (decision flip across alpha=0.05). |
| 12 | Nursing & Rehab | PMC13223784 | 42220029 | 2026 | Journal of Musculoskeletal & Neuronal Interactions | `within_paper_row_clone:multi_decimal_row` | Table 3 reports identical pre-treatment median(IQR), mean ranks, effect size, and p-value for Right vs Left hand ('3 (0) | 19.55 | 3 (0) | 21.45 | 0.02 | 0.323'), while post-treatment values differ. |
| 13 | Dentistry | PMC7263125 | 32468883 | 2020 | The Journal of International Medical Research | `statcheck_p:z_magnitude_10x` | Results report 'Z = -2.998, P = 0.03' (exact two-sided p=0.00272, 11x magnitude discrepancy). |
| 14 | Dentistry | PMC10862430 | 38356811 | 2024 | Pakistan Journal of Medical Sciences | `within_paper_row_clone:multi_decimal_row` | Typesetting/packaging duplication: Table-VII duplicates rows 2-4 as rows 5-7, and Table-VIII duplicates Table-VII verbatim with identical caption and 5-decimal values. |
| 15 | Dentistry | PMC11429013 | 39334109 | 2024 | BMC Medical Education | `statcheck_p:chi2_decision_flip` | Main text reports malformed statistic 'chi2(2) = 0865, p = 0.834' (missing decimal point from likely 0.865 or 0.365, printed as 865). |

## Quarantined US/EU Pure External Control Findings (`international_control_hits_m12.csv`, `N = 7`)

> Strictly segregated from China counters (`0` cross-contamination asserted).

| # | Tier | Specialty | PMCID | PMID | Year | Journal | Rule | Verified Defect |
|---:|---|---|---|---|---:|---|---|---|
| 1 | `L1` | Nursing & Rehab | PMC13385119 | 42483631 | 2026 | Frontiers in Rehabilitation Sciences | `within_paper_row_clone:multi_decimal_row` | [QUARANTINED US/EU] Table 3 verbatim 5-decimal row clone between completely unrelated baseline variables: 'Age (years)' = '62.0±6.41 | 61.3±8.20 | t=0.07 | p=.947' duplicated verbatim as 'Tot-ASoNA' (psychometric prosthesis adjustment score). |
| 2 | `L2` | Anesthesiology | PMC12602766 | 41214479 | 2025 | Acta Anaesthesiologica Scandinavica | `effect_outside_ci:ratio_outside_ci` | [QUARANTINED US/EU] Main text reports 'OR 16.08; 95% CI 2.10-12.183; p < 0.001' — point estimate 16.08 outside upper CI 12.183 (likely decimal shift typo from 121.83). |
| 3 | `L2` | Anesthesiology | PMC9463783 | 36088308 | 2022 | BMC Anesthesiology | `effect_outside_ci:ratio_outside_ci` | [QUARANTINED US/EU] Main text reports 'interaction term OR 0.62, 95% CI 1.12-1.40, p = 0.035' — point estimate 0.62 strictly outside its 95% CI [1.12, 1.40]. |
| 4 | `L2` | Nursing & Rehab | PMC11550236 | 38526764 | 2024 | Journal of Occupational Rehabilitation | `statcheck_p:F_decision_flip` | [QUARANTINED US/EU] Results report 'NSE [F(2, 109) = 8.5, p = 0.20]' — exact p-value is 0.000371 (statcheck decision flip). |
| 5 | `L2` | Obs & Gyn | PMC8782812 | 34623489 | 2021 | Archives of Gynecology and Obstetrics | `within_paper_row_clone:multi_decimal_row` | [QUARANTINED US/EU] Table 4 reports identical counts/OR/CI/p across IUGR and Preeclampsia ('1 (7.69%) | 11 (3.89%) | 12 (4.05%) | 2.06 (0.25-17.29) | 0.505'); possible coincidence or row copy-paste — graded conservatively as L2. |
| 6 | `L2` | Orthopedics | PMC9837519 | 33504201 | 2021 | Global Spine Journal | `within_paper_row_clone:multi_decimal_row` | [QUARANTINED US/EU] Tables 4 & 5 repeat identical 7-decimal kappa/CI and mean±SD scores across Radiology vs Orthopedic superjacent level assessments; graded conservatively as L2. |
| 7 | `L2` | Obs & Gyn | PMC9827976 | 35638182 | 2022 | Ultrasound in Obstetrics & Gynecology | `within_paper_row_clone:meansd_or_num_diff_p` | [QUARANTINED US/EU] Cord arterial pH '7.26±0.09 vs 7.28±0.08' reports p=0.14 in Table 3 vs p=0.13 in Table 4 (minor 0.01 p-value drift). |

## Artifacts Produced
- `verified_new_hits.csv` — China L1/L2 ONLY (`23` rows: `8` L1 + `15` L2)
- `international_control_hits_m12.csv` — US/EU Pure External Control ONLY (`7` rows: `1` L1 + `6` L2)
- `per_hub_stats.csv` — 100% exact clean denominators by Arm × Specialty
- `method_M12_summary.json` — Complete structured stats, Wilson 95% CIs, Fisher exact tests & assertions
- `method_M12_report.md` & `method_M12_report.html` — Standalone reports with inline SVG chart