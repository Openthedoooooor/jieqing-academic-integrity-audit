# Modality 2 Audit Report — Rank 121: Qingjun Zhou (周庆军)

- **Institution**: Shandong First Medical University / Shandong Eye Institute (Qingdao, China)
- **ORCID**: `0000-0002-7770-9275` | **OpenAlex**: `A5037001394`
- **Audit Scope**: Primer/siRNA/sgRNA RefSeq BLAST + AWS S3 `pmc-oa-opendata` ESM `.docx/.xlsx` Harvester + PMC JATS XML ICLAC v14 (`608` entries) + Clinical/ML Math & `statcheck` + Live Crossref/PubMed Notices
- **Execution Node**: Remote Linux server R1 (BLAST `blastn-short`, `-num_threads 4`)

## 1. Strict Homonym Firewall & Clean Denominators

| Metric | Count |
|---|---|
| OpenAlex `A5037001394` author metadata works count | `224` |
| PubMed EFetch XML records evaluated (`Zhou, Qingjun` + `Zhou, Qing-Jun` + ORCID) | **`212`** |
| **Accepted (clean Qingjun Zhou corpus)** | **`191`** (`164` name+affil, `16` name+paper eye affil+coauth, `8` ORCID, `3` core coauthors+eye topic) |
| **Rejected (unrelated homonyms)** | **`21`** (e.g., Zhejiang Univ. stem cell/hepatocyte `2005–2009`, Wuhan Univ. TRPC6 `2018`, Baoshan Steel `2020`, WashU St. Louis PEDOT `2020`) |
| Accepted papers with PMCID | **`101`** |
| PMC JATS XMLs downloaded & scanned | **`93`** (`78` NCBI EFetch PMC + `14` AWS S3 `pmc-oa-opendata` + `1` cached wave4; `8` unavailable/embargoed) |
| ESM `.docx/.xlsx/.xls` files harvested | **`58`** across `24` papers (`57` from AWS S3 `pmc-oa-opendata` + `1` Springer CDN) |
| ESM files scanned (`.docx` / `.xlsx` / `.xls` skipped) | `23` `.docx` / `27` `.xlsx` / `8` `.xls` (skipped, no `xlrd`) |
| Unique papers with extracted oligo tables | **`31`** |
| Unique non-segregated oligo sequences BLASTed (human & mouse RefSeq) | **`608`** (`2,597` raw occurrences; `222` segregated ChIP/sgRNA/non-mammalian/etc.) |
| ICLAC v14 entries checked (`<ref-list>` excluded) | **`608`** (`560` Table 1 + `48` Table 2) across **`93`** XMLs |
| `statcheck` APA test stats / OR-HR-RR CI triples found | `0` / `0` (`0` anomalies) |

## 2. Summary of Verified Findings

| Category | Status | Count |
|---|---|---:|
| Priority BLAST Seed (`10.1167/iovs.67.2.16`) | **Re-verified & Reproduced L1** | **`1`** |
| **Net-New BLAST L1** (`10.1186/s40662-023-00351-4`, `10.1016/j.gendis.2023.01.004`) | **Confirmed L1 (0% FP, absent from master ledger)** | **`2`** |
| Excel Seed (`10.1038/s41467-025-60476-z`, `PMC12141490`) | Tracked (live unretracted; 0 XML/ICLAC/statcheck hits) | — |
| ICLAC v14 Table-1 (`L2`) / Table-2 (`L3`) | **Clean** (`7/7` raw matches ruled out as FPs) | **`0` / `0`** |
| Clinical/ML Math & `statcheck` | **Clean** (`0` anomalies) | **`0`** |

## 3. Confirmed L1 Sequence / Primer-Table Findings (All Live-Verified Unretracted)

### A. Priority Seed Re-Verification — `10.1167/iovs.67.2.16` (`PMC12889183`, PMID `41642028`, *IOVS* 2026)
- **Live Notice Status**: Crossref `updated-by=0`, `update-to=0`; PubMed notices `[]`.
- **Source**: Main text Table 1 (*Human Primer Sequences Used for qRT-PCR*; `56` total primers across Tables 1 & 2; `55/56` verified clean).
- **Verified Defect**:
  - `PTGFR` Forward primer (`ATGACAAAGCCCACAAAGATGTT`, 23 nt) is a verbatim character-for-character copy-paste of `CACNA1D` Reverse primer (`ATGACAAAGCCCACAAAGATGTT`, 3 rows above).
  - Live `blastn-short` (`human_transcripts`): **100.0% identity, 23/23 nt, 0 mm, `minus` strand** on human `CACNA1D` (`ENST00000638129.1`, `ENST00000638120.1`, `ENST00000636723.1`); **0 hits** to `PTGFR`.
  - `PTGFR` Reverse primer (`AGATTTGATTCCATGTTGCCATT`, 23 nt) matches human `PTGFR` (`ENST00000370756.3`, 100.0%, 23/23 nt, `minus` strand). Both primers are antisense and physically cannot amplify `PTGFR`.

