# Methodology Wave M39 — Pure US/EU Chemistry/Materials Mechanistic Replication Report

## Executive Finding
- **Cohort**: `N = 60` **NEW Pure US/EU** 2022–2026 *Nature* Portfolio papers (`302` publicly hosted `static-content.springer.com` Source Data Excel workbooks; **ZERO overlap** with `M36+M37+M38` [`240` unique excluded DOIs]).
- **Purity Filter**: **ZERO** CN/HK/TW/MO co-authors, institutions, or `.cn/.hk/.tw/.mo` emails (verified via both OpenAlex and live `nature.com` HTML).
- **Strict External Quarantine**: ALL 3 verified US/EU L1 hits are written ONLY to `international_control_hits.csv`; `verified_new_hits.csv` is **EMPTY (header-only)**.
- **M39 Result**: **`3 / 60 = 5.00%`** L1 (Wilson 95% CI: `1.71%–13.70%`), **`0` L2**, **`57 / 60 = 95.00%` CLEAN**.
- **Mechanistic Split (M39)**:
  - **`EXACT_1X_COPY_PASTE_CLONE`**: **`3 / 3 (100.0%)`**
  - **`SYNTHETIC_SCALAR_AFFINE_OFFSET_OR_FORMULA`**: **`0 / 60 (0.00%)`**
- **Pooled Pure US/EU Chemistry/Materials (`M36 N=50 + M37 N=40 + M39 N=60 = N=150`, `671` workbooks)**:
  - **Overall L1**: **`6 / 150 = 4.00%`** (Wilson 95% CI: `1.85%–8.45%`)
  - **`EXACT_1X_COPY_PASTE_CLONE`**: **`6 / 6 (100.0%)`**
  - **`SYNTHETIC_SCALAR_AFFINE_OFFSET_OR_FORMULA`**: **`0 / 150 = 0.00%`** (Wilson 95% CI upper bound: **`2.50%`**)
  - vs CN `C238` (*Nat Catal / Nat Chem*, `1/3` exact clone vs `2/3` scalar/offset synthesis): Fisher exact two-sided `p = 0.0833`, one-sided `p = 0.0833` (consistent mechanistic divergence, larger CN sample still warranted for high statistical power).

## Per-Journal Denominators (`M39`, Pure US/EU)

| Journal | Code | Papers (`N`) | Workbooks | Clean | L1 | L1 Rate (95% CI) | `1.0×` Copy-Paste | `k≠1`/Offset/`<f>` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *Nature Energy* | `s41560` | 15 | 75 | 14 | 1 | 6.67% (`1.19%–29.82%`) | 1 | 0 |
| *Nature Materials* | `s41563` | 15 | 87 | 15 | 0 | 0.00% (`0.00%–20.39%`) | 0 | 0 |
| *Nature Synthesis* | `s44160` | 15 | 53 | 14 | 1 | 6.67% (`1.19%–29.82%`) | 1 | 0 |
| *Nature Nanotechnology* | `s41565` | 15 | 87 | 14 | 1 | 6.67% (`1.19%–29.82%`) | 1 | 0 |
| **Total (`M39`)** | — | **60** | **302** | **57** | **3** | **5.00% (`1.71%–13.70%`)** | **3** | **0** |

## Quarantined Pure US/EU L1 Findings (All `EXACT_1X_COPY_PASTE_CLONE`)

1. **`10.1038/s44160-021-00003-2`** (*Nature Synthesis*, 2022, DE/GB/PT — University of Cambridge & TU Munich)
   - `44160_2021_3_MOESM3_ESM.xlsx :: 'Sheet1'!B ('Fig. 3a | DPP-CA')` vs `'Sheet1'!G ('Fig. 3b | mTiO2|STEMPO/DPP-CA')`
   - `43,200 / 43,200` bit-for-bit identical floats (`max|Δ| = 0.000e+00`, `1,869` unique values), `workbook_total_formulas = 0`, `target_range_formulas = 0`.
   - Investigation tier: **🔴 Priority Investigation** (`evidence/s44160-021-00003-2_fig3ab_exact_clone.jpg`).
2. **`10.1038/s41560-022-01177-5`** (*Nature Energy*, 2022, US — Caltech & UCLA)
   - `41560_2022_1177_MOESM2_ESM.xlsx :: 'SFig10'!P ('EtOH, N2, 2')` vs `'SFig10'!Q ('EtOH, N2, 3')`
   - `51 / 51` bit-for-bit identical 15-digit floats (`max|Δ| = 0.000e+00`, `50` unique values), `workbook_total_formulas = 0`, `target_range_formulas = 0`.
   - Investigation tier: **🔴 Priority Investigation** (`evidence/s41560-022-01177-5_sfig10_exact_clone.jpg`).
3. **`10.1038/s41565-021-01052-6`** (*Nature Nanotechnology*, 2022, US — University of Washington)
   - `41565_2021_1052_MOESM1_ESM.xlsx :: 'Fig1d'!G ('Vpiezo_m10V')` vs `'Fig1d'!H ('Vpiezo_m8V')`
   - `19 / 19` bit-for-bit identical 16-digit normalized Raman spectrum floats (`max|Δ| = 0.000e+00`, `18` unique values), `workbook_total_formulas = 0`, `target_range_formulas = 0`.
   - Investigation tier: **🟠 Qualified — Alternative Explanations Possible** (`evidence/s41565-021-01052-6_fig1d_exact_clone.jpg`).

## Key Conservative Exclusions (0% FP Guardrail)
- **`10.1038/s41560-023-01232-9`** (*Nature Energy*, 2023): Urban energy demand modeling paper using city-specific constant downscaling ratios (`0.52078` Belgrade, `0.62` Madrid, `0.34` Paris, `0.3875` Stockholm) between `Meso` and `UMM` in `Fig. 4i`, plus baseline scenario overlap in `Fig. 6a`. Excluded to uphold strict 0% FP.
- **`10.1038/s41560-026-02062-1`** (*Nature Energy*, 2026) & **`10.1038/s44160-025-00914-4`** (*Nature Synthesis*, 2025): Electrode area/mass normalizations (`0.298802` and `35.087719 = 1/0.0285`).
