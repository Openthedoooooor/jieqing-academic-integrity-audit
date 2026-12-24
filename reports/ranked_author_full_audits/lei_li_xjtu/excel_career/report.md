# Modality 1 Audit Report — Rank 116: Lei Li (`李磊`)
**Institution**: Department of Urology, First Affiliated Hospital of Xi'an Jiaotong University (`西安交通大学第一附属医院泌尿外科`)  
**Identifiers**: ORCID `0000-0003-4928-8722` | OpenAlex `A5100754578`  
**Seeds**: `10.1002/advs.77298` (BLAST) | `10.1038/s41556-025-01610-3` (Excel)

## 1. Extreme Homonym Firewall & Clean Career Denominators
- **OpenAlex Pollution Warning**: OpenAlex author cluster `A5100754578` contains extensive cross-institution homonym contamination (Jingchu University of Technology, South China Agricultural University, Ningbo University, Tongji University, Chongqing Normal University, Beijing Tongren Hospital, Shanghai Jiao Tong University). It was **NOT** trusted as an inclusion anchor.
- **Verified Career Denominator** (PubMed XML anchored on ORCID `0000-0003-4928-8722` + XJTU First Affiliated Hospital Urology / verified Dalin He–Chawnshang Chang collaboration network):
  - **126 verified papers** (`59` with PMCID; `10` Nature Portfolio; `5` *Advanced Science*)
  - `VERIFIED_ORCID`: **15**
  - `VERIFIED_AFFIL_COAUTH`: **92**
  - `VERIFIED_COLLAB_NETWORK`: **19**
  - **Purged non-XJTU homonyms**: **2** (`41306555` Anhui Medical Univ.; `42680747` Beijing Ditan Hosp.)
  - **Excluded ambiguous (initial-only / insufficient affiliation)**: **30**

## 2. Official Notices Audit (All Verified in PubMed XML)
Total unique target papers with official notices: **8** (**1 Retraction**, **1 Editor's Note**, **6 Errata/Corrigenda**):

| Notice Type | Target PMID | Target DOI | Year (Orig/Notice) | Journal | Lei Li Role | Notice PMID / DOI |
|---|---:|---|---|---|---|---|
| **Retraction** | `33145996` | `10.1002/2211-5463.13025` | 2021 / 2023 | *FEBS Open Bio* | **`last`** | `36504376` / `10.1002/2211-5463.13529` |
| **Editor's Note** | `21385902` | `10.1158/0008-5472.can-10-1791` | 2011 / 2019 | *Cancer Research* | **`last`** | `31791961` / `10.1158/0008-5472.CAN-19-3162` |
| Corrigendum | `26410305` | `10.1016/j.cellsig.2015.09.014` | 2015 / 2026 | *Cellular Signalling* | `middle(10/15)` | `42448519` / `10.1016/j.cellsig.2026.112700` |
| Corrigendum | `26231735` | `10.1016/j.canlet.2015.07.027` | 2015 / 2020 | *Cancer Letters* | `middle(2/9)` | `32487367` / `10.1016/j.canlet.2020.05.017` |
| Correction | `25940439` | `10.18632/oncotarget.3619` | 2015 / 2016 | *Oncotarget* | `middle(2/13)` | `28082729` / `10.18632/oncotarget.13913` |
| Correction | `25895025` | `10.18632/oncotarget.3651` | 2015 / 2016 | *Oncotarget* | `first` | `28082728` / `10.18632/oncotarget.13912` |
| Correction | `24924778` | `10.1158/0008-5472.can-13-2681` | 2014 / 2016 | *Cancer Research* | `middle(2/9)` | `27698191` / `10.1158/0008-5472.CAN-16-2275` |
| Corrigendum | `22831834` | `10.1093/jmcb/mjs042` | 2013 / 2020 | *J Mol Cell Biol* | collab network | `33537701` / `10.1093/jmcb/mjaa077` |

## 3. Seed Verification (`live_unique_l1_papers_master.csv`)
1. **`10.1002/advs.77298`** (`PMC13496282`, PMID `42627676`, *Adv Sci* 2026, BLAST seed, Lei Li = `middle(5/15)`): confirmed in master ledger (`CYLD` shRNA #1 matches `PAK4` 21/21). AWS S3 `PMC13496282.1/` contains `13` keys and `0` Excel/ZIP files.
2. **`10.1038/s41556-025-01610-3`** (PMID `40033101`, *Nat Cell Biol* 2025, Excel seed, Lei Li = `last`, exact ORCID match): confirmed in master ledger (`Extended Data Fig. 1e` Vehicle vs `1j` CM linear mapping `y = ax + 100(1-a)`). Retrieved `41556_2025_1610_MOESM3_ESM.xlsx` (254 KB, 3 sheets, `0` formulas) → **CLEAN**; `MOESM1/2/4..9` returned HTTP 503 at Springer CDN edge and were cleanly skipped without bypassing.

## 4. Legal OA Source Data Excel OOXML Forensics
- **Candidates probed**: `60` OA / Nature Portfolio / seed papers via AWS S3 `pmc-oa-opendata` (`{PMCID}.1/` root prefix) + direct Springer CDN (`static-content.springer.com/esm/`).
- **Papers with valid `.xlsx` scanned**: **`8`** (**`17` workbooks** total, including seed `MOESM3_ESM.xlsx`)
- **Net-new Excel anomalies detected**: **`0`** (`17/17` **CLEAN** — `0` suspicious `<f>` formulas, `0` flagged comments, `0` ImageJ `IntDen != RawIntDen` breaks, `0` exact clones, `0` tail-locked shifts, `0` affine synthesis hits).

| Paper DOI | Journal | Year | Workbooks Scanned | Lei Li Role | Verdict |
|---|---|---:|---:|---|---|
| `10.1038/s41556-025-01610-3` | *Nat Cell Biol* (seed) | 2025 | 1 (`MOESM3`) | `last` | CLEAN (`MOESM4..9` HTTP 503) |
| `10.1038/s41388-025-03588-6` | *Oncogene* | 2025 | 1 | `co-senior/penultimate` | CLEAN |
| `10.1038/s41467-024-45796-w` | *Nat Commun* | 2024 | 4 | `middle(2/22)` | CLEAN |
| `10.1038/s41556-020-0562-4` | *Nat Cell Biol* | 2020 | 7 | `middle(23/27)` | CLEAN |
| `10.1172/jci189048` | *JCI* | 2025 | 1 | see ledger | CLEAN |
| `10.1016/j.ebiom.2024.105162` | *EBioMedicine* | 2024 | 1 | see ledger | CLEAN |
| `10.1126/sciadv.adk8908` | *Sci Adv* | 2024 | 1 | see ledger | CLEAN |
| `10.1172/jci166647` | *JCI* | 2023 | 1 | see ledger | CLEAN |

## 5. Hygiene & Placement Confirmation
- All API queries, downloads, and OOXML parsing executed exclusively on remote server **R2**.
- Bulky temporary download folders deleted on R2 prior to sync.
- Synced deliverables scrubbed for `0` remote home-directory path leaks and `0` raw email addresses.
