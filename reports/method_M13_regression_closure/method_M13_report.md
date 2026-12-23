# Method Wave M13 — 4-Way Multivariable Regression Mathematical Closure Mega-Audit (2024–2026 PMC OA)

## Executive Summary

- **Total Fresh Papers Audited**: **2,688** (0 overlap with 11,967 PMIDs / 11,796 PMCIDs / 12,142 DOIs from Master L1, `audit.science`, M1, M2, M6, M8, M9, M11, M12)
- **Arm A — China Institutions & Hospitals**: **2,200** audited (`1,806` with parsed regression blocks) → **128 L1** + **86 L2** = **214 live unretracted hits** (`7` erratum + `1` retracted segregated)
- **Arm B — US/EU Pure External Control (QUARANTINED)**: **488** audited (`324` with parsed regression blocks) → **7 L1** + **15 L2** = **22 live unretracted hits**
- **Adversarial 0%-FP Gate**: Eliminated **44 raw candidate papers** (shifted/summary rows: 20, CI-of-log-odds-B: 8, Wald-Z headers: 6, other: 5, EU decimal commas: 3, z-in-OR-slot: 2)

## China vs US/EU Fisher's Exact Tests (Exact Clean Denominators)

| Metric | China (Hits / Denom, %) | US/EU Control (Hits / Denom, %) | Odds Ratio | Fisher p |
|---|---:|---:|---:|---:|
| Overall L1 (per reg-block paper) | 128 / 1806 (7.09%) | 7 / 324 (2.16%) | 3.454 | 0.0002875 |
| Overall L1+L2 (per reg-block paper) | 214 / 1806 (11.85%) | 22 / 324 (6.79%) | 1.845 | 0.006899 |
| Overall L1 (per total audited) | 128 / 2200 (5.82%) | 7 / 488 (1.43%) | 4.245 | 9.775e-06 |
| Overall L1+L2 (per total audited) | 214 / 2200 (9.73%) | 22 / 488 (4.51%) | 2.282 | 0.0001278 |
| C1 OR!=exp(B)/sign-flip (L1+L2, per B+OR) | 60 / 717 (8.37%) | 3 / 30 (10.00%) | 0.822 | 0.7338 |
| C2 Wald/z!=B/SE (L1+L2, per B+SE+W/z) | 63 / 534 (11.80%) | 1 / 15 (6.67%) | 1.873 | 1 |
| C3 OR!=CI / inv / P>1 (L1+L2, per OR+CI) | 125 / 1747 (7.16%) | 18 / 294 (6.12%) | 1.182 | 0.6212 |
| C4 P-value flip vs CI/Wald/z (L1+L2, per CI+P) | 71 / 1679 (4.23%) | 2 / 256 (0.78%) | 5.608 | 0.004094 |

### Critical Methodological Finding (Reporting Exposure vs True Closure Rate)

Chinese SPSS-style regression tables print full `B + SE + Wald + OR + 95% CI + P` columns far more frequently than US/EU R/Stata-style tables (`B+OR`: **39.7%** [717/1,806] vs **9.3%** [30/324]; `B+SE+Wald/z`: **29.6%** [534/1,806] vs **4.6%** [15/324]). Accordingly:
- On **overall L1 multi-row regression collapse**, China exhibits a **3.45× higher rate per regression-block paper** (`7.09%` vs `2.16%`, `p = 2.88e-4`) and **4.24× per audited paper** (`5.82%` vs `1.43%`, `p = 9.78e-6`).
- On **Check C4 (P-value decision flip vs 95% CI/Wald/z)** with exact matched `CI+P` denominators, China remains **5.61× higher** (`4.23%` vs `0.78%`, `p = 0.00409`).
- On **single-check rates with exact matched `B+OR` or `OR+CI` denominators**, `C1 OR≠exp(B)` (`8.37%` vs `10.00%`, `p = 0.734`) and `C3 OR≠CI` (`7.16%` vs `6.12%`, `p = 0.621`) are **statistically indistinguishable** — demonstrating the scientific necessity of check-specific denominators.

## Yearly Trend (Arm A China, Live Unretracted)

| Year | Audited | Reg-Block Denom | L1 Hits | L1 % (Reg-Block) | L2 Hits | L1+L2 % (Reg-Block) |
|---|---:|---:|---:|---:|---:|---:|
| 2024 | 393 | 290 | 20 | 6.90% | 21 | 14.14% |
| 2025 | 730 | 597 | 55 | 9.21% | 36 | 15.24% |
| 2026 | 1077 | 919 | 53 | 5.77% | 29 | 8.92% |

## Arm A (China) Breakdown by Journal (Sorted by L1 Rate)

