# Method Wave M6: Closed-Form Consistency Audit of Meta-Analyses, Mendelian Randomization (MR), and Clinical Epidemiology (NHANES/SEER/UK Biobank)

**Date**: 2026-12-20 | **Cohort Era**: 2022–2026 PMC OA JATS XML | **Compute**: R2 (≤8 threads) | **Verification**: 100% Manual Raw-XML + Live PubMed `esummary` (`0` retractions/errata, **0% FP Gate**)

## 1. Executive Summary & Clean Denominators

- **Zero-Overlap Assertions**: `doi_overlap = 0`, `pmcid_overlap = 0`, `pmid_overlap = 0` against `live_unique_l1_papers_master.csv`.
- **Strict External Control Quarantine**: US/EU control findings (`N = 2` L2, `0` L1) are isolated **exclusively** in `international_control_hits_m6.csv` and never merged into `verified_new_hits.csv`.
- **Total Unbiased Cohort**: **`1,500` PMC OA papers** (`1,200` China + `300` US/EU Control, balanced 1:1:1 across MR, Meta-Analysis, and NHANES/SEER/UK Biobank).
- **Automated Triage → Adversarial 0%-FP Filtering**:
  - Arm A (China): `98 / 1,200` flagged (`352` raw alerts) → **`24` verified papers (`5 L1` + `19 L2`), `1,176 / 1,200 = 98.00% CLEAN`** (PPV of raw triage = 24.5%; **74 parser/benign FPs eliminated**).
  - Arm B (US/EU Control): `30 / 300` flagged (`125` raw alerts) → **`2` verified papers (`0 L1` + `2 L2`), `298 / 300 = 99.33% CLEAN`** (28 parser/benign FPs eliminated).

## 2. China vs US/EU & Subtype Prevalence (Fisher Exact Tests)

| Arm | Subtype | N Audited | L1 Hits | L2 Hits | Total (L1+L2) | L1 % | L1+L2 % (95% Wilson CI) | CLEAN (n, %) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| China | MR | 400 | 2 | 7 | 9 | 0.50% | 2.25% (1.19–4.22%) | 391 (97.75%) |
| China | Meta | 400 | 2 | 2 | 4 | 0.50% | 1.00% (0.39–2.54%) | 396 (99.00%) |
| China | NHANES_SEER_UKB | 400 | 1 | 10 | 11 | 0.25% | 2.75% (1.54–4.86%) | 389 (97.25%) |
| **China** | **ALL_SUBTYPES** | 1200 | 5 | 19 | **24** | 0.42% | 2.00% (1.35–2.96%) | 1176 (98.00%) |
| US/EU_Control | MR | 100 | 0 | 0 | 0 | 0.00% | 0.00% (0.00–3.70%) | 100 (100.00%) |
| US/EU_Control | Meta | 100 | 0 | 0 | 0 | 0.00% | 0.00% (0.00–3.70%) | 100 (100.00%) |
| US/EU_Control | NHANES_SEER_UKB | 100 | 0 | 2 | 2 | 0.00% | 2.00% (0.55–7.00%) | 98 (98.00%) |
| **US/EU_Control** | **ALL_SUBTYPES** | 300 | 0 | 2 | **2** | 0.00% | 0.67% (0.18–2.40%) | 298 (99.33%) |

### Statistical Comparisons (Two-Sided Fisher Exact Tests)
- **China vs US/EU (`L1` only)**: `5/1,200` (**0.42%**) vs `0/300` (**0.00%**), `p = 0.5897`.
- **China vs US/EU (`L2` only)**: `19/1,200` (**1.58%**) vs `2/300` (**0.67%**), `OR = 2.40`, `p = 0.2837`.
- **China vs US/EU (`L1+L2` combined)**: `24/1,200` (**2.00%**) vs `2/300` (**0.67%**), `OR = 3.04`, `p = 0.1398`.
- **Within China subtypes (`L1+L2`)**: MR (`9/400 = 2.25%`), NHANES/SEER/UKB (`11/400 = 2.75%`), Meta (`4/400 = 1.00%`).
  - MR vs Meta: `p = 0.2629` | MR vs NHANES/SEER/UKB: `p = 0.8216` | Meta vs NHANES/SEER/UKB: `p = 0.1150`.

