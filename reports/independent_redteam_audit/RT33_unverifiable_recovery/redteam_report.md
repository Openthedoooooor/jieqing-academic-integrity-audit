# RT-33 Red Team Report: Cross-Server (R2 + R1) Recovery & Audit of `UNVERIFIABLE_NO_RAW_ARTIFACT` Backlog

## Executive Summary
- **Input Backlog**: **65 unique DOIs** (0 duplicates) marked `UNVERIFIABLE_NO_RAW_ARTIFACT` across `RT-01` (2), `RT-02` (10), `RT-08` (30), `RT-13` (7), and `RT-26` (16: 8 ADV-10 + 8 ADV-16).
- **Raw OOXML Artifact Recovery**: **53/65 (81.5%)** recovered and directly parsed (**50 from R2**, **3 from R1**). Another **6** have cached JATS XML on R2, and only **6/65** are absent from both servers.
- **Unverifiable Backlog Reduction**: Dropped from **65 → 11** (**−83.1%**).
- **Live API Verification**: **65/65 Crossref HTTP 200** and **65/65 PubMed HTTP 200** (after sequential retry of 429s). **0 retractions**, **0 published Errata/EOCs** (only 4 benign PLOS `update-to:new_version` notices).

## Standardized Verdict Breakdown (65 Papers)
| Verdict | Count | % | Key Interpretation |
|---|---:|---:|---|
| `CONFIRMED_PRIORITY_L1` | **21** | 32.3% | Raw OOXML recovered; hardcoded non-formula exact dup/offset reproduced; FP-1..FP-12 clear; live APIs CLEAN; Mainland China affiliated. |
| `QUALIFIED_L1_ALT_POSSIBLE` | **24** | 36.9% | Raw OOXML recovered; either dup/offset triggered caution flag (FP-2 ctrl header, FP-1 high workbook formulas, FP-4 2-dp) OR zero exact dup/offset runs reproduced in automated sweep (needs exact cell-coordinate check). |
| `RETRACT_CLAIM_FP` | **7** | 10.8% | Raw OOXML recovered; heavy live Excel formulas (`<f>`) with ZERO hardcoded exact dup/offset runs reproduced (FP-1). |
| `NON_MAINLAND_LEAK` | **2** | 3.1% | Live PubMed senior/last author is non-Mainland China (Netherlands / US) — quarantined per FP-10. |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | **11** | 16.9% | No raw Excel/supplementary table cached on R1/R2; EuropePMC returned 503/500/timeout or `hasSuppl=N`. |

## Critical Discoveries

### 1. Root Cause of the False `UNVERIFIABLE` Backlog
- **RT-08 (30/30 recovered!)** ran exclusively on **R1** while **R2** held all 30 papers' cached `.xlsx/.xls/.zip` workbooks (including eLife, PLOS Biology, PNAS, EMBO J, Nature Communications, Science Advances, JCB, Redox Biology, mSystems).
- **RT-01 (2/2 recovered)** and **RT-02 (9/10 recovered)** missed workbooks cached in R2 directories (plus 1 JCI paper `10.1172/jci170753` cached on R1).
- **RT-26 (12/16 recovered)** marked ADV-10 and ADV-16 papers unverifiable due to publisher 403 stubs without cross-checking both servers' caches (**10 on R2 + 2 on R1**).

### 2. Non-Mainland China Leaks Caught (FP-10)
- **`10.15252/emmm.202215674`** (*EMBO Molecular Medicine*, RT-02): Live PubMed last author affiliation is *Oncode Institute / University Medical Center Utrecht, Netherlands*.
- **`10.2196/56580`** (*JMIR mHealth and uHealth*, RT-13): Live PubMed last author affiliation is *University of Chicago, Chicago, IL, United States*.

