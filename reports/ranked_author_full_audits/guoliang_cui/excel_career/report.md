# Modality 1 Full-Career Integrity Audit — Rank 104: Guoliang Cui (`崔国梁`)

- **Identifiers**: ORCID `0000-0001-5559-7957` | OpenAlex `A5037980406`
- **Affiliations**: Division of Life Sciences and Medicine, University of Science and Technology of China (USTC) & Institute of Health and Medicine (IHM), Hefei, China; formerly Group Leader, T Cell Metabolism Group (D140/D192), German Cancer Research Center (DKFZ), Heidelberg & HI-TRON Mainz, Germany; formerly Yale University School of Medicine (US training) and CAS Institute for Nutritional Sciences, Shanghai, China.
- **Seed DOIs**: `10.1038/s41467-024-50341-w` (`PMC11258287`, PMID `39025856`), `10.1038/s42255-026-01462-7` (PMID `41862754`)
- **Audit Host**: R2 (`OMP_NUM_THREADS=4`, raw temporary download directories removed post-verification)

---

## 1. Disambiguation & Clean Career Denominators

- **Candidate pool**: 187 unique PMIDs aggregated from ORCID (`22` DOIs / `10` PMIDs), EuropePMC (`135` items), and PubMed E-utilities (`115` items). OpenAlex returned `HTTP 429` rate-limiting during the query window; `0` ORCID or seed DOIs were missing from PubMed XML.
- **Homonyms purged**: `153 / 187` candidate records rejected as unrelated homonyms/non-biology papers.
- **Verified corpus**: **34 PubMed records = 32 unique primary publications + 2 Published Erratum/Correction notice records**.

### Geography / Era × Authorship Role Breakdown (32 Primary Publications)

| Geography / Era | `corresponding_last` | `co_corresponding` | `first` | `middle` | Total |
|---|---:|---:|---:|---:|---:|
| `CAS_Shanghai_China_training` (2009–2012) | 0 | 0 | 3 | 1 | **4** |
| `US_training` (Yale, 2014–2017) | 0 | 0 | 1 | 3 | **4** |
| `DKFZ_Germany` (2018–2023) | 10 | 1 | 0 | 3 | **14** |
| `Germany_China_collab` (DKFZ + USTC, 2023–2026) | 5 | 0 | 0 | 0 | **5** |
| `USTC_China` (pure USTC/IHM, 2024–2026) | 4 | 0 | 0 | 1 | **5** |
| **Total (Primary Papers)** | **19** | **1** | **4** | **8** | **32** |

> **Attribution Note**: The 2009–2012 Shanghai papers (CAS Institute for Nutritional Sciences) are explicitly separated from `USTC_China`. All `5/5` dual-affiliated `Germany_China_collab` primary papers (2023–2026) have Guoliang Cui as `corresponding_last`.

---

## 2. Official Notices Audit (32 Primary Papers)

- **Retractions**: `0 / 32`
- **Expressions of Concern**: `0 / 32`
- **Published Corrections / Errata**: `2 / 32`
  1. **`10.1038/s41590-023-01636-5`** (PMID `37813964`, *Nature Immunology* 2023, `Germany_China_collab`, `corresponding_last`) — **Author Correction** published `2026-11-20` (`10.1038/s41590-026-02755-5`, PMID `43064786`).
  2. **`10.1038/s41385-020-0317-3`** (PMID `32612160`, *Mucosal Immunology* 2021, `DKFZ_Germany`, `middle`) — **Erratum** published `2021-01` (`10.1038/s41385-020-0324-4`, PMID `32704034`).
- **Editorial Commentaries (`CommentIn`)**: `4 / 32` (benign scientific commentaries in *JCI* 2011, *Cell* 2015, *Immunity* 2021, *Cancer Cell* 2023).

---

## 3. Legal OA Source Data Excel OOXML Forensics (38 Workbooks, 189 Sheets)

