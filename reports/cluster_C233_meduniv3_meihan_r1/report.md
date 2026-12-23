# Cluster C233 — Provincial Medical Universities Cohort #3 + HebMU `Mei Han` Ring-1

Generated: `2026-12-21T02:35:53Z` | Zero Pre-Subtraction: `True` | Server: `R2`

## Executive Summary

- **Arm 1 (`HebMU` `Mei Han` Ring-1, 2018–2026, strictly excluding seed `PMC12847955` / `10.1038/s41467-025-67707-3`)**:
  - Verified **46** PubMed papers by `Mei Han` affiliated with Hebei Medical University (45 non-seed; **28** non-seed OA in PMC).
  - **0** non-seed OA papers contain Source Data Excel (`.xlsx/.xls`) files — confirmed both via PMC XML harvesting (`xml_only=23`, `no_xml=5`, `kept_excel_xml=0`) and direct publisher HTML probes of 8 Nature/Springer flagships (*Oncogene* 2025, *Cell Res* 2024, *STTT* 2022, *Cell Death Dis* 2021×2, *Biol Direct* 2023, *Sci Rep* 2019/2020 — only `.pdf/.docx/.png` attachments).
  - **23/23** downloaded non-seed PMC XMLs scanned clean for ICLAC v14 Table-1 misidentified cell lines (`L1_ICLAC_FALSE_STR = 0`, `L2_ICLAC = 0`).
- **Arm 2 (4 Medical Universities Zero Pre-Sub Benchmark, `N=80`, `228` Excel files)**:
  - **Excel L1 = 2/80 (2.5%)** — **BOTH** verified hits occur in **Dalian Medical University (`DMU`: 2/20 = 10.0%)**!
  - **ICLAC v14 = 0/80 (0.0%)** (`L1_ICLAC_FALSE_STR = 0`, `L2_ICLAC = 0`; 2 raw `'222'` hits ruled out as year count / docking score FPs; secondary Chinese cell-line alias check yielded only English `'wish'`).
  - **Prior cluster overlap (post-hoc only, 240 prior dirs / 567 files)**: **0/80**.
  - **Retractions / Errata**: **0 / 0**.

## Per-Hub Denominators

| Hub | University | Papers | Distinct PIs | Excel Files | XMLs (ICLAC) | Excel L1 | Excel L1 % | ICLAC L1 | ICLAC L2 | Scanned Clean | Post-Hoc Overlap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HebMU_MeiHan_R1 | Hebei Medical University (Mei Han Ring-1, excl. PMC12847955) | 0 | 0 | 0 | 23 | 0 | 0.0% | 0 | 0 | 0 | 0 |
| DMU | Dalian Medical University | 20 | 18 | 49 | 20 | 2 | 10.0% | 0 | 0 | 18 | 0 |
| CMU | China Medical University (Shenyang) | 20 | 20 | 112 | 20 | 0 | 0.0% | 0 | 0 | 20 | 0 |
| TMU | Tianjin Medical University | 20 | 20 | 33 | 20 | 0 | 0.0% | 0 | 0 | 20 | 0 |
| XZMU | Xuzhou Medical University | 20 | 20 | 34 | 20 | 0 | 0.0% | 0 | 0 | 20 | 0 |

## Verified New L1 Hits (Raw-OOXML Confirmed, 0.0% FP)

1. **`DMU` | `PMID=42800805` | `10.1038/s42003-026-10793-w` | *Communications Biology* (2026) | PI: Yang Chen**
   - File: `42003_2026_10793_MOESM6_ESM.xlsx` (**0 formulas** across all 8 sheets), sheet `S1-S7`.
   - **`S3 Panel A` (`K12:P22`, 50 numeric cells, Day 0–21 × 5 animals, `Con` vs `Fer`)**: **49/50** cells collapse onto only **5** distinct 4–5 dp fractional tails (`.9435` ×16, `.2287` ×15, `.07788` ×12, `.3865` ×4, `.0732` ×2; 6 tails total), shifted by exact integer thousands/ten-thousands/hundred-thousands (`conservative log10(P) <= -139.95`).
   - **`S4` (`TNF-α` vs `IL-10`, R22–R29)**: Exact `+40.0000` shift (`Con`: `73.6983→113.6983`, `88.8345→128.8345`) plus exact 4-dp verbatim clones (`TNF-α C-Fer` == `IL-10 Fer`: `130.0959`, `144.7275`; `TNF-α Clin` == `IL-10 Clin`: `119.2482`, `132.6186`).

2. **`DMU` | `PMID=40038255` | `10.1038/s41392-025-02159-1` | *Signal Transduct Target Ther* (2025) | PI: Fei Peng**
   - File: `41392_2025_2159_MOESM2_ESM.xlsx` (**0 formulas** across all 164 sheets).
   - **`Fig. 4i` (`Diameter of spheres`)**: `n=1,011` values ≥4 dp (`4,044` fractional digits), `obs=[63, 147, 449, 644, 625, 665, 520, 469, 334, 128]` (`'0'=1.56%`, `'1'=3.64%`, `'9'=3.17%`, `'3–5'=47.8%`; **χ² = 1,131.73, P = 6.593×10⁻²³⁸**). Exact keyboard-typed middle-row 4-dp tails repeat verbatim across dozens of distinct integers (`.3547` ×28, `.2547` ×18, `.3457` ×17, `.3548` ×17, `.2346` ×16, `.3458` ×15, `.4568` ×13, `.3658` ×11).
   - **`Fig. S6o`**: Identical keyboard-mash signature (`n=712` values ≥4 dp, `2,848` digits, `obs=[46, 210, 417, 420, 425, 491, 433, 242, 106, 58]`; **χ² = 940.15, P = 1.381×10⁻¹⁹⁶**; `.2546` ×10, `.5462` ×9, `.3451` ×7).

## Ruled-Out Benign FP Traps (0.0% FP Enforcement)

- `XZMU PMID=39472670` (`Figure 1`): `.xx333/.xx667` tails = exact `integer / 300` averages of 3 counts.
- `DMU PMID=41912482` (`Supplementary Table 2`): digit spikes only at `'3'`/`'6'` (`k/3` or `k/6` fractions); `Supplementary Table 12` ratio `4.1667 = 100/24` (percentage).
- `CMU PMID=42811057` (`VIF_All`): `y = -1x + 1` (Tolerance = 1 − R²).
- `DMU PMID=38664423`, `CMU PMID=41087666`: ICLAC `'222'` hits are year count (`2022 (%) 222`) and docking score (`−930.222`).
- `DMU PMID=38278930`: `'wish'` is the English verb in Acknowledgements.
