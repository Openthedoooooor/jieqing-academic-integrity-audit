# Cluster C232: BUAA / NUAA / SWJTU / ECNU Zero-Pre-Sub Source Data Excel Benchmark

- **Server**: R2 (104 CPUs) | **Design**: Stratified zero-pre-subtraction Source Data Excel forensic audit
- **Scope**: 2023–2026 *Nature Communications* / *Communications Materials* / *Communications Chemistry* / *Communications Physics* / *Communications Biology* OA (*ECNU*: fresh 2025–2026 cohort; *SWJTU*: exhausted full 2020–2026 pool + Nature Portfolio sibling OA)
- **Totals**: **`68` papers scanned** (`162` workbooks, `68` distinct PIs) → **`64` clean**, **`4` confirmed L1 (`5.88%`)**, **`0` L2**, **`0` retractions/errata**
- **Post-hoc DOI/PMID overlap check**: **`2` overlap(s)** against `live_unique_l1_papers_master.csv` and prior `reports/cluster_*/verified_new_hits.csv` (all `4` L1 hits are **brand-new**).

## Per-Campus Denominators

| Hub | Institution | Year Window | Scanned | Distinct PIs | Last / Co-Corr | Workbooks | Clean | L1 | L2 | L1 Rate | Errata/Retr | Prior Overlap |
| :--- | :--- | :--- | ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **BUAA** | Beihang University | 2023-2026 | 20 | 20 | 20/0 | 34 | 18 | **2** | 0 | **10.0%** | 0 | 1 |
| **NUAA** | Nanjing University of Aeronautics and Astronautics | 2023-2026 | 20 | 20 | 13/7 | 50 | 19 | **1** | 0 | **5.0%** | 0 | 0 |
| **SWJTU** | Southwest Jiaotong University | 2023-2026 (2020-2026 exhausted) | 8 | 8 | 7/1 | 34 | 8 | **0** | 0 | **0.0%** | 0 | 0 |
| **ECNU** | East China Normal University | 2025-2026 (fresh cohort) | 20 | 20 | 20/0 | 44 | 19 | **1** | 0 | **5.0%** | 0 | 1 |

## Confirmed 0.0%-FP L1 Hits (All Visually Verified via PDF Figures)

| Hub | PMCID | DOI | Year | Last Author | Modality | Key Evidence | Visual Verification |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| **BUAA** | `PMC12868616` | `10.1038/s41467-025-68035-2` | 2026 | Guang-Sheng Wang | `SourceData_Excel_Constant_Shift` | Fig. 2D!B (MXene-VAF, 13.0 um) vs Fig. 2D!D (latticed MXene, 2.8 um): Exact constant additive shift of -0.50000 dB across all 21/21 rows to 5 decimal places (unique diff={0.5}) between two distinct materials and thicknes... | VERIFIED (evidence/PMC12868616_fig2_p4-04.jpg): Fig. 2D plots MXene-VAF (13.0 um, orange) and L... |
| **BUAA** | `PMC13408150` | `10.1038/s41467-026-74219-1` | 2026 | Yi Du | `SourceData_Excel_Exact_Curve_Clone` | Fig3b!D (g(r), 32tJ) vs Fig3b!E (g(r), 128tJ): Bit-for-bit identical 180/180 rows to 5 decimal places (max_dev=0.00e+00) between two distinct current-pulse annealing timepoints (32 t_J vs 128 t_J).... | VERIFIED (evidence/PMC13408150_fig3_p5-05.jpg): Fig. 3b plots 32 t_J (maroon) and 128 t_J (blac... |
| **NUAA** | `PMC13454346` | `10.1038/s41467-026-74811-5` | 2026 | Yingguang Li | `SourceData_Excel_Exact_Curve_Clone` | Fig.5!J (S11(dB), 50C) vs Fig.5!K (S11(dB), 60C): Bit-for-bit identical 201/201 rows to 5 decimal places (max_dev=0.00e+00) between two distinct temperature measurements (50 C vs 60 C) in the alpha=0%... | VERIFIED (evidence/PMC13454346_fig5_p7-07.jpg): Fig. 5c (alpha=0%) presents 50 C and 60 C as se... |
| **ECNU** | `PMC13106720` | `10.1038/s41467-026-70155-2` | 2026 | Di Li | `SourceData_Excel_CrossCondition_Spectrum_Reuse` | Fig. S11!C (vis-1min) == Fig. S11!O (dark-50 min) AND Fig. S11!F (vis-7min) == Fig. S11!M (dark-10 min): Two independent pairs of cross-condition UV-vis spectra are bit-for-bit identical across 201/201 rows to 4 decimal places (max_dev=0.00e+00): blue-lig... | VERIFIED (evidence/PMC13106720_figS11_p13-13.jpg): Supplementary Figure 11(a) (red, blue-light ... |

## Key Benign False-Positive Traps Explicitly Eliminated (0.0% FP Control)

1. **`[BUAA] PMC13389370` (Haining Chen, 2026 *Nat Commun*)**: `Fig. 5d` showed exact `PCE/J_mp = 0.98000001` and `1.04000000` across `601/601` rows. Visual inspection of `PMC13389370_fig5_p8-08.jpg` proved these are **constant-voltage steady-state MPP outputs held at `0.98 V` and `1.04 V`** ($P = J \cdot V$ under `100 mW/cm²`). **Eliminated as benign.**
2. **`[BUAA] PMC12475170` (Yubo Fan, 2025 *Nat Commun*)**: `Supplementary Fig. 10` exact `0.0002` scalar ratio is an exact unit conversion (`V` ↔ `mV/mm` across a 5 mm gap, `×5000`). **Eliminated as benign.**
3. **`[NUAA] PMC11399115` (Shengjie Peng, 2024 *Nat Commun*)**: `Fig. 2` as-synthesized `Ru(SA)-OMS` / `Ru(SA)-NiOMS` curves reused as ex situ `'air'` reference baseline in `Fig. 4` operando XAS. **Eliminated as benign.**
4. **OOXML `<f>` Audit**: `117` formula tags across `8` papers were audited individually (`AVERAGE`, `STDEV`, `SUM`, `LOG`, `UPPER`, `=B4-B3`, `=1-L4-K4-J4-I4`, `=L4/M4`, and `32` `#REF!+0.1` waterfall-stack offsets in `PMC11696292`). None of the 4 confirmed L1 sheets contain any `<f>` formula.

## Honest Notes on Cohort Coverage

- **SWJTU** reached a hard structural OA ceiling of **`8/20`** after exhausting 100% of 2020–2026 OA PMC records across the 5 target journals (`7` papers) plus Nature Portfolio sibling OA journals (`1` paper, `PMC11742969`, *Communications Engineering*).
- **NUAA** achieved **`20/20`** by combining `13` strict last-author PIs with `7` co-corresponding PIs within the exact 5 target journals (2024–2026).
- **BUAA** (`20/20`) and **ECNU fresh 2025–2026** (`20/20`) are 100% strict last-author PIs in the exact 5 target journals.

## Evidence Images

- `evidence/PMC12868616_fig2_p4-04.jpg`
- `evidence/PMC13408150_fig3_p5-05.jpg`
- `evidence/PMC13454346_fig5_p7-07.jpg`
- `evidence/PMC13106720_figS11_p13-13.jpg`
- `evidence/PMC13389370_fig5_p8-08.jpg` (benign constant-bias FP elimination proof)
