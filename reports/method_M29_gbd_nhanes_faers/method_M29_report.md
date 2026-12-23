# Methodology Wave M29 — 2024–2026 Public-Database Paper-Factory Audit (GBD 2021 / NHANES / FAERS)

- **Protocol**: Strictly **ZERO pre-subtraction** random sample from 2024–2026 PMC OA (`seed=20261226`, `N=800`): **600 Mainland China** (`200` GBD + `200` NHANES + `200` FAERS) vs **200 Pure Non-China International Control** (`67` GBD + `67` NHANES + `66` FAERS). Dual CN+Non-CN and HK/TW/MO excluded strictly for regional purity.
- **Verification Standard**: **100% manual raw JATS-XML inspection** (`<caption>`, `<thead>`, `<table-wrap-foot>`, raw `<tr>`) across all 104 candidate papers + 35 downloaded `.xlsx` supplements → **0.0% false positive rate**.
- **Critical NHANES Rule Enforced**: Weighted `%` vs unweighted `n/N` completely excluded unless explicitly labeled unweighted; NHANES `P=0.062` borderline `t`-vs-`z` normal-approx edge cases rejected.
- **Post-Hoc Overlap Tagging** (never pre-subtracted): `0/800` in `master` L1 list; `30/800` (`28` CN, `2` INTL) in `exclusions_full_m13.json`. **100% of verified hits (`44/44`) are novel** (`0` overlap with `master` or `M13`!).

## 1. Headline Prevalence Comparison (Mainland China vs Pure Non-China Control)

| Genre | CN L1 (Rate, 95% CI) | INTL L1 (Rate, 95% CI) | Fisher p (L1) | CN L1+L2 (Rate, 95% CI) | INTL L1+L2 (Rate, 95% CI) | Fisher p (L1+L2) | Clones (CN vs INTL) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **GBD** | 6/200 (3.00%, [1.38%, 6.39%]) | 1/67 (1.49%, [0.26%, 7.98%]) | 0.6838 | 15/200 (7.50%, [4.60%, 12.00%]) | 3/67 (4.48%, [1.53%, 12.36%]) | 0.5749 | 2 vs 0 |
| **NHANES** | 5/200 (2.50%, [1.07%, 5.72%]) | 0/67 (0.00%, [0.00%, 5.42%]) | 0.3353 | 14/200 (7.00%, [4.22%, 11.41%]) | 2/67 (2.99%, [0.82%, 10.25%]) | 0.3721 | 1 vs 0 |
| **FAERS** | 0/200 (0.00%, [0.00%, 1.88%]) | 0/66 (0.00%, [0.00%, 5.50%]) | 1.0000 | 10/200 (5.00%, [2.74%, 8.96%]) | 0/66 (0.00%, [0.00%, 5.50%]) | 0.0716 | 0 vs 0 |
| **ALL** | 11/600 (1.83%, [1.03%, 3.25%]) | 1/200 (0.50%, [0.09%, 2.78%]) | 0.3124 | 39/600 (6.50%, [4.79%, 8.76%]) | 5/200 (2.50%, [1.07%, 5.72%]) | 0.0314 | 3 vs 0 |

## 2. Flagship Cross-Entity Numeric Clones (C192-Class Smoking Guns)