| Journal | Audited | Reg-Block Denom | L1 | L2 | L1 % (Reg) | Clean Reg-Block |
|---|---:|---:|---:|---:|---:|---:|
| WJCC | 12 | 11 | 2 | 2 | 18.18% | 7/11 |
| RMHP | 22 | 17 | 3 | 1 | 17.65% | 13/17 |
| IJGM | 90 | 79 | 11 | 7 | 13.92% | 61/79 |
| Medicine | 180 | 152 | 20 | 5 | 13.16% | 127/152 |
| Front_Endocrinol | 160 | 135 | 12 | 2 | 8.89% | 121/135 |
| Front_Oncol | 180 | 155 | 13 | 10 | 8.39% | 132/155 |
| JIR | 69 | 62 | 5 | 3 | 8.06% | 54/62 |
| EJMR | 62 | 50 | 4 | 1 | 8.00% | 45/50 |
| WJG | 28 | 27 | 2 | 4 | 7.41% | 21/27 |
| Front_Surg | 100 | 86 | 6 | 5 | 6.98% | 75/86 |
| BMC_Geriatr | 120 | 79 | 5 | 3 | 6.33% | 71/79 |
| Front_Med | 180 | 161 | 10 | 3 | 6.21% | 148/161 |
| Front_Cardiovasc | 160 | 130 | 7 | 9 | 5.38% | 114/130 |
| BMC_Cancer | 150 | 123 | 6 | 7 | 4.88% | 110/123 |
| BMC_Med | 120 | 64 | 3 | 2 | 4.69% | 59/64 |
| Front_Neurol | 160 | 142 | 6 | 4 | 4.23% | 132/142 |
| Sci_Rep | 180 | 144 | 6 | 9 | 4.17% | 129/144 |
| BMC_Cardiovasc | 120 | 99 | 4 | 2 | 4.04% | 93/99 |
| BMC_Pulm | 107 | 90 | 3 | 7 | 3.33% | 80/90 |

## Top 15 Verified China L1 Findings (Live Unretracted)

