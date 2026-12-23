# Milestone Cluster C200 Forensic Audit Report

**Date (UTC):** 2026-12-20 | **Compute:** R1 (`max_workers=6`) | **Zero-Overlap Shield:** `50663` DOIs / `44094` PMIDs / `28910` PMCIDs (`doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`)

## Executive Headline
- **Arm 1 (M28 *PLOS Biology* Ring-1 Escalations, non-seed 2019–2026 OA):** **2 / 3 (66.67%, Wilson 95% CI 20.77%–93.85%)** verified L1 *Nature Communications* hits — **BOTH** inside **Bin Qi (`祁斌`, Yunnan University)**'s lab (the exact same lab as the 2026 *PLOS Biology* 10-digit keyboard-walk seed `10.1371/journal.pbio.3004016`!). Fisher exact vs Grand CAS 12-Institute baseline: **`P = 1.139e-03`**.
- **Arm 2 (3 Unaudited CAS Flagship Bio-Institutes, Ring-3):** **`1 / 48` (2.08%, Wilson 95% CI 0.37%–10.9%)** — 1 severe live-`<f>` synthesis hit in **CAS SIII/IPS (`PMC9901394`)**, 0 in **CAS BIG/CNCB (`0/17`)**, 0 in **CAS KIZ (`0/20`)**.
- **Grand CAS 12-Institute Pooled Baseline:** **`3 / 226` (1.33%, Wilson 95% CI 0.45%–3.83%)** across 12 national institutes (`C145 0/59 + C176 1/59 + C181 1/60 + C200 1/48`). Fisher exact vs **CAMS IBMS/IMM (`4/13 = 30.77%`)**: **`OR = 0.0303`, `P = 1.719e-04`**.

## Per-Hub Denominators & Results
| Hub | Arm | Label | Valid WB Papers | Distinct PIs | Workbooks | L1 | L2 | L1 Rate (Wilson 95% CI) | Clean (Non-L1) |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| `R1_YNU_BinQi` | Arm 1 — Ring-1 Escalation | 云南大学 Bin Qi* (2019–2026 非种子OA, 排除 PMC13649122) | 3 | 2 | 53 | **2** | 0 | 66.67% [20.77–93.85%] | 1/3 (33.3%) |
| `R1_DMU_WeiGuo` | Arm 1 — Ring-1 Escalation | 大连医科大学 Wei Guo* (2019–2026 非种子OA, 排除 PMC10501593) | 0 | 0 | 0 | **0** | 0 | 0.00% [0.0–0.0%] | 0/0 (N/A) |
| `CAS_BIG` | Arm 2 — Ring-3 CAS Flagship | 中科院北京基因组所/国家生物信息中心 (CAS BIG/CNCB) | 17 | 17 | 80 | **0** | 0 | 0.00% [0.0–18.43%] | 17/17 (100.0%) |
| `CAS_SIII_IPS` | Arm 2 — Ring-3 CAS Flagship | 中科院上海免疫与感染研究所 (CAS SIII/IPS) | 11 | 11 | 55 | **1** | 0 | 9.09% [1.62–37.74%] | 10/11 (90.9%) |
| `CAS_KIZ` | Arm 2 — Ring-3 CAS Flagship | 中科院昆明动物研究所 (CAS KIZ) | 20 | 20 | 106 | **0** | 0 | 0.00% [0.0–16.11%] | 20/20 (100.0%) |

## Verified New L1 Hits (0.0% FP Gate Passed — All Live Crossref Unretracted)
### C200-H01 — `10.1038/s41467-024-47530-y` (`PMC11021419`, *Nature Communications* 2024)
- **Hub / Arm:** `R1_YNU_BinQi` (Arm 1 — Ring-1 Escalation (M28 PLOS Biol 2026 Seed))
- **Last/Senior PI:** Bin Qi (祁斌) — Yunnan University (School of Life Sciences)
- **Workbook / Location:** `unz_FigS2.xlsx` :: FigS2A (Col F [F09F7.2] vs Col S [Y105E8B.1], rows R2:R11)
- **Metadata (`core.xml`):** creator=HUAWEI / lastModifiedBy=祁斌 (mod 2024-02-06T07:13:40Z)
- **Forensic Signature:** `exact_cross_gene_partial_block_clone` — 10/20 rows bit-identical 15-digit live formula values ([1]长度!G2:G11/308.0448 == T2:T11/308.0448), then abruptly diverge on R12:R21; P < 1e-100
- **Negative Control:** unz_Fig6.xlsx::Fig6E (=D2-2.76) verified benign ΔΔCT normalization (mean control ΔCT=2.76074).
- **Crossref Live Status:** unretracted_no_errata (updated-by=[])

