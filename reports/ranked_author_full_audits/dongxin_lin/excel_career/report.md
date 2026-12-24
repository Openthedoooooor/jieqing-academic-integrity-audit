# Full-Career Disambiguation, Official Notice Census & Source Data Excel OOXML Audit — Dongxin Lin (林东昕)

- **ORCID:** `0000-0002-8723-8868`
- **Primary OpenAlex ID:** `A5100674237` (merged with `A5018082428` [same ORCID] and 5 exact-match CAMS split profiles)
- **Affiliations:** Sun Yat-sen University Cancer Center (SYSUCC, Guangzhou); National Cancer Center / Cancer Hospital, CAMS & PUMC (CHCAMS, Beijing)
- **Master Ranking Context:** Prompt Rank #24 (Batch 5); master ranking CSV records `overall_rank=25`, `batch_number=4`
- **Audit Scope:** Full career disambiguation, 100% PubMed + Crossref official notice census, and legal OA Source Data Excel raw OOXML (`xl/worksheets/*.xml`) audit (0% false-positive discipline)

---

## 1. Career Disambiguation & Fair Attribution Stratification

- **Raw OpenAlex profiles screened:** 19 (**7 accepted**, **12 external homonym profiles rejected**, including Dongxin Lin at Foshan Maternity & Child Health Care Hospital, Dongxin Lin at Fuzhou University, De-Chen Lin, Dongmei Lin, and Dongliang Lin).
- **Raw merged works:** 463 (all 441 works from `A5100674237` + 10 from `A5018082428` + 5 CAMS split profiles).
- **Internal homonyms purged:** 4 (e.g., *Human Reproduction* 2005 cryptorchidism, *Int J Vaccines Immun* 2022 COVID-19 vaccine).
- **True disambiguated career corpus:** **459 works**
  - **By type:** `article` 388, `conference-abstract` 28, `review` 24, `erratum` 11, `book-chapter` 3, `dataset` 2, `editorial` 2, `letter` 1
  - **By authorship role:** `Middle` 195, `Last` 97, `Corresponding (non-last)` 63, `Last & Corresponding` 62, `First` 26, `Consortium (>90 authors, truncated)` 10, `Sole` 6
  - **Collaboration stratification (transparent fair attribution):**
    - No listed key collaborator: **313** works
    - **Xiaoping Miao:** **94** works
    - **Jian Zheng:** **41** works
    - **Chen Wu:** **12** works
    - **Jianbo Tian:** **4** works

*(Note: 100% of the 4 confirmed L1 seed DOIs are present in the disambiguated ledger; 3/4 — `s41467-019-09712-x`, `s41467-021-23904-4`, and `s41588-022-01173-1` — are co-authored with **Jian Zheng** at SYSUCC.)*

---

## 2. Full-Career Official Notice Census (PubMed + Crossref)

- **Coverage:** **402/402** unique PMIDs resolved via PubMed `efetch`; **345/375** unique DOIs resolved via Crossref API.
- **Retractions:** **0**
- **Expressions of Concern (EOC):** **1 paper** (2 linked notice records) — *NEW finding*:
  - **Original paper:** `10.1016/j.ajhg.2015.02.017` (*Am J Hum Genet*, 2015, PMID `25839328`) — *"Genomic Analyses Reveal Mutational Signatures and Frequently Altered Genes in Esophageal Squamous Cell Carcinoma"*
  - **EOC Notice:** `10.1016/j.ajhg.2026.09.012` (*Am J Hum Genet*, 2026 Nov 5; 113(11):2374, PMID `42808262`)
  - **Fair attribution:** Dongxin Lin is a **Middle co-author** (non-corresponding, non-last).
- **Corrections / Errata:** **13** corrected articles and **12** correction/erratum notice records.

---

## 3. Legal OA Source Data Excel Raw OOXML Audit

- **Discovery:** 43 candidate articles scanned (34 Nature Portfolio `10.1038/`); **20 papers** had legal OA `.xlsx` files (**10 papers with 55 labeled Source Data workbooks**, plus 10 papers with unlabeled `ESM_XLSX` files only).
- **Audited:** **54/55** Source Data workbooks across **9 unique Nature Portfolio papers** (1 workbook skipped: `10.1038/s41467-023-41861-y` `41467_2023_41861_MOESM8_ESM.xlsx`, >40 MB cap).

### A. Seed Excel L1s — 3/3 Verbatim Re-Verified from Raw `xl/worksheets/*.xml`

