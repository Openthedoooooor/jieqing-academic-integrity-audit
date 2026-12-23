# RT-40 Red-Team-on-Red-Team Memo: Zero-False-Acquittal Cell-by-Cell Arbitration of RT-33

## Executive Summary
Following the coordinator's catch on `10.1172/jci170753`, **RT-40** performed exact OOXML cell-level arbitration on **all 30 remaining disputed RT-33 DOIs** (`6` `RETRACT_CLAIM_FP` candidates + `24` `QUALIFIED_L1_ALT_POSSIBLE` DOIs) directly against the raw cached `.xlsx` workbooks on **R2** (29 DOIs) and **R1** (1 DOI), checking the **exact originating sheets, cell ranges, `<f>`/`<f t="shared"/>` formula flags, and all 12 benign FP traps**.

| Final RT-40 Verdict | Count | Breakdown |
|---|---:|---|
| `CONFIRMED_PRIORITY_L1` | **25** | **5/6** from RT-33 `RETRACT_CLAIM_FP` + **20/24** from RT-33 `QUALIFIED_L1_ALT_POSSIBLE` |
| `QUALIFIED_L1_ALT_POSSIBLE` | **3** | `10.1111/pbi.14316` (from FP-6), `10.1016/j.xcrm.2025.102292`, `10.1111/cpr.13404` |
| `DEMOTE_TO_L2` | **1** | `10.7554/elife.55289` (single-cell `F13` hardcoded `4.46` formula overwrite) |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | **1** | `10.1371/journal.pbio.3002518` (only `s015.xlsx` / Table 2 cached on R1; Panel G/J missing) |
| `RETRACT_CLAIM_FP` | **0** | **0/6 survived RT-33's FP-1 verdict (7/7 = 100.0% false acquittal rate incl. `10.1172/jci170753`)!** |

## Why RT-33 Failed (Root-Cause Post-Mortem)
RT-33 committed **two systematic Red-Team-on-Red-Team errors**:
1. **Blanket `workbook_total_formulas > 0` → `FP-1` false acquittal**: Whenever its generic consecutive-duplicate scanner returned 0 hits on a workbook containing *any* formula anywhere in the workbook (even on a completely different sheet, or downstream `=TTEST` / `=K*0.0889*0.0889` unit conversion), RT-33 blindly acquitted the paper as `FP-1`.
2. **Narrow anomaly signature**: RT-33 only scanned for consecutive vertical duplicate runs (`len >= 4`, `>= 4` distinct floats) within the same workbook, missing:
   - cross-workbook copies (`10.1038/s44321-025-00305-4`, `10.1038/s44319-025-00573-8`, `10.7554/elife.108272`),
   - arithmetic midpoints (`10.1016/j.isci.2023.107514`, `10.1021/acscentsci.2c00107`, `10.7554/elife.107023`, `10.7554/elife.109297`),
   - linear drag-fill / constant-ratio scaling (`10.1038/s44321-025-00305-4` `S15D`, `10.1371/journal.pbio.3003676`, `10.7554/elife.81792`),
   - digit-tail preservation / keyboard bias (`10.1002/advs.202416401`, `10.1126/sciadv.adp0719`, `10.1126/sciadv.adx3827`, `10.3389/fnins.2019.00636`),
   - non-consecutive/row-wise/swapped clones (`10.1371/journal.pgen.1009607`, `10.1083/jcb.202108015`, `10.1073/pnas.2607452123`, `10.1038/s44318-024-00086-5`).

