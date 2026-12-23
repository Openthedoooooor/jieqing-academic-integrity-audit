# Cluster C184 Forensic Audit Report
**M21 Non-Nature Ring-1 Escalation + PLA / Military Medical Flagships Ring-3 Benchmark**

- **Compute**: Remote server **R2** (`104` CPUs, `max_workers=6`).
- **Zero-Overlap Shield**: `127` prior JSON/CSV manifests merged (**`82,685` PMIDs**, **`42,216` PMCIDs**, **`78,173` DOIs**) + explicit PI exclusions (`FMMU_AIRFORCE`: Shengxi Wu, Ceng Luo, Fang Kuang; `SMMU_NAVAL`: Amir Arastehfar). Verified **`doi_overlap = 0`**, **`pmid_overlap = 0`**, **`pmcid_overlap = 0`**.
- **0.0% FP Gate**: Every triage flag was manually verified on raw OOXML cell values, column/sheet headers, `<f>` formula XML, `docProps/core.xml`, internal negative controls, and live Crossref/PubMed retraction/errata status.

## 1. Executive Summary
| Arm | Excel Papers Audited | Valid Workbooks | XML-Only Audited | Verified Excel L1 | Excel L1 Rate (Wilson 95% CI) | Verified XML L2 (ICLAC v14 Table-1) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Arm 1 (M21 Ring-1, 4 PIs)** | **20** | **39** | **125** | **1** | 5.00% [0.89%, 23.61%] | **0** |
| **Arm 2 (PLA3 Ring-3, 3 Hubs)** | **58** | **91** | **339** | **2** | **3.45% [0.95%, 11.73%]** | **2** |
| **Total C184** | **78** | **130** | **464** | **3** | 3.85% [1.32%, 10.71%] | **2** |

*(Note: `PLA_301` yielded 18/20 distinct PIs with open Excel from the top 500 PubMed free-full-text records after excluding 64 already-audited papers; `SMMU_NAVAL` and `FMMU_AIRFORCE` each hit exact 20/20.)*

## 2. Per-Hub Denominators & Results
| Hub ID | Arm | esearch | Aff-Verified | Skipped (Excl) | Excel Papers | Valid WBs | Distinct PIs | Triage Flagged | Verified L1 | L1 Rate (95% CI) | XML-Only | ICLAC L2 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `C184_R1_M21_HongyanTong` | Arm1_Ring1 | 113 | 111 | 8 | **13** | 33 | 9 | 6 | **0** | 0.0% [0.00%, 22.81%] | 74 | **0** |
| `C184_R1_M21_ChunyiZhou` | Arm1_Ring1 | 17 | 17 | 16 | **0** | 0 | 0 | 0 | **0** | 0.0% N/A | 0 | **0** |
| `C184_R1_M21_AmirArastehfar` | Arm1_Ring1 | 59 | 59 | 1 | **7** | 6 | 6 | 1 | **1** | 14.29% [2.57%, 51.31%] | 43 | **0** |
| `C184_R1_M21_YanShi` | Arm1_Ring1 | 27 | 19 | 8 | **0** | 0 | 0 | 0 | **0** | 0.0% N/A | 8 | **0** |
| `C184_PLA_301` | Arm2_Ring3 | 500 | 248 | 64 | **18** | 35 | 18 | 6 | **0** | 0.0% [0.00%, 17.59%] | 129 | **0** |
| `C184_SMMU_NAVAL` | Arm2_Ring3 | 500 | 215 | 36 | **20** | 27 | 20 | 12 | **1** | 5.0% [0.89%, 23.61%] | 77 | **1** |
| `C184_FMMU_AIRFORCE` | Arm2_Ring3 | 500 | 290 | 69 | **20** | 29 | 20 | 7 | **1** | 5.0% [0.89%, 23.61%] | 133 | **1** |

## 3. Verified New Hits (ALL Unretracted / Clean on Crossref & PubMed)

