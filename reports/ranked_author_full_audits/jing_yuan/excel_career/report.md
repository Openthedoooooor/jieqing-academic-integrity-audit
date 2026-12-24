# Modality 1 Audit Report — Rank 111: Jing Yuan (`袁晶`)

- **Institution**: School of Life Sciences, Xiamen University (formerly NIH/NIAID Xin-zhuan Su lab — *Plasmodium* genetics)
- **ORCID**: `0000-0002-8907-9143` | **OpenAlex**: `A5043219268` *(API returned HTTP 429 during harvest; anchored via ORCID + EuropePMC + PubMed E-utilities/XML + Crossref)*
- **Seed DOIs** (both verified in `live_unique_l1_papers_master.csv`):
  - `10.1038/s41467-023-38516-3` (PMID `37208365`, `PMC10199041`, *Nat Commun* 2023, `offset_tail_lock`, `corresponding_or_last`, `XMU_China`)
  - `10.1038/s41467-025-64158-8` (PMID `41093827`, `PMC12528437`, *Nat Commun* 2025, `exact_block_copy`, `corresponding_or_last`, `XMU_China`)

---

## 1. Full-Career Disambiguation & Denominators

| Metric | Count |
|---|---:|
| Unique candidate PubMed XML records fetched | **343** |
| **Purged homonyms / non-target records** | **309** |
| — `no_jing_yuan_author` | 259 |
| — `homonym_unrelated_aff_or_topic` | 42 |
| — `homonym_shenzhen_third_peoples_hosp` | 6 |
| — `homonym_other_infectious_disease` | 2 |
| **Verified PubMed records** | **34** *(33 primary peer-reviewed articles + 1 Published Erratum record [PMID `34467559`])* |
| Non-PubMed ORCID items (bioRxiv / Research Square preprints) | **5** |

### Era Breakdown (34 PubMed Records)
- `XMU_China`: **18** *(includes 1 Published Erratum record)*
- `US_China_collab`: **9**
- `NIH_NIAID_US`: **7**

### Authorship Role Breakdown (34 PubMed Records)
- `corresponding_or_last`: **20** *(includes both seeds + *EMBO J* 2020 erratum)*
- `middle`: **12**
- `first_or_co_first`: **2** (*Nat Chem Biol* 2009, *Science* 2011)

---

## 2. Official Notices Audit (All 34 PubMed Records via PubMed XML + Crossref)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Errata / Corrections**: **2 papers**
  1. **PMID `32395856`** (`10.15252/embj.2019104168`, *EMBO J* 2020, `XMU_China`, `corresponding_or_last`) -> Erratum published 2021-09-01 (**PMID `34467559`**, `10.15252/embj.2021109070`).
  2. **PMID `26218846`** (`10.1371/journal.pone.0133478`, *PLoS One* 2015, `US_China_collab`, `middle`) -> Correction published 2015-08-28 (**PMID `26317876`**, `10.1371/journal.pone.0137490`).

---

## 3. Legal OA Source Data Excel OOXML & Legacy `.xls` Forensics

### Clean Denominators
- **Legal OA sources used**: AWS S3 official `pmc-oa-opendata` bucket + official eLife REST JSON API (`api.elifesciences.org`). *(Nature/Springer/EMBO Press CDNs returned HTTP 502/503 and EuropePMC HTML returned Cloudflare 403 during this session — no gates bypassed.)*
- **Papers successfully downloaded & audited**: **13** *(111 total Excel workbooks: **30 `.xlsx` + 81 `.xls`**)*
- **CLEAN papers**: **11 / 13 (84.6%)**
- **Seed reproduced (`L1`)**: **1 / 1** re-downloaded seed (**PMID `41093827`**, *Nat Commun* 2025)
- **Net-new Priority Investigation (`L1`)**: **1 / 12** non-seed audited papers (**8.3%**, **PMID `35775739`**, *eLife* 2022)
- **Unavailable this session (truncated S3 zip / CDN 502/503)**: **2 papers** — **PMID `37208365`** (*Nat Commun* 2023 seed, confirmed in master CSV) and **PMID `32395856`** (*EMBO J* 2020, erratum exists).

### Key Findings (0% FP Gate Verified Against Raw Sheet Headers & Cell Values)

