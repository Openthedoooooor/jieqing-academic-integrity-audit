# Modality 2 Audit Report — Rank 140 (`overall_rank 142`): Yuqing He (何予卿)

- **Institution**: National Key Laboratory of Crop Genetic Improvement, Huazhong Agricultural University (HZAU)
- **Identifiers**: ORCID `0000-0002-4855-5991` | OpenAlex `A5100722617`
- **Seed DOIs**: `10.1007/s11032-022-01347-z` (`PMC10248653`), `10.1038/s41467-026-78253-x` (`PMC13645721`)
- **Modality**: Rice/Plant-Safe Oligo Forensics + ESM `.docx/.xlsx` Harvester + PMC JATS XML ICLAC v14 & Math/Statcheck
- **Retraction / EoC Notices**: `0` (live Crossref & EuropePMC check on both seed DOIs and candidate papers; note Crossref returned HTTP 429 on 2 of 4 DOIs while EuropePMC confirmed non-retracted status for all 4).

## 1. Clean Disambiguated Denominators

| Metric | Count |
| --- | ---: |
| Total candidate records merged (EuropePMC ORCID + name/domain + PubMed EFetch XML + Seeds) | 186 |
| **Confirmed Yuqing He (HZAU) papers** | **45** |
| Rejected homonyms / non-matches total | 141 |
| — `rejected_no_target_author_match` | 119 |
| — `rejected_insufficient_disambiguation` | 17 |
| — `rejected_guangxi_xanthomonas_homonym` | 5 |
| Matched name forms (`He Y`: 32, `He YQ`: 10, `He, Yuqing`: 1, `seed`: 2) | 45 |
| Confirmed papers with PMCID | 31 |
| **PMC JATS XMLs fetched (`ncbi_efetch_pmc`: 20, `europepmc_fullTextXML`: 11)** | **31 / 31 (100%)** |
| ESM files extracted (`.xlsx` via MDPI OA zip) | 4 |
| Papers with extracted oligo/sequence tables | 3 |
| Total oligo rows extracted | 557 |
| **Rice/plant oligo rows segregated** | **557 (100%)** |
| Other/mammalian oligo rows | 0 |
| Unique oligo sequences | 533 |
| **Human/mouse RefSeq BLAST queries performed on plant oligos** | **0 (guardrail enforced)** |
| Active ICLAC v14 patterns (strict mammalian cell-culture context) | 599 |
| Inline `statcheck` tests parsed (`t`/`F`/`chi2`) | 0 |
| Table fraction percentages / CI estimates checked | 0 / 0 |

*Note*: OpenAlex API returned HTTP 429 (shared IP daily budget exhausted) during discovery; EuropePMC ORCID (`34` exact ORCID hits), EuropePMC name+affiliation/domain search (`182` records), PubMed EFetch XML (`115` records covering both `"He, Yuqing"` and `"He, Yu-Qing"`), and explicit seed DOI resolution provided complete coverage of the 31 PMCID papers.

## 2. Guardrail & Screening Summary

- **ICLAC v14 Cross-Contamination**: `0` hits (strict mammalian wet-lab cell-culture context required; rice cultivars/lines/markers such as `MH63`, `ZS97`, `NIP`, `F1`, `F2`, `T1`, `BC3F2`, `NIL`, `RIL`, `SSR` are completely excluded).
- **Same-row `F == R` copy-paste**: `0` hits.
- **Homopolymer / Excel corruption (`#REF!`, `#N/A`, scientific notation)**: `0` hits.
- **Bio `statcheck` & Table Math**: `0` issues parsed/flagged.
- **Excluded False Positives (`2` rows, `0%` FP guardrail)**: In `PMC9820973` (`10.3390/ijms24010849`), `ijms-2008929-supplementary.xlsx` (`Supplementary Table S2` & `S3`) are CRISPR/Cas9 allele-editing alignment tables comparing T0 mutants (`wx-fgr-s5`, `wx-fgr-r6`) to `WT`; retaining an unedited WT allele sequence at `OsBADH2` / `Wx` is expected and benign.

## 3. Verified Finding: 3 Exact F+R qRT-PCR Primer-Pair Duplications (`PMC11050437`)

- **Paper**: *Fine Mapping of Five Grain Size QTLs Which Affect Grain Yield and Quality in Rice.* — *International Journal of Molecular Sciences* (2024)
- **Identifiers**: DOI `10.3390/ijms25084149` | PMID `38673733` | PMCID `PMC11050437`
- **Target Author Role**: Last and **sole corresponding author** (`Yuqing He`, `corresp`)
- **File**: `Table_S2.xlsx` (sheet `sheet1`, table title `Table S3 Primers used in this study`, qRT-PCR primer block beginning at row 436)
- **Attribution**: **Probable supplementary primer-table copy-paste / assembly error** (NOT an allegation of intentional fabrication). All six gene names are listed as distinct cell-cycle genes measured by qRT-PCR in the article text; verification against the lab's synthesized oligo records and/or a publisher correction is recommended.

| Finding ID | Gene A (Rows) | Gene B (Rows) | Identical Forward Primer (5'→3') | Identical Reverse Primer (5'→3') |
| --- | --- | --- | --- | --- |
| `R140-SEQ-01` | `CDKA1` (R438–R439) | `CDKA2` (R440–R441) | `GGTTTGGACCTTCTCTCTAAAATGC` (25 nt) | `AGAGCCTGTCTAGCTGTGATCCTT` (24 nt) |
| `R140-SEQ-02` | `CYCA2.1` (R442–R443) | `CYCA3;2` (R446–R447) | `AGGTTGTCAAGATGGAGAGCGA` (22 nt) | `CGCTTTTTGTCTTCCTGGCA` (20 nt) |
| `R140-SEQ-03` | `CYCB1;1` (R450–R451) | `CYCIaZm` (R466–R467) | `CACTCTCAAGCACCACACTGGA` (22 nt) | `ACAACCCTCAGCTTGCTCTCAG` (22 nt) |
