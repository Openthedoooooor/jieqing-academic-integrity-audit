# Method Wave M7: Unbiased Full-Denominator 4-Region Global Stratified Prevalence Benchmark (2018–2026)

- **Total Balanced Sample**: `N = 1800` pure-region biomedical OA research articles (`PMC`, equal strata across 4 regions × 3 eras)
- **Total Articles Inspected Before Filtering**: `4464` (excluding multi-country co-corresponding papers, HK/MO/TW-only, unknown region, retracted articles, reviews/non-research, `<1500` words, and prior master L1 overlaps)
- **Strict Quarantine**: China hits (`n=3`) → `verified_new_hits.csv` (`doi/pmid/pmcid_overlap == 0`); US/EU/RoW hits (`n=23`) → `international_control_hits_m7.csv`
- **Blinded 0% FP Gate**: `212` raw candidate flags verified **blind to country/region/era** (`155` rejected as FP/benign/explained)

## 1. Overall 4-Region Prevalence Table (95% Wilson CIs)

| Region | N | Clean (%) | Verified L1 (%) | Verified L2 (%) | Any L1+L2 (%) | 95% Wilson CI | Fisher p (vs CN) | OR (vs CN) |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| **China (Mainland)** | 450 | 447 (99.33%) | 2 (0.44%) | 1 (0.22%) | **3 (0.67%)** | [0.23%, 1.94%] | ref | 1.00 |
| **United States** | 450 | 442 (98.22%) | 4 (0.89%) | 4 (0.89%) | **8 (1.78%)** | [0.90%, 3.47%] | 0.2237 | 0.37 |
| **EU + UK/CH/NO** | 450 | 439 (97.56%) | 6 (1.33%) | 5 (1.11%) | **11 (2.44%)** | [1.37%, 4.32%] | 0.0555 | 0.27 |
| **Rest of World** | 450 | 446 (99.11%) | 3 (0.67%) | 1 (0.22%) | **4 (0.89%)** | [0.35%, 2.26%] | 1.0000 | 0.75 |

## 2. Region × Era Prevalence Breakdown (2018–2020, 2021–2023, 2024–2026)

| Region | Era | N | Clean (%) | L1 | L2 | Any L1+L2 (%) | 95% CI | CF | SC | ICLAC | Oligo |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| China (Mainland) | 2018-2020 | 150 | 150 (100.0%) | 0 | 0 | 0 (0.00%) | [0.00%, 2.50%] | 0 | 0 | 0 | 0 |
| China (Mainland) | 2021-2023 | 150 | 148 (98.7%) | 1 | 1 | 2 (1.33%) | [0.37%, 4.73%] | 1 | 1 | 0 | 0 |
| China (Mainland) | 2024-2026 | 150 | 149 (99.3%) | 1 | 0 | 1 (0.67%) | [0.12%, 3.68%] | 1 | 0 | 0 | 0 |
| United States | 2018-2020 | 150 | 148 (98.7%) | 2 | 0 | 2 (1.33%) | [0.37%, 4.73%] | 2 | 0 | 0 | 0 |
| United States | 2021-2023 | 150 | 147 (98.0%) | 1 | 2 | 3 (2.00%) | [0.68%, 5.71%] | 3 | 0 | 0 | 0 |
| United States | 2024-2026 | 150 | 147 (98.0%) | 1 | 2 | 3 (2.00%) | [0.68%, 5.71%] | 1 | 2 | 0 | 0 |
| EU + UK/CH/NO | 2018-2020 | 150 | 147 (98.0%) | 1 | 2 | 3 (2.00%) | [0.68%, 5.71%] | 2 | 1 | 0 | 0 |
| EU + UK/CH/NO | 2021-2023 | 150 | 148 (98.7%) | 1 | 1 | 2 (1.33%) | [0.37%, 4.73%] | 1 | 1 | 0 | 0 |
| EU + UK/CH/NO | 2024-2026 | 150 | 144 (96.0%) | 4 | 2 | 6 (4.00%) | [1.85%, 8.45%] | 5 | 1 | 0 | 0 |
| Rest of World | 2018-2020 | 150 | 148 (98.7%) | 1 | 1 | 2 (1.33%) | [0.37%, 4.73%] | 1 | 1 | 0 | 0 |
| Rest of World | 2021-2023 | 150 | 149 (99.3%) | 1 | 0 | 1 (0.67%) | [0.12%, 3.68%] | 1 | 0 | 0 | 0 |
| Rest of World | 2024-2026 | 150 | 149 (99.3%) | 1 | 0 | 1 (0.67%) | [0.12%, 3.68%] | 1 | 0 | 0 | 0 |

## 3. Modality Sub-Denominators & Coverage

| Region | Total N | Papers w/ Tables | Papers w/ Inline Stat Tests | Papers w/ Oligo Tables |
|---|---:|---:|---:|---:|
| China (Mainland) | 450 | 294 | 4 | 18 |
| United States | 450 | 334 | 29 | 2 |
| EU + UK/CH/NO | 450 | 328 | 30 | 2 |
| Rest of World | 450 | 375 | 17 | 4 |

## 4. Verification Rejection Audit (Blinded 0% FP Gate)

| Rejection Reason | Count |
|---|---:|
| rejected_missing_data_or_valid_pct_0fp | 103 |
| rejected_continuous_mean_or_median_row | 22 |
| rejected_mean_sd_or_limb_denom | 12 |
| rejected_zero_event_median_or_rounding_to_0 | 6 |
| rejected_borderline_rounding_or_typo | 3 |
| rejected_negative_ci_ordering_or_decimal_typo | 3 |
| rejected_english_word_or_substring_fp | 2 |
| rejected_regex_english_or_artifact | 2 |
| rejected_tstat_vs_beta_ci_header_mismatch | 2 |
