# Full-Career Integrity & Source Data Excel OOXML Audit — Guangxun Meng (R42)

- **Author**: Guangxun Meng (`ORCID: 0000-0003-4634-4661`, `OpenAlex: A5019495448`)
- **Affiliation**: Shanghai Institute of Immunity and Infection (formerly Institut Pasteur of Shanghai), Chinese Academy of Sciences
- **Seeds Retained**: **3 / 3** (`10.1038/s41467-023-36323-4`, `10.1155/2017/9692546`, `10.1371/journal.ppat.1011789`)

## 1. Identity Disambiguation
- **Total unique candidates** (ORCID + OpenAlex + PubMed + EuropePMC): **120**
- **Retained career papers**: **106** (`middle`: 46, `corresponding_last`: 34, `co_corresponding`: 11, `last_author`: 8, `first`: 7)
- **Purged homonyms / unlinked preprints**: **14**
  - 8 PubMed non-Guangxun `G Meng` homonyms (`Guoyu Meng`, `Guoliang Meng` ×5, `Gang Meng`, `Guangran Meng`)
  - 2 OpenAlex unrelated-field homonyms (`10.3724/issn1000-3207-2001-2-191-e`, `10.2210/pdb2q74/pdb`)
  - 4 unlinked preprints without author affiliation strings (`10.1101/649632`, `10.1101/2022.06.05.494898`, `10.21203/rs.3.rs-793134/v1`, `10.1101/2024.05.16.594569`)

## 2. Official Notices Sweep (PubMed + OpenAlex + Crossref)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrections / Errata**: **7** corrected papers (`27` raw cross-linked notice rows across PubMed/Crossref):
  1. `10.1038/ni.1663` (Erratum, *Nat Immunol* 2009)
  2. `10.4049/jimmunol.1401989` (Correction `10.4049/jimmunol.1901500`)
  3. `10.4049/jimmunol.1701177` (Correction `10.4049/jimmunol.1901370`)
  4. `10.4049/jimmunol.1901468` (Correction `10.4049/jimmunol.2100753`)
  5. `10.1371/journal.ppat.1011789` (Correction `10.1371/journal.ppat.1013394`, 2025)
  6. `10.1038/s41590-024-02074-7` (Author Correction `10.1038/s41590-026-02662-9`, 2026)
  7. `10.1016/j.cellin.2026.100310` (Erratum `10.1016/j.cellin.2026.100329`, 2026)

## 3. Legal OA Source Data Excel Forensic Audit (100% Clean Denominators)
- **Papers with valid downloaded Source Data Excel**: **7** (`44` unique files: `37` `.xlsx` raw OOXML + `7` legacy `.xls` via `xlrd`; `242` sheets; `85` `<f>` formulas; `51963` numeric cells)
  - Note: `10.7554/elife.98593` PMC HTML download links returned HTML redirect pages (`unavailable_redirect`) and is excluded from audited denominators.
- **Confirmed Hard L1**: **2 / 7** (`1` seed + **1 BRAND-NEW non-seed discovery**)
- **Audited Clean**: **5 / 7**
- **Role Split**:
  - `corresponding_last`: **2 / 2 Hard L1 (100.0%)**, 0 clean
  - `middle`: **0 / 5 Hard L1 (0.0%)**, 5 clean

| Year | DOI | Journal | Role | Seed | Unique Files | Sheets | `<f>` | Numeric Cells | Verdict |
|---|---|---|---|---|---:|---:|---:|---:|---|
| 2015 | `10.1038/ni.3155` | Nature Immunology | `middle` | No | 5 `.xls` | 14 | 0 | 1,485 | **CLEAN** |
| 2017 | `10.1038/s41467-017-00279-z` | Nature Communications | `middle` | No | 2 `.xls` | 4 | 0 | 10,893 | **CLEAN** |
| 2023 | `10.1038/s41467-023-36323-4` | Nature Communications | `corresponding_last` | Yes | 2 `.xlsx` | 17 | 32 | 7,256 | **HARD L1 (SEED)** |
| 2023 | `10.1038/s41467-023-43945-1` | Nature Communications | `middle` | No | 1 `.xlsx` | 25 | 53 | 1,057 | **CLEAN** |
| 2023 | `10.1186/s40168-023-01507-z` | Microbiome | `middle` | No | 1 `.xlsx` | 1 | 0 | 5,932 | **CLEAN** |
| 2025 | `10.1038/s41590-024-02074-7` | Nature Immunology | `corresponding_last` | No | 18 `.xlsx` | 69 | 0 | 12,245 | **HARD L1 (NEW)** |
| 2025 | `10.1038/s41590-025-02126-6` | Nature Immunology | `middle` | No | 15 `.xlsx` | 112 | 0 | 13,095 | **CLEAN** |

