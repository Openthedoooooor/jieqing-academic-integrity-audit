# Modality 1 Audit: Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Forensics — Chen-Song Zhang (张宸崧)

- **Rank**: #68
- **Institution**: School of Life Sciences, Xiamen University (厦门大学生命科学学院)
- **ORCID**: `0000-0001-5218-0101`
- **OpenAlex Author ID**: `A5071503471`
- **Key Overlap**: Co-author & frequent co-corresponding author with **Rank 12 Sheng-Cai Lin (`林圣彩`, ORCID `0000-0003-1993-8376`, Xiamen University)** across **46/61 (75.4%)** career papers and **4/4 (100%)** confirmed Excel L1 findings.

---

## 1. Strict Zero-Homonym Career Disambiguation

| Metric | Count |
| :--- | ---: |
| Raw merged candidates (ORCID + EuropePMC + PubMed + OpenAlex profile + 3 seeds) | **64** |
| Homonyms purged (`10.1021/acsami.4c05059`, *Chen-Shuo Zhang*, Jimei Univ. thin-film transistors) | **1** |
| Standalone notice records separated (`10.1038/s41586-025-08693-w`, `10.1016/j.cmet.2025.01.003`) | **2** |
| **True career corpus (`n`)** | **61** |
| — Shared with Sheng-Cai Lin (`林圣彩`) | **46** (75.4%) |
| — Independent of Sheng-Cai Lin | **15** (24.6%) |

### Author Role Split (`n = 61`)

| Subset | `last/corresponding` | `co-corresponding` | `first/middle` | Total |
| :--- | ---: | ---: | ---: | ---: |
| **Shared with Sheng-Cai Lin** | 0 | 13 | 33 | **46** |
| **Independent of Sheng-Cai Lin** | 0 | 0 | 15 | **15** |
| **All Career Papers** | **0** | **13** | **48** | **61** |

> Note: OpenAlex works filter returned 0 rows under both `author.id` and `authorships.author.id` during the live API query, while ORCID (`61` works), EuropePMC (`60` ORCID + `45` name+Xiamen), and PubMed (`47` articles) cleanly captured the full career including recent 2025–2026 papers (`10.1093/lifemeta/loag023`, `10.1038/s41467-025-60144-2`).

---

## 2. Official Notices Census (Crossref + PubMed, 100% Coverage)

- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Corrections / Errata**: **4** papers (**4** notice records; 3 benign eLife Reviewed Preprint `UpdateOf` version links excluded)

| Target DOI | Year / Journal | Shared w/ Lin | Role | Notice DOI / PMID | Summary |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `10.1038/s41586-024-08329-5` | 2025 *Nature* | YES | `co-corresponding` | `10.1038/s41586-025-08693-w` / `39875609` | Author Correction for duplicated H&E frame between ED Fig. 3c and ED Fig. 7j. Does **not** address MOESM9 grip-strength duplication. |
| `10.1016/j.cmet.2019.05.018` | 2019 *Cell Metab* | YES | `co-corresponding` | `10.1016/j.cmet.2025.01.003` / `39818210` | Erratum (*Cell Metab* 2025 Feb 4;37(2):557-558). |
| `10.1093/lifemeta/load005` | 2023 *Life Metab* | YES | `co-corresponding` | `10.1093/lifemeta/loaf003` / `39944290` | Correction (*Life Metab* 2025 Feb 12;4(2):loaf003). |
| `10.1126/science.1217032` | 2012 *Science* | YES | `middle` | *Science* 2012 Aug 17;337(6096):799 | Erratum (early shared Science paper). |

---

## 3. Legal OA Source Data Excel OOXML Audit (`11` papers, `137` `.xlsx` workbooks)

- **Overall confirmed L1 prevalence**: **4 / 11 (36.4%)** — **ALL 4/4 (100%)** are **shared with R12 Sheng-Cai Lin**!
  - **Shared with Sheng-Cai Lin**: **4 / 10 (40.0%)** (3 seed L1s + `10.1038/nature23275`)
  - **Independent of Sheng-Cai Lin**: **0 / 1 (0.0%)** (`10.1038/s41467-025-60144-2` verified CLEAN)
- **Clean controls**: **7 / 11 (63.6%)** (including 2 benign duplicate-labeled copy notes excluded under 0% FP policy)
- **Excluded image-only archive**: `10.1038/s41392-024-01978-y` (`MOESM3_ESM.zip` contains 5 blot TIF/JPG images, 0 `.xlsx` files).

