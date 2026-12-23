# Cluster C172 — China Big-4 Double-First-Class TCM Universities Quartet Ring-3 Benchmark

- **Compute host**: R2 (`~/audit_C172_tcm_big4/`, max 6 threads)
- **Design**: Strict Ring-3 unbiased baseline (`1 paper / distinct primary-last PI`, `n = 20` each × 4 universities = **`80` unique OA papers**, 2021–2026)
- **Exclusions**: `8,489` DOIs / `2,416` PMIDs / `7,904` PMCIDs (`194` source files, incl. `live_unique_l1_papers_master.csv`, `audit.science`, M11, C166)
- **Zero-overlap & hospital-dedup assertions**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmc_overlap = 0`, `dup_within_c172 = 0`, **`gdphcm_leak_in_GZUCM = 0` (`58` GDPHCM excluded)**, **`jsphcm_leak_in_NJUCM = 0` (`23` JSPHCM excluded)**
- **Live status verification**: All 14 candidate papers verified via PubMed `esummary` + Crossref API (`0` retracted, `0` errata/corrigenda).

## Executive Summary & Per-University Denominators

| Hub | University | Papers (`n`) | XML OK | Open-XLSX | WBs | Auto Cand. | FP Rej. | **L1** | **L2** | **CLEAN (%)** |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C172_BUCM` | 北京中医药大学 (BUCM) | 20 | 19 | 3 | 3 | 4 | 4 | **0** | **0** | **20/20 (100.0%)** |
| `C172_SHUTCM` | 上海中医药大学 (SHUTCM) | 20 | 18 | 3 | 3 | 5 | 3 | **1** | **1** | **18/20 (90.0%)** |
| `C172_GZUCM` | 广州中医药大学 (GZUCM) | 20 | 19 | 5 | 5 | 4 | 4 | **0** | **0** | **20/20 (100.0%)** |
| `C172_NJUCM` | 南京中医药大学 (NJUCM) | 20 | 20 | 2 | 17 | 1 | 1 | **0** | **0** | **20/20 (100.0%)** |
| **TOTAL** | **Big-4 TCM Quartet** | **80** | **76** | **13** | **28** | **14** | **12** | **1** | **1** | **78/80 (97.5%)** |

### Modality Breakdown
- **Source Data Excel**: `1/13` open-XLSX papers (**7.7%**) `L1` (`0/3` BUCM, `1/3` SHUTCM, `0/5` GZUCM, `0/2` NJUCM); `28` total workbooks scanned (`2` archives unpacked, `16` nested `.xlsx` rescued).
- **Closed-Form Clinical XML + Within-Paper Row Cloning**: `0/76` (**0.0%**) verified `L1`/`L2` (`4` auto-flags inspected and rejected as benign).
- **ICLAC v14 Table-1 (excl. `WISH`, `NCI-H\d+`, `KB-R\d+`, `L02` RNA-seq sample-IDs)**: `1/76` (**1.3%**) `L2` (`0` BUCM, `1` SHUTCM, `0` GZUCM, `0` NJUCM).

## Verified Findings (0.0% FP)