> **Methodological Note on Power & Interpretation**: China shows a **3.0× higher** overall closed-form defect rate (`2.00%` vs `0.67%`) and accounts for **100% (5/5) of hard structural L1 contradictions** (including impossible inverted meta-analysis subgroup partitions, systemic 10× table corruption across 4 tables, multi-row MR mediation arithmetic failures, verbatim copied Bayesian MCMC network meta-regression rows, and 9-row `OR = exp(-β)` sign inversions). With `N = 300` in the matched US/EU control, two-sided Fisher tests are directionally consistent (`OR = 3.04`, `p = 0.14`) but underpowered at α = 0.05 to rule out chance on overall rate alone. Importantly, **98.0% of China OA papers** in this random 2022–2026 cohort passed all six deterministic closed-form checks cleanly.

## 3. Top Verified `L1` Findings (China, `5 / 1,200 = 0.42%`)

### L1-1: `PMC13721340` (`PMID:42958110` | `DOI:10.1186/s12885-026-16508-y` | 2026 | *BMC Cancer* | **Meta**)
- **Title**: Overexpression of small nucleolar RNA host gene family members predicts poor bladder cancer prognosis: based on a systematic review and meta-analysis
- **Institution**: 1https://ror.org/050s6ns64grid.256112.30000 0004 1797 9307Department of Urology, Zhangzhou Affiliated Hospital of FuJian Medical University, Number of 59, Shengli West Road, Zhangzhou, Fujian Province 363000 China
- **Check**: `repeated_stat_collision` | **Evidence**: Table 3 (Subgroup analysis of SNHG expression and bladder cancer prognosis): 4 distinct subgroup dichotomies (NOS 9 vs <9, N>=100 vs <100, Multivariate vs Univariate, Source of HR: paper vs survival curve) all share the identical 2-vs-11 study partition (395 vs 648 patients) and repeat the exact same multi-decimal HR/95%CI/I2/P blocks — AND the 'paper' (n=2, 395) vs 'survival curve' (n=11, 648) estimates are INVERTED (paper=1.367 [0.893-1.840] p=0.853 vs survival curve=2.175 [1.092-3.258] p=0.574). Additionally, 'low expression' reports a mathematically impossible negative lower CI for a Hazard Ratio: 0.8 (-0.280-1.880).

### L1-2: `PMC12927725` (`PMID:41737305` | `DOI:10.2147/jpr.s555970` | 2026 | *Journal of Pain Research* | **NHANES_SEER_UKB**)
- **Title**: Patterns of Comorbidity Between Chronic Pain and Chronic Diseases in US Adults: A Cross-Sectional Analysis of NHANES Data
- **Institution**: 6Department of Science and Research, The Affiliated Anning First People’s Hospital of Kunming University of Science and Technology, Kunming, 650300, People’s Republic of China; School of Basic Medical Sciences, Kunming University of Science and Techn
- **Check**: `effect_outside_ci` | **Evidence**: Systemic 10x decimal/formatting corruption across 4+ separate subgroup tables (Tables 5, 7, 9, 10) plus percentage column: Table 5 reports 'All patients: 7135 (1000.00%)', 'PIR >3: 2640 (370.00%)', 'Other Hispanic: OR = 40.00 (2.55-6.28)', and 'No (R32): OR = 4.62 (40.00-5.33)'; Table 7 reports 20.00 (0.86-4.63); Table 9 reports 140.00 (1.70-115.53); Table 10 reports 30.00 (0.99-9.10). Every trailing '.00' value appears inflated 10-fold and strictly violates OR in [lower, upper] CI bounds across 4 tables.

