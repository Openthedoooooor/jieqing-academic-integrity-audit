# Method Wave M8 Report: Cross-Paper Multi-Decimal Table Collision & Within-Paper Closed-Form Audit (N = 2,900)

**Date**: 2026-12-20 | **Compute**: R2 (8 threads max) | **FP Gate**: 0.0% (every hit verified in raw JATS XML + live PubMed `esummary`)

## Executive Summary

- **Fresh Corpus Scanned (100% Clean Denominator)**: **2,900 Chinese PMC OA JATS XML papers (2023–2026)** across **12 high-volume OA venues** (**188,556** table rows; **83,625** multi-decimal numeric rows; **305,282** unique 3-decimal/multi-decimal trigrams indexed).
- **Strict Zero-Overlap Verified**: `doi_overlap == 0`, `pmid_overlap == 0`, `pmcid_overlap == 0` against `live_unique_l1_papers_master.csv` (1,400 DOIs, 1,290 PMIDs) and all **1,500** M6 manifest PMCIDs.
- **Check A (Cross-Paper Multi-Decimal Collision)**: **1,317 raw candidate pairs** (`1,302` distinct-author, `10` shared-author, `4` public-DB-likely, `1` GWAS `rsID`). Deep 3-decimal+ filtering isolated **93 sharp pairs** (`51` shared TCGA cohorts, `27` no-shared-DB pairs). Adversarial inspection of raw XML tables confirmed **0 / 2,900 (`0.00%`) verified non-public-DB independent-cohort clinical table clones** — demonstrating that post-2023 OA papers rarely exhibit verbatim cross-paper table reuse, while naive numeric fingerprinting without a TCGA/NHANES/binomial-CI 0% FP gate produces massive false positives!
- **Check B (Within-Paper Multi-Row Impossible Closure)**: **181 raw candidate papers** (`54` high-severity excluding pct-only). Adversarial raw-XML verification confirmed **12 unretracted L1 hard violations (0.41%)** and **13 unretracted L2 reporting/swap/mislabeled defects (0.45%)** — **0 already-retracted**. Clean rate: **2,875 / 2,900 = 99.14% CLEAN**.
- **Key Methodological Takeaway**: Check B's `OR != exp(beta)` and `effect_outside_ci_multirow` detectors delivered dramatic new unretracted L1 findings in 2023–2026 clinical/ML/MR papers (including a *Frontiers in Medicine* 2025 paper where **all 8/8 multivariable logistic regression rows** simultaneously contradict `OR = exp(B)`, `z = B/SE`, and `P`-values, and a *Heliyon* 2024 paper reporting **`P = 1.038`** and an inverted CI alongside `B = 21.07 / OR = 14.14`).

## Check A Breakdown (Why 0% FP Gate Was Critical)

| Category | Raw Pairs | Adjudication |
|---|---:|---|
| `NHANES_SEER_UKB vs NHANES_SEER_UKB` | 505 | Shared weighted public survey baselines (legitimate) |
| `Clinical vs NHANES_SEER_UKB` | 367 | Coincidental 2-decimal HR/OR tuples (birthday paradox) |
| `MR vs NHANES_SEER_UKB` / `MR vs MR` | 162 | Shared OpenGWAS/UKB estimates & small-decimal rounding |
| `TCGA Bioinformatics (3-dec+ exact)` | 51 | Shared verbatim TCGA-LIHC/COAD/UCEC/STAD univariate Cox rows (legitimate) |
| `shared_authors` | 10 | Same research team secondary analyses |
| `public_db_likely` / `public_gwas_rsid` | 5 | Explicit public database / rsID rows |
| `Non-DB sharp 3-dec+ clinical pairs` | 27 | Inspected raw XML: either unlabeled TCGA-LIHC rows or single shared binomial Wald CIs (e.g. `0.938 [0.882–0.994]`) |
| **Verified non-public-DB table clones (L1)** | **0** | **0.00% (0/2,900)** — *bonus L2 typo caught in `PMC13272049` Table 4* |

## Exact Clean Denominators (`per_hub_stats.csv`)

### By Journal
| hub | n_scanned | n_l1 | n_l2 | n_clean | clean_pct | l1_pct |
|---|---|---|---|---|---|---|
| Aging | 200 | 0 | 0 | 200 | 100.0 | 0.0 |
| BMC Cancer | 250 | 2 | 2 | 246 | 98.4 | 0.8 |
| BMC Genomics | 200 | 0 | 0 | 200 | 100.0 | 0.0 |
| Frontiers in Endocrinology | 260 | 1 | 1 | 258 | 99.23 | 0.38 |
| Frontiers in Immunology | 280 | 0 | 0 | 280 | 100.0 | 0.0 |
| Frontiers in Medicine | 260 | 4 | 2 | 254 | 97.69 | 1.54 |
| Frontiers in Oncology | 280 | 2 | 1 | 277 | 98.93 | 0.71 |
| Heliyon | 100 | 1 | 0 | 99 | 99.0 | 1.0 |
| Journal of Translational Medicine | 250 | 0 | 0 | 250 | 100.0 | 0.0 |
| Medicine | 280 | 1 | 3 | 276 | 98.57 | 0.36 |
| PLOS ONE | 260 | 0 | 4 | 256 | 98.46 | 0.0 |
| Scientific Reports | 280 | 1 | 0 | 279 | 99.64 | 0.36 |

