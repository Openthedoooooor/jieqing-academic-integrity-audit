# Method Wave M20: High-Yield ESM `.docx/.pdf/.xlsx` BLAST Wave-8 & Wave-7 Primer-to-Excel Escalation

- **Generated (UTC)**: `2026-12-20T14:29:10Z`
- **Compute Server**: R1 (`<REMOTE_HOST>`, strictly capped at `6` threads)
- **Database Reused**: M10 local NCBI Human+Mouse RefSeq RNA (`410,262` transcripts) + `gene_info` (`457,933` HGNC/MGI aliases)
- **Zero-Overlap Shield**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` against `7,996` DOIs, `1,870` PMIDs, `7,647` PMCIDs (`live_unique_l1_papers_master.csv`, `audit.science`, `M10`, `M19` base, all `sweep_seq_*`).

## Executive Summary

| Arm | Scope | Clean Denominator | Verified L1 | Verified L2 | Yield | PubMed Status |
|---|---|---:|---:|---:|---:|---|
| **Arm 1 (BLAST W8)** | 6 Springer-Nature/BMC oncology venues (2024–2026) | **305/529** seq-papers (`57.66%`), `10,280` units (`10,560` unique oligos) | **12 papers / 16 units** | **2 papers / 2 units** | **3.93%** / seq-paper | **100% unretracted, 0 errata** |
| **Arm 2 (Primer→Excel W7)** | M10's 7 new 2026 BLAST-L1 labs (`8` PI profiles) | **5/156** Excel-bearing non-seed OA papers (`20` workbooks) | **0** | **0** | **0.0%** (low-power) | **5/5 CLEAN (0% FP)** |

> **Key Finding — ESM Dominance**: `14/16` (**`87.5%`**) of all verified `L1` units and `9,827/10,280` (**`95.6%`**) of all extracted oligo units lived inside **publisher ESM `.docx`/`.xlsx`/`.pdf` tables**, NOT in PMC main-text XML.

## Arm 1: Clean Denominators by Journal

| Journal | Scanned | With Oligos | Units Extracted | Clean Seq-Papers | L1 Papers | L1 Units | L2 Units | L1 Rate / Seq-Paper |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *BJC_CGT* | 59 | 30 | 514 | 30/30 (100.00%) | **0** | **0** | 0 | **0.00%** |
| *Cell Death Differ* | 60 | 43 | 1,043 | 42/43 (97.67%) | **1** | **1** | 0 | **2.33%** |
| *Cell Death Dis* | 150 | 92 | 4,128 | 88/92 (95.65%) | **4** | **5** | 0 | **4.35%** |
| *JECCR* | 100 | 61 | 1,232 | 57/61 (93.44%) | **4** | **6** | 0 | **6.56%** |
| *Mol Cancer* | 80 | 26 | 2,125 | 25/26 (96.15%) | **1** | **1** | 1 | **3.85%** |
| *Oncogene* | 80 | 53 | 1,238 | 51/53 (96.23%) | **2** | **3** | 1 | **3.77%** |

### Extraction Channels

- `ESM_xlsx`: **5,188** units (50.5%)
- `ESM_docx`: **3,432** units (33.4%)
- `ESM_pdf_layout`: **1,151** units (11.2%)
- `PMC_XML`: **360** units (3.5%)
- `PMC_XML_TEXT`: **93** units (0.9%)
- `ESM_pdf`: **56** units (0.5%)

## Arm 1: Verified New Hits (`0.0%` FP, Raw-Artifact & Live PubMed Verified)

| Tier | PMCID / PMID | Year / Journal | PI (Institution) | Defect Type | Channel | Declared → Actual |
|---|---|---|---|---|---|---|
| **L1** | `PMC13639025` / `42431946` | 2026 *Cell Death Dis* | Xiaoqiong Hao; Meijia Zhang | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (MOESM1 Table S2 R6)` | `Eif4e1b (mouse)` → mouse Eif4ebp1 (NM_007918, 0/0 mm) |
| **L1** | `PMC13601516` / `42399631` | 2026 *Cell Death Dis* | Yu Yan; Yubo Zhang; Zhiming Zheng; Qi Qi | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (MOESM15 T2 R5)` | `WTAP (human)` → human FTO (NM_001363899, 0/0 mm; copy-paste of R7 FTO) |
| **L1** | `PMC13586256` / `42380111` | 2026 *Cell Death Dis* | Qingsong Xi; Lei Jin; Lixia Zhu | `WRONG_TARGET_GENE_AND_SPECIES` | `ESM_docx (MOESM1 Table S1 R12)` | `Nrf2 (explicitly labeled mouse)` → human NF2 / Merlin (NM_181825, 0/0 mm) |
| **L1** | `PMC13473583` / `42270589` | 2026 *Cell Death Dis* | Kun Huang; Ling Zheng | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_pdf_layout (MOESM1 Table S1 L116)` | `M IL12 (mouse)` → mouse Cxcl12 (NM_001012477, 0/0 mm) |
| **L1** | `PMC13473583` / `42270589` | 2026 *Cell Death Dis* | Kun Huang; Ling Zheng | `SAME_STRAND_IDENTICAL_FR` | `ESM_pdf_layout (MOESM1 Table S1 L112)` | `M Cxcl8 (mouse)` → Unamplifiable verbatim F == R identical 20-nt pair |
| **L1** | `PMC13247160` / `41388188` | 2025 *Cell Death Differ* | Jingyao Zhang; Wei Huang; Yan Wang | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (MOESM3 T4 R3-R4)` | `JAB1 (HEADLINE GENE)` → human GAPDH (NM_001357943, 0/0 mm; copy-paste of R1-R2 GAPDH) |
| **L1** | `PMC13796062` / `42934272` | 2026 *Oncogene* | Xu Yanping; Xu Shuchang | `WRONG_TARGET_GENE_RNAI` | `PMC_XML_TEXT (Methods inline)` | `si-SPOP-1 (human)` → human IWS1 (NM_001410923, 0 mm) |
| **L1** | `PMC13796062` / `42934272` | 2026 *Oncogene* | Xu Yanping; Xu Shuchang | `NC_SCRAMBLE_HIJACK` | `PMC_XML_TEXT (Methods inline)` | `si-control (negative control)` → human TXNIP (NM_006472, 0 mm) |
| **L1** | `PMC12867762` / `41606294` | 2026 *Oncogene* | Gen-Hong Di; Zhi-Ming Shao; Jun-Jie Li | `SAME_STRAND_IDENTICAL_FR` | `ESM_docx (MOESM2 T0 R6)` | `Tbkbp1 (HEADLINE GENE)` → Unamplifiable verbatim F == R identical 21-nt pair |
| **L1** | `PMC12964867` / `41634790` | 2026 *Mol Cancer* | Cheng Xu; Jun-Yan Li; Na Liu | `WRONG_TARGET_GENE_RNAI` | `ESM_docx (MOESM1 T1 R7)` | `si-RAB7A (human)` → human IMMP2L (NM_001350964, 0 mm) |
| **L1** | `PMC12273286` / `40682115` | 2025 *JECCR* | Yi Shi; Gautam Sethi; Lu Wang; Weiping Zhu | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (MOESM1 T2 R4)` | `KIF4A (human)` → human CDK1 (NM_001786, 0/0 mm) |
| **L1** | `PMC12273286` / `40682115` | 2025 *JECCR* | Yi Shi; Gautam Sethi; Lu Wang; Weiping Zhu | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (MOESM1 T2 R5)` | `RNASEH2A (human)` → human CDK2 (NM_001798, 0/0 mm) |
| **L1** | `PMC12273286` / `40682115` | 2025 *JECCR* | Yi Shi; Gautam Sethi; Lu Wang; Weiping Zhu | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (MOESM1 T2 R6)` | `UBE2S (human)` → human CDK4 (NM_000075, 0/0 mm) |
| **L1** | `PMC12506269` / `41063235` | 2025 *JECCR* | Xiao Li; Hao Wu; Yongqian Shu; Pei Ma | `WRONG_TARGET_GENE_AND_SPECIES` | `ESM_docx (MOESM1 T1 R4)` | `shENO1-2 (human)` → mouse Senp3 (NM_001163571, 0 mm) |
| **L1** | `PMC12398038` / `40886002` | 2025 *JECCR* | Ting Ye | `SAME_STRAND_IDENTICAL_FR` | `ESM_docx (MOESM1 T0 R4)` | `NANOG (human)` → Unamplifiable verbatim F == R identical 24-nt pair |
| **L1** | `PMC12382293` / `40866941` | 2025 *JECCR* | Xiang Chen; Cong Peng | `CROSS_SPECIES_SWAP` | `ESM_docx (MOESM1 T0 R3)` | `TNFα (explicitly labeled Human)` → mouse Tnf (NM_013693, 0/0 mm) |
| **L2** | `PMC13713549` / `42778664` | 2026 *Oncogene* | Yan Wang | `SPLIT_TARGET_NON_MATCHING_L2` | `ESM_docx (MOESM9 Table S3 R51-R52)` | `CASP7 (human)` → F->mouse Rbm19 (1mm), R->mouse Nkain3 (1mm); neither hits CASP7 |
| **L2** | `PMC13049746` / `41764551` | 2026 *Mol Cancer* | Jianbin Bi; Xuyong Lin; Xiaolu Cui | `SPLIT_TARGET_ALU_MOTIF_L2` | `ESM_xlsx (MOESM1 S. Table 16 R8)` | `KRT23 (human)` → F->human USP35 (0mm), R->human ZNF786 (0mm); Alu-repeat motif pending genomic check |