### 1. `C172-L1-01` — Source Data Excel `L1` (`SHUTCM`, *Nature Communications* 2026)
- **Paper**: *Ketogenic diet exacerbates DSS-induced colitis through a β-hydroxybutyrate-Thomasclavelia spiroformis-γδ17 T cell axis in mice*
- **IDs**: `PMC13314964` | `PMID: 42020416` | DOI: `10.1038/s41467-026-72044-0` | **UNRETRACTED** (`0` errata/updates)
- **PI / Role**: `Weiwei Liu*` (`last`, Ring-3 PI, SHUTCM)
- **Workbook**: `41467_2026_72044_MOESM4_ESM.xlsx` (`<f> == 0`, `0` comments; `creator=yameng liu`, `lastModifiedBy=yameng liu`, `modified=2026-03-17T11:38:23Z`)
- **Exact Evidence (`Figure 3j. TNF-α levels in serum`)**:
  - **`CD-DSS+IgG` (`BQ4:BQ8`, n=5)**: `670.6042, 589.312, 387.6805, 296.6212, 293.369`
  - **`KD-DSS+IgG` (`BR4:BR8`, n=5)**: `670.6042, 589.312, 387.6805, 296.6212, 293.369` (**5/5 bit-for-bit identical 4-dp floats**, `p < 1e-20`)
  - **Paired-assay proof**: Adjacent `Figure 3k` (serum IL-17A) and `Figure 3l` (Histology score) for the exact same two cohorts differ completely (`[47, 82.8248, 119.7513, 112.4991, 134.21]` vs `[136.7497, 230.6937, 357.4089, 166.2438, 256.72]`; `[3,2,4,3,3]` vs `[4,4,3,4,4]`).
  - *Anti-FP discipline*: `Figure 7` cloned correlation vectors inside the same workbook were **strictly rejected** as benign shared patient X/Y axes (Trap #1).

### 2. `C172-L2-01` — ICLAC v14 Table-1 `L2` (`SHUTCM`, *Journal of Translational Medicine* 2026)
- **Paper**: *The Achilles' heel of hepatocellular carcinoma: ginsenoside compound K as a novel GPX4 degrader promotes ferroptosis in hepatocellular carcinoma*
- **IDs**: `PMC12918210` | `PMID: 41593603` | DOI: `10.1186/s12967-025-07587-9` | **UNRETRACTED** (`0` errata/updates)
- **PI / Role**: `Mingyu Sun*` (`last`, Ring-3 PI, SHUTCM)
- **Evidence**: Uses HeLa-derivative misidentified cell line **`L02`** (`L-02/LO2`) as 'normal human hepatocyte line' across **Figure 9A–G** (10 XML mentions: viability, LDH, colony formation, GPX4 WB/qPCR), alongside a blanket Methods statement: *"Cell line identities were confirmed by short tandem repeat (STR) analysis provided by the supplier."* Harmonized strictly as `L2`.

## Rejected False Positives (12/14 Auto-Candidates Cleared)

| PMCID | Hub | Journal | Auto Flag | Disposition | Verification Reason |
|---|---|---|---|---|---|
| `PMC13136427` | `C172_GZUCM` | Nature Communications | Excel (exact_block_clone, midpoint) | FP_REJECTED (CLEAN) | Trap #4 quantized integer-count/42 sleep bin fractions (1/42=0.0238095, 3/42=0.0714286, 4/42=0.0952381); WT/KO boundary. |
| `PMC13195958` | `C172_BUCM` | Chinese Medicine | Excel (fractional_tail_null_scored) | FP_REJECTED (CLEAN) | RDKit cheminformatics molecular descriptors (MW, Heavy atoms, Fraction Csp3). |
| `PMC13591747` | `C172_BUCM` | Chinese Medicine | Excel (fractional_tail_null_scored) | FP_REJECTED (CLEAN) | Top-50 ML gradient attribution ranking table (mean_abs_gradient_x_input). |
| `PMC12958734` | `C172_GZUCM` | Chinese Medicine | Excel (decimal_tail_lock, tail_null) | FP_REJECTED (CLEAN) | DESeq2 differential expression pvalue/padj scientific notation (1e-35 to 1e-11). |
| `PMC12822329` | `C172_GZUCM` | Chinese Medicine | Excel (decimal_tail_lock, tail_null) | FP_REJECTED (CLEAN) | NMR metabolomics Discovery vs Validation cohort P-values & Fold Changes. |
| `PMC13339562` | `C172_SHUTCM` | Molecular Cancer | Excel (decimal_tail_lock, tail_null) | FP_REJECTED (CLEAN) | Pan-cancer GSVA correlation (Cor, pValue, adjPValue) sheets in BIFF8 .xls. |
| `PMC13323394` | `C172_GZUCM` | Scientific Reports | XML (fraction_pct_mismatch x8) | FP_REJECTED (CLEAN) | Table 2 uses culture-positive subgroup totals (100/38/63/50) correctly; Table 6 uses GDS follow-up subgroup totals (118/62; minor 20/62=32.3% vs 31.7% typo). |
| `PMC12958640` | `C172_NJUCM` | BMC Cancer | XML (fraction_pct_mismatch x2) | FP_REJECTED (CLEAN) | Table 3 headers are Romiplostim N=32 & rhTPO N=36; 20/32=62.5% and 29/32=90.6% are exact. |
| `PMC12866375` | `C172_BUCM` | Chinese Medicine | ICLAC (L-02/LO2) | FP_REJECTED (CLEAN) | Single mention in Introduction summarizing prior screening work; not used in this paper's experiments. |
| `PMC13106714` | `C172_SHUTCM` | Scientific Reports | ICLAC (SMMC-7721) | FP_REJECTED (CLEAN) | Both mentions appear exclusively in the References list citing Guo et al. IJMS 2018. |
| `PMC12918387` | `C172_BUCM` | BMC Complement Med Ther | XML (row_clone) | FP_REJECTED (CLEAN) | Meta-regression of binary consistency coding across acupuncture intervention elements (identical k=11/13/15 coding yields identical coefficients). |
| `PMC12914991` | `C172_SHUTCM` | BMC Cancer | XML (row_clone) | FP_REJECTED (CLEAN) | Subgroup analysis k=2 pairs share the exact same 2 included trials (benign overlap). |
