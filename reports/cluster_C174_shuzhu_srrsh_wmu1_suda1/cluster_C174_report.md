# Cluster C174 — Forensic Integrity Audit Report
**C150 Ring-1 Escalation (`Shu Zhu / Shu Jeffrey Zhu`, ZJU SRRSH / USTC) + 3 Yangtze River Delta Flagship Teaching Hospitals Ring-3 (`SRRSH`, `WMU1`, `SUDA1`)**

## Executive Summary
- **Zero-Overlap Verification**: Global exclusion set of **40,634 DOIs / 34,596 PMIDs / 15,129 PMCIDs** (merging C150 incl. seed `10.1038/s41564-026-02411-6` / `42477069`, C91, C92, C121, C163, `live_unique_l1_papers_master.csv`, and `findings_all_dedup.csv`). Programmatic assertions verified **`doi_overlap == 0`**, **`pmid_overlap == 0`**.
- **Cohort Scale**: **78 clean papers**, **45 Excel-bearing papers**, **132 Source Data `.xlsx/.xls` workbooks** (recursively unpacked), and **75 full-text PMC JATS XMLs**, audited on R2 (`max 6 workers`).
- **Headline Finding (0.0% FP)**:
  - **New Verified `L1`: `0`**
  - **New Verified `L2`: `0`**
  - **Informational `L3` typo: `1`** (`WMU1` `10.1038/s41467-026-71232-2` `Fig.4 G14=1.19` in OCR time-series between `11.2878` and `11.3975`).
  - **Arm 1 (`SHU_ZHU_R1`)**: **`18/18` (`100.0%`) CLEAN** across all accessible non-seed 2018–2026 OA artifacts (`19` Excel workbooks across `3/18` papers; `16` PMC XMLs). The C150 *Nature Microbiology* 2026 L1 (`10.1038/s41564-026-02411-6`, `CV=7.40e-10`) remains an **isolated single-paper finding** within publicly available Source Data; caveat that `15/18` non-seed Shu Zhu papers do not deposit public Excel Source Data.
  - **Arm 2 (`SRRSH`, `WMU1`, `SUDA1`)**: **`60/60` (`100.0%`) CLEAN** across `60` distinct primary-last PIs (`42/60 = 70.0%` Excel-bearing, `113` Excel workbooks, `59` PMC XMLs).

## Exact Clean Denominators per Hub

| Hub | Arm | Era | Papers | Distinct PIs | Excel Papers | Workbooks | PMC XMLs | New L1 | New L2 | L3 Typos | Clean % |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `SHU_ZHU_R1` | Arm 1 (Ring-1) | 2018–2026 | 18 | 1 | 3 | 19 | 16 | **0** | **0** | 0 | **100.0%** |
| `SRRSH` *(excl. Shu Zhu & Hongchuan Jin)* | Arm 2 (Ring-3) | 2021–2026 | 20 | 20 | 17 | 43 | 19 | **0** | **0** | 0 | **100.0%** |
| `WMU1` | Arm 2 (Ring-3) | 2021–2026 | 20 | 20 | 13 | 50 | 20 | **0** | **0** | 1 | **100.0%** |
| `SUDA1` | Arm 2 (Ring-3) | 2021–2026 | 20 | 20 | 12 | 20 | 20 | **0** | **0** | 0 | **100.0%** |
| **TOTAL** | **C174** | **2018–2026** | **78** | **61** | **45** | **132** | **75** | **0** | **0** | **1** | **100.0%** |

## Key Arm 1 Finding: `Shu Zhu / Shu Jeffrey Zhu` (`SHU_ZHU_R1`)
- **Seed excluded**: *Nature Microbiology* 2026 (`10.1038/s41564-026-02411-6`, `PMID 42477069`) — `6/6` exact `0.3703599495×` ratio (`CV = 7.40e-10`) + 10-digit cross-gene float match (`core.xml` `creator='涂。'`, `lastModifiedBy='有云轨的古洛邑'`).
- **Non-seed Excel workbooks audited (19 total)**:
  - `10.1038/s41551-022-00903-4` (*Nat Biomed Eng* 2022, last/senior): **17 Excel workbooks** (`MOESM3..MOESM19`), all passed zero-formula constant-ratio (`n>=4, CV<1e-6`), exact clone, affine, offset, midpoint, and keyboard-walk checks. (`MOESM14` repeated `PC1`/`PC2` values confirmed as grouped scatter-plot re-listings.)
  - `10.1038/s41467-021-25803-0` (*Nat Commun* 2021, middle): `1` workbook (`creator='Hao Song'`), CLEAN.
  - `10.1186/s12967-024-05922-0` (*J Transl Med* 2024, middle): `1` workbook (`creator='zhangziyi'`), CLEAN.
