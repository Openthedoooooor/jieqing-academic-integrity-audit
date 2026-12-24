# Modality 1 Full-Career & Source Data Excel Forensic Audit — Rank 140: Yuqing He (`何予卿`)

## 1. Author Identity & Disambiguation Summary
- **Official Name**: Yuqing He (`何予卿`) — Note: OpenAlex author entity `A5100722617` erroneously merged a distinct homonym name (`何钰晴`) and non-target institutions (`Shaanxi University of Chinese Medicine`, `Beihang University`); all homonyms were strictly purged using PubMed XML author/affiliation/co-author verification.
- **ORCID**: `0000-0002-4855-5991`
- **Primary Affiliation**: National Key Laboratory of Crop Genetic Improvement, Huazhong Agricultural University (HZAU), Wuhan, China
- **Research Domain**: Rice genetics & breeding (*Oryza sativa*, grain eating/cooking quality, yield, starch/protein QTL & GWAS)
- **Total Raw PubMed XML Records Parsed**: `490`
- **Total Verified Primary Research Papers**: **`84`** (+ `0` standalone PubMed-indexed Published Erratum record)
- **Total Purged Homonyms / Non-Target Records**: **`406`** (`150` no matching Yuqing He author, `109` clinical/other-institution homonyms, `102` non-HZAU non-rice homonyms, `45` Zhejiang Academy of Agricultural Sciences virology/agro-products homonyms)
- **Verified Career Year Span**: **`1999-2026`**
- **Era Breakdown (Primary Papers, n=84)**:
  - `1999–2005`: 8
  - `2006–2010`: 2
  - `2011–2015`: 11
  - `2016–2020`: 18
  - `2021–2026`: 45
- **Authorship Role Split (Primary Papers, n=84)**:
  - `corresponding_last`: 49
  - `co_corresponding`: 3
  - `first`: 1
  - `middle`: 31
- **Open-Access PMCID Coverage**: `53` / `84` primary papers carry PMCIDs.

---

## 2. Official Journal Notices (PubMed / EuropePMC Live Check)
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Published Errata / Corrections**: **`2`**
  1. *Cell* (2025) — `10.1016/j.cell.2025.04.011` (PMID `40311617`) — *A natural gene on-off system confers field thermotolerance for grain quality and yield in rice* — Erratum: `10.1016/j.cell.2025.06.041` (PMID `40614720`).
  2. *Nature Genetics* (2014) — `10.1038/ng.2923` (PMID `24633159`) — *Chalk5 encodes a vacuolar H(+)-translocating pyrophosphatase influencing grain chalkiness in rice* — Erratum: `Nat Genet. 2014 Jun;46(6):657`.

---

## 3. Seed Reproduction Status
1. **Seed 1 — `10.1038/s41467-026-78253-x` (`PMC13645721`, PMID `42844268`, *Nature Communications* 2026, `corresponding_last`)**: **LIVE REPRODUCED (`L1_SEED_REPRODUCED`)** from AWS S3 `pmc-oa-opendata` (`41467_2026_78253_MOESM6_ESM.xlsx`, `workbook_total_formulas=0`, `target_range_formulas=0`):
   - `Fig. 7` row `R19` (`T-Ghd7-0`): **`12/12` exact matches** between `B19:M19` (`Test 1–12`) and `N19:Y19` (`Test 13–24`), e.g. `[21.408, 24.078, 21.54, 12.216, ..., 48.106]`.
   - `Fig. 3` (`Total starch content (%)`, `R12:R17`): **`6/6` genotypes** have `Test 8` (`Col I`) equal to `(Test 6 + Test 7)/2` within `<= 5e-9` (4 rows exact `0.00e+00`, 2 rows `5.00e-09` from 8-decimal rounding).
   - **Additional reproduced anomaly in the same workbook**: `Supplementary Figure 5` (`Relative expression level`, `Test 1–3`) shows **`3/4` rows** as exact symmetric midpoints (`ZH11 Seedlings`: `2.4461, 2.62, 2.7939`; `ZH11 Endosperm`: `0.0887, 0.0967, 0.1047`; `Ghd7-OX Endosperm`: `22.539, 25.662, 28.785`).
