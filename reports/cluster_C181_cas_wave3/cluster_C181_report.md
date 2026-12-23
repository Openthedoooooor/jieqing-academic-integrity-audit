# Cluster C181 Forensic Audit Report
**C176 National-Academy Ring-1 Escalations (`Mingzhao Zhu*` & `Huijun Lu*`) + 3 Unaudited CAS Flagship Bio-Institutes Ring-3 Benchmark (`IMCAS`, `CEMPS/SIPPE`, `SIMM`)**

- **Date**: 2026-12-20
- **Compute Host**: R2 (`max_workers=6`, zero heavy local compute)
- **Zero-Overlap Shield**: **PASSED** (`doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0` vs **77,482 DOIs / 82,156 PMIDs / 41,528 PMCIDs** from 115 prior manifests/exclusions + `live_unique_l1_papers_master.csv` + explicit Arm 1 seeds `10.1038/s41467-024-50136-z`/`PMC11233683`, `10.1038/s41467-025-67548-0`/`PMC12827245`, and `Yi Zang`/`Jia Li` in `CAS_SIMM`).
- **Arm 2 Denominator Integrity**: **60/60 strictly distinct primary-last PIs** (20 `CAS_IMCAS`, 20 `CAS_CEMPS_SIPPE`, 20 `CAS_SIMM`).

## Executive Summary
- **Arm 1 — Ring-1 Escalations (2019–2026 non-seed OA)**:
  - `R1_CAS_IBP_MingzhaoZhu`: **0/2** Excel-audited (7 valid workbooks) + **0/10** XML-only aux = **0 L1 / 0 L2**.
  - `R1_CAAS_HuijunLu`: **0/1** Excel-audited (1 valid workbook) + **0/35** XML-only aux = **0 L1 / 0 L2**.
  - *Cross-arm note*: `PMC12356978` (`10.1038/s41467-025-62976-4`, `Mingzhao Zhu`, *Nat Commun* 2025) appeared in both `R1_CAS_IBP_MingzhaoZhu` and `CAS_IMCAS` (co-affiliation). Deduplicated unique Excel-audited papers across C181 = **62** (`60` Arm 2 + `2` Arm 1-unique).
- **Arm 2 — 3 Unaudited CAS Flagship Bio-Institutes (Ring-3, 1 paper / distinct PI)**:
  - **1 verified L1 hit** (`1/60 = 1.67%`, Wilson 95% CI `[0.30%, 8.86%]`) across **86 valid workbooks** + **61 XML-only aux**.
  - `CAS_IMCAS`: **0/20** (`0.00%`, CI `[0.00%, 16.11%]`)
  - `CAS_CEMPS_SIPPE`: **1/20** (`5.00%`, CI `[0.89%, 23.61%]`) — **`PMC10423218` (`Peng Zhang`, *Nat Commun* 2023)**
  - `CAS_SIMM`: **0/20** (`0.00%`, CI `[0.00%, 16.11%]`)
- **Grand CAS 9-Institute Pooled Ring-3 Rate**:
  - `C145 (0/59) + C176 (1/59) + C181 (1/60) =` **`2/178 (1.12%, Wilson 95% CI [0.31%, 4.01%])`**
  - Two-sided Fisher exact test vs `CAMS IBMS/IMM` (`4/13 = 30.77%`): **`OR = 0.0256`, `p = 0.000184523`**

## Per-Hub Statistics
| Hub ID | Arm | Raw PMIDs | Aff-Verified | Skipped (Excl / PI) | Valid WB Papers | Valid WBs | Triage Flagged | Verified L1 | Verified L2 | L1 Rate (95% Wilson CI) | XML-Only Aux (Flagged) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| `C181_R1_CAS_IBP_MingzhaoZhu` | Arm 1 — Ring-1 Escalation | 26 | 23 | 7 / 0 | **2** | 7 | 2 | **0** | 0 | 0.00% [0.00%, 65.76%] | 10 (0) |
| `C181_R1_CAAS_HuijunLu` | Arm 1 — Ring-1 Escalation | 63 | 62 | 3 / 0 | **1** | 1 | 0 | **0** | 0 | 0.00% [0.00%, 79.35%] | 35 (0) |
| `C181_CAS_IMCAS` | Arm 2 — Ring-3 CAS Flagship | 290 | 121 | 30 / 0 | **20** | 23 | 12 | **0** | 0 | 0.00% [0.00%, 16.11%] | 9 (0) |
| `C181_CAS_CEMPS_SIPPE` | Arm 2 — Ring-3 CAS Flagship | 261 | 131 | 46 / 0 | **20** | 25 | 10 | **1** | 0 | 5.00% [0.89%, 23.61%] | 20 (0) |
| `C181_CAS_SIMM` | Arm 2 — Ring-3 CAS Flagship | 370 | 194 | 49 / 2 | **20** | 38 | 11 | **0** | 0 | 0.00% [0.00%, 16.11%] | 32 (0) |

