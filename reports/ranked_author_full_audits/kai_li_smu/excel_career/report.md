# Rank 113 — Kai Li (李凯) Full-Career Disambiguation, Official Notices & Source Data Excel Forensics (Modality 1)

## 1. Target Identity & Homonym Firewall
- **Official Name**: **Kai Li (李凯)**, Professor / Researcher, PhD supervisor
- **Affiliation**: Academy of Orthopedics, Guangdong Province; Guangdong Provincial Key Laboratory of Bone and Joint Degeneration Diseases; Department of Orthopedics, **The Third Affiliated Hospital of Southern Medical University (南方医科大学第三附属医院)**, Guangzhou, China
- **Identifiers**: ORCID `0000-0003-3763-574X` · OpenAlex `A5114021252`
- **Core Collaborators**: Xiaochun Bai (`0000-0001-9631-4781`), Bin Huang (`0000-0001-6295-6647`), Yujin Tang (`0000-0002-0141-7380`), Jia Liu, Dalin Chen, He Cao, Panpan Yang, Honghao Li

### Disambiguation Summary (`step1_disambiguate_and_notices.py`)
| Metric | Count |
|---|---:|
| Raw union candidates (ORCID + PubMed + seed check) | 47 |
| **Verified total records** | **39** |
| — Verified primary/non-notice papers | **36** |
| — Verified official notice records (1 Retraction Notice + 2 Published Errata / 1 Bone Res Correction) | **3** |
| **Purged unrelated `Kai Li` / `Li K` homonyms** | **8** |
| Verified records with PMCID | 20 |
| Authorship roles (36 non-notice papers) | **2 First**, **3 Last**, **31 Middle** |