#### A. 🔴 Priority Investigation (`L1`, **NET-NEW**) — *eLife* 2022 (`10.7554/elife.77447`, PMID `35775739`, `PMC9293000`, `XMU_China`, `corresponding_or_last` [9/9])
- **Artifact**: `elife-77447-fig5-data1.xls` & `elife-77447-fig5-data1-v3.xls` :: `sheet1` (**`Figure 5B: Tir1 and mAID-dhhc2 parasite proliferation in mice`**, `N=3` mice per group)
- **Columns**: `col B` (**`Tir1 / vehicle`**) vs `col E` (**`mAID::dhhc2 / vehicle`**) — two independent mouse cohorts/strains.
- **Exact clones & decimal-tail-locked round tenth-step shifts**:
  - `R8 (24 hpi)`: `0.0049` vs `0.0049` (`Δ = 0.0000`)
  - `R9 (24 hpi)`: `0.0074` vs `0.0074` (`Δ = 0.0000`)
  - `R12 (36 hpi)`: `0.0280` vs `0.0180` (`Δ = -0.0100`)
  - **`R20 (72 hpi)`**: `1.7456` vs `1.4456` (**`Δ = -0.3000`**, shared `.x456`)
  - **`R22 (72 hpi)`**: `2.1990` vs `1.8990` (**`Δ = -0.3000`**, shared `.x990`)
  - **`R25 (96 hpi)`**: `1.9802` vs `1.8802` (**`Δ = -0.1000`**, shared `.x802`)
  - **`R26 (120 hpi)`**: `2.2589` vs `2.0589` (**`Δ = -0.2000`**, shared `.x589`)
  - **`R27 (120 hpi)`**: `2.3542` vs `2.3542` (**`Δ = 0.0000`**, exact 4-dp)
  - `R29 (192 hpi)`: `4.3454` vs `7.1154` (shared `.xx54` tail)
- **Exact Binomial Test** (high-value `>= 0.5%` rows only, `n = 15`): **`5/15`** pairs match the exact trailing 3 decimal digits (`Δ ∈ {0, ±0.1, ±0.2, ±0.3...}`, null `p = 0.001` per pair): **`p = 2.978e-12`**. *(Conservative last-2-digits check: `6/15`, `p = 4.632e-09`.)*
- **Investigation note**: Consistent with calibrated forensic language, this establishes a reproducible quantitative anomaly warranting primary lab-notebook / raw microscopy-slide count verification.

#### B. 🔴 Priority Investigation (`L1`, **SEED REPRODUCED**) — *Nat Commun* 2025 (`10.1038/s41467-025-64158-8`, PMID `41093827`, `PMC12528437`, `XMU_China`, `corresponding_or_last` [9/9])
- **Artifact**: `41467_2025_64158_MOESM4_ESM.xlsx` (`33 sheets`, `workbook_total_formulas = 0`)
- **Cross-sheet exact block copy verified verbatim**:
  - `Fig. 1B` `C61:C67` (header: `Axoneme`) === `Fig. 1I` `C23:C29` (header: `Axoneme`): `[246.03, 235.376, 232.498, 231.627, 228.112, 242.223, 239.307]`
  - Decimal precision transitions inside `Fig. 1B` from 6 dp (`C57:C59`: `241.610169, 221.440678, 233.975673`) to 3 dp at `C60` (`237.304`) and `C61:C67`.

#### C. Paper-by-Paper Verdicts (13 Audited Papers)

| PMID | Year | Journal | Era | Role | Files | Verdict |
|---|---:|---|---|---|---:|---|
| 29233900 | 2017 | mBio | US_China_collab | corresponding_or_last | 2 | CLEAN |
| 31186321 | 2019 | mBio | XMU_China | middle | 1 | CLEAN |
| 32273496 | 2020 | Nat Commun | US_China_collab | corresponding_or_last | 1 (37 sheets) | CLEAN *(4 Distance[nm] axis alerts rejected)* |
| 33665945 | 2021 | EMBO Rep | XMU_China | corresponding_or_last | 1 | CLEAN *(p-value/FDR & FPKM triplicate alerts rejected)* |
| 35210361 | 2022 | PNAS | US_China_collab | middle | 7 | CLEAN *(1-dp tenths-digit random coincidence rejected)* |
| **35775739** | **2022** | **Elife** | **XMU_China** | **corresponding_or_last** | **83** | **🔴 PRIORITY INVESTIGATION (L1, NET-NEW)** |
| 36463257 | 2022 | Nat Commun | XMU_China | corresponding_or_last | 2 | CLEAN |
| 38413566 | 2024 | Nat Commun | US_China_collab | middle | 6 | CLEAN *(Localization prob vs PEP alert rejected)* |
| 38824128 | 2024 | Nat Commun | XMU_China | corresponding_or_last | 3 | CLEAN *(p-value vs FDR <1e-9 float tolerance rejected)* |
| 38865262 | 2024 | PNAS | XMU_China | middle | 2 | CLEAN |
| 39366980 | 2024 | Nat Commun | XMU_China | corresponding_or_last | 1 | CLEAN |
| 40050296 | 2025 | Nat Commun | XMU_China | corresponding_or_last | 1 | CLEAN |
| **41093827** | **2025** | **Nat Commun** | **XMU_China** | **corresponding_or_last** | **1 (33 sheets)** | **🔴 SEED REPRODUCED (L1)** |

---

## 4. Hygiene & Security Check
- Raw emails scrubbed: verified `0` raw email matches in all deliverables.
- Internal paths scrubbed: verified `0` internal absolute home-path leaks in all deliverables.
- Bulky temporary downloads (`oa_excel_s3/`, `oa_excel_downloads/`) deleted from R2 after audit verification.