> **Access Note**: During the harvest window, `www.nature.com` and `static-content.springer.com` returned `HTTP 502/503` (SNPaaS/Varnish) and EuropePMC `fullTextXML` timed out. NCBI PMC (`HTTP 200`) was probed across all 16 PMCIDs (1 xlsx link on `PMC13493952` failed magic-byte validation). All **38 valid cached raw workbooks** covering both seed papers and both corrected papers were directly re-verified on R2 with our Zero-False-Positive raw-evidence gate.

| PMID / DOI | Journal (Year) | Era / Role | WBs / Sheets / `<f>` | Verdict | Verified Raw-Evidence Summary |
|---|---|---|---|---|---|
| `39025856` / `10.1038/s41467-024-50341-w` | *Nat Commun* (2024) | `Germany_China_collab` / `corresponding_last` | 3 / 101 / 138 | **🔴 PRIORITY_INVESTIGATION (Seed #1 Re-verified)** | `MOESM9_ESM.xlsx` `Supp. Fig. 2e`: `ECAR Mito M1 KO` (`I23:K25`) copies `OCR Mito M2 WT` (`F7:H9`) **9/9 exact** to 6+ sig figs; `ECAR Mito M2 KO` (`M20:M31`) copies `OCR Mito M2 KO` (`L4:L15`) with **11/12 exact 0.0** and **1 exact `+2` shift** (`12.8518 → 14.8518`). Benign `Time (minutes)` & `mw` alerts discarded. |
| `41862754` / `10.1038/s42255-026-01462-7` | *Nat Metab* (2026) | `Germany_China_collab` / `corresponding_last` | 17 / 20 / 6 | **🔴 PRIORITY_INVESTIGATION (Seed #2 Re-verified)** | `MOESM7_ESM.xlsx` `Sheet1` (`3C. AUC`, R43–R60): exact within-column duplicate mice in **all 4 groups** totaling **22 duplicated mice**: `female_WT` (`n=18`, unique `12`, 6 dupes), `female_KO` (`n=16`, unique `12`, 4 dupes), `male_WT` (`n=18`, unique `12`, 6 dupes), `male_KO` (`n=18`, unique `12`, 6 dupes). Benign `testosterone (nM)` 2-fold dilution flag in `MOESM8` discarded. |
| `37813964` / `10.1038/s41590-023-01636-5` | *Nat Immunol* (2023) | `Germany_China_collab` / `corresponding_last` | 15 / 61 / 0 | **🔵 EXISTING_CORRECTION_POST_PATCH_CLEAN** | **3 workbooks** (`MOESM4` Fig 3, `MOESM6` Fig 5, `MOESM7` Fig 6) carry `docProps/core.xml` `lastModifiedBy="Meenakshi S.K"` dated `2026-11-16T07:32–07:34Z` (4 days before the `2026-11-20` Author Correction `10.1038/s41590-026-02755-5`). All automated flags (`NH4OH` 2-fold dilutions, Seahorse `Time`, 1-sig-fig ChIP/MS values) verified benign. **0 net-new unpatched L1 Excel anomalies** remain. |
| `32612160` / `10.1038/s41385-020-0317-3` | *Mucosal Immunol* (2021) | `DKFZ_Germany` / `middle` | 3 / 7 / 0 | **CLEAN** | Automated `mean == median` alerts in `MOESM2` are mathematically expected for `n=2` RNA-seq replicates. Middle-author paper with prior 2021 Erratum. |

---

## 4. Calibrated Assessment & Hygiene Confirmation

- **Key pattern**: Both confirmed `L1_EXCEL` priority-investigation papers (`10.1038/s41467-024-50341-w`, `10.1038/s42255-026-01462-7`) AND the recently corrected *Nature Immunology* 2023 paper (`10.1038/s41590-023-01636-5`, Author Correction `2026-11-20`) sit in the **`Germany_China_collab` (`corresponding_last`)** era (3/5 papers in that era show either confirmed raw-Excel anomalies or a formal 2026 Author Correction). Pure `DKFZ_Germany` Excel-audited work (`32612160`, middle author) is clean.
- **No accusation of intentional fraud** is made without lab notebooks, raw instrument exports, and author responses.
- **Deliverable hygiene**: Verified `0` remote home-path leaks and `0` raw email addresses across all 5 synced files. Bulky temporary download folders deleted on R2.
