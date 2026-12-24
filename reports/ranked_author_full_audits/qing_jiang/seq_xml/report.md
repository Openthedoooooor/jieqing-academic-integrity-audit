# Modality 2 Audit Report: Primer/siRNA/sgRNA BLAST + ESM + PMC JATS XML (ICLAC v14 & Clinical/ML Math) — Qing Jiang (蒋青, Rank 72)

**Author**: Qing Jiang / Qing Yan Jiang (蒋青)  
**Affiliation**: Division of Sports Medicine and Adult Reconstructive Surgery, Department of Orthopedic Surgery, Nanjing Drum Tower Hospital, Affiliated Hospital of Medical School, Nanjing University  
**Identifiers**: ORCID `0000-0002-2552-9686` | OpenAlex `A5049981926`  
**Known Overlap**: **R35 Baosheng Guo (郭保生)** (`0000-0002-4510-5418`, `A5080047229`) — shares all 3 seeds (`10.1038/s41467-025-59861-5`, `10.1038/s42255-024-00989-x`, `10.1038/s43587-026-01075-5`).

---

## 1. Disambiguation & Audit Denominators (Shared vs Independent)

| Metric | Total | Shared w/ Baosheng Guo | Independent of Baosheng Guo | Notes |
| --- | ---: | ---: | ---: | --- |
| Raw merged candidates | 433 | — | — | ORCID (78) + EuropePMC ORCID (85) + EuropePMC name+Drum Tower/NJU (411) + seed lookup |
| Excluded homonyms / unverified | 92 | — | — | 78 non-Drum-Tower/NJU, 9 non-medical NJU homonyms, 5 unverified |
| **Verified career works (2006–2027)** | **341** | **26** | **315** | 18/18 borderline `inst_verified_epmc` records verified as Drum Tower Sports Med / Orthopedics |
| **Verified works with PMCID (XML audited)** | **225** | **16** | **209** | **225/225 fetched (0 unavailable)** after throttled NCBI `efetch` recovery of 85/85 HTTP-429 XMLs |
| Papers with ESM supplements downloaded | 11 | — | — | 18 files downloaded (`.docx`/`.xlsx`); 1 `.docx` converted & scanned, 2 `.xlsx` scanned, 16 corrupt/non-zip skipped |
| Papers with extracted oligos (≥15 nt) | 27 | 2 | 25 | **301 unique oligos** extracted & BLASTed (`blastn-short`, `-num_threads 4`) |
| Stage-1 raw BLAST flags | 66 | 1 | 65 | Across 16 papers; **60 ruled out as 0%-FP** |
| **Confirmed BLAST `L1` papers / oligos** | **3 / 6** | **0 / 0** | **3 / 6** | All 3 have Qing Jiang as **corresponding author**, 0 errata |
| **Confirmed ICLAC v14 Table-1 `L2` papers** | **1** | **0** | **1** | 10 raw hits scanned across 225 XMLs; **9 ruled out as 0%-FP** |
| `statcheck` tests (`t`, `F`, `χ²`) | 8 | — | — | **0 inconsistencies** |
| Clinical/ML math metrics (`OR/HR/RR/AUC`) | 70 | — | — | 1 raw flag (`PMC9373495`) ruled out as decimal-comma typo (`1,071` → `1.071`) |

**Seed DOI OA Status**:
- `10.1038/s41467-025-59861-5` (*Nat Commun* 2025, `PMC12095588`): XML audited, **0 confirmed Modality-2 findings** (shared w/ Baosheng Guo).
- `10.1038/s42255-024-00989-x` (*Nat Metab* 2024, PMID `38409606`): No PMCID / paywalled (shared w/ Baosheng Guo).
- `10.1038/s43587-026-01075-5` (*Nat Aging* 2026, PMID `41772068`): No PMCID / paywalled (shared w/ Baosheng Guo).

---

## 2. Confirmed Findings (All 4 Independent of Baosheng Guo, Corresponding Author, 0 Errata)

### `R72-BLAST-L1-001` — `PMC10661690` (*Bioactive Materials*, 2024)
- **DOI**: `10.1016/j.bioactmat.2023.10.030` | **PMID**: `38024232`
- **Role**: Corresponding last author (6/6, `*` / `[REDACTED_EMAIL]`) | **Group**: Independent of Baosheng Guo | **Errata**: None
- **Issue**: Primer pair declared as **`Col2a1`** (Type II collagen) matches **`Mus musculus Col1a1`** (Type I collagen) at **100% identity**:
  - Forward: `GCTCCTCTTAGGGGCCACT` (19 nt) → `Mus musculus Col1a1` (`ENSMUST00000001547`, 19/19, plus)
  - Reverse: `CCACGTCTCACCATTGGGG` (19 nt) → `Mus musculus Col1a1` (`ENSMUST00000001547` / `ENSMUST00000139974`, 19/19, minus)
  - Adjacent `Col1a1` row (`GAGGGCCAAGACGAAGACATC` / `CAGATCACGTCATCGCACAAC`) matches `Homo sapiens COL1A1` (21/21, 100%, plus/minus). Zero match to `Col2a1` in human or mouse.

