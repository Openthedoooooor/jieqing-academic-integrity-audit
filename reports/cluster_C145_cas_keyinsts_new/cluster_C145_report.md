# Cluster C145: Unaudited Elite CAS & CAMS National Institutes Ring-3 Benchmark

**Date:** 2026-12-20 | **Compute:** R2 (6 threads) | **Design:** Unbiased Ring-3 (`1 paper / distinct last-author PI`, 2022–2026 OA)  
**Zero-Overlap Assertion:** `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` (against `live_unique_l1_papers_master.csv` & 30,469 global exclusions; 1 independently rediscovered C148 L1 segregated as `ground_truth_recall`)

## Executive Summary

Across **4 previously unbenchmarked elite national research institutes** (`72` brand-new distinct last-author PIs with valid parsed Source Data workbooks out of `77` downloaded; `195` valid workbooks audited; `71` XML-only auxiliary papers screened):

- **CAS Basic-Science Triad (IOZ + ICCAS + SIOC): `0 / 59 = 0.0% L1`** (95% Wilson CI: `0.0%–6.11%`), with only `1` L2 ICLAC cell line hit (`L-02`, CAS ICCAS).
- **CAMS Institute of Basic Medical Sciences & Institute of Materia Medica (IBMS/IMM): `4 / 13 = 30.77%` brand-new L1** (95% Wilson CI: `12.68%–57.63%`), plus `1` L2 ICLAC hit (`SGC-7901`), **and** `1` independently rediscovered prior L1 (`10.1038/s41467-023-44270-3`, Bing Cui, *Nat Commun* 2024 — already in master ledger via `C148`, segregated as `ground_truth_recall`). Every single hit is **unretracted with zero errata** on Crossref (`updated-by = []`).
- **Two-sided Fisher's exact test (CAMS IBMS/IMM new `4/13` vs CAS Triad `0/59`):** **`p = 6.9499e-04`**.

## Per-Institute Clean Denominators (`per_hub_stats.csv`)

| Institute | Valid-WB PIs (`Downloaded`) | Valid Workbooks | XML-Only Aux | Verified L1 | L1 Rate (95% Wilson CI) | Verified L2 (ICLAC) | Clean (non-L1) | Clean (strict) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **C145_CAS_IOZ** (中科院动物研究所) | 15 (15) | 41 | 14 | **0** | 0.00% (0.0–20.39%) | 0 | 15/15 (100.0%) | 15/15 (100.0%) |
| **C145_CAS_ICCAS** (中科院化学研究所) | 24 (24) | 77 | 11 | **0** | 0.00% (0.0–13.8%) | 1 | 24/24 (100.0%) | 23/24 (95.8%) |
| **C145_CAS_SIOC** (中科院上海有机化学研究所) | 20 (24) | 35 | 25 | **0** | 0.00% (0.0–16.11%) | 0 | 20/20 (100.0%) | 20/20 (100.0%) |
| **C145_CAMS_IBMS_IMM** (中国医科院基础医学研究所/药物研究所) | 13 (14) | 42 | 21 | **4** | 30.77% (12.68–57.63%) | 1 | 9/13 (69.2%) | 8/13 (61.5%) |

## Verified New Hits (0% FP Raw-Evidence Verified)

| ID | Tier | Institute | DOI | Journal (Year) | Last Author | Forensic Signature | Metric / P-value |
|---|---|---|---|---|---|---|---|
| C145-H01 | **L1** | C145_CAMS_IBMS_IMM | `10.1038/s41556-024-01607-4` | Nature Cell Biology (2025) | Yanni Ma (Ma Y) | `keyboard_walk_ascending_2dec_endings; any_position_midpoint` | 47/141 (33.33% vs 8% null) ascending {.12,.23,.34,.45,.56,.67,.78,.89}; binomial P = 8.935e-18 |
| C145-H02 | **L1** | C145_CAMS_IBMS_IMM | `10.1038/s42003-023-05581-9` | Communications Biology (2023) | Sen Zhang (Zhang S) | `live_ooxml_fabrication_formula; seeded_stream_constant_ratio` | Live <f>AA15*0.571617</f> & <f>AA16*0.571617</f>; 6/6 rows exact ×0.571617 |
| C145-H03 | **L1** | C145_CAMS_IBMS_IMM | `10.1038/s41467-024-53238-w` | Nature Communications (2024) | Yiqun Geng (Geng Y) | `exact_cross_enzyme_block_clone` | 5/5 6-7-dec CETSA values bit-identical across PGAM1 vs PGM1; P < 1e-30 |
| C145-H04 | **L1** | C145_CAMS_IBMS_IMM | `10.1038/s41392-026-02758-6` | Signal Transduction and Targeted Therapy (2026) | Yao Ma (Ma Y, mayao@imm.ac.cn) | `cross_figure_block_clone_plus_exact_100_offset` | 5/6 days bit-exact + Day 12 exact +100.0000 (649.5134→749.5134); P < 1e-35 |
| C145-H05 | **L2** | C145_CAMS_IBMS_IMM | `10.1038/s41467-023-38360-5` | Nature Communications (2023) | Jiuming He (He J) | `iclac_v14_table1_misidentified_cell_line` | ICLAC-00612 (Table 1 HeLa contamination) |
| C145-H06 | **L2** | C145_CAS_ICCAS | `10.1038/s41467-026-78162-z` | Nature Communications (2026) | Xiaohong Fang (Fang X) | `iclac_v14_table1_misidentified_cell_line` | ICLAC-00607 (Table 1 HeLa contamination) |