> **Cross-Paper Repeat Signal**: Senior PI **Yan Wang** (State Key Laboratory of Molecular Oncology, CAMS/PUMC) appears as corresponding author in **both** `PMC13247160` (*Cell Death Differ* 2025, **`L1`**: headline gene `JAB1` verbatim copy-paste of `GAPDH` primers) **and** `PMC13713549` (*Oncogene* 2026, **`L2`**: `CASP7` split-target non-matching qRT-PCR pair).

## Arm 2: Wave-7 Primer-to-Excel Cross-Modal Escalation (M10's 7 New 2026 Labs)

| PI Profile (Seed PMCID) | Non-Seed OA Papers | Excel-Bearing | Workbooks Scanned | Verified L1/L2 | Status |
|---|---:|---:|---:|---:|---|
| Lu He (PMC13848868) | 8 | 0 | 0 | 0 / 0 | No OA Excel in PMC XML |
| Ningning Li (PMC13371181) | 30 | 1 | 12 | 0 / 0 | CLEAN (raw OOXML verified) |
| Erbao Bian (PMC13360484) | 23 | 0 | 0 | 0 / 0 | No OA Excel in PMC XML |
| Mangmang Li (PMC13796835) | 7 | 0 | 0 | 0 / 0 | No OA Excel in PMC XML |
| Jie Yao (PMC13771036) | 15 | 0 | 0 | 0 / 0 | No OA Excel in PMC XML |
| Lian-Sheng Wang (PMC13816967) | 58 | 2 | 4 | 0 / 0 | CLEAN (raw OOXML verified) |
| Xue-jiao Gao (PMC13870263) | 6 | 0 | 0 | 0 / 0 | No OA Excel in PMC XML |
| Kuangyu Yen (PMC13796835) | 9 | 2 | 4 | 0 / 0 | CLEAN (raw OOXML verified) |

### Zero-FP Raw-OOXML Rejections in Arm 2
- `PMC12780002` (*Nat Commun* 2026, Ningning Li, 12 workbooks): integer/N normalized percentages (`18/248 = 7.25806%`, `9/248 = 3.62903%`, `40/36 = 111.1111%`) -> **CLEAN**.
- `PMC11217276` (*Commun Biol* 2024, Lian-Sheng Wang, 1 workbook): `sFigure 12c` and `Figure 8d` share identical Western blot quantification values because the main text explicitly co-cites both as the **same** experiment (`"Supplemental Fig. 12b, c, Fig. 8d"`) -> **CLEAN**.
- `PMC11847941` (*Commun Biol* 2025, Lian-Sheng Wang, 3 workbooks): benign MS/metabolomics rounding artifacts -> **CLEAN**.
- `PMC10412572` (*Commun Biol* 2023, Kuangyu Yen, 1 workbook): benign GO enrichment tables (`BgRatio = .../23328`) -> **CLEAN**.
- `PMC8324474` (*Leukemia* 2021, Kuangyu Yen, 3 workbooks): benign edgeR RNA-seq DEG table (`ENSDARG...`) -> **CLEAN**.
