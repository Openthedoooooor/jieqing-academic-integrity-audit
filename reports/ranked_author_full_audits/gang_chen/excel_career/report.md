# Modality 1 Forensic Audit Report — Rank 90: Gang Chen (陈刚)

- **Institution**: School & Hospital of Stomatology, Wuhan University (武汉大学口腔医学院)
- **ORCID**: `0000-0003-3332-3511` | **OpenAlex**: `A5100389324` *(confirmed homonym-contaminated; NOT used raw)*
- **Known seeds**: `10.1038/s41467-025-59621-5` (shared w/ R76 Jinfang Zhang), `10.1038/s41590-024-02047-w` (shared w/ R58 Chengqi Yi & R76 Jinfang Zhang)

## 1. Career Disambiguation & Exact Clean Denominators

| Metric | Count |
|---|---:|
| Candidate PubMed XML records scanned | **394** |
| **Purged homonyms & non-matches** | **269** |
| — Other institutions (`HOMONYM_OTHER_INSTITUTION`) | 145 |
| — Non-Gang Chen with initial G (e.g., Guanghui, Gai-Li, Guo-Xin, Guan-Ying Chen) | 98 |
| — Wuhan non-WHU (`HOMONYM_WUHAN_NON_WHU`) | 11 |
| — WHU non-Stomatology (Zhongnan/Renmin Hosp., Basic Med., Physics) | 7 |
| — No Gang Chen author / consortium | 5 |
| — No affiliation & no WHU Stomatology lab co-author match | 3 |
| **Kept deduplicated records** | **125** |
| — **Clean papers (original / review / editorial, incl. 1 retracted)** | **122** |
| — Standalone correction notice records | 3 |

### Split by Collaboration (Shared w/ R76 Jinfang Zhang vs Independent) & Author Role

| Cohort | Total | `last_corresponding` | `co_corresponding` | `first` | `middle` |
|---|---:|---:|---:|---:|---:|
| **All clean papers** | **122** | 41 | 15 | 7 | 59 |
| **Independent of R76** | **119** | 41 | 13 | 7 | 58 |
| **Shared w/ R76 Jinfang Zhang** | **3** | 0 | 2 | 0 | 1 |

**Shared with R76 Jinfang Zhang (`张金方`) — 3 papers**:
1. `10.1038/s41467-025-59621-5` (*Nat Commun*, 2025, `PMID:40379682`, seed) — `co_corresponding` (pos 21/24)
2. `10.1038/s41590-024-02047-w` (*Nat Immunol*, 2025, `PMID:39762445`, seed, also shared w/ R58 Chengqi Yi) — `co_corresponding` (pos 16/19)
3. `10.1038/s41467-022-29401-6` (*Nat Commun*, 2022, `PMID:35361799`, **newly identified**) — `middle` (pos 17/23)

## 2. Full-Career Official Notices Audit (PubMed + Crossref)

- Crossref checked: **107/122** papers with DOIs; PubMed `CommentsCorrectionsList` & `PublicationType` checked across all **122** papers.
- **Confirmed Retractions**: **1**
  - `PMID:23272116` (`10.1371/journal.pone.0051549`, *PLoS One*, 2012) — *"Epithelial mesenchymal transition is required for acquisition of anoikis resistance and metastatic potential in adenoid cystic carcinoma."* (`middle`, pos 4/10, Yi-Fang Zhao lab, **Independent of R76**). Retracted by `PMID:25208330` (`10.1371/journal.pone.0108117`, *PLoS One*, 2014-09-10).
- **Confirmed Expressions of Concern**: **0**
- **Confirmed Corrigenda / Author Corrections / Errata**: **4** (all **Independent of R76**):
  1. `PMID:39571703` (`10.1016/j.cellsig.2024.111519`, *Cell Signal*, 2025, **`co_corresponding` pos 4/5**) → Corrigendum `PMID:43180349` (`10.1016/j.cellsig.2026.113069`, 2026-12-12).
  2. `PMID:28005331` (`10.1021/acsnano.6b05630`, *ACS Nano*, 2017, **`last_corresponding` pos 10/10**) → Correction `PMID:38900959` (`10.1021/acsnano.4c04114`, 2024-07-02).
  3. `PMID:28953887` (`10.1038/nature24040`, *Nature*, 2017, `middle` pos 12/41, UPenn Wei Guo lab) → Author Correction `PMID:30532003` (`10.1038/s41586-018-0814-7`, 2019-01; minor omitted-references amendment).
  4. `PMID:20959361` (`10.1124/mol.110.066910`, *Mol Pharmacol*, 2011, `middle` pos 2/8, WHU Stomatology) → Erratum `10.1124/mol.79.3.628` (2011-03).
- **Notable excluded homonym notice**: `PMID:37651068` (*J Mol Histol*, 2023 Correction) belongs to a different *Gang Chen* at Zhongnan Hospital of Wuhan University (Esophageal Mediastinal Oncology) and was **purged**.

## 3. Legal OA Source Data Excel OOXML Forensics (0% FP Enforced)

- Probed **14** Nature Portfolio papers (`10.1038/*`) and **36** non-Nature PMC OA papers.
- Harvested and audited **47** legal OA Source Data spreadsheets across **6** papers (**46** OOXML `.xlsx` + **1** legacy `.xls`):
  - `10.1038/s41590-024-02047-w` (*Nat Immunol* 2025, seed, shared w/ R76 & R58): 14 files (13 `.xlsx`, 1 `.xls`)
  - `10.1038/s41467-025-59621-5` (*Nat Commun* 2025, seed, shared w/ R76): 1 file (`.xlsx`)
  - `10.1038/s41467-024-48200-9` (*Nat Commun* 2024, Independent): 1 file (`.xlsx`)
  - `10.1038/s41467-022-29401-6` (*Nat Commun* 2022, shared w/ R76): 1 file (`.xlsx`)
  - `10.1038/nature24040` (*Nature* 2017, UPenn Wei Guo lab): 15 files (`.xlsx`)
  - `10.1038/s41586-018-0392-8` (*Nature* 2018, UPenn Wei Guo lab, first author): 15 files (`.xlsx`)
- **OOXML Inspection Results**:
  - Comments (`xl/comments*.xml` / threaded): **0**
  - Hidden sheets: **0**
  - External workbook links: **0**
  - Automated formula/duplicate flags manually verified: **12/12 cleared benign** (unit conversions `*1e-6`, plate-reader background subtraction `=L2-0.1`, `T.TEST` `#DIV/0!` on all-zero `[0,0,0]` vectors, control normalization `=C31/0.13315`, shared timepoint axes, shared drug-dilution columns, and same-cohort cross-panel patient measurements/IHC scores).
  - **Verified Excel manipulation / fabrication hits**: **0** (0% FP).