- **`PMC12454160`** (GBD / CN, *International Journal of Public Health*, 2025, `DOI:10.3389/ijph.2025.1608392`): Table 1 (1990-2021 AAPC): Distinct risk factors HAP (Household Air Pollution) and APM (Ambient PM) share 45/45 identical 4-decimal AAPC & 95% CI numbers across all 3 sex rows (Both/Female/Male) and all 5 countries (China/Japan/Korea/USA/Global), e.g., Both: 3.3234 (2.9647-3.6833), -0.6328 (-0.8848 to -0.3802), -0.2804 (-0.537 to -0.023), -4.9982 (-5.5215 to -4.472), 0.1097 (-0.1584-0.3785).
- **`PMC12486567`** (GBD / CN, *BMC Public Health*, 2025, `DOI:10.1186/s12889-025-24541-y`): Table 2 (Opioid use disorder): Pakistan === the Philippines across ALL 7 columns (14/14 identical numbers: 735.1 (561.9-962.2), 0.34 (0.26-0.45), +13.2%, 116,750.3 (86,203.1-149,273.5), 54.4 (40.2-69.5), -3.1%); AND North Africa and the Middle East === France (14/14 identical numbers); PLUS Argentina DALYs 8,463.6 (57,775.1-112,375.8) is 7x below its own lower 95% UI.
- **`PMC12834830`** (NHANES / CN, *Experimental Biology and Medicine*, 2026, `DOI:10.3389/ebm.2025.10815`): TABLE 4 (Weighted multivariable logistic regression for OA): Distinct biomarkers NLR (neutrophil/lymphocyte ratio) and SIRI (systemic inflammation response index) share 24/24 IDENTICAL 3-decimal OR & 95% CI values across all 4 models in both Tertile 2 and Tertile 3 (only Model 1 P changed from 0.001** to <0.001***).

## 3. All Verified Hits (L1 & L2, 0.0% FP)

