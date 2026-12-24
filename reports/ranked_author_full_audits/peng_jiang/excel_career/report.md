# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Peng Jiang (江鹏)

## 1. Author Disambiguation (Strict 0% Homonym Contamination)
- **Target**: Peng Jiang (江鹏), School of Life Sciences / Center for Life Sciences / State Key Laboratory of Molecular Oncology, **Tsinghua University** (formerly UPenn postdoc with Xiaolu Yang & USTC PhD with Mian Wu).
- **ORCID**: `0000-0002-4218-0092` | **OpenAlex Primary ID**: `A5038161005`
- **Important OpenAlex Contamination Flag**: `A5038161005` merges multiple homonyms (Sichuan Univ/West China Hospital, Jiangsu Univ, Guangxi Univ of TCM, Rutgers neuroscience, etc.), while `A5025010135` (NIH/NCI computational biology Peng Jiang, ORCID `0000-0002-7828-5486`) leaks 6 Tsinghua-affiliated records. Every candidate was individually disambiguated by affiliation + co-author graph + topic.
- **Counts**:
  - `raw_candidates`: **278** (merged OpenAlex + multi-query PubMed)
  - `homonyms_and_notices_purged`: **224**
  - `true_career_corpus_n`: **54**
  - **Role breakdown**: {'middle': 23, 'corresponding': 24, 'corresponding_last': 1, 'first': 6}

## 2. Official Notice Census (100% PubMed + Crossref Coverage)
Across **54** disambiguated career papers, **4 papers** carry **6 official publisher/editorial notices** — **all 4 are corresponding-author papers**:

| Target Paper | Year | Role | Notice Type | Notice Date | Notice DOI | Key Scope |
|---|---|---|---|---|---|---|
| *Nature Microbiology* `10.1038/s41564-025-01985-x` | 2025 | corr | **Author Correction** | 2025-11 | `10.1038/s41564-025-02188-0` | ED Fig. 7g actin replaced (duplicate of ED Fig. 6g) |
| *Nature Microbiology* `10.1038/s41564-025-01985-x` | 2025 | corr | **Editorial Expression of Concern** | 2025-12 | `10.1038/s41564-025-02195-1` | Identical values in Fig. 1d/1e source data + ED Fig. 6g/7g actin lanes |
| *Nature Microbiology* `10.1038/s41564-025-01985-x` | 2025 | corr | **Retraction Note** | 2026-04 | `10.1038/s41564-026-02307-5` | **Full retraction**: Fig. 1d/1e source data consistency "too high to originate from different samples" |
| *Cell Metabolism* `10.1016/j.cmet.2023.04.017` | 2023 | corr | **Published Erratum** | 2026-11-03 | `10.1016/j.cmet.2026.10.006` | PubMed-indexed erratum (`pmid=42869011`; no abstract in XML) |
| *PNAS* `10.1073/pnas.2019822118` | 2021 | corr | **Erratum (SI Correction)** | 2026-01-13 | `10.1073/pnas.2536995123` | Correction to Supporting Information (`pmid=41499409`) |
| *Nature* `10.1038/s41586-019-0996-7` | 2019 | corr | **Publisher Correction** | 2019-05-14 | `10.1038/s41586-019-1121-7` | Fig. 1c labels `p53+/+` and `p53-/-` inadvertently swapped |

## 3. Full-Career Legal OA Source Data Excel OOXML Forensics
- **Scanned on R2**: **130 `.xlsx` workbooks** across **12 Springer Nature papers** (strictly legal OA via `static-content.springer.com` / `media.springernature.com`). Note: JCI seed `10.1172/jci171788` (`jci-134-171788-s030.xlsx`) returned a 1,816-byte HTML redirect/stub from PMC to R2 `curl`, so it is faithfully recorded as *not re-fetched in this sweep* while retaining its master-ledger L1 finding.
- **Workbook-level vs Sheet-level `<f>`**: Reported separately per adversarial-review Guardrail #2.