### By Publication Year
| hub | n_scanned | n_l1 | n_l2 | n_clean | clean_pct | l1_pct |
|---|---|---|---|---|---|---|
| 2023 | 523 | 1 | 2 | 520 | 99.43 | 0.19 |
| 2024 | 732 | 3 | 4 | 725 | 99.04 | 0.41 |
| 2025 | 863 | 4 | 3 | 856 | 99.19 | 0.46 |
| 2026 | 782 | 4 | 4 | 774 | 98.98 | 0.51 |

### By Subtype
| hub | n_scanned | n_l1 | n_l2 | n_clean | clean_pct | l1_pct |
|---|---|---|---|---|---|---|
| Bioinformatics | 648 | 1 | 0 | 647 | 99.85 | 0.15 |
| Clinical | 1123 | 8 | 6 | 1109 | 98.75 | 0.71 |
| MR | 360 | 1 | 2 | 357 | 99.17 | 0.28 |
| Meta | 26 | 0 | 0 | 26 | 100.0 | 0.0 |
| NHANES_SEER_UKB | 627 | 2 | 5 | 620 | 98.88 | 0.32 |
| Other_OA | 116 | 0 | 0 | 116 | 100.0 | 0.0 |

## Verified Unretracted L1 Findings (n = 12)

| pmcid | pmid | year | journal | subtype | mechanism | summary_zh_or_en |
|---|---|---|---|---|---|---|
| PMC12263567 | 40672825 | 2025 | Frontiers in Medicine | Clinical | or_ne_exp_beta_all_rows_plus_wald_p | Table 2 Multivariable logistic regression: ALL 8/8 rows fail OR=exp(B), z=B/SE, and P-values (e.g. Albumin B=0.066, SE=0.331, OR=1.57 [exp=1.07], z=5.764 [B/SE=0.20], p=0.003; Hemoglobin B=0.154, SE=0.288, OR=3.17 [exp=1.17], z=3.421 [B/SE=0.53], p=0.002; Prealbumin B=3.541, OR=4.36 [exp=34.50]). |
| PMC11214466 | 38947447 | 2024 | Heliyon | Clinical | or_ne_exp_beta_wald_ci_p_gt1 | Table 9 Binary logistic regression (29 rows): Systemic impossible mismatches across B, SE, Wald, OR, CI, and P — Sex B=21.070/OR=14.141 (exp=1.41e9); Mode of admission B=19.462/OR=23.18; Vasoactive agents B=-20.037/OR=0.751; PLT inverted CI (0.995-0.987); PCT/NEWS/GCS/SOFA Wald & OR contradictions; CCU/Total stay P=1.038 (>1.0). |
| PMC13216482 | 42221116 | 2026 | Frontiers in Medicine | Clinical | or_ne_exp_beta_plus_wald_p | TABLE 4 Multivariate logistic regression: Comorbid diabetes B=2.281, OR=3.784 (exp=9.787); Serum beta-CTX B=4.405, OR=5.879 (exp=81.86, 13.9x discrepancy); Glucocorticoid >=6m Wald=2.652 yet P=0.013 (exact df=1 P=0.1034). |
| PMC13638423 | 42840037 | 2026 | Frontiers in Medicine | Clinical | or_ne_exp_beta_sign_inversion | Table 4 Multivariate logistic regression: PLT nadir has sign-inverted B=-0.982 vs OR=2.945 (1.328-6.527; exp(-0.982)=0.375); PLT recovery time has B=0.136 vs OR=3.872 (exp=1.146, 3.38x discrepancy), while remaining 5 rows satisfy OR=exp(B). |
| PMC11552536 | 39529837 | 2024 | Frontiers in Oncology | Clinical | or_ne_exp_beta_all_rows | Table 4 Multivariate analysis: ALL 4/4 predictor rows fail OR=exp(B) (Multifocal B=1.816/OR=1.163 [exp=6.147]; Microcalcifications B=0.938/OR=1.391 [exp=2.555]; Architectural Distortion B=1.145/OR=1.318 [exp=3.142]; Stiff rim B=1.754/OR=1.173 [exp=5.778]). |
| PMC12688939 | 41366988 | 2026 | Medicine | NHANES_SEER_UKB | effect_outside_ci_multirow | Table 2 Logistic regression OR (95% CI): Caffeine Small Model 4 = 9.63 (0.41-2.98, strictly above CI); Caffeine Large Model 4 = 1.25 (2.21-15.52*, strictly below CI), plus systematically asymmetric CIs across rows (e.g. PA Large Model 3 = 1.67 [1.66-3.86*]). |
| PMC11688372 | 39744008 | 2024 | Frontiers in Oncology | Clinical | effect_outside_ci_plus_p_ci_conflict | Table 3 Univariate/multivariate analysis: Female OR=0.93 (0.79-0.90, above CI); T4 OR=1.65 (1.40-2.51, p=0.327 yet CI excludes 1.0); N1 OR=1.23 (1.13-2.12, p=0.581); N2 OR=1.77 (1.33-2.44, p=0.123); multivariate Location Left B=1.22/OR=2.72 (exp=3.39) & KPS>=90 B=-1.87/OR=0.11 (exp=0.154). |
| PMC13396362 | 42162116 | 2026 | Scientific Reports | Clinical | effect_outside_ci_17cells | Table 2 ML model performance across eICU-Train/Valid & MIMIC-IV/III: 17 cells have point estimates strictly outside their own 95% CIs (e.g. eICU-Train AdaBoost Sens 0.797 [0.726-0.770]; eICU-Valid F1: AdaBoost 0.856 [0.406-0.519], KNN 0.799 [0.298-0.398], LR 0.789 [0.361-0.483], NB 0.874 [0.385-0.506], XGB 0.853 [0.386-0.490]). |
| PMC11965131 | 40182634 | 2025 | Frontiers in Endocrinology | NHANES_SEER_UKB | effect_outside_ci_9of12_cells | Table 6 Relative odds of waist circumference by AIP: 9/12 cells have point OR strictly below their own 95% CI across ALL 3 models (AIP Model 1-3: 16.14 [20.38-26.02], 16.37 [20.56-26.15], 15.60 [19.79-25.48]; Q3 & Q4 similarly outside CI in all 3 models). |
| PMC9817372 | 36609254 | 2023 | BMC Cancer | Bioinformatics | effect_outside_ci_7of12_cells | Table 2 HCC survival Cox regression: 7/12 HR cells strictly outside their own 95% CIs (Gender 0.536 [0.642-1.669]; Age 0.517 [0.508-1.604]; Tumor size 0.637 [0.663-1.807] p=0.019; TNM 1.408 [0.574-1.397] p=0.021; Multiplicity 0.573 [0.607-1.302]). |
| PMC12705608 | 41409362 | 2025 | Frontiers in Medicine | Clinical | effect_outside_ci_11of12_cells | Table 5 ROX/SOFA predictive performance: 11/12 cells have point estimate strictly below reported 95% CI (ROX Sens 0.37 [0.42-0.49], Spec 0.74 [0.80-0.85], Acc 0.68 [0.72-0.74], AUC 0.62 [0.63-0.64]; SOFA Sens/Spec/AUC and Combined Sens/Spec/Acc/AUC all below lower CI). |
| PMC11708065 | 39773128 | 2025 | BMC Cancer | MR | or_ne_exp_beta_plus_copied_mr_or | Table 4 Two-sample MR results (Liver outcomes): Severe OR!=exp(B) corruption (MR-Egger B=38.987/OR=4959.511 [exp=8.55e16]; Weighted median B=12.975/OR=435.582 [exp=431,490]) plus Weighted mode OR=559101.526 verbatim duplicated from Pancreas Weighted mode row above. |

