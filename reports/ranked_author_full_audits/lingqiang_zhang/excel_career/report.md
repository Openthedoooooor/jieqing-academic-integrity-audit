# Rank 80 — Lingqiang Zhang (张令强) | Modality 1: Career Disambiguation, Official Notices & OA Source Data Excel OOXML Forensics

## 1. Subject Identity & Homonym Guardrail
- **Name**: Lingqiang Zhang (张令强)
- **Primary Affiliation**: State Key Laboratory of Proteomics / Beijing Institute of Lifeomics / Beijing Proteome Research Center / National Center for Protein Sciences Beijing (NCPSB) / Academy of Military Medical Sciences (AMMS)
- **ORCID**: `0000-0002-9795-2141` | **OpenAlex**: `A5036670052`
- **Known Seeds**: `10.1038/s41467-018-07895-3`, `10.1038/s41467-019-10824-7` (both 2/2 recovered & verified as `last_or_corresponding`)
- **API Note**: OpenAlex works endpoint returned HTTP 429 (shared daily IP budget exhausted on R2); career disambiguation completed via ORCID Public API (`28` work groups) + EuropePMC (`56` ORCID, `211` full-name, `11` Zhang LQ+aff, `254` Zhang L+aff) + PubMed E-utilities (`1,217` PMIDs; `1,266` XML parsed) + Crossref (`197/216` DOIs HTTP 200).

