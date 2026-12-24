# Modality 2 Audit Report: Primer/siRNA/sgRNA BLAST + ESM + PMC JATS XML (ICLAC v14 & Clinical/ML Math) — Rank 55: Baohua Liu (刘宝华)

**ORCID**: `0000-0002-1599-8059` | **OpenAlex**: `A5100700999`  
**Affiliation**: Shenzhen University (earlier: University of Hong Kong)  
**Known Seeds**: `10.1038/s41467-026-76351-4` (`PMC13582914`), `10.1093/cvr/cvae011` (`PMC10981524`), `10.1038/s42255-024-01184-8` (not in PMC OA)

---

## 1. Executive Summary & Clean Denominators

| Metric | Count | Notes |
| --- | ---: | --- |
| Raw merged candidates | 154 | ORCID (101) + EuropePMC ORCID (101) + EuropePMC name+SZU/HKU (120) + seeds (3); OpenAlex hit shared HTTP 429 |
| Verified career works (homonyms purged) | 142 | 12 excluded; span 2002–2026 |
| Verified works with PMCID | 74 | 72 non-erratum OA PMCIDs requested |
| **JATS XML fetched & audited** | **67 / 72** | 8 EuropePMC + 59 NCBI (`5` unavailable) |
| **ESM table/doc files downloaded** | **32 / 70** | Across 10 papers (`22 .xlsx`, `6 .docx`, `4 .csv`); 38 failed/publisher-gated |
| **Papers with extracted oligos** | **28** | **668 paper-oligo entries** (`646` unique sequences blasted via local `blastn-short`, `-num_threads 4`) |
| BLAST exact H/M RefSeq match | 421 | + 32 near (1 mm), 82 2–3 mm, 126 no H/M RefSeq hit (cloning/ChIP/gRNA/vector/mutagenesis), 7 controls |
| **Confirmed BLAST `L1` papers / units** | **2 / 2** | **Clean oligo denominator: `26 / 28` (`92.9%`)** |
| **Confirmed ICLAC v14 Table-1 `L2` papers** | **1** | 16 raw alerts across 67 XMLs; 15 FPs ruled out; **Clean ICLAC denominator: `66 / 67` (`98.5%`)** |
| **Closed-form math / `statcheck` / OR-HR-RR CI issues** | **0** | `scipy.stats` enabled; **Clean math denominator: `67 / 67` (`100.0%`)** |

---

## 2. Confirmed Findings (Zero-FP Raw-Evidence Verified)

### `BL-SEQ-L1-001` — **`L1` (Broken `F == R` Identical Primer Pair in ESM `.xlsx`)**
- **Paper**: `PMC10645602` (*Nature Aging*, 2023) | **DOI**: `10.1038/s43587-023-00512-z`
- **Title**: *CD133+ endothelial-like stem cells restore neovascularization and promote longevity in progeroid and naturally aged mice*
- **Author Role**: **`corresponding_last` (10/10)** — Baohua Liu
- **Artifact**: `43587_2023_512_MOESM3_ESM.xlsx`, sheet `table2`, row `8`
- **Header (row 1)**: `Targets (Homo) | Forward | Reverse`
- **Verbatim Row 8**: `P21 | CCTGGTGATGTCCGACCTG | CCTGGTGATGTCCGACCTG`
- **Verification**: `CCTGGTGATGTCCGACCTG` (19 nt) matches `Cdkn1a` (`p21`) with 0 mismatches, and the **Reverse primer is strictly identical to the Forward primer (`F == R`)**, preventing exponential amplification of `P21` in qRT-PCR. All 7 other primer pairs in `table2` (`Tspo`, `Anxa1`, `FDPS`, `Ceacam1`, `Prominin-1`, `Ki67`, `Ccnd1`) are distinct F/R pairs.
- **Correction Check**: Author Correction `PMC10798879` / `10.1038/s43587-023-00543-6` (2023-12-11) amended the **Data Availability** ArrayExpress/GEO accession text **only** and did **NOT** mention or fix `P21` / `MOESM3` / `table2`.