## Verified Unretracted L2 Findings (Conservatively Downgraded, n = 13)

| pmcid | pmid | year | journal | subtype | mechanism | summary_zh_or_en |
|---|---|---|---|---|---|---|
| PMC9906958 | 36750791 | 2023 | BMC Cancer | Clinical | inverted_reference_ci | Table 4 Multivariate logistic regression: 3/5 rows report 1/CI instead of CI (Age<45 OR=3.380 [0.181-0.417], 1/CI=2.40-5.52; 10-20mm OR=2.228 [0.094-0.367]; >20mm OR=4.795 [0.199-0.761]). Downgraded to L2 as inverted-reference coding error. |
| PMC12945758 | 41767511 | 2026 | Frontiers in Medicine | Clinical | column_swap_male_female_and_dup_row | Table 1 Subject characteristics: Female row shows Overall 318 vs 417+118=535 (note 853-318=535, Male/Female swapped), Median/Q1 swapped in Age/Weight/BMI, and identical 22 (17-33)/22 (17-31)/23 (18-35) pasted into both DHCA and SCP time rows. |
| PMC12333993 | 40779494 | 2025 | PLOS ONE | Clinical | column_rotation_and_mixed_pct_denom | Table 1 MIMIC-IV Baseline: Sepsis (Total=31, Arm1=69, Arm2=100; 100/3747=2.7%) and Tumor (44, 88, 132) rotated left by one column; Sex/ACS mix row-percent into column-percent. |
| PMC13265370 | 42305955 | 2026 | Frontiers in Medicine | Clinical | intercept_or_paste_error | TABLE 3 Multinomial regression: Both Intercept rows display incompatible ORs (Pre-frail B=1.78, OR=0.92; Frailty B=2.30, OR=0.834) plus HB row mismatch (B=0.08 vs OR=1.018). |
| PMC11548740 | 39514584 | 2024 | PLOS ONE | NHANES_SEER_UKB | swapped_ci_adjacent_rows | Table 2 NHANES METS-IR: Model 1 Q3 (5.54 [10.47, 16.84]) and Q4 (13.28 [2.47, 5.34]) have their 95% CIs swapped between rows. |
| PMC10319063 | 37409252 | 2023 | Frontiers in Oncology | Clinical | single_row_sign_inversion | Table 4 Multivariate Cox regression: Single row CD56 has sign-inverted B=-0.907 vs HR=1.404 (1.220-1.740; exp(-0.907)=0.404); other 15/15 rows are exact. |
| PMC11340113 | 39169325 | 2024 | BMC Cancer | Clinical | single_row_copied_or | Table 3 Logistic regression: Single row ALBI=3 has B=-0.209 vs OR=0.968 (copied from NLR row above); remaining rows are exact. |
| PMC10898752 | 38412162 | 2024 | PLOS ONE | NHANES_SEER_UKB | mislabeled_beta_as_hr | Table 4 Threshold effect analysis: Linear regression beta coefficients (negative values e.g. -0.001 [-0.009, 0.007]) mislabeled under column header 'Adjusted HR (95% CI)'. |
| PMC11849891 | 39992894 | 2025 | PLOS ONE | NHANES_SEER_UKB | mislabeled_beta_as_or | Table 5 Two-piecewise linear regression: Linear regression beta coefficients (-0.19 [-0.28, -0.11], -0.42 [-0.65, -0.19]) mislabeled under column header 'OR (95%CI)'. |
| PMC13549515 | 42700020 | 2026 | Medicine | NHANES_SEER_UKB | mislabeled_beta_as_or | Table 4 Subgroup analysis: Linear regression beta coefficients (0.17 [-0.05, 0.38], 0.22 [-0.04, 0.48]) mislabeled under column header 'OR (95% CI)'. |
| PMC12401383 | 40898517 | 2025 | Medicine | MR | mixed_beta_and_or_column | Table 5 MVMR: Raw beta values pasted into the OR column in multiple rows (e.g. AIH->Hypothyroidism MR-Egger B=0.022, OR=0.018 [0.010-0.034]; Median B=0.003, OR=0.002). |
| PMC12863849 | 41630329 | 2026 | Medicine | MR | duplicated_beta_into_se_col | Table 3 MR results: IVW and Weighted mode rows duplicate beta into the SE column and shift SE into the OR column (IVW B=0.0003882, SE=0.0003882, OR=0.0001975). |
| PMC11424431 | 39329104 | 2024 | Frontiers in Endocrinology | NHANES_SEER_UKB | two_typo_ci_cells | Table 2 NHANES Klotho vs ePWV: 2 likely sign/decimal typos (Non-HT Model 2 Q3: -0.03 [-0.12, -0.06] likely +0.06; HT Model 1 Q3: -0.50 [-0.22, 0.12] likely -0.05). |

