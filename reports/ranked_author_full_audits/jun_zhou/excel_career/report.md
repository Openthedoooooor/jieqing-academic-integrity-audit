# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Jun Zhou (周军)

## 1. Author Disambiguation (Strict 0% Homonym Contamination)
- **Target**: **Jun Zhou (周军)**, dual-appointed at **Nankai University (南开大学)** (College of Life Sciences / Department of Genetics and Cell Biology / State Key Laboratory of Medicinal Chemical Biology / Haihe Laboratory of Cell Ecosystem) and **Shandong Normal University (山东师范大学)** (Center for Cell Structure and Function / Shandong Provincial Key Laboratory of Animal Resistance Biology, College of Life Sciences; `junzhou@sdnu.edu.cn`, `junzhou@nankai.edu.cn`).
- **Critical Identity Correction (Ranking Table Flag)**: Listed as `"Jun Yu Zhou"` in `author_ranking_batches_of_5.csv` solely because OpenAlex `A5060958502` merged homonyms under that erroneous display name. Direct verification via **ORCID API (`0000-0003-3131-7804`)** (`given_names: "Jun"`, `family_name: "Zhou"`) and **PubMed XML for all 5 seed DOIs** confirms his exact name is **Jun Zhou (周军)**.
- **OpenAlex Contamination Flag**: `A5060958502` heavily merges unrelated homonyms (Shanghai Sixth People's Hospital orthopedics, Hubei University of Medicine pharmacy, Pfizer, University of Toronto immunology, Harvard Dataverse/Zenodo software records, etc.) — even erroneously attaching `oa_orcid` to **47+** non-target records. A secondary ORCID (`0000-0001-7858-8260`) also appears on verified dual-affiliated *Nature Communications* (`10.1038/s41467-025-57823-5`). Every candidate was individually verified by strict affiliation + email/co-author/topic matching.
- **Disambiguation Counts**:
  - `raw_candidates`: **336** (OpenAlex `A5060958502` + ORCID query + multi-query PubMed)
  - `homonyms_purged`: **126**
  - `notice_items_purged`: **3** (correction/erratum records separated into `official_notices.csv`)
  - `true_career_corpus_n`: **207** (year span **2006–2027**; **all 5/5 seed DOIs retained**)
  - **Role breakdown**: `middle: 100`, `corresponding_last: 38`, `last: 36`, `corresponding: 33`
  - **Verification basis**: `pubmed_verified_sdnu_nankai_haihe: 97`, `pubmed_orcid_aff: 74`, `pubmed_verified_email: 34`, `oa_verified_sdnu_nankai_haihe: 2`

## 2. Official Notice Census (100% PubMed + Crossref Coverage)
Across **207** disambiguated career papers, **5 papers** carry **5 official publisher/editorial notices** (**0 retractions**, **0 expressions of concern**, **2 author corrections**, **3 errata**):

| Target Paper | Year | Role | Notice Type | Notice Date | Notice DOI | Notice PMID | Source |
|---|---:|---|---|---|---|---|---|
| *Nature Communications* `10.1038/s41467-025-57823-5` | 2025 | middle | **Author Correction** | 2025-12-19 | `10.1038/s41467-025-67758-6` | `41419487` | PubMed + Crossref |
| *Nature Communications* `10.1038/s41467-024-54377-w` | 2024 | corresponding | **Author Correction** | 2025-02-11 | `10.1038/s41467-025-56837-3` | `39934130` | PubMed + Crossref |
| *J. Mol. Cell Biol.* `10.1093/jmcb/mjab081` | 2022 | corresponding_last | **Erratum** | 2022-05-25 | `10.1093/jmcb/mjac030` | `35639540` | PubMed |
| *EMBO Reports* `10.15252/embr.201846735` | 2019 | middle | **Erratum** | 2020-02-07 | `10.15252/embr.202050018` | `32129001` | PubMed + Crossref |
| *Theranostics* `10.7150/thno.9727` | 2014 | last | **Erratum** | 2020-04-12 | `10.7150/thno.45566` | `32373226` | PubMed |

*(Note: `10.1371/journal.pbio.3002940` carries only a benign Crossref `new_version` self-record from 2024-12-12, not a correction or erratum.)*

## 3. Full-Career Legal OA Source Data Excel OOXML Forensics
- **Probed**: **59** legal OA candidate papers (`10.1038/`, `10.1186/`, `10.1007/`, `10.1371/`, `10.7554/`).
- **Scanned on R2**: **19** true disambiguated Jun Zhou papers with **40** legal OA `.xlsx` workbooks (`5` seed L1s + `14` non-seed OA papers). Two non-corpus retry folders downloaded during probing were excluded before final tallying to preserve strict 0% homonym contamination.
- **Methodology**: Raw `xl/worksheets/*.xml` extraction (exact `<v>` floats preserved; workbook-level `wb_<f>` and sheet-level `sheet_<f>` formula counts reported separately). Detectors covered exact column/row duplicates, piecewise `offset_tail_lock`, multiplicative `affine_ratio_synthesis`, cross-sheet `exact_block_copy`, and high-precision non-fraction float clones, with strict benign-explanation filtering (IEEE-754 tails, GraphPad Prism summary tables, ITC `Fit_X`/`NDH_X` axes, proteomics `Fold.Change` columns, and qPCR `0.01`-Ct `1/300` quantization grids).

### Summary Table (All 19 Audited Disambiguated Papers)
| Year | Journal | DOI | Role | WBs | `wb_<f>` | Verdict |
|---:|---|---|---|---:|---:|---|
| 2026 | *Cell Death & Differentiation* | `10.1038/s41418-025-01625-1` | middle | 1 | 0 | **CLEAN** |
| 2026 | *Cell Death & Differentiation* | `10.1038/s41418-026-01693-x` | corresponding_last | 1 | 0 | **CLEAN** (`Fold.Change.Ratio` == `Fold.Change` cols N & P) |
| 2026 | *Cell Death & Differentiation* | `10.1038/s41418-026-01786-7` | corresponding_last | 3 | 0 | **CLEAN** |
| 2026 | *Cell Death & Disease* | `10.1038/s41419-026-09383-9` | middle | 1 | 0 | **CLEAN** |
| 2026 | *Nature Communications* | `10.1038/s41467-026-68492-3` | corresponding | 1 | 0 | **CONFIRMED L1 (Seed #2)** |
| 2026 | *Nature Communications* | `10.1038/s41467-026-76995-2` | corresponding | 1 | 0 | **CONFIRMED L1 (Seed #3)** |
| 2026 | *Nature Communications* | `10.1038/s41467-026-77826-0` | corresponding | 2 | 0 | **CONFIRMED L1 (Seed #4)** |
| 2025 | *Cell Death Discovery* | `10.1038/s41420-025-02684-6` | middle | 1 | 0 | **CLEAN** |
| 2025 | *Nature Communications* | `10.1038/s41467-025-57823-5` | middle | 4 | 0 | **CLEAN** (2025-12 Author Correction) |
| 2025 | *Nature Communications* | `10.1038/s41467-025-60039-2` | corresponding | 2 | 0 | **CLEAN** (dilution-series axis) |
| 2025 | *Nature Communications* | `10.1038/s41467-025-60677-6` | corresponding_last | 1 | 0 | **CONFIRMED L1 (Seed #1)** |
| 2025 | *Nat. Struct. Mol. Biol.* | `10.1038/s41594-025-01537-1` | middle | 1 | 0 | **CLEAN** (ITC `Fit_X`/`NDH_X` axes) |
| 2024 | *Nature Communications* | `10.1038/s41467-024-52621-x` | corresponding | 1 | 0 | **CLEAN** |
| 2024 | *Nature Communications* | `10.1038/s41467-024-54377-w` | corresponding | 3 | 0 | **CLEAN** (2025-02 Author Correction) |
| 2024 | *PLoS Biology* | `10.1371/journal.pbio.3002940` | corresponding_last | 2 | 0 | **CONFIRMED L1 (Seed #5)** |
| 2021 | *Nature Communications* | `10.1038/s41467-021-21506-8` | middle | 4 | 297 | **CLEAN** (discrete pct bins / MS q-values) |
| 2021 | *Nature Communications* | `10.1038/s41467-021-22065-8` | middle | 3 | 194 | **CLEAN** |
| 2020 | *Nature Communications* | `10.1038/s41467-019-14037-w` | corresponding_last | 1 | 20 | **CLEAN** |
| 2018 | *Nature Communications* | `10.1038/s41467-017-02687-7` | corresponding | 7 | 23 | **CLEAN** |

### Verbatim Raw-XML Re-Verification of All 5 Seed L1s
All **5/5** seed L1 workbooks contain **zero Excel formulas (`wb_<f> = 0`, `sheet_<f> = 0`)** and reproduce verbatim from raw `xl/worksheets/*.xml`:
1. **`10.1038/s41467-025-60677-6`** (*Nat Commun* 2025, `corresponding_last`, `41467_2025_60677_MOESM4_ESM.xlsx`):
   - `Fig. 5f!B2:B31` vs row-shifted `Fig. 5f!A3:A32` / `Fig. 5d!A3:A32`: exact piecewise multipliers `1.29×` (×9), `1.45×` (×8 vs `5d!A`, ×7 vs `5f!A`), `1.20×` (×7), `1.50×` (×3 vs `5f!A`). Example: `B15 = 2.96235 = 1.45 × 2.043` (pre-edit `5d!A16 = 2.043`, edited `5f!A16 = 1.543`); `B26 = 0.6144 = 1.20 × 0.512` (pre-edit `5d!A27 = 0.512`, edited `5f!A27 = 0.912`). `Fig. 5f!A2:A31` copies `Fig. 5d!A2:A31` in **25/30 cells (`diff = 0.0`)**.
2. **`10.1038/s41467-026-68492-3`** (*Nat Commun* 2026, `corresponding`, `41467_2026_68492_MOESM4_ESM.xlsx`):
   - `Fig. 5!B62:U62` (`Fig. 5J` Relative ORO intensity, `shAKT1`) vs `Fig. 6!B47:U47` (`Fig. 6O` Relative ORO intensity, `shUFL1#1` — different gene): **34 exact 8-decimal cross-sheet float matches** (`B62=B47=0.98116169499999994`, `D62=D47=0.918367347`, `E62=E47=1.028257457`, `F62=F47=0.10989011`, `G62=G47=0.10204081600000001`, `I62=I47=0.125588697`, `J62=J47=0.13343799100000001`).
3. **`10.1038/s41467-026-76995-2`** (*Nat Commun* 2026, `corresponding`, `41467_2026_76995_MOESM7_ESM.xlsx`):
   - `Fig.S12c!D145:D168` (`F5S`) − `Fig.2k!C127:C150` = **exact `-0.600`** across **24/24** consecutive 3-decimal cells (residual `0.000000`).
   - `Fig.S12c!E57:E100` (`F2S`) − `Fig.S12c!B53:B96` (`KO-GFP`) = **exact `+0.500`** across **44/44** consecutive 3-decimal cells (residual `0.000000`).
4. **`10.1038/s41467-026-77826-0`** (*Nat Commun* 2026, `corresponding`, `41467_2026_77826_MOESM6_ESM.xlsx`):
   - `Fig. 3l!F63:F67` − `Fig. 3l!E3:E7` = **exact `-0.231142`** across **5/5** consecutive 6-decimal cells (residual `0.00000000`). *(Benign control note: `Supplementary Fig. 4d/4e` repeating floats were verified as `0.01`-Ct triplet qPCR quantization on a `1/300` grid.)*
5. **`10.1371/journal.pbio.3002940`** (*PLoS Biology* 2024, `corresponding_last`, `10.1371_journal.pbio.3002940.s011.xlsx`):
   - `Figure 2!J2:J70` − `Figure 2!I2:I70`: piecewise exact offsets (`-0.34` ×13, `+0.10` ×10, `-0.22` ×10, `-0.20` ×9, `+0.15` ×6, `+0.35` ×2).
   - `Figure 2!Q` − `Figure 2!H` (`n = 99`): **98/99** cells = exact `-0.125` (2dp: `-0.13` ×42, `-0.12` ×41) or integer-shifted `-(k + 0.125)` (`-2.13/-2.12` ×10, `-3.13/-3.12` ×3, `-1.13` ×1, `-6.12` ×1).

## 4. Prevalence & Clean Control Denominators
- **Overall scanned OA `.xlsx` corpus**: **5/19 (26.3%)** confirmed L1 (all 5 previously known seeds; **0 new** non-seed Excel L1s detected); **14/19 (73.7%)** **CLEAN** controls.
- **Corresponding-author scanned OA `.xlsx` papers**: **5/12 (41.7%)** confirmed L1 (**all 5** are corresponding or corresponding-last papers, clustered in **2024–2026** *Nature Communications* and *PLoS Biology*!).
- **Middle-author scanned OA `.xlsx` papers**: **0/7 (0.0%)** L1.
