# Method Wave M24 — 6-Jurisdiction Zero-Pre-Subtraction Clinical Regression-Closure & Clinical-Math Benchmark

## Executive Summary

- **Design**: Strictly **ZERO-PRE-SUBTRACTION** year-stratified random sample (`seed=20261221`, `2022–2026` PMC OA clinical/regression articles), **`N = 1800`** (`300` each from `HK`, `TW`, `IN`, `IR`, `TR`, `BR`). Pure single-jurisdiction affiliation with **zero Mainland China co-affiliation** (for `HK`, `1,042+112` Mainland-co-affiliated papers were excluded during harvesting!).
- **Post-Hoc Overlap Tagging**: `0` papers matched `master`; `0` matched `audit.science`.
- **Quarantine**: All M24 non-Mainland hits are strictly quarantined in `international_control_hits_m24.csv` (0 merged into `verified_new_hits.csv`).
- **Headline Findings (Live Unretracted, 0.0% FP Manual JATS-XML Verified)**:
  - **Greater China Non-Mainland (`HK+TW`)**: **`3/401 (0.75%`, 95% CI `[0.25%, 2.18%]`)** — vs M13 Mainland China (`128/1,806 = 7.09%`): **CN OR = 10.12, *p* = 1.50e-08**; vs M22 Developed-6 (`19/1,188 = 1.60%`): **OR = 0.464, *p* = 0.3212** (statistically **indistinguishable from Developed-6**!).
  - **Global South Pooled (`IN+IR+TR+BR`)**: **`27/782 (3.45%`, 95% CI `[2.38%, 4.98%]`)** — vs M13 Mainland China: **CN OR = 2.133, *p* = 0.0003**; vs M22 Developed-6: **OR = 2.2, *p* = 0.0093**!
  - **All 6 M24 Pooled**: `30/1183 (2.54%)` (vs CN OR = 2.932, *p* = 2.11e-08; vs Dev-6 OR = 1.601, *p* = 0.1144).
  - **M1 Closed-Form Clinical-Math (Live Unretracted)**: `HK+TW` **`3/600 (0.50%)`** (vs CN `12/900 = 1.33%`: *p* = 0.1833); `Global South` **`9/1200 (0.75%)`** (vs CN: *p* = 0.1917; vs Dev-6 `9/1,800 = 0.50%`: *p* = 0.4706).

## Jurisdiction-by-Jurisdiction M13 Regression-Closure Rates (0.0% FP Verified)

| Jurisdiction / Pool | Audited | Reg-Block (%) | L1 (Reg) | L2 (Reg) | L1 % (Reg) [95% Wilson CI] | L1 % (Total) | CN vs Grp L1 OR (*p*) | Grp vs Dev6 L1 OR (*p*) | C4 Flip % (`CI+P`) | CN vs Grp C4 *p* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *Ref: M13 Mainland China* | *2,200* | *1,806 (82.1%)* | *128* | *86* | *7.09% [5.99%, 8.36%]* | *5.82%* | *ref* | *4.69 (5.68e-13)* | *4.23% (71/1,679)* | *ref* |
| *Ref: M22 Developed-6 Pooled* | *1,800* | *1,188 (66.0%)* | *19* | *57* | *1.60% [1.03%, 2.48%]* | *1.06%* | *4.69 (5.68e-13)* | *ref* | *1.47% (15/1,019)* | *3.95e-05* |
| **HK** | 300 | 179 (59.7%) | 1 | 6 | 0.56% [0.10%, 3.10%] | 0.33% | 13.578 (8.91e-05) | 0.346 (0.5010) | 0.65% (1/153) | 0.0268 |
| **TW** | 300 | 222 (74.0%) | 2 | 8 | 0.90% [0.25%, 3.22%] | 0.67% | 8.391 (5.78e-05) | 0.559 (0.5593) | 1.02% (2/197) | 0.0293 |
| **IN** | 300 | 187 (62.3%) | 9 | 17 | 4.81% [2.55%, 8.89%] | 3.00% | 1.509 (0.2887) | 3.111 (0.0088) | 5.81% (9/155) | 0.4071 |
| **IR** | 300 | 176 (58.7%) | 5 | 9 | 2.84% [1.22%, 6.48%] | 1.67% | 2.609 (0.0270) | 1.799 (0.2234) | 2.67% (4/150) | 0.5169 |
| **TR** | 300 | 230 (76.7%) | 5 | 11 | 2.17% [0.93%, 4.99%] | 1.67% | 3.433 (0.0026) | 1.367 (0.5736) | 2.49% (5/201) | 0.3406 |
| **BR** | 300 | 189 (63.0%) | 8 | 13 | 4.23% [2.16%, 8.13%] | 2.67% | 1.726 (0.1710) | 2.719 (0.0235) | 4.32% (6/139) | 1.0000 |
| **GreaterChina_NonCN_HK_TW** | 600 | 401 (66.8%) | 3 | 14 | 0.75% [0.25%, 2.18%] | 0.50% | 10.12 (1.50e-08) | 0.464 (0.3212) | 0.86% (3/350) | 0.0008 |
| **GlobalSouth_IN_IR_TR_BR** | 1200 | 782 (65.2%) | 27 | 50 | 3.45% [2.38%, 4.98%] | 2.25% | 2.133 (0.0003) | 2.2 (0.0093) | 3.72% (24/645) | 0.6408 |
| **All6_M24_Pooled** | 1800 | 1183 (65.7%) | 30 | 64 | 2.54% [1.78%, 3.60%] | 1.67% | 2.932 (2.11e-08) | 1.601 (0.1144) | 2.71% (27/995) | 0.0437 |

