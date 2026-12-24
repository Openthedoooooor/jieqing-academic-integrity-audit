# Modality 1 Full-Career Audit — Rank 123: Shuanghu Yuan (`袁双虎`)

## 1. Identity, Identifiers & Career Affiliation Transition
- **Official Name**: Shuanghu Yuan (`袁双虎`, also indexed as `Shuang-Hu Yuan` / `Shuanghu (Tiger) Yuan`)
- **ORCID**: `0000-0002-8327-2524` (76 works, 57 DOIs)
- **OpenAlex**: `A5056719999` (240 total works reported across all indexing types; linked to ORCID `0000-0002-8327-2524`)
- **Confirmed Career Trajectory**:
  - **Tianjin Medical University** (PhD training; 1 verified PubMed record)
  - **Shandong Cancer Hospital & Institute / Shandong First Medical University / Shandong University** (2004–2026; primary thoracic radiation oncology base, `116` sole-era records)
  - **University of Michigan / Michigan Medicine / VA Ann Arbor** (2009–2014; postdoctoral/visiting period, `6` verified records)
  - **Dual Shandong + First Affiliated Hospital of USTC / Anhui Provincial Cancer Hospital** (`27` verified records, transition period 2024–2026)
  - **First Affiliated Hospital of USTC / Anhui Provincial Cancer Hospital / Hefei Ion Medical Center** (`15` verified records, current primary leadership appointment)
  - **Other Verified** (`4` records)