### 3. Live-Formula False Positives Caught (FP-1 — `RETRACT_CLAIM_FP`)
| DOI | Journal | Source | Unique XLSX | Total `<f>` Formulas | Dup / Offset |
|---|---|---|---:|---:|---|
| `10.1002/advs.202416401` | Advanced Science | RT01_excel_shard1 | 2 | **183** | 0 / 0 |
| `10.1038/s44321-025-00305-4` | EMBO Molecular Medicine | RT02_excel_shard2 | 50 | **8,720** | 0 / 0 |
| `10.1172/jci170753` | Journal of Clinical Investigation | RT02_excel_shard2 | 1 | **45** | 0 / 0 |
| `10.1038/s44318-026-00947-1` | The EMBO Journal | RT08_excel_shard8 | 31 | **714** | 0 / 0 |
| `10.1083/jcb.202108015` | The Journal of Cell Biology | RT08_excel_shard8 | 3 | **654** | 0 / 0 |
| `10.1111/pbi.14316` | Plant Biotechnology Journal | RT08_excel_shard8 | 1 | **920** | 0 / 0 |
| `10.1371/journal.pgen.1009607` | PLOS Genetics | RT26_ADV10 | 1 | **562** | 0 / 0 |

### 4. High-Confidence Recovered `CONFIRMED_PRIORITY_L1` Papers (21)
| DOI | Journal | Source | Server | Workbook `<f>` | Dup Runs | Offset Locks | Top Raw OOXML Evidence |
|---|---|---|---|---:|---:|---:|---|
| `10.1038/s41467-024-45208-z` | Nat Commun | RT02_excel_shard2 | R2 | 0 | 1 | 0 | `q!A:3-7` == `q!D:3-7` (len=5, 16dp) |
| `10.1016/j.redox.2025.103887` | Redox Biology | RT08_excel_shard8 | R2 | 17 | 1 | 6 | `7E-7H!K:3-7` == `7E-7H!O:3-7` (len=5, 17dp) |
| `10.1038/s41467-026-79622-2` | Nature Communications | RT08_excel_shard8 | R2 | 0 | 3 | 0 | `Fig.2C!C:4-348` == `Fig.2D!C:4-348` (len=345, 17dp) |
| `10.1073/pnas.2319335121` | PNAS | RT08_excel_shard8 | R2 | 0 | 1 | 0 | `Fig 3d!B:5-8` == `Extended Fig 4c!B:5-8` (len=4, 16dp) |
| `10.1073/pnas.2322972121` | PNAS | RT08_excel_shard8 | R2 | 0 | 9 | 0 | `Raw data for Fig.1!X:4-104` == `Raw data for Fig.1!AA:4-104` (len=100, 5dp) |
| `10.1111/pbi.12950` | Plant Biotechnology Journal | RT08_excel_shard8 | R2 | 0 | 1 | 0 | `Sheet1!J:3-190` == `工作表1!H:1-188` (len=64, 17dp) |
| `10.1126/sciadv.aed2040` | Sci Adv | RT08_excel_shard8 | R2 | 0 | 5 | 0 | `Figure 1E-I!C:3-32` == `Figure 1E-I!K:3-32` (len=30, 9dp) |
| `10.1128/msystems.00773-25` | mSystems | RT08_excel_shard8 | R2 | 0 | 18 | 0 | `Figure 2!C:19-24` == `Figure 4!C:103-108` (len=5, 3dp) |
| `10.1371/journal.pbio.3003750` | PLoS Biol | RT08_excel_shard8 | R2 | 59 | 4 | 0 | `Fig. 2(A.B)!AC:30-49` == `Fig. 2(A.B)!AD:171-190` (len=19, 5dp) |
| `10.1371/journal.pbio.3004061` | PLoS Biology | RT08_excel_shard8 | R2 | 0 | 14 | 0 | `Fig. 1D!A:2-16` == `Fig. 1F!A:2-16` (len=15, 6dp) |
| `10.15252/embj.2023113743` | The EMBO Journal | RT08_excel_shard8 | R2 | 0 | 1 | 0 | `Sheet1!E:2-8` == `Sheet1!P:2-8` (len=7, 15dp) |
| `10.7554/elife.100037` | eLife | RT08_excel_shard8 | R2 | 0 | 1 | 0 | `Fig 5K!E:124-130` == `Fig 5L!C:124-130` (len=7, 15dp) |
| `10.7554/elife.108048` | eLife | RT08_excel_shard8 | R2 | 0 | 4 | 0 | `6I!B:5-83` == `6I!F:5-83` (len=79, 17dp) |
| `10.7554/elife.74554` | eLife | RT08_excel_shard8 | R2 | 0 | 1 | 0 | `Sheet1!V:7-10` == `Sheet1!X:7-10` (len=4, 17dp) |
| `10.7554/elife.87935` | eLife | RT08_excel_shard8 | R2 | 0 | 1 | 0 | `Fig S3!B:4-14` == `Fig S3!N:4-14` (len=4, 16dp) |
| `10.7554/elife.88874` | eLife | RT08_excel_shard8 | R2 | 0 | 2 | 0 | `Fig 1E RIght!C:162-184` == `Fig 1E RIght!E:89-111` (len=21, 16dp) |
| `10.7554/elife.99162` | eLife | RT08_excel_shard8 | R2 | 0 | 6 | 0 | `Figure 1!B:64-70` == `Figure 1!G:133-139` (len=7, 17dp) |
| `10.1172/jci206270` | Journal of Clinical Investigation | RT26_ADV10 | R2 | 0 | 1 | 0 | `Figure 4!J:59-65` == `Figure 4!M:53-59` (len=4, 17dp) |
| `10.1371/journal.pone.0329475` | PLOS One | RT26_ADV10 | R1 | 0 | 4 | 0 | `S5-Rabies!C:4-11` == `S9-Malaria!C:4-11` (len=7, 13dp) |
| `10.3390/ijms21155191` | International Journal of Molecular Sciences | RT26_ADV10 | R2 | 0 | 1 | 0 | `Sheet1!L:11-64` == `Sheet1!BB:11-64` (len=54, 17dp) |
| `10.1126/sciadv.abk1210` | Science Advances | RT26_ADV16 | R2 | 14 | 5 | 3 | `Figure 1!H:37-40` == `Figure 3!J:89-92` (len=4, 17dp) |

