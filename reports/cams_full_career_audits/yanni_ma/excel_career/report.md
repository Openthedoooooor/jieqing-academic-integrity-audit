# Full-Career Scientific Integrity Audit: Yanni Ma (CAMS IBMS / PUMC) — Mission `CAMS-YM-1`

**Date:** 2026-12-23 | **Compute:** Remote Linux node (max 4 threads, legal OA only) | **Protocol:** 0.0% FP, FP-1..FP-13 active exoneration checks  
**Privacy:** Zero personal contact info, emails, workbook creator names, or SSH hostnames included.

---

## 1. Executive Summary

- **Strict Homonym Disambiguation:** Screened **`361`** candidate records across OpenAlex (7 author IDs) and PubMed (`"Yanni Ma"`, `"Ma Yanni"`, CAMS/IBMS/Jia Yu network). Purged **`287`** non-CAMS homonyms (including catching **`10.1016/j.xcrm.2025.102284`**, *Cell Rep Med* 2025, a homonym at Third Xiangya Hospital, Central South University wrongly merged by OpenAlex). Separated **`4`** `ErratumFor` notice documents from primary research articles.
  - **Clean True-Career Corpus:** **`70`** primary research articles (2005–2026; primary verified ORCID `0000-0003-2737-4347`).
- **Official Notices Census (100% Live Crossref + PubMed + EuropePMC):**
  - **`4 / 70` (`5.71%`, 95% Wilson CI `2.24%–13.79%`) RETRACTED** — all 4 are `middle_coauthor` roles (`8/13`, `14/18`, `5/12`, `10/13`), retracted 2022–2026 for image duplication/cross-article reuse!
  - **`1 / 70` (`1.43%`) EDITOR'S NOTE** (`10.1093/nar/gkt848`, *Nucleic Acids Res* 2014, Editor's Note 2025-02-27 flagging 3 image-duplication concerns).
  - **`4 / 70` (`5.71%`) PUBLISHED ERRATA/CORRECTIONS** (2 of 4 are **first-author** papers: *Dev Cell* 2021 `1/36`, *EMBO J* 2015 `1/16`).
  - **Total primary papers with official notices:** **`9 / 70` (`12.86%`)**.
- **Complete OA Source Data Excel Audit (`8` papers, `67` unique workbooks):**
  - **`3 / 8` (`37.50%`, 95% Wilson CI `13.68%–69.43%`) `CONFIRMED_PRIORITY_L1`** — all **3** are *Nature*-portfolio papers, **unretracted with zero errata**, **`<f> = 0`**, and **2 of 3 are brand-new L1 discoveries missed by `C145`/`C163`!**
    - **`2 / 3`** are **corresponding / co-corresponding** (`10.1038/s41556-024-01607-4`, `10.1038/s41467-025-63700-y`).
    - **`1 / 3`** is **middle coauthor** (`10.1038/s41556-022-00968-y`, `20/25`, Jia Yu Lab).
  - **`5 / 8` (`62.50%`) `CLEAN_EXCEL`** (including **`10.1038/s41467-019-12292-5`**, whose Excel is clean while prior `C163-H04` **L2 ICLAC `MGC-803` 39x** stands separately).

---

## 2. Official Retractions, Editor's Notes & Corrections (`official_notices.csv`)

| Status | Year | DOI | Journal | YM Role | Notice DOI / Date | Verified Notice Reason (PMC Full-Text) |
|---|---:|---|---|---|---|---|
| **Retracted** | 2013 | `10.1371/journal.pone.0060369` | *PLoS One* | `middle_coauthor (8/13)` | `10.1371/journal.pone.0282980` (2023-03-29) | Image similarities (Fig 2C/3B) across articles; peer-review/authorship concerns. YM agreed. |
| **Retracted** | 2014 | `10.1371/journal.pone.0088057` | *PLoS One* | `middle_coauthor (14/18)` | `10.1371/journal.pone.0283120` (2023-03-29) | Image similarities (Fig 5B) across 2 other articles; peer-review/authorship concerns. YM agreed. |
| **Retracted** | 2016 | `10.1371/journal.pgen.1006259` | *PLoS Genet* | `middle_coauthor (10/13)` | `10.1371/journal.pgen.1012224` (2026-07-09) | Cross-paper & intra-paper Western blot duplication (Figs 4C, 6A, S3). |
| **Retracted** | 2019 | `10.1002/1878-0261.12527` | *Mol Oncol* | `middle_coauthor (5/12)` | `10.1002/1878-0261.13331` (2022-12-01) | Reuse of Figs 3 & 4 in >=6 other publications (2 same lab, 4 other labs). |
| **Editor's Note** | 2014 | `10.1093/nar/gkt848` | *Nucleic Acids Res* | `middle_coauthor (10/17)` | `10.1093/nar/gkaf208` (2025-02-27) | 3 image-duplication concerns flagged Dec 2024 (Figs 1J/5A, 1I/5B, 5F/6C). |
| **Correction** | 2015 | `10.1007/s10120-014-0340-8` | *Gastric Cancer* | `middle_coauthor (6/12)` | `10.1007/s10120-022-01341-6` (2022-09-22) | Published correction. |
| **Correction** | 2015 | `10.15252/embj.201489957` | *EMBO J* | **`first_author (1/16)`** | `10.1038/s44318-026-00863-4` (2026-07-17) | Published author correction. |
| **Erratum** | 2021 | `10.1016/j.devcel.2020.12.019` | *Dev Cell* | **`first_author (1/36)`** | `10.1016/j.devcel.2025.05.021` (2025-06-23) | Published erratum. |
| **Correction** | 2022 | `10.1084/jem.20211688` | *J Exp Med* | `middle_coauthor (22/29)` | `10.1084/jem.2021168803262025c` (2025-04-04) | Fig 9E β-actin blot erroneously replicated from Fig 8H. |