## 2. Disambiguated Career Denominators (PubMed + EuropePMC + ORCID)
- **Total Verified PubMed Papers**: **`169`** (`2004–2027`)
- **Non-Verified / Purged Records**: **`5`**
  - `1` true homonym purged: `PMID=12861841` (2003, *Zhonghua Nan Ke Xue*, Jiangxi Medical College, Nanchang — Leydig cell apoptosis)
  - `2` non-author collaborative/ORCID pulls purged: `PMID=30847382` (*Alzheimer's & Dementia* 2019), `PMID=38828946` (*NEJM* 2024 LAURA trial)
  - `1` retraction notice cross-reference (NOT counted as a second original paper): `PMID=42190130` (`10.18632/oncotarget.28884`)
  - `1` ambiguous IEEE record lacking affiliation metadata in PubMed/EuropePMC: `PMID=40343823` (`10.1109/tnnls.2025.3564947`, thoracic 3-D CT motion estimator)
- **ORCID DOIs absent from PubMed XML**: `2` (`10.1016/j.lungcan.2008.07.004`, `10.1118/1.3181311`)
- **Authorship Role Split (`N=169`)**: `corresponding_last=95`, `co_corresponding=13`, `first=10`, `middle=51`
- **OA / Supplementary Coverage**: `PMCID=101`, `EuropePMC hasSuppl=Y=48`

## 3. Seed Papers Verification
| Seed DOI | PMID / PMCID | Year | Journal | Authorship Role | Era | Official Notice | OA Excel |
|---|---|---:|---|---|---|---|---|
| `10.1155/2020/2576563` | `32626736` / `PMC7315287` | 2020 | *BioMed Research International* | `corresponding_last` (8/8) | `Shandong_Cancer_Hosp` | None | None found |
| `10.3389/fonc.2024.1490348` | `39744008` / `PMC11688372` | 2024 | *Frontiers in Oncology* | `corresponding_last` (7/7) | `Dual_Shandong_USTC` | None | None found |

## 4. Official Retraction, EOC & Correction Notices (Live PubMed + Crossref)
- **Retractions**: **`1`** (middle author; **`0`** as corresponding/last author)
- **Expressions of Concern**: **`0`**
- **Corrections / Errata**: **`3`** (all middle author; **`0`** as corresponding/last author)

| Original DOI | PMID | Year | Notice Type | Notice Reference & Date | Role | Verification |
|---|---|---:|---|---|---|---|
| `10.18632/oncotarget.12190` | `27677076` | 2016 | **Retracted Publication** | `10.18632/oncotarget.28884` (`PMID=42190130`, `2026-01-06`) | `middle` (6/7) | Verified via EuropePMC ORCID `0000-0002-8327-2524` + Shandong Cancer Hospital affiliation |
| `10.1016/j.lungcan.2007.11.007` | `18177978` | 2008 | Erratum | *Lung Cancer* 2009 Feb;63(2):305 | `middle` (4/13) | PubMed `ErratumIn` |
| `10.1136/jitc-2022-004952` | `36600554` | 2022 | Correction | `10.1136/jitc-2022-004952corr1` (`PMID=37460251`, `2023-07-17`) | `middle` (12/23) | PubMed `ErratumIn` + Crossref `updated-by` |
| `10.1002/advs.202413125` | `40089870` | 2025 | Correction | `10.1002/advs.202506627` (`PMID=40391796`, Aug 2025) | `middle` (11/13) | PubMed `ErratumIn` |

## 5. Legal OA Source Data Excel OOXML Forensics (12 Detectors, 11 FP Traps)
- **Scope**: All `101` verified PMCIDs queried via AWS S3 `pmc-oa-opendata.s3.amazonaws.com` and PMC JATS XML supplementary links.
- **Downloaded & Scanned Workbooks**: **`7` workbooks across `5` unique PMCIDs** (`0` Springer CDN 502/503 skips; `0` HTML redirect stubs).
- **Result**: **`7/7 (100.0%) CLEAN`**, **`0` alerts**, **`0` net-new L1**, **`0` net-new L2**, **`0` AI/bot software tags**.

| PMCID | DOI | Year | Workbook | Role | Sheets | `workbook_total_formulas` | `application` | Verdict |
|---|---|---:|---|---|---:|---:|---|---|
| `PMC5268643` | `10.1371/journal.pone.0170901` | 2017 | `pone.0170901.s001.xls` | `corresponding_last` | 1 | N/A (BIFF8) | Legacy `.xls` | CLEAN (0 alerts) |
| `PMC5268643` | `10.1371/journal.pone.0170901` | 2017 | `pone.0170901.s002.xls` | `corresponding_last` | 2 | N/A (BIFF8) | Legacy `.xls` | CLEAN (0 alerts) |
| `PMC7656441` | `10.21037/jtd-20-2450` | 2020 | `jtd-20-2450-1.xlsx` | `corresponding_last` | 1 | `0` | Microsoft Excel | CLEAN (0 alerts) |
| `PMC8201893` | `10.1186/s40644-021-00410-w` | 2021 | `40644_2021_410_MOESM1_ESM.xlsx` | `co_corresponding` | 1 | `0` | Microsoft Excel | CLEAN (0 alerts) |
| `PMC9329611` | `10.3389/fonc.2022.928605` | 2022 | `Table_1.xlsx` | `corresponding_last` | 1 | `0` | Microsoft Macintosh Excel | CLEAN (0 alerts) |
| `PMC9329611` | `10.3389/fonc.2022.928605` | 2022 | `Table_2.xlsx` | `corresponding_last` | 1 | `0` | Microsoft Macintosh Excel | CLEAN (0 alerts) |
| `PMC10788471` | `10.1111/1759-7714.15175` | 2024 | `TCA-15-172-s001.xlsx` | `corresponding_last` | 5 | `365` | Microsoft Excel | CLEAN (0 alerts) |

## 6. Privacy & Hygiene Notes
- Non-author third-party `docProps/core.xml` creator/modifier usernames are **excluded** from all deliverables.
- Zero raw email addresses and zero server `home-directory` paths appear in any synced deliverable.
- Most remaining `hasSuppl=Y` PMCIDs (`43/48`) host supplementary PDF/DOCX tables rather than machine-readable Excel/ZIP Source Data; temporary downloaded files on R2 have been deleted.
