# Rank 120 — Modality 1 Career & Source Data Excel Forensic Audit: Qinghua Zhou (`周庆华`, Jinan University)

> **Calibrated Forensic Scope**: Without raw instrument files, lab notebooks, and author replies, findings below represent reproducible quantitative anomalies and investigation priority tiers based strictly on legally accessible OA artifacts.

## 1. Identity Disambiguation & Homonym Firewall
- **Official Name**: **Qinghua Zhou** (**周庆华**) — *distinct from Sichuan University / West China Hospital homonym `周清华`.*
- **ORCID**: `0000-0003-0468-9266` | **OpenAlex**: `A5047351745`
- **Verified Career Timeline** (ORCID Public API + Institutional Profile):
  - **2015-07 – present**: Jinan University (`生物医学转化研究院` / College of Life Science and Technology), Professor / Dean
  - **2013-07 – 2015-07**: Yale University, Postdoctoral Fellow
  - **2006-08 – 2012-12**: University of Colorado Boulder (MCDB), Ph.D.
  - **2003-09 – 2006-07**: Tsinghua University, M.S.
  - **1999-09 – 2003-07**: Nankai University, B.S.
- **Disambiguation Totals**: `383` candidate PubMed records EFetched → **`64` verified records** (**`61` unique articles + `3` Published Erratum notices**), **`319` homonyms purged**, `0` ambiguous.
- **Year Span**: `2010–2026` | **With PMCID**: `46`
- **Era Split**: {"Jinan_University_2015_present": 61, "CU_Boulder_2006_2012": 3}
- **Authorship Role Split** (all 64 records): {"middle": 39, "corresponding_last": 22, "first": 3}

## 2. Official Notices (Live PubMed XML & Crossref)
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Published Errata**: **`3`** (`1` `corresponding_last`, `2` `middle`):
  1. `10.1038/s41467-023-41757-x` (*Nat Commun* 2023, PMID `37794041`, `PMC10550995`, **`corresponding_last` `14/14`**) ↔ Erratum `10.1038/s41467-024-51312-x` (`PMC11339256`, 2024): omitted in original Fig. 1 / Results / Methods that liver tissue in panels a–f came from mice starved for 24 h.
  2. `10.1038/s41556-025-01829-0` (*Nat Cell Biol* 2026, PMID `41398051`, **`middle`**) ↔ Erratum `10.1038/s41556-026-02017-4` (2026).
  3. `10.1093/nar/gkab174` (*Nucleic Acids Res* 2021, PMID `33751124`, `PMC8053112`, **`middle`**) ↔ Erratum `10.1093/nar/gkab365` (`PMC8191760`, 2021): co-author affiliation correction (`1,4,9 -> 1,6,9`).