### B. Net-New L1 #1 — `10.1186/s40662-023-00351-4` (`PMC10394777`, PMID `37528478`, *Eye and Vision* 2023)
- **Live Notice Status**: Crossref `updated-by=0`, `update-to=0`; PubMed notices `[]`.
- **Master Ledger Check**: Absent from `live_unique_l1_papers_master.csv` (**NET-NEW**).
- **Source**: Main text Table 1 (*Primer sequences for quantitative reverse transcription-polymerase chain reaction*).
- **Verified Defects (6 corrupted primer pairs via copy-paste)**:
  1. **`Rabbit RPE65`**: `F == R` verbatim (`CGAAGTGATTCAGGCCAAGTC`).
  2. **`Human CD200`**: BOTH `F` and `R` verbatim copy-pasted from `Human AQP1` Reverse (`CGCGGTCTGTGAGGTCACT`; **100% human `AQP1`**, `ENST00000651610.1`, 19/19 nt, 0 mm, `minus` strand; `0` hits `CD200`).
  3. **`Human S100A4`**: BOTH `F` and `R` verbatim copy-pasted from `Human AQP1` Reverse (`CGCGGTCTGTGAGGTCACT`; **100% human `AQP1`**, `0` hits `S100A4`).
  4. **`Human OTX2`**: `F == R` verbatim (`CCGGGAGAGGACGACGTT`; **100% human `OTX2`**, `ENST00000555804.2`, 18/18 nt, 0 mm, `plus` strand).
  5. **`Human BEST1`**: Forward verbatim copy-pasted from `Human OTX2` Forward (`CCGGGAGAGGACGACGTT`; **100% human `OTX2`**, `0` hits `BEST1`), paired with legitimate `BEST1` Reverse (`GAAACTGCCGCCCAACTAGA`, `ENST00000526988.1`, 20/20 nt, `minus` strand).
  6. **`Human ETS1`**: BOTH `F` and `R` verbatim copy-pasted from `Human GAPDH` Reverse (`CATGGACTGTGGTCATGAGTCCT`; **100% human `GAPDH`**, `ENST00000619601.1`, 23/23 nt, 0 mm, `minus` strand; `0` hits `ETS1`).

### C. Net-New L1 #2 — `10.1016/j.gendis.2023.01.004` (`PMC10363638`, PMID `37492737`, *Genes & Diseases* 2023)
- **Live Notice Status**: Crossref `updated-by=0`, `update-to=0`; PubMed notices `[]`.
- **Master Ledger Check**: Absent from `live_unique_l1_papers_master.csv` (**NET-NEW**).
- **Source**: Harvested ESM `mmc4.docx` Table 1.
- **Verified Defect**:
  - Claimed **`m-actin` (Mouse `Actb`, Entrez Gene ID `11461`)** has Forward (`CATGTTCGTCATGGGTGTGAA`) and Reverse (`GGCATGGACTGTGGTCATGAG`) verbatim copy-pasted from **`h-GAPDH` (Human `GAPDH`, Entrez Gene ID `2597`)** four rows below.
  - Live `blastn-short`: both oligos match **human `GAPDH`** (`ENST00000619601.1`, 100.0%, 21/21 nt, 0 mm) and have **0 hits** in mouse `Actb`.

## 4. ICLAC v14 Ruled-Out False Positives (7/7)
1. `DAPT` (`PMC12155693`, Methods): Notch1 chemical inhibitor GSI-IX (`DAPT, 25 µM`), not HeLa-contaminated cell line.
2. `YAP` (`PMC12155693`, `PMC13164576`, `PMC9276680`): Hippo/YAP signaling pathway (Yes-associated protein), not U-937-contaminated cell line.
3. `WISH` (`PMC11107359`, Methods): Whole-mount *in situ* hybridization (`WISH`), not HeLa-contaminated cell line.
4. `ND1` (`PMC12811314`, Results): Mitochondrial gene `MT-ND1`, not DU-145-contaminated `ND-1`.
5. `MA1` (`PMC5442716`, Methods): Thermo antibody catalog code `MA1-21871`, not Pfeiffer-contaminated `MA-1`.

## 5. Attribution Note
All three confirmed L1 primer-table findings represent verbatim within-table copy-paste / reagent-reporting errors rendering the published primer pairs non-functional for their claimed targets; fair scientific attribution distinguishes table-reporting/reproducibility errors from direct evidence of intentional fabrication.
