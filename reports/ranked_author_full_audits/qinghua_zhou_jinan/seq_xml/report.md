# Rank 120 Modality 2 Audit Report: Qinghua Zhou (周庆华, Jinan University)

- **ORCID:** `0000-0003-0468-9266` | **OpenAlex:** `A5047351745`
- **Seeds:** `10.1038/s41467-022-28469-4` (2022, *Nat Commun*), `10.1038/s41467-026-68813-6` (2026, *Nat Commun*, `PMC12957315`, last/corr)
- **Verified Career Timeline (ORCID):** Professor, Jinan University (`2015–present`) | Postdoc, Yale University (`2013–2015`) | Ph.D., University of Colorado Boulder (`2006–2012`) | M.S., Tsinghua University (`2003–2006`) | B.S., Nankai University (`1999–2003`)

## 1. Strict Homonym Firewall & Corpus Summary

| Metric | Count |
|---|---:|
| PubMed broad `"Qinghua Zhou"[Author] OR "Zhou Qinghua"[Author]` | 701 |
| Excluded Sichuan Univ / West China / Tianjin lung cancer homonyms (`周清华`) | 492 (ESearch) + 21 (EFetch) |
| Other EFetch rejections (unverified affiliation/era / non-exact author) | 6 |
| **Verified homonym-free corpus** | **61** |
| Papers with PMCID (OA JATS XML fetched) | 46 / 46 (0 failures) |
| Legal OA ESM `.docx/.xlsx` fetched / CDN unavailable | 2 / 35 |

- **Era Split:** `{'Jinan_2015_present': 55, 'ORCID_verified_other': 2, 'Yale_2013_2015': 1, 'CU_Boulder_2006_2012': 3}`
- **Author Role Split:** `{'last/corr': 21, 'middle': 37, 'first': 3}`
- **Species Split (multi-label):** `{'human': 38, 'drosophila': 5, 'mouse': 20, 'C_elegans': 18, 'other/unclear': 7}`

*(OpenAlex `/works` returned HTTP 429; corpus anchored on ORCID Public API + PubMed ESearch/EFetch + Crossref. EuropePMC timed out from server; all 46 PMC JATS XMLs were harvested directly via NCBI EFetch `db=pmc` with 0 failures.)*

## 2. Oligonucleotide BLAST (`blastn-short`, `human_transcripts` & `mouse_transcripts`)

- **Total unique oligos extracted (`16–45 nt`):** `473` (tables: `186`, body: `236`, ESM: `51`)
- **Role breakdown:** `{'qPCR_RTPCR': 254, 'ChIP_promoter': 85, 'other_unclassified': 29, 'mutagenesis_cloning_genotyping': 17, 'siRNA_shRNA': 6, 'sgRNA_gRNA': 73, 'C_elegans_non_mammalian': 8, 'drosophila_non_mammalian': 1}`
- **Species segregation:** `{'human': 103, 'ambiguous': 114, 'mouse': 55, 'C_elegans': 201}` (**201 *C. elegans* oligos cleanly segregated** to prevent cross-species FPs)
- **Mammalian/ambiguous BLAST candidates:** `238` -> `219` transcript-matched | `19` no-hit | `17` gene-label mismatch candidates
- **No-hit triage:** All 19 no-hit sequences were verified non-mRNA artifacts or expected genomic targets (Cawthon Telomere/Albumin genomic DNA qPCR primers in `PMC12745842`, CRISPR/Cas9 sgRNAs targeting genomic/intronic regions in `PMC10550995`/`PMC7817833`/`PMC8850591`, concatenated hairpin shERas-1/2 in `PMC7005724`, and `Krt16` mouse primer).
- **Gene-label mismatch triage (17 candidates):** 15 are benign HGNC aliases or table typos (`P16`->`CDKN2A`, `P21`->`CDKN1A`, `TRF1`->`TERF1`, `TRF2`->`TERF2`, `Erbb1`->`Egfr`, `Mapk2k1/2/4`->`Map2k1/2/4`). Remaining 2:
  - **`R120-L2-002` (CONFIRMED `L2`, middle author `7/15`):** `PMC12745842` (`10.1111/acel.70347`, *Aging Cell* 2026) Table 1 `PRKN` primer pair (`AAATGCCCAGACAAGATGCC` / `GGCCTCTCACGACTGAGTT`) maps **100% (`20/20`+, `19/19`−, `mm=0`) to `PACRG`** (*Parkin Co-Regulated Gene*, distinct adjacent gene on chr6q26) with **zero hits on `PRKN`**.
  - **`R120-L3-003` (`L3` watch, middle author `7/15`):** `PMC12745842` Table 1 `BRAD1` (typo for `BARD1`) — reverse matches `BARD1` `20/20`, forward lacks a full-length `BARD1` transcript hit.

