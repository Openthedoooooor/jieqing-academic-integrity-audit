# Rank 70 — Hui Xie (谢辉) | Modality 1: Career Disambiguation, Official Notices & OA Source Data Excel OOXML Forensics

## 1. Subject Identity & Homonym Guardrail
- **Name**: Hui Xie (谢辉)
- **Primary Affiliation**: Department of Orthopedics / Movement System Injury and Repair Research Center, Xiangya Hospital, Central South University
- **Verified Earlier Affiliation**: Institute of Endocrinology and Metabolism, Second Xiangya Hospital, Central South University (bone/osteoporosis/vascular calcification lineage)
- **ORCID**: `0000-0002-8526-2637` | **OpenAlex**: `A5100625912`
- **Known BLAST Seeds**: `10.1186/s10020-024-00900-0, 10.1186/s12951-025-03948-0, 10.3389/fimmu.2018.02647` (all 3/3 recovered & verified)

### Source Counts & Strict Two-Stage Homonym Purge
- Raw merged unique candidates across ORCID Public API (`242` works groups), EuropePMC ORCID (`149`), EuropePMC CSU/Xiangya (`719`), and PubMed CSU/Xiangya (`221`): **827**
- **Stage 1 automated purge**: **627** unrelated/unverified homonyms
- **Stage 2 manual QA purge**: **18** same-institution homonyms caught during edge-case review (16 Second Xiangya Thoracic/Cardiothoracic Surgery, 1 Xiangya Dermatology, 1 Third Xiangya Rehabilitation)
- **Total purged homonyms**: **645**

## 2. Clean Career Denominator & Role Breakdown
- **Clean career records (incl. 2 linked notice records)**: **182** (`2004-2026`)
- **Clean original/review articles (excl. notice records)**: **181**
- **Role breakdown (all clean records)**: `last_or_corresponding`: **74**, `first`: **10**, `middle`: **87**, `unknown`: **11**
- **Role breakdown (articles only)**: `last_or_corresponding`: **74**, `first`: **10**, `middle`: **86**, `unknown`: **11**
- **PMC / OA records**: **88** (`hasSuppl` flagged on EuropePMC: **60**)

### Seed Paper Status
| DOI | PMID | PMCID | Year | Role | Excel Workbooks |
|---|---|---|---|---|---|
| `10.1186/s10020-024-00900-0` | 39182021 | PMC11344439 | 2024 | `last_or_corresponding` | 0 |
| `10.1186/s12951-025-03948-0` | 41501766 | PMC12781770 | 2026 | `last_or_corresponding` | 0 |
| `10.3389/fimmu.2018.02647` | 30519240 | PMC6251386 | 2018 | `middle` | 0 |

## 3. Official Notices Audit (Crossref + PubMed)
- Crossref DOIs audited (Stage 1 batch): **153**
- **Retractions**: **1 unique article**
  - `10.1038/s41467-022-29191-x` (PMID `35304471`, *Nat Commun* 2022, "Aged bone matrix-derived extracellular vesicles as a messenger for calcification paradox.") — retracted by Retraction Note `10.1038/s41467-026-77218-4` (PMID `42660946`, *Nat Commun* 2026 Aug 27;17(1):9152).
- **Expressions of Concern**: **0**
- **Errata / Corrections**: **2 unique articles**
  - `10.1172/jci39832` (PMID `19920351`, *J Clin Invest* 2009) — ErratumIn *J Clin Invest* 2010 Jan;120(1):395.
  - `10.7150/thno.47408` (PMID `33500732`, *Theranostics* 2021) — ErratumIn `10.7150/thno.67227` (PMID `34815784`, *Theranostics* 2021 Oct 2;11(20):9774).

## 4. Legal OA Source Data Excel OOXML Forensics
- **Unique Excel workbooks analyzed (clean career only)**: **37** across **8** papers (`0` homonym workbooks excluded)
- **Total `<f>` formulas (workbook-wide)**: **76**
- **Total numeric cells (workbook-wide)**: **169042**
- **Verdict breakdown**: `{'clean_no_anomaly': 30, 'clean_verified_benign_q2_eq_median': 1, 'legacy_xls_inventoried': 6}`
- **Channels**: `{'springer_esm': 33, 'springer_esm_zip': 3, 'epmc_suppl_zip': 1}`
- **Workbooks with comments**: **0** | **hidden sheets**: **0** | **external links**: **0** | **error cells**: **0**
- **Raw structural flag counts (pre-manual verification)**: truncated-range candidates: **0**, hardcoded-override candidates: **0**, exact duplicate numeric block candidates: **1**

### Workbooks Requiring Manual Zero-FP Verification
- **0 verified Excel OOXML forensic anomalies** across all 37 unique workbooks (31 `.xlsx` OOXML-parsed + 6 legacy `.xls` inventoried).

### Manually Verified Benign Structural Flags (0% FP Rule)
- `10.1038/s41467-023-44312-w` / `41467_2023_44312_MOESM7_ESM.xlsx` (`last_or_corresponding`): **clean_verified_benign_q2_eq_median** — All 6 duplicate_numeric_blocks are mathematically identical Q2 (second quartile) vs median columns on sheets Fig1 (cols H/K, S/V), Fig S3 (cols H/K), and Fig S8 (cols H/K). Zero anomaly (0% FP verified).
