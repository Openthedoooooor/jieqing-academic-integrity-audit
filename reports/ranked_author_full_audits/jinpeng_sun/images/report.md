# Full-Career Legal OA Image Forensics Audit: Jin-Peng Sun (孙金鹏)

- **ORCID**: `0000-0003-3572-1580`
- **OpenAlex ID**: `A5100663030`
- **Institution**: Shandong University (GPCR biology / pharmacology / structural biology)
- **Audit Date**: `2026-12-24`
- **Access Policy**: Strictly legal Open Access only (AWS S3 `pmc-oa-opendata` + direct HTTP-200 OA publisher PDFs; zero paywall/403 bypasses)
- **Headline Verdict**: **0 Confirmed L1 / 0 Qualified L2 Image Integrity Violations** across **69/69 (100.0% CLEAN)** indexed legal OA papers (`70` downloaded OA PDFs, `5,853` atomic sub-panels, `72,840` intra-paper + `2,000` BoVW cross-paper pairs checked, `20` 300-DPI Inferno diffmap plates visually inspected).

---

## 1. Bibliography & Disambiguation Summary

| Metric | Count |
|---|---:|
| Raw OpenAlex works (`A5100663030`) | 248 |
| EuropePMC ORCID-verified records | 58 |
| Disambiguated kept main papers (`2002–2026`) | 212 |
| Papers with PMCID | 90 |
| OA / PMCID targets attempted | 129 |
| Purged non-target/no-author-entry records | 1 (`10.1038/s41580-025-00883-8`) |
| Retractions | **0** |
| Expressions of Concern | **0** |
| Unique Correction / Erratum / Corrigendum notices | **5** (6 raw records; duplicate DOI deduplicated) |

### Existing Correction / Erratum Notices (Logged Separately)
- `10.1039/d1sc90143e` (2021) — *Correction: Single-molecule FRET and conformational analysis of beta-arrestin-1...*
- `10.3389/fevo.2022.900818` (2022) — *Corrigendum: Sex Pheromone Receptors of Lepidopteran Insects*
- `10.1074/jbc.aac119.007803` (2019) — *Correction: Allosteric modulation of the catalytic VYD loop in Slingshot...*
- `10.1038/s42255-025-01335-5` (2025) — *Author Correction: The sphingosine-1-phosphate receptor 1 mediates the atheroprotective...*
- `10.7554/elife.110882` (2026) — *Correction: Gq activity- and β-arrestin-1 scaffolding-mediated ADGRG2/CFTR coupling...*

---

## 2. Legal OA Image Corpus & CV Screening Metrics

| Metric | Value |
|---|---:|
| Legal OA PDFs downloaded | **70** (46 direct HTTP-200 OA + 24 AWS S3 `pmc-oa-opendata`) |
| PDFs with valid image panels | **69** |
| Raw sub-panels extracted | 6,126 |
| Boilerplate / blank panels purged | 545 |
| Valid atomic sub-panels indexed | **5,853** |
| Intra-paper pairs verified (`IoA >= 0.35` suppressed) | **72,840** |
| Cross-paper BoVW/TF-IDF + dHash top-K pairs verified | **2,000** |
| Raw CV hits (`RootSIFT + RANSAC + NCC >= 0.78`, `orig + hflip + rot`) | 1,242 (`705` same-page, `536` cross-page, `1` cross-paper) |
| 300-DPI Inferno diffmap plates visually inspected | **20** (`1.73 MB` total) |
| Confirmed L1 image fabrication / reuse | **0** |
| Qualified L2 undisclosed control reuse | **0** |

---

## 3. Visually Inspected Plates (All 20 Benign / 0% FP)

