# Modality 1 Forensic Audit Report — Rank 54: Zhiqiang Liu (刘志强)

- **ORCID**: `0000-0002-0677-8097`
- **OpenAlex ID**: `A5100415088` *(Note: OpenAlex author profile reports `353` works due to severe homonym inflation for the common name "Zhiqiang Liu"; OpenAlex works API returned HTTP 429 during harvest, so disambiguation strictly anchored on ORCID + PubMed + EuropePMC + Crossref.)*
- **Seed DOIs**: `10.1038/s41467-021-21386-y`, `10.1038/s41467-023-37013-x`, `10.1038/s41467-025-56506-5`
- **Verified Career Timeline (ORCID)**:
  - Shandong Cancer Hospital (2023–present)
  - Tianjin Medical University, Dept. of Physiology & Pathophysiology (2015–2023)
  - University of Texas MD Anderson Cancer Center, Lymphoma & Myeloma (2010–2015)
  - University of Texas Health Science Center at San Antonio, Pathology (2008–2010)
  - Education: Peking University, Biochemistry & Molecular Biology (2005–2008)

## 1. Clean Career Denominators & Homonym Purge

| Metric | Count |
|---|---:|
| Raw ORCID works | 54 |
| Raw PubMed PMIDs | 516 |
| Raw EuropePMC works (`AUTHORID`) | 55 |
| Total merged unique candidates | 554 |
| **Purged homonyms (exact)** | **479** |
| **Clean retained career papers** | **75** |
| Clean papers with DOI | 71 |
| Clean OA papers | 21 |
| Publication year span | 2008–2026 |

- **Purge breakdown**: `insufficient_identity_evidence`: 476, `homonym_unrelated_topic`: 2, `homonym_bad_institution`: 1.
- **Author role breakdown** (resolved via PubMed XML + Crossref):
  - `last_or_corresponding`: **24**
  - `first`: **10**
  - `middle`: **35**
  - `unknown`: **6**

## 2. Official Notices Audit (Crossref + PubMed)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Published Corrigenda / Errata**: **2 unique papers** (6 deduplicated cross-database rows in `official_notices.csv`):
  1. `10.1016/j.canlet.2024.217388` (PMID `39653239`, *Cancer Letters* 2025, `last_or_corresponding`) — Corrigendum `10.1016/j.canlet.2025.217646` (PMID `40140323`).
  2. `10.1136/jitc-2023-007593` (PMID `37844994`, *Journal for ImmunoTherapy of Cancer* 2023, `middle`) — Erratum `10.1136/jitc-2023-007593corr1` (PMID `38101865`).
- Crossref API coverage: `61/71` DOIs queried cleanly (`10` hit HTTP 429; all papers with PMIDs were checked via PubMed XML `CommentsCorrectionsList` and `PublicationTypeList`).

## 3. Legal OA Source Data Excel OOXML Forensics

- **Papers with legally harvested `.xlsx` workbooks**: **4** (all 3 *Nature Communications* seed papers + `10.1002/ctm2.744`)
- **Total `.xlsx` workbooks inspected**: **8**
- **Workbook-wide OOXML `<f>` formula tags**: **279** (all in `10.1038_s41467-021-21386-y__41467_2021_21386_MOESM7_ESM.xlsx`: 111 explicit formulas + 168 shared-formula references)
- **Explicit formulas recomputed & matched**: **111 / 111 (0 mismatches)**
- **Hidden sheets / `xl/comments*.xml` / external links**: **0 / 0 / 0**
- **Verified Excel integrity hits (0% FP)**: **0**

### Manual Verification of Automated Flags (All Cleared as False Positives)

| Workbook | Automated Flags | Manual Forensic Verdict |
|---|---|---|
| `10.1038_s41467-025-56506-5__41467_2025_56506_MOESM6_ESM.xlsx` | `25 dup_blocks` (`Fig. 4`) | **CLEAN** — Fig. 4h–k reuse the identical `EZH2 mRNA` predictor column against 4 distinct targets (`CCL5`, `IL16`, `CSF1`, `DKK1`). |
| `10.1038_s41467-021-21386-y__41467_2021_21386_MOESM7_ESM.xlsx` | `25 dup_blocks` (`Fig 1`) | **CLEAN** — Fig 1b (`PC`/`NDMM`/`RRMM`) and Fig 1c (`non-mutaion`/`others`/`t(4;14)`) legitimately re-stratify the same patient cohort. All 111 explicit formulas exact-match. Minor note: `S Fig 2` row 12 ARP1 β-actin replicates 1 & 2 share `4544.355` (replicate 3 is `4681.184`). |
| `10.1038_s41467-023-37013-x__41467_2023_37013_MOESM8_ESM.xlsx` | `1 dup_col`, `6 dup_blocks` (`S Fig 9`) | **CLEAN** — Repeated `concentration` x-axis column (`0.1, 0.5, 1.0, 1.5, 2.0, 2.5, 5.0, 7.5`). |
| `10.1038_s41467-023-37013-x__41467_2023_37013_MOESM5_ESM.xlsx` | `2 dup_blocks` (`up`/`down`) | **CLEAN** — Coincidental rounded RNA-seq p-value/padj sequences across unrelated ENSG IDs. |
| Other 4 `.xlsx` workbooks (`MOESM3` ×2, `MOESM7` 2023, `CTM2-12-e744-s003.xlsx`) | None | **CLEAN** |

### Legacy Binary `.xls` Files Noted (Not OOXML `.xlsx`)
- `10.1038/s41467-023-37013-x`: `41467_2023_37013_MOESM6_ESM.xls`
- `10.1038/s41388-020-01590-8`: `41388_2020_1590_MOESM4_ESM.xls`
- `10.1038/s41467-021-21386-y`: `41467_2021_21386_MOESM4_ESM.xls`, `41467_2021_21386_MOESM5_ESM.xls`

## 4. Overall Modality 1 Verdict

**Zero retractions, zero expressions of concern, and zero verified Excel/OOXML fabrication findings.** Two official published corrigenda/errata are documented (one `last_or_corresponding` in *Cancer Letters* 2025, one `middle` in *J Immunother Cancer* 2023).