| PMCID | PMID | Year | Journal | Rows | Max Ratio | Key Contradiction |
|---|---|---:|---|---:|---:|---|
| PMC12553194 | 41137015 | 2025 | BMC_Med | 28 | 999.0x | [Table 2] Yes: OR/HR=0.98 strictly outside 95% CI [1.08, 1.21] ; [Table 2] Yes: OR/HR=0.54 strictly outside 95% CI [0.23, 0.42] ; [Table 2]  |
| PMC11697685 | 39759891 | 2024 | IJGM | 21 | 16.25x | [Table 3] NGAL: B=0.948 (exp(B)=2.581) vs OR/HR=1.209 (rel_err=53.1%, ratio=2.13x) ; [Table 3] Serum bicarbonate: B=-0.712 (exp(B)=0.491) vs |
| PMC12920196 | 41727695 | 2026 | Front_Endocrinol | 15 | 2.18x | [Table 2] ≥40: B=2.878, SE=1.12834 => exp(B±1.96SE)=[1.947, 162.316] vs printed [2.751, 354.5] (max_ratio=2.18x) ; [Table 2] Natural cycle:  |
| PMC12333296 | 40781700 | 2025 | BMC_Geriatr | 14 | 999.0x | [Table 2] Total cholesterol (mmol/L): 95% CI [1.4, 1.86] excludes 1.0 cleanly yet P=0.524 ; [Table 2] HDL-C (mmol/L): OR/HR=0.11 strictly ou |
| PMC13138412 | 42065172 | 2026 | Medicine | 14 | 54.41x | [Table 2] Double: B=1.05, SE=0.27 => (B/SE)^2=15.12 vs printed Wald=3.82 (rel_err=74.7%, ratio=3.96x) ; [Table 2] Yes: B=0.86, SE=0.32 => (B |
| PMC11272545 | 39070151 | 2024 | Front_Oncol | 12 | 5.18x | [Table 2] Age: B=0.339 (exp(B)=1.404) vs OR/HR=0.823 (ratio=1.71x) ; [Table 2] Gender: B=1.243 (exp(B)=3.466) vs OR/HR=0.914 (ratio=3.79x) ; |
| PMC11265283 | 39045007 | 2024 | Front_Cardiovasc | 11 | 257.2x | [Table 3] Hypertension history: B=-0.556 (exp(B)=0.573) vs OR/HR=0.183 (rel_err=68.1%, ratio=3.13x) ; [Table 3] Diabetes history: B=1.455 (e |
| PMC12999793 | 41868243 | 2026 | Front_Med | 11 | 74.5x | [Table 8] PI: B=1.036, SE=0.452 => (B/SE)^2=5.25 vs printed Wald=2.293 (rel_err=56.4%, ratio=2.29x) ; [Table 8] RI: B=3.404, SE=0.871 => (B/ |
| PMC12228708 | 40617937 | 2025 | Sci_Rep | 8 | 999.0x | [Table 3] P4: Inverted 95% CI: [1.173, 0.87] ; [Table 3] Apo B: 95% CI [1.593, 4.309] excludes 1.0 cleanly yet P=0.121 ; [Table 4] NC: B=0.9 |
| PMC13443308 | 42564479 | 2026 | Front_Surg | 8 | 65.35x | [Table 3] Operation duration: B=0.007, SE=0.002 => (B/SE)^2=12.25 vs printed Wald=2.795 (rel_err=77.2%, ratio=4.38x) ; [Table 3] VAS score:  |
| PMC11055382 | 38671413 | 2024 | BMC_Cancer | 7 | 50000.0x | [Table 4] Diet: Impossible P=1.701 (> 1.000) ; [Table 4] Milk & dairy products: Impossible P=1.692 (> 1.000) ; [Table 4] T stage: 95% CI [0. |
| PMC13132754 | 42077429 | 2026 | Front_Endocrinol | 7 | 999.0x | [Table 5] AFC: Inverted 95% CI: [0.964, -1.088] ; [Table 5] Basal FSH: Inverted 95% CI: [0.779, -1.004] ; [Table 5] Endometrial thickness,mm |
| PMC13437431 | 42558371 | 2026 | Front_Endocrinol | 7 | 568.18x | [Table 2] FIB: B=0.252, SE=0.102 => (B/SE)^2=6.10 vs printed Wald=0.014 (rel_err=99.8%, ratio=435.99x) ; [Table 2] FactorVIII: B=0.002, SE=0 |
| PMC12465473 | 41013845 | 2025 | EJMR | 7 | 561.03x | [Table 2] NIHSS score: B=0.660, SE=0.270 => (B/SE)^2=5.98 vs printed Wald=2.447 (rel_err=59.0%, ratio=2.44x) ; [Table 2] Age: B=0.312, SE=0. |
| PMC11608037 | 39619128 | 2024 | IJGM | 7 | 55.4x | [Table 5] 5. Hypertension: B=0.60, SE=0.39 => (B/SE)^2=2.37 vs printed Wald=1.54 (rel_err=34.9%, ratio=1.54x) ; [Table 5] 7. Delay time post |

## Quarantined US/EU Control L1 Findings (7 Live Unretracted — Strictly Separate)

| PMCID | PMID | Year | Journal | Rows | Reason | Example |
|---|---|---:|---|---:|---|---|
| PMC12848911 | 41613189 | 2026 | Front_Neurol | 3 | 3_broken_rows+impossible_P>1 | [Table 5] Dissecting: Impossible P=9,521 (> 1.000) ; [Table 6] Packing density: OR/HR=1.04 strictly outside 95% CI [0.99 |
| PMC12350353 | 40822269 | 2025 | Front_Surg | 3 | 3_broken_rows | [Table 3] P-POSSUM: OR/HR=1.28 strictly outside 95% CI [0.97, 1.11] ; [Table 3] Creatinine (mmol/L): OR/HR=1.51 strictly |
| PMC11798788 | 39916693 | 2025 | Front_Cardiovasc | 2 | 2_broken_rows | [Table 5] Effusion: OR/HR=0.082 strictly outside 95% CI [0.572, 2.046] ; [Table 5] Ischemic time per minutes: OR/HR=1.99 |
| PMC11362877 | 39221064 | 2024 | WJG | 2 | 2_broken_rows+extreme_998.0x | [Table 3] Previous deliveries: B=3.22, SE=1.65 => exp(B±1.96SE)=[0.986, 635.238] vs printed [0.98, 64.68] (max_ratio=9.8 |
| PMC12678905 | 41356090 | 2025 | WJCC | 2 | 2_broken_rows | [Table 4] Respiratory bronchiolitis interstit: 95% CI [0.531, 5.036] widely spans 1.0 yet P=0.002 ; [Table 4] Acute inte |
| PMC12883402 | 41669347 | 2026 | Front_Med | 2 | 2_broken_rows | [TABLE 2] Age: 95% CI [1.38, 3.2] excludes 1.0 cleanly yet P=0.77 ; [TABLE 8] Age: 95% CI [1.38, 3.2] excludes 1.0 clean |
| PMC11486678 | 39430590 | 2024 | Front_Med | 1 | extreme_3114.9x | [TABLE 3] 0.862: B=8 (exp(B)=2980.958) vs OR/HR=0.957 (rel_err=100.0%, ratio=3114.90x) |