*(Note: OpenAlex API returned HTTP 429 during the live query window; ORCID's public profile only self-listed 2 JBMR 2021 works. Full career capture was therefore anchored on PubMed XML `ForeName == "Kai"` + verbatim Third Affiliated Hospital of Southern Medical University / Academy of Orthopedics affiliation + publisher-submitted ORCID `0000-0003-3763-574X` checks, cross-validated against EuropePMC `hitCount=38`.)*

---

## 2. Official Notices Audit (Retractions, EOCs & Corrections)
Programmatic PubMed XML (`PublicationType` + `CommentsCorrectionsList`) and Crossref (`updated-by` / `update-to`) screening across all verified DOIs/PMIDs identified **3 unique affected papers** (**1 Retraction**, **2 papers with 3 Corrections**, **0 Expressions of Concern**):

1. **RETRACTED** — `10.1039/d0ra02661a` (PMID `35518337`, *RSC Advances*, 2020)
   - *Title*: Acellularized spinal cord scaffolds incorporating bpV(pic)/PLGA microspheres promote axonal regeneration and functional recovery after spinal cord injury.
   - *Kai Li Role*: **Middle (`#2/12`)** — confirmed via PubMed XML (`Academy of Orthopedics, Guangdong Province, The Third Affiliated Hospital of Southern Medical University`), co-authored with **Jia Liu** (`#1/12`) and **Yujin Tang** (`#12/12`, exact same collaborators as seed #1 `10.1038/s41467-023-41858-7`).
   - *Retraction Notice*: `10.1039/d3ra90004e` (PMID `36741190`, 2023-01-16).

2. **CORRECTED (×2)** — `10.1038/s43587-022-00285-x` (PMID `37118283`, *Nature Aging*, 2022)
   - *Title*: Skin chronological aging drives age-related bone loss via secretion of cystatin-A.
   - *Kai Li Role*: **Middle (`#11/14`)** — Academy of Orthopedics, SMU Third Affiliated Hospital, with **Xiaochun Bai** (`#12/14`) and **Bin Huang** (`#14/14`).
   - *Author Corrections*:
     - `10.1038/s43587-023-00458-2` (PMID `37365344`, *Nat Aging* Aug 2023)
     - `10.1038/s43587-026-01199-8` (PMID `42521875`, *Nat Aging* Aug 2026)

3. **CORRECTED (×1)** — `10.1038/s41413-022-00204-1` (PMID `35256591`, *Bone Research*, 2022)
   - *Title*: mTORC1 induces plasma membrane depolarization and promotes preosteoblast senescence by regulating the sodium channel Scn1a.
   - *Kai Li Role*: **Middle (`#8/15`)** — Academy of Orthopedics, SMU Third Affiliated Hospital, with **Xiaochun Bai** (`#12/15`) and **Bin Huang** (`#15/15`).
   - *Correction*: `10.1038/s41413-023-00276-7` (PMID `37474508`, *Bone Res* Jul 2023).

---

## 3. Source Data Excel OOXML Forensics

### A. Confirmed Master-Ledger Seed Verdicts (Both Last-Author *Nature Communications*)
| Seed DOI | PMID / PMCID | Year / Journal | Role | Status | Master-Ledger Quantitative Anomaly |
|---|---|---|---|---|---|
| `10.1038/s41467-023-41858-7` | `37794006` / `PMC10550997` | 2023 *Nat Commun* | **Last (`#12/12`)** | 🔴 Priority Investigation (Unretracted) | `exact_block_copy`: ALL 40/40 SA-beta-Gal (%) values in `S-Fig 10e` track `S-Fig 10a` cell-by-cell (`r = 0.998165`, `max\|diff\| = 0.68`, `mean\|diff\| = 0.29`). |
| `10.1038/s41467-026-68399-z` | `41530151` / `PMC12909930` | 2026 *Nat Commun* | **Last (`#16/16`)** | 🔴 Priority Investigation (Unretracted) | `exact_block_copy; offset_tail_lock`: Across both genotypes, 6/8 mice in `sh IL-36R (i.a.)` (`R6:R11` & `U6:U11`) are 9-decimal-place exact copies of `mIL-36Ra (i.a.)` (`Q8:Q13` & `T8:T13`) shifted up by 2 rows (12/16 mice spliced identically). |

*(Network availability note: `static-content.springer.com` returned intermittent HTTP 502/503 responses during this live download window; both seed `MOESM4` workbooks could not be re-downloaded live in this session, while remaining verified in `live_unique_l1_papers_master.csv`.)*

### B. Net-New Legal OA Source Data Workbooks Harvested & Scanned (`0` New Alerts / `CLEAN`)
Across all accessible net-new Nature Portfolio workbooks retrieved from `static-content.springer.com` (**2 papers, 5 `.xlsx` workbooks, 29 sheets**):

| DOI | Year / Journal | Role | Workbook | Size | Sheets | Workbook Formulas | Alerts | Verdict |
|---|---|---|---|---:|---:|---:|---:|---|
| `10.1038/s41413-024-00357-1` | 2024 *Bone Research* | **Last** | `41413_2024_357_MOESM5_ESM.xlsx` | 498,671 B | 2 (`Diff_distribution`, `ShFSCNvsIL1`) | 0 | 0 | **CLEAN** (differential expression table; `lastModifiedBy: ee ke`, co-author on seed #2) |
| `10.1038/s43587-022-00285-x` | 2022 *Nature Aging* | Middle (`#11/14`) | `43587_2022_285_MOESM4_ESM.xlsx` | 25,032 B | 1 (`Sheet1`, 180×9) | 0 | 0 | **CLEAN** |
| `10.1038/s43587-022-00285-x` | 2022 *Nature Aging* | Middle (`#11/14`) | `43587_2022_285_MOESM7_ESM.xlsx` | 22,101 B | 9 (`Figure 3c–p`) | 0 | 0 | **CLEAN** *(note: `modified: 2026-07-25`, `lastModifiedBy: Meenakshi S.K` — updated prior to Aug 2026 Author Correction)* |
| `10.1038/s43587-022-00285-x` | 2022 *Nature Aging* | Middle (`#11/14`) | `43587_2022_285_MOESM9_ESM.xlsx` | 23,369 B | 10 (`Figure 5c–s`) | 0 | 0 | **CLEAN** *(note: `modified: 2026-07-25`, `lastModifiedBy: Meenakshi S.K` — updated prior to Aug 2026 Author Correction)* |
| `10.1038/s43587-022-00285-x` | 2022 *Nature Aging* | Middle (`#11/14`) | `43587_2022_285_MOESM10_ESM.xlsx` | 18,434 B | 7 (`Figure 6b–n`) | 0 | 0 | **CLEAN** |

- **Cross-workbook / cross-sheet clone check** across all 27 sheets of *Nature Aging* 2022 (`MOESM4, MOESM7, MOESM9, MOESM10`): **`0` hits**.
- **Clean denominator (net-new live-scanned)**: **`2/2` papers (`5/5` workbooks, `29/29` sheets) = `100.0%` CLEAN** on the accessible subset. *(Additional MOESM indices remained behind temporary HTTP 502/503 responses and can be re-harvested when Springer CDN stabilizes.)*

---

## 4. Calibrated Assessment & Hygiene
- Both **unretracted L1 seed anomalies** are **last-author *Nature Communications*** papers (`2023` & `2026`) led by **Kai Li (李凯)**, representing **Priority Investigation** findings.
- Separate from those two seeds, Kai Li's verified career includes **1 retracted middle-author paper** (*RSC Advances* 2020, `#2/12`, with **Jia Liu** & **Yujin Tang**) and **2 corrected middle-author papers** (*Nature Aging* 2022 ×2 corrections, `#11/14`; *Bone Research* 2022 ×1 correction, `#8/15`, both with **Xiaochun Bai** & **Bin Huang**).
- The 5 net-new Source Data / supplementary `.xlsx` workbooks accessible during this session showed **0** automated OOXML anomalies.
- Deliverables synced cleanly with **0 raw emails** and **0 server-path leaks**; temporary bulk downloads purged from compute storage.