### Summary Table (All 13 Audited Papers)
| Year | Journal | DOI | Role | WBs | `wb_<f>` | Verdict |
|---:|---|---|---|---:|---:|---|
| 2026 | *Nature Metabolism* | `10.1038/s42255-026-01586-w` | corr | 15 | 0 | **CLEAN** (single 2-dec `delta=0.26` coincidence ruled out) |
| 2025 | *Nature Cancer* | `10.1038/s43018-024-00892-0` | corr | 18 | 81 | **NEW — PRIORITY INVESTIGATION** (unretracted!) |
| 2025 | *Nature Microbiology* | `10.1038/s41564-025-01985-x` | corr | 14 | 0 | **RETRACTED (Apr 2026)** — independent OOXML confirms ED Fig. 7d/7e dupes |
| 2024 | *Nature Chemical Biology* | `10.1038/s41589-024-01690-6` | corr | 17 | 0 | **CONFIRMED L1 (Seed #6)** |
| 2024 | *JCI* | `10.1172/jci171788` | corr | 0* | — | **SEED L1** (PMC stub blocked re-fetch; master ledger `p21` vs `PCYT1B`) |
| 2024 | *Nature Communications* | `10.1038/s41467-024-44772-8` | corr | 3 | 4 | **CLEAN** (704 raw hits are proteomics same-accession rows) |
| 2022 | *Nature Chemical Biology* | `10.1038/s41589-022-01052-0` | corr | 14 | 1557 | **CONFIRMED L1 (Seed #3)** (`OGDH` vs `MDH` 15-17 digit Ct clones) |
| 2022 | *Nature Metabolism* | `10.1038/s42255-022-00532-w` | corr | 15 | 855 | **CONFIRMED L1 (Seed #4)** (`Ext Fig. 1i` `ME2` vs `p53` 20/20 clones) |
| 2021 | *Nature Cell Biology* | `10.1038/s41556-020-00615-4` | corr | 17 | 0 | **CLEAN** (87 conc axes + 1 shared `naive` baseline) |
| 2020 | *Nature Communications* | `10.1038/s41467-020-15573-6` | corr | 1 | 2332 | **CONFIRMED L1 (Seed #1)** (shifted raw groups with identical SD) |
| 2020 | *Nature Communications* | `10.1038/s41467-020-15819-3` | middle | 1 | 11212 | **CONFIRMED L1 (Seed #2)** (integer-shifted 16-digit Ct values) |
| 2019 | *Nature* | `10.1038/s41586-019-0996-7` | corr | 13 | 2977 | **QUALIFIED** (2019 Fig. 1c label correction; `3d`/`3e` share `p53+/+ sictrl`) |
| 2018 | *Nature Communications* | `10.1038/s41467-018-07127-8` | corr | 2 | 0 | **CLEAN** (0 raw alerts) |

### Brand-New Unretracted Finding: *Nature Cancer* (2025) `10.1038/s43018-024-00892-0`
- **File**: `43018_2024_892_MOESM13_ESM.xlsx` | **Sheet**: `Fig. E2` | **`sheet_<f> = 0`** (`wb_total_<f> = 81` across 18 workbooks)
- **Exact Anomaly**: Under **`3 DAY` (`ETV7 mRNA level`)**, `Ctrl` (`A11:A13`) and `IFNα` (`B11:B13`) are **3/3 bit-for-bit identical to 16 decimal digits**:
  - `A11 = B11 = 1.1198716040467596`
  - `A12 = B12 = 1.0968249796946257`
  - `A13 = B13 = 0.81413126760570009`
- **Contrast Control**: Immediately above at **`2 DAY`**, `Ctrl` (`A5:A7` = `[1.257013, 1.079228, 0.737135]`) and `IFNα` (`B5:B7` = `[0.650671, 0.611320, 0.707107]`) are completely distinct.
- **Calibrated Interpretation**: Underlying `log2` values (`0.16333, 0.13333, -0.29667`) show 0.03-cycle spacing (not coarse rounding), making an accidental copy-paste of `Ctrl` into `IFNα` during source-data assembly or duplicate entry plausible; **no notice/erratum exists**. Recommended tier: **Priority Investigation**.

## 4. Prevalence & Clean Denominators
- Among **12 Springer Nature papers with legal OA Source Data workbooks scanned directly on R2 (`130` `.xlsx` files)**:
  - **4/12 (33.3%)** are **CLEAN** (*Nat Metab* 2026, *Nat Commun* 2024, *Nat Cell Biol* 2021, *Nat Commun* 2018).
  - **1/12 (8.3%)** is **QUALIFIED** (*Nature* 2019 — shared control labels; existing 2019 Fig. 1c label correction).
  - **1/12 (8.3%)** is **RETRACTED** (*Nat Microbiol* 2025, Apr 2026).
  - **6/12 (50.0%)** are **UNRETRACTED Priority/L1** (5 previously known seeds + **1 new *Nature Cancer* 2025 finding**).
- Note on **Author Attribution**: **5 of the 6** unretracted Priority/L1 papers scanned here (plus JCI 2024 seed and all 4 papers with official notices, including the retracted *Nat Microbiol* 2025 paper) are **corresponding-author** papers from Peng Jiang's lab; `10.1038/s41467-020-15819-3` (*Nat Commun* 2020) is a **middle-author** paper.
