# Modality 2 Audit Report — Rank 51: Xu Chen (Sun Yat-sen Memorial Hospital, SYSU)

- **Author**: Xu Chen (`ORCID: 0000-0002-8425-036X` | `OpenAlex: A5100385737` — *note: OpenAlex profile is conflated with non-SYSU homonyms; strict `<front>` XML author + SYSU affiliation verification enforced*)
- **Institution**: Department of Urology, Sun Yat-sen Memorial Hospital, Sun Yat-sen University
- **Scope**: Primer/siRNA/sgRNA BLAST (`human_transcripts` & `mouse_transcripts`, `-num_threads 4`) + ESM `.docx`/`.xlsx` tables + PMC JATS XML ICLAC v14 Table-1 + Closed-form Clinical/ML Math & `statcheck`

## 1. Disambiguated Corpus & Clean Denominators
- **Initial Candidate PMCIDs Harvested**: `59/59 (100.0%)` PMC JATS XMLs downloaded (`0` parse errors).
- **Strict XML-Level Verification (`Xu Chen` + `Sun Yat-sen` in `<front>`)**:
  - **26** strictly verified Xu Chen SYSU XMLs (`18` full-body `> 500` chars, `8` meta-only)
  - **33** XMLs **purged** (caught PubMed `ArticleIdList` reference-link collisions / non-SYSU homonyms, including `PMC5813207` hepatoma `BEL-7402`/`SMMC-7721`, `PMC13201667`, and `PMC7599252` — preventing any false positives!)
  - *(Note: Seed `PMC11558147` / `10.1002/advs.202405997` is verified by ORCID/seed attribution with Xu Chen listed as author, though its Wiley XML `<front>//<aff>` lacked literal `sun yat-sen` text.)*
- **Role Breakdown (`n=26` verified XMLs)**: `corresponding_last`: 4, `co_corresponding`: 6, `middle`: 12, `first`: 4.
- **Shared vs. Independent Split**:
  - **Shared w/ Tianxin Lin (R33)**: `20` verified XMLs (`15` full-body)
  - **Independent (no Tianxin Lin)**: `6` verified XMLs (`3` full-body) — **`0` L1s, `0` L2s, `0` math alerts**

## 2. Confirmed L1 Oligonucleotide / ESM Findings (`4` total — ALL `4/4` Shared w/ Tianxin Lin, `0` Independent)

| # | DOI / PMCID | Year / Journal | Xu Chen Role | Attribution | Exact Verified Defect |
|---:|---|---|---|---|---|
| 1 | `10.1002/advs.202405997` / `PMC11558147` | 2024 *Adv Sci* | `last_non_corr_flag` | **Shared w/ Tianxin Lin** (Seed #1) | `siDUSP2` (`CGAACTCGAAATAACAACA`) → **19/19 (0 mm, plus)** exact match to human **`DNMT3B`** via local `blastn-short`. *(Wiley binary `ADVS-11-2405997-s001.docx` gated on PMC CDN.)* |
| 2 | `10.1038/s41467-025-63377-3` / `PMC12381121` | 2025 *Nat Commun* | `corresponding_last` | **Shared w/ Tianxin Lin** (Seed #2) | Directly verified in `41467_2025_63377_MOESM3_ESM.xlsx`: `GFP` F/R (`Supp Data 4 r6`) → **22/22 (0 mm)** human **`RB1`**; `MAX` F/R (`Supp Data 4 r12`) → canonical `EGFP` (no `MAX` match, best human 21/21 mm=2); `siRNA(MUC1)` (`Supp Data 2 r18`) → no `MUC1` match (best human `OR2J4P` 19/21 mm=1). |
| 3 | `10.1186/s12943-019-1037-8` / `PMC6585145` | 2019 *Mol Cancer* | `co_corresponding` | **Shared w/ Tianxin Lin** (Seed #3) | Directly verified in `MOESM3_ESM.docx` (`Table S3`) vs `MOESM14_ESM.docx` (`Table S10`): **6 consecutive rows verbatim copy-pasted** (`Scramble`→`AR-1`, `beta-actin`→`LBCS-2`, `U6`→`AR-2`, `LBCS` FISH→`LBCS-3`, `U6` FISH→`AR-3`, `LBCS-even-1`→`LBCS-mut-1`). |
| 4 | `10.1186/s13046-021-01989-5` / `PMC8215817` | 2021 *J Exp Clin Cancer Res* | `corresponding_last` | **Shared w/ Tianxin Lin** (Cross-verified R33) | Directly verified in `13046_2021_1989_MOESM1_ESM.docx` (`Table 2`, Springer CDN HTTP 200): `PLK1 Forward` (`GGATGATTCAGTGCCATTTTGCC`) is a **verbatim copy-paste** of the preceding `CDK1 Reverse` cell, paired with genuine `PLK1 Reverse` (`ACCTTGGTGGAATGGTCAGGC`). |

## 3. ICLAC v14 Table-1 Misidentified Cell Line Scan (`L2`)
- **Database**: `560` Table-1 entries (`681` compiled regex patterns)
- **Verified Full-Body XMLs Scanned**: **`18`**
- **Raw Context Hits**: `6` — **ALL `6` manually excluded**:
  - `5` papers (`PMC10329682`, `PMC10403854`, `PMC12271312`, `PMC12381121`, `PMC3585861`): authentic `HEK-293T` cells (not ICLAC-00063 `HEK`).
  - `1` paper (`PMC4599275`): `McCoy's 5a` culture medium (not ICLAC-00079 `McCoy` cell line).
- **Result**: **`0` true Table-1 `L2` hits (`18/18 = 100.0%` CLEAN)**

## 4. Closed-Form Clinical / ML Math & `statcheck`
- **Verified Full-Body XMLs Scanned**: **`18`**
- **OR / HR / RR / 95% CI Effect Estimates Checked**: **`26`** → **`0` alerts (`18/18 = 100.0%` CLEAN)**
- **`statcheck` Prose Tests (`t`/`F`/`chi2`)**: `0` formatted APA-style tests found.
