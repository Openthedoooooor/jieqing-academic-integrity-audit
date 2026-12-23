# Wave M30: 7th-Modality International Control — Blinded Visual Image Forensics Benchmark (`2023–2026`)

## Executive Summary

Wave **M30** closes the final **7th-modality international control** (Visual Image Forensics: Western blot, microscopy, transwell/wound-healing, fluorescence, flow cytometry) using a **strictly zero-pre-subtraction, 1:1 journal-matched, strictly blinded** randomized sample (`seed=20261227`) of **`N = 120`** `2023–2026` high-impact oncology OA papers from AWS S3 `pmc-oa-opendata`:

- **Mainland China**: `60` papers (`465` figures, `7.75` figs/paper) — **`L1 = 0/60 (0.0%, 95% Wilson CI [0.00%, 6.02%])`**, **`L2 = 0/60`**
- **US/EU (+UK/CH)**: `60` papers (`467` figures, `7.78` figs/paper) — **`L1 = 0/60 (0.0%, 95% Wilson CI [0.00%, 6.02%])`**, **`L2 = 0/60`**
- **Two-sided Fisher exact test**: **`p = 1.000`** (`L1` and `L1+L2`)
- **Blind-lock SHA-256**: `4166c22a7cf69b708b92978fb9204fe4a727cc14e74917292107bce5ddcdd6f7` (`blind_grades_locked.json`, locked strictly before reading `manifest_region_key.json`)
- **Post-hoc `master` overlap (ZERO pre-subtraction)**: `0/60` Mainland China, `0/60` US/EU.

## Key Scientific Interpretation

Under the exact same tight-grid atomic slicer + RootSIFT/SGEMM + USAC_MAGSAC + D4 dihedral intra-paper pipeline proven across our flagship image-forensics waves (`BH-4`, `W6`), **600,616 exhaustive intra-paper tile pairs** across **9,829 atomic tiles** yielded **zero confirmed intra-paper image duplications** in either arm across modern `2023–2026` Springer Nature/BMC oncology OA journals (`Cell Death & Disease`, `JECCR`, `Oncogene`, `Molecular Cancer`).

This mirrors our elite-journal firewall findings (M17/M18/M26) and reflects effective modern pre-publication automated image-screening pipelines (e.g., ImageTwin/Proofig-class checks). Notably, even **raw algorithmic false-positive trigger rates** showed no statistically significant regional difference:

| Metric | Mainland China (`n=60`) | US/EU+UK/CH (`n=60`) | Two-sided Fisher `p` |
|---|---:|---:|---:|
| Total high-res figures harvested | 465 (`7.75`/paper) | 467 (`7.78`/paper) | — |
| Confirmed `L1` duplications | `0` (`0.0%`, CI `[0.00%, 6.02%]`) | `0` (`0.0%`, CI `[0.00%, 6.02%]`) | `1.0000` |
| Confirmed `L2` concerns | `0` (`0.0%`) | `0` (`0.0%`) | `1.0000` |
| Papers with ≥1 raw non-aligned candidate | `31/60` (`51.7%`, `83` cands) | `24/60` (`40.0%`, `64` cands) | `0.2716` |
| Papers with ≥1 cross-figure (`B_diff_fig`) candidate | `7/60` (`11.7%`, `11` cands) | `4/60` (`6.7%`, `7` cands) | `0.5289` |
| Post-hoc overlap with local `master` | `0/60` | `0/60` | — |

## Per-Journal Matched Breakdown

| Journal | CN `n` (Figs) | CN `L1/L2` | CN Raw-Cand Papers | US/EU `n` (Figs) | US/EU `L1/L2` | US/EU Raw-Cand Papers |
|---|---:|---:|---:|---:|---:|---:|
| `Cell Death & Disease` | 25 (198) | 0 / 0 | 15 | 25 (203) | 0 / 0 | 12 |
| `J Exp Clin Cancer Res` | 15 (122) | 0 / 0 | 7 | 15 (114) | 0 / 0 | 4 |
| `Molecular Cancer` | 10 (69) | 0 / 0 | 4 | 10 (68) | 0 / 0 | 7 |
| `Oncogene` | 10 (76) | 0 / 0 | 5 | 10 (82) | 0 / 0 | 1 |
| **Total** | **60 (465)** | **0 / 0** | **31** | **60 (467)** | **0 / 0** | **24** |

## Pipeline & `0.0% FP` Visual Verification Summary

- **Compute**: R1 (`max_workers=6`, zero local heavy compute).
- **Discovery & Harvest**: `1,249.3s` (`932` AWS S3 high-res figures; multi-region CN+US/EU co-corresponding papers excluded only; **zero pre-subtraction** of `master` or `audit.science`).
- **Tile Extraction**: `9,829` tight-grid atomic tiles (`photo_microscopy`: 4,894; `wb_membrane`: 2,100; `fluorescence_rgb`: 1,542; `facs`: 1,293).
- **Exhaustive Matching**: `600,616` intra-paper tile pairs → `363` raw hits (`216` aligned split-channel fluor suppressed; `18` `B_diff_fig`; `4` `C_flipped_rot`; `23` `E_nonaligned_fluor`; `102` `D_samefig_nonfluor`).
- **Blind Visual Screening**: ALL `45` priority candidates + top `40` `D_samefig_nonfluor` + `20` remaining high-NCC/WB/FACS candidates (`105` total cards) + `10` full-resolution zoomed plates inspected strictly blind prior to locking `blind_grades_locked.json`.
- **Representative `0.0% FP` Gate Proof Plates (`evidence/*.jpg`)**:
  - `fp_gate_C009_M30-072.jpg`: `TSP50/GAPDH` text/MW template match; blot bands completely distinct.
  - `fp_gate_C006_M30-092.jpg`: Adjacent retinal sections (`S-opsin/PNA` vs `M-opsin/PNA`), distinct staining.
  - `fp_gate_C059_M30-008.jpg`: `MDA-MB-231` vs `HEK293T` IP/WCL label-template match; distinct bands.
  - `fp_gate_C064_M30-111.jpg`: Fig 4B vs Fig 4C `RBMS3/GAPDH` label match; distinct band shapes.
  - `fp_gate_C146_M30-044.jpg`: Wound healing `shRNA1` vs `shRNA3`; distinct scratch gaps and 24h fields.

## Caveats & Scope

1. This benchmark tests **intra-paper raw image duplication** in **modern (`2023–2026`) high-impact OA oncology journals**; it does not evaluate pre-2020 legacy archives, lower-tier journals, cross-paper/paper-mill reuse, or heavy splicing/inpainting below SIFT/RANSAC threshold.
2. At `n = 60` per arm, the exact 95% Wilson upper bound is `6.02%` per arm; detecting small regional differences below ~6% requires a larger cohort or pre-2020 historical journals.