- **Coverage limitation**: `15/18` non-seed Shu Zhu papers (incl. *Cell* 2021, *Cell Host Microbe* 2025, *PNAS* 2024, *Sci Adv* 2021/2023) have full-text XML audited (`0` closed-form, `0` ICLAC v14) but do not deposit public Source Data Excel files.

## Zero-FP Rejection Log (Automated Alerts Verified Benign)
| Hub | PMID / DOI | Trigger | Raw-Evidence Verdict |
|---|---|---|---|
| `SRRSH` | `42754708` / `10.1038/s41564-026-02483-4` | `constant_ratio_zero_f` | **BENIGN**: Competitive Index normalized to inoculum `CFU-Kan=565000` (`F2`) and `CFU-Chl=480000` (`J2`). |
| `SRRSH` | `41963334` / `10.1038/s41467-026-71563-0` | `constant_ratio_zero_f` | **BENIGN**: `Table S10` DESeq2/edgeR library-size normalization across 850–868 raw integer gene counts. |
| `SRRSH` | `41730886` / `10.1038/s41467-026-69705-5` | `constant_ratio_zero_f` + `exact_block_clone` | **BENIGN**: `k = 1.44269504 = 1/ln(2) = log2(e)`; `Fig2D` vs `Fig2E` plot identical patient IDs colored by Stage vs Tumor side. |
| `WMU1` | `43145064` / `10.1038/s41467-026-78868-0` | `constant_ratio_zero_f` | **BENIGN**: Exact `300.0×` unit/scaling conversion (`CV=4.2e-17`). |
| `WMU1` | `39994201` / `10.1038/s41467-025-57184-z` | `exact_block_clone` | **BENIGN**: Same cohort plotting Overall Survival (`Fig 4i`) vs Event-Free Survival (`Fig 4j`). |
| `WMU1` | `38438584` / `10.1038/s42003-024-05971-7` | `exact_block_clone` | **BENIGN**: Same CHB cohort re-stratified by fibrosis stage & HAI inflammation grade. |
| `WMU1` | `41253784` / `10.1038/s41392-025-02489-0` | `double_upload` | **BENIGN**: Distinct supplementary tables (`S1a–e`, `S4`, `S6`) sharing cohort annotations. |
| `SHU_ZHU_R1` | `35798834` / `10.1038/s41551-022-00903-4` | `exact_block_clone` | **BENIGN**: `MOESM14` `PC1`/`PC2` PCoA coordinates grouped on the same sheet. |

## Informational `L3` Observation (Not Counted as `L1`/`L2`)
- **`WMU1` — `10.1038/s41467-026-71232-2` (`PMID 41904174`, *Nat Commun* 2026, Bozhi Ye)**: In `41467_2026_71232_MOESM4_ESM.xlsx` sheet `Fig.4`, cell `G14` (`GPX4oe+H/R`, `t=55s`) reads **`1.19`**, flanked by `G13=11.2878` (`t=50s`) and `G15=11.3975` (`t=60s`), while sibling replicates remain steady (`H14=9.8607`, `I14=12.8182`). Consistent with a single dropped leading digit typo (e.g., `11.19 -> 1.19`).

## Methods
- **Harvester**: Batched NCBI E-utilities (`esearch`/`efetch`, polite `0.4s` backoff) + direct Springer-Nature (`static-content.springer.com`) OA Source Data retrieval + recursive `.zip` unpacking.
- **Excel Suite**: Full 12-detector OOXML/BIFF8 scanner (`<f>` raw XML inspection, `xl/comments*.xml`, `docProps/core.xml`, exact cloning, constant-offset, `fractional_tail_null_scored`, constant-ratio & 1D affine / `seeded_stream_affine`, `any_position_midpoint` + parity leak, calibrated keyboard-walk `p < 1e-10`, live fab formulas, ImageJ `IntDen/RawIntDen`, double-upload diff) plus second-pass strict C150-style constant-ratio sweep (`n>=4, CV<1e-6, <f>==0`).
- **XML Suite**: Strict closed-form clinical/ML checks (`youden_mismatch`, `f1_exceeds_harmonic_bound`, `accuracy_outside_sens_spec`, `fraction_pct_mismatch`, `effect_outside_ci`) + ICLAC v14 Table-1 body-only scanner (`no_authentic_stock`, `>=2` mentions).
