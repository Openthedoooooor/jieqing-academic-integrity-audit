# R30 Wencheng Zhang — Full-Career BLAST + PMC JATS XML Audit

- **Author**: Wencheng Zhang (张文成)
- **ORCID**: `0000-0002-9416-6540` | **OpenAlex**: `A5101841324`
- **Disambiguated Works**: **89** (51 homonyms purged)
- **Works with PMCID**: **50**
- **Full-Text PMC JATS XMLs Audited**: **44**
- **Unique Oligos Extracted & BLASTed**: **171** across **21** papers
- **Stage-1 Local RefSeq RNA + hg38 gDNA BLAST Status Counts**: `{"CANDIDATE_CONTROL_TARGETS_REAL_GENE": 13, "CONTROL_NEAR_HIT": 4, "GDNA_INTRON_PROMOTER_LIKELY": 14, "STRONG_HIT_UNLABELED_OR_CONTEXT": 49, "MATCH_DECLARED_GENE": 81, "CANDIDATE_WRONG_GENE": 10}`

## Verified L1 BLAST Findings (2 Total: 1 Seed Confirmed + 1 Brand-New Discovery)

### 1. [NEW L1] `PMC6201367` (`10.1111/jcmm.13812`, *Journal of Cellular and Molecular Medicine*, 2018)
- **Authorship Role**: `last_corresponding`
- **Declared Target**: `GAPDH` housekeeping qPCR primers (both Forward and Reverse)
- **Sequences (5'→3')**:
  - Forward: `AGCTAAGAGAAGGGCGGAAC`
  - Reverse: `CATCTGCAGGCTGACATTGA`
- **Actual Target**: Human **`CNN1` (calponin 1)**, `NM_001299.6` (variants 1–3)
- **Coordinates**: F `544..563 (+)` | R `818..799 (-)` → exact **275-bp opposing amplicon**
- **Alignment**: Both **20/20 (100%, 0 mismatch)**, local `E = 0.005`, **0 hits to `GAPDH`/`GAPDHS`**
- **NCBI QBLAST RIDs**: F `JT4AGEME014` (`E = 0.0175`), R `JT4AZ6D1016` (`E = 0.0175`)
- **Internal Control Note**: Co-listed `GTPCH1` primers (`CCAGGTGCAGCAATGGGTTC` / `TTCAACCACTACCCCGACTC`) validly amplify human `GCH1` (`NM_000161.3`, `210..784`, 575 bp).

### 2. [SEED CONFIRMED L1] `PMC8035143` (`10.1038/s41419-021-03671-2`, *Cell Death and Disease*, 2021)
- **Authorship Role**: `last_corresponding`
- **Declared Target**: `control siRNA` (negative control duplex)
- **Sequences (5'→3')**:
  - Sense: `GGUUGAAUCUGCAAAGCUUTT` (core: `GGTTGAATCTGCAAAGCTT`)
  - Antisense: `AAGCUUUGCAGAUUCAACCTT` (core: `AAGCTTTGCAGATTCAACC`)
- **Actual Target**: Mouse **`Elavl1` (HuR)** — the study's own focal gene (`NM_010485.3`, variants X1–X3)
- **Coordinates**: Sense `366..384 (+)` | Antisense `384..366 (-)`
- **Alignment**: Both **19/19 core (100%, 0 mismatch)**, local `E = 0.016`
- **NCBI QBLAST RID**: Sense `JT4E15US014` (`E = 0.0313`)

## ICLAC v14 & Closed-Form Math / Statcheck
- **ICLAC v14 Table-1 misidentified cell lines (L2)**: **0** papers flagged out of 44 JATS XMLs.
- **Closed-form table percentage / count math & `statcheck`**: **0** papers flagged out of 44 JATS XMLs.
- **Stage-1 Ruled-Out Candidates (25/27)**: Standard non-targeting control siRNA (`UUCUCCGAACGUGUCACGUTT`), gene aliases (`LOX-1`/`Olr1`, `Gsα`/`Gnas`, `LKB1IP`/`Stk11ip`, `caveolin-1`/`Cav1`, `COX-2`/`Ptgs2`), regex-context captures (`PMC12490246`, `PMC12989375`, `PMC13281548`, `PMC10444762`), and `LKB1IP` exon-3 CRISPR sgRNAs (`PMC7933949`).