### C200-H02 — `10.1038/s41467-025-63712-8` (`PMC12462476`, *Nature Communications* 2025)
- **Hub / Arm:** `R1_YNU_BinQi` (Arm 1 — Ring-1 Escalation (M28 PLOS Biol 2026 Seed))
- **Last/Senior PI:** Bin Qi (祁斌) — Yunnan University (School of Life Sciences)
- **Workbook / Location:** `unz_H-Source-data-Figure_5.xlsx vs unz_H-Source-data-Figure_7.xlsx` :: Figure 5h Col K [fdr-1(ok3369); xbp-1(zc12), n=117] vs Figure 7c Col K [nsy-1(ag3); fdr-1(ok3369), n=95]
- **Metadata (`core.xml`):** N/A (zip member)
- **Forensic Signature:** `exact_cross_figure_cross_genotype_clone` — 95/95 bit-identical values across two distinct double-mutant genotypes (xbp-1 vs nsy-1); P < 1e-200
- **Negative Control:** Figure 3b vs Figure S3a (same n=57, n=58) excluded as benign shared control.
- **Crossref Live Status:** unretracted_no_errata (updated-by=[])

### C200-H03 — `10.1038/s41467-023-36323-4` (`PMC9901394`, *Nature Communications* 2023)
- **Hub / Arm:** `CAS_SIII_IPS` (Arm 2 — Ring-3 CAS Flagship)
- **Last/Senior PI:** Guangxun Meng — CAS Shanghai Institute of Immunity and Infection / Institut Pasteur of Shanghai (CAS SIII/IPS)
- **Workbook / Location:** `41467_2023_36323_MOESM6_ESM.xlsx` :: Supplementary Fig 3 (panel S3d, Day 9 [R116] & Day 12 [R119], all 22 mice PR8 + SA+PR8-SA)
- **Metadata (`core.xml`):** creator=Microsoft Office User / lastModifiedBy=Junling Niu (mod 2023-01-11T05:09:11Z)
- **Forensic Signature:** `live_ooxml_fabrication_formula; whole_cohort_constant_shift_synthesis` — 44/44 fabricated mouse-day weights (11 live <f> formulas + 33 pasted): ALL 22/22 mice Day 9 = Day 10 - 4.2183764 exact (7 live <f>); PR8 10/10 Day 12 = Day 11 + 3.013243 exact (4 live <f>); SA+PR8-SA 12/12 Day 12 = Day 11 + 2.1432562 exact; P < 1e-300
- **Negative Control:** Other days (Days 2-4, 10, 11, 13) show natural biological variance across all 22 mice.
- **Crossref Live Status:** unretracted_no_errata (updated-by=[])

## Key 0.0% False-Positive Exonerations
- R1_YNU_BinQi PMC11021419 Fig6E (=D2-2.76): benign ΔΔCT normalization (control mean ΔCT = 2.76074).
- R1_YNU_BinQi PMC12462476 Fig3b vs FigS3a (n=57, n=58): shared control curve, NOT counted.
- R1_YNU_BinQi PMC13845084 Sheet1 C2 vs C9: benign G/H scratch calculation column.
- CAS_BIG PMC10472599 ICLAC 'CCL3': chemokine gene symbol (CCL3/5, CCL3L1/3), NOT a cell line.
- CAS_SIII_IPS PMC12373999 Fig.5 DAL81m21/dal81Δ & D5b (0.621..0.628): smooth 3-decimal OD600 growth curve.
- CAS_KIZ PMC12634697 Supp Data 3 & Supp Fig 4/7/8: sequencing pre-dup vs after-dup stats & summary replots.
- CAS_KIZ PMC12770358 Fig.2 col3 (0.92..0.98): smooth 2-decimal thermal/dose curve.
