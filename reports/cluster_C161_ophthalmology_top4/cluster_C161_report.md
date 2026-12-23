# Cluster C161 Audit Report — C149 Ring-1 Escalation + National Top-4 Ophthalmology Flagships Benchmark

- **Date**: 2026-12-20
- **Compute Host**: R2 (`max 6 threads`, `~/audit_C161_ophthalmology_top4/`)
- **Exclusion Set**: `37,191` DOIs / `27,785` PMIDs / `12,380` PMCIDs (covering C149, C47, C124 Fudan EENT, `live_unique_l1_papers_master.csv`, and `audit.science` `findings_all_dedup.csv`).
- **Zero-Overlap Assertion**: `doi_overlap == 0`, `pmid_overlap == 0` (programmatically asserted across all `148` non-overlap papers).
- **Modalities**: Full 12-detector OOXML Excel suite (`.zip/.rar` unpacked, `<f>=0`, `fractional_tail_null_scored`, `seeded_stream_affine`, `any_position_midpoint`) + M1 v2 closed-form clinical/ML XML rules + ICLAC v14 Table-1 screening + live PubMed `esummary` retraction/errata verification.

---

## 1. Executive Summary

Across **148 non-overlap OA papers** (**47 valid-Excel papers**, **147 parsed workbooks**, **148 PMC XMLs**), Cluster C161 verified **1 new unretracted `L1`** and **3 new `L2`** findings at **0.0% false positives** (`0` ICLAC v14 Table-1 hits):

1. **New `L1` (`WMU_Eye`, Ring-3) — `PMC12823404` / `PMID 41402528` (`Nature Aging`, 2025, `10.1038/s43587-025-01027-5`)**:
   - **PI**: `Jianzhong Su*` (co-corresponding: `Yunlong Ma*`, matching `docProps/core.xml` `creator`/`lastModifiedBy = Ma, Yunlong`), State Key Laboratory of Eye Health, Eye Hospital, Wenzhou Medical University.
   - **Smoking-Gun Evidence**: Zero-formula (`<f>=0` across all 4 sheets) exact **`-1.000000000`** decimal-tail-locked offset across **ALL `19/19` eRegulons (`38/38` cells)** in `43587_2025_1027_MOESM5_ESM_7.xlsx`, sheet **`Figure_3c`**, `XGBoost-model` block (rows `49–67`):
     - `mono_count_CD8T_score` (`Col F`) = `lymp_percent_CD8T_score` (`Col D`) `− 1.000000000` (`19/19` rows; e.g. `KLF4`: `-1.332242841 -> -2.332242841`, `ETS1`: `3.595101334 -> 2.595101334`).
     - `mono_count_monocytes_score` (`Col G`) = `lymp_percent_monocytes_score` (`Col E`) `− 1.000000000` (`19/19` rows; e.g. `KLF4`: `6.39753509 -> 5.39753509`, `REL`: `5.436208608 -> 4.436208608`).
   - **Internal Negative Control**: Within the exact same sheet (`Figure_3c`), `GLM-model` (rows `3–21`) and `GLMNET-model` (rows `26–44`) have **`0`** exact constant-offset column pairs across all 21 columns. Unretracted, zero errata. Combined tail-lock `p ≈ 10^-152`.

2. **New `L2` (`ZOC`, Ring-3) — `PMC12307705` / `PMID 40730556` (`Nature Communications`, 2025, `10.1038/s41467-025-62273-0`)**:
   - **PI**: `Haotian Lin*`, Zhongshan Ophthalmic Center, Sun Yat-sen University.
   - **Evidence**: `Source Data for Manuscript Figure 3_1.xlsx` (`<f>=0`) contains duplicated patient prediction rows in both ML test sets:
     - `Manuscript_Fig 3_Int.test` (`n=321`) rows `146` & `314` share bit-identical 8-dp `p_hybrid` & `p_img` predictions across all classes (partially masked surname in row `314` **[REDACTED]**).
     - `Manuscript_Fig 3_Ext.test` (`n=358`) rows `128` & `359` share bit-identical 8-dp `p_hybrid` probabilities across all 5 disease classes (`0.33925965, 0.023352379, 0.11623712, 0.04382576, 0.008121506`) despite **opposite ground-truth `IgA_KD` labels (`1` vs `0`)** and distinct `clinical` probabilities (`0.5631871` vs `0.11202726`).
   - **Status**: Existing `Author Correction` (`PMID 40983622`, 2025-09-22). Conservatively graded **`L2`**.

3. **New `L2` (`Shaochong_Zhang`, Arm 1 Ring-1) — `PMC12325206` / `PMID 40772224` (`Frontiers in Cell and Developmental Biology`, 2025, `10.3389/fcell.2025.1642539`)**:
   - **PI**: `Shaochong Zhang*`, Shenzhen Eye Hospital.
   - **Evidence**: Closed-form `effect_outside_ci` in `TABLE 1` (`Resident`): `EMMs = −1.71`, reported **`OR(95% CI) = 0.94 (0.13–0.25)`**. Since `exp(−1.71) = 0.1809` matches the CI geometric mean (`0.1803`), `0.94` is a clear reporting/copy-paste typo outside its own 95% CI (`Δ=0.69`). Unretracted, no errata. Conservatively graded **`L2`**.

