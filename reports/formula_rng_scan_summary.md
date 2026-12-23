# Formula-Leak, RNG-Fabrication & Synthetic-Omics Forensic Scan Summary

- **Generated**: 2026-12-15 17:07 UTC (Agent 11 — Exclusive R2 Server Forensic Pipeline)
- **Self-Test Validation Suite**: **9/9 PASSED**, False Positives = **`0`** (covers F1 RNG, F2a–d, F3, F4a/b/c, F5 SEQ6, F6 Sym-Triplicate, S1a–c, S2a–b, S3a–b + clean biological Excel, smooth FRAP, NB RNA-seq, synthetic & real SRA FASTQ controls)
- **Live Real Corpus Audited on R2**: **`981` real files** (full formula + post-paste + omics sweep in `804.79s`) + **`1001` real `.xlsx` workbooks** (dedicated `F5_SEQ6` + `F6_SYM_TRIPLICATE` sweep in `65.83s`)
- **Total Real Excel Formulas Audited**: **`74,099` formulas** (`0` direct RNG leaks `=RAND`/`=RANDBETWEEN`/`=RANDARRAY`/`=NORM.INV`; `0` cached-value overrides; `0` stat-formula tweaks; `2` external workbook path leaks)
- **Verified High-Confidence Outcomes**:
  - **Confirmed L1 Smoking Guns**: **3 papers** (**2 brand-new live discoveries** — *Nature Aging* 2026 NSFC Jieqing `PMC12823430` & *Nature* 2022 `10.1038/s41586-022-04782-2` — plus **1 benchmark reproduction** of *Nature* 2025 `PMC12074999`)
  - **Verified L2 Structural & Provenance Leaks**: **2** external workbook path leaks (`F2c`), **2** hidden worksheets carrying numeric payloads (`F3_HIDDEN_SHEET`), **11** AutoFiltered hidden-row numeric sheets (`F3_HIDDEN_ROWS_COLS`), **1** derived constant-offset review item (`Figure 5c` `-976 mg`)
  - **Verified INFO Provenance Clues**: **5** sheets/CSVs with Excel date-mangled gene symbols (`S2b`: `1-Sep`..`12-Sep`, `2-Mar`..`9-Mar`)
  - **Real NSFC Jieqing GEO Expression Matrices & SRA FASTQ**: **15/15** GEO matrices clean (`0` L1/L2); **2/2** real SRA FASTQ samples clean (`0` L1/L2)

## 1. Self-Test Validation Metrics (All Detectors + Clean Controls)

| Test Case | Status | Detectors Fired / Key Verification Metrics |
|---|---|---|
| `POS_F1_F2_F3_Excel_Formulas_Hidden_Comments_Cache` | **PASS** | `F3_COMMENT`×1, `F3_HIDDEN_SHEET`×1, `F1_RNG_FORMULA`×4, `F2a_PERTURB_FORMULA`×4, `F2b_STAT_TWEAK`×2, `F2c_EXT_LINK`×1, `F2d_CACHE_MISMATCH`×1 |
| `POS_F4_F5_F6_Jitter_Grid_CV_RowOffset_SEQ6_SymTrip` | **PASS** | `F6_SYM_TRIPLICATE_OFFSET`×2, `F5_SEQ6_KEYBOARD_RUN`×1, `F4a_JITTER_CLONE`×4, `F4b_CONSTANT_CV`×1, `F4c_CONST_OFFSET_CLONE`×1 |
| `NEG_Clean_Biological_Excel_Zero_FP` | **PASS** | Whitelisted `105` benign formulas + smooth FRAP control; FP=`0` |
| `POS_RNAseq_JitterClone_ExactClone_Poisson_DateGenes` | **PASS** | `S2b_EXCEL_DATE_GENE`×1, `S1b_JITTER_CLONE`×1, `S1c_POISSON_VIOLATION`×1, `S1a_EXACT_CLONE`×1 |
| `POS_RNAseq_Synthetic_Uniform_CountTable` | **PASS** | `S2a_SYNTHETIC_DIST`×1 |
| `NEG_Clean_RNAseq_NB_Matrix_Zero_FP` | **PASS** | FP=`0` |
| `POS_Synthetic_RNG_FASTQ` | **PASS** | `S3a_FLAT_PHRED`×1, `S3b_UNIFORM_SEQ`×1 |
| `NEG_Clean_Illumina_FASTQ_Zero_FP` | **PASS** | 5'Q=`34.487` → 3'Q=`26.929`, 4-mer H=`0.9792`, CpG O/E=`0.4951`, FP=`0` |
| `NEG_Real_SRA_FASTQ_Zero_FP` | **PASS** | 5'Q=`36.297` → 3'Q=`19.685`, 4-mer H=`0.98111`, CpG O/E=`1.0736`, FP=`0` |

