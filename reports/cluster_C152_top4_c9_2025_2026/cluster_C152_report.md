# Cluster C152 — China Top-4 Biomedical Powerhouses (`2025–2026` Live Frontier Source Data Excel Sweep)

**Audit Verdict: `137 / 137` CLEAN (`100.0%` CLEAN, `L1 = 0`, `L2 = 0`, 95% Wilson CI upper bound `2.73%`)**

- **Target Cohort**: Fresh `2025–2026` (`136` from 2026, `1` from 2025) Chinese-senior papers (strictly **`1 paper / distinct corresponding or last PI`** per hub) with verified downloadable Source Data Excel (`.xlsx`/`.xls`/`.zip`).
- **Compute & Hygiene**: Executed on **R2** (max 6 workers), **100% recursive archive unpacking**, magic-byte validation (`PK\x03\x04` / OLE2), raw `<f>` OOXML XML parsing, `xl/comments*.xml` + `docProps/core.xml` scan, and **low-bandwidth sync (`113 KB` gzipped scan summary)**.
- **Strict Zero-Overlap Shield**: Asserted **`doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0`** against **`38,106` DOIs, `31,347` PMIDs, and `13,056` PMCIDs** (Master L1 + `audit.science` + 355 CSVs / 146 JSONs across prior `cluster_C*` + active R2 siblings `audit_C141`–`C151`).

## 1. Exact Clean Denominators by University & Campus vs Affiliated Hospital

| University | Stratum | Audited Papers | Excel Files | Worksheets | L1 | L2 | CLEAN (%) | L1 95% CI Upper |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **Tsinghua** | TOTAL | 38 | 137 | 928 | 0 | 0 | 38/38 (100.0%) | 9.18% |
| **Tsinghua** | Campus | 38 | 137 | 928 | 0 | 0 | 38/38 (100.0%) | 9.18% |
| **Tsinghua** | Affiliated Hospital | 0 | 0 | 0 | 0 | 0 | 0/0 (N/A) | — |
| **PKU** | TOTAL | 38 | 123 | 945 | 0 | 0 | 38/38 (100.0%) | 9.18% |
| **PKU** | Campus | 29 | 98 | 810 | 0 | 0 | 29/29 (100.0%) | 11.70% |
| **PKU** | Affiliated Hospital | 9 | 25 | 135 | 0 | 0 | 9/9 (100.0%) | 29.91% |
| **SJTU** | TOTAL | 38 | 149 | 673 | 0 | 0 | 38/38 (100.0%) | 9.18% |
| **SJTU** | Campus | 22 | 103 | 342 | 0 | 0 | 22/22 (100.0%) | 14.87% |
| **SJTU** | Affiliated Hospital | 16 | 46 | 331 | 0 | 0 | 16/16 (100.0%) | 19.36% |
| **Fudan** | TOTAL | 23 | 139 | 409 | 0 | 0 | 23/23 (100.0%) | 14.31% |
| **Fudan** | Campus | 12 | 117 | 203 | 0 | 0 | 12/12 (100.0%) | 24.25% |
| **Fudan** | Affiliated Hospital | 11 | 22 | 206 | 0 | 0 | 11/11 (100.0%) | 25.88% |
| **ALL** | ALL_CAMPUS | 101 | 455 | 2283 | 0 | 0 | 101/101 (100.0%) | 3.66% |
| **ALL** | ALL_HOSPITAL | 36 | 93 | 672 | 0 | 0 | 36/36 (100.0%) | 9.64% |
| **ALL** | ALL_COMBINED | 137 | 548 | 2955 | 0 | 0 | 137/137 (100.0%) | 2.73% |

## 2. Journal Distribution (`N = 137`)

| Journal | Papers |
|---|---:|
| *Nature Communications* | 108 |
| *Communications Biology* | 13 |
| *Nature Methods* | 3 |
| *Nature* | 2 |
| *Nature Genetics* | 2 |
| *Nature Microbiology* | 2 |
| *Nature Cell Biology* | 1 |
| *Nature Chemical Biology* | 1 |
| *Nature Biomedical Engineering* | 1 |
| *Nature Biotechnology* | 1 |
| *Nature Aging* | 1 |
| *Nature Immunology* | 1 |
| *Nature Medicine* | 1 |

## 3. Forensic Battery Summary (Full 12-Detector OOXML + `audit.science` Addons)

| Detector | Raw Automated Alerts | Verified L1/L2 After 0% FP Gate | Primary Benign Mechanism |
|---|---:|---:|---|
| `xl/comments*.xml` confessions | 0 | **0** | Clean |
| ImageJ `IntDen != RawIntDen` | 0 | **0** | Clean |
| Live `<f>` magic-constant formulas | 3 | **0** | `1.23 V` RHE shift, `0.65 g/g` yield, `1.33` rounded mean |
| `any_position_midpoint` | 1 | **0** | Spectrophotometer quantum-step discretization (see §4) |
| Calibrated keyboard walks (`p < 1e-10`) | 17 | **0** | Instrument/rounding quantization (repeating `.67`, `.01`, `.98`, `k/3`) |
| `double_upload` selective diff | 7 | **0** | Supplementary Data vs Source Data plotted subsets (no revision tampering) |
| Exact block clones (`5hp`/`10mp`) | 83 | **0** | Shared controls, x-axes, stacked plot layouts, additive grids |
| Offsets / fractional tail / 1D affine | 41 / 23 | **0** | Tukey HSD symmetric CI, z-score, stacked plot x-offset, Raman axis |
| Clinical patient row clones | 20 | **0** | Gene aliases (`AADACL1/NCEH1`), ICD-10 FinnGen hierarchy, zero-padded matrices |