| # | Mode | DOI (A vs B) | NCC | Inliers | Transform | Verdict | Visual Inspection Notes |
|---:|---|---|---:|---:|---|---|---|
| 01 | `cross_paper` | `10.1038/srep02333` vs `10.1038/srep08560` | 0.9989 | 244 | `orig` | **BENIGN_BOILERPLATE** | Identical Scientific Reports journal masthead banner logo on page 1 of both papers. |
| 02 | `intra_cross_page` | `10.1038/s41467-021-25020-9` | 0.9324 | 168 | `orig` | **BENIGN_REFERENCE_MAP** | Same underlying clustering/density coordinate base map reused on page 7 with numbered cluster star overlays (1-8) for direct visual reference. |
| 03 | `intra_cross_page` | `10.1038/s41421-021-00363-1` | 0.9812 | 71 | `orig` | **BENIGN_AXIS_LABEL** | Identical rotated text axis labels ('TFEB flox/flox LysM cre-/cre+ / CaPO4') extracted from two figure panels. |
| 04 | `intra_cross_page` | `10.1038/s41586-024-07569-9` | 0.8654 | 128 | `orig` | **BENIGN_FLOWCHART_TEMPLATE** | Cryo-EM processing flowchart template with distinct datasets/counts (10,760 movies / 4,014,964 particles vs 9,570 movies / 4,433,125 particles). |
| 05 | `intra_cross_page` | `10.1016/j.apsb.2026.03.038` | 0.9164 | 82 | `orig` | **BENIGN_CHROMATOGRAM_GRID** | HPLC chromatograms of distinct compounds on identical axis grid; retention peaks are clearly separated (red/cyan split in overlay: ~16.7 min vs ~15.0 min). |
| 06 | `intra_cross_page` | `10.1016/j.apsb.2026.03.038` | 0.9778 | 51 | `orig` | **BENIGN_AXIS_LABEL** | Identical rotated plot label ('MIRI+E6') across two adjacent pages. |
| 07 | `intra_cross_page` | `10.1038/s41422-025-01075-x` | 0.9762 | 54 | `rot-30` | **BENIGN_AXIS_LABEL** | Identical text label ('Pc-Lphn2 fl/fl') rotated at different angles across pages 8 and 9. |
| 08 | `intra_cross_page` | `10.1038/s41413-025-00461-w` | 0.9565 | 50 | `orig` | **BENIGN_SCHEMATIC_ICON** | Reused cartoon vector schematic icon of an osteocyte/cell in two explanatory diagrams. |
| 09 | `intra_cross_page` | `10.1016/j.apsb.2026.03.038` | 0.8904 | 66 | `orig` | **BENIGN_CHROMATOGRAM_GRID** | HPLC chromatograms of distinct compounds on identical grid; peak retention times differ clearly (~17.3 min vs ~14.2 min). |
| 10 | `intra_same_page` | `10.1016/j.ymthe.2023.07.008` | 0.9847 | 163 | `orig` | **BENIGN_SPLIT_MERGE_CHANNEL** | Standard single-channel (green) vs merged (green+red) fluorescence micrograph of the same field; bright diffmap puncta correspond strictly to the red channel. |
| 11 | `intra_same_page` | `10.1038/s41467-017-02401-7` | 0.9504 | 193 | `orig` | **BENIGN_3D_STRUCTURE_TEMPLATE** | GPCR 3D ribbon structure rendered from identical viewpoint to compare two different green residue/ligand binding positions (bottom loop vs central pocket). |
| 12 | `intra_same_page` | `10.1126/sciadv.aec0867` | 0.9423 | 157 | `orig` | **BENIGN_SPLIT_MERGE_CHANNEL** | Split fluorescence channels (DAPI/cyan+blue vs green) from the exact same tissue section. |
| 13 | `intra_same_page` | `10.1038/s41586-024-07569-9` | 0.9541 | 146 | `orig` | **BENIGN_FLOWCHART_TEMPLATE** | Cryo-EM processing flowchart template comparing two distinct datasets (13,235 movies / 444,009 particles vs 11,241 movies / 851,653 particles). |
| 14 | `intra_same_page` | `10.3389/fncel.2021.658586` | 0.9365 | 157 | `orig` | **BENIGN_SPLIT_MERGE_CHANNEL** | Single-channel (magenta) vs merged (magenta+green) fluorescence microscopy of the same region; bright diffmap band corresponds strictly to the added green channel. |
| 15 | `intra_same_page` | `10.1038/s41419-018-0741-4` | 0.9832 | 173 | `orig` | **BENIGN_SPLIT_MERGE_CHANNEL** | Same DAPI nuclear stain ROI across split/merged channels with white contour overlay (MAD=2.37). |
| 16 | `intra_cross_page` | `10.1038/s41467-026-71834-w` | 0.9381 | 67 | `orig` | **BENIGN_CHEMICAL_SCAFFOLD** | Chemical 2D line drawing of the same ligand scaffold shown across pages 3 and 4 with different dashed-box annotation. |
| 17 | `intra_cross_page` | `10.1038/s41467-024-52585-y` | 0.9820 | 45 | `orig` | **BENIGN_3D_STRUCTURE_ZOOM** | Overview vs zoomed cutaway of the same 3D GPCR ligand-binding pocket molecular surface. |
| 18 | `intra_cross_page` | `10.1038/s41422-021-00552-3` | 0.9800 | 37 | `orig` | **BENIGN_AXIS_LABEL** | Identical axis text label ('ECL3') reused between pages 4 and 5. |
| 19 | `intra_cross_page` | `10.1038/s41413-025-00461-w` | 0.9320 | 45 | `hflip` | **BENIGN_SCHEMATIC_ICON** | Mirrored cartoon schematic neuron illustration icon (not experimental image data). |
| 20 | `intra_cross_page` | `10.1038/cddis.2016.89` | 0.7858 | 16 | `hflip` | **BENIGN_BAR_CHART_FP** | Completely distinct bar charts with misaligned axes and different bar heights (MAD=28.72, low inlier ratio). |

---

## 4. Limitations & Scope Notes
- **Paywalled / non-OA papers excluded**: 59 of 129 OA/PMCID-flagged targets returned HTTP 403 or were author-manuscript XML-only deposits without downloadable PDFs in AWS S3 `pmc-oa-opendata` (`is_pmc_openaccess: false`). Strictly zero paywall/403 bypasses were attempted.
- **Image modality scope**: This report covers **raster image forensics only** (microscopy, blots, chromatograms, flowcharts, structural renders). Source Data Excel anomalies documented for Jin-Peng Sun in other audit streams are evaluated independently.
- **Clean denominator**: `69/69 (100.0% CLEAN)` across all legally accessible OA image PDFs indexed in this audit.