## 2. Live R2 Corpus Breakdown (981 Full-Scan Files / 1,001 F5+F6 `.xlsx` Files)

| Cohort | Files (Full Scan) | Scope |
|---|---:|---|
| `benchmarks` | 19 | PMC12074999 & benchmark mirrors (read-only) |
| `benchmarks_real` | 25 | Nature 2025 Case 1 Source Data benchmark (read-only) |
| `cohort_jieqing` | 227 | NSFC Jieqing Wave-1 verified Excel/CSV/TSV supplements across 46 papers (Agent 7, read-only) |
| `cohort_sourcedata` | 593 | Live Nature & Nature-portfolio Source Data `.xlsx` (Agent 8 Waves 1–2, read-only) |
| `harvested_geo_matrices` | 15 | Freshly harvested NCBI GEO RNA-seq/ATAC-seq expression matrices linked to NSFC Jieqing PMIDs (Agent 11) |
| `harvested_jieqing_supp` | 100 | Freshly harvested NSFC Jieqing (`3YY25*`/`8YY25*`) Springer Nature `.xlsx` supplements (Agent 11) |
| `live_sra_sample` | 2 | Real NCBI SRA Illumina FASTQ samples (`SRR1734988`, read-only control) |

## 3. Confirmed L1 Smoking Guns (100% Manually Verified Against Raw Cells)

### L1-NEW-01 — NEW LIVE DISCOVERY (NSFC JIEQING)
- **Paper**: Nature Aging (2026) | DOI: 10.1038/s43587-025-01028-4 | PMC12823430 | PMID: 41419665 | NSFC Jieqing: 82325017
- **Detector**: `F4c_CONST_OFFSET_CLONE (Horizontal Row-Oriented)`
- **Exact File(s) & Sheet(s)**: `43587_2025_1028_MOESM15_ESM.xlsx (Extended Data Fig. 1b, 1d, 1e) & 43587_2025_1028_MOESM16_ESM.xlsx (Extended Data Fig. 2f)`
- **Verified Raw Evidence**: 33 exact horizontal row-offset and row-duplication pairs across 4 sheets in 2 Source Data workbooks (docProps created 2015-06-05 template, modified 2025-10-25, 0 formulas — Paste-Values): (1) ED Fig. 1e (Male 11m Morris Water Maze): Row 52 (PS1/STD day 4) vs Row 59 (PS1/BRD day 4) swimming distance differs by EXACT -92.572 cm to 3 decimal places across ALL 15/15 independent mice (338.533->245.961, 431.361->338.789, 273.957->181.385...); corresponding escape latency Row 21 vs Row 28 differs by EXACT -9.40 s across 15/15 mice (36.3->26.9, 45.5->36.1...); Row 45 (C57/BRD day 4) vs Row 52 (PS1/STD day 4) differs by EXACT +99.680 cm across 14/15 mice (+10.60 s latency). (2) ED Fig. 1d (Male 8m MWM): Row 11 (C57/BRD day 1) vs Row 18 (PS1/STD day 1) differs by EXACT -5.70 s across 14/15 mice; swimming distance Row 42 vs Row 49 differs by EXACT +80.087 cm across 14/15 mice (741.874->821.961, 577.407->657.494...); Row 54 (day 6) vs Row 60 (day 5) differs by EXACT +2.009 cm across 13/15 mice. (3) ED Fig. 1b (Male Body Weight): 19 constant-offset row pairs including C57/BRD month 7 vs month 9 (+3.00 g exact in 16/18 mice), PS1/STD month 3 vs month 4 (+1.80 g exact in 16/18 mice), C57/STD month 6 vs PS1/STD month 6 (-0.10 g exact in 14/18 mice). (4) MOESM16 ED Fig. 2f: Row 15 vs Row 22 (day 5 latency) 100% identical across 11/11 mice; Row 46 vs Row 53 (day 5 distance) differs by EXACT +17.000 cm to 3 decimal places across ALL 11/11 mice (177.737->194.737, 267.538->284.538...).

