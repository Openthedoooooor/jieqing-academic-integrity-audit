# RT-34 Red Team Report: Weaponized FP-13 Hunter (Discrete Count / Field-Area Quantization & `(0+2x)/2 == x` Midpoint Illusion Census)

**Audit Date:** 2026-12-21  
**Compute Node:** R2 (raw OOXML scan + legal OA Springer Nature `static-content.springer.com` fetch, max 6 threads) + R1 (cache cross-check)  
**Target Cohort:** All **74** papers in [live_unique_l1_papers_master.csv](file:///d:/coding/论文审查/ledger/macro_analysis/live_unique_l1_papers_master.csv) matching `midpoint|中点|对称|(a+c)/2|symmetric_midpoint` (**66** with `symmetric_midpoints` in `excel_mechanisms`, **16** sole-midpoint), plus **1** positive control (`10.1038/s42255-025-01379-7`, RT-27 #87).  
**Raw OOXML Coverage:** **68 / 74 (91.9%)** target papers + **1 / 1** positive control (33 from R1/R2 caches + 35 via legal OA Source Data downloads). Only **6** papers had no cached or legal OA `.xlsx`.

---

## Executive Verdict

- **FP-13 Trap is REAL and Reproduced:** On positive control **`10.1038/s42255-025-01379-7`** (*Nature Metabolism* 2025, RT-27 #87), our raw OOXML GCD/lattice scanner independently hit **35 / 35** exact midpoint triplets in `MOESM9::Fig. 3g` as exact integer multiples of $\Delta = 12.914072494241063$ ($1 / \Delta = 0.0774349068\text{ mm}^2$ microscope field area; e.g., $k = [33, 48, 63], [27, 45, 63], [42, 51, 60], [54, 66, 78]$). Verdict: **`RETRACT_CLAIM_FP` (FP-13)**.
- **NOT a Systemic Epidemic in the Master Midpoint L1 Cohort:** Across all **15** scanned sole-midpoint master L1 papers, **0** new pure-FP-13 `RETRACT_CLAIM_FP` kills occurred. **14 / 15** survived with genuine off-lattice continuous-float exact midpoints (often 6–16 digit IEEE-754 precision with `0` formulas in target cells), and **1 / 15** was downgraded to **`QUALIFIED_L1_ALT_POSSIBLE`** due to live Excel `=AVERAGE` formulas (FP-1).
- **Mandatory Triplet-Level Hygiene:** Across **90,915** raw contiguous midpoint triplets scanned across all 69 papers, **36,088 (39.7%)** are FP-13 integer/lattice/zero-2x illusions, **22,657 (24.9%)** are FP-4 2-dp rounding collisions, and **459 (0.5%)** are FP-1 live formulas — only **31,711 (34.9%)** are true continuous off-lattice exact midpoints. Any automated midpoint scanner without GCD/lattice-quantum + `<f>` formula filtering will suffer massive false-positive noise.

---

## Summary Counts (74 Target Master L1 Papers; excl. Positive Control)

| RT-34 Verdict | All Target Papers (`n=74`) | Sole-Midpoint Subset (`n=16`) |
|---|---:|---:|
| `CONFIRMED_PRIORITY_L1` | **64** | **14** |
| `QUALIFIED_L1_ALT_POSSIBLE` | **4** | **1** |
| `RETRACT_CLAIM_FP` (new) | **0** (+1 pos. ctrl) | **0** (+1 pos. ctrl) |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | **6** | **1** |

---

## Key FP-13 / FP-1 / FP-4 Catches & Stage-2 Cell-Level Verification

### 1. Positive Control Confirmed `RETRACT_CLAIM_FP` (FP-13)
- **`10.1038/s42255-025-01379-7`** (*Nature Metabolism* 2025, `MOESM9_ESM.xlsx::Fig. 3g`, `formulas=0`):
  - **35/35** triplets lie on exact integer lattice $k \cdot 12.914072494241063$ ($1 / 0.0774349068\text{ mm}^2$ field area).
  - Sample: `R7:C47-C49 = [426.164392309955, 619.875479723571, 813.5865671371869]` ($k=[33,48,63]$); `R8:C52-C54 = [542.3910447581246, 697.3599146890173, 852.32878461991]` ($k=[42,54,66]$).

### 2. Downgraded to `QUALIFIED_L1_ALT_POSSIBLE` (n=4 Target Papers)
1. **`10.1038/s41467-024-52585-y`** (*Nature Communications* 2024, **sole midpoint**): **Partial FP-1 live-formula catch!** Raw OOXML probe in `Ring1A_Sun_Yu_PMID39333117_1_41467_2024_52585_MOESM4_ESM.xlsx` revealed live formulas `Supplementary Fig. 15!E58: =AVERAGE(C58:D58)` and `E59: =AVERAGE(C59:D59)`. Because 33 off-formula continuous triplets also exist on the same sheet (e.g., `R83:C3-C5 = [-0.01333, -0.011411, -0.009492]`), downgraded from hard L1 to `QUALIFIED_L1_ALT_POSSIBLE` pending formula-aware cell-by-cell re-audit.
2. **`10.1038/s41467-025-55973-0`** (*Nature Communications* 2025, non-sole): **16/16 (100%)** contiguous triplets in `MOESM7` (`Fig.5b`, `Fig.5g`) are integer x-axis grid values (`[0,10,20]`, `[10,20,30]`, `[20,30,40]`, `[40,60,80]`); 0 continuous midpoints found. Non-midpoint mechanism (`affine_ratio_synthesis`) remains un-retracted.
3. **`10.1038/s42003-026-09513-1`** (*Communications Biology* 2026, non-sole): **0** continuous off-lattice triplets across workbook (`f=109`, `FP13=25`, `FP4=39`, `FP1_formula=9`). Midpoint component is FP-1/FP-4/FP-13-confounded; `exact_block_copy` remains separate.
4. **`10.1038/s42255-021-00421-8`** (*Nature Metabolism* 2021, non-sole): Across 18 workbooks (`f=0`), **306 / 307** triplets are FP-13 integer/axis (`238`) or FP-4 2-dp rounding (`68`), with only **1** continuous triplet (`MOESM22::h C3:R3-R5 = [1.406198, 1.468959, 1.53172]`). Non-midpoint mechanisms (`exact_block_copy; offset_tail_lock`) remain separate.

### 3. Notable Verified Survivors (`CONFIRMED_PRIORITY_L1` — Off-Lattice True Continuous Midpoints)
- **`10.1038/s41467-025-57245-3`** (*Nature Communications* 2025, sole midpoint): Stage-2 formula check confirmed its `409` formulas are benign normalization ratios (`=R10/S10`, `=T10/U10`), NOT `=AVERAGE`. **51** true off-formula continuous midpoints remain on `Figure 1` (e.g., `R59:C15-C17 = [0.761702, 0.778014, 0.794326]`).
- **`10.7554/elife.109297`** (*eLife* 2025, sole midpoint): Despite `57/60` workbook-wide integer-column FP-13 hits, `elife-109297-fig4-figsupp1-data1.xlsx::Sheet1` (`f=0`) holds **3/3** exact 9-decimal continuous-float midpoints (`C8=[0.186460071, 0.206525793, 0.226591515]`, `C12=[0.028240426, 0.028783263, 0.0293261]`, `C13=[0.028669602, 0.028928566, 0.02918753]`).
- **`10.1038/s42003-024-07051-2`** (*Communications Biology* 2024, sole midpoint): True 16-digit IEEE-754 continuous floats (`Fig. 1 R59:C6-C8 = [0.7281567504298567, 0.7351460966950669, 0.7421354429602772]`, `f=0`).
- **`10.1038/s41467-026-75900-1`** (*Nature Communications* 2026, sole midpoint): True 7-dp off-lattice continuous floats on `Fig S8` (`R18:C3-C5 = [312.1036373, 331.752534, 351.4014307]`, `R23:C3-C5 = [230.8580327, 237.5700005, 244.2819683]`, `f=0`).
- **`10.1038/s41467-021-23219-4`** (*Nature Communications* 2021, sole midpoint): True 7-dp continuous floats (`Fig 2 R92:C3-C5 = [3.3404277, 3.7191239, 4.0978201]`, `f=0`).

### 4. Unavailable (No Cached or Legal OA `.xlsx`, `n=6`)
`10.1038/s41467-026-69539-1`, `10.1038/s41467-026-75772-5`, `10.1038/s41467-024-50878-w`, `10.1016/j.isci.2023.107514`, `10.1038/s41467-020-19941-0` (sole midpoint), `10.1126/scitranslmed.adr4458`.

---

## Artifacts Produced
- [verdicts.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT34_midpoint_fp13_hunt/verdicts.json) (all 75 papers incl. positive control)
- [summary.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT34_midpoint_fp13_hunt/summary.json)
- [rt34_scan.py](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT34_midpoint_fp13_hunt/rt34_scan.py) & [rt34_stage2_probe.py](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT34_midpoint_fp13_hunt/rt34_stage2_probe.py)