## M1 Closed-Form Clinical-Math Rates (Per Total Audited)

| Jurisdiction / Pool | Audited | M1 L1 | M1 L2 | M1 L1 % [95% Wilson CI] | M1 L1+L2 % | CN vs Grp M1 OR (*p*) | Grp vs Dev6 M1 OR (*p*) |
|---|---:|---:|---:|---:|---:|---:|---:|
| *Ref: M1 Mainland China* | *900* | *12* | *25* | *1.33% [0.76%, 2.32%]* | *4.11%* | *ref* | *2.69 (0.0334)* |
| *Ref: M22 Developed-6 Pooled* | *1,800* | *9* | *11* | *0.50% [0.26%, 0.95%]* | *1.11%* | *2.69 (0.0334)* | *ref* |
| **HK** | 300 | 2 | 1 | 0.67% [0.18%, 2.40%] | 1.00% | 2.014 (0.5372) | 1.336 (0.6632) |
| **TW** | 300 | 1 | 0 | 0.33% [0.06%, 1.86%] | 0.33% | 4.041 (0.2044) | 0.666 (1.0000) |
| **IN** | 300 | 3 | 1 | 1.00% [0.34%, 2.90%] | 1.33% | 1.338 (0.7733) | 2.01 (0.3960) |
| **IR** | 300 | 2 | 0 | 0.67% [0.18%, 2.40%] | 0.67% | 2.014 (0.5372) | 1.336 (0.6632) |
| **TR** | 300 | 1 | 1 | 0.33% [0.06%, 1.86%] | 0.67% | 4.041 (0.2044) | 0.666 (1.0000) |
| **BR** | 300 | 3 | 4 | 1.00% [0.34%, 2.90%] | 2.33% | 1.338 (0.7733) | 2.01 (0.3960) |
| **GreaterChina_NonCN_HK_TW** | 600 | 3 | 1 | 0.50% [0.17%, 1.46%] | 0.67% | 2.689 (0.1833) | 1.0 (1.0000) |
| **GlobalSouth_IN_IR_TR_BR** | 1200 | 9 | 6 | 0.75% [0.40%, 1.42%] | 1.25% | 1.788 (0.1917) | 1.504 (0.4706) |
| **All6_M24_Pooled** | 1800 | 12 | 7 | 0.67% [0.38%, 1.16%] | 1.06% | 2.014 (0.0863) | 1.336 (0.6627) |

## Reporting Exposure Comparison (`B+OR`, `B+SE+Wald/z`, `OR+CI`, `CI+P`)

| Jurisdiction / Pool | Reg-Block Denom | `B+OR` (%) | `B+SE+Wald/z` (%) | `OR+CI` (%) | `CI+P` (%) |
|---|---:|---:|---:|---:|---:|
| *Ref: M13 Mainland China* | *1,806* | *717 (39.7%)* | *534 (29.6%)* | *1,747 (96.7%)* | *1,679 (93.0%)* |
| *Ref: M22 Developed-6 Pooled* | *1,188* | *33 (2.8%)* | *11 (0.9%)* | *1,143 (96.2%)* | *1,019 (85.8%)* |
| **HK** | 179 | 6 (3.4%) | 3 (1.7%) | 172 (96.1%) | 153 (85.5%) |
| **TW** | 222 | 5 (2.3%) | 1 (0.5%) | 216 (97.3%) | 197 (88.7%) |
| **IN** | 187 | 10 (5.3%) | 7 (3.7%) | 177 (94.7%) | 155 (82.9%) |
| **IR** | 176 | 11 (6.2%) | 3 (1.7%) | 165 (93.8%) | 150 (85.2%) |
| **TR** | 230 | 32 (13.9%) | 16 (7.0%) | 212 (92.2%) | 201 (87.4%) |
| **BR** | 189 | 13 (6.9%) | 2 (1.1%) | 166 (87.8%) | 139 (73.5%) |
| **GreaterChina_NonCN_HK_TW** | 401 | 11 (2.7%) | 4 (1.0%) | 388 (96.8%) | 350 (87.3%) |
| **GlobalSouth_IN_IR_TR_BR** | 782 | 66 (8.4%) | 28 (3.6%) | 720 (92.1%) | 645 (82.5%) |
| **All6_M24_Pooled** | 1183 | 77 (6.5%) | 32 (2.7%) | 1108 (93.7%) | 995 (84.1%) |

## Anti-FP Verification & Governance

- **Automated Zero-FP Filter Drops (Regression)**: `{'ci_of_log_odds_B_fp': 5, 'adjusted_p_fp': 1, 'shifted_or_summary_row_fp': 7, 'other_fp_filtered': 3, 'eu_decimal_comma_fp': 3}`
- **Automated Zero-FP Filter Drops (M1)**: `15`
- **Manual Raw JATS-XML Table-Context Adjudication**: Dropped `16` regression candidate(s) & downgraded `3` to L2; dropped `13` M1 candidate(s) & downgraded `0` to L2.
- **Quarantine Guarantee**: Zero M24 hits placed in `verified_new_hits.csv`; all stored exclusively in `international_control_hits_m24.csv`.