### L1-NEW-02 — NEW LIVE DISCOVERY (NATURE 2022)
- **Paper**: Nature (2022) | DOI: 10.1038/s41586-022-04782-2
- **Detector**: `S1a_EXACT_CLONE (3-Column Block Verbatim Duplication)`
- **Exact File(s) & Sheet(s)**: `41586_2022_4782_MOESM7_ESM.xlsx (Sheet '5d': False Alarms neural traces)`
- **Verified Raw Evidence**: Three-column block (MC 12, MC 13, MC 14) is duplicated verbatim into (MC 15, MC 16, MC 17) across ALL 102 six-decimal floating-point timepoints (t = -1.00s to +4.05s): MC 12 == MC 15 (0.077312, 0.017722, 0.161818, 0.117979...), MC 13 == MC 16 (0.069108, 0.081853, 0.073013, 0.076836...), MC 14 == MC 17 (0.156194, 0.126869, 0.022758, 0.098216...). 100.0% exact identity across 306 continuous six-decimal measurements (requires erratum/investigation: copy-paste error or session reuse).

### L1-BENCH-01 — BENCHMARK REPRODUCTION (NATURE 2025)
- **Paper**: Nature (2025) | DOI: 10.1038/s41586-025-08835-y | PMC12074999 (Case 1 Benchmark)
- **Detector**: `S1a_EXACT_CLONE (Cross-Genotype & Within-Group Replicate Duplication)`
- **Exact File(s) & Sheet(s)**: `41586_2025_8835_MOESM9_ESM.xlsx (Sheet 'd') & 2023-12-22794B-Source Data Supplementary Figure 11.xlsx (Sheet 'g')`
- **Verified Raw Evidence**: Independently detected TWO exact duplications in the Nature 2025 Case 1 benchmark: (1) MOESM9 Sheet 'd': distinct genotypes WT+/+ vs 2ND+/- are 100.0% identical across all 203 rows ([19, 16, 17, 18, 18, 20, 22, 21...]); (2) Supp Fig 11 Sheet 'g' (group H1.4-KO+RRR): Excel cols AC vs AD (replicates 4 & 5) are 100.0% identical across all 57 five-decimal FRAP float values (95.25223, 96.83482, 96.24135, 97.82394, 95.54896, 98.02176...).

## 4. Verified L2 Structural Leaks & Provenance Findings (Not Fraud Proof Alone)

| Detector | Cohort / Paper | File | Exact Location | Verified Details |
|---|---|---|---|---|
| `F2c_EXT_LINK` | cohort_jieqing (STTT 2021, PMC8116522, NSFC 31825008) | `41392_2021_614_MOESM4_ESM.xlsx` | `xl/externalLinks/_rels/externalLink1.xml.rels + sheet1!D3:D90 (88 live VLOOKUP formulas)` | Embedded external local Windows WeChat file path: file:///C:\Users\liuyongfeng\Documents\WeChat Files\wxid_pvg3e5iamr8y11\FileStorage\File\2020-08\sum_kraken_stat_20200818.xlsx |
| `F2c_EXT_LINK` | cohort_sourcedata (Nature Microbiology 2020, 10.1038/s41564-020-0700-6) | `41564_2020_700_MOESM22_ESM.xlsx` | `xl/externalLinks/_rels/externalLink1.xml.rels` | Embedded external local macOS Desktop path: /Users/xxl/Desktop/PT的文章20191125/八号楼 Ntpase/NTPase & PT 05042018.xlsx (creator='xxl'). |
| `F3_HIDDEN_SHEET` | cohort_sourcedata (Nature 2020, 10.1038/s41586-020-2223-y) | `41586_2020_2223_MOESM7_ESM.xlsx` | `Hidden sheet 'Extended' (state='hidden')` | Hidden worksheet contains 808 numeric cells and 190 live formulas (=D5/2 serial dilutions for TDZD-8 Triton X-100 assay). |
| `F3_HIDDEN_SHEET` | cohort_sourcedata (Nature 2023, 10.1038/s41586-023-06332-w) | `41586_2023_6332_MOESM5_ESM.xlsx` | `Hidden sheet 'Fig. 4g' (state='hidden'; visible sheet is 'Fig. 1c')` | Hidden worksheet contains 21 numeric ΔTm (°C) replicate measurements across 7 constructs (WT, R83A, Q84A, R91A, R182A, I186A, E190A). |
| `F4c_CONST_OFFSET_CLONE (L2 Review)` | cohort_sourcedata (Nature Communications 2024, 10.1038/s41467-024-50754-7) | `41467_2024_50754_MOESM9_ESM.xlsx` | `Sheet 'Figure 5c' (12 weeks WT & PD-1-/- Liver weight vs Lesion weight)` | Every 12-week mouse has Lesion weight (mg) = Liver weight (mg) - 976 exactly (10/10 WT & 11/11 PD-1-/-). Likely a derived estimate subtracting mean normal liver weight (976 mg); flagged L2 for Methods verification. |

