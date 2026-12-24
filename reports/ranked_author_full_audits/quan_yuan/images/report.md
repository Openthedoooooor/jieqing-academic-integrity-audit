# Full-Career Legal OA Image Forensics Audit — Quan Yuan (Rank #19, Batch 4)

- **Subject**: Quan Yuan (袁泉), West China Hospital of Stomatology, Sichuan University
- **Identifiers**: ORCID `0000-0002-2836-1081` | OpenAlex `A5045136980`
- **Audit Date**: `2026-12-24`
- **Access Policy**: Strictly legal OA only (anonymous AWS S3 `pmc-oa-opendata` + direct HTTP-200 OA publisher PDFs; zero paywall/403 bypassing)

## Executive Verdict

- **Unresolved / Newly Discovered L1 Cross-Treatment Image Fabrication**: **0**
- **Confirmed L1 Cross-Treatment Image Duplication — ALREADY CORRECTED**: **1 paper** (`10.15252/embj.201899398`, `PMC6187217`, corrected in 2020 via `10.15252/embj.2020105578`, `PMC7560212`)
- **Qualified L2 Undisclosed Control Reuse**: **0**
- **Clean Papers in Validated OA Image Corpus**: **93 / 94**

Our blind RootSIFT + RANSAC + NCC + Inferno diffmap pipeline independently rediscovered the exact cross-treatment image duplication between **Figure 6I** and **Figure 7F** in *The EMBO Journal* (2018), serving as an in-corpus positive control validating detection sensitivity. Cross-checking published correction notices confirmed that this duplication was formally corrected in 2020.

## 1. Bibliography Disambiguation & Legal OA Acquisition

| Metric | Count |
|---|---:|
| Raw records harvested (OpenAlex + Europe PMC) | 811 |
| Unique merged records | 316 |
| Homonyms / unrelated records purged | 61 |
| Notice records separated (0 retracted, 0 EoC, 6 errata/corrections) | 6 |
| Kept main papers (`2002–2026`) | 249 |
| Legal OA targets attempted | 133 |
| OA PDFs downloaded (0 open errors) | 99 |
| — via AWS S3 `pmc-oa-opendata` | 42 |
| — via direct Nature HTTP-200 | 35 |
| — via direct JCI HTTP-200 | 2 |
| — via other direct HTTP-200 OA | 20 |
| OA PDFs yielding valid atomic sub-panels | 94 |

All four prior-screen flagged papers were legally acquired and scanned:
- `10.1002/advs.202308786` (`PMC11234428`, S3 `pmc-oa-opendata`)
- `10.1002/advs.202407346` (`PMC11653653`, S3 `pmc-oa-opendata`)
- `10.1038/s41467-020-19360-1` (direct Nature OA)
- `10.1172/jci177220` (direct JCI OA)

## 2. Sub-Panel Extraction & Geometric Matching

| Metric | Count |
|---|---:|
| Raw embedded raster images scanned | 1,638 |
| Atomic sub-panels extracted | 6,535 |
| Boilerplate panels purged (MD5/dHash >= 4 papers) | 19 |
| Valid atomic sub-panels indexed | 6,516 |
| Panels with RootSIFT descriptors | 6,377 |
| Intra-paper pairs verified (42 exhaustive + 51 BoVW-shortlisted) | 20,000 |
| Cross-paper pairs verified (BoVW/FLANN top-K, cap `2,000`) | 2,000 |
| Raw CV geometric hits (`orig` + `hflip` + rotation-invariant) | 1,470 |
| — `intra_same_page` | 920 |
| — `intra_cross_page` | 503 |
| — `cross_paper` | 47 |
| Compact 300-DPI Inferno diffmap plates rendered | 24 (`1.69 MB`) |

## 3. Verified Finding (Corrected Positive Control)

### `QY-IMG-01` — `10.15252/embj.201899398` (`PMC6187217`, *The EMBO Journal*, 2018)
- **Title**: *Ubiquitin-specific protease USP34 controls osteogenic differentiation and bone formation by regulating BMP2 signaling*
- **Role**: Quan Yuan is corresponding author.
- **Finding**: Both the **ALP (blue)** and **ARS (red)** well-strip photographs from **Figure 6I (p.10)** (first three wells: `Usp34f/f + Ad-GFP`, `Prx1-Cre;Usp34f/f + Ad-GFP`, `Prx1-Cre;Usp34f/f + Ad-Smad1`) were reused with slight exposure/brightness shift in **Figure 7F (p.12)** representing a different experimental intervention (`Usp34f/f + siCtrl`, `Prx1-Cre;Usp34f/f + siCtrl`, `Prx1-Cre;Usp34f/f + siSmurf1`), alongside distinct quantitative bar graphs in Figs. 6J–K vs. 7G–H:
  - **ALP well strip** (`plate_11_intra_cross_page_in177_ncc98.jpg`): **177/187 RANSAC inliers** (ratio `0.95`), **NCC `0.976`**, overlap `0.98`, scale `0.94x`.
  - **ARS well strip** (`plate_13_intra_cross_page_in104_ncc97.jpg`): **104/113 RANSAC inliers** (ratio `0.92`), **NCC `0.973`**, overlap `0.99`, scale `0.94x`.
- **Attribution / Correction Status**: **ALREADY CORRECTED** in *The EMBO Journal* (2020) Corrigendum `10.15252/embj.2020105578` (`PMC7560212`), which replaced Figure 7F (and separately corrected Figure 6M).
- **Evidence**: `plates/plate_11_intra_cross_page_in177_ncc98.jpg`, `plates/plate_13_intra_cross_page_in104_ncc97.jpg`, `context/PMC6187217_p10.jpg`, `context/PMC6187217_p12.jpg`.

## 4. Visual Inspection Summary of All Other Plates (0% False Positives)

Every single rendered plate (`24/24`) plus `3` extra context/cross-paper images was visually inspected:
- **9 plates** (`plate_01`–`03`, `05`–`10`): Wiley *Advanced Science* p.2 masthead glyphs (`DVA`, `S`, `C`) → publisher boilerplate.
- **1 plate** (`plate_04`): PLOS Crossmark "Check for updates" badge → publisher boilerplate.
- **2 images** (`plate_12`, `context/extra_cross_srep08304_vs_pone0095689.jpg`): experimental timeline schematic diagrams → benign schematic template.
- **5 plates** (`plate_14`–`18`): repeated text labels (`DLD1 shCtrl/shANGPTL4`, `Blank/TDBS`, `ALKBH1`, `Control`) → text false positive.
- **4 plates** (`plate_19`–`22`, `10.1002/advs.202308786`): paired unshaded vs. red-annotated 3D micro-CT periodontal bone-loss renders → benign intentional overlay.
- **2 plates** (`plate_23`–`24`, `10.1126/sciadv.adl6343`): paired scRNA-seq UMAP layers on p.2 → benign duplicate PDF layer.

No unresolved image fabrication or undisclosed control reuse was found among the remaining 93 OA papers with valid extracted sub-panels.
