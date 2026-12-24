# Modality 1 Audit Report — Rank 91: Xianjun Chen (陈显军)

- **Affiliation**: School of Pharmacy / State Key Laboratory of Bioreactor Engineering, East China University of Science and Technology (ECUST / 华东理工大学)
- **Identifiers**: ORCID `0000-0002-8475-332X` | OpenAlex `A5089562099`
- **Audit Scope**: Full-career disambiguation, Crossref/PubMed official notices, and legal OA Source Data Excel raw OOXML forensics (0% FP policy).
- **Shared-Lab Attribution Guardrail**: All papers and findings are explicitly tagged by overlap with **R32 Linyong Zhu (`朱麟勇`)** and **R86 Yi Yang (`杨弋`)**, and separated by verified author role.

## 1. Clean Career Denominators & Homonym Purge

| Metric | Count |
|---|---|
| Raw merged unique records (ORCID + Crossref + EuropePMC + PubMed) | 694 |
| Non-ECUST homonyms purged | 621 |
| XML Reference-DOI bleed / twin-DOI / blank-DOI duplicates dropped | 10 |
| **Clean deduplicated career total** | **63** |
| Clean unique non-notice papers | **60** |
| Standalone published notice DOIs | **3** |

> **Note on OpenAlex**: `A5089562099` returned 0 works via the OpenAlex API during this run; the full career was reconstructed from ORCID Public API (`21` groups), Crossref ORCID (`25` items), EuropePMC (`580` raw), and PubMed E-utilities XML (`482` raw).

### Shared-Lab Overlap (60 Unique Non-Notice Papers)
| Lab Overlap Tag | Papers | Share |
|---|---|---|
| `R86_only` | 35 | 58.3% |
| `R32+R86` | 23 | 38.3% |
| `independent_or_other` | 2 | 3.3% |

### Author Role Breakdown (60 Unique Non-Notice Papers)
| Verified Role | Papers | Share |
|---|---|---|
| `middle_author` | 35 | 58.3% |
| `co_corresponding` | 15 | 25.0% |
| `first_author` | 5 | 8.3% |
| `last_author_unconfirmed_corr` | 3 | 5.0% |
| `unknown` | 1 | 1.7% |
| `last_corresponding` | 1 | 1.7% |

## 2. Full-Career Official Notices (Crossref + PubMed)
- **Retractions**: `0`
- **Expressions of Concern (EOC)**: `0`
- **Author Corrections / Errata**: `4` distinct papers (`3` also appear as standalone notice DOIs in the career ledger):
  1. `10.1038/nmeth.4306` (*Nature Methods* 2017, `R32+R86`, `middle_author`) → Erratum `10.1038/nmeth0917-928b` (2017-09-01)
  2. `10.1016/j.devcel.2020.02.017` (*Developmental Cell* 2020, `R32+R86`, `middle_author`) → Erratum `10.1016/j.devcel.2026.09.013` (2026-10-10 / 2026-11-11)
  3. `10.1038/s41589-024-01629-x` (*Nature Chemical Biology* 2024, `R32+R86`, `co_corresponding`) → Author Correction `10.1038/s41589-025-01892-6` (2025-03-28)
  4. `10.1016/j.cmet.2024.09.011` (*Cell Metabolism* 2025, `R86_only`, `middle_author`) → Erratum `10.1016/j.cmet.2025.10.023` (2025-11-05 / 2025-12-02)

## 3. Legal OA Source Data Excel OOXML Forensics

- **Clean papers with harvested OA Excel workbooks**: `11` (`10` validly parsed as `.xlsx`; `1` Springer CDN soft-HTML redirect for Seed 1 `MOESM4`).
- **Total Excel workbooks harvested**: `72` (`70` validly parsed; `2` identical 1817-byte HTML responses saved for Seed 1).
- **Brand-New Unseen L1 Discoveries**: **`0`**
- **Master-Ledger L1 Independently Re-Verified & Backfilled**: **`1`** (`10.1038/s41592-023-01997-7`, *Nature Methods* 2023, PMID `37723244`, `R32+R86`, `co_corresponding` — existing `ADV-17` `PRIORITY_INVESTIGATION` row in `live_unique_l1_papers_master.csv` line 1215, previously blank `evidence_brief`)
- **Seed Re-confirmed & Expanded**: **`1`** (`10.1038/s41592-026-03061-6`, *Nature Methods* 2026, `R32+R86`, `co_corresponding`).
- **Seed Unreproduced on R2 (CDN HTML)**: **`1`** (`10.1038/s41467-023-37830-0`, *Nature Communications* 2023, `R86_only`, `co_corresponding`).
- **Clean / Benign FP Ruled Out**: **`8`** of `10` validly parsed papers (`80.0%` clean).

