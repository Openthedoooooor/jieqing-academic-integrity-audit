**[简体中文](02_target1_nsfc_lifesci_jieqing_strategy.md) | English** · [Main Report](../README.en.md)

# Target 1 Research Brief: NSFC Life Sciences Distinguished Young Scholars (Jieqing / Youth Class A) Discovery & Cohort Construction Strategy

- **Date**: 2026-12-15
- **Live Verification Node**: Remote compute server R2 (`<REMOTE_SRV>`, verified via live probes against NCBI E-utilities / PubMed / PMC OA)

---

## 1. Policy Context and Public-Disclosure Status

1. **Official Renaming (Effective 2025)**:
   - **2024 and earlier**: Formally titled the *National Science Fund for Distinguished Young Scholars* (*Jieqing*). Annual nationwide awards expanded from 200 in earlier years to 300 in 2019, roughly 415 in 2023, and **433** in 2024.
   - **Renamed in 2025**: The National Natural Science Foundation of China (NSFC) renamed the program the ***Young Scientists Fund (Category A)*** (*Qing A*; the former *Youqing* Excellent Young Scholars Fund became *Qing B*). Starting in 2026, Category A also introduced a dedicated sub-track for applicants under age 35 (under age 38 for female applicants).
2. **Sharp Drop in Roster Transparency**:
   - **1994–2019**: Each year, NSFC officially published the complete *Recommended Awardee Roster* (including PI name, host institution, research field, and scientific department). Full copies remain widely archived online and in open-source repositories.
   - **2020–2026**: Starting in late 2020, NSFC **stopped publishing complete annual rosters publicly**. Award data can only be queried selectively through the NSFC ISIS / Knowledge Management Portal (`kd.nsfc.cn`, program category code `429`), or pieced together from institutional announcements, ScienceNet, Qingta, ShanghaiRanking, and community-curated lists (e.g., GitHub repositories such as `OnlyCCFA` and `NSFC_conclusion_downloader`).

---

## 2. Core Methodological Breakthrough: Reverse-Anchoring via NSFC Grant Number Syntax

Every 8-digit NSFC grant approval number follows a strict, fixed positional schema, allowing us to bypass both the missing post-2020 rosters and Chinese name-homonym ambiguity:

```text
[Digit 1: Department] + [Digits 2–3: Award Year] + [Digits 4–5: Program Code] + [Digits 6–8: Serial Number]
```

- **Digit 1 (Scientific Department)**:
  - **`3` = Department of Life Sciences** (plant biology, zoology, microbiology, genetics, cell and developmental biology, biochemistry/molecular biology, neuroscience, biophysics, ecology, agronomy, etc.)
  - **`8` = Department of Health Sciences** (oncology, immunology, basic medicine, pharmacology, clinical research, etc. — heavily overlapping with broad life sciences)
- **Digits 2–3 (Award Year)**: Two-digit year, e.g., `19` (2019), `20` (2020), through `25` (2025 *Qing A* grants confirmed to retain the exact same format).
- **Digits 4–5 (Jieqing / Category A Code)**: **`25`** (`2` = special/talent fund + `5` = Jieqing / *Qing A*).
- **Digits 6–8**: Three-digit sequential serial number (`001`–`099`).
- **Examples**: `32025012` = 2020 Life Sciences *Jieqing* award #12; `32525012` = 2025 Life Sciences *Qing A* (*Jieqing*) award #12.

---

## 3. Verified Retrievable Corpus Scale on R2 (Live API Probe, 2026-12-15)

Direct queries from R2 against the NCBI PubMed `[gr]` (Grant Number) index and PMC Open Access subset yielded the following live counts:

### 1. Department of Life Sciences Jieqing / Qing A (`3YY25*[gr]`, 2015–2025)
| Award Year | Grant Prefix | Directly Indexed PubMed Papers | Example PMIDs |
| :---: | :---: | :---: | :--- |
| 2015 | `31525*` | 84 | `42887015`, `42739310` |
| 2016 | `31625*` | 141 | `43043220`, `40906241` |
| 2017 | `31725*` | 115 | `43132830`, `42779242` |
| 2018 | `31825*` | 90 | `42918863`, `42907436` |
| 2019 | `31925*` | **255** | `43007907`, `43004577` |
| 2020 | `32025*` | **254** | `43161214`, `43125115` |
| 2021 | `32125*` | **216** | `43119983`, `43081706` |
| 2022 | `32225*` | **270** | `43150353`, `43099056` |
| 2023 | `32325*` | **209** | `43149631`, `43094230` |
| 2024 | `32425*` | **177** | `43185913`, `43134151` |
| 2025 (*Qing A*) | `32525*` | **74** | `43125519`, `42989552` |
| **Total (2015–2025)** | **`31525*–32525*`** | **1,885 papers** | **999 directly downloadable as PMC OA full text + supplements** |

### 2. Department of Health Sciences Jieqing / Qing A (`8YY25*[gr]`, 2019–2025 Reference Probe)
- `2019 (81925*)`: 295 papers | `2020 (82025*)`: 285 papers | `2021 (82125*)`: 254 papers | `2022 (82225*)`: 312 papers | `2023 (82325*)`: 211 papers | `2024 (82425*)`: 205 papers | `2025 (82525*)`: 82 papers
- **2019–2025 subtotal alone: 1,644 papers** (capturing a substantial share of oncology, immunology, metabolism, and basic neuroscience studies funded under Health Sciences).

---

## 4. Recommended Two-Step Pipeline for Precision Lab-Level Cohort Building

1. **Step A — Grant-to-PI De-anonymization (Solving Missing 2020–2025 Rosters & Name Homonyms)**:
   - Batch-fetch PubMed / PMC XML metadata for every paper citing a `3YY25xxx` grant (and optionally `8YY25xxx`), extracting corresponding author names, email addresses, ORCIDs, affiliations, and exact full Grant IDs.
   - Aggregate records by unique `Grant ID`; the dominant last/corresponding author identifies the awardee PI. Map each PI to an exact `OpenAlex Author ID` and cross-validate against the 1994–2019 official NSFC rosters and public institutional announcements.
2. **Step B — Full-Career Expansion (Enabling Cross-Year, Cross-Paper, Single-Lab Forensics)**:
   - Using the verified `OpenAlex Author ID + ORCID + corresponding email` tuple, retrieve **all corresponding-author publications from the past 10 years** (not only papers listing the Jieqing grant). Automatically harvest open-access PDFs, official supplementary files (Source Data Excel workbooks, uncropped Western blot membranes, primer tables), and linked GEO/SRA/GSA/PRIDE accession IDs.
   - Route each lab's complete corpus into the **Phase 4 parallel screening pipeline (16–32 concurrent workers)**: local RTX 5060 for cross-year image duplication detection, R2 for Excel offset/vector-graphics/citation/`sourmash` screening, and R1 for BLAST primer verification and `NGSCheckMate` genotyping.

> **API Connectivity Note**: Live tests from R2 show that NCBI E-utilities (`eutils.ncbi.nlm.nih.gov`) and OpenAlex (`api.openalex.org`) are fast and reliable. Crossref requires rate-limiting to avoid HTTP 429 responses. Europe PMC responds slowly from R2, so the production pipeline relies primarily on **NCBI PubMed/PMC + OpenAlex + rate-limited Crossref**.