### Two-Stage Homonym Purge (0% False-Positive Guardrail)
- **Raw merged unique candidates**: **1271**
- **Stage 1 automated purge**: **1014**
- **Stage 2 QA purge**: **40** (Qilu Hospital ENT, PUMCH ENT, Xi'an Jiaotong Univ Hepatobiliary Surgery, Yidu Central Hospital of Weifang, Qinghai Univ Hepatopancreatobiliary Surgery, pre-2002 records without core affiliation, and zero-coauthor non-core-aff records)
- **Total purged homonyms**: **1054**

## 2. Clean Career Denominator & Role Breakdown
- **Clean career records (incl. 13 linked notice records)**: **217** (`2003-2026`)
- **Clean original/review articles (excl. notice records)**: **204**
- **Role breakdown (all clean records)**: `last_or_corresponding`: **82**, `first`: **3**, `middle`: **132**
- **Role breakdown (articles only)**: `last_or_corresponding`: **76**, `first`: **3**, `middle`: **125**
- **PMC / OA records**: **115** (`hasSuppl` flagged on EuropePMC: **80**)

### Seed Paper Status
| DOI | PMID | PMCID | Year | Role | Excel Workbooks |
|---|---|---|---|---|---|
| `10.1038/s41467-018-07895-3` | 30683852 | PMC6347643 | 2019 | `last_or_corresponding` | 2 (1 `.xlsx` clean, 1 `.xls` inventoried) |
| `10.1038/s41467-019-10824-7` | 31266968 | PMC6606649 | 2019 | `last_or_corresponding` | 2 (2 `.xlsx` clean) |

## 3. Official Notices Audit (Crossref + PubMed)
- **Crossref DOIs checked (HTTP 200)**: **197 / 216**
- **Retractions**: **0** *(Note: retracted `10.4238/2015.december.23.19` in Genet Mol Res was a verified homonym at Yidu Central Hospital of Weifang, Shandong, and was purged in Stage 2 QA.)*
- **Expressions of Concern**: **0**
- **Corrections / Errata**: **18 unique articles** (incl. seed `10.1038/s41467-018-07895-3`):
  - `10.1007/s11010-009-0218-y`
  - `10.1016/j.celrep.2024.114487`
  - `10.1016/j.febslet.2010.05.033`
  - `10.1016/j.yexcr.2017.03.033`
  - `10.1038/emboj.2011.155`
  - `10.1038/ncb1760`
  - `10.1038/onc.2013.340`
  - `10.1038/s41418-019-0458-7`
  - `10.1038/s41418-022-00960-x`
  - `10.1038/s41419-021-04135-3`
  - `10.1038/s41422-018-0008-8`
  - `10.1038/s41422-020-00443-z`
  - `10.1038/s41467-018-03121-2`
  - `10.1038/s41467-018-07025-z`
  - `10.1038/s41467-018-07895-3`
  - `10.1038/s41586-024-08280-5`
  - `10.1038/sigtrans.2016.24`
  - `10.1083/jcb.201609073`

## 4. Legal OA Source Data Excel OOXML Forensics
- **Unique Excel workbooks analyzed**: **259** across **32** papers (`249` `.xlsx` OOXML-parsed + `10` legacy `.xls` inventoried)
- **Channels**: `{'springer_esm': 152, 'springer_esm_zip': 98, 'epmc_suppl_zip': 9}`
- **Total `<f>` formulas (workbook-wide)**: **4,868**
- **Total numeric cells (workbook-wide)**: **17,517,145**
- **Workbooks with comments**: **0** | **hidden sheets**: **0** | **external links**: **2** | **error cells**: **3**
- **Verdict breakdown**: `{'clean_verified_benign_graphpad_wide_layout': 49, 'clean_no_anomaly': 178, 'clean_verified_benign_shared_reference_or_subgroup_col': 16, 'clean_verified_benign_header_typo': 1, 'clean_verified_benign_pasted_exact_average': 2, 'verified_formula_reference_error_middle_author': 1, 'legacy_xls_inventoried': 10, 'clean_verified_benign_header_and_wide_layout': 1, 'clean_verified_benign_autodate_gene': 1}`

### Verified Finding (0% FP Rule, Fair Attribution)
- **Last/corresponding & first-author papers**: **0 verified Excel OOXML forensic anomalies** (both seed papers `10.1038/s41467-018-07895-3` and `10.1038/s41467-019-10824-7` are clean).
- **Middle-author collaborative paper — 1 verified formula-reference error**:
  - `10.1038/s41467-023-37148-x` (*Nature Communications* 2023; Lingqiang Zhang is `middle` author) / `Source Data (2023.2.7).xlsx`, sheet `Figure S4` (`Figure S4c`, LDH release %):
    - Column `O` header is `PRMT6-/- + RSL3` (raw data in `E:G`), yet `O4=AVERAGE(B4:D4)`, `O5=AVERAGE(B5:D5)`, and pasted/shared values in `O6:O8` all duplicate column `N` (`PRMT6+/+ + RSL3`, `B:D`) instead of averaging `E:G`:
      - `0 nM`: `14.33` shown vs **`13.99`** actual (`E4:G4`)
      - `500 nM`: `19.70` shown vs **`16.24`** actual (`E5:G5`)
      - `1 μM`: `31.32` shown vs **`22.92`** actual (`E6:G6`)
      - `2 μM`: `48.22` shown vs **`35.85`** actual (`E7:G7`)
      - `4 μM`: `64.06` shown vs **`50.70`** actual (`E8:G8`)
    - Meanwhile, column `S` SD formulas (`STDEV(E4:G4)`, `STDEV(E5:G5)`) correctly reference `E:G`. Consistent with an unintentional Excel formula copy/paste reference error; fairly attributed to this middle-author collaborative paper.

### Verified Benign Structural Patterns (0% FP)
- `10.1038/s42003-020-01318-0` (`MOESM11`, `Source Data_Supp. Fig. 1`): row 6 is the numeric `Time (h)` header (`0, 2, 4, 8, 24, 48`) directly above 4 replicates (`rows 7–10`); `AVERAGE(B7:B10)` and `STDEV(B7:B10)/SQRT(4)` are exact.
- `10.1038/s41467-026-73143-8` (`Source data.xlsx`, `ED Fig. 2a` cell `E1`): header text `-LOG10(p_adj)` parsed as a formula (`#NAME?`).
- `10.1038/s41467-018-03121-2` (`MOESM9`, cell `A43=42795` / `B43=#N/A`): classic Excel gene-name auto-date conversion (`2017-03-01`, likely `MARCH1`/`MAR1`).
- `10.1038/s41467-026-70258-w` (`Numerical source data`, `Fig. 1` row 7): pasted-as-values averages match `AVERAGE(E4:E6)` etc. to full floating-point precision.
- Wide-format GraphPad tables (`s41564-026-02317-3`, `s44321-024-00106-1`, `s41556-024-01522-8`, `s42003-020-01318-0`): raw replicate blocks sit horizontally between neighboring group summary formulas.
- Shared reference/clinical/subgroup columns (`s41564-026-02317-3` PMID refs, `s41418-022-00960-x` TCGA diploid subgroup copy, `s41586-026-10167-6` mCLASI score paired with 3 genes, `s41589-024-01683-5` shared peptide/retention axis): all benign.