### Per-Paper Excel Verdicts
| DOI | Year | Journal | Lab Tag | Role | WBs | `wb <f>` | Verdict |
|---|---|---|---|---|---:|---:|---|
| `10.1038/s41467-021-20913-1` | 2021 | Nature communications | `R32+R86` | `middle_author` | 1/1 | 1 | **CLEAN** |
| `10.1038/s41589-021-00884-6` | 2021 | Nature chemical biology | `R32+R86` | `middle_author` | 4/4 | 1954 | **CLEAN_FP_RULED_OUT** |
| `10.1038/s41587-021-01112-1` | 2022 | Nature biotechnology | `R32+R86` | `co_corresponding` | 1/1 | 0 | **CLEAN** |
| `10.1038/s41467-023-37830-0` | 2023 | Nature communications | `R86_only` | `co_corresponding` | 0/2 | 0 | **SEED_UNREPRODUCED_CDN_HTML** |
| `10.1038/s41592-023-01997-7` | 2023 | Nature methods | `R32+R86` | `co_corresponding` | 12/12 | 0 | **MASTER_LEDGER_L1_REVERIFIED** |
| `10.1038/s41589-024-01629-x` | 2024 | Nature chemical biology | `R32+R86` | `co_corresponding` | 13/13 | 113 | **CLEAN_FP_RULED_OUT** |
| `10.1038/s41589-024-01633-1` | 2024 | Nature chemical biology | `R32+R86` | `middle_author` | 0/20 | 0 | **CLEAN** |
| `10.1038/s41596-023-00920-w` | 2024 | Nature protocols | `R86_only` | `last_corresponding` | 2/2 | 0 | **CLEAN** |
| `10.1038/s41467-025-58204-8` | 2025 | Nature communications | `R32+R86` | `middle_author` | 0/2 | 0 | **CLEAN** |
| `10.1038/s41592-026-03061-6` | 2026 | Nature methods | `R32+R86` | `co_corresponding` | 14/14 | 0 | **SEED_CONFIRMED_L1** |
| `10.1038/s41596-026-01343-z` | 2026 | Nature protocols | `R32+R86` | `co_corresponding` | 1/1 | 7 | **CLEAN_FP_RULED_OUT** |

### Detailed Verified L1 Evidence

#### A. MASTER-LEDGER L1 RE-VERIFIED (`ADV-17` `PRIORITY_INVESTIGATION`, blank `evidence_brief` backfilled) — `10.1038/s41592-023-01997-7` (*Nature Methods*, 2023 | `R32+R86` | `co_corresponding`)
- **Workbook**: `41592_2023_1997_MOESM7_ESM.xlsx` (`wb_formulas=0`, `comments=0`, `hidden_sheets=0`, `lastModifiedBy: 谢鑫`, modified `2023-07-12`).
- **Sheet**: `Figure 1g` (`Fluor. intensities (a.u.)`, `NBSI` → `Clivia`, `No.1–No.100`).
- **Finding**: **`48/48` consecutive 7-decimal-place raw fluorescence values** in `C4:C51` (`No.1–No.48`) are 100% identical to `C55:C102` (`No.52–No.99`), e.g.:
  - `No.1` / `No.52`: `2013.795699` | `No.2` / `No.53`: `2169.310976` | `No.3` / `No.54`: `1646.063415` | `No.48` / `No.99`: `1637.766169`
  - Additionally, `No.51` (`R54`: `1315.040404`) matches `No.100` (`R103`: `1315.0404040404`) (**49 total duplicated values**).