### 4.1 Excel Date-Mangled Gene Symbols (`S2b_EXCEL_DATE_GENE` — Manual Excel Editing Provenance)

| # | Cohort | File | Scope | Mangled Gene Symbols |
|---:|---|---|---|---|
| 1 | `cohort_sourcedata` | `10.1038_s41586-023-06428-3/41586_2023_6428_MOESM6_ESM.xlsx` | `Fig. 4c` | `10-Sep` |
| 2 | `cohort_sourcedata` | `10.1038_s41586-023-06428-3/41586_2023_6428_MOESM6_ESM.xlsx` | `Fig. 4e` | `10-Sep` |
| 3 | `cohort_sourcedata` | `10.1038_s41586-023-06428-3/41586_2023_6428_MOESM7_ESM.xlsx` | `Fig. 5b` | `1-Sep`, `12-Sep`, `2-Mar`, `2-Sep`, `3-Sep`, `8-Mar`, `9-Mar` |
| 4 | `cohort_jieqing` | `suppl/41467_2025_67246_MOESM3_ESM.csv` | `(matrix)` | `5-Mar` |
| 5 | `cohort_jieqing` | `suppl/41467_2025_67246_MOESM4_ESM.csv` | `(matrix)` | `1-Sep`, `11-Sep`, `2-Mar`, `7-Sep`, `8-Mar` |

### 4.2 Hidden-Row Numeric Payloads (`F3_HIDDEN_ROWS_COLS` — 11 Sheets, Primarily Active AutoFilters)