## 3. Source Data Excel OOXML Forensic Results (`9` papers / `28` valid workbooks scanned)
- **Clean Denominator**: **`5 / 9` (`55.6%`) CLEAN** after zero-FP verification (`PMC11926267`, `PMC6902283`, `PMC6548944` [FP Trap #3], `PMC9393010` [TCGA matrix FP], `PMC10545829` [edgeR piRNA sci-notation FP]).
- **Flagged (`L1`)**: **`4 / 9` (`44.4%`) — ALL `4` are `corresponding_last`!** (`2` Seed reproductions + `2` Net-new hits).

### Seed 2 — `10.1038/s41467-026-68813-6` (`PMC12957315`, *Nat Commun* 2026, `corresponding_last` `13/13`) — 🔴 Priority Investigation (`L1`)
- Workbook: `Source data file.xlsx` (`17` sheets, `workbook_total_formulas = 280`).
- **Live OOXML Fabrication Formulas `<f>=AH+6</f>` + `103` Exact `+6.000`-Shifted Rows**:
  - **`Fig. 4` (`Fig. 4g`: `ges-1p::mitoGFP hermaphrodites`, `EV N2` vs `EV alkb-1D247A`)**: **`51` rows** satisfy `AI - AH == +6.000` exactly (`sheet_total_formulas = 53`), including **live unremoved formula `AI81 = AH81+6`** (`11.516 → 17.516`).
  - **`Fig. 5` (`Figure 5f`: `ges-1p::mitoGFP hermaphrodites`, `WT` vs `alkb-1D247A`, `skn-1 RNAi -`, `atfs-1 RNAi -`)**: **`52` rows** satisfy `AI - AH == +6.000` exactly (`sheet_total_formulas = 113`), including **3 live unremoved formulas: `AI76 = AH76+6`, `AI77 = AH77+6`, `AI116 = AH116+6`**.
  - **Cross-sheet overlap**: `Fig. 4!AH81:AI85` (`11.516..11.531` / `17.516..17.531`) is bit-identical to `Fig. 5!AH116:AI120`.
  - *Benign FP rejected*: `Fig. S2` `Distance_(inches)` (`Col A` vs `Col F`) is an ImageJ plot-profile x-axis.

### Seed 1 — `10.1038/s41467-022-28469-4` (`PMC8828817`, *Nat Commun* 2022, `corresponding_last` `12/12`) — 🔴 Priority Investigation (`L1`)
- Workbook: `source data-V2.xlsx` (`43` sheets, `workbook_total_formulas = 0`, `target_range_formulas = 0`).
- **Systematic Zero-Formula Cross-Experiment Cloning, Fixed-Offset Shifts, & Exact `25/24` Scaling**:
  - **`Fig 1d`**: `EXP.1 P0 treatment` (`Col B`) vs `EXP.3 P0 treatment` (`Col S`): **`12/14` (`85.7%`) high-precision 5-decimal rows shifted by exact `-5.000000`** (`475.61711 → 470.61711`, `351.60020 → 346.60020`, `436.61664 → 431.61664`, `373.69508 → 368.69508`).
  - **`Fig 1d`**: **`13` exact 5-decimal floats from `EXP.1 F2 treatment` (`Col F`) cloned verbatim into `EXP.3 P0 control` (`Col T`)** (`147.0614`, `117.24906`, `197.51117`, `182.60115`, `151.42430`, ...).
  - **`Fig 1d` / `Fig 1f` / `Fig 1i`**: exact `+1.0` / `-1.0` / `-2.0` shifts preserving `5–6` decimal places.
  - **`Fig 3b`**: `Col F` (`EXP.1 F1 treatment`) vs `Col H` (`EXP.1 F2 treatment`): **`32` rows satisfy `F - H == +0.380000` exactly** (`148.16 → 147.78`, `127.31 → 126.93`, `145.32 → 144.94`, ...).
  - **`Fig 3c`**: `EXP.1 P0 Control/treatment` (`Cols C, D`) verbatim cloned into `EXP.3 P0 Control/treatment` (`Cols S, T`).
  - **`Fig S9`**: `Col C` (`Treatment`) vs `Col F` (`Treatment`), `n = 30`, **exact constant ratio `F / C = 1.041666666667` (`= 25/24` to 12 decimal places, `min == max`, `r = 0.9999999999999998`, `max_residual = 1.7e-13`)**.

### Net-New Hit 1 — `10.1038/s42003-023-04957-1` (`PMC10241914`, *Commun Biol* 2023, `corresponding_last` `10/10`) — 🔴 Priority Investigation (`L1`)
- Workbook: `42003_2023_4957_MOESM4_ESM.xlsx` (`34` sheets, `workbook_total_formulas = 0`, `target_range_formulas = 0`).
- **Cross-Protein Cloning in `Fig5F` (`Western blots quantification`)**: `HIF1α` (Row 9) and `PKM2` (Row 10) share **`4` bit-identical 6-decimal-place floats** (`F=0.901586`, `G=1.098414`, `J=0.504362`, `K=0.318286`), while adjacent replicates differ (`H: 1.0038279 vs 1.003886`, `I: 1.032814 vs 1.097329`, `L: 0.493028 vs 0.503927`, `M: 0.502937 vs 0.4392019`).
- *Benign FP rejected*: `pLKO.1` `F + G = 2.000000` symmetry across all 6 rows is consistent with normalization to a 2-replicate control mean.

### Net-New Hit 2 — `10.1038/s41467-020-20780-2` (`PMC7817833`, *Nat Commun* 2021, `corresponding_last` `11/11`) — 🟠 Qualified (`L1`, Pending Legend Check)
- Workbook: `41467_2020_20780_MOESM4_ESM.xlsx` (`sheet 'Graphs-Main data'`, `sheet_total_formulas = 0`, `target_range_formulas = 0`).
- **`191` Bit-Identical High-Precision Floats Cloned Across `Fig.6B` vs `Fig.6C`**: `Cols B–E` (`WT CT`, `ENDOG OE CT`, `WT Eto`, `ENDOG OE Eto`) match `Cols G–J` row-for-row across rows `300–347` (`48 + 48 + 48 + 47 = 191` exact 5–6-decimal floats, e.g., `0.471819`, `4.4799`, `6.05015`, `14.2847`, `8.65231`, `48.3069`).
- Pending visual check of published `Fig. 6B` vs `Fig. 6C` legends to confirm distinct biological readouts vs declared re-plotting.

## 4. Transparent Access / Download Gaps
- `static-content.springer.com` returned HTTP `503` on `4` MOESM files; **AWS S3 `pmc-oa-opendata.s3.amazonaws.com` recovered most files at HTTP `200`**.
- `2` large S3 files timed out before completion and remain unscanned:
  - `PMC10550995` (`10.1038/s41467-023-41757-x`): `41467_2023_41757_MOESM4_ESM.xlsx` (`29.4 MB`)
  - `PMC11926267` (`10.1038/s41467-025-57992-3`): `41467_2025_57992_MOESM6_ESM.zip` (`5.1 MB`)

## 5. Privacy & Hygiene
- `docProps/core.xml` checked internally; **zero non-author third-party creator/modifier usernames** emitted.
- Zero server home-directory paths and zero raw email addresses included in deliverables.
- Bulky temporary workbooks and `.zip` archives deleted from R2 after verification.