### L1-3: `PMC13292545` (`PMID:42235687` | `DOI:10.1016/j.virusres.2026.199756` | 2026 | *Virus Research* | **MR**)
- **Title**: Biological Aging, Immune Phenotypes, and Susceptibility to COVID-19 and Sepsis: A Mendelian Randomization Study
- **Institution**: bDepartment of Geriatrics, Qingdao Mental Health Center, Qingdao University, Qingdao, Shandong Province, China.
- **Check**: `regression_exp_beta` | **Evidence**: Structural multi-row contradictions in MR mediation Table 3: (1) R04 (Smoking Initiation -> MV-Age -> COVID-19) duplicates Total effect (C) OR=2.289 (1.342-3.900), beta=0.828 verbatim as Direct effect (B) OR=2.289 (1.343-3.900), beta=0.828, and reports Mediation beta=-0.100 alongside OR=0.940 (true exp(-0.100)=0.905); (2) R05 reports A*B=(-0.084)*(0.096)=-0.0081 as Mediation beta=-0.001 with proportion +1.208%; (3) R06 (BMI -> MV-Age -> COVID-19) copies beta_B=0.828 from R04 and reports (-0.082)/(-0.345)=+23.77% as 7.826%; (4) R03 (BMI -> TL -> Sepsis) reports (-0.045)*(0.137)/0.413=-1.49% as +14.528% (10x off + sign flip).

### L1-4: `PMC13645338` (`PMID:42842940` | `DOI:10.2196/95903` | 2026 | *Journal of Medical Internet Research* | **Meta**)
- **Title**: Effects of Digital Health Interventions in Chronic Musculoskeletal Pain: Systematic Review and Bayesian Network Meta-Analysis of Randomized Controlled Trials
- **Institution**: 1Teaching and Research Section of Clinical Nursing, Xiangya Hospital Central South University, Xiangya Hospital, Central South University, Changsha, Hunan, 410008, China, 86 13873158943, 86 13873158943
- **Check**: `repeated_stat_collision` | **Evidence**: Table 3 (Univariable Bayesian network meta-regression analyses for functional disability): two distinct covariates — R00 'RoB 2 high risk' and R03 'Control type' — report 100% bit-for-bit identical posterior estimates across ALL 4 numerical columns: B=0.008 (-0.186 to 0.206), delta-DIC=-0.02, Dbar=101.05, Between-study SD=0.30 (0.17 to 0.43).

### L1-5: `PMC12826240` (`PMID:41560044` | `DOI:10.1097/md.0000000000047086` | 2026 | *Medicine* | **MR**)
- **Title**: Dissecting the relationship between hypertensive disorders of pregnancy and branched-chain amino acids: An integrated investigation combining Mendelian randomization, transcriptomics, and machine learning
- **Institution**: aDepartment of Pharmacy, Women’s Hospital School of Medicine Zhejiang University, Hangzhou, Zhejiang Province, China
- **Check**: `regression_exp_beta` | **Evidence**: Table 3 (MR analysis of HDP on BCAAs): systematic multi-row directional contradiction across 9 of 20 rows (R00, R01, R02, R05, R10, R11, R13, R14, R17), where beta is reported positive while OR = exp(-beta) < 1 (e.g., R05 Leucine MR Egger beta=+0.063 vs OR=0.939; R10 Isoleucine MR Egger beta=+0.047 vs OR=0.954; R00 Total BCAAs MR Egger beta=+0.013 vs OR=0.987). Missing minus signs reverse the stated causal direction in beta vs OR.

## 4. Verified `L2` Summary (China `19/1,200 = 1.58%` | US/EU Control Quarantined `2/300 = 0.67%`)

