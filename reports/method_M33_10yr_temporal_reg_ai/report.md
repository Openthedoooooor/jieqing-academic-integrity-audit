# Methodology Wave M33: 10-Year Longitudinal Evolution (2017–2026) of Clinical Regression & Medical-AI Integrity

## Executive Design & Quarantine
- **Sampling Frame (Zero Pre-Subtraction)**: `N = 1500` PMC OA JATS XML papers (`CN = 1000`, `100/yr × 10 yrs`; `US_EU = 500`, `50/yr × 10 yrs`), fixed **70% clinical regression / 30% medical-AI & diagnostic classification** per year and per region to prevent composition confounding.
- **Strict External Quarantine**: `verified_new_hits.csv` contains **Mainland China (`CN`) ONLY**; `international_control_hits.csv` contains **US/EU Control (`US_EU`) ONLY**.
- **10-Year Pooled L1 Rate**: **CN** `45/1000` = **4.50%** (95% CI `3.38–5.97%`) vs **US_EU** `21/500` = **4.20%** (95% CI `2.76–6.34%`) → **OR = 1.075, Fisher *p* = 8.939e-01**.
- **10-Year Pooled L1+L2 Rate**: **CN** `83/1000` (**8.30%**) vs **US_EU** `40/500` (**8.00%**) → **OR = 1.041, Fisher *p* = 9.205e-01**.

## 10-Year Annual Trajectory (2017–2026)

| Year | CN L1 / N | CN L1 % [95% Wilson CI] | CN L1+L2 % | US_EU L1 / N | US_EU L1 % [95% Wilson CI] | US_EU L1+L2 % | CN Reg L1 % (of block) | CN AI L1 % (of perf) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **2017** | 7/100 | **7.00%** [3.43%, 13.75%] | 14.00% | 1/50 | **2.00%** [0.35%, 10.50%] | 8.00% | 6/65 (9.23%) | 0/15 (0.00%) |
| **2018** | 4/100 | **4.00%** [1.57%, 9.84%] | 9.00% | 3/50 | **6.00%** [2.06%, 16.22%] | 8.00% | 2/61 (3.28%) | 1/18 (5.56%) |
| **2019** | 5/100 | **5.00%** [2.15%, 11.18%] | 8.00% | 1/50 | **2.00%** [0.35%, 10.50%] | 8.00% | 3/63 (4.76%) | 0/12 (0.00%) |
| **2020** | 4/100 | **4.00%** [1.57%, 9.84%] | 6.00% | 1/50 | **2.00%** [0.35%, 10.50%] | 2.00% | 2/60 (3.33%) | 2/14 (14.29%) |
| **2021** | 7/100 | **7.00%** [3.43%, 13.75%] | 10.00% | 1/50 | **2.00%** [0.35%, 10.50%] | 2.00% | 5/63 (7.94%) | 1/9 (11.11%) |
| **2022** | 5/100 | **5.00%** [2.15%, 11.18%] | 14.00% | 3/50 | **6.00%** [2.06%, 16.22%] | 6.00% | 4/63 (6.35%) | 0/10 (0.00%) |
| **2023** | 5/100 | **5.00%** [2.15%, 11.18%] | 9.00% | 2/50 | **4.00%** [1.10%, 13.46%] | 10.00% | 4/57 (7.02%) | 1/14 (7.14%) |
| **2024** | 5/100 | **5.00%** [2.15%, 11.18%] | 5.00% | 1/50 | **2.00%** [0.35%, 10.50%] | 8.00% | 2/64 (3.12%) | 1/13 (7.69%) |
| **2025** | 1/100 | **1.00%** [0.18%, 5.45%] | 5.00% | 4/50 | **8.00%** [3.15%, 18.84%] | 12.00% | 1/59 (1.69%) | 0/10 (0.00%) |
| **2026** | 2/100 | **2.00%** [0.55%, 7.00%] | 3.00% | 4/50 | **8.00%** [3.15%, 18.84%] | 16.00% | 1/75 (1.33%) | 0/19 (0.00%) |

## Cochran-Armitage Trend Tests (2017–2026)

| Metric | Z-score | Two-sided *p* |
|---|---:|---:|
| `CN_combined_any_l1` | -1.726 | 0.08434 |
| `CN_combined_any_l1_l2` | -2.574 | 0.01005 |
| `CN_reg_l1_of_block` | -1.772 | 0.07633 |
| `CN_ai_l1_of_perf` | -0.367 | 0.7139 |
| `US_EU_combined_any_l1` | +1.514 | 0.1301 |
| `US_EU_combined_any_l1_l2` | +1.837 | 0.06628 |
| `US_EU_reg_l1_of_block` | -0.005 | 0.9957 |
| `US_EU_ai_l1_of_perf` | +1.647 | 0.09953 |

## Era Comparison: Pre-COVID (2017–2019) vs COVID (2020–2022) vs Post-LLM (2023–2026)

| Era | CN L1 / N | CN L1 % [95% CI] | CN L1+L2 % | US_EU L1 / N | US_EU L1 % [95% CI] | US_EU L1+L2 % |
|---|---:|---:|---:|---:|---:|---:|
| **Pre-COVID_2017_2019** | 16/300 | **5.33%** [3.31%, 8.49%] | 10.33% | 5/150 | **3.33%** [1.43%, 7.57%] | 8.00% |
| **COVID_2020_2022** | 16/300 | **5.33%** [3.31%, 8.49%] | 10.00% | 5/150 | **3.33%** [1.43%, 7.57%] | 3.33% |
| **Post-LLM_2023_2026** | 13/400 | **3.25%** [1.91%, 5.48%] | 5.50% | 11/200 | **5.50%** [3.10%, 9.58%] | 11.50% |

## Difference-in-Differences (CN vs US_EU)
- **Post-LLM (2023–2026) vs Pre-COVID (2017–2019)**:
  - LPM DiD: CN `5.33% → 3.25%` (`-2.08 pp`) vs US_EU `3.33% → 5.50%` (`+2.17 pp`) → **DiD = `-4.25 pp` (SE `2.69`, *p* = `0.1136`)**
  - Logistic Interaction OR: **`0.353`** (95% CI `0.095–1.313`, *p* = `0.1203`)
- **Post-LLM (2023–2026) vs Pre-LLM (2017–2022)**:
  - LPM DiD: CN `5.33% → 3.25%` (`-2.08 pp`) vs US_EU `3.33% → 5.50%` (`+2.17 pp`) → **DiD = `-4.25 pp` (SE `2.30`, *p* = `0.06489`)**
  - Logistic Interaction OR: **`0.353`** (95% CI `0.118–1.056`, *p* = `0.06255`)

## Anti-FP Filter Summary
- Regression M13/M22 FP drops: `{'ci_of_log_odds_B_fp': 2, 'z_stat_in_or_slot_fp': 2, 'other_fp_filtered': 4, 'shifted_or_summary_row_fp': 2, 'eu_decimal_comma_fp': 2}`
- Clinical-Math M1 FP drops: `17`