## Critical Reversals of RT-33 `RETRACT_CLAIM_FP` (6/6 Reversed)
1. **`10.1002/advs.202416401`** (`s3_ADVS-12-2416401-s001.xlsx`, `wb_f=183`, `target_range_formulas=0`) → **`CONFIRMED_PRIORITY_L1`**: `Fig 4H` R114 vs R122 6/6 exact thousandths digits preserved (`-0.210/-0.110×4/-0.310`); `Fig S5` R45 vs R46 6/6 ISG15-KO mice identical across Weeks 27 & 28.
2. **`10.1038/s44318-026-00947-1`** (`MOESM11__7H.xlsx`, `wb_f=30` on `Sheet2`, `0` on `Sheet1`) → **`CONFIRMED_PRIORITY_L1`**: `Sheet1!C50:C69` vs `C72:C91` (`20250913-2` vs `20250916 1-2`), 18/20 cells verbatim identical 3 days later.
3. **`10.1038/s44321-025-00305-4`** (`Figure_5A.xlsx`, `Figure_S14A.xlsx`, `Figure_S15D.xlsx`) → **`CONFIRMED_PRIORITY_L1`**: Cross-species **260/260** bit-exact float matches murine vs human (created 22s apart by `Administrator1`); `S15D` Col F (`0` formulas) is an exact linear drag-fill arithmetic progression (`+0.08532285618188`).
4. **`10.1083/jcb.202108015`** (`JCB_202108015_DataS1.xlsx`, `wb_f=654`) → **`CONFIRMED_PRIORITY_L1`**: `Fig S4B` `#2 TALPID3` NC `[92,94,84.2]` + GAPDH `[676,777,1100,1500]` == `Fig S4D` `#3 BBS4` NC `[92,94,84.2]` + GAPDH `[676,777,1100,1500]`; `#3/#2` GAPDH `[300,466,355,410,382]` also duplicated; `Fig 5H` shares GAPDH `[190,161,...]`.
5. **`10.1111/pbi.14316`** (`PBI-22-1963-s001.xlsx`, `wb_f=920`, `S6 n_f=0`) → **`QUALIFIED_L1_ALT_POSSIBLE`**: All 4 cross-subfamily pairs match 6/6 ProtParam constants on `S6` (`n_f=0`); conservatively qualified pending table-annotation error vs fabrication check.
6. **`10.1371/journal.pgen.1009607`** (`pgen.1009607.s010.xlsx`, `wb_f=562`) → **`CONFIRMED_PRIORITY_L1`**: `snx-3 Worm3` vs `Worm4` raw pixel counts (`0` formulas on Col K; Col L is `=K*0.0889*0.0889` unit conversion) cloned verbatim with **Crop2 ↔ Crop3 order swapped**.

## Highlights of RT-33 `QUALIFIED_L1_ALT_POSSIBLE` Arbitration (24 DOIs)
- **20 upgraded to `CONFIRMED_PRIORITY_L1`**: including `10.1016/j.isci.2023.107514` (`333/333` exact midpoints), `10.1021/acscentsci.2c00107` (`243/246` CuB3 + `207/243` Ctrl3 exact integer midpoints), `10.1016/j.jpha.2024.101041` (`186/186` clinical row dup), `10.1371/journal.pbio.3003676` (`+0.30000/s` SPR drag-fill), `10.7554/elife.107023` (`9/9` Week-1 midpoints), `10.7554/elife.109297` (`6/6` exact 9-dp midpoints), `10.7554/elife.108272` (`trpv4→kdm6b` 19/20 4-dp tail-lock), `10.7554/elife.81792` (48/48 exact `k×` multiples), `10.7554/elife.92608` (within-column dups feeding `=TTEST` + 12-fly cross-genotype clone), etc.
- **2 kept `QUALIFIED_L1_ALT_POSSIBLE`**: `10.1016/j.xcrm.2025.102292` (single duplicate row `480865` in 108-patient TMA table) and `10.1111/cpr.13404` (2 duplicate rows in 77-patient clinical table).
- **1 `DEMOTE_TO_L2`**: `10.7554/elife.55289` (single-cell `F13` hardcoded `4.46` missing `=AVERAGE(D13:E13)` formula).
- **1 `UNVERIFIABLE_NO_RAW_ARTIFACT`**: `10.1371/journal.pbio.3002518` (only `s015.xlsx` / Table 2 cached on R1; Panel G/J workbook missing).
