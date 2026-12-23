# Cluster C177 Forensic Audit Report

**Scope**: C167 Chemistry Ring-1 Escalations (Arm 1) + Top-4 Chinese Chemistry Departments Wave-2 Ring-3 (Arm 2: PKU Chem, THU Chem, NJU Chem, XMU Chem)
**Date**: 2026-12-20 | **Compute**: R1 (`Lu-1`, `~/audit_C177_chem_wave2/`, `max_workers=6`)
**Zero-Overlap Shield**: `16,998` excluded DOIs (`doi_overlap == 0`) | **FP Rate (Verified)**: `0.0%`

## Executive Summary

- **Total fresh papers scanned**: `181` (`117` papers with downloadable Excel Source Data, `333` total workbooks).
- **Arm 1 — Ring-1 Escalations**: `38` manifest, `6` papers w/ WB (`11` WBs) -> **`0` L1, `0` L2** (`100.0%` clean after PDF visual verification). Note: many pre-2020 *Nat Commun*, *Sci Adv*, and *Adv Sci* OA papers lack downloadable Excel Source Data bundles.
- **Arm 2 — Top-4 Chinese Chemistry Wave-2 Ring-3 (1 paper / distinct primary-last PI, 2023–2026)**: `143` distinct PIs in manifest, **`111` distinct PIs WITH Excel Source Data** (`322` WBs — every department exceeds the 15–20 PI target: PKU=25, THU=30, NJU=26, XMU=30) -> **`0` L1, `1` L2** (`99.10%` clean, `0.90%` confirmed L2).
- **Combined**: `116/117` clean (`99.15%`), `0` L1 (`0.00%`), `1` L2 (`0.85%`).

## Per-Hub Statistics

| Arm | Hub | Manifest | Papers w/ WB | Distinct PIs w/ WB | Total WBs | Raw Alert Papers | L1 | L2 | Clean % | Any Hit % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| arm1_ring1 | `R1_Fudan_DongliangChao` | 8 | 4 | 4 | 4 | 4 | 0 | 0 | 100.00% | 0.00% |
| arm1_ring1 | `R1_Nankai_HBU_TingweiHe` | 5 | 1 | 1 | 6 | 1 | 0 | 0 | 100.00% | 0.00% |
| arm1_ring1 | `R1_USTC_ShuHongYu_Deep` | 25 | 1 | 1 | 1 | 1 | 0 | 0 | 100.00% | 0.00% |
| arm2_ring3 | `R3_PKU_Chem` | 33 | 25 | 25 | 98 | 15 | 0 | 0 | 100.00% | 0.00% |
| arm2_ring3 | `R3_THU_Chem` | 36 | 30 | 30 | 90 | 23 | 0 | 1 | 96.67% | 3.33% |
| arm2_ring3 | `R3_NJU_Chem` | 38 | 26 | 26 | 34 | 15 | 0 | 0 | 100.00% | 0.00% |
| arm2_ring3 | `R3_XMU_Chem` | 36 | 30 | 30 | 100 | 23 | 0 | 0 | 100.00% | 0.00% |

## Verified Finding (`L2` — 0.0% FP Standard)

### 1. `10.1038/s41467-026-72337-4` (`R3_THU_Chem`, Huaping Xu, *Nature Communications*, 2026-04-23, unretracted)
- **Title**: *Recyclable thermoplastic silicone elastomers from non-carbon heteroatomic polymer backbones*
- **Workbook**: `41467_2026_72337_MOESM5_ESM.xlsx` (`51` sheets, `raw OOXML <f> = 0`, creator: `yuanbo Zhang`)
- **Confirmed Anomalies (full-column exact numerical verification)**:
  1. `Figure S11` (`1H NMR`, `PTeSiO-C8`) vs `Figure S12` (`125Te NMR`, `PTeSiO-C8`): **`65,536 / 65,536`** exact identical floats (`max_abs_diff = 0`, `std = 124.2793`).
  2. `Figure S13` (`1H NMR`, `PTeSiO-C12`) vs `Figure S14` (`125Te NMR`, header mislabeled `PTeSiO-C8` vs PDF caption `PTeSiO-C12`): **`65,536 / 65,536`** exact identical floats (`max_abs_diff = 0`, `std = 89.0042`).
  3. `Figure S5` C6 (`Copolymer`) vs `Figure S8` C2 (`1H NMR`, `PTeSiO-C4`): **`26,630 / 26,630`** exact identical floats (`max_abs_diff = 0`, `std = 234.1250`).
- **200-DPI PDF Visual Verification**: Published `MOESM1_ESM.pdf` figures (`ev_72337_FigS11_S12.jpg` p.20, `ev_72337_FigS13_S14.jpg` p.23) display genuinely **distinct** spectra (`S11` shows `1H NMR` peaks at 7.29 CDCl3, 3.36, 2.66, 1.23, 0.08 ppm; `S14` shows `125Te NMR` single peak at 923.48 ppm). Therefore, graded conservatively and fairly as **`L2` (Confirmed Source Data Copy-Paste / Deposition Error across Multiple NMR Figures)** rather than `L1` fabrication.

## Candidates Eliminated by 0.0% FP PDF Visual Gate

| DOI | Hub | Reason Eliminated |
|---|---|---|
| `10.1038/s41467-026-72518-1` | `R3_NJU_Chem` | Fig S15a is explicitly methanol (LiOH+CH3OH), benign re-plot of Fig S4b |
| `10.1038/s41467-025-59069-7` | `R1_Fudan_DongliangChao` | Fig S36a cell1 is explicitly a re-plot of Fig S35a 15DMSO for two-cell comparison |
| `10.1038/s41467-026-75847-3` | `R3_THU_Chem` | Fig S35a is explicitly labeled Original DPM10-PAMPS (same spectrum as Fig S9) |
| `10.1038/s41467-026-72309-8` | `R1_USTC_ShuHongYu_Deep` | Fig 4b and Fig 4c both plot the same PB reference curve for comparison |
| `10.1038/s41467-026-79390-z` | `R3_XMU_Chem` | Fig 2c and Fig 4f re-plot the same 20-cycle transformed LMO reference XRD |
| `10.1038/s41467-026-69790-6` | `R3_PKU_Chem` | Fig 4d (DR 1.7) and Supp Fig 49e (1.7) re-plot the same fiber |
| `10.1038/s41467-026-78574-x` | `R3_NJU_Chem` | Trap #1: shared FTIR wavenumber x-axis (Ixx y-values differ) |
| `10.1038/s41467-026-72987-4` | `R3_THU_Chem` | CuO/Ag and Ag in Fig 2d re-plotted as individual references in Fig S6/S8 |

## Evidence Artifacts
- `evidence/ev_72337_FigS11_S12.jpg` (p.20, `1H NMR of PTeSiO-C8`)
- `evidence/ev_72337_FigS13_S14.jpg` (p.23, `125Te NMR of PTeSiO-C12`)
- Additional audit-trail JPGs rendered for eliminated controls: `ev_72518_FigS4.jpg`, `ev_72518_FigS15.jpg`, `ev_59069_FigS35.jpg`, `ev_59069_FigS36.jpg`, `ev_75847_FigS9.jpg`, `ev_75847_FigS35.jpg`, `ev_72309_Fig4.jpg`, `ev_79390_Fig2_Fig4.jpg`.
