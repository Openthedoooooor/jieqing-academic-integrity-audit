# Modality 2 Audit Report — Rank 68: Chen-Song Zhang (张宸崧)

- **Generated (UTC)**: `2026-12-24T09:42:05.423695+00:00`
- **Institution**: School of Life Sciences / State Key Laboratory of Cellular Stress Biology, Xiamen University
- **ORCID**: `0000-0001-5218-0101` | **OpenAlex**: `A5071503471`
- **Known Overlap**: Shares majority of publications with **R12 Sheng-Cai Lin (林圣彩, Xiamen Univ)** — strictly stratified below.
- **Compute & Tooling**: Local `/biotools/blast/bin/blastn` (`-num_threads 4`) against human/mouse RefSeq transcriptomes + GeneAliasDB + ICLAC v14 Register + closed-form `statcheck`/clinical/ML math.

## 1. Disambiguation & Clean Denominators

- **Total Verified Works** (OpenAlex/ORCID/EuropePMC/PubMed union): **`63`** (`40` shared w/ Sheng-Cai Lin; `23` independent; `5` homonyms excluded).
- **Verified PMC OA Works**: **`33`** (`26` shared w/ SCL; `7` independent).
- **JATS XML Audited**: **`29/33`** (4 PMC records had no downloadable fullTextXml).
- **Real ESM Files Validated**: **`115`** across **`11`** papers (24 initial HTML redirect stubs purged and replaced via Springer Nature/eLife CDN with strict magic-byte validation).

| Cohort Stratum | XML Audited | Papers w/ Real ESM | Real ESM Files | Seq-Bearing Papers | Oligos BLASTed | Verified `L1` (BLAST) | Verified `L2` (ICLAC v14) | Statcheck / Math Tested | Verified Stat/Math Hits | Clean XML Papers (No L1/L2) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Shared w/ Sheng-Cai Lin** | 23 | 8 | 110 | 10 | 682 | **0** | **1 papers (2 lines)** | 0 / 0 | **0 / 0** | **22/23** |
| **Independent (non-SCL)** | 6 | 3 | 5 | 4 | 50 | **0** | **1 papers (1 lines)** | 0 / 0 | **0 / 0** | **5/6** |
| **TOTAL** | 29 | 11 | 115 | 14 | 732 | **0** | **2 papers (3 lines)** | 0 / 0 | **0 / 0** | **27/29** |

## 2. Verified Findings (0% FP Gate Passed)

### 2.1 Hard-Core `L1` Findings (BLAST / Statcheck / Clinical-ML Math)
- **`0` verified `L1` findings** across **`732` extracted & BLASTed oligos** (`14` seq-bearing papers) and **`29` JATS XMLs**.
- All `254` raw automated BLAST flags (`170 WRONG_GENE`, `78 NO_MATCH_NONSENSE`, `6 SPECIES_MISMATCH`) were individually reconciled under context-aware `blastn` (`-max_target_seqs 40`) + `GeneAliasDB` and determined to be benign extraction artifacts (off-by-one trailing-label shifts, species prefixes like `mTrpv3`, *C. elegans* primers like `ama-1`/`pen-2`, genomic WT/genotyping/CRISPR loci in `MOESM7`, humanized `Rosa26-TULP3`, and sense-antisense overlap where `PGAM2` `CCCTACTACAACTCCATTA` matched `PGAM2` `ENST00000297283.4` at 100% 19/19).

### 2.2 Harmonized `L2` Findings (ICLAC v14 Table-1 Misidentified Cell Lines)
Out of `10` raw automated ICLAC mentions, `7` false positives were purged (`KAT5` gene, `grey` color, `McCoy` medium, `SPR` assay, `C16` lipid, `NCI` substring, `MKN7` Table-2 `authentic_stock_known`), leaving **`3` verified undisclosed ICLAC v14 Table-1 misidentified cell lines across `2` papers** (harmonized strictly as **`L2`**):

| PMCID | Year | Journal | Stratum | CS Zhang Role | Cell Line Reported | ICLAC v14 Table | Actual Identity | Occurrences | Context Evidence |
|---|---:|---|---|---|---|---|---|---:|---|
| `PMC12123037` | 2025 |  | Independent (non-SCL) | `coauthor_other_spelling` | **`MKN28`** | `no_authentic_stock` | **`MKN74`** | 1 | ed in this research were purchased from the Shanghai Institute for Biological Science (China). HEK-293T cells were cultured in DMEM. GC cell... |
| `PMC9054788` | 2022 | Cell Death & Disease | Shared w/ Sheng-Cai Lin | `middle` | **`BEL-7402`** | `no_authentic_stock` | **`HeLa / HCT 8`** | 13 | s studies, MDK was secreted into the cell medium of HepG2 and HCCLM3 cells expressing high levels of MDK (Fig. 1a), and this secreted MDK wa... |
| `PMC9054788` | 2022 | Cell Death & Disease | Shared w/ Sheng-Cai Lin | `middle` | **`SMMC-7721`** | `no_authentic_stock` | **`HeLa`** | 3 | MDK was secreted into the cell medium of HepG2 and HCCLM3 cells expressing high levels of MDK (Fig. 1a), and this secreted MDK was internali... |

## 3. Fair Attribution & Calibration
- **`PMC9054788`** (2022, *Shared w/ Sheng-Cai Lin*): Chen-Song Zhang is a **middle co-author**; both `BEL-7402` (HeLa/HCT-8) and `SMMC-7721` (HeLa) are widely documented historical hepatoma misidentifications.
- **`PMC12123037`** (2025, *Independent non-SCL*): `MKN28` (actually `MKN74`) is listed in the same cell-line panel sentence alongside `MKN74` (`AGS, HGC27, MKN28, MKN45, MKN74, and NCI-N87`).
- **Zero `L1` sequence fabrication / wrong-target errors** detected in any of the `14` seq-bearing papers (`0/14`).