| # | Cohort | File | Sheet | Summary |
|---:|---|---|---|---|
| 1 | `cohort_sourcedata` | `10.1038_s41586-020-2037-y/41586_2020_2037_MOESM8_ESM.xlsx` | `Figure 2a` | Sheet 'Figure 2a' hides 1280 numeric payload cells in hidden rows/columns |
| 2 | `cohort_sourcedata` | `10.1038_s41587-025-02685-x/41587_2025_2685_MOESM7_ESM.xlsx` | `Fig. 3e` | Sheet 'Fig. 3e' hides 2016 numeric payload cells in hidden rows/columns |
| 3 | `cohort_jieqing` | `suppl/41422_2025_1080_MOESM4_ESM.xlsx` | `sheet1` | Sheet 'sheet1' hides 11502 numeric payload cells in hidden rows/columns |
| 4 | `cohort_jieqing` | `suppl/44318_2025_465_MOESM3_ESM.xlsx` | `Sheet1` | Sheet 'Sheet1' hides 126185 numeric payload cells in hidden rows/columns |
| 5 | `cohort_jieqing` | `suppl/44318_2025_465_MOESM4_ESM.xlsx` | `Sheet1` | Sheet 'Sheet1' hides 14720 numeric payload cells in hidden rows/columns |
| 6 | `cohort_jieqing` | `suppl/41467_2024_44772_MOESM5_ESM.xlsx` | `Sheet1` | Sheet 'Sheet1' hides 74321 numeric payload cells in hidden rows/columns |
| 7 | `harvested_jieqing_supp` | `10.1038_s43587-025-01026-6/43587_2025_1026_MOESM6_ESM.xlsx` | `Site_quant Normalized(>0.75)` | Sheet 'Site_quant Normalized(>0.75)' hides 153482 numeric payload cells in hidden rows/columns |
| 8 | `harvested_jieqing_supp` | `10.1038_s43587-025-01026-6/43587_2025_1026_MOESM6_ESM.xlsx` | `Site_quant` | Sheet 'Site_quant' hides 111300 numeric payload cells in hidden rows/columns |
| 9 | `harvested_jieqing_supp` | `10.1038_s43587-025-01026-6/43587_2025_1026_MOESM6_ESM.xlsx` | `Differental site (p<0.05)` | Sheet 'Differental site (p<0.05)' hides 315 numeric payload cells in hidden rows/columns |
| 10 | `harvested_jieqing_supp` | `10.1038_s43018-025-01058-2/43018_2025_1058_MOESM7_ESM.xlsx` | `3c` | Sheet '3c' hides 108 numeric payload cells in hidden rows/columns |
| 11 | `harvested_jieqing_supp` | `10.1038_s41551-025-01561-y/41551_2025_1561_MOESM6_ESM.xlsx` | `Sheet1` | Sheet 'Sheet1' hides 410 numeric payload cells in hidden rows/columns |

## 5. Real NSFC Jieqing GEO Expression Matrices Audited (15/15 Clean)

| # | GEO Series / File | Features | Samples | Scale | Pairs Checked | L1 / L2 |
|---:|---|---:|---:|---|---:|---|
| 1 | `GSE298700/GSE298700_TPM_mast_cell_samples.txt.gz` | 15,000 | 24 | `linear_expr` | 276 | `0 / 0` |
| 2 | `GSE298699/GSE298699_TPM_PCMC_sample.txt.gz` | 15,000 | 18 | `linear_expr` | 153 | `0 / 0` |
| 3 | `GSE283081/GSE283081_Expression_Gene.xlsx` | 11,670 | 6 | `linear_expr` | 15 | `0 / 0` |
| 4 | `GSE298702/GSE298702_RPM_ATAC_sample.txt.gz` | 15,000 | 6 | `linear_expr` | 15 | `0 / 0` |
| 5 | `GSE298703/GSE298703_TPM_peritoneal_sample.txt.gz` | 15,000 | 6 | `linear_expr` | 15 | `0 / 0` |
| 6 | `GSE311128/GSE311128_gene_expression-1.txt.gz` | 15,000 | 8 | `linear_expr` | 28 | `0 / 0` |
| 7 | `GSE311128/GSE311128_gene_expression-2.txt.gz` | 15,000 | 16 | `linear_expr` | 120 | `0 / 0` |
| 8 | `GSE283083/GSE283083_circRNA_reads_count.xlsx` | 0 | 0 | `parsed` | 0 | `0 / 0` |
| 9 | `GSE301783/GSE301783_A549-expression-matrix.txt.gz` | 15,000 | 9 | `raw_counts` | 36 | `0 / 0` |
| 10 | `GSE263864/GSE263864_raw-counts.txt.gz` | 9,126 | 5 | `linear_expr` | 10 | `0 / 0` |
| 11 | `GSE311125/GSE311125_summary.gene_count.txt.gz` | 15,000 | 10 | `raw_counts` | 45 | `0 / 0` |
| 12 | `GSE292106/GSE292106_readcount.txt.gz` | 15,000 | 9 | `raw_counts` | 36 | `0 / 0` |
| 13 | `GSE308198/GSE308198_gene_sample_FPKM.txt.gz` | 15,000 | 9 | `linear_expr` | 36 | `0 / 0` |
| 14 | `GSE275892/GSE275892_allgenes.txt.gz` | 15,000 | 8 | `linear_expr` | 28 | `0 / 0` |
| 15 | `GSE311131/GSE311131_gene_expression.txt.gz` | 15,000 | 18 | `linear_expr` | 153 | `0 / 0` |

## 6. Scientific Integrity Audit Trail — Manually Audited & Cleared Benign Alerts