## 3. ICLAC v14 Scan (`608` entries, `567` active hyphen-normalized patterns, `<ref-list>` excluded)

- **46/46 XMLs scanned -> 4 raw hits:**
  - **`R120-L2-001` (CONFIRMED `L2`, `last/corr` `9/9`):** `PMC7005724` (`10.3389/fcell.2019.00375`, *Front Cell Dev Biol* 2019) — **`BGC-823` (`ICLAC-00570`, Table 1 `no_authentic_stock`, HeLa-contaminated)** used as a primary gastric cancer cell line (37 occurrences incl. *Materials and Methods -> Cell Culture*).
  - **`R120-L3-001` (`L3` info-only):** `PMC7005724` — **`SMMC-7721` (`ICLAC-00554`, Table 1)** literature discussion mention only (1 occurrence).
  - **`R120-L3-002` (`L3` info-only, middle `17/27`):** `PMC8027668` (`10.1038/s41423-020-0515-7`, *Cell Mol Immunol* 2021) — **`BJAB` / `BJA-B` (`ICLAC-00031`, Table 2 `authentic_stock_known`)** target line in killing assays.
  - **`R120-FP-001` (FP Excluded):** `PMC10550995` (`10.1038/s41467-023-41757-x`) — **`ACC2`** is the lipid-synthesis gene *ACACB*, not the cell line.

## 4. `statcheck`, Existing Notices & Crossref Status

- **`statcheck`:** `46` XMLs checked, **`0`** decision-error findings.
- **Seeds Crossref Status:** `10.1038/s41467-022-28469-4` (200 OK, no retraction/update notice, 99 citations); `10.1038/s41467-026-68813-6` (200 OK, no retraction/update notice, 4 citations).
- **Pre-existing PubMed `ErratumIn` / Author Corrections (3):**
  1. `10.1038/s41556-025-01829-0` (*Nat Cell Biol* 2026, middle 8/9) -> Author Correction `10.1038/s41556-026-02017-4` (`PMID:42303820`).
  2. `10.1038/s41467-023-41757-x` (*Nat Commun* 2023, last/corr 14/14) -> Author Correction `10.1038/s41467-024-51312-x` (`PMID:39168977`).
  3. `10.1093/nar/gkab174` (*Nucleic Acids Res* 2021, middle 17/19) -> Erratum `10.1093/nar/gkab365` (`PMID:34009338`).

## 5. ESM CDN Gaps & Limitations

- Only `2` supplementary `.docx/.xlsx` files were directly downloadable via legal OA endpoints; `35` links returned CDN/HTTP errors (`{'404': 18, '200': 1, '-1': 16}`) without anti-bot bypass. Additional primer tables embedded in inaccessible Springer Nature ESMs or PDF-only supplements were not parsed.

## 6. Final Verdict Totals

- **`L1`:** `0` | **`L2`:** `2` (`R120-L2-001` `last/corr`, `R120-L2-002` `middle 7/15`) | **`L3`:** `3` | **`FP` excluded:** `1`
