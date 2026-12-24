# Modality 1 Audit Report — Rank 149 (`overall_rank 151`): Changhua Zhang (`张常华`)

- **Canonical Name**: Changhua Zhang (`张常华`)
- **Institution**: The Seventh Affiliated Hospital of Sun Yat-sen University (Shenzhen); formerly The First Affiliated Hospital of Sun Yat-sen University (Guangzhou)
- **ORCID**: `0000-0003-4358-4096` | **OpenAlex**: `A5032361140`
- **Modality**: Full-Career Disambiguation + Official Notices + Legal OA Source Data Excel OOXML Forensics
- **Compute**: Executed entirely on remote Linux server **R2** using AWS S3 `pmc-oa-opendata.s3.amazonaws.com` and legal OA APIs (PubMed, EuropePMC, Crossref, OpenAlex, ORCID).

---

## 1. Executive Summary

- **Career Corpus (Homonym Firewall)**: Out of **293** unique PubMed XML records harvested (`319` EuropePMC records, `37` ORCID DOIs, OpenAlex author `A5032361140` works_count=34), **233 clean career papers** were retained and **60 homonyms/spurious hits** were purged.
- **Authorship Roles (PubMed XML)**: `first_author = 10`, `last_author = 78`, `corresponding_email_in_affil = 56`, `has_pmc = 140`.
- **Shared-Collaboration Alert (Axel Behrens & Yulong He)**:
  - **Yulong He (`何裕隆`)**: **176 / 233** papers.
  - **Axel Behrens (ICR UK)**: **8 / 233** records (**7 original research articles + 1 published Correction**), including **both *Nature* seeds** (`PMID 38961290` & `PMID 40993391`).
  - **Dong Yin (`尹东`)**: **1 / 233** paper (`PMID 38961290`, *Nature* 2024 Seed 1).
- **Official Notices (`184/202` DOIs checked live via Crossref `updated-by` + 100% PubMed XML)**:
  - **2 Retracted Papers** (both with Yulong He; **0** with Axel Behrens): `PMID 29991048` (*Cell Physiol Biochem* 2018, retracted 2025) and `PMID 34412665` (*J Exp Clin Cancer Res* 2021, retracted 2022, Changhua Zhang **LAST 13/13 + corr**).
  - **6 Papers with Published Errata/Corrigenda**: `PMID 32698890`, `34497808` (also Axel Behrens), `36584745`, `37096886`, `39455096`, `39669362`.