| Seed DOI | Year / Journal | Role & Collab | Workbook | Raw OOXML Verification (0 formulas) |
| :--- | :--- | :--- | :--- | :--- |
| `10.1038/s41467-021-23904-4` | 2021 *Nat Commun* (PMID `34158490`) | Last & Corr; Jian Zheng | `41467_2021_23904_MOESM7_ESM.xlsx` (19 sheets, creator=`X-Ice man`) | **CONFIRMED:** 159 hardcoded Seahorse OCR/ECAR cells shifted by exact keyboard-sequence constant offsets: `Fig 2!K73:N84 → Fig S10!P22:S33` (`-1.23456` ×11, `-4.23456` ×4, `-7.23456` ×4, `+5.12341` ×4); `Fig S9!Q34:S45 → Fig S10!T6:V17` (`+21.3456` ×11, `+31.3456` ×8); `Fig S3!C50:H61 → Fig S12!AA38:AF49` (`-17.4642` ×9, `-5.8631` ×7, `+4.13687` ×7, `+2.5358` ×6); `Fig S12!H78:H80 → I78:I80` (`+40/+60/+70`). |
| `10.1038/s41467-019-09712-x` | 2019 *Nat Commun* (PMID `31015415`) | Last & Corr; Jian Zheng | `41467_2019_9712_MOESM9_ESM.xlsx` (12 sheets) | **CONFIRMED:** `Fig 6` (`xl/worksheets/sheet6.xml`) exhibits **18 distinct 4-decimal fractional tails occurring ≥3×** across integer-shifted cells (e.g., `.8568` at `D6=1.8568`, `G11=4.8568`, `D37=0.8568`; `.4889` at `H7/F27/G38`; `.2458` at `J9/H29/H40`; `.6314` at `E17/L28/L39`). |
| `10.1038/s41588-022-01173-1` | 2022 *Nat Genet* (PMID `36071173`) | Corr (non-last); Jian Zheng | `41588_2022_1173_MOESM10_ESM.xlsx` & `MOESM15_ESM.xlsx` | **CONFIRMED:** Exact 16-digit float verbatim across two separate workbooks: `Ex_Fig.3p!I18` (`xl/worksheets/sheet4.xml`): `<c r="I18" s="7"><v>8.315431360282975E-5</v></c>` and `Ex_Fig.6p!I4` (`xl/worksheets/sheet4.xml`): `<c r="I4" s="7"><v>8.315431360282975E-5</v></c>`. |

*(Note: 4th seed DOI `10.1038/s41467-026-76940-3` is a **Primer/shRNA BLAST** seed L1; its Excel Source Data workbook `41467_2026_76940_MOESM9_ESM.xlsx` is clean — see below.)*

### B. New Excel Anomalies & Clean Controls (`6/9` Clean Controls, 0 New L1s, 0% FP)

After stripping IEEE-754 floating-point noise, checking integer-denominator discretization, reading embedded author notes, and running constant-offset shift detection across all non-seed workbooks:

- **New confirmed Excel L1 anomalies:** **0**
- **Clean controls (`6/9` unique audited Nature Portfolio Source Data papers):**
  1. `10.1038/s41467-020-17492-y` — scRNA-seq `Percent.mito` rational fractions (`1/39`, `1/45`, `1/52`, `2/59`, `1/74`).
  2. `10.1038/s41467-021-25539-x` — Large omics table (2.94M cells); 0 fabricated anomalies.
  3. `10.1038/s41588-023-01568-8` — 0 true ≥10 sig-digit duplicates; 0 constant shifts.
  4. `10.1038/s41556-025-01667-0` — `MOESM31` (`Extended Data Fig. 8a`) initially flagged 6 repeated 15-digit floats across drugs, **proven exact integer/2059 normalization discretization** (`sum_err=2.39e-12` across 12 cells).
  5. `10.1038/s41467-026-76940-3` — Excel Source Data **clean**: repeated `Fig3` values explicitly documented by authors in `Fig3!F62` (`#Repeated values reflect maximum-Ct substitution for undetected samples.`).
  6. `10.1038/s41590-026-02708-y` — **14/14** Source Data workbooks clean across every check.

---

## 4. Deliverables

- `career_ledger.csv` — 459 disambiguated career works with roles & collaboration tags
- `official_notices.csv` — 27 official notice records (0 retractions, 1 EOC [2 rows], 13 corrected, 12 correction notices)
- `excel_verdicts.json` — workbook-level raw OOXML metrics & 0%-FP verdicts for all 55 queued workbooks
- `summary.json` — structured machine-readable summary
- `report.md` — this report