## Detailed L1 Smoking Guns

### C145-H01 — Yanni Ma (Ma Y) (*Nature Cell Biology* 2025, `10.1038/s41556-024-01607-4`)
- **Artifact:** `41556_2024_1607_MOESM20_ESM.xls` :: `Fig.7g (R6:R9) & Fig.7h (R3:R6) + MOESM16/17/18/21 any_position_midpoint` (`<f> = 0`)
- **Metadata:** `BIFF8_xls (0 formulas)` | **Crossref:** Unretracted, zero errata
- **Evidence:** CAMS基础所Yanni Ma*末位通讯（Nat Cell Biol 2025，BIFF8 .xls零公式，Crossref无撤稿无勘误）：MOESM20_ESM.xls中141个两位小数测量值里有47个（33.33%，远超均匀随机期望8%，二项检验P=8.935e-18）以升序相邻键盘小数对{.12,.23,.34,.45,.56,.67,.78,.89}结尾。典型簇如Fig.7g第6行连续出现[1.89, 1.45, 1.67, 1.56, 2.12, 1.89, 1.34, 2.12, 1.45, 1.67]，Fig.7h密集出现[94.12, 92.34, 95.12, 90.12, 89.45, 83.12, 0.78, 80.12, 75.89, 50.34, 41.23, 45.67, 57.12]；同时MOESM16/17/18/21多个面板存在精确算术中点(any_position_midpoint)。

### C145-H02 — Sen Zhang (Zhang S) (*Communications Biology* 2023, `10.1038/s42003-023-05581-9`)
- **Artifact:** `42003_2023_5581_MOESM4_ESM.xlsx` :: `figure1 (Figure1b IL-18: AB15:AB20 [MN+MMF] vs AA15:AA20 [MN+vehicle])` (`<f> = 2`)
- **Metadata:** `creator=治玲 小 / lastModifiedBy=Sen Zhang (mod 2023-10-20)` | **Crossref:** Unretracted, zero errata
- **Evidence:** CAMS药物所Sen Zhang*末位通讯（Commun Biol 2023，core.xml最后修改者即通讯作者Sen Zhang，Crossref无撤稿无勘误）：MOESM4::figure1中Figure1b（IL-18，阳性对照药MN+MMF组Col AB vs 模型组MN+vehicle组Col AA）的6个生物重复全部为AA列乘以同一6位魔术常数0.571617生成，且AB15(<f>AA15*0.571617</f>=2.1627137678167836)与AB16(<f>AA16*0.571617</f>=1.9077476599870575)未粘贴为数值而直接保留活体造假公式，AB17:AB20亦为完全相同倍率0.571617000的粘贴值。

### C145-H03 — Yiqun Geng (Geng Y) (*Nature Communications* 2024, `10.1038/s41467-024-53238-w`)
- **Artifact:** `41467_2024_53238_MOESM8_ESM.xls` :: `Fig.2b (PGAM1 Control Rep1 [C5 R4:R8] == PGM1 Control Rep2 [C15 R4:R8])` (`<f> = 0`)
- **Metadata:** `BIFF8_xls (0 formulas)` | **Crossref:** Unretracted, zero errata
- **Evidence:** CAMS基础所/药物所Yiqun Geng*末位通讯（Nat Commun 2024，BIFF8 .xls零公式，Crossref无撤稿无勘误）：MOESM8::Fig.2b（CETSA热位移实验）中，完全不同的两个代谢酶 PGAM1（磷酸甘油酸变位酶1，Control Rep1 = Col E/C5）与 PGM1（磷酸葡萄糖变位酶1，Control Rep2 = Col O/C15）在全部5个变性温度点（47–67°C，R4:R8）的5/5个6-7位小数读数逐位完全相同：[96.97321, 101.8032, 77.65327, 3.21999, 1.867594]（P<1e-30），而PGM1另两重复及FBP处理组均完全不同；同时PGAM1 Control 52°C亦在C5与C7间重复出现101.8032。

