# Modality 2 Audit Report — Rank 105: Guoliang Qing (卿国良)

- **ORCID**: `0000-0002-7892-2860` | **OpenAlex**: `A5086942958`
- **Affiliations**: Medical Research Institute, Wuhan University (formerly UPenn Celeste Simon lab / Rutgers Gutiao Xiao lab)
- **Seed DOIs**: `10.1038/s41467-021-27609-6` (`PMC8748958`, unretracted, no notice); `10.1038/s41467-024-46572-6` (`PMC10944511`, unretracted, no notice)
- **Modality 2 Overall Verdict**: **CLEAN (`0` L1 oligo errors, `0` L2 ICLAC Table-1 hits, `0` L2 statcheck/math alerts)**

## 1. Corpus Disambiguation & Era/Role Split

- **Verified non-notice papers**: `83` (years `2004-2026`)
- **Retracted papers**: `0` | **Existing PubMed/Crossref errata**: `3`
- **Rejected homonyms**: `25` (`20` metadata-stage + `5` XML-stage, predominantly **Guangyan Qing** polymer/chiral biointerface materials papers)
- **All verified papers by era**: `{'WHU_China': 65, 'US_China_collab': 7, 'UPenn_US': 11}`
- **All verified papers by role**: `{'middle': 38, 'corresponding_last': 25, 'co_corresponding': 2, 'first': 18}`
- **Non-notice PMCIDs attempted**: `36` | **Unique full-text JATS XMLs scanned**: `22`
- **Scanned XMLs by era**: `{'WHU_China': 16, 'US_China_collab': 3, 'UPenn_US': 3}`
- **Scanned XMLs by role**: `{'corresponding_last': 10, 'co_corresponding': 2, 'middle': 8, 'first': 2}`

## 2. Oligonucleotide BLAST-short Verification (0% FP)

- **Local DBs**: `human_transcripts` (254,065 entries) & `mouse_transcripts` (142,361 entries) via `blastn -task blastn-short -num_threads 4` on R1
- **Papers with extracted XML oligos**: `5/5 (100.0%) CLEAN`
- **Unique oligo sequences BLASTed**: `34` (`{'sgRNA': 3, 'primer_unspecified': 8, 'ChIP_genomic': 15, 'cloning_mutagenesis': 5, 'RT_qPCR': 3}`)
- **ESM `.docx/.xlsx` availability note**: Official legal OA downloads were attempted via EuropePMC REST API, Springer Nature, and PMC under `timeout<=20s`; remote endpoints returned `ReadTimeout`/`ConnectionError`/`HTTP 503-403` (zero anti-bot bypass performed). Therefore oligo coverage reflects **PMC JATS XML full-text & inline sequences** only.
- **Verified oligo breakdown (all CLEAN)**:
  - `PMC8577318` (*Cancer Res* 2021, US_China_collab, middle): `shDLST1` hairpin `CCCTAGTGCTGGTATACTATA` -> exact `DLST(+)` match.
  - `PMC8311795` (*Front Cell Dev Biol* 2021, WHU_China, co_corresponding): all 4 RT-qPCR pairs (murine `Rag1`/`Rag2`, human `RAG1`/`RAG2`) match exact target gene & species on opposite strands; ChIP (`Hes1`, `Nanog`, `Rag2` enhancers) & pGL3 cloning/mutagenesis oligos cleanly segregated.
  - `PMC7668192` (*Clin Transl Med* 2020, WHU_China, corresponding_last): `STING1` ChIP F/R -> exact `STING1(+)`/`STING1(-)` match.
  - `PMC4730187` (*Sci Rep* 2016, WHU_China, middle): `CDKN1A` (`p21`) promoter ChIP primers -> exact `CDKN1A(-)` reverse + upstream promoter forward.
  - `PMC10944511` (*Nat Commun* 2024, WHU_China, corresponding_last, seed): generic CRISPR sgRNA scaffold & adapter primers (non-gene-targeting).

## 3. ICLAC v14 & Clinical/ML Math Scan

- **ICLAC v14 loaded**: `608` entries (`560` Table-1 `no_authentic_stock`, `48` Table-2 `authentic_stock_known`), hyphen-normalized, reference lists excluded.
- **ICLAC Table-1 (`L2`) verified hits**: **`0/22 (22/22 = 100.0% CLEAN)`**.
- **False positive cleared**: `PMC10944511` token `T409` is verbatim `"MYCN-amplified T409 and MYCN-nonamplified T423 primary neuroblastoma tumor"` (internal PDX tumor ID, **NOT** oral SCC cell line `ICLAC-00427`).
- **ICLAC Table-2 (`L3` info-only)**: `HPB-ALL` (`ICLAC-00290`, authentic stock held at DSMZ ACC-483 / RIKEN RCB1935) appears in 3 **middle-author** T-ALL papers (`PMC8252940`, `PMC7321798` [declares STR authentication], `PMC6189109`).
- **Math / `statcheck` / fraction-pct / OR-HR-RR CI**: `18/22` XMLs contained p-values; `0` formal statcheck/fraction/CI mismatches detected.

## 4. Existing Publisher Notices Context (Not New Modality-2 Hits)

| Year | Journal | DOI | Role / Era | Notice | Live Crossref Check |
|---:|---|---|---|---|---|
| 2023 | Cell Insight | `10.1016/j.cellin.2022.100075` | `corresponding_last` / `WHU_China` | `10.1016/j.cellin.2024.100148` | `updated-by` Erratum confirmed |
| 2021 | Carcinogenesis | `10.1093/carcin/bgaa119` | `corresponding_last` / `WHU_China` | `10.1093/carcin/bgag057` (`PMID 43138062`) | PubMed `Erratum in` confirmed |
| 2015 | J Pathol | `10.1002/path.4429` | `corresponding_last` / `WHU_China` | `10.1002/path.4570` | `updated-by` Correction confirmed |

## 5. Hygiene Verification

- All downloads, XML parsing, ICLAC scanning, and local `blastn-short` executed strictly on remote server **R1**.
- Zero server home-directory path leaks and zero raw email addresses in all synced deliverables.
- Bulky temporary directories (`xmls/`, `esm/`, `blast_*.tsv`, `queries.fa`) cleaned up on R1.