---

## 3. OA Source Data Excel Forensic Audit (`excel_verdicts.json`)

| DOI | Journal (Year) | YM Role | WBs | Verdict | Key Raw-Artifact Evidence |
|---|---|---|---:|---|---|
| `10.1038/s41556-024-01607-4` | *Nat Cell Biol* (2025) | **`corresponding_last (22/22)`** | 15 | **`CONFIRMED_PRIORITY_L1`** (`C145-H01`) | `MOESM20_ESM.xls` (BIFF8, `<f>=0`, `General` fmt): **`47/141 = 33.33%`** ascending 2-dp pairs `{.12..89}` (`p = 8.935e-18` vs 8/100; **`p = 5.202e-16` vs exact 8/90** excluding `.x0`). Descending null (`13/141 = 9.22%`, `p = 0.488`). Hundredths `1..9` `chi2 = 32.30` (`p = 8.24e-05`). `Fig.7g` R6 has 10/15 shown ascending pairs; `Fig.7h` has `35/111 = 31.53%` (`p = 7.94e-13`). *Secondary `MOESM16/17/18` midpoint claim from C145 conservatively dropped.* |
| `10.1038/s41467-025-63700-y` | *Nat Commun* (2025) | **`co_corresponding (6/7)`** | 14 | **`CONFIRMED_PRIORITY_L1` (NEW)** | `MOESM7_ESM.xlsx :: Fig.2e` & `MOESM11_ESM.xlsx :: Fig.6l` (both `<f>=0`, unretracted): 4 independent genes show exact hardcoded `n=2→n=3` arithmetic midpoints, **3 with impossible 7th/8th-dp parity leaks**: `GSTCD` NC `(1.105814+0.9897311)/2 = 1.04777255`, `HIST1H4H` NC `(1.018541+0.9838451)/2 = 1.00119305`, `AHCTF1` `(4.242751+5.04551)/2 = 4.6441305`, `MDFI` KD-1 `(8.296195+9.136099)/2 = 8.716147` (plus `MRPS23` KD-1 `2.1684375 ≈ 2.168437`). Rules out `mean(NC)=1.0` normalization. |
| `10.1038/s41556-022-00968-y` | *Nat Cell Biol* (2022) | `middle_coauthor (20/25)` | 11 | **`CONFIRMED_PRIORITY_L1` (NEW)** | `MOESM12_ESM.xlsx :: Fig.6f` (`<f>=0`, unretracted): **7/7 consecutive 9-decimal columns** across `MGC-803` (`SETD1A-IgG`, `SETD1A-m6A`, `SETD1B-IgG`, `SETD1B-m6A`) and `HGC-27` (`SETD1A-IgG`, `SETD1A-m6A`, `SETD1B-IgG`) have Row 3 = exact `(R1 + R2) / 2` to 9 dp (`diff = 0.0` on 6/7, `5e-10` on 1/7). Also uses ICLAC line `MGC-803`! |
| `10.1038/s41592-024-02360-0` | *Nat Methods* (2024) | `middle_coauthor (9/12)` | 3 | `CLEAN_EXCEL` | Zero anomalies. |
| `10.1186/s13059-021-02508-7` | *Genome Biol* (2021) | `middle_coauthor (14/17)` | 9 | `CLEAN_EXCEL` | All alerts acquitted (FP-4: `MOESM3` `n=71,775` asc `8.59%`/desc `9.28%` both near `8.89%`; `p.adjust` vs `qvalue`; GO p-value floor). |
| `10.1038/s41467-019-12292-5` | *Nat Commun* (2019) | `co_corresponding (13/14)` | 5 | `CLEAN_EXCEL_PRIOR_L2_ICLAC` | Excel acquitted (FP-4: TCGA miRNA RPM discrete counts). Prior `C163-H04` **L2 ICLAC `MGC-803` (39x)** stands separately. |
| `10.1038/s41467-017-01425-3` | *Nat Commun* (2017) | `middle_coauthor` | 7 | `CLEAN_EXCEL` | Zero anomalies. |
| `10.1007/s11010-013-1726-3` | *Mol Cell Biochem* (2013) | `first_author (1/7)` | 3 | `CLEAN_EXCEL` | All alerts acquitted (FP-4: C6/C7 explicitly labeled `Average of NC` / `Average of KE`). |

---

## 4. Red Team Notes on Precision & Attribution
- **Exact `8/90` Null Refinement (FP-13):** Because Excel `General` drops trailing `.x0` zeros, exact 2-dp endings span 90 values (`01..99` excl. multiples of 10). `MOESM20_ESM.xls` remains overwhelmingly significant (`p = 5.202e-16`).
- **Role Discipline:** All 4 retractions are `middle_coauthor` papers, whereas **2 of the 3 unretracted L1 Excel papers** (`Nat Cell Biol` 2025 `22/22`, `Nat Commun` 2025 `6/7`) and **2 of the 4 published corrections/errata** (`EMBO J` 2015 `1/16`, `Dev Cell` 2021 `1/36`) carry **first-author or corresponding-author** roles.
- **Unverifiable / No-Excel Papers:** `62 / 70` primary papers either predate journal Source Data mandates, are paywalled without OA Source Data, or have no Excel ESM on PMC/Springer OA.
