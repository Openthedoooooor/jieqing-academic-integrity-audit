# RT-36 Hostile Red-Team Audit: Methodology Waves `M16`, `M21`, `M26`, `M29`, `M35`

**Date**: 2026-12-21  
**Nodes verified**: R2 (`~/audit_M16_temporal_curve`, `~/audit_M21_nonnature_3era_temporal`, `~/audit_M29_gbd_nhanes_faers`, `~/audit_M35_half_patched_errata`) + R1 (`~/audit_M26_nature_flagship_firewall`)

## Executive Verdict Summary

| Wave | Status | Headline Survival | Critical Vulnerability Found |
|---|---|---|---|
| **M16** (*Nat Commun* 3-era, `N=240`) | **QUALIFIED — FRAGILE** | Denominators clean (80/80/80, 240 unique DOIs) | All-modality trend `p=0.05004` (NS); Fisher E1 vs E3 `p=0.09833` (NS). Dropping `s41467-026-73512-3` (RT07 `QUALIFIED` FP-10 caveat) collapses Excel-only CA trend from `p=0.03611` to **`p=0.06973` (NS)**. |
| **M21** (Non-Nature 3-era, `N=159`) | **QUALIFIED — UNDERPOWERED** | All 5 hit xlsx sets exist on R2 (resolves RT08 `UNVERIFIABLE`) | Standalone `p=0.32497` (NS). Pooled M16+M21 Fisher drops from `p=0.01974` to **`p=0.06693` (NS)** if both `pbio.3003973` (RT08 caveat) and `73512` are excluded. `Era1|JCI` = `11/20` (policy ramp-up). |
| **M26** (*Nature* Flagship, `N=200`) | **CONFIRMED — STRONG** | Blinding SHA-256 exact match; all 4 workbooks `wb_<f>=0` & reproduced | Minor 100× prose typo in `M26-051` R03 EV (`5.934` vs actual `0.05934`). CN vs US/EU `3/100` vs `0/100` (`p=0.24623`, NS). |
| **M29** (GBD/NHANES/FAERS, `N=800`) | **DOWNGRADED — L1 INFLATION** | 3 flagship clones & 4 other L1s survive (`7/11 = 63.6%`) | Claims `"0.0% FP"`, but **4/11 (36.4%)** CN L1 hits were downgraded to `QUALIFIED_ALTERNATIVE_POSSIBLE` in RT13/ADV-14. L1 CN vs INTL `p=0.31235` (NS). |
| **M35** (Half-Patched Errata, `N=100`) | **QUALIFIED — CONFOUNDED** | All 4 primary L1 hits reproduce bit-for-bit on R2 | **`M35-104` has `wb_<f>=73`** (report erroneously claimed `wb_<f>=0`; target range IS 0). **Severe journal-mix confounding**: CN is `50.0%` *Nat Commun* (`30/60`) vs `12.5%` US/EU (`5/40`). |

## Key Evidence Highlights

1. **Temporal Trend Fragility (`M16` + `M21`)**:
   - **M16 workbook-per-paper shift**: `4.60` (2020–2022) → `2.61` (2023–2024) → `2.55` (2025–2026) due to consolidation into multi-tab workbooks; sheet counts rose modestly (`19.0 → 20.0 → 21.7`/paper).
   - **Exact recomputed Fisher E1 vs E3**: M16 all-modalities `p=0.09833` (NS); M16 Excel-only `p=0.06350` (NS); M21 standalone `p=0.49813` (NS); Pooled `1/128 vs 9/136` `p=0.01974` → drop `pbio.3003973` `p=0.03647` → drop `pbio.3003973` + `73512` **`p=0.06693` (NS)**.
   - **Recommendation for Grand Report v3**: Describe the 2020–2026 rise as **suggestive/borderline** rather than ironclad statistical proof, and explicitly show the sensitivity table excluding dual-corresponding/foreign-PI edge cases.

2. **`M26` *Nature* Flagship Firewall (Best-Executed Wave)**:
   - `blind_grades_locked.json` SHA-256 verified verbatim: `c3f033666f0cc92752c39cc233a4cecb25ecea7220bc3d4b39666ceaa24ce017`.
   - All 4 workbooks verified directly on R1 with `wb_<f>=0`: `M26-051` (`R11==R12` 9/9), `M26-007` (`ED Fig.7 R13==R25` 12/12 + `Fig.3 R28==R32` 12/12), `M26-052` (Hi-C Table S1 exact integer `1.13396080×` scaling), `M26-145` (US control, appropriately L2).

3. **`M29` GBD/NHANES/FAERS L1 Inflation**:
   - Four of M29's 11 CN L1 hits (`10.1017/s2045796024000295`, `10.3164/jcbn.25-251`, `10.1038/s41387-025-00370-1`, `10.1016/j.ocarto.2024.100453`) are `QUALIFIED_ALTERNATIVE_POSSIBLE` (formatting convention or single-row typo), NOT ironclad fabrication.
   - **Recommendation**: Report strict L1 rate as **`7/600 (1.17%)`** CN vs `1/200 (0.50%)` INTL, separating typos/UI-reversal formatting from the 3 true cross-entity clones (`ijph.2025.1608392`, `s12889-025-24541-y`, `ebm.2025.10815`).

4. **`M35` Half-Patched Errata**:
   - All 4 live post-correction Excel anomalies verified bit-for-bit (`M35-055`, `M35-104`, `M35-096`, `M35-031`).
   - Fix inaccurate `wb_<f>=0` claim on `M35-104` (`10.1038/s41467-026-71327-w`): actual `wb_<f>=73` (target ranges `AB4:AD7` and `G68:I71` have `0` formulas).
   - Remove unqualified CN-vs-US/EU comparisons because of severe journal-mix imbalance (`CN: 30/60 = 50.0%` *Nat Commun* vs `US/EU: 5/40 = 12.5%`; `US/EU: 8/40 = 20.0%` *Nature* vs `CN: 4/60 = 6.7%`).