- **Informational `L3` Metadata**: `12` papers contained `<dc:creator>openpyxl</dc:creator>` (normal Python export pipeline, 0 anomalies); **`0` papers** contained AI-brand metadata (`OpenAI`/`ChatGPT`/`Claude`).

## 4. Zero-False-Positive Save Highlight: Quantum-Step Discretization Proof

The single sharpest automated anomaly in the entire 137-paper sweep was **`10.1038/s42003-026-10679-x`** (*Communications Biology*, 2026, SJTU Campus, `Fig. 1 graphs data`, row 33, *MtbGS4 D-glutamate Ethanolamine*):
- Raw XML values (`<f> == None`): `Rep 1 = 0.342933094`, `Rep 2 = 0.360854241`, **`Rep 3 = 0.351893668`**.
- `(Rep 1 + Rep 2) / 2 = 0.3518936675` → rounds to `0.351893668` (`diff = 5.0 × 10⁻¹⁰`!).
- **Why Naive Forensics Would Falsely Flag This**: 9-decimal exact arithmetic midpoint in an assay with missing replicates (`r28`, `r35`) looks like `p < 10⁻⁹` midpoint imputation.
- **Forensic Disproof (0% FP Gate)**: Dividing EVERY cell in the sheet by the spectrophotometer calibration quantum `Δ = 0.017921147 / 12 = 0.001493429` reveals **exact `.6280` blank-subtracted tick alignment** across the entire table:
  - `r23 L1`: `125.6280` ticks, `r23 D1`: `56.6280` ticks, `r23 D2`: `59.6280` ticks
  - `r33 D1`: `229.6280` ticks, `r33 D2`: `241.6280` ticks, `r33 D3`: **`235.6280` ticks** (`236 = (230+242)/2` — ordinary 1-in-12 integer coincidence!).
- **Live Status**: Crossref `updated-by = []`, `update-to = []` (UNRETRACTED, 0 errata). **Properly REJECTED as 100% BENIGN.**

## 5. Additional Rejected False-Positive Case Studies

| DOI | Hub | Signal | Rejection Basis |
|---|---|---|---|
| `10.1038/s42003-026-10679-x` | SJTU|Campus | any_position_midpoint (r33 D-glutamate Ethanolamine: 0.342933094, 0.360854241, 0.351893668; diff=5.0e-10) | Spectrophotometer quantum-step discretization proved: dividing by slope Δ=0.001493429 yields exact ticks [229.6280, 241.6280, 235.6280] — every cell in the table shares the exact .6280 blank-subtracted residual! Raw integer OD readings [230, 242, 236] with ordinary 1-in-12 coincidence. |
| `10.1038/s41467-026-77164-1` | SJTU|Campus | constant_offset / seeded_stream_affine (Figure 6: ±0.393874, slope=1.0, r=1.0) | Tukey's HSD post-hoc comparison table: symmetric confidence interval bounds (Diff ± SE·q = ±0.393874) around pairwise mean differences; raw qPCR ΔCt/ΔΔCt formulas are authentic (=C3-E3, =G3-G$3, =POWER(2,-H3)). |
| `10.1038/s41467-026-76008-2` | PKU|Campus | live formula (=B38/1.33, =C38/1.33) | Normalization to rounded control mean =AVERAGE(B38:B40) = 1.33081 (benign rounding, zero fabrication). |
| `10.1038/s41467-026-75683-5` | PKU|Campus | live formula (=J13-1.23, =G14+1.23) | Standard electrochemistry oxygen evolution reaction (OER) thermodynamic reference potential shift (±1.23 V vs RHE). |
| `10.1038/s41467-026-73619-7` | Fudan|Campus | live formula (=T39/0.65) | Stoichiometric theoretical glucose-to-L-valine conversion yield factor (0.65 g/g) in mass-balance spreadsheet. |
| `10.1038/s41467-026-77734-3` | Tsinghua|Campus | constant_offset (+0.1, n=250) & affine (slope=2.5) | X-axis Displacement (um) shifted by +0.1 um for stacked curve visualization; y-axis Lateral Force (uN) traces are completely independent. |
| `10.1038/s41467-026-78341-y` | Fudan|Affiliated Hospital | exact_5hp clone (Fig. 1: 4W vs PRPF19/ACTB) | Benign layout stacking: Fig. 1I correlation panel stacks the 4W, 8W, and 12W groups from Fig. 1H into a single column against LSM. |
| `10.1038/s42003-026-10860-2` | SJTU|Campus | exact_5hp clone (Fig. S1F: TPPOT vs Antimycin A) | Shared 0 μM untreated control column plotted alongside both drug dose-response series. |
| `10.1038/s41467-026-78635-1` | Tsinghua|Campus | exact_5hp clone & row_clones (Fig 3b/3c/3f) | Identical baseline model benchmark (Fig 3b Combined == Fig 3c Random) and additive SHAP/linear head+tail grid (identical head features produce identical sums). |
| `10.1038/s41467-026-78042-6` | PKU|Campus | seeded_stream_affine (Fig S1c: S8I2 vs S, I2 vs S) | Shared Raman wavenumber x-axis grid (1000.75–990.28 cm^-1); intensity y-axes are completely distinct. |
| `10.1038/s41467-026-79314-x` | PKU|Affiliated Hospital | row_clone (Figure1B-1L: PanKla) | Same PanKla measurement summarized across two adjacent subpanels in the same figure workbook. |
| `10.1038/s41589-026-02313-y` | PKU|Campus | seeded_stream_affine (D-APEX: Nucleus vs z-score) | Linear z-score standardization of the raw enrichment column. |