| Arm | PMCID | PMID | Subtype | Year | Journal | Check | Brief Evidence |
|---|---|---|---|---|---|---|---|
| China | `PMC13743938` | `42965987` | MR | 2026 | *Brazilian Journal of Otorhinolaryngology* | `regression_exp_beta` | Table 1 R03 (Simple mode): beta=0.009 (exp=1.009) reported with OR=1.257 strictly outside 95% CI [0.857, 1.188]. All other 9 rows consistent. |
| China | `PMC12971251` | `41802718` | MR | 2026 | *The Journal of Obstetrics and Gynaecology Research* | `regression_exp_beta` | Table 3 R00 (Sleeplessness/insomnia -> PCOS): beta=0.21 (exp=1.234) vs reported OR=1.97 (1.32-2.96) (ln(1.97)=0.678; 37.4% discrepancy). |
| China | `PMC13183108` | `42152316` | MR | 2026 | *Medicine* | `regression_exp_beta` | Table 2 R01 (WME): beta=-0.060 (SE=0.343, exp=0.942, 95% CI 0.48-1.84) reported with OR=0.61 (single-cell transposition/typo). |
| China | `PMC13183147` | `42152379` | MR | 2026 | *Medicine* | `regression_exp_beta` | Table 2 R07 (Total stigmasterol -> Total fatty acids, WM): beta=0.110 (SE=0.062, exp=1.116) vs reported OR=1.26 (0.90-1.77). |
| China | `PMC13632949` | `42826328` | MR | 2026 | *Medicine* | `regression_exp_beta` | Table 3 R22 (Simple mode): beta=-0.115 (exp=0.891) vs reported OR=1.122 (0.497-2.536) (exact sign flip: exp(+0.115)=1.122). |
| China | `PMC13201008` | `42175415` | NHANES_SEER_UKB | 2026 | *Medicine* | `effect_outside_ci` | Table 4 R39 (HTN: No, Sedentary vs moderate): HR=2.05 reported with 95% CI 2.17-3.59 (p=0.01; likely typo 2.17 for 1.17). |
| China | `PMC12642245` | `41287115` | NHANES_SEER_UKB | 2025 | *European Journal of Medical Research* | `effect_outside_ci` | Table 2 R06 (Q4, Model 2): OR=3.34 (1.65, 3.32) strictly above its own upper CI bound (likely typo 3.34 for 2.34). |
| China | `PMC13049204` | `41938176` | MR | 2026 | *International Journal of Women's Health* | `effect_outside_ci` | Table 1 R50 (CD45RA on resting CD4 Treg, IVW): OR=1.71 (1.02-1.34) strictly above upper CI bound (geometric mean=1.17; likely digit swap). Also R49 typo '0/93'. |
| China | `PMC13078201` | `41964897` | NHANES_SEER_UKB | 2026 | *Future Science OA* | `effect_outside_ci` | Table 3 R04 (T2 vs T1, Multivariate): HR=1.67 (0.99-1.38), p=0.072 strictly above upper CI bound (likely typo 1.67 for 1.17). |
| China | `PMC13200915` | `42175484` | NHANES_SEER_UKB | 2026 | *Medicine* | `effect_outside_ci` | Table 5 R06 (CERAD, WBC, Model 3): beta=1.55 reported with 95% CI -4.28 to 1.19 (dropped minus sign; should be -1.55). |
| China | `PMC13280809` | `42318783` | NHANES_SEER_UKB | 2026 | *Mediators of Inflammation* | `effect_outside_ci` | Table 2 R06 (Q4, Model 2): beta=2.61 (-4.29, -0.93), p=0.01 (dropped minus sign; should be -2.61). |
| China | `PMC13651049` | `42458396` | Meta | 2026 | *BMC Psychiatry* | `effect_outside_ci` | Table 2 R02 (Publication years meta-regression): beta=-0.2187 with 95% CI -0.0517 to 0.0079 (midpoint=-0.0219; 10x decimal typo). |
| China | `PMC13651499` | `42857135` | Meta | 2026 | *eClinicalMedicine* | `effect_outside_ci` | Table 3 R22 (Age meta-regression): beta=-0.109 with 95% CI [-0.047 to 0.025] (midpoint=-0.011; 10x decimal typo). |
| China | `PMC13672026` | `42890055` | NHANES_SEER_UKB | 2026 | *Frontiers in Endocrinology* | `effect_outside_ci` | Table 2 R41 (Sleep score 5, Model 1): HR=2.201 (0.939, 1.110) strictly above upper CI bound (compare Model 2: 2.206 [0.196, 24.780]; wrong CI pasted). |
| China | `PMC13720849` | `41562478` | MR | 2025 | *Psychiatry and Clinical Psychopharmacology* | `effect_outside_ci` | Table 4 R01 (Weighted median): OR=1.075 (0.929-0.244) (upper CI typo 0.244 instead of 1.244; exp(0.072+1.96*0.075)=1.245). |
| China | `PMC13592930` | `42760689` | NHANES_SEER_UKB | 2026 | *Medicine* | `arm_sum_mismatch` | Table 1 header: Total n=8246 vs arms 6115 + 2121 = 8236 (diff=-10). Confirmed digit typo '2121' for '2131' via Male row: 1116/2131 = 52.37% (exact match to reported 52.37%). |
| China | `PMC12603864` | `41230143` | NHANES_SEER_UKB | 2025 | *Translational Andrology and Urology* | `fraction_pct_mismatch` | Table 1 R06 (Black, Training cohort n=712): reported 29 (44.10%) — true percentage is 4.07% (40.03 pp error; likely typo 44.10 for 4.10). |
| China | `PMC13593132` | `42760724` | NHANES_SEER_UKB | 2026 | *Medicine* | `fraction_pct_mismatch` | Table 1 R18 (HF, No CAD n=7361): reported 138 (16.87%) — true percentage is 1.87% (15.00 pp error; stray leading digit '1'). |
| China | `PMC12794270` | `41531546` | NHANES_SEER_UKB | 2026 | *Journal of Diabetes Research* | `fraction_pct_mismatch` | Table 2 (T2D cohort N=14,066): Female reported 5710 (46.5%), Male 8356 (53.5%) — true percentages are 40.59% / 59.41% (5.91 pp mismatch). |

