# Methodology Wave M34: Manual Tier-2 XML Adjudication of M33's 66 Auto-Flagged 10-Year L1 Hits (0.0% FP Locked)

## Executive Summary
- **Scope**: 100% row-by-row raw PMC JATS XML table & footnote adjudication of **ALL `66` unique auto-flagged L1 papers** from M33 (`45` Mainland China + `21` US/EU Control, 2017–2026).
- **Strict External Quarantine**: `verified_new_hits.csv` contains **CN Tier-2 confirmed L1/L2 ONLY**; `international_control_hits.csv` contains **US/EU Tier-2 confirmed L1/L2 ONLY**.
- **Adjudication Breakdown**:
  - **CN (`45` auto L1)**: **`19` `CONFIRMED_L1`** (`42.2%`) | **`21` `DOWNGRADED_L2`** (`46.7%`) | **`5` `REJECTED_FP`** (`11.1%`)
  - **US/EU (`21` auto L1)**: **`4` `CONFIRMED_L1`** (`19.0%`) | **`10` `DOWNGRADED_L2`** (`47.6%`) | **`7` `REJECTED_FP`** (`33.3%`)
- **10-Year Pooled L1 Rate (Auto → Locked 0.0% FP)**:
  - **Auto (M33)**: CN `45/1000` (`4.50%`) vs US/EU `21/500` (`4.20%`) → OR = `1.075`, Fisher *p* = `0.8939`
  - **Locked 0.0% FP (M34)**: **CN `19/1000` (`1.90%`, 95% CI `[1.22, 2.95]`) vs US/EU `4/500` (`0.80%`, 95% CI `[0.31, 2.04]`)** → **OR = `2.402`, Fisher *p* = `0.1210`**
- **Stream Breakdown of Locked 0.0% FP L1**:
  - **Clinical Regression (`reg`, 70%)**: CN **`15/700` (`2.14%`)** vs US/EU **`0/350` (`0.00%`)** (Fisher *p* = `0.0039`)
  - **Medical-AI (`ai`, 30%)**: CN **`4/300` (`1.33%`)** vs US/EU **`4/150` (`2.67%`)** (Fisher *p* = `0.4498`)
- **Auto-FP Asymmetry**: Automated M33 scanner produced **`7/21` (`33.3%`)** parser FPs in US/EU vs **`5/45` (`11.1%`)** in CN (Fisher *p* = `0.0418`), demonstrating why manual Tier-2 XML adjudication is mandatory for 0.0% FP benchmarks.

## Locked 0.0% FP 10-Year Annual Trajectory (2017–2026)

