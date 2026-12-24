# Modality 3: Legal OA Image Forensics Report — Rank 119: Qian Li

- **Author**: Qian Li (Xuzhou Medical University / Shanghai Jiao Tong University School of Medicine)
- **ORCID**: `0000-0003-1300-3377`
- **OpenAlex Note**: `A5100340653` is heavily polluted by homonyms (`405` works across unrelated institutions including Hebei, Nanchang, Jishou, Tianjin, Texas A&M, etc.). Disambiguation was strictly anchored on the verified **ORCID `0000-0003-1300-3377`** career timeline (USTC 2000–2004 → SIBCB 2004–2010 → Harvard Medical School 2011–2016 → SJTU School of Medicine 2016–present / Xuzhou Medical University) and verified seed co-author network.
- **Seed Papers**:
  - `10.1038/s41467-021-23823-4` (*Nature Communications* 2021, `PMC8213717`) — **fully screened** (`8` native figs, `38` sub-panels)
  - `10.1038/s41467-025-66051-w` (*Nature Communications* 2025, `PMC12700886`) — **fully screened** (`7` native figs, `41` sub-panels)
- **Audit Date**: `2026-12-24`

## Overall Verdict
**CLEAN** — **`0` unexplained L1/L2/L3 image integrity defects** across all **16/16 available legal OA papers** (`126` native-resolution figures, `556` segmented atomic sub-panels, `10,634` intra-paper pairs checked, `147,696` cross-paper pairs screened Stage 1), with **`0` Crossref retractions, expressions of concern, or errata/corrections** across all 16 screened papers.

## Clean Denominators & Homonym Firewall
| Metric | Total | `pre-2022` | `2022–2026` | `last/corr` | `first` | `middle` | `unknown` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rejected homonyms | **47** | — | — | — | — | — | — |
| Verified corpus (`ORCID` + `EuropePMC`) | **41** | 20 | 21 | 10 | 5 | 24 | 2 |
| Verified with PMCID | **20** | 12 | 8 | 4 | 4 | 12 | 0 |
| Legal OA S3 figures harvested & screened | **16** | 8 | 8 | 3 | 1 | 12 | 0 |
| Non-OA / unavailable on S3 | **4** | 4 | 0 | 1 | 3 | 0 | 0 |

*Unavailable / non-OA PMCIDs*: `PMC11449014` (`isOA=N`), `PMC4317791` (`isOA=N`), `PMC3543494` (`isOA=N`), `PMC2963385` (`isOA=N` / absent from S3 bucket).

## 2-Stage CV Screening Summary
- **Feature extraction**: `544 / 556` panels extracted (RootSIFT + 4-orientation dihedral dHash + interior crop), `12` skipped low-texture.
- **Pairs screened**: `10,634` exhaustive intra-paper pairs; `147,696` cross-paper Stage 1 pairs (`200` checked Stage 2).
- **CV candidates (`score >= threshold`, `inliers >= 18`, `hp_ncc >= 0.35 or raw_ncc >= 0.65`)**: **54 total**
  - `intra_figure`: **37**
  - `intra_paper_cross_fig`: **17**
  - `cross_paper`: **0**
- **High-resolution local `read_file` visual gate**: **30 plates inspected** (`26` primary plates covering all `17` `intra_paper_cross_fig` + top `9` `intra_figure`, plus `4` extra spot-check plates for lower-ranked `intra_figure` microscopy/Hi-C/adhesion panels).

## Visual Gate Breakdown (30/30 Clean)
- **`CLEAN_INTENTIONAL` (7 pairs)**:
  - **Plate 06 (`PMC8051947`, *eLife* 2021)**: `elife-67170-fig1_s4` vs `fig7_s0` — explicitly disclosed shared WT (N2) control in JATS Figure 7 caption: *"The data for wild type (N2) is the same as in Figure 1H–J."*
  - **Plates 20, 21, 27** (`PMC3800207`, `PMC8213717`, `PMC6499762`): single-channel fluorescence vs multi-channel merged image of the same tissue section.
  - **Plates 15, 24** (`PMC4704490`): shared single-cell PCA coordinate embedding displaying distinct marker gene overlays.
  - **Spot-check 29** (`PMC12700886`, *Nat Commun* 2025 seed): raw Hi-C contact matrix (`Trim66 +/-` vs `-/-`) alongside its log2-ratio differential heatmap.
- **`CLEAN_FP` (23 pairs)**: shared plot/axis templates, bar/dose-response charts with distinct values, distinct spike raster plots, distinct axon fluorescence puncta (`Plate 25`), distinct dendritic spine panels (`Spot-check 30`), shared mouse/GPCR schematics, phylogenetic legend text, and one subpanel split-overlap artifact (`Plate 18`).

## Live Crossref Retraction / Erratum Check
All **16/16** screened papers returned **`clean`** (no retraction, expression of concern, or correction notice).

## Artifacts
- `summary.json`, `image_verdicts.json`, `report.md`, `corpus_summary.json`, `download_summary.json`, `cv_summary.json`, `plate_manifest.json`
- `plates/` (`30` compact JPGs, `<=195 KB` each)