Every high-scoring automated alert outside Section 3 was manually verified against raw workbook cells before reporting, preventing false accusations:

| Detector | Flagged Target | Raw-Cell Verification & Clearance Reason |
|---|---|---|
| `F5_SEQ6_KEYBOARD_RUN` | `41564_2020_700_MOESM22_ESM.xlsx (Sheet3, p=9.61e-15)` | CLEARED BENIGN (Number-Theory Trap!): Every value is an exact rational k/162 (e.g. 25/162 = 0.154321, 74/162 = 0.456790, 448/162 = 2.765432) from 3-decimal OD620 readings divided by 0.0162 standard-curve factor. Multiples of 1/(2*81) inherently generate cyclic 6-digit runs; rational-162 guard added to detector. |
| `F6_SYM_TRIPLICATE_OFFSET` | `41467_2025_64212_MOESM4_ESM.xlsx (Fig. 3G, 35/35 rows)` | CLEARED BENIGN: Columns B:D are DESeq2 (BaseMean_DESeq2, BaseMean_control, BaseMean_case) where BaseMean = (control+case)/2 by definition. |
| `F6_SYM_TRIPLICATE_OFFSET` | `43587_2025_1028_MOESM14_ESM.xlsx (Fig. 7f, rows 88:90)` | CLEARED BENIGN: 16-bit ADC electrophysiology trace quantization steps (δ = 0.061035 = 1000/16384 = 2^-4). (Note: MOESM15 & MOESM16 of the SAME paper are confirmed L1 smoking guns!) |
| `F6_SYM_TRIPLICATE_OFFSET` | `41556_2025_1610_MOESM19_ESM.xlsx (ED Fig. 6e) & 41467_2026_80360_MOESM4_ESM.xlsx (Supp Fig. 23)` | CLEARED BENIGN: Integer-count normalization (100/194 = 0.51546%) and linear CV scan-rate physics (40/60/80/100 mV/s, I = C*v). |
| `F2a_PERTURB_FORMULA` | `41586_2024_8225_MOESM8_ESM.xlsx (ED Fig. 7d/7f) & MOESM7 (ED Fig. 6i)` | CLEARED BENIGN: Manual qPCR ddCt = dCt - 10.61 (where Average dCt Control = 10.6125) and ChIP-qPCR IgG subtraction / % Input normalization. |
| `F2a_PERTURB_FORMULA` | `41467_2026_71681_MOESM16_ESM.xlsx (Figure 3, 42,801 formulas)` | CLEARED BENIGN: Stacked GC-MS/HPLC chromatogram vertical plotting offsets (+1000, +10000). |
| `F2a_PERTURB_FORMULA` | `41564_2025_2236_MOESM7_ESM.xlsx (Fig.4e) & 41467_2025_55903_MOESM4_ESM.xlsx` | CLEARED BENIGN: Group cell-count normalization (mg/10^5 cells: E3/3.99, E9/5.34) and 15-aa signal-peptide residue offset (=A2-15). |
| `S1a_EXACT_CLONE` | `41467_2026_78104_MOESM5_ESM.xlsx (Supp Fig. 17) & 43587_2022_186_MOESM9_ESM.xlsx (Fig 3g)` | CLEARED BENIGN: EIS Nyquist curves at 0K/100K replotted across composition vs temperature panels; shared APOE-FLAG control column placed next to two t-test panels. |
| `S1a_EXACT_CLONE` | `PMC11733290 (*_count vs *_norm), 43587_2025_1026_MOESM4 (# Peptides), 41418_2025_1582_MOESM6 (MH+ vs Theo. MH+), PMC13558771 (st vs ed)` | CLEARED BENIGN: Raw vs CPM-normalized same sample, Proteome Discoverer single-engine duplicate, MS mass accuracy (5 ppm), and 20bp sgRNA start/end coordinates. |
| `S2a_SYNTHETIC_DIST` | `PMC7289932 / 12284_2020_393_MOESM2_ESM.xlsx (Table S2)` | CLEARED BENIGN: Non-omics DSC starch gelatinization temperature table (To/Tp/Tc °C across 440 rice germplasms, tight ~65-82°C physical range). |
