# Cluster C166 Audit Report

**Scope**: Emergency High-Title Ring-1 Escalation of C157's 3 Explosive 2026 *Nature Communications* L1 Hubs (**Academician Guo-Qiang Chen** [HNMU / SJTU-SM], **Keke Wu** [GZMU], **Ting-Hua Wang** [ZMU / KMU / SCU West China]) + **Top-2 National TCM Flagship Hospitals Ring-3 Baselines** (**Guangdong Provincial Hospital of Chinese Medicine [GDPHCM]** & **Jiangsu Province Hospital of Chinese Medicine [JSPHCM]**).

- **Compute**: Remote server **R2** (`max 6 threads`, `~/audit_C166/`)
- **Network Hygiene**: NCBI E-utilities (`esearch`/`efetch` `db=pmc`) + direct Springer-Nature / PMC OA downloads (zero EuropePMC 503s)
- **Global Exclusion Set**: `8,249 DOIs`, `2,313 PMIDs`, `7,706 PMCIDs` (from C157 + `live_unique_l1_papers_master.csv` + `audit.science findings_all_dedup.csv` + 182 `verified*.csv` files)
- **Zero-Overlap Assertions**: `doi_overlap == 0`, `pmid_overlap == 0`, `pmc_overlap == 0`, **`tsinghua_leak_in_A1 == 0`**

## 1. Strict Homonym Disambiguation Proof — Academician `Guo-Qiang Chen` (陈国强)

| Query Cohort (2018–2026) | PubMed Count | Disposition |
|---|---:|---|
| `Guo-Qiang Chen` AND `Tsinghua` (all PubMed) | **145** | **100% EXCLUDED** (PHB/PHA/synthetic biology homonym) |
| `Guo-Qiang Chen` AND `Tsinghua` (PMC OA) | **38** | **100% EXCLUDED** |
| `Guo-Qiang Chen` AND `Hainan Medical` (PubMed) | **20** | Included (non-seed OA harvested) |
| `Guo-Qiang Chen` AND `SJTU School of Medicine` (PubMed) | **81** | Included (non-seed OA harvested) |
| Harvested papers rejected for non-medical affiliation | **5** | Excluded (`REJECT_NON_MED_AFF`) |
| **Tsinghua leaks inside `C166_A1_HNMU_GuoQiangChen`** | **0** | **ASSERTED** |

## 2. Exact Clean Denominators by Hub

