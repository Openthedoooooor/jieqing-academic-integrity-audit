# M32: Blinded Global PDF-Vector Curve & Spectra Duplication Benchmark (CN vs US/EU)

## Executive Summary
- **Cohort**: `N = 199` strictly blinded 2023–2026 OA vector-PDF papers (**100 Mainland China** vs **99 US/EU**), 1:1 journal- and domain-matched across *Nature Communications*, *Genome Medicine*, *Communications Biology*, *Nature Medicine*, and *Cell Discovery* (**zero pre-subtraction**).
- **Key Methodological Discovery**: Direct legal OA publisher PDFs (`nature.com` / `link.springer.com`) preserve embedded vector curves at **64–77% yield**, whereas PMC OA S3 PDFs rasterize ~88% of *Nature Communications* figures (`64/73` had 0 vector curves).
- **Vector Coverage**: Extracted and pairwise-compared **`10,231`** non-trivial vector curves across all `199/199` PDFs (`321` raw candidate pairs across `77` papers; `59` Tier-A papers visually inspected via 300-DPI blinded contact sheets).
- **Confirmed L1/L2 Curve/Spectra Duplications (post 300-DPI blinded visual verification)**:
  - **Mainland China**: **`0 / 100 (0.0%)`** (`verified_new_hits.csv`)
  - **US/EU Control**: **`0 / 99 (0.0%)`** (`international_control_hits.csv`)
  - **Fisher Exact Test (two-sided, CN vs US/EU)**: **`p = 1.0000`**

## Pre- vs Post-Visual-Verification Comparison (Fisher Exact Tests)
| Metric | Mainland China | US/EU | Odds Ratio | Two-Sided Fisher `p` |
| :--- | :---: | :---: | :---: | :---: |
| Raw vector-match candidates (`r >= 0.9999`, `rms <= 0.015`) | 33/100 (33.0%) | 44/99 (44.4%) | 0.616 | 0.1105 |
| Tier-A complex candidates (all visually inspected at 300 DPI) | 22/100 (22.0%) | 37/99 (37.4%) | 0.473 | 0.0202 |
| **Confirmed L1** (after 300-DPI visual verification) | **0/100 (0.0%)** | **0/99 (0.0%)** | nan | **1.0000** |
| **Confirmed L1+L2** (after 300-DPI visual verification) | **0/100 (0.0%)** | **0/99 (0.0%)** | nan | **1.0000** |

## Exact Denominators by Region × Domain
| Region | Domain | Papers | Vector Curves | Raw Flagged | Tier-A Inspected | Confirmed L1/L2 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Mainland China | Biomaterials/Nanomed/Curves | 15 | 555 | 6 (40.0%) | 4 | 0 |
| Mainland China | Biomaterials/Nanomedicine | 25 | 914 | 9 (36.0%) | 7 | 0 |
| Mainland China | Clinical Survival-ROC | 30 | 1736 | 10 (33.3%) | 6 | 0 |
| Mainland China | Electrochemistry/Catalysis | 30 | 2029 | 8 (26.7%) | 5 | 0 |
| US/EU | Biomaterials/Nanomed/Curves | 14 | 380 | 5 (35.7%) | 4 | 0 |
| US/EU | Biomaterials/Nanomedicine | 25 | 1734 | 14 (56.0%) | 11 | 0 |
| US/EU | Clinical Survival-ROC | 30 | 1009 | 10 (33.3%) | 8 | 0 |
| US/EU | Electrochemistry/Catalysis | 30 | 1874 | 15 (50.0%) | 14 | 0 |

## Benign-Trap Deep-Verification Audit (All 5 Experimental-Curve Candidates Ruled Out, 0% FP)
| Blind ID | Region | Journal | Domain | DOI | Proof JPG | Adjudication Reason |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M32-182` | Mainland China | *Nature Communications* | Biomaterials/Nanomedicine | `10.1038/s41467-026-75580-x` | `proofs/M32-182_p01_zoom.jpg` | Shared reference curve (Ir1-LSF EXAFS R-space re-plotted as baseline in Fig. 2d & e) |
| `M32-073` | Mainland China | *Nature Communications* | Electrochemistry/Catalysis | `10.1038/s41467-026-78041-7` | `proofs/M32-073_p01_zoom.jpg` | Distinct EIS/DRT deconvolution peaks (tau1 peak at x=0.563 vs 0.468; std(diff_x_norm)=0.028) |
| `M32-014` | Mainland China | *Nature Communications* | Electrochemistry/Catalysis | `10.1038/s41467-026-78002-0` | `proofs/M32-014_p01_zoom.jpg` | Textbook AC sinusoidal V(t)/I(t) waveforms in circuit schematic (Fig. 1B/C Node M) |
| `M32-032` | US/EU | *Nature Communications* | Biomaterials/Nanomedicine | `10.1038/s41467-026-78911-0` | `proofs/M32-032_p01_zoom.jpg` | Shared reference curve (Phase III Achilles-Hes7 intensity re-plotted in panel l) |
| `M32-008` | US/EU | *Nature Communications* | Biomaterials/Nanomedicine | `10.1038/s41467-026-76578-1` | `proofs/M32-008_p01_zoom.jpg` | Shared reference curve (DNA SD/MFI, n=37 cells, plotted vs Roundness & BF SD) |