## Exact Fisher Comparisons
| Comparison | Cohort Rate (95% Wilson CI) | Reference | Odds Ratio | Two-Sided Fisher *p* |
|---|---|---|---:|---:|
| `C181_CAS_IMCAS_vs_CAMS` | 0/20 (0.00%, [0.00%, 16.11%]) | 4/13 | 0.0 | `0.0174731` |
| `C181_CAS_CEMPS_SIPPE_vs_CAMS` | 1/20 (5.00%, [0.89%, 23.61%]) | 4/13 | 0.1184 | `0.0656748` |
| `C181_CAS_SIMM_vs_CAMS` | 0/20 (0.00%, [0.00%, 16.11%]) | 4/13 | 0.0 | `0.0174731` |
| `C181_Arm2_CAS3_vs_CAMS` | 1/60 (1.67%, [0.29%, 8.86%]) | 4/13 | 0.0381 | `0.00294181` |
| `Grand_CAS_9inst_vs_CAMS` | 2/178 (1.12%, [0.31%, 4.00%]) | 4/13 | 0.0256 | `0.000184523` |
| `C181_Arm2_vs_C176_CAS_bio3` | 1/60 (1.67%, [0.29%, 8.86%]) | 1/59 | 0.9831 | `1` |

## Verified New Hit (0.0% FP Gate Passed)
### 1. [L1] `PMC10423218` / PMID `37573431` / `10.1038/s41467-023-40624-z`
- **Citation**: *Nature Communications* (2023-08-12) — **Molecular mechanism underlying regulation of Arabidopsis CLCa transporter by nucleotides and phospholipids**
- **Last Author / Institute**: **Peng Zhang** — CAS Center for Excellence in Molecular Plant Sciences (CEMPS/SIPPE)
- **Workbook / Sheet**: `41467_2023_40624_MOESM4_ESM.xlsx` → Sheet **`Fig.4f`** (`<f> = 0` formulas)
- **Live Crossref Status**: **Unretracted** (`updated-by: []`, `relation: {}`)
- **Forensic Evidence (Raw OOXML Verified)**:
  - Both `NO_ATP` (`R4`: `ΔN53 mutant. bath solutino: NO3-, pipeptte solution: Cl-. n=26`) and `+5 mM ATP` (`R17`: `ΔN53 mutant. bath solutino: NO3-, pipeptte solution: Cl- + 5 mM ATP. n=26`) report **`n = 26`** independent patch-clamp recordings (columns `B–AA`, 9 voltage steps `-80` to `+80 mV`).
  - **Within-condition exact full-trace duplicates in `NO_ATP`**: `N==S`, `O==T`, `P==U`, `Q==V`, `R==W` (**5 traces × 9 voltages = 45 bit-identical cells**).
  - **Cross-condition exact full-trace clones (`NO_ATP` ← `+5 mM ATP`)**: `NO_ATP X:AA == +5 mM ATP B:E` (**4 traces × 9 voltages = 36 bit-identical cells**).
  - **Within-condition exact full-trace duplicates in `+5 mM ATP`**: `M==S`, `N==T`, `O==U`, `P==V`, `Q==W`, `R==X` (**6 traces × 9 voltages = 54 bit-identical cells**).
  - **Total**: **15 exact 9-voltage-point full-trace duplications (135 bit-identical numeric cells)**, inflating unique recordings from **`n = 17 → 26`** (`NO_ATP`) and **`n = 20 → 26`** (`+5 mM ATP`).

## Cleared High-Score Triage False Positives (Raw OOXML Audited)
All remaining triage-flagged papers across the 62 unique papers were verified benign via raw OOXML headers/formulas:
- `PMC12920934` (`Kan Ding`, `CAS_SIMM`): SPR `Time (s)` axis (`Δ = -0.1 s`) and microscopy line-scan `Distince (μm)` x-axes.
- `PMC10960409` (`Zhenying Shi`, `CAS_CEMPS_SIPPE`): Textbook qPCR `ΔCt`/`ΔΔCt` (`I!D2` labeled `ΔΔCt=ΔCt试验-ΔCt对照`) and shared WT control column `Q38:Q46` referenced via live `[f=Q38]` in `_xlfn.T.TEST`.
- `PMC10951309` (`George Fu Gao`, `CAS_IMCAS`): Seurat Bonferroni correction (`p_val_adj = 36601 × p_val`) and 1-dec rounded IEEE-754 float noise.
- `PMC11402979` (`Baoli Zhu`, `CAS_IMCAS`): `Specificity = 100 - FPR` and `TPR = Sensitivity` mathematical identities.
- `PMC11183243` (`Xi Cheng`, `CAS_SIMM`): `EC50` values in scientific notation (`1e-7` rounding).
- `PMC10241960` (`Wanchao Yin`, `CAS_SIMM`): LC-MS `Average Mz` vs `Reference m/z` calibration.
- `PMC7223715` (`Mingzhao Zhu`, `R1_CAS_IBP_MingzhaoZhu`): Complementary cell percentages summing to `100.0%` (`slope = -1.0, intercept = 100.0`).
- `PMC12356978` (`Mingzhao Zhu`, cross-arm): `Ifng` qPCR expression values ~`1e-5` (below `1e-4` rounding threshold).
