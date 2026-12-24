# Rank 79 Career & Source Data Excel Audit: Chengjiang Gao (高成江)

- **Affiliation**: School of Basic Medical Sciences, Shandong University (山东大学基础医学院)
- **ORCID**: `0000-0002-9365-4497` | **OpenAlex**: `A5042563957`
- **Modality**: Career Disambiguation + Official Notices + Legal OA Source Data Excel OOXML Forensics
- **All emails redacted (`[REDACTED_EMAIL]`), zero remote server paths.**

## 1. Career Disambiguation Summary
- **Total disambiguated works**: **173** (2001–2026; 66 non-matching homonyms excluded)
  - Research articles: **158** | Reviews: **8** | Official notices: **5** | Preprints: **2**
  - Open Access works: **93** | PMCID-indexed works: **90**
- **Role breakdown** (post-PubMed verification on noticed papers):
  - `last_corresponding` / `last_co_corresponding`: **63** (45 + 18)
  - `co_corresponding` / `co_corresponding_inferred` / `trailing`: **38** (11 + 26 + 1)
  - `first`: **9** | `middle`: **55** | `unknown` / `not_matched`: **8**

## 2. Official Journal Notices (Full Career: Crossref + PubMed)

### Retractions (**3 total**: 1 `last_corresponding`, 2 `middle`)
| Year | Journal | Original DOI (PMID) | Verified Position | Notice DOI / PMID |
|---:|---|---|---|---|
| 2010 | *J Biol Chem* | `10.1074/jbc.m110.110312` (20427276) | **6/6 (`last_corresponding`, SDU)** | Retracted 2015-05-22 (`10.1074/jbc.a110.110312`, PMID 26002950) |
| 2006 | *Biochem J* | `10.1042/bj20051730` (16351573) | 2/5 (`middle`, Duke/postdoc) | Retracted 2014-07-15 (`10.1042/bj4610347`, PMID 24966053) |
| 2004 | *Biochem J* | `10.1042/bj20031235` (14599292) | 3/4 (`middle`, Duke/postdoc) | Retracted 2026-12-02 (`10.1042/BJ20031235_RET`, PMID 43046698) |

### Author Corrections / Errata (**6 total**, plus 2 PLOS `new_version` notes)
| Year | Journal | Original DOI (PMID) | Verified Position | Notice DOI / Date |
|---:|---|---|---|---|
| 2025 | *J Clin Invest* | `10.1172/jci186509` (40526435) | 16/18 (`trailing-3`) | `10.1172/jci211585` (2026-09-15) |
| 2025 | *Nat Commun* | `10.1038/s41467-025-60031-w` (40595467) | 7/11 (`middle`) | `10.1038/s41467-026-79195-0` (2026-12-08) |
| 2022 | *Nat Commun* | `10.1038/s41467-022-32628-y` (36028484) | 8/8 (`last_co_corresponding`) | `10.1038/s41467-023-44545-9` (2024-01-04) |
| 2021 | *J Immunol* | `10.4049/jimmunol.2001253` (33789983) | 13/13 (`last_corresponding`) | `10.4049/jimmunol.2101063` (2022-02) |
| 2012 | *J Biol Chem* | `10.1074/jbc.m112.341198` (22474288) | 4/4 (`last_corresponding`) | *JBC* 289(43):30189 (2014-10-24) |
| 2004 | *J Biol Chem* | `10.1074/jbc.m313385200` (14722087) | 1/6 (`first`) | `10.1074/jbc.a117.313385` (2017-02-24) |

## 3. Legal OA Source Data Excel OOXML Forensics
- **Clean Denominators**:
  - Candidate OA / PMC / major-publisher articles checked: **94**
  - Papers with legally accessible Excel workbooks harvested: **15** (**65 `.xlsx` workbooks**, `0` legacy `.xls`)
  - **CLEAN after 0% FP raw-evidence gate**: **11 / 15** (`73.3% CLEAN`)
  - **Verified `L1` Priority Anomalies**: **4 / 15** (**3 seeds reproduced verbatim** + **1 new non-seed `middle`-author hit**)
    - `last/co-corresponding`: **3** (`10.1038/s41467-021-23219-4`, `10.1038/s41467-025-57404-6`, `10.1371/journal.ppat.1011902`)
    - `middle` co-author: **1** (`10.1038/s41467-024-49549-7`, Xiaopeng Qi lab workbook)

### Verified `L1` Excel Anomalies
1. **`10.1038/s41467-021-23219-4`** (*Nat Commun* 2021, `last_corresponding`, seed) — `MOESM3_ESM.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`): Exact zero-formula symmetric midpoints `r_c = (r_a + r_b)/2` to 7–8 sig figs in `Fig 2` (`r92c3`, `r92c6`, `r93c3`, `r93c6`, `r95c3`), `Fig 7` (`r9c3`, `r9c6`), and `Fig s2` (`r25c3`, `r26c3`, `r26c6`, `r27c3`).
2. **`10.1038/s41467-025-57404-6`** (*Nat Commun* 2025, `co_corresponding`, seed) — `Data points for dot plots-0719.xlsx` (`workbook_total_formulas = 37`, `FigS4 target_range_formulas = 0`): Exact zero-formula midpoint synthesis `rep.6 = (rep.4 + rep.5)/2` (`diff <= 2.2e-16`) on **23 rows of `FigS4`** (e.g., `r5: 1.015353, 0.856325, 0.935839`; `r10 ABCG1: 2.983966, 2.219494, 2.601730`) plus **3 rows of `Fig3`** (`r84–r86`).
3. **`10.1371/journal.ppat.1011902`** (*PLoS Pathogens* 2024, `last_co_corresponding`, seed) — `ppat.1011902.s001.xlsx` (`workbook_total_formulas = 401`, `target_range_formulas = 0`): In `Figure 5F`, row 40 (`3.5, 2.1, 5.1, 5.1, 1.1, 9.4`) equals row 4/16/28 (`13.5, 12.1, 15.1, 15.1, 11.1, 19.4`) shifted by exact **`-10.0`** across all **6/6** replicates.
4. **`10.1038/s41467-024-49549-7`** (*Nat Commun* 2024, **`middle` author**, NEW non-seed) — `MOESM9_ESM.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`): In `Figure 3` (`Figure 3b` mouse body-weight % curves), columns `AL` and `AM` are bit-identical across **15/15 consecutive rows (`r3–r17`)**, then `r18 = 100.4673` is absent in `AM`, causing **`AM[18..26] === AL[19..27]` (9/9 shifted match; 24/24 values copied)**. File `lastModifiedBy = xqi` (Xiaopeng Qi). Attributed strictly as `middle` co-author.

### Rejected Benign False Positives (0% FP Gate)
- `10.1038/s41423-026-01512-w` (`MOESM4`): 6/128 Seurat `pct.1 vs pct.2` coincidental `-0.011` diffs.
- `10.1038/s41421-025-00840-x` (`MOESM4`): Benign reference URL comment (`M5`).
- `10.1038/s41423-021-00729-1` (`MOESM6`): Duplicate FPKM export column for same sample.
- `10.1038/s41467-024-49549-7` (`MOESM6`, `MOESM9 Fig 1`, `MOESM9 Supp Fig 7`): Seurat `pct.1/pct.2`, shared TCGA Normal `NCF1` cohort (`Tumor` differs), and quantized `0.1 g / 21.0 g` body-weight % step (`-3/210 = -1.428571`).