### 5. Remaining `UNVERIFIABLE_NO_RAW_ARTIFACT` (11/65)
| DOI | Journal | Source | PMCID | Cache State |
|---|---|---|---|---|
| `10.2147/dddt.s381048` | Drug Design, Development and Therapy | RT02_excel_shard2 | `PMC9511707` | R2_XML_ONLY |
| `10.1016/j.lanwpc.2022.100406` | Lancet Regional Health | RT13_closedform254 | `PMC8873940` | R2_XML_ONLY |
| `10.1038/s41467-025-59664-8` | Nature Communications | RT13_closedform254 | `PMC12081751` | R2_XML_ONLY |
| `10.1186/s13023-022-02304-x` | Orphanet Journal of Rare Diseases | RT13_closedform254 | `PMC8991509` | NONE |
| `10.1186/s13244-023-01380-2` | Insights into Imaging | RT13_closedform254 | `PMC9975141` | R2_XML_ONLY |
| `10.2196/79064` | JMIR Medical Informatics | RT13_closedform254 | `PMC12534769` | NONE |
| `10.3389/fendo.2026.1818129` | Frontiers in Endocrinology | RT13_closedform254 | `PMC13215837` | R2_XML_ONLY |
| `10.1371/journal.pbio.3003259` | PLOS Biology | RT26_ADV10 | `PMC12233908` | NONE |
| `10.3389/fphys.2021.601952` | Frontiers in Physiology | RT26_ADV10 | `PMC7894049` | NONE |
| `10.1016/j.apsb.2023.05.017` | Acta Pharmaceutica Sinica B | RT26_ADV16 | `PMC10466008` | NONE |
| `10.1126/sciadv.aec7770` | Science Advances | RT26_ADV16 | `PMC13262624` | NONE |

### 6. By Source Shard Breakdown
| Source Shard | Total | `CONFIRMED_PRIORITY_L1` | `QUALIFIED_L1_ALT_POSSIBLE` | `RETRACT_CLAIM_FP` | `NON_MAINLAND_LEAK` | `UNVERIFIABLE_NO_RAW_ARTIFACT` |
|---|---:|---:|---:|---:|---:|---:|
| `RT01_excel_shard1` | 2 | 0 | 1 | 1 | 0 | 0 |
| `RT02_excel_shard2` | 10 | 1 | 5 | 2 | 1 | 1 |
| `RT08_excel_shard8` | 30 | 16 | 11 | 3 | 0 | 0 |
| `RT13_closedform254` | 7 | 0 | 0 | 0 | 1 | 6 |
| `RT26_ADV10` | 8 | 3 | 2 | 1 | 0 | 2 |
| `RT26_ADV16` | 8 | 1 | 5 | 0 | 0 | 2 |
