# Modality 3 Legal OA Image Forensics Report — Rank 136 (`overall_rank 138`): Yang Hou (侯阳)

- **Institution**: College of Chemical and Biological Engineering, Zhejiang University (ZJU)
- **ORCID**: `0000-0001-9795-8503` | **OpenAlex**: `A5074169832`
- **Seed DOIs**: `10.1038/s41467-025-62290-z` (`PMC12307728`), `10.1038/s41467-026-73899-z` (`PMC13396357`)
- **Overall Image Forensics Verdict**: **CLEAN** (`0` L1 / `0` L2 / `0` L3 flags; `0` retractions; `0` expressions of concern)

## 1. Strict Homonym Firewall Summary
To prevent contamination from the high-volume radiology/medical-imaging homonym (`Yang Hou`, Shengjing Hospital / China Medical University), every EuropePMC candidate was screened with exact author-name matching, ORCID anchoring (`0000-0001-9795-8503`), career-era affiliation verification (ZJU / TU Dresden / UW-Milwaukee), and electrocatalysis/materials domain validation:

| Metric | Count |
| --- | ---: |
| Unique EuropePMC candidates screened | 289 |
| **Rejected homonyms / non-matches** | **123** |
| — Shengjing Hospital / China Medical Univ / radiology | **87** |
| — Other non-matching affiliations | 27 |
| — Non-exact author name | 8 |
| — Ambiguous ZJU domain | 1 |
| **Accepted verified Yang Hou papers** | **166** |
| Accepted with PMCID (`ZJU`: 37, `TU_Dresden`: 3, `UW_Milwaukee`: 3) | **43** |

> Note: OpenAlex author `A5074169832` confirmed (`orcid=0000-0001-9795-8503`, `works=549`, `cited_by_count=40,732`), though bulk `/works` pagination hit the shared-IP HTTP 429 daily quota. All corpus disambiguation and notice checks therefore ran against EuropePMC, NCBI PubMed EFetch, Crossref, and AWS S3 `pmc-oa-opendata`.

## 2. Legal OA S3 Harvest & 2-Stage CV Screening
- **Source**: `pmc-oa-opendata.s3.amazonaws.com` (`OMP_NUM_THREADS=4`, 4 workers, `timeout<=25s`)
- **Harvested**: **39 / 43** PMCID papers yielded **289 native-resolution figures** -> **1,121 split sub-panels** (4 unavailable: `PMC13452494`, `PMC13452563`, `PMC7787988`, and text-only erratum `PMC7770925`).
- **Feature Extraction**: **1,106** panels extracted (`15` low-texture skipped).
- **Comparisons Executed**:
  - **19,379** exhaustive intra-paper pairs checked
  - **611,065** cross-paper pairs screened via Stage 1 vectorized dihedral dHash + HP-NCC (**261** forwarded to Stage 2 RootSIFT + RANSAC Homography)
- **Raw CV Hits**: **157** (`0` cross-paper, `14` intra-paper cross-figure, `143` intra-figure; `156` `translation_or_scale`, `1` `rot180`). Most intra-figure hits arose from shared neural-network grid templates (`PMC11873848`) and shared LSV/XRD/XPS plot axes.

## 3. Live PubMed & Crossref Notice Check
- Checked all **43** verified PMIDs + both seed DOIs:
  - **0 retractions**, **0 expressions of concern**.
  - Both seed DOIs (`10.1038/s41467-025-62290-z`, `10.1038/s41467-026-73899-z`): `updated_by=0`, `update_to=0`.
  - **1 published erratum**: `PMC7770925` (`10.1007/s40820-020-00463-9`, PMID `34138124`) correcting `PMC7770888` (`10.1007/s40820-020-00443-z`, *Nano-Micro Letters* 2020). Full XML inspection confirmed this is a **trivial author-name spelling correction** (`Xilin Wu` -> `Xi-Lin Wu`), with no figure or data change.

## 4. Mandatory High-Resolution Visual Gate (`read_file`, 17 / 17 Plates)
All 17 priority comparison plates (side-by-side + CLAHE + 4x Inferno `|Warp(A)-B|` diffmaps) covering the highest-scoring cross-figure hits, the sole `rot180` hit, all TEM/SEM/EDS/schematic pairs, and both seed papers were inspected locally at high resolution:

| Plate | PMCID | Pair Type | Score | Category | Verdict |
| --- | --- | --- | ---: | --- | --- |
| `p01` | `PMC11468691` | `intra_paper_cross_fig` | 0.934 | TOC graphical abstract reuse of Fig. 5 schematic | BENIGN |
| `p02` | `PMC5859183` | `intra_paper_cross_fig` | 0.505 | 3D conceptual schematic zoom (Fig. 1 vs Fig. 6) | BENIGN |
| `p03` | `PMC8457198` | `intra_figure` (`rot180`) | 0.754 | DFT symmetric polymer molecular structure (`pDTT`) | BENIGN |
| `p04` | `PMC6437202` | `intra_figure` | 0.770 | DFT Bader-charge slab model (Ni-N4 vs Ni-N3S) | BENIGN |
| `p05` | `PMC6437202` | `intra_figure` | 0.741 | DFT Bader-charge slab model (distinct S-doping) | BENIGN |
| `p06` | `PMC6437202` | `intra_figure` | 0.629 | DFT Bader-charge edge-doped graphene model | BENIGN |
| `p07` | `PMC8187525` | `intra_figure` | 0.841 | Subpanel-splitter overlap on synthesis schematic | BENIGN |
| `p08` | `PMC8187525` | `intra_figure` | 0.687 | Legitimate same-FOV EDS mapping (single vs mixed) | BENIGN |
| `p09` | `PMC7770871` | `intra_figure` | 0.670 | Subpanel-splitter overlap on selenization schematic | BENIGN |
| `p10` | `PMC12165077` | `intra_figure` | 0.658 | DFT heterostructure slab vs reaction intermediates | BENIGN |
| `p11` | `PMC11873848` | `intra_figure` | 0.722 | ML metric heatmaps (distinct numerical values) | BENIGN |
| `p12` | `PMC13824453` | `intra_figure` | 0.612 | Legitimate same-FOV EDS elemental maps (Fe vs C) | BENIGN |
| `p13` | `PMC9617936` | `intra_figure` | 0.608 | In-situ Raman contour plots (distinct decay) | BENIGN |
| `p14` | `PMC13396357` | `intra_figure` | 0.904 | Seed paper DFT `-COHP` (`-2.54` vs `-3.16 eV`) | BENIGN |
| `p15` | `PMC6199120` | `intra_figure` | 0.428 | 3D schematic (TiO2 film before/after heat treatment) | BENIGN |
| `p16` | `PMC12307728` | `intra_figure` | 0.475 | Seed paper plots (`j` vs `FE_H2O2`, shared legend) | BENIGN |
| `p17` | `PMC13221956` | `intra_figure` | 0.563 | Bar chart vs `C_dl` fit plot (shared legend) | BENIGN |

## 5. Conclusion
Across 39 legally harvested Open Access papers (289 native figures, 1,121 split sub-panels, 630,444 total screened pairs), **no image duplication, splicing, cloning, or anomalous reuse** was found for Yang Hou (`侯阳`, ZJU).
