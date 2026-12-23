# Method Wave M1 — Closed-Form Clinical/Table Consistency Audit

> **Arms**: China Top-12 Clinical Hospitals (`N = 900`, 75/hospital) vs. US/EU Top-12 Matched External Control (`N = 456`, 38/institution) — **strictly quarantined**, PMC OA JATS XML (2020–2026), **0% FP Adversarial Verification Gate**, **0 overlap** with `live_unique_l1_papers_master.csv`.

## 1. Executive Summary & Fisher Exact Tests

| Metric | China Top-12 (`N=900`) | US/EU Top-12 Control (`N=456`) | Fisher OR | Two-sided *p* |
|---|---:|---:|---:|---:|
| **Total Verified (`L1 + L2`)** | **37/900 (4.11%)** | 11/456 (2.41%) | **1.734** | **0.121346** |
| **`L1` (Severe / Multi-Row / Structural)** | **12/900 (1.33%)** | 0/456 (0.0%) | **inf** | **0.0111068** |
| **`L2` (Isolated Arithmetic / Single-Cell)** | 25/900 (2.78%) | 11/456 (2.41%) | 1.156 | 0.858307 |
| **CLEAN Denominator** | **863/900 (95.89%)** | **445/456 (97.59%)** | — | — |

### By Closed-Form Rule (Verified Paper-Level Counts)

| Rule | China Top-12 | US/EU Top-12 | Fisher OR | Two-sided *p* |
|---|---:|---:|---:|---:|
| `effect_outside_ci` | 14/900 (1.56%) | 7/456 (1.54%) | 1.014 | 1.0 |
| `regression_exp_beta` | 5/900 (0.56%) | 0/456 (0.00%) | inf | 0.17475 |
| `youden_mismatch` | 7/900 (0.78%) | 0/456 (0.00%) | inf | 0.10285 |
| `fraction_pct_mismatch` | 8/900 (0.89%) | 3/456 (0.66%) | 1.354 | 0.75957 |
| `tp_fp_tn_fn_rate_mismatch` | 1/900 (0.11%) | 1/456 (0.22%) | 0.506 | 1.0 |
| `arm_sum_mismatch` | 2/900 (0.22%) | 0/456 (0.00%) | inf | 0.553277 |
| `statcheck_p` | 1/900 (0.11%) | 0/456 (0.00%) | inf | 1.0 |

## 2. Clean Denominators by Institution

| Arm | Institution | Scanned | L1 | L2 | Verified | CLEAN | CLEAN % |
|---|---|---:|---:|---:|---:|---:|---:|
| China_Top_Clinical | `FAHSYSU` | 75 | 1 | 3 | 4 | 71 | 94.7% |
| China_Top_Clinical | `FAHZU` | 75 | 1 | 1 | 2 | 73 | 97.3% |
| China_Top_Clinical | `Huashan_Fudan` | 75 | 1 | 2 | 3 | 72 | 96.0% |
| China_Top_Clinical | `PKUFH` | 75 | 0 | 1 | 1 | 74 | 98.7% |
| China_Top_Clinical | `PKUTH` | 75 | 2 | 1 | 3 | 72 | 96.0% |
| China_Top_Clinical | `PUMCH` | 75 | 1 | 2 | 3 | 72 | 96.0% |
| China_Top_Clinical | `Ruijin_SJTU` | 75 | 1 | 3 | 4 | 71 | 94.7% |
| China_Top_Clinical | `Tongji_HUST` | 75 | 0 | 0 | 0 | 75 | 100.0% |
| China_Top_Clinical | `WCH_SCU` | 75 | 2 | 2 | 4 | 71 | 94.7% |
| China_Top_Clinical | `Xiangya_CSU` | 75 | 1 | 2 | 3 | 72 | 96.0% |
| China_Top_Clinical | `Xiehe_HUST` | 75 | 1 | 3 | 4 | 71 | 94.7% |
| China_Top_Clinical | `Zhongshan_Fudan` | 75 | 1 | 5 | 6 | 69 | 92.0% |
| USEU_Top12_Control | `APHP_Paris` | 38 | 0 | 1 | 1 | 37 | 97.4% |
| USEU_Top12_Control | `BWH_Harvard` | 38 | 0 | 0 | 0 | 38 | 100.0% |
| USEU_Top12_Control | `Charite_Berlin` | 38 | 0 | 0 | 0 | 38 | 100.0% |
| USEU_Top12_Control | `ClevelandClinic` | 38 | 0 | 1 | 1 | 37 | 97.4% |
| USEU_Top12_Control | `JohnsHopkins` | 38 | 0 | 1 | 1 | 37 | 97.4% |
| USEU_Top12_Control | `Karolinska_UH` | 38 | 0 | 0 | 0 | 38 | 100.0% |
| USEU_Top12_Control | `MGH_Harvard` | 38 | 0 | 1 | 1 | 37 | 97.4% |
| USEU_Top12_Control | `MayoClinic` | 38 | 0 | 0 | 0 | 38 | 100.0% |
| USEU_Top12_Control | `Oxford_OUH` | 38 | 0 | 2 | 2 | 36 | 94.7% |
| USEU_Top12_Control | `Penn_Med` | 38 | 0 | 2 | 2 | 36 | 94.7% |
| USEU_Top12_Control | `Stanford_Med` | 38 | 0 | 2 | 2 | 36 | 94.7% |
| USEU_Top12_Control | `UCSF` | 38 | 0 | 1 | 1 | 37 | 97.4% |