## Guardrails & Attribution Notes

- Every verified hit was checked via live PubMed `esummary` (25/25 confirmed **unretracted**, 0 errata/corrigenda).
- Parser-alignment false positives (e.g., `PMC12222213`, `PMC11384993`, `PMC13681113`, `PMC12460117`, `PMC11161117`, `PMC13638634`, `PMC11112802`, `PMC11889201`, `PMC12474971`, `PMC13461924`, `PMC11827370`, `PMC13713330`, `PMC13741366`, `PMC13322868`, `PMC9877416`, `PMC13407105`, `PMC10684949`, `PMC11260624`, `PMC11389553`, `PMC10997073`, `PMC10863885`, `PMC13638581`, `PMC11007162`, `PMC11555288`, `PMC10916036`, `PMC10962816`, `PMC12698629`, `PMC11724602`, `PMC10951504`) were **100% purged** during raw-XML verification.
- Conservative `L2` downgrades were applied to inverted-reference CIs (`PMC9906958`), single-row copy/sign errors (`PMC10319063`, `PMC11340113`), column swaps/rotations (`PMC12945758`, `PMC12333993`, `PMC11548740`, `PMC12863849`), and linear-regression `beta` mislabeled as `OR`/`HR` (`PMC10898752`, `PMC11849891`, `PMC13549515`).