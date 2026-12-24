# Full-Career Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit — Wen Liu (刘文)

- **Target Author**: Wen Liu (刘文), School of Pharmaceutical Sciences, Xiamen University (厦门大学药学院); prior affiliation UCSD Rosenfeld lab (2010–2016)
- **Audit Date**: 2026-12-24
- **Protocol**: Strict 0% false-positive adjudication (FP-7 acquittals + live Ensembl cDNA/`hg38`/`mm39` genomic verification + FP-9 live Crossref/EuropePMC retraction check)

## 1. Full-Career Disambiguation & Legal OA Corpus

| Metric | Count |
|---|---:|
| Raw EuropePMC candidate hits | 404 |
| **Confirmed HIGH-CONFIDENCE XMU/UCSD Wen Liu papers (2010–2026)** | **102** |
| Purged homonyms / non-matching authors | 301 |
| Borderline (no PMCID) | 1 |
| Confirmed papers with PMCID | 81 |
| **PMC JATS XMLs downloaded & scanned** | **62** |
| Valid supplementary `.xlsx`/`.docx`/`.csv`/`.tsv`/`.txt` files scanned | 41 |
| Papers with extracted oligonucleotides | 8 |
| Total oligo occurrences extracted | 313 |
| Unique oligo sequences BLASTed (`blastn-short`, 410,262 RefSeq RNA) | 286 |
| Official ICLAC v14 Table-1 entries scanned (`Version 14 Table 1`) | **560** |

### Questionable Seed DOI Disambiguation
- **`10.1038/s41419-026-08499-2`** (`PMC12920621`, `PMID: 41708589`, 2026): **CONFIRMED XMU Wen Liu** (`pos 12/14`, School of Pharmaceutical Sciences, Xiamen University). Extracted 12 oligos (`MOESM3_ESM.xlsx`) — **CLEAN / ON-TARGET**.
- **`10.3389/fimmu.2026.1921455`** (`PMC13624099`, `PMID: 42819405`, 2026): **HOMONYM — EXCLUDED** (`Department of Stomatology, Qilu Hospital (Qingdao), Cheeloo College of Medicine, Shandong University`).

---

## 2. Confirmed `L1_HARD` Primer / Sequence Errors (**2 papers**, 0% FP)

| Finding ID | Year | Journal | DOI / PMCID | Author Pos | Category | Claimed Target | Exact Sequences (5'→3') | Actual Target / Proof | Live Status (FP-9) |
|---|---|---|---|---|---|---|---|---|---|
| `WL-SEQ-L1-001` | 2023 | *Clin Cancer Res* | `10.1158/1078-0432.ccr-22-3836` / `PMC10233356` | 6/7 | `WRONG_GENE_TARGET` | Human `OASL` (Supp Table S2) | F: `TGTCCAAGGTGGTAAAGGGTG` / R: `CCGGCGATTTAACTGATCCTG` | **100% exact Human `OAS1`** (`ENSG00000089127`, **122 bp** convergent amplicon on `ENST00000681436`/`ENST00000550883`/`ENST00000452357`); **ZERO exact match** to Human `OASL` (`ENSG00000135114`, ~8.1 Mb away) | `CLEAN_LIVE` |
| `WL-SEQ-L1-002` | 2026 | *Signal Transduct Target Ther* | `10.1038/s41392-026-02742-0` / `PMC13287748` | 8/9 | `F_EQUALS_R_IDENTICAL` | Human `RAD51` (`MOESM10_ESM.xlsx`, `R10–R11`) | F: `CAACCCATTTCACGGTTAGAGC` / R: `CAACCCATTTCACGGTTAGAGC` | **Verbatim identical 22-nt F and R strings** on the same `+` strand of Human `RAD51`; physically incapable of exponential PCR amplification (other 5 pairs in sheet verified distinct) | `CLEAN_LIVE` |

### Other Known Seed DOIs (Seq/BLAST Status)
- **`10.1038/s41467-021-21963-1`** (`PMC8007824`, 2021, *Nat Commun*, pos 14/14): 46 oligos extracted from `MOESM11_ESM.xlsx` — **CLEAN / ON-TARGET** (including `ZNF44` exact cDNA & `RAB27B` intronic RIP-qPCR verified live on Ensembl `hg38`). *Prior L1 flag is in Excel (`MOESM10`).* `CLEAN_LIVE`.
- **`10.1002/advs.202206663`** (`PMC10477896`, 2023, *Adv Sci*, pos 11/11): XML downloaded (`209 KB`), no inline oligo table in XML; clean on ICLAC v14 Table-1 & table math. *Prior L1 flag is in Excel (`106/106` sheet duplication).* `CLEAN_LIVE`.