- **Why 0% FP**: Zero formulas (`wb_formulas=0`), and the adjacent `Mock` column (`D`) and `Chili`/`Mock` columns (`E–F`) are **completely different** between `No.1–48` and `No.52–99` (e.g., `No.1` Mock `56.28244275` vs `No.52` Mock `60.31677019`), ruling out accidental row/block duplication of the entire table.
- **Live Crossref Notice Check**: `updated-by` count = `0` (CLEAN).

#### B. SEED 2 RE-CONFIRMED & EXPANDED — `10.1038/s41592-026-03061-6` (*Nature Methods*, 2026 | `R32+R86` | `co_corresponding`)
- **Workbooks**: `MOESM6`, `MOESM8`, `MOESM10` (`wb_formulas=0` across all; `lastModifiedBy: zhengda chen`; `MOESM4` `lastModifiedBy: Xianjun Chen`).
- **Exact Block Copies (non-formula)**:
  1. `MOESM6` `Figure 2f` (`mCardinal`, col `E`): **`16/16`** consecutive 6-dp noisy values duplicated back-to-back (`E863:E878 == E879:E894`).
  2. `MOESM6` `Figure 2g` (`frFAST` Biological replicate #1, col `F`): **`10/10`** consecutive 6-dp noisy values duplicated back-to-back (`F167:F176 == F177:F186`).
  3. `MOESM8` `Figure 5l` (`Ratio(F685/F620)`, `Cell-1` & `Cell-2`) vs `Figure 5m` (`Ratio(F730/F590)`, `Cell-1` & `Cell-2`): **`26/26`** exact 6-dp values (`13` rows × `2` cells, `Time 1176–1200 s`) copied verbatim across different fluorescence ratio channels (`lR592:604 == mR591:603`).
- **Exact Symmetric Midpoints (`a + c = 2b`, residual `< 1e-6`, `wb_formulas=0`) across labeled "Biological replicate #1, #2, #3"**:
  - `Figure 2g NirFAP680 (C,D,E)`: **600/600** rows
  - `Figure 2g frFAST (F,G,H)`: **0/183** rows
  - `Figure 2g mCardinal (I,J,K)`: **0/600** rows
  - `Figure 2g mKelly1 (L,M,N)`: **600/600** rows
  - `Figure 2h NirFAP680 (C,D,E)`: **600/600** rows
  - `Figure 2h frFAST (F,G,H)`: **0/180** rows
  - `Figure 2h mCardinal (I,J,K)`: **600/600** rows
  - `Figure 2h HaloTag-SiR (L,M,N)`: **600/600** rows
- **Benign Traps Ruled Out (0% FP)**: `MOESM10` `Extended Figure 1k` `k=2.0` is exact unit conversion (`[NirFAP-HBMT] nM / 50 nM × 100% = Molar fraction %`). `MOESM6` `Fig 2g/2h` col `B` is the shared time axis. `MOESM8` `Fig 5a/5c` `LSSmO` is a replotted reference spectrum. `MOESM13` overlaps are Gaussian STED fit curves. `MOESM14/15` are quantized `1/33` photon-count values.

#### C. SEED 1 — `10.1038/s41467-023-37830-0` (*Nature Communications*, 2023 | `R86_only` | `co_corresponding`)
- Springer CDN returned an 1817-byte HTML page to R2 for `41467_2023_37830_MOESM4_ESM.xlsx` (no bypass attempted). Retained as `SEED_UNREPRODUCED_CDN_HTML` referencing master ledger baseline (`48/48` exact 5-dp values across `3` biological replicates × `8` timepoints × Dark/Light).

### Benign False Positives Explicitly Ruled Out
- `10.1038/s41589-021-00884-6`: `HBC concentration (μM)` x-axis (`0.0, 0.005, 0.01, ...`).
- `10.1038/s41589-024-01629-x`: `Distance (μm)` / `Time (s)` x-axes & replotted reference curves (`Okra-ACE`, `100 nM ACE/TBI/BI`).
- `10.1038/s41596-026-01343-z`: `Distance (μm)` x-axis (`0.0, 0.0316, 0.0631, ...`).