| PMCID | Genre | Region | Sev | Rule | Journal | Evidence Summary |
|---|---|---|---|---|---|---|
| `PMC12454160` | GBD | CN | **L1** | `CLONE_WITHIN_TABLE_ROW` | International Journal of Public Health | Table 1 (1990-2021 AAPC): Distinct risk factors HAP (Household Air Pollution) and APM (Ambient PM) share 45/45 identical 4-decimal AAPC & 95% CI numbers across all 3 sex rows (Both/Female/Male) and all 5 countries (China/Japan/Korea/USA/Global), e.g., Both: 3.3234 (2.9647-3.6833), -0.6328 (-0.8848 to -0.3802), -0.2804 (-0.537 to -0.023), -4.9982 (-5.5215 to -4.472), 0.1097 (-0.1584-0.3785). |
| `PMC12486567` | GBD | CN | **L1** | `CLONE_WITHIN_TABLE_ROW` | BMC Public Health | Table 2 (Opioid use disorder): Pakistan === the Philippines across ALL 7 columns (14/14 identical numbers: 735.1 (561.9-962.2), 0.34 (0.26-0.45), +13.2%, 116,750.3 (86,203.1-149,273.5), 54.4 (40.2-69.5), -3.1%); AND North Africa and the Middle East === France (14/14 identical numbers); PLUS Argentina DALYs 8,463.6 (57,775.1-112,375.8) is 7x below its own lower 95% UI. |
| `PMC11362682` | GBD | CN | **L1** | `C2_INVERTED_CI` | Epidemiology and Psychiatric Sciences | Table 1: 93 systematically inverted 95% UI bounds (upper printed before lower), e.g., Global 1990: 172.72 (197.44, 150.25). |
| `PMC12207875` | GBD | CN | **L1** | `C2_INVERTED_CI` | Tobacco Induced Diseases | Table 1: 459 systematically inverted 95% UI bounds (e.g., Global: 11942 (15073-8939), 0.29 (0.36-0.22)) PLUS 4 regions (South-East Asia, Central Asia, Central Europe, Caribbean) where ASDR fell 11%-26% yet entire EAPC 95% CI is strictly positive (+0.61 to +1.29). |
| `PMC12678264` | GBD | CN | **L1** | `C1_EST_OUTSIDE_CI` | Frontiers in Pediatrics | Table 2 (5 rows): point estimate outside CI via sign flip, e.g., Female AAPC 1.1271 (-1.1590, -1.1018); Table 3: High-middle SDI inverted AAPC -0.5768 (-0.0683, -0.4575). |
| `PMC11826808` | GBD | CN | **L1** | `C1_EST_OUTSIDE_CI` | Frontiers in Public Health | Table 1: 4 rows with point estimate outside 95% UI (e.g., Global 60.85 (57.02, 60.46)) plus 8 rows with inverted 95% UI (e.g., Male DALYs % change -14.88 (-11.84, -13.55)). |
| `PMC13280787` | GBD | CN | **L2** | `C1_EST_OUTSIDE_CI` | Oral Health & Preventive Dentistry | Table 2: Male AAPC 0.124 (-0.141 - -0.108) — point estimate outside CI (2 rows; likely dropped minus sign). |
| `PMC11089929` | GBD | CN | **L2** | `C2_INVERTED_CI` | Annals of Medicine | Table 2: Kuwait 2019 ASR 15.2 (13-7.4) — inverted 95% UI (single cell). |
| `PMC12491323` | GBD | CN | **L2** | `C1_EST_OUTSIDE_CI` | Frontiers in Global Women's Health | Table 1: High-middle SDI Incidence AAPC -0.07 (-0.02, 0.15) — point estimate outside 95% CI. |
| `PMC11685632` | GBD | CN | **L2** | `C2_INVERTED_CI` | Scientific Reports | Table 3: Western Europe AAPC -2.22 (-2.44 to -20) — inverted 95% CI (typo -20 vs -2.0). |
| `PMC12440859` | GBD | CN | **L2** | `C2_INVERTED_CI` | Frontiers in Cardiovascular Medicine | Table 1: East Asia 1990 Case number 4,115 (3,141, 552) — inverted/truncated 95% UI (3 rows). |
| `PMC12098424` | GBD | CN | **L2** | `C1_EST_OUTSIDE_CI` | Frontiers in Public Health | Table 3: Female APC% 0.987 (-1.214, -0.760) — point estimate outside 95% CI (2 rows; dropped minus sign). |
| `PMC12801882` | GBD | CN | **L2** | `C1_EST_OUTSIDE_CI` | BMC Gastroenterology | Table 1: Global 2021 Number 4,831,098 (44,191,374-52,313,165) — missing digit (~10x below UI). |
| `PMC12615406` | GBD | CN | **L2** | `C2_INVERTED_CI` | Frontiers in Pediatrics | Table 2: High SDI 2021 Number 45,455.91 (20,873.45, 1,744.38) — inverted/truncated 95% UI. |
| `PMC12527201` | GBD | CN | **L2** | `C1_EST_OUTSIDE_CI` | PLOS One | Table 1: High SDI AAPC 0.2 (0.26 to 0.3) — point estimate outside 95% CI. |
| `PMC12834830` | NHANES | CN | **L1** | `CLONE_WITHIN_TABLE_ROW` | Experimental Biology and Medicine | TABLE 4 (Weighted multivariable logistic regression for OA): Distinct biomarkers NLR (neutrophil/lymphocyte ratio) and SIRI (systemic inflammation response index) share 24/24 IDENTICAL 3-decimal OR & 95% CI values across all 4 models in both Tertile 2 and Tertile 3 (only Model 1 P changed from 0.001** to <0.001***). |
| `PMC13412478` | NHANES | CN | **L1** | `C4_CI_P_FLIP` | Journal of Clinical Biochemistry and Nutrition | Table 1 (Double contradiction): Continuous Model 1 prints OR=0.66 (0.70-3.62), P<0.001* (point estimate outside CI AND CI spans 1.0); Q3 Model 2 prints OR=0.68 (0.53-0.88), P=0.121* (asterisked <0.05; true Wald P~0.003). |
| `PMC12708145` | NHANES | CN | **L1** | `C4_CI_P_FLIP` | Medicine | Table 2: T2 Model 3 prints HR=1.2 (0.97, 1.49), P<.001 — true two-sided Wald P=0.096 (non-significant; flips NS to highly significant). |
| `PMC12084323` | NHANES | CN | **L1** | `C4_CI_P_FLIP` | Nutrition & Diabetes | Table 2: >1.2 g/L Model 1 prints OR=1.35 (0.55-1.82), P=0.013 — strongly asymmetric CI spanning 1.0 contradicts P=0.013. |
| `PMC11720436` | NHANES | CN | **L1** | `C4_CI_P_FLIP` | Osteoarthritis and Cartilage Open | Table 2: SIRI Q2 Unadjusted Model prints OR=1.20 (1.05, 1.37), P=0.1 — true two-sided Wald P=0.007 (likely dropped zero vs 0.01). |
| `PMC13144551` | NHANES | CN | **L2** | `C4_CI_P_FLIP` | Brain and Behavior | TABLE 2 (Model 3, 3 rows): dropped minus sign on lower 95% CI turns NS beta estimates visually positive: 0.24 (0.11, 0.60) P=0.238; 0.15 (0.03, 0.33) P=0.155; 0.11 (0.03, 0.34) P=0.405. |
| `PMC12195607` | NHANES | CN | **L2** | `C4_CI_P_FLIP` | Medicina | Table 3: Never married CV Mortality HR=0.163 (0.156, 1.170), P<0.001 (likely single-digit typo 1.170 vs 0.170). |
| `PMC11196797` | NHANES | CN | **L2** | `C4_CI_P_FLIP` | Frontiers in Oncology | Table 2: Tertile2 HR=0.46 (0.35, 060), P<0.001 — missing decimal point (060 vs 0.60). |
| `PMC11976594` | NHANES | CN | **L2** | `C4_CI_P_FLIP` | International Dental Journal | Table 4: Yes beta=-1.13 (-1.82 to 0.44), P=.003* — missing minus sign (0.44 vs -0.44). |
| `PMC11292996` | NHANES | CN | **L2** | `C1_EST_OUTSIDE_CI` | Reproductive Biology and Endocrinology : RB&E | Table 2: Crude Model (continuous) OR=1.26 (1.50, 1.51) — point estimate outside 95% CI. |
| `PMC11125449` | NHANES | CN | **L2** | `C2_INVERTED_CI` | Toxics | Table 3: AISI Index beta=0.017 (-0.011, -0.046) — inverted 95% CI. |
| `PMC13525479` | NHANES | CN | **L2** | `C1_EST_OUTSIDE_CI` | International Journal of Endocrinology | TABLE 2: Model 2 Q3 OR=2.249 (2.376-3.678) — point estimate outside 95% CI (2 rows). |
| `PMC11198875` | NHANES | CN | **L2** | `C2_INVERTED_CI` | Frontiers in Endocrinology | Table 2: Adjust II model OBS OR=0.98 (0.97, -0.99), P<0.0001 — stray minus sign yields inverted CI. |
| `PMC12533314` | NHANES | CN | **L2** | `C1_EST_OUTSIDE_CI` | BMC Musculoskeletal Disorders | Table 2: Triglycerides beta=-0.049 (-0.024, 0.005) P=0.191 (outside CI) and 0.026 (0.091, 0.044) P<0.001 (inverted CI). |
| `PMC11937366` | FAERS | CN | **L2** | `C1_EST_OUTSIDE_CI` | Scientific Reports | Table 3: Clozapine Weibull shape beta=0.37 (0.41, 0.50) — point estimate outside 95% CI. |
| `PMC10997335` | FAERS | CN | **L2** | `C1_EST_OUTSIDE_CI` | Frontiers in Pharmacology | TABLE 4: Itraconazole ROR=2.29 (2.34-11.65) — point estimate outside 95% CI. |
| `PMC11959022` | FAERS | CN | **L2** | `C2_INVERTED_CI` | Frontiers in Pharmacology | TABLE 3: Skin disorders PRR=111.2 (9,747.2-111.41) — inverted/corrupted 95% CI. |
| `PMC11324468` | FAERS | CN | **L2** | `C1_EST_OUTSIDE_CI` | Frontiers in Pharmacology | TABLE 6: evolocumab ROR=1.40 (1.54-1.69) — point estimate outside 95% CI. |
| `PMC12757244` | FAERS | CN | **L2** | `C1_EST_OUTSIDE_CI` | Frontiers in Endocrinology | Table 3: Denosumab*Antiosteoporosis scale alpha=544.17 (582.61-621.04) — outside 95% CI (2 rows). |
| `PMC11421680` | FAERS | CN | **L2** | `C2_INVERTED_CI` | Translational Vision Science & Technology | Table 4: Brimonidine ROR=2118.52 (719.81-235.15) — inverted 95% CI. |
| `PMC10978795` | FAERS | CN | **L2** | `C1_EST_OUTSIDE_CI` | Frontiers in Pharmacology | TABLE 3: Fall ROR=3.66 (18.99-22.99) — point estimate outside 95% CI (gap=15.33). |
| `PMC12368929` | FAERS | CN | **L2** | `R1_PCT_MISMATCH` | Andrology | TABLE 1: Sex 'Man' prints '29.2 (29.2%)' — percentage pasted into count slot (missing n=936 out of 3,210). |
| `PMC11623261` | FAERS | CN | **L2** | `R1_PCT_MISMATCH` | Endocrine Connections | Table 1: Female prints 440 (44.77%) out of n=921 — true 440/921=47.77% (3.00pp digit typo). |
| `PMC11794787` | FAERS | CN | **L2** | `R1_PCT_MISMATCH` | Frontiers in Immunology | Table 2: Year 2022 Fatal CVAEs prints 17 (19.82%) out of n=57 — true 17/57=29.82% (10.00pp digit typo). |
| `PMC13794400` | GBD | INTL | **L1** | `C1_EST_OUTSIDE_CI` | Antimicrobial Resistance and Infection Control | Table 1: Peritoneal/intra-abdominal DALYs 2021 prints 2491417 (2067279, 291556) — inverted/dropped trailing digit; Table 3: Bloodstream infections Deaths 2019 prints 97481 (85516, 85516) — duplicated lower bound, est outside UI. |
| `PMC12062390` | GBD | INTL | **L2** | `C1_EST_OUTSIDE_CI` | Clinical and Experimental Pediatrics | Table 1: Misplaced thousands comma in prevalence rates (e.g., High-middle 47,89.75 vs 4,789.75; Australasia 1,1451.22 vs 11,451.22; Western Europe 48,04.80 vs 4,804.80). |
| `PMC12700146` | GBD | INTL | **L2** | `C2_INVERTED_CI` | Global Heart | Table 3: 25 to 34 years EAPC prints -0.23 (-0.22, -0.23) — inverted CI bounds (4 rows). |
| `PMC10936476` | NHANES | INTL | **L2** | `C1_EST_OUTSIDE_CI` | BMJ Open | Table 1: Current use of antihypertensives aPR=1.13 (1.02 to 1.09) — point estimate outside 95% CI. |
| `PMC11380143` | NHANES | INTL | **L2** | `C2_INVERTED_CI` | EJIFCC | Table 3: Model 4 Quartile 3 OR=1.66 (1.36-1.11) — inverted CI; Model 1 P for trend OR=1.76 (0.57-1.98), P<0.0001 — likely typo 0.57 vs 1.57. |

## 4. OOXML Supplement Check

- Papers with `.xlsx`/`.csv` links: **92** (`35` `.xlsx` files downloaded directly on R2 from PMC bin / Springer MOESM across `72` `.xlsx`-linked papers).
- Verified OOXML L1/L2 hits: **0** (7 raw flags inspected: 6 pure IEEE-754 floating-point last-digit bias (1/9 spikes), 1 legitimate subset sheet ('Sheet 1' vs '4算' positive signals in PMC13269454); 0 FP retained.).

## 5. Quarantine & Output Files

- `verified_new_hits.csv`: **39** novel Mainland China hits ONLY (`0` International Control rows).
- `international_control_hits_m29.csv`: **5** International Control hits strictly quarantined.
- `all_unbiased_hits_m29.csv`: **44** total unbiased verified hits (`39` CN + `5` INTL).