## 4. Exact Cell-Level Proof of Hard L1 Papers

### A. Seed L1 (Reproduced in Raw OOXML): `10.1038/s41467-023-36323-4` (*Nat Commun* 2023, `corresponding_last`)
- **File**: `41467_2023_36323_MOESM6_ESM.xlsx` :: `Supplementary Fig 3` (`P < 1e-300`)
- **44 / 44 fabricated mouse-day body-weight values** (`11` explicit live `<f>` formulas + `33` shared/pasted values):
  - **Day 9 vs Day 10 (`C116:X116` vs `C117:X117`, all 22/22 mice)**: `Day 9 = Day 10 - 4.2183764` exact. Live `<f>` tags on `C116`, `D116` (`ref="D116:X116" si="0"`), `I116`, `K116`, `S116`, `V116`, `W116` (e.g., `C116: <f>C117-4.2183764</f> <v>72.651188817391329</v>`).
  - **Day 12 vs Day 11 PR8 (`C119:L119` vs `C118:L118`, all 10/10 mice)**: `Day 12 = Day 11 + 3.013243` exact. Live `<f>` tags on `C119`, `D119` (`ref="D119:L119" si="1"`), `I119`, `K119` (e.g., `C119: <f>C118+3.013243</f> <v>86.600199521739142</v>`).
  - **Day 12 vs Day 11 SA+PR8-SA (`M119:X119` vs `M118:X118`, all 12/12 mice)**: `Day 12 = Day 11 + 2.1432562` exact (12 hardcoded pasted values, no `<f>`).
- **Benign FP control**: `Fig.1 AK87:AR94` diffs (`-0.938967`, `-0.843882`) explicitly ruled out as exact integer 0.2 g balance increments normalized to 21.3 g (`2/213`) and 23.7 g (`2/237`).

### B. BRAND-NEW Non-Seed Hard L1: `10.1038/s41590-024-02074-7` (*Nat Immunol* 2025, `corresponding_last`)
- **File**: `41590_2024_2074_MOESM8_ESM.xlsx` :: `Fig. 4e` (`<f>=0`, `P < 1e-60`)
- **Cross-genotype mouse cloning + manual acute-phase editing**: `WT for D69A` mouse **Column `J`** vs `D69A` mouse **Column `V`** across **all 15/15 post-baseline timepoints** (`d0`–`d49`, rows 7–21):
  - **11 / 15 timepoints are exact 6-decimal duplicates**: `d0` (`1.018925`), `d3` (`1.018495`), `d10` (`0.950108`), `d13` (`1.006452`), `d16` (`1.010753`), `d19` (`1.066667`), `d22` (`1.075269`), `d24` (`1.066667`), `d32` (`1.100645`), `d39` (`1.118280`), `d49` (`1.147097`).
  - **4 / 15 acute-phase nadir timepoints are shifted by exact round constants**:
    - `d5` (`R09`): `J9=0.979785`, `V9=0.909785` (diff = **`-0.070000`** exact)
    - `d6` (`R10`): `J10=0.928602`, `V10=0.828602` (diff = **`-0.100000`** exact)
    - `d7` (`R11`): `J11=0.927204`, `V11=0.857204` (diff = **`-0.070000`** exact)
    - `d8` (`R12`): `J12=0.895914`, `V12=0.845914` (diff = **`-0.050000`** exact)
- **Additional L2 corroborating note in same sheet**: `D69A` columns `S`, `T`, `U` share repeated exact 3+ decimal fractional tails with `O`, `P`, `Q` (`O vs S`: 5/15 rows round 3dp diff; `P vs T`: 3/15; `Q vs U`: 2/15).
- **Benign FP controls explicitly ruled out**: `MOESM4` (`normalized_*` vs `ori_*` proteomics), `MOESM17` (`EXtended Data Fig. 8f` quantized `1e-5`/`0.001`/`0.007`), and `MOESM6 :: Figure 3 g` of `10.1038/s41590-025-02126-6` (4 scattered rows out of 110+ with unrelated neighbors).
