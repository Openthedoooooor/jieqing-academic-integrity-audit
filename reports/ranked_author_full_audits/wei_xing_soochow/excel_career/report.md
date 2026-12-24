# Rank 128 — Modality 1 Career & OOXML Excel Forensics Report: Wei Xing (邢伟)

## 1. Verified Identity & Institutional Anchor
- **Official Name**: **Wei Xing (`邢伟`)**
- **Primary Affiliation**: Department of Radiology / Medical Imaging, **The First People's Hospital of Changzhou (常州市第一人民医院) / Third Affiliated Hospital of Soochow University (苏州大学附属第三医院)**, Changzhou, Jiangsu, China
- **Research Focus**: Functional and multiparametric MRI of renal diseases, hepatocellular carcinoma (HCC), CT/MRI radiomics, and medical imaging AI
- **Identifiers**: ORCID `0000-0003-2140-2685` | OpenAlex `A5100786633` (OpenAlex `/works` returned HTTP 429; corpus anchored strictly on ORCID + EuropePMC + PubMed EFetch XML + Crossref)
- **Seed Papers Verified in Corpus**:
  - `10.1186/s13244-024-01623-w` (`PMID 38536542`, `PMCID PMC10973314`, 2024, *Insights Imaging*) — supplementary files on S3 are `.doc` (`MOESM1_ESM.doc`, `MOESM2_ESM.doc`), no Excel
  - `10.3389/fonc.2023.1118351` (`PMID 36969052`, `PMCID PMC10036756`, 2023, *Front Oncol*) — supplementary file on S3 is `Table_1.docx`, no Excel

## 2. Full-Career Corpus & Homonym Firewall (`0` Unfiltered Queries)
To separate Soochow University Radiology **邢伟** from CIAC CAS Electrochemistry **邢巍** and other homonyms, harvesting relied strictly on ORCID + institution-anchored PubMed/EuropePMC queries, followed by author-level PubMed EFetch XML verification.

| Metric | Value |
|---|---:|
| Total unique candidate PMIDs fetched (XML) | **169** |
| **Verified career papers (`2008–2026`)** | **148** |
| Purged homonyms / unconfirmed initial-only exclusions | **21** |
| Verified papers with PMCID | **64** |
| Verified PMCIDs present on AWS S3 `pmc-oa-opendata` | **56** |

### Era & Authorship Role Breakdown (`n = 148`)
| Era | Verified Papers | With PMCID |
|---|---:|---:|
| `2008–2014` | 16 | 2 |
| `2015–2019` | 26 | 9 |
| `2020–2026` | 106 | 53 |

| Authorship Role | Count | Share |
|---|---:|---:|
| `corresponding_last` | 69 | 46.6% |
| `co_corresponding` | 10 | 6.8% |
| `first` | 3 | 2.0% |
| `middle` | 66 | 44.6% |

### Homonym Firewall Transparency (`21` Excluded)
- `11` records: no exact `Wei Xing` author (`no_exact_wei_xing_author`)
- `6` records: non-target institution/department or topic (including `Crit Care` 2022 RCT `35172856` & its erratum `35449019` from Third Xiangya Hospital)
- `3` records: *Zhonghua Yi Xue Za Zhi* initial-only (`W Xing`) records from Changzhou/Soochow Radiology (`29325329`, `30955318`, `31914557`) held out conservatively under strict full-name disambiguation
- `1` record: `35107219` (2022 *Small Methods*) purged by chemistry/catalysis keyword firewall (note: affiliation listed `Department of Radiology, Affiliated Hospital 3, Soochow University, Changzhou`)
- Manual spot-check confirmed all 13 retained chemistry/materials/biomaterials collaborations in `career_ledger.csv` (`Bioconjug Chem`, `J Org Chem`, `ACS Appl Mater Interfaces`, `Adv Mater`, `Adv Healthc Mater`, `Biomaterials`, etc.) carry explicit `Department of Radiology, Third Affiliated Hospital of Soochow University, Changzhou` imaging-probe affiliations.

## 3. Official Retraction / Expression of Concern / Erratum Audit
- **PubMed EFetch XML coverage**: **148/148 (100.0%)**
- **Crossref live API coverage**: **108/140 DOIs HTTP 200** (`29` HTTP 429 rate-limited, `3` other errors)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Distinct Errata / Corrections**: **3** (`1` `corresponding_last`, `2` `middle`):

| Year | Journal | Original PMID / DOI | Author Role | Notice Type | Notice PMID / DOI (Year) | Source |
|---:|---|---|---|---|---|---|
| 2013 | *Radiology* | `24009353` / `10.1148/radiol.13130191` | `middle` | Erratum | `27643778` / `10.1148/radiol.2016164031` (2016) | PubMed XML |
| 2019 | *Am J Cancer Res* | `30949410` (`PMC6448058`) | `middle` | Erratum | `32775011` (`PMC7407351`, 2020) | PubMed XML |
| 2022 | *BMC Med Imaging* | `36401188` / `10.1186/s12880-022-00939-7` (`PMC9675154`) | `corresponding_last` | Correction / Erratum | `38532350` / `10.1186/s12880-024-01243-2` (`PMC10964500`, 2024) | PubMed XML + Crossref |

## 4. Legal OA Source Data Excel OOXML Forensics
- **AWS S3 `pmc-oa-opendata` coverage**: **56/64** PMCID papers present (`8` PMCIDs not hosted on S3: `PMC5126334`, `PMC6448058`, `PMC7407351`, `PMC10930176`, `PMC11027259`, `PMC11031534`, `PMC12875898`, `PMC13386025`).
- **Archives unpacked recursively**: `PMC8916879` (`1553700.f1.zip` → `.docx` only) and `PMC8951449` (`jcm-11-01612-s001.zip` → `.pdf` only).
- **Skipped/broken Excel download links**: **0**
- **Excel workbooks scanned**: **2 workbooks across 2 papers** (all 12 OOXML detectors + Detector 11 double-upload diff + Guardrails #2/#3/#5/#7/#8):

| PMCID | Year | Journal | Author Role | File | Sheets | `workbook_total_formulas` | Suspicious Formulas | Comments | Alerts | Verdict |
|---|---:|---|---|---|---:|---:|---:|---:|---:|---|
| `PMC8450009` | 2021 | *PeerJ* | `corresponding_last` | `peerj-09-12196-s005.xls` | 3 | `null` (legacy `.xls`) | 0 | 0 | 0 | **CLEAN** |
| `PMC13524760` | 2026 | *iScience* | `middle` | `mmc2.xlsx` | 1 | `0` | 0 | 0 | 0 | **CLEAN** |

- **Clean Denominator**: **`2/2 = 100.0% CLEAN`** (**`0` L1 findings, `0` L2 findings, `0` double-upload diffs**).

## 5. Limitations & Privacy Hygiene
- **Scope note**: Only 2 of 64 PMCID papers carried legally accessible Excel Source Data attachments (most supplementary files in this radiology/radiomics corpus are `.docx`/`.doc`/`.pdf`/`.tif`). This Modality 1 Excel audit cannot assess figures, images, or closed-form statistical tables inside main-text PDFs/Word supplements — those belong to Modality 2 (Image Forensics) and table-math audits.
- **Privacy**: All raw emails are redacted, non-author `docProps/core.xml` creator/modifier usernames were stripped during extraction, and zero clinical patient PII was encountered.