- **Source Data Excel OOXML Forensics**:
  - **BOTH *Nature* seeds reproduced 100% verbatim directly from AWS S3 (`pmc-oa-opendata.s3.amazonaws.com`)**:
    1. **Seed 1 (`10.1038/s41586-024-07620-9`, *Nature* 2024)**: `41586_2024_7620_MOESM12_ESM.xls::Figure 4a` `C4:I10` (PDO #4) vs `C16:I22` (PDO #5) — **48/48** non-corner cells show **exact integer differences** (`9/48` diff = `0.0`), preserving 12–13 decimal digits verbatim.
    2. **Seed 2 (`10.1038/s41586-025-09574-y`, *Nature* 2025)**: `MOESM12::Extended data fig.2 b` (`C5:I11`) == `MOESM19::Extended data fig.11 b` (`C6:I12`) — **42/42** numeric pairs are **bit-identical** (**26** with 9+ decimal places), `target_range_formulas = (0, 0)`, `workbook_total_formulas = (0, 0)`.
  - **Net-New Career OA Excel Audit**: **140** clean PMCIDs queried on AWS S3 (`in_s3 = 121`, `not_in_s3 = 19`, `errors = 0`). **21** net-new papers had Excel/archive supplements; **18 net-new Excel workbooks** across **11 papers** were scanned (plus 0 cross-workbook clone hits). **4** raw flags were adjudicated → **0 confirmed net-new anomalies** (all 4 are textbook benign FP traps / metadata-only comments).

---

## 2. Homonym Firewall Breakdown

| Category | Count |
|---|---:|
| Raw PubMed XML records fetched | 293 |
| **Clean career papers retained** | **233** |
| **Purged homonyms / spurious hits** | **60** |
| — `No_Affiliation_No_Match` | 17 |
| — `Other_Homonym` | 14 |
| — `Other_China_Univ` | 8 |
| — `Non_Biomed_STEM` | 5 |
| — `Spurious_Name_Hit` | 5 |
| — `Other_Clinical_Specialty` | 5 |
| — `Non_China_Inst` | 4 |
| — `Shanghai/Other_Med` | 2 |

Keep-reason breakdown: `sysu_affiliation_match` (179), `core_collab_verified` (39), `pubmed_xml_orcid_verified` (10), `orcid_verified` (3), `master_ledger_seed` (2).

---

## 3. Shared-Collaboration Overlap with Axel Behrens (ICR UK)

| Year | PMID | DOI | Journal | Changhua Zhang Pos | Last | Corr XML |
|---|---|---|---|---|---|---|
| 2021 | `33535187` | `10.18632/aging.202440` | Aging | [17]/17 | YES | no |
| 2021 | `34497808` | `10.3389/fcell.2021.719192` | Frontiers in cell and developmental biol | [15]/15 | YES | no |
| 2022 | `35179655` | `10.1007/s00018-022-04129-0` | Cellular and molecular life sciences : C | [18]/18 | YES | YES |
| 2022 | `35768509` | `10.1038/s41586-022-04888-7` | Nature | [19]/21 | no | no |
| 2024 | `38961290` | `10.1038/s41586-024-07620-9` | Nature | [19]/19 | YES | YES |
| 2025 | `40950400` | `10.3389/fcell.2025.1672461` | Frontiers in cell and developmental biol | [15]/15 | YES | no |
| 2025 | `40993391` | `10.1038/s41586-025-09574-y` | Nature | [19]/20 | no | YES |
| 2026 | `41581147` | `10.1016/j.celrep.2025.116909` | Cell reports | [8]/11 | no | no |

---

## 4. Official Notices (Retractions & Errata/Corrigenda)

### Retractions (2 distinct papers — both Yulong He, 0 Axel Behrens)
1. **`PMID 29991048`** (`10.1159/000491617`, *Cell Physiol Biochem* 2018) — pos **9/13** (YLHe=1, AB=0). Retracted via `PMID 41496598` (*Cell Physiol Biochem* 2025 Aug 31;59(4):752, `10.33594/000000825`).
2. **`PMID 34412665`** (`10.1186/s13046-021-02052-z`, *J Exp Clin Cancer Res* 2021) — pos **13/13 (LAST + corresponding)** (YLHe=1, AB=0). Retracted via `PMID 35168643` (*J Exp Clin Cancer Res* 2022 Feb 15;41(1):63, `10.1186/s13046-022-02268-7`).

### Errata / Corrigenda (6 distinct papers)
- `PMID 32698890` (*JECCR* 2020, pos 9/9 LAST+corr) → `PMID 33757526` (2021)
- `PMID 34497808` (*Front Cell Dev Biol* 2021, pos 15/15 LAST, **co-author Axel Behrens**) → `PMID 40950400` (2025)
- `PMID 36584745` (*Exp Cell Res* 2023, pos 7/8 corr) → `PMID 38217935` (2024)
- `PMID 37096886` (*Small Methods* 2023, pos 8/10) → `PMID 41873531` (2026)
- `PMID 39455096` (*J Immunother Cancer* 2024, pos 12/13 corr) → `PMID 40404209` (2025)
- `PMID 39669362` (*Front Oncol* 2024, pos 7/7 LAST) → `PMID 43151520` (2026)

---

## 5. Source Data Excel OOXML Forensics

### Seed 1 — `10.1038/s41586-024-07620-9` (`PMID 38961290` / `PMC11254748`, *Nature* 2024)
- **Role**: Changhua Zhang pos **19/19 (LAST + corr XML)**; co-authors include Axel Behrens, Yulong He, Dong Yin.
- **File**: `41586_2024_7620_MOESM12_ESM.xls` (magic `ole2_xls`, 52,224 B) retrieved directly from AWS S3 (`PMC11254748.1/`, 18 Excel files total).
- **Sheet & Ranges**: `Figure 4a`, `C4:I10` (**PDO #4**) vs `C16:I22` (**PDO #5**) — 7×7 Cisplatin × Stiripentol matrix.
- **Finding**: **48 / 48** non-corner numeric pairs have **exact integer differences** (`9/48` equal `0.0`), preserving 12–13 floating-point decimal digits (e.g., `D4=102.974553740979` vs `D16=99.9745537409799`, diff `-3.0`; `E4=95.3790353209267` vs `E16=94.3790353209267`, diff `-1.0`). Exception corner `I22` vs `I10` differs by `-3.898975`.
- **Formula note**: Legacy `.xls` OLE2 BIFF8 file (no OOXML `<f>` XML AST).
- **Cross-modality note**: Undisclosed ICLAC Table-1 cell line `MGC-803` noted in Modality 2.

### Seed 2 — `10.1038/s41586-025-09574-y` (`PMID 40993391` / `PMC12675285`, *Nature* 2025)
- **Role**: Changhua Zhang pos **19/20 (penultimate + corr XML)**; co-author Axel Behrens.
- **Files**: `41586_2025_9574_MOESM12_ESM.xlsx` (`xlsx_zip`, 10,011 B) vs `41586_2025_9574_MOESM19_ESM.xlsx` (`xlsx_zip`, 13,209 B), retrieved directly from AWS S3 (`PMC12675285.1/`, 17 Excel files total).
- **Exact Comparison**: `MOESM12::Extended data fig.2 b` (`C5:I11`, labeled `KPR172H/+C; Plv-con` / `KPR172H/+C; Plv-Spp1`) == `MOESM19::Extended data fig.11 b` (`C6:I12`, labeled `Plv-GFP&pINDUCER-con Organoids; Vehicle` / `Plv-Spp1-GFP&pINDUCER-Grem1 Organoids; Vehicle`).
- **Finding**: **42 / 42** numeric pairs are **100% bit-identical**, including **26** values with 9+ decimal places (e.g., `1.185125043`, `0.737742857`, `0.306088171`, `0.472887006`).
- **Formulas & Comments**: `target_range_formulas = (0, 0)`, `workbook_total_formulas = (0, 0)`, `xml_formula_tags = (0, 0)`, `comments = 0`.
- **Sanitized Metadata**: Both workbooks share identical `core:created` timestamp (`2023-05-12T11:15:00Z`), identical `creator` hash (`e7d3e769`), and identical `lastModifiedBy` hash (`0252158d`), modified 3 days apart (`2025-08-09` vs `2025-08-12`). Raw usernames/emails redacted.

### Net-New Career OA Excel Workbooks (18 scanned across 11 papers)
| PMID | PMCID | Year | Journal | File | Raw Flag | Adjudicated Verdict |
|---|---|---|---|---|---|---|
| `38849840` | `PMC11157765` | 2024 | *Mol Cancer* | `12943_2024_2016_MOESM2_ESM.xlsx` | `comments=2`, 0 numeric | **Benign** (metadata comments only) |
| `37274740` | `PMC10232754` | 2023 | *Front Cell Dev Biol* | `Supplementary Table 3.XLSX` | `affine=1` (`p.adjust` vs `qvalues`) | **Benign FP Trap** (`clusterProfiler` `pi0` scaling) |
| `37457685` | `PMC10339815` | 2023 | *Front Immunol* | `DataSheet_1.xlsx` | `clones=2`, `affine=1` | **Benign FP Trap** (TIDE=Dysfunction def. & genomic `start`/`end`) |
| `35600848` | `PMC9117636` | 2022 | *Front Pharmacol* | `DataSheet2.xlsx` | `affine=1` (`p.adjust` vs `qvalues`) | **Benign FP Trap** (`clusterProfiler` `pi0` scaling) |

Remaining 14 net-new workbooks showed **0** raw flags; cross-workbook clone scan yielded **0** net-new hits.

### Access & Skipped-File Transparency
- Direct `nature.com` HTML returned **HTTP 503** (Varnish) and `europepmc.org/bin/` returned HTML stubs; all seed & career workbooks were legally obtained via AWS S3 `pmc-oa-opendata.s3.amazonaws.com` (`errors = 0`).
- **3** misnamed plain-text TSV `.xls`/`.XLS` files (*Frontiers*) were flagged by magic-header verification and excluded.
- **3** oversized archives/omics tables (>8 MB cap) were transparently skipped (`ijbsv22p7845s2.xlsx` 12.4 MB, `mmc1.zip` 184.5 MB, `cancers-15-00027-s001.zip` 38.5 MB), plus **2** single-file `curl` timeouts (`PMC12215898` `MOESM3`, `PMC10464618` `Table_1.xlsx`).