| Hub ID | Arm | Scanned | XML OK | Open-XLSX Papers | WBs Scanned (Zip Rescued) | Auto Cands | Verified L1 | Verified L2 | FP Rejected | Clean (%) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C166_A1_HNMU_GuoQiangChen` | Arm 1 (Ring-1 Escalation) | 46 | 46 | 12 | 50 (2) | 8 | **0** | **2** | 6 | **44/46 (95.7%)** |
| `C166_A2_GZMU_KekeWu` | Arm 1 (Ring-1 Escalation) | 6 | 6 | 0 | 0 (0) | 0 | **0** | **0** | 0 | **6/6 (100.0%)** |
| `C166_A3_ZMU_TingHuaWang` | Arm 1 (Ring-1 Escalation) | 50 | 50 | 8 | 12 (2) | 9 | **0** | **1** | 8 | **49/50 (98.0%)** |
| `C166_B1_GDPHCM` | Arm 2 (Ring-3 TCM Hospital) | 20 | 20 | 6 | 24 (13) | 6 | **0** | **1** | 5 | **19/20 (95.0%)** |
| `C166_B2_JSPHCM` | Arm 2 (Ring-3 TCM Hospital) | 20 | 20 | 6 | 16 (0) | 5 | **1** | **1** | 3 | **18/20 (90.0%)** |
| **TOTAL** | **All 5 Hubs** | **142** | **142** | **32** | **102 (17)** | **28** | **1** | **5** | **22** | **136/142 (95.8%)** |

## 3. Verified New Hits (100% Raw-Artifact Proven, 0% FP)

| Hit ID | Tier | Hub | PMCID / PMID | Journal (Year) | PI (Role) | Modality | Summary |
|---|---|---|---|---|---|---|---|
| `C166-L1-01` | **L1** | `C166_B2_JSPHCM` | PMC12901055 / 41520033 | *Communications Biology* (2026) | Xiqiao Zhou* (last (Ring-3 PI)) | Source Data Excel | JSPHCM Commun Biol 2026 (Xiqiao Zhou*, last): Fig. 1A replaces 6/16 (5/8 KO + 1 WT) Week-18 mouse body weights with undisclosed live midpoint formula =(J+L)/2 (0 XML disclosure; .25/.85/.45 g leaks); Fig. 1C silently drops 1/2 ELISA standard-curve duplicates in 3/6 rows. |
| `C166-L2-01` | **L2** | `C166_A1_HNMU_GuoQiangChen` | PMC9170693 / 35668069 | *Cell Death & Disease* (2022) | Guo-Qiang Chen (senior_near_last) | ICLAC v14 | SJTU-SM Cell Death Dis 2022 (Guo-Qiang Chen, senior_near_last): ICLAC v14 HeLa-derivative misidentified HCC line SMMC-7721 used as central model (35 mentions; harmonized as L2). |
| `C166-L2-02` | **L2** | `C166_A1_HNMU_GuoQiangChen` | PMC6602569 / 31069394 | *Nucleic Acids Research* (2019) | Guo-Qiang Chen (senior_near_last) | ICLAC v14 | SJTU-SM Nucleic Acids Res 2019 (Guo-Qiang Chen, senior_near_last): ICLAC v14 HeLa-derivative misidentified NPC line CNE2 used for PTPRK-L1143F validation (harmonized as L2). |
| `C166-L2-03` | **L2** | `C166_A3_ZMU_TingHuaWang` | PMC13561736 / 42729161 | *Translational Andrology and Urology* (2026) | Ting-Hua Wang* (last) | Source Data Excel | ZMU/KMU/SCU Transl Androl Urol 2026 (Ting-Hua Wang*, last): Table S9 ddCt pools KD+NC in AVERAGE(E4:E15)/(E36:E47) and drag-fills EPB41L4A-DT into non-existent EPB41L5A-DT..9A-DT (graded L2). |
| `C166-L2-04` | **L2** | `C166_B1_GDPHCM` | PMC13041019 / 41742089 | *BMC Cancer* (2026) | Jing Xiao* (last (Ring-3 PI)) | Closed-Form Clinical XML | GDPHCM BMC Cancer 2026 (Jing Xiao*, last): Table 1 duplicates SLND into All patients, copies SLNB percentages onto SLND counts, and yields SLNB 63+31=94 (header N=43) & SLND 32+11=43 (header N=107) (graded L2). |
| `C166-L2-05` | **L2** | `C166_B2_JSPHCM` | PMC11700163 / 39755909 | *Scientific Reports* (2025) | Qingling Ren* (last (Ring-3 PI)) | Closed-Form Clinical XML | JSPHCM Sci Rep 2025 (Qingling Ren*, last): Table 1 LSIL (N=52) has H2O2 50/52=96.2% printed as 89.3%, Sialidase 14/52=26.9% printed as 8.7% (-18.2 pp error next to P=0.028), and Leukocyte esterase 10/52=19.2% printed as 17.9% (graded L2). |

### Detailed Smoking-Gun Evidence

1. **`C166-L1-01` — `JSPHCM` (`PMC12901055`, *Communications Biology* 2026, `Xiqiao Zhou*` [last, Ring-3 PI])**:
   - **Workbook**: `42003_2026_9513_MOESM3_ESM.xlsx` (`<f>=109`, `creator=Win; lastModifiedBy=smile1381408717`).
   - **`Fig. 1A` (`Body weight (g)`, Week 18)**: `6/16` mice (`5/8` `HMGCS2 KO-4..KO-8` + `WT-3`) replace Week-18 measurements with the **live midpoint formula `=(J+L)/2`** (exact arithmetic average of Week 16 and Week 20), creating impossible hundredths-gram decimals (`51.25`, `53.85`, `53.45` g vs `0.1 g` precision elsewhere). Full-text XML has **0 mentions** of imputation, interpolation, or Week-18 missing weights.
   - **`Fig. 1C` (`Serum insulin levels`, Standard Curve)**: 3/6 rows (`R3, R5, R8`) average duplicates via `=(B+C)/2`, while `R4` (`0.704/0.613 → 0.613`), `R6` (`2.35/2.06 → 2.35`), and `R7` (`3.076/3.157 → 3.076`) silently drop one duplicate reading.
   - *Fair Disclosure*: Matches detected between `Fig. 2I`/`6D`, `Fig. 2J`/`6C`, and `Fig. 2K` reflect legitimate shared ELISA standard curves and derived `Aβ40` columns and are **excluded** from the violation count.

2. **`C166-L2-01` — `Guo-Qiang Chen` (`PMC9170693`, *Cell Death & Disease* 2022, `senior_near_last`)**: ICLAC v14 Table-1 misidentified HCC line **`SMMC-7721`** (HeLa derivative; 35 mentions, primary xenograft & endogenous model). Harmonized strictly as `L2`.
3. **`C166-L2-02` — `Guo-Qiang Chen` (`PMC6602569`, *Nucleic Acids Research* 2019, `senior_near_last`)**: ICLAC v14 Table-1 misidentified NPC line **`CNE2`** (HeLa derivative; Fig. 2D / Supp Fig. S3 proliferation validation). Harmonized strictly as `L2`.
4. **`C166-L2-03` — `Ting-Hua Wang*` (`PMC13561736`, *Transl Androl Urol* 2026, `last`)**: `tau-2026-0289-1.xlsx :: Table S9` (`<f>=816`) pools knockdown + `NC` control together in `=AVERAGE(E4:E15)` (`12.3104325557563`) and `=AVERAGE(E36:E47)` (`15.01173235033`) for `ΔΔCt` normalization, **AND** Excel drag-fills `EPB41L4A-DT` into non-existent human genes `EPB41L5A-DT`–`EPB41L9A-DT` (`R42:R47`).
5. **`C166-L2-04` — `GDPHCM` (`PMC13041019`, *BMC Cancer* 2026, `Jing Xiao*` [last, Ring-3 PI])**: `Table 1` duplicates `SLND (N=107)` verbatim into `All patients`, copies `SLNB` percentages onto `SLND` counts (`32/43=74%`), and shows impossible subgroup totals (`SLNB`: `63+31=94 ≠ 43`; `SLND`: `32+11=43 ≠ 107`).
6. **`C166-L2-05` — `JSPHCM` (`PMC11700163`, *Scientific Reports* 2025, `Qingling Ren*` [last, Ring-3 PI])**: `Table 1` `LSIL (N=52)` reports `H2O2 50 (89.3%)` (`50/52=96.15%`, actually `50/56`), **`Sialidase 14 (8.7%)`** (`14/52=26.92%`, **−18.2 pp error** adjacent to `P=0.028`), and `Leukocyte esterase 10 (17.9%)` (`10/52=19.23%`, actually `10/56`).

## 4. Rejected False Positives (Zero-FP Raw-Evidence Gate: 22/28 Rejected)

Selected major rejections:

| PMCID | Hub | Journal | Automated Trigger | Reason Rejected (Raw Evidence) |
|---|---|---|---|---|
| `PMC11618697` | Guo-Qiang Chen | *Nat Commun 2024* | `decimal_tail_lock / frac_tail` | p-value & FDR columns; 0 real tail-locked pairs |
| `PMC8438024` | Guo-Qiang Chen | *Nat Commun 2021* | `seeded_stream_affine` | FPKM vs genomic coordinate (associated_gene_end) of adjacent genes |
| `PMC9120038` | Guo-Qiang Chen | *Nat Commun 2022* | `seeded_stream_affine` | Cytokine array normalized pair (Control + Ptenf/f = 2.000000) |
| `PMC9941488` | Guo-Qiang Chen | *Nat Commun 2023* | `exact_block_clone` | Same spatial transcriptomics spots deconvolved in Fig 4ab & Fig 5cd |
| `PMC6312026` | Guo-Qiang Chen | *Haematologica 2019* | `ICLAC (ACC-2)` | Ref #1 mentions enzyme ACC2 (acetyl-CoA carboxylase 2), not cell line |
| `PMC11862179` | Ting-Hua Wang | *Cell Death Dis 2025* | `exact_block_clone / affine` | Bio-Rad CFX Maestro SD==Corrected SD + live qPCR dCt formulas |
| `PMC12717210` | Ting-Hua Wang | *Nat Commun 2025* | `clone / midpoint / affine` | Virtual-KO Chi2/Z, CI midpoint, replotted Fig 1e==3b, Control+DS=100% |
| `PMC7098127` | Ting-Hua Wang | *Chinese Medicine 2020* | `exact_block_clone` | log10(20,40,60) dose axis (1.30103, 1.60206, 1.778151) |
| `PMC9052469` | Ting-Hua Wang | *BMC Anesthesiol 2022* | `fraction_pct_mismatch` | XML parser read col 2 n=552 instead of ALL n=640 (387/640=60.5% exact) |
| `PMC9125846` | Ting-Hua Wang | *BMC Anesthesiol 2022* | `fraction_pct_mismatch` | XML parser column offset by 1 (236/406=58.13% vs 58.27%) |
| `PMC6862396` | Ting-Hua Wang | *Neural Regen Res 2020* | `ICLAC (L-02)` | L02 is RNA-seq sample ID (L01-L04), not hepatocyte cell line |
| `PMC8213468` | Ting-Hua Wang | *Neural Plasticity 2021* | `ICLAC (ECV-304)` | Citation only (Li et al. Pharmacology 2008) in Discussion |
| `PMC11143340` | GDPHCM | *Sci Rep 2024* | `fraction_pct_mismatch` | NHANES survey-weighted percentages (n=31,881) |
| `PMC12141621` | JSPHCM | *Sci Rep 2025* | `fraction_pct_mismatch` | NHANES survey-weighted percentages |
| `PMC12215063` | JSPHCM | *Sci Rep 2025* | `fraction_pct_mismatch` | NHANES survey-weighted percentages |
| `PMC12783640` | GDPHCM | *Commun Biol 2025* | `clone / midpoint / frac_tail` | WCG methylation ratios (0, 0.25, 0.5, 0.75, 1.0) & omics p-value distributions |
| `PMC10761717` | GDPHCM | *Sci Rep 2024* | `fractional_tail_null_scored` | MR summary-statistic beta/p-value distributions |
| `PMC11807149` | GDPHCM | *Sci Rep 2025* | `fractional_tail_null_scored` | Genomic epidemiology table (existing Erratum noted) |
| `PMC13672350` | GDPHCM | *Nat Commun 2026* | `fractional_tail_null_scored` | Supplementary Data 1 omics distribution |
| `PMC13494044` | JSPHCM | *Sci Rep 2026* | `fractional_tail_null_scored` | Metabolomics quantitative table distribution |

> **Key Takeaway**: Across C157's 3 explosive 2026 *Nat Commun* L1 hubs, **Ring-1 escalation found 0 additional unretracted L1 Source Data fabrications** in the scanned non-seed 2018–2026 OA portfolios (`Guo-Qiang Chen`: 0 L1, 2 ICLAC L2; `Keke Wu`: 0 L1/L2; `Ting-Hua Wang`: 0 L1, 1 Excel L2). Meanwhile, the **Top-2 National TCM Flagship Hospital Ring-3 baselines** yielded **`1 L1` (`JSPHCM` `PMC12901055`, *Commun Biol* 2026) + `2 L2` clinical Table-1 errors (`GDPHCM` `PMC13041019`, `JSPHCM` `PMC11700163`)** — `19/20 = 95.0%` clean at GDPHCM and `18/20 = 90.0%` clean at JSPHCM.