### C184-H01 — L1 (Source Data Excel) — Nature Communications (2023)
- **Hub / Arm**: `C184_R1_M21_AmirArastehfar` (Arm1_Ring1) | **Status**: `UNRETRACTED_CLEAN`
- **IDs**: PMID `36864040` | PMCID `PMC9981703` | DOI [`10.1038/s41467-023-36882-6`](https://doi.org/10.1038/s41467-023-36882-6)
- **Authors**: 1st `Amir Arastehfar` / Last `David S. Perlin` — Center for Discovery and Innovation, Hackensack Meridian Health, NJ, USA (1st author later at Shanghai Changzheng Hospital, Naval Medical University)
- **Location**: `41467_2023_36882_MOESM4_ESM.xlsx :: [5a] (cta1Δ E15:E19 == icl1Δ K15:K19; E8==K8; grx2Δ H15:H19 == icl1Δ L15:L19; icl1Δ K:M 6/6 >=5-dp anomalies)`
- **OOXML / Metadata**: creator='Amir Arastehfar', lastModifiedBy='Microsoft Office User', modified='2023-02-13T21:25:41Z', total_formulas=0 across all 25 sheets
- **Forensic Evidence**: Repeat-offender cross-institution L1 match to M21 seed 10.1371/journal.pbio.3003973 (2026 PLOS Biology, Changzheng Hosp/SMMU): In sheet [5a] Candida glabrata growth curves, two separate 5-consecutive-row 4-dp OD600 blocks (12-16 hr) are cloned bit-for-bit from distinct knockout mutants into icl1Δ — cta1Δ E15:E19 == icl1Δ K15:K19 [1.3218, 1.3187, 1.3136, 1.3106, 1.3069] (plus E8==K8=0.8111) AND grx2Δ H15:H19 == icl1Δ L15:L19 [1.3205, 1.3161, 1.3113, 1.309, 1.3045]. All 6/6 >=5-dp anomalous floats in sheet [5a] (L5=0.19996, L6=0.320059, K7=0.56201, M8=0.828001, M18=1.31256, M19=1.30531) occur exclusively in icl1Δ (K:M). Internal negative control: 23/25 sheets have zero non-timepoint 4-vec clones; WT (B:D) clean.

### C184-H02 — L1 (Source Data Excel) — Scientific Reports (2025)
- **Hub / Arm**: `C184_SMMU_NAVAL` (Arm2_Ring3) | **Status**: `UNRETRACTED_CLEAN`
- **IDs**: PMID `40348845` | PMCID `PMC12065854` | DOI [`10.1038/s41598-025-01462-9`](https://doi.org/10.1038/s41598-025-01462-9)
- **Authors**: 1st `Jia-Hui Guo` / Last `Chun-Lei Jiang` — Department of Stress Medicine, Faculty of Psychology, Naval Medical University / Second Military Medical University, Shanghai, China
- **Location**: `41598_2025_1462_MOESM1_ESM.xlsx :: [Data] (D2:D31 vs N2:N31; C22 altered; M18 r=49 exact match)`
- **OOXML / Metadata**: creator='jiahui-guo', lastModifiedBy='mdlocked', modified='2025-01-29T19:14:52Z', total_formulas=0
- **Forensic Evidence**: Cross-channel 15-sig-fig EEG Source Data cloning with targeted single-row substitution across two distinct electrodes: Column D ('Post Cognitive Engagement AF3') and Column N ('Post Cognitive Engagement fp2') are 29/30 bit-for-bit identical to 15 significant digits in Control group C1-C30 (e.g. 0.563782300688079, 0.527004305107755, 0.535211948080798), with exactly ONE Control row altered (C22, r=23: D=0.460246001433797 vs N=0.458973469974269). In BMM group M1-M30, 29/30 rows differ, yet M18 (r=49) is also 15-digit identical (0.558323980542679). Negative control: 0/65 other EEG channel pairs in C:N have >=5/30 matches.

### C184-H03 — L1 (Source Data Excel) — Nature Communications (2026)
- **Hub / Arm**: `C184_FMMU_AIRFORCE` (Arm2_Ring3) | **Status**: `UNRETRACTED_CLEAN`
- **IDs**: PMID `41832144` | PMCID `PMC13133349` | DOI [`10.1038/s41467-026-70285-7`](https://doi.org/10.1038/s41467-026-70285-7)
- **Authors**: 1st `Wei Ye` / Last `Fanglin Zhang` — Department of Microbiology, School of Basic Medicine, Air Force Medical University (FMMU), Xi'an, Shaanxi, China
- **Location**: `41467_2026_70285_MOESM4_ESM.xlsx :: [Supplemental Fig 3] (r5-r10, Day 73) vs [Supplemental Fig 7] (r15-r20, Day 31)`
- **OOXML / Metadata**: creator='Eva Mittler', lastModifiedBy='fmmu', modified='2026-02-11T03:40:31Z', total_formulas=0
- **Forensic Evidence**: Cross-timepoint (Day 73 vs Day 31) and cross-group 10-significant-digit viral-load duplication in unretracted Nature Communications 2026: 'Supplemental Fig 7b' (Day 31 HTNV S copy number Spleen) duplicates 9/18 values verbatim from 'Supplemental Fig 3a' (Day 73) — ALL 6/6 Ina Vac (B15:B20 == B5:B10: [3223.481982, 2624.617715, 2548.753304, 3410.630947, 3019.705611, 2767.8445]), 2/6 Vector -> LNP (C16=7783.020868==C6, C19=6252.836679==C9), and 1/6 WT -> 10 μg GP-WT (D15=1394.754351==D5).

### C184-H04 — L2 (ICLAC Misidentified Cell Lines) — Journal of Nanobiotechnology (2025)
- **Hub / Arm**: `C184_SMMU_NAVAL` (Arm2_Ring3) | **Status**: `UNRETRACTED_CLEAN`
- **IDs**: PMID `40128745` | PMCID `PMC11934600` | DOI [`10.1186/s12951-025-03334-w`](https://doi.org/10.1186/s12951-025-03334-w)
- **Authors**: 1st `Xiqian Cao` / Last `Jiangbo Zhu` — Department of Health Toxicology, College of Naval Medicine, Naval Medical University, Shanghai, China
- **Location**: `PMC11934600.xml :: Body/Results (LO2 cells biocompatibility assays in Fig. S11 and Fig. S12)`
- **OOXML / Metadata**: ICLAC v14 Table 1 (ICLAC-00607: LO2 / L-02 / HL-7702 = HeLa-contaminated); 0 disclosure
- **Forensic Evidence**: Undisclosed experimental use of ICLAC v14 Table-1 HeLa-contaminated cell line LO2 (ICLAC-00607) for biocompatibility assays (Fig. S11, Fig. S12) with zero mention of HeLa, misidentification, contamination, ICLAC, or STR authentication. Harmonized as L2.

### C184-H05 — L2 (ICLAC Misidentified Cell Lines) — Scientific Reports (2024)
- **Hub / Arm**: `C184_FMMU_AIRFORCE` (Arm2_Ring3) | **Status**: `UNRETRACTED_CLEAN`
- **IDs**: PMID `38609450` | PMCID `PMC11014850` | DOI [`10.1038/s41598-024-59154-9`](https://doi.org/10.1038/s41598-024-59154-9)
- **Authors**: 1st `Kai Yang` / Last `Ruohan Zhang` — Department of Hepatobiliary Surgery, Xijing Hospital, Air Force Medical University (FMMU), Xi'an, Shaanxi, China
- **Location**: `PMC11014850.xml :: Methods ('human liver cell line (WRL-68)... identified correctly by STR analysis')`
- **OOXML / Metadata**: ICLAC v14 Table 1 (ICLAC-00279: WRL-68 = HeLa-contaminated); 0 HeLa/misidentification disclosure
- **Forensic Evidence**: Undisclosed experimental use of ICLAC v14 Table-1 HeLa-contaminated cell line WRL-68 (ICLAC-00279) purchased as 'human liver cell line (WRL-68)' and described as 'identified correctly by STR analysis', with zero mention of HeLa, misidentification, contamination, or ICLAC. Harmonized as L2.

## 4. Cleared False-Positive Triage Candidates (0.0% FP Gate Proof)
- **Arm 1 (`Hongyan Tong`)**: 6/13 flagged — ALL cleared: `PMC12999979` (OS==EFS for censored/non-relapsed patients), `PMC12789568` (Mann-Whitney exact/BH p-values), `PMC10567943` (live `=B-C` clamped at 0 & live `=D21/$I$20`), `PMC10953567` (3-dp phosphoproteomics rounding noise), `PMC10299728` (7/19 scattered 3-dp matches), `PMC8109082` (CIBERSORT/PPI discrete scores).
- **Arm 2 (`PLA_301`)**: 6/18 flagged — ALL cleared: `PMC13836043` (live `=B3-$C$47` blank subtraction & plotting copy), `PMC11802751` (`coxph` `Pr(>|Z|)` == Wald test p-value), `PMC13358095` (`clusterProfiler` Storey `qvalue = pi0 * p.adjust`), `PMC11659473` (95% CI & `k/230` ratios), `PMC12648999`/`PMC11992065` (low-count 3/4-dp noise). *Aux XML note*: `PMC12214842` (`10.1038/s41598-025-05563-3`, Sci Rep 2025, Qinghua Guo) has minor fraction typo `16/26(57.69%)` (expected `61.54%`).
- **Arm 2 (`SMMU_NAVAL`)**: 11/12 flagged Excel cleared (TWAS/MR summary stats `PMC12239479`, PFS==OS `PMC12126510`, stacked Healthy cohort `PMC12274360`, bregma coords `PMC12012073`, etc.); `PMC12103773` (`MDA-MB-435`) citation-only cleared.
- **Arm 2 (`FMMU_AIRFORCE`)**: 6/7 flagged Excel cleared (Seurat Bonferroni `slope=22638` `PMC12484573`, live `=B16-36.1` baseline weight-loss subtraction `PMC11006929`, DEG subsets `PMC12540761`, mediation CIs `PMC11910515`, etc.); `PMC13311147` (`SGC-7901`) and `PMC12064789` (`CNE-1`) citation-only cleared.