4. **New `L2` (`ZOC`, Ring-3) — `PMC13645735` / `PMID 42324318` (`Communications Medicine`, 2026, `10.1038/s43856-026-01737-w`)**:
   - **PI**: `Feng Wen*`, Zhongshan Ophthalmic Center, Sun Yat-sen University.
   - **Evidence**: Closed-form `fraction_pct_mismatch` in `Table 2` (`30–39 yrs`, Hard Drusen): reported **`128/237 (54.21%)`**, exact **`54.01%`** (`Δ=0.20%`). Unretracted, no errata. Conservatively graded **`L2`**.

---

## 2. Exact Clean Denominators (Arm 1 + Arm 2 + C124 Fudan EENT Reference)

| Hub / Group | Arm | Non-Overlap Papers | Distinct PIs | Valid Excel Papers | Workbooks | XMLs Audited | Excel L1 | Excel L2 | XML L2 | ICLAC L2 | Excel Clean Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Shaochong Zhang\*** | Arm 1 (Ring-1) | 69 | 1 | 1¹ | 9 | 69 | 0 | 0 | 1 | 0 | **100.0%** (1/1) |
| **Xiaorui Wang\*** | Arm 1 (Ring-1) | 3 | 1 | 2 | 4 | 3 | 0 | 0 | 0 | 0 | **100.0%** (2/2) |
| **Zhongshan Ophthalmic Center (ZOC)** | Arm 2 (Ring-3) | 20 | 20 | 20 | 87 | 20 | 0 | 1 | 1 | 0 | **95.0%** (19/20) |
| **Eye Hospital of WMU** | Arm 2 (Ring-3) | 16 | 16 | 16 | 38 | 16 | **1** | 0 | 0 | 0 | **93.8%** (15/16) |
| **Beijing Tongren Hospital (CCMU)** | Arm 2 (Ring-3) | 20 | 20 | 6 | 9 | 20 | 0 | 0 | 0 | 0 | **100.0%** (6/6) |
| **Shenzhen Eye Hospital (excl. SZ)** | Arm 2 (Ring-3) | 20 | 20 | 2 | 2 | 20 | 0 | 0 | 0 | 0 | **100.0%** (2/2) |
| *Fudan EENT Hospital (C124 ref)* | *Prior Ref* | *15* | *15* | *15* | *28* | *15* | *0* | *1* | *0* | *0* | ***93.3%*** *(14/15)* |

¹ `PMC12644131` (`12035_2025_5564_MOESM1_ESM.rar`, RAR5 archive containing `Table S1–S9.xlsx`) was manually unpacked with Windows `tar` after R2's legacy `p7zip 16.02` failed to open RAR5, then scanned via both `quick_ooxml_triage.py` and the full 12-detector OOXML suite on R2 (`Table S8.xlsx` small-`n=6` Spearman rank ties confirmed benign).

---

## 3. Zero-FP Raw-Evidence Gate: Rejected Benign Traps

Every automated alert underwent raw-XML `<f>` / cell-level / caption verification. Notable benign traps rejected:
- **`PMC12644131` (`Table S8.xlsx`, Shaochong Zhang)**: Small-`n=6` discrete Spearman rank correlations (`23/35`, `31/35`, `33/35`) producing tied columns (`M0 Macrophage` == `Treg Cells`).
- **`PMC10657376` (`Fig_3f`, ZOC)**: Symmetric signed differential expression mirror (`DaNs` vs `Gluts`, `+x` vs `-x`).
- **`PMC13789818` (`Figure 2o` vs `2p`, WMU Eye)**: Same raw MCI cohort plotted as raw distribution and cumulative %.
- **`PMC11685811` (`supplemental Figure2`, ZOC)**: MSigDB identical gene-set enrichment scores (`gomf_rna_directed_dna_polymerase_activity` vs `gomf_telomerase_activity`).
- **`PMC7090076` (`Supp Fig 16`, Xiaorui Wang)**: Evenly spaced theoretical titration protonation % x-axis.
- **`PMC12069675` (`Fig.5f/5i`, ZOC)**: `ΔΔCt = ΔCt − mean_ctrl` definition (`slope=1.0`) and shared `Actin` control.
- **`PMC11399327` (`Supp Fig 16`, ZOC)**: `observed` vs `percent.observed` unit conversion.
- **`PMC11971355` (`Supp Fig 5`, ZOC)**: ROC TPR curves shared across paired panels `5A/5G` & `5B/5H`.
- **`PMC9489707` (`Cell distribution`, ZOC)**: Complementary percentage identity (`x + y = 100%`).
- **`PMC12780006` (`Figure 5d`, WMU Eye)**: 2-fold serial dilution grid (`0, 3.125, ..., 200 nM`).
- **`PMC13645735` (`12/302`, `146/388`, ZOC)**: XML concatenation of `<0.001` + adjacent counts (`2/302`, `46/388`).
- **`PMC13234981` (`Table 1`, Beijing Tongren)**: Parser double-counted `Mean`/`SD` sub-headers (`76 + 116 = 192`).