2. **Seed 2 — `10.1007/s11032-022-01347-z` (`PMC10248653`, PMID `37312871`, *Molecular Breeding* 2023 [online 2022], `corresponding_last`)**: **NOT RE-DOWNLOADED (TRANSPARENT SKIP)**:
   - Absent from AWS S3 `pmc-oa-opendata` (`s3_total_keys=0`; all 10 *Molecular Breeding* PMCIDs returned `s3=0`).
   - Direct legal Springer Nature CDN probe returned `HTTP 503`; EuropePMC `supplementaryFiles` timed out.
   - Retained as API-locked master-ledger seed (not re-counted as net-new).

---

## 4. Net-New Legal OA Source Data Excel Forensics (AWS S3 `pmc-oa-opendata`)
- **PMCIDs Probed on AWS S3**: `53` (`41` present on S3, `12` absent — predominantly *Molecular Breeding*)
- **Total Papers with >=1 Valid Excel Workbook**: `16` (`29` valid workbooks scanned across all 12 OOXML detectors + cross-column high-precision float check)
- **Net-New Clean Denominator (excluding Seed 1 & Seed 2)**:
  - **Net-New Papers Scanned**: **`15`**
  - **Net-New `CLEAN`**: **`14/15` (`93.3%`)**
  - **Net-New `L1`**: **`0`**
  - **Net-New `L2`**: **`1`**

### Net-New `L2` Finding (Conservative — Pending Author Clarification)
- **Paper**: *Plant Biotechnology Journal* (2024) — `10.1111/pbi.14420` (`PMC11501006`, PMID `38943653`, role: `corresponding_last`) — *Natural variation of WBR7 confers rice high yield and quality by modulating sucrose supply in sink organs*
- **File**: `PBI-22-2985-s003.xlsx` (`Sheet1`, 478 numeric WBR accessions)
- **Formula Counts**: `workbook_total_formulas=2`, `target_range_formulas=2`
- **Verbatim Anomaly**: Only two formula cells exist in the entire phenotype table:
  - `D5` (`C003`, `Gerdeh`, allele `G`, subspecies `Jap`): `=AVERAGE(D11,D21,D24,D23,D22)` = `0.7098290857636652` — averages **5 unrelated `A`-allele `Ind`/`IndI` accessions** (`C009 MOROBEREKAN`, `C019 Aijiaonante`, `C020 Guangluai-4-1`, `C021 xiangaizao10`, `C022 JinnanteB`).
  - `D6` (`C004`, `Li-Jiang-Xin-Tuan-Hei-Gu_`, allele `G`, subspecies `TeJ`): `=AVERAGE(D14,D16,D19,D18)` = `0.1738483575248281` — averages **4 unrelated `G`-allele `Jap`/`TeJ` accessions** (`C012 Tainong67`, `C014 M202`, `C016 Laoguangtou83`, `C017 AnnongwangengB-1`).
- **Assessment**: Graded conservatively as **`L2` (`undisclosed_cross_accession_imputation_formula`)** rather than `L1`, because only 2/478 rows are affected and alternative spreadsheet-editing explanations cannot be excluded without author records.

### Automated Alerts Cleared as False Positives (`0% FP` Verification Gate)
- **`PMC11655996`** (*Rice* 2024, `12284_2024_752_MOESM2_ESM.xlsx`, `workbook_total_formulas=222`): `Table S7` `SSE (%) == PSE (%)` across 41 rows cleared as legitimate math (`PSE = DSE + SSE`, and `DSE (%) == 0` in all 41 rows).
- **`PMC5954490`** (*Front Plant Sci* 2018, `Table_1.xlsx`, `workbook_total_formulas=0`): `Latitude/Longitude` `constant_delta=104.1` cleared as 14 Japanese rice accessions sharing identical Tokyo coordinates (`35.7, 139.8`).
- **`PMC13475482`** (*Science Advances* 2026, middle author, `aec8768_table_s2.xlsx`): `Latitude/Longitude` shared collection sites & discrete metadata cleared.
- **`PMC6321207`** (*IJMS* 2018, `co_corresponding`, `Supplementary Data S1.xls`): RNA-seq DEG decimal rounding distribution cleared.

---

## 5. Hygiene & Privacy Verification
- Raw emails emitted: `0`
- Third-party `docProps/core.xml` creator/modifier usernames emitted: `0`
- Server filesystem path leaks: `0`
- Forensic framing: All verdicts represent reproducible quantitative anomalies and investigation priority tiers based strictly on publicly available legal OA files, pending author replies and raw lab records.