### `R72-BLAST-L1-002` — `PMC11331012` (*Research*, 2024)
- **DOI**: `10.34133/research.0457` | **PMID**: `39161535`
- **Role**: Co-corresponding author (8/9, `corresp="yes"`, `*`) | **Group**: Independent of Baosheng Guo | **Errata**: None
- **Issue**: Primers explicitly declared as **`mouse Gapdh`** internal control match the testis/spermatogenic-specific paralog **`Mus musculus Gapdhs`** at **100% identity**:
  - Forward: `TGGATTTGGACGCATTGGTC` (20 nt) → `Mus musculus Gapdhs` (`ENSMUST00000074758`, 20/20, plus)
  - Reverse: `TTTGCACTGGTACGTGTTGAT` (21 nt) → `Mus musculus Gapdhs` (`ENSMUST00000074758`, 21/21, minus)

### `R72-BLAST-L1-003` — `PMC4583998` (*Arthritis Research & Therapy*, 2015)
- **DOI**: `10.1186/s13075-015-0774-3` | **PMID**: `26408027`
- **Role**: Co-corresponding author (4/5, `corresp="yes"` / `[REDACTED_EMAIL]`) | **Group**: Independent of Baosheng Guo | **Errata**: None
- **Issue**: Primers declared as **`IL-6`** (cytokine) match **`Mus musculus Il6ra`** (IL-6 receptor alpha subunit) at **100% identity**:
  - Forward: `ACACACTGGTTCTGAGGGAC` (20 nt) → `Mus musculus Il6ra` (`ENSMUST00000029559`, 20/20, plus)
  - Reverse: `TACCACAAGGTTGGCAGGTG` (20 nt) → `Mus musculus Il6ra` (`ENSMUST00000029559`, 20/20, minus)

### `R72-ICLAC-L2-001` — `PMC11225834` (*Biomedical Journal*, 2024)
- **DOI**: `10.1016/j.bj.2023.100651` | **PMID**: `37562773`
- **Role**: Corresponding last author (14/14, `*` / `[REDACTED_EMAIL]`) | **Group**: Independent of Baosheng Guo | **Errata**: None
- **Issue**: Undisclosed **ICLAC v14 Table-1** misidentified cell line **`LO2` / `L-02`** (`ICLAC-00575`, Cellosaurus `CVCL_6926`, no authentic stock known; confirmed **`HeLa`** cross-contamination, `CVCL_0030`, Huang et al. 2017, PMID `28107433`).
- **Context**: Appears 4 times; purchased from Shanghai Yubo Biotechnology Co., Ltd. and used experimentally as a **"normal cell" control** alongside `hFOB`, `HOS`, and `MG63` for qRT-PCR (`n = 6`). **0 mentions** of `HeLa`, `STR`, `authentication`, `contamination`, `ICLAC`, or `misidentified`.

---

## 3. Notable Ruled-Out Candidates (0% False-Positive Verification)

- **`PMC8379370` (*Bioactive Materials*, 2022)**: `P53` primers (`CCCATCCTTACCATCATCACG` / `TGCTGGTGGGCAGTGCTCTCT`) missed local human/mouse DBs but **online NCBI QBLAST (`core_nt`) confirmed 21/21 (100%) match to `Rattus norvegicus Tp53`** (`NM_030989.4` / `NM_001429996.1`, 187 bp amplicon). Ruled out.
- **`PMC9260440` (*J Orthop Transl*, 2022)**: `Calcineurin` forward (`TTACGGAGGTATGCGCTGAC`) matched `Mus musculus` BAC `AC124177.2` / cDNA `AK076570.1` at **20/20 (100%)** via NCBI QBLAST `core_nt`, paired with `Ppp3ca` reverse (19/19, 100%). Ruled out.
- **`PMC12648000` (*APSB*, 2025, shared w/ Baosheng Guo)**: `GCACCTACGGATCATTGAT` is explicitly declared as mouse `CRTAC1` siRNA and matches `Mus musculus Crtac1` (19/19, 100%). Ruled out.
- **ICLAC v14 false positives (9/10)**: 5× `YAP` = Yes-associated protein (`PMC10283062`, `PMC12003706`, `PMC13425717`, `PMC8564364`, `PMC8857578`); 1× WB `"Grey values"` (`PMC11005727`, shared w/ Guo); 1× `SH2` domain (`PMC9293663`); 2× literature-only citations (`AZ-521`, `NCI-H295` in `PMC9477389`, shared w/ Guo).
- **Clinical/ML math false positive (1/1)**: `PMC9373495` (`10.1186/s12891-022-05712-z`) reports `OR = 1,071, 95%CI = 1.041–1.103` — decimal-comma typo for `1.071` (symmetrically centered inside CI).
