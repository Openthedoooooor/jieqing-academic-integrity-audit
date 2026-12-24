# R46 Peng Cao (曹鹏, USTC) — Legal OA Sequence BLAST, ICLAC v14 & Closed-Form Math Audit

## 1. Identity Disambiguation & Homonym Removal
- **Canonical Identity**: Peng Cao (曹鹏), University of Science and Technology of China (USTC) / First Affiliated Hospital of USTC (Hefei)
- **ORCID**: `0009-0001-6712-429X` | **OpenAlex**: `A5101569577`
- **Included USTC Corpus**: **21 papers** (`20` exact ORCID match, `1` USTC affiliation + Zhi Zhang anchor)
  - `shared_with_Zhi_Zhang`: **20** papers
  - `independent_of_Zhi_Zhang`: **1** paper (`PMC9734469`)
  - Role breakdown: `corresponding_last`: 4, `first`: 3, `middle`: 14
- **Purged Homonyms**: **56 papers** strictly removed
  - `homonym_NIBS_Beijing`: **7** (including *Cell* 2026, *Nat Commun* 2025, *Nat Neurosci* 2019 from NIBS Beijing)
  - `homonym_NJUCM`: **3** (including *Cell Mol Immunol* 2021 from NJUCM/Jiangsu TCM)
  - `no_ustc_orcid_or_zhi_zhang_anchor`: **46** (e.g., Tongji/Union Hospital HUST, SMU, IBP plant biology)

## 2. Legal OA Harvest Denominator
- **PMCIDs resolved**: **9 / 21**
- **PMC JATS XMLs downloaded**: **9 / 9** (`8` full-body + `1` abstract-only `PMC10310783`)
- **Valid OA supplementary files downloaded**: **18** (Springer/Nature `MOESM` `.xlsx`/`.pdf`/`.docx`)

## 3. Primer/Oligo BLAST Forensics (Local `hm_refseq_rna` + Online NCBI QBLAST)
- **Total oligo entries audited**: **53** across **3 papers** (`PMC9337222`: 6, `PMC9734469`: 8, `PMC10781988` `MOESM6_ESM.xlsx`: 39)
- **Confirmed L1 (Gene-Swap Primer Pair)**: **1 pair / 2 primer entries in 1 paper** (`shared_with_Zhi_Zhang`, `middle` author)
- **L2 Minor Typo / Extension (NOT L1)**: **1 primer entry in 1 paper** (`independent_of_Zhi_Zhang`, `middle` author)
- **Clean (100% exact RefSeq, verified alias, or JAX genotyping)**: **50 / 53**

### Confirmed L1 — `PMC9337222` (`10.3389/fncel.2022.898346`, *Front Cell Neurosci* 2022)
- **Title**: *Microglial Engulfment of Spines in the Ventral Zona Incerta Regulates Anxiety-Like Behaviors in a Mouse Model of Acute Pain*
- **Attribution**: `shared_with_Zhi_Zhang` | Peng Cao role: `middle` (`3/6`) | First author: Zahra Farzinpour | Co-corresponding: Zhi Zhang (`5/6`), Yan Jin (`6/6`)
- **Claimed gene**: **`IL6` (mouse interleukin 6)**
- **Actual RefSeq match**: **`Mus musculus angiotensin II receptor, type 2 (Agtr2), mRNA` (`NM_007429.5`)**, exact **94 bp amplicon (`695–788`)**:
  - `IL6-F`: `5'-GCCAACATTTTATTTCCGGGA-3'` (21 nt) → **100% (21/21, 0 mm, plus strand, `NM_007429.5:695–715`, E=0.001)**
  - `IL6-R`: `5'-CCACTGAGCATATTTCTCGGG-3'` (21 nt) → **100% (21/21, 0 mm, minus strand, `NM_007429.5:788–768`, E=0.001)**; online NCBI QBLAST `nt` **RID `JT6FNBWR014`** confirmed **21/21 (100%)** on `Mus musculus Agtr2` (`BC003811`, `AK140941`, `AK086334`, `AL929226`).
- **Context**: Likely copy-paste swap from the same USTC group's *Agtr2* project (`PMC9734469`, 2022). Notably, `PMC10781988` (2024, `MOESM6`) lists genuine mouse *Il6* primers (`TAGTCCTTCCTACCCCAATTTCC` / `TTGGTCCTTAGCCACTCCTTC`, 100% `NM_031168.2`).

### L2 Minor Note (NOT L1) — `PMC9734469` (`10.1007/s11481-022-10054-7`, *J Neuroimmune Pharmacol* 2022)
- **Attribution**: `independent_of_Zhi_Zhang` | Peng Cao role: `middle`
- **`BDNF-F`**: `5'-GCCTTTGGAGCCTCCTCCTCTAC-3'` (23 nt) — positions `1–17` match `Mus musculus Bdnf` (`NM_001048141.1`) at **100% (17/17)**; trailing `CTCTAC` is a probable 3'-end typo/duplication rather than a gene swap. NCBI QBLAST `nt` (**RID `JT6GHSEJ014`**) confirms no 23/23 match to any mammalian gene. All other 7 primers (`Il1b`, `Tnf`, `Cybb/NOX2`, `Bdnf-R`) match 100% (0 mm).

### Clean Benchmark — `PMC10781988` (`10.1038/s41467-024-44704-6`, *Nat Commun* 2024, `MOESM6_ESM.xlsx`)
- **39 / 39 primers valid** (0 L1s): 32 direct exact RefSeq matches + 4 verified alias exact matches (`Mst4`→`Stk26`, `Nf-κb`→`Rela`) + 3 standard JAX *Gad2-IRES-Cre* genotyping primers.

## 4. ICLAC v14 Cell Line Audit
- **Table-1 records loaded**: **560** (626 name/variant patterns)
- **PMC JATS XMLs scanned (Methods/Results only)**: **9**
- **Confirmed L2 misidentified cell lines**: **0**

## 5. Closed-Form Math & Statcheck Audit
- **JATS XML body OR/HR/RR/CI & statcheck (`t`/`F`/`χ²`)**: **0 discrepancies** across 9 XMLs.
- **`PMC10781988` `MOESM4_ESM.xlsx` statistical table**: **302 rows scanned**, **45 explicit `t`/`F` tests recomputed** via `scipy.stats`, **0 discrepancies**.