### `BL-SEQ-L1-002` — **`L1` (Duplicated Antisense Strand & Non-Matching Sense on Mouse `siCK2α-2` — Seed Paper)**
- **Paper**: `PMC13582914` (*Nature Communications*, 2026) | **DOI**: `10.1038/s41467-026-76351-4` (**Known Seed**)
- **Title**: *CK2α restriction of STING accumulation underlies systemic aging*
- **Author Role**: **Author `9/11` (senior/co-author)** — Baohua Liu
- **Artifact**: Main-text JATS XML Methods
- **Verbatim Quote**:
  > *"siRNA sequences targeting the mouse CK2α gene (siCK2α−1: sense, 5′-UGGACAAGCUGCUUCGAUAU-3′; antisense, 5′-AUAUCGAAGCAGCUUGUCCA-3′; **siCK2α−2: sense, 5′-UAGGUCAAUAACUUCAUCUUU-3′; antisense, 5′-AUAUCGAAGCAGCUUGUCCA-3′**)"*
- **Verification**:
  - The reported antisense strand for mouse `siCK2α-2` (`AUAUCGAAGCAGCUUGUCCA`) is **copy-pasted verbatim from `siCK2α-1` antisense** (expected reverse complement of `siCK2α-2` sense is `AAAGAUGAAGUUAUUGACCUA`).
  - Local `blastn-short` against human + mouse RefSeq shows mouse `siCK2α-2` sense (`21 nt`) has **0 exact, 1-mm, or 2-mm hits to mouse `Csnk2a1`** (closest H/M RefSeq hit: `mouse:Mepe`, `total_mm=3`).
  - **Internal Controls**: Mouse `siCK2α-1` (both strands) matches `Csnk2a1` (20/20, `0 mm`), and all 4 human `siCK2α-1`/`siCK2α-2` strands match `CSNK2A1` (`0 mm`).
- **Correction Check**: Unretracted, no correction (`updated=0`).

### `BL-ICLAC-L2-001` — **`L2` (Undisclosed ICLAC v14 Table-1 Misidentified Cell Line: `LO2`)**
- **Paper**: `PMC8668973` (*Communications Biology*, 2021) | **DOI**: `10.1038/s42003-021-02906-4`
- **Title**: *A small-molecule compound D6 overcomes EGFR-T790M-mediated resistance in non-small cell lung cancer*
- **Author Role**: **`corresponding_last` (12/12, `corresp=yes`)** — Baohua Liu
- **Line**: **`LO2`** (`ICLAC-00575`, `CVCL_6926`, **Table 1 — No Authentic Stock; HeLa-contaminated / derived**).
- **Verbatim Quotes**:
  > *"Importantly, **noncancerous cells**, such as MRC5 (normal lung fibroblasts), HEK293, and **LO2**, were less sensitive to D6 in comparison with NCI-H1975 cells, suggesting a lower toxicity (Fig. 1h)"*  
  > *"Methods > Cell culture: HCC827, PC9, A549, H1299, **LO2**, and HEK293 cells were **obtained from ATCC** (American Type Culture Collection)."*
- **Assessment**: Used as a "noncancerous" normal control and stated as obtained from ATCC without STR/ICLAC disclosure. Harmonized strictly as **`L2`**.

---

## 3. Ruled-Out Alerts & Limitations

- **15 of 16 raw ICLAC Table-1 alerts were false positives** and explicitly excluded: `EPC` (endothelial progenitor cells, 2 papers), `DAPT` (chemical inhibitor, 1), `222` (reference citation `[222]`, 1), `McCoy` (McCoy's 5A medium, 4), `HEK` (prefix on HEK 293/293T, 8), `YAP` (protein/gene, 1).
- **Non-exact BLAST groups (`NO_HIT_HM_REFSEQ` = 126, `MISMATCH_ONLY_2_3MM` = 82)** are dominated by cloning primers with restriction overhangs (`XhoI`/`NotI`/`NdeI`/`HindIII`/`EcoRI`), site-directed mutagenesis primers (`PRRX1`, `SIRT6`, `LMNA`, `Jmjd3`), CRISPR `sgRNA` cloning oligos with `CACCG`/`AAAC` overhangs (`pX459`), ChIP/promoter/enhancer primers, and `I-SceI`/transgenic genotyping primers (`PMC13370026`, `PMC7545202`, `PMC6283862`, `PMC5957528`, `PMC7324161`, `PMC9954792`, `PMC5566498`).
- **ESM Coverage Limitation**: `38/70` `.docx/.xlsx/.xls/.txt` ESM links (including `cvae011_supplementary_data.docx` for seed `PMC10981524`) were publisher-gated or failed HTTP download from R1.
- **Seed `10.1038/s42255-024-01184-8`** (`PMID 39775529`, *Nature Metabolism* 2025) has no PMCID and is outside the legal OA XML denominator.
