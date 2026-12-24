# Modality 2 Audit Report — Rank 131: Wenjie Zheng (郑文洁, PUMCH)

- **Institution**: Peking Union Medical College Hospital (PUMCH), Chinese Academy of Medical Sciences & Peking Union Medical College (Dept. of Rheumatology and Clinical Immunology)
- **ORCID**: `0000-0002-3165-8185` | **OpenAlex ID**: `A5008382096`
- **Seeds**: `10.1038/s41467-024-53528-3` (`PMC11513106`), `10.1038/s41467-025-63348-8` (`PMC12405474`)
- **Overall Modality-2 Verdict**: **CLEAN — `0` confirmed L1/L2 findings**

## 1. Corpus & Homonym Firewall (PUMCH `郑文洁` vs Jinan Univ `郑文杰`)
- PubMed ESearch anchors: ORCID `0000-0002-3165-8185` (`24`), PUMCH/CAMS/Rheumatology affiliation (`190`), rheumatology keyword (`131`).
- **Candidate pool EFetched cleanly (strict article-level `ArticleIdList`)**: `193` PMIDs.
- **Kept clean PUMCH Rheumatology corpus**: **`159`** papers (`89` exact name + PUMCH affiliation, `26` exact name + PUMCH paper + rheum/co-author anchor, `24` exact ORCID, `19` exact name + rheumatology affiliation, `1` co-author network + rheum).
- **Rejected from candidate pool**: **`34`** papers (`other_homonym_or_insufficient_anchor`).
- **Quarantined Jinan Univ Chemistry/Selenium `郑文杰` homonym probe**: **`110`** separate PubMed records excluded from the clean corpus.
- Note: OpenAlex API returned `0` records for `A5008382096` during this run, so the corpus was anchored directly on PubMed EFetch XML + ORCID + EuropePMC.
- **Full-text OA coverage**: `74` PMCIDs identified; **`70` OA PMC JATS XMLs** (`69` primary articles/reviews + `1` Author Correction `PMC11698940`) and **`103` supplementary/text files** (`33` genuine `.docx/.xlsx/.csv` ESMs across `17` papers + `70` PMC `.txt` files) audited.

## 2. Primer / siRNA / shRNA / sgRNA BLAST (`human_transcripts` & `mouse_transcripts`)
- Extracted `167` oligo mentions (`99` unique sequences, length 16–60 nt) across XMLs and ESM `.docx/.xlsx/.csv` files.
- BLAST (`blastn-short`, 4 threads): `77/99` human hits, `49/99` mouse hits.
- `39` automated pre-manual mismatches were **all manually verified as 0%-FP** (accurate RT-qPCR/siRNA targets across `PMC12405474`, `PMC13796901`, `PMC13822012`, `PMC8714896`, `PMC7961047`, or properly segregated CRISPR/genotyping/miRNA/tRF/chicken DT40 oligos).
- **Confirmed L1/L2 mismatches**: **`0`**.
- **Minor L3 label typo (transparency only)**: `PMC12405474` (`10.1038/s41467-025-63348-8`, `MOESM7_ESM.xlsx`), row 16 label reads `CD80_R` directly beneath `CD86_F`, while the sequence `GGAAACGTCGTACAGTTCTGTG` accurately targets human `CD86`.

## 3. ICLAC v14 Cell-Line Misidentification Screen (`608` entries, `<ref-list>` excluded)
- **Confirmed L1/L2 primary lab use**: **`0`**.
- All `7` raw hits manually verified as FP / L3 info-only: `HEK` (`HEK293T` in `PMC10110724` & `PMC8920342`), `Yamada` (author citation in `PMC13488643`), `T1` (tumor stage in `PMC13822012`), `207` (numeric mean in `PMC4075418`), `CCL13` (chemokine gene in `PMC9635113`), and `HEp-2` (clinical ANA assay substrate mention in `PMC6160051`).

## 4. Clinical/ML Math, `statcheck` & Pre-existing Published Notices
- **`statcheck` errors**: **`0`**.
- **OR/HR/RR 95% CI containment / extreme asymmetry errors**: **`0`**.
- **Fraction-percentage check**: `1` benign ratio format (`PMC9589299`: `Male/female (male%) 30/30 (50%)`), and `1` minor L3 table transcription typo (`PMC4452326`, `10.1155/2015/540738`: `Rash 5/17 (41.2%)` where `5/17 = 29.41%`, adjacent column `21/51 (41.2%)`, `7/17 = 41.18%`; reported `p = 0.300` vs Fisher `p = 0.5654`).
- **Pre-existing published journal notices (3, disclosed — NOT new findings)**:
  1. Seed 1 `10.1038/s41467-024-53528-3` (`PMC11513106`): Author Correction `10.1038/s41467-024-55702-z` (`PMID 39753557`, `PMC11698940`, Jan 2025) — Fig. 2H inadvertent graph reuse from Fig. 2G (raw Source Data accurate) + Fig. 4/5 legend text.
  2. `10.1007/s10067-020-05026-2` (`PMID 32394216`): Correction `10.1007/s10067-020-05206-0` (`PMID 32519047`, Aug 2020) — incomplete Funding information.
  3. `10.1186/s13075-022-02938-z` (`PMID 36333776`, `PMC9635113`): Correction `10.1186/s13075-022-02962-z` (`PMID 36527058`, Dec 2022).