### C145-H04 — Yao Ma (Ma Y, mayao@imm.ac.cn) (*Signal Transduction and Targeted Therapy* 2026, `10.1038/s41392-026-02758-6`)
- **Artifact:** `41392_2026_2758_MOESM2_ESM.xlsx` :: `Figure1 (Fig 1D WT-IgG #1, P4:P9) vs Figure S2 (Fig S2B Vehicle #1, C4:C9)` (`<f> = 0`)
- **Metadata:** `creator=xiduan wei / lastModifiedBy=Administrator (mod 2026-03-27)` | **Crossref:** Unretracted, zero errata
- **Evidence:** CAMS药物所Yao Ma*末位通讯（STTT 2026，mayao@imm.ac.cn，与C145-H01的Yanni Ma为不同PI，零公式<f>=0，Crossref无撤稿无勘误）：MOESM2中，Fig 1D（αPD-L1治疗MC38小鼠肿瘤生长曲线，WT-IgG #1）与独立实验Fig S2B（GSK583联用αPD-1，Vehicle #1）的两组#2小鼠完全不同（排除了共用对照曲线可能），但#1小鼠前5个时间点(Day 0/3/5/7/10)的5/5个7-8位有效数字完全逐位重合：[48.82469, 79.19213, 251.0354, 201.6782, 382.1061]，且第6个时间点(Day 12)精确加+100.0000（649.5134 → 749.5134，完整保留4位小数尾数.5134）。

## Key False-Positive Exonerations (Iron Law #1)

To preserve **0.0% FP**, the following automated alerts were explicitly inspected against raw headers/values and **rejected as benign**:
- **CAS IOZ (`10.1038/s42003-026-10567-4`, He ZQ):** Shared `Gapdh` housekeeping Ct column reused legitimately for `Fabp4` and `Cebpa` on the same plate.
- **CAS IOZ (`10.1186/s13059-026-03949-8`, Wang H):** Live `D2-100`/`E2+100` formulas on integer coordinates (`72919233`/`72919457`) are benign ±100 bp genomic flanking windows.
- **CAS IOZ (`10.1038/s41467-026-68419-y`, Zhang J):** `Mettl3_WT_pvalue` vs `Mettl3_WT_mask` masked-array comparison.
- **CAS IOZ (`10.1186/s12915-023-01680-5`, Yang Q):** Same ontology phenotype terms listed across two enrichment tables.
- **CAS ICCAS (`10.1038/s41467-025-67811-4`, Lin Y) & (`10.1038/s41467-025-58355-8`, Chen CF):** CCD spectrometer wavelength calibration axis (`349.765541 nm...`) and JASCO unit-converted CPL `g_lum` ratio.
- **CAS SIOC (`10.1038/s41467-025-56737-6`, Zhang Y):** `C30 = MAX(Latency_1, Latency_2)` column naturally matches `C29 = Latency_2` whenever `Latency_2 >= Latency_1`.
- **CAS SIOC (`10.1038/s41467-025-61697-y`, Liu N) & (`10.1038/s41467-026-68971-7`, Fang P):** Shared `ENSMUSG` genes and `FUT8-NH125 MD RMSF` reference curve replotted across main & supplementary figures.
- **CAMS IBMS/IMM (`10.1038/s41467-023-38360-5`, He J Excel):** Mass-spec baseline quantization (`.625`/`.627`); Excel graded CLEAN (only `SGC-7901` ICLAC graded L2).
- **CAMS IBMS/IMM (`10.1038/s41392-023-01312-y`, Yu SS):** Calcium imaging `F/F0` 3-dp trace (`33/251 = 13.1%` vs `10%` 1-digit null — benign).
- **CAMS IBMS/IMM (`10.1038/s41556-022-00968-y`, Yu J):** Conservative exoneration of `ED Fig 1a` side-by-side list pending raw gene-label confirmation.