### 3.1 Confirmed L1 Papers (All 4 Shared with R12 Sheng-Cai Lin)

| DOI | Year / Journal | Role | WBs | `wb_<f>` | Comments | Verified Raw XML Evidence |
| :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| `10.1038/s41422-025-01195-4` | 2025 *Cell Res* | `co-corresponding` | 19 | 0 | 0 | **Seed L1** (`MOESM20_ESM.zip::Source Data Fig. S11.xlsx`): zero-variance constant `(liver − tumor)` offsets across `Fig. S11a/b` (Col B `n=16` all `-1.18 g`, Col C `n=21` all `-0.83 g`) and `Fig. S11g/h` (Col B `n=17` all `-1.11 g`, Col C `n=17` all `-0.94 g`). |
| `10.1038/s41586-024-08329-5` | 2025 *Nature* | `co-corresponding` | 15 | 0 | 0 | **Seed L1** (`MOESM9_ESM.xlsx`, sheet `'3d male four limbs'` tail `R42:R76`): Col A (`n=25`) matches female Col A (`15`) + Col B (`10`); Col B (`n=35`) matches female Col B (`31`). Separate from 2025 H&E Author Correction. |
| `10.1038/s41586-024-08348-2` | 2025 *Nature* | `co-corresponding` | 22 | 0 | 0 | **Seed L1** (`MOESM20_ESM.xlsx`, sheet `'ED 8a'`): **11/12** 9-digit float replicates identical between `dmso` (`B:E`) and `LCA` (`F:I`): `R5` conc=100 (`4/4`), `R8` conc=1000 (`4/4`), `R9` conc=2000 (`3/4`). |
| `10.1038/nature23275` | 2017 *Nature* | `co-corresponding_first` | 8 | 0 | 0 | **Non-seed L1 shared w/ Lin** (`MOESM12_ESM.xlsx`, `sheet1`): Row 9 (`d | siGFP Unstarved`) `C9:R9 == T9:AI9` **16/16** verbatim exact match. |

### 3.2 Clean Controls (`7` papers, `73` workbooks)

| DOI | Year / Journal | Shared w/ Lin | Role | WBs | `wb_<f>` | Verdict & 0% FP Exclusion |
| :--- | :--- | :---: | :--- | ---: | ---: | :--- |
| `10.1038/s42255-025-01386-8` | 2025 *Nat Metab* | YES | `middle` | 19 | 60 | **CLEAN** — 0 hits after TLS retry. |
| `10.1038/s41467-025-60144-2` | 2025 *Nat Commun* | **NO** | `middle` | 3 | 15 | **CLEAN (Independent)** — `Fig. 6!K` vs `O` are exact 2-fold serial dilution concentrations (`1.25E-4`..`1.22E-7`). |
| `10.1038/s41422-024-01021-3` | 2024 *Cell Res* | YES | `co-corresponding_last` | 2 | 0 | **CLEAN** — 0 hits. |
| `10.1038/s41422-024-00985-6` | 2024 *Cell Res* | YES | `co-corresponding` | 2 | 0 | **CLEAN** — MS phospho-isomers sharing precursor values. |
| `10.1038/s41422-023-00874-4` | 2023 *Cell Res* | YES | `co-corresponding` | 13 | 0 | **CLEAN (benign note)** — Prism post-hoc mirrors; `Figure 5d` rows 51+ hold an identically labeled copy (`WT Peri.`, `T57A Peri.`, `R135W Peri.`) of `Figure 5c` 3-PG data (not mislabeled as a different experiment). |
| `10.1038/s42255-022-00640-7` | 2022 *Nat Metab* | YES | `co-corresponding_first` | 18 | 9 | **CLEAN (benign note)** — Prism mirrors; `Fig.2d` `R3/R43` both explicitly labeled `5nM aldolazin`. |
| `10.1038/s41586-022-04431-8` | 2022 *Nature* | YES | `co-corresponding` | 16 | 0 | **CLEAN** — GraphPad Prism Tukey `Mean Diff.` mirrors. |

---

## 4. Deliverable Files
- [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/chensong_zhang/excel_career/summary.json)
- [career_ledger.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/chensong_zhang/excel_career/career_ledger.csv)
- [official_notices.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/chensong_zhang/excel_career/official_notices.csv)
- [excel_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/chensong_zhang/excel_career/excel_verdicts.json)
- [report.md](file:///d:/coding/论文审查/reports/ranked_author_full_audits/chensong_zhang/excel_career/report.md)