## 3. Top Verified China `L1` Cases (12 Papers)

| PMCID | PMID | Institution | Year | Journal | Rule | Verified Finding |
|---|---|---|---|---|---|---|
| PMC10526312 | 37760555 | Huashan_Fudan | 2023 | Cancers | `effect_outside_ci` | Table 4 OS row (Gamma-GT) reports HR=0.148 (95% CI 0.995-1.030) — strictly outside CI by 0.847 — alongside an impossible p-value of 1.030 (likely column-shift/structural corruption in published table). |
| PMC11395168 | 39240210 | PUMCH | 2024 | JMIR mHealth and uHealth | `effect_outside_ci` | Table 2 labels 'Difference of change between 2 groups' as OR (95% CI) and contains 5 separate estimates strictly outside their own 95% CIs (e.g., ODI 4wk: 1.33 [-9.86 to -2.25]; NPRS 4wk: 2.00 [-1.94 to 1.52]; Mental health 4wk: 8.25 [-19.94 to 3.01], p=0.01 despite CI crossing 0; Mental health 12wk: 4.20 [-17.53 to 1.06]). |
| PMC11036044 | 38655358 | Xiangya_CSU | 2024 | Heliyon | `fraction_pct_mismatch` | Table 1 Healthy control group (n=157) reports Male 52 (49%) and Female 102 (51%) — sum is 154 != 157 and percentages contradict counts (exact 52/157=33.1% and 102/157=65.0%, ~14-16 pp off). |
| PMC12031877 | 40087153 | PKUTH | 2025 | Annals of Hematology | `fraction_pct_mismatch` | Table 1 contains 17 mismatched count-percentage cells (e.g., Validation Refractory n=28: No 18 [82.60%] vs exact 64.29%, Yes 10 [17.40%] vs exact 35.71%; Training Refractory n=70: No 38 [70.40%] vs exact 54.29%). |
| PMC13217956 | 42067817 | WCH_SCU | 2026 | BMC Geriatrics | `fraction_pct_mismatch` | Table 1 exhibits systematic denominator mismatch across 24 explicit k/N (p%) cells (e.g., Smoking Status: 94/350 (21.2%) vs exact 26.86%; 56/345 (14.0%) vs 16.23%; 61/256 (19.2%) vs 23.83%; 211/951 (18.2%) vs 22.19%) because percentages were divided by total column N instead of the printed non-missing N. |
| PMC7991940 | 33786116 | Ruijin_SJTU | 2020 | Videosurgery and other Miniinvasive Techniques | `fraction_pct_mismatch` | Table I prints 3 explicit k/N (p%) contradictions in subgroup metastasis rates: Male 86/518 (22.1%) vs exact 16.60%; Yes 68/296 (17.2%) vs exact 22.97%; Mucosa 29/375 (8.73%) vs exact 7.73%. |
| PMC12651263 | 41294891 | Zhongshan_Fudan | 2025 | Diseases | `regression_exp_beta` | Two separate logistic regression tables violate exp(B)=OR: Table 2 reports B=-0.682 with OR=0.564 (expected exp(-0.682)=0.506, 10.3% off); Table 4 reports B=-0.150 with OR=0.561 (expected exp(-0.150)=0.861, 53.4% off). |
| PMC7547505 | 33036614 | FAHSYSU | 2020 | Lipids in Health and Disease | `regression_exp_beta;effect_outside_ci` | Table 2 contains both exp(beta)!=OR contradictions (HDL-C: beta=0.434, OR=1.716 vs exp=1.543; LDL-C: beta=0.986, OR=2.551 vs exp=2.680) AND an effect strictly outside its own 95% CI (TG/HDL-C: OR=1.40 [1.085-1.087], gap=0.313). |
| PMC12679024 | 41357624 | FAHZU | 2025 | World Journal of Gastrointestinal Surgery | `statcheck_p` | Main text reports preoperative Eckardt score Z = 0.643, P = 0.008; exact two-tailed p = 0.520 (one-tailed p = 0.260) — decision-flipping statcheck error (delta = 0.512; possibly missing leading digit '2' in Z=2.643). |
| PMC10190139 | 36411567 | WCH_SCU | 2023 | Current Neuropharmacology | `youden_mismatch` | Table 2 reports Youden Index = Sens + Spec (omitting '-1') across ALL 6 rows (e.g., 74.16% + 69.17% = 143.33% reported as Youden 1.43 instead of 0.433; 89.58% + 64.03% reported as 1.54 instead of 0.536). |
| PMC10281065 | 37317506 | Xiehe_HUST | 2023 | Medical Science Monitor : International Medical Journal of Experimental and Clinical Research | `youden_mismatch` | Table 3 miscomputes Youden Index as Sens - Spec (instead of Sens + Spec - 1) across ALL 13 biomarker rows (e.g., Age: Sens=0.857, Spec=0.438, Youden reported 0.419 vs exact 0.295; CAR: Sens=0.714, Spec=0.219, Youden reported 0.495 vs exact -0.067). |
| PMC9497473 | 36140476 | PKUTH | 2022 | Diagnostics | `youden_mismatch` | Table 4 omits '-1' in Youden Index (reporting Sens+Spec > 1.0) across all 3 rows (e.g., Homogeneous enhancement: Sens=0.840, Spec=0.826, Youden reported 1.666 vs exact 0.666; Air bronchial sign: 1.502 vs 0.502; Acute angle: 1.289 vs 0.289). |

## 4. Quarantined US/EU External Control Summary (`international_control_hits_m1.csv`)

- **0 `L1`**, **11 `L2`** (`445/456 = 97.59%` CLEAN), strictly quarantined in `international_control_hits_m1.csv` and NEVER merged into `verified_new_hits.csv`.

## 5. Anti-FP Governance & Audit Hygiene

- `doi_overlap == 0`, `pmcid_overlap == 0`, `pmid_overlap == 0` programmatically asserted against `live_unique_l1_papers_master.csv`.
- Live PubMed `esummary` checked all 191 v1 candidate PMIDs: `0` retracted, `4` erratum-linked (`PMC10547827`, `PMC11821896`, `PMC12344574`, `PMC13077216`) — strictly segregated from unretracted hits.
- All raw parser traps (nested `colspan` headers, row-percentages, missing-data footnotes, `1-Spec` swaps, `Youden Cutoff` vs `Youden Index`, citation brackets, `95% CI` split regex, paired PTSD/No-PTSD regression columns) were manually inspected and rejected.