### Quarantined US/EU Control Hits (`international_control_hits_m6.csv` — NOT merged into China counters)

| Arm | PMCID | PMID | Subtype | Year | Journal | Check | Brief Evidence |
|---|---|---|---|---|---|---|---|
| US/EU | `PMC12936134` | `41312927` | NHANES_SEER_UKB | 2025 | *Asian Pacific Journal of Cancer Prevention : APJCP* | `effect_outside_ci` | Table 2 R05 (Total, 2007-2013): age-adjusted incidence rate 10.0 (10.3-10.5) strictly below its own 95% CI (crude 43,446/417,019,115 = 10.42; likely typo 10.0 for 10.4). |
| US/EU | `PMC13643490` | `42166742` | NHANES_SEER_UKB | 2026 | *The Journals of Gerontology Series A: Biological Sciences and Medical Sciences* | `effect_outside_ci` | Table 2 R02 (Men only, Model C): HR=2.02 (2.10-2.31) strictly below lower CI bound (digit transposition of Model A 2.20 [2.10-2.31]). |

## 5. Adversarial False-Positive Rejection Taxonomy (74 China + 28 US/EU Alerts Cleared)

To enforce a strict **0% FP Gate**, every raw automated alert was inspected against its full JATS XML table grid, column headers, caption, and footnotes:
- **Space-separated thousands parsing (`N = 494 072` → `494`)**: eliminated across both arms.
- **Multi-axis Table 1 headers** (`By group` + `By dataset`, `Before PSM` + `After PSM`, `IBD` overlapping `CD+UC`): eliminated.
- **Drug-target MR reciprocal orientation** (`OR (inhibition) = exp(-β)`, e.g. `PMC13772775`): eliminated.
- **PHESANT linear OLS `β` vs logistic `OR`** (`PMC11249732`, *eLife*): eliminated.
- **Cross-model/cross-direction column pairings** (`Anxiety β` vs `Depression OR` in `PMC13038522`; `Forward β` vs `Reverse OR` in `PMC13632383`): eliminated.
- **Taxonomic nesting in MiBioGen MR** (`Family Bacteroidaceae` = `Genus Bacteroides` sharing identical 9 SNPs; `class Lentisphaeria` = `order Victivallales` sharing 8 SNPs): eliminated.
- **Complete-case missing data & NHANES survey-weighted `%` vs unweighted `n`**: eliminated.
- **Unicode minus / missing leading zero / European comma / `mean (SD)` misparsed as `n (%)` / reversed `(hi, lo)` CI ordering**: eliminated.