### FP-7 Acquittals (26/26 Raw Automated BLAST Candidates Acquitted)
All 26 raw automated `candidate_wrong_gene` hits from the initial regex pipeline were rigorously acquitted via HGNC/MGI alias resolution, cloning/ChIP/circRNA/miRNA assay filtering, and **live Ensembl cDNA + genomic (`hg38`/`mm39`) verification**:
- RefSeq parenthetical descriptor collision: `"p21 (RAC1) activated kinase 6 (PAK6)"` caused `PMC8900330` `PAK6` F primer (`GCTCTCGGACTTCGGATTCT`), `si PAK6 #1` (`GCAGGCTATTCCGAAGCAT`), and `si PAK6 #2` (`CAGACATCGTCTCCCAAGT`) to be mislabeled as `RAC1` — live Ensembl verified **100% exact `PAK6`** (`ENSG00000137843`) and **ZERO hit in `RAC1`** (`ENSG00000136238`).
- Trailing-digit stripping in automated gene label normalizer (`Dmc1`, `Rad51`, `Smc3`, `Sox3`, `Srebf2`, `Atr`, `Chk1`, `Ccl5`) — all 100% exact on-target.
- Live genomic verification acquitted `PMC6958991` Mouse `Msh4` F (`ENSMUSG00000005493`, exact `-:240`), `PMC8007824` Human `ZNF44` exon2 R (`ENSG00000197857`, exact `-:18812`), and `PMC8007824` Human `RAB27B` RIP-qPCR R (`ENSG00000041353`, intronic `-:159416`).

---

## 3. Official ICLAC v14 Table-1 Misidentified Cell Line Scan (**6 `DEMOTE_TO_L2` papers**, 0% FP)

Scanned all **62** PMC JATS XML bodies (excluding references, acknowledgements, affiliations, and funding) against all **560** official `Version 14 Table 1` entries plus hyphenless Chinese high-frequency variants.

| Year | Journal | DOI / PMCID | Author Pos | Undisclosed Table-1 Cell Line(s) | Contaminant | Aggravating Notes | Live Status |
|---|---|---|---|---|---|---|---|
| 2021 | *J Hematol Oncol* | `10.1186/s13045-021-01165-4` / `PMC8465765` | 14/16 | `SMMC-7721` (`ICLAC-00554`) | HeLa | Undisclosed active wet-lab use | `CLEAN_LIVE` |
| 2022 | *Mol Cancer* | `10.1186/s12943-022-01539-3` / `PMC8900330` | 6/7 | `EC9706` (`ICLAC-00633`) | HeLa | Preserved "for years"; `EC109` also used | `CLEAN_LIVE` |
| 2022 | *PNAS* | `10.1073/pnas.2200753119` / `PMC9407455` | XMU | `LO2` (`ICLAC-00550`) | HeLa | Used as "normal liver" cytotoxicity control | `CLEAN_LIVE` |
| 2023 | *Cell Death Discov* | `10.1038/s41420-023-01593-w` / `PMC10415397` | 8/9 | `QSG-7701` (`ICLAC-00553`), `SMMC7721` (`ICLAC-00554`, 32 mentions) | HeLa | **Claims cells were `"identified by STR profiling"`** | `CLEAN_LIVE` |
| 2024 | *Cell Mol Life Sci* | `10.1007/s00018-024-05172-9` / `PMC10924007` | 9/10 | `EC9706` (`ICLAC-00633`) | HeLa | Preserved "for years"; `EC109`/`ECA109` also used | `CLEAN_LIVE` |
| 2024 | *Cell Death Discov* | `10.1038/s41420-024-01881-z` / `PMC10908791` | 11/12 | `EC9706` (`ICLAC-00633`, 26 mentions) | HeLa | `ECA109` also used | `CLEAN_LIVE` |

**5 False Positives Acquitted**: `PMC8336515` (`HEK-293T` / `McCoy's 5A`), `PMC8821934` (`McCoy's 5A`), `PMC9605963` (`McCoy's 5A`), `PMC9979130` (chemokine `CCL3`), and `PMC9166687` (review-article citation table `[61]`).

---

## 4. Closed-Form Table Math Audit & Limitations
- **Closed-Form `OR/HR/RR` vs 95% CI**: `0` CI rows detected in the 62 parsed XML `<table-wrap>` elements (`0` flags; corpus consists of basic/translational molecular oncology studies rather than clinical regression tables).
- **Harvest Limitation**: `38/79` supplementary download links returned PMC HTML interstitial pages (`Preparing to download...`). Direct Springer Nature ESM downloads succeeded cleanly for *Nature Communications*, *STTT*, and *Cell Death & Disease*.