| Year | CN Auto L1 | CN Locked L1 [95% CI] | CN L2↓ / FP× | US/EU Auto L1 | US/EU Locked L1 [95% CI] | US/EU L2↓ / FP× |
|---:|---:|---:|---:|---:|---:|---:|
| **2017** | 7/100 (7.0%) | **2/100 (2.0%)** [0.55%, 7.00%] | 4 / 1 | 1/50 (2.0%) | **0/50 (0.0%)** [0.00%, 7.13%] | 1 / 0 |
| **2018** | 4/100 (4.0%) | **0/100 (0.0%)** [0.00%, 3.70%] | 3 / 1 | 3/50 (6.0%) | **1/50 (2.0%)** [0.35%, 10.50%] | 1 / 1 |
| **2019** | 5/100 (5.0%) | **3/100 (3.0%)** [1.03%, 8.45%] | 2 / 0 | 1/50 (2.0%) | **0/50 (0.0%)** [0.00%, 7.13%] | 0 / 1 |
| **2020** | 4/100 (4.0%) | **3/100 (3.0%)** [1.03%, 8.45%] | 1 / 0 | 1/50 (2.0%) | **0/50 (0.0%)** [0.00%, 7.13%] | 1 / 0 |
| **2021** | 7/100 (7.0%) | **3/100 (3.0%)** [1.03%, 8.45%] | 3 / 1 | 1/50 (2.0%) | **0/50 (0.0%)** [0.00%, 7.13%] | 0 / 1 |
| **2022** | 5/100 (5.0%) | **0/100 (0.0%)** [0.00%, 3.70%] | 4 / 1 | 3/50 (6.0%) | **0/50 (0.0%)** [0.00%, 7.13%] | 1 / 2 |
| **2023** | 5/100 (5.0%) | **4/100 (4.0%)** [1.57%, 9.84%] | 1 / 0 | 2/50 (4.0%) | **0/50 (0.0%)** [0.00%, 7.13%] | 1 / 1 |
| **2024** | 5/100 (5.0%) | **2/100 (2.0%)** [0.55%, 7.00%] | 3 / 0 | 1/50 (2.0%) | **0/50 (0.0%)** [0.00%, 7.13%] | 1 / 0 |
| **2025** | 1/100 (1.0%) | **1/100 (1.0%)** [0.18%, 5.45%] | 0 / 0 | 4/50 (8.0%) | **2/50 (4.0%)** [1.10%, 13.46%] | 2 / 0 |
| **2026** | 2/100 (2.0%) | **1/100 (1.0%)** [0.18%, 5.45%] | 0 / 1 | 4/50 (8.0%) | **1/50 (2.0%)** [0.35%, 10.50%] | 2 / 1 |

## Cochran-Armitage Trend Tests (2017–2026)

| Metric | Z-score | Two-sided *p* |
|---|---:|---:|
| `CN_auto_l1` | -1.726 | 0.08434 |
| `CN_locked_l1` | -0.282 | 0.77775 |
| `CN_adjudicated_l1_l2_from_66` | -1.629 | 0.10325 |
| `US_EU_auto_l1` | +1.514 | 0.13012 |
| `US_EU_locked_l1` | +1.398 | 0.16205 |
| `US_EU_adjudicated_l1_l2_from_66` | +1.793 | 0.07294 |

## Era Comparison (Locked 0.0% FP L1)

| Era | CN Auto L1 % | CN Locked L1 / N (%) [95% CI] | US/EU Auto L1 % | US/EU Locked L1 / N (%) [95% CI] |
|---|---:|---:|---:|---:|
| **Pre-COVID_2017_2019** | 5.33% | **5/300 (1.67%)** [0.71%, 3.84%] | 3.33% | **1/150 (0.67%)** [0.12%, 3.68%] |
| **COVID_2020_2022** | 5.33% | **6/300 (2.00%)** [0.92%, 4.29%] | 3.33% | **0/150 (0.00%)** [0.00%, 2.50%] |
| **Post-LLM_2023_2026** | 3.25% | **8/400 (2.00%)** [1.02%, 3.90%] | 5.50% | **3/200 (1.50%)** [0.51%, 4.32%] |

## Difference-in-Differences (Locked 0.0% FP L1: CN vs US/EU)
- **Post-LLM (2023–2026) vs Pre-COVID (2017–2019)**:
  - LPM DiD: CN `1.67% → 2.00%` (`+0.33 pp`) vs US/EU `0.67% → 1.50%` (`+0.83 pp`) → **DiD = `-0.50 pp` (SE `1.49`, *p* = `0.7370`)**
  - Logistic Interaction OR: **`0.531`** (95% CI `0.042–6.712`, *p* = `0.6245`)
- **Post-LLM (2023–2026) vs Pre-LLM (2017–2022)**:
  - LPM DiD: CN `1.83% → 2.00%` (`+0.17 pp`) vs US/EU `0.33% → 1.50%` (`+1.17 pp`) → **DiD = `-1.00 pp` (SE `1.28`, *p* = `0.4348`)**
  - Logistic Interaction OR: **`0.240`** (95% CI `0.021–2.780`, *p* = `0.2535`)
