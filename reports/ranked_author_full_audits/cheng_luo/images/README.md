# Modality 3: Legal OA Image Forensics — Rank 69: Cheng Luo (罗成)

- **Target Author**: Cheng Luo (罗成), Shanghai Institute of Materia Medica, CAS
- **ORCID**: `0000-0003-3864-8382` | **OpenAlex**: `A5024637740` (flagged as homonym-contaminated)
- **Visual Gate**: **33 / 33** 300-DPI evidence plates inspected locally at `MediaResolution="high"`
- **Final Verdict**: **0 visually verified image duplications or manipulations** across 102 legally accessible OA papers (1,420 retained biological panels).

## 1. Homonym Disambiguation & Clean Denominators

OpenAlex author profile `A5024637740` mixes SIMM records with unrelated institutions (including *University of Electronic Science and Technology of China*, *Chengdu College of UESTC*, *Southwest Medical University*, and *Guiyang Medical University*) and returned HTTP 429 during pagination. Accordingly, the corpus was strictly anchored on **ORCID `0000-0003-3864-8382`** and **EuropePMC `AFF:"Shanghai Institute of Materia Medica"`**:

| Stage | Count | Notes |
| --- | ---: | --- |
| ORCID public works groups | 45 | 45 DOIs |
| EuropePMC ORCID query (`AUTHORID`) | 92 | Strictly anchored |
| EuropePMC SIMM query (`AFF:"Shanghai Institute of Materia Medica"`) | 373 | Strictly anchored |
| Clean unique SIMM articles | **378** | **0** UESTC / neuroimaging homonym hits detected |
| Articles with `PMCID` (+ NCBI ID converter) | **148** | Legal OA harvest targets |
| Harvested OA papers (`pmc-oa-opendata.s3.amazonaws.com`) | **102** | 46 PMCIDs had no S3 native figs/PDFs |
| Native figure files downloaded | **902** | 212.96 MB total (subsequently cleaned up on R2) |
| Retained biological panels (post-filter) | **1,420** | Filtered out 177 docking/ribbon cartoons, 249 white plots, 157 extreme AR, 86 small, 13 chem/text, 5 low-var/synthetic |
| Stage 1 raw CV candidates | 705 | NCC / dHash (incl. flips & 180°) + intra-paper ORB sweep (14,740 pairs) |
| Stage 2 CV-verified matches | 216 | **203** intra-paper, **13** cross-paper |
| 300-DPI evidence plates rendered & visually inspected | **33** | All 13 cross-paper + top 20 distinct intra-paper |
| **Visually verified duplications / manipulations** | **0** | All 33 plates resolved as benign / false-positive collisions / excluded renders |

Top journals in the clean 378-paper SIMM corpus include *Journal of medicinal chemistry* (41), *European journal of medicinal chemistry* (25), *Bioorganic & medicinal chemistry letters* (19), *Acta pharmacologica Sinica* (15), *Bioorganic & medicinal chemistry* (14), *Bioorganic chemistry* (14), *Nature communications* (12), and *PloS one* (11).

## 2. Visual Inspection Summary (33 / 33 Plates)

### Cross-Paper Plates (`plate_01` – `plate_13`): 0 / 13 Confirmed
All 13 cross-paper CV flags were low-NCC / zero-ORB-inlier perceptual-hash (`dHash`) collisions or mismatched chart/image pairs:
- [plate_01](plates/plate_01_cross_paper_PMC11039692_PMC10044308.jpg) — Distinct Western blots (`FLAG-SOX9` vs grey-bg blot), `ORB=0/6` — **BENIGN**
- [plate_02](plates/plate_02_cross_paper_PMC9356279_PMC9278415.jpg) — Western blot/bar chart vs heatmap, `ORB=0/1` — **BENIGN**
- [plate_03](plates/plate_03_cross_paper_PMC9895061_PMC9356279.jpg) — Two distinct heatmaps, `ORB=0/0` — **BENIGN**
- [plate_04](plates/plate_04_cross_paper_PMC9356279_PMC7160548.jpg) — Heatmap vs bar chart, `ORB=0/0` — **BENIGN**
- [plate_05](plates/plate_05_cross_paper_PMC11039692_PMC3606118.jpg) — Western blot vs IF microscopy, `ORB=0/0` — **BENIGN**
- [plate_06](plates/plate_06_cross_paper_PMC13521195_PMC7160548.jpg) — TLC/grid schematic vs bar chart, `ORB=0/0` — **BENIGN**
- [plate_07](plates/plate_07_cross_paper_PMC11039692_PMC10044308.jpg) — Distinct Western blots, `ORB=0/2` — **BENIGN**
- [plate_08](plates/plate_08_cross_paper_PMC9356279_PMC3976678.jpg) — Heatmap vs solid dark panel, `ORB=0/0` — **BENIGN**
- [plate_09](plates/plate_09_cross_paper_PMC11039692_PMC7281877.jpg) — Distinct Western blots (`FLAG-SOX9` vs `RPMI8226`), `ORB=0/4` — **BENIGN**
- [plate_10](plates/plate_10_cross_paper_PMC9356279_PMC7160548.jpg) — Heatmap vs bar chart, `ORB=0/0` — **BENIGN**
- [plate_11](plates/plate_11_cross_paper_PMC11039692_PMC7281877.jpg) — Distinct Western blots (`FLAG-SOX9` vs `H929`), `ORB=0/2` — **BENIGN**
- [plate_12](plates/plate_12_cross_paper_PMC10044308_PMC7281877.jpg) — Distinct Western blots (grey-bg vs `RPMI8226`), `ORB=0/4` — **BENIGN**
- [plate_13](plates/plate_13_cross_paper_PMC10044308_PMC7281877.jpg) — Distinct Western blots (grey-bg vs `RPMI8226`), `ORB=0/0` — **BENIGN**

### Intra-Paper Plates (`plate_14` – `plate_33`): 0 / 20 Confirmed
All 20 top distinct intra-paper CV hits were benign publisher artifacts, excluded structural renders, split/merged microscopy channels, graphical abstracts, or distinct data plots sharing layout templates:
- [plate_14](plates/plate_14_intra_paper_PMC9278415_PMC9278415.jpg), [plate_15](plates/plate_15_intra_paper_PMC9278415_PMC9278415.jpg), [plate_27](plates/plate_27_intra_paper_PMC9278415_PMC9278415.jpg) — `PMC9278415` color (`_OC`) vs grayscale print (`_PB`) duplicate figure assets (bar chart, STRING network, IHC-Col1α1) — **BENIGN (publisher dual-version)**
- [plate_16](plates/plate_16_intra_paper_PMC12492008_PMC12492008.jpg), [plate_24](plates/plate_24_intra_paper_PMC12492008_PMC12492008.jpg), [plate_26](plates/plate_26_intra_paper_PMC12492008_PMC12492008.jpg) — `PMC12492008` PRDX3 3D protein-ligand docking renders — **EXCLUDED (docking render)**
- [plate_17](plates/plate_17_intra_paper_PMC4556958_PMC4556958.jpg), [plate_20](plates/plate_20_intra_paper_PMC4556958_PMC4556958.jpg), [plate_21](plates/plate_21_intra_paper_PMC4556958_PMC4556958.jpg), [plate_23](plates/plate_23_intra_paper_PMC4556958_PMC4556958.jpg), [plate_25](plates/plate_25_intra_paper_PMC4556958_PMC4556958.jpg), [plate_31](plates/plate_31_intra_paper_PMC4556958_PMC4556958.jpg) — `PMC4556958` 3D protein surface renders with distinct ligand docking clouds — **EXCLUDED (structural render)**
- [plate_18](plates/plate_18_intra_paper_PMC6579520_PMC6579520.jpg), [plate_30](plates/plate_30_intra_paper_PMC6579520_PMC6579520.jpg), [plate_32](plates/plate_32_intra_paper_PMC6579520_PMC6579520.jpg) — `PMC6579520` Appendix 1 Fig 4 vs Fig 5 boxplots with distinct distributions — **BENIGN (different plots)**
- [plate_19](plates/plate_19_intra_paper_PMC9939295_PMC9939295.jpg) — `PMC9939295` Graphical abstract (`ga1_b0`) matching summary schematic (`gr9_b4`) — **BENIGN (graphical abstract)**
- [plate_22](plates/plate_22_intra_paper_PMC3976678_PMC3976678.jpg) — `PMC3976678` Same-field DAPI-only vs DAPI+red merged IF channel in Supp Fig 3 — **BENIGN (split vs merged channel)**
- [plate_28](plates/plate_28_intra_paper_PMC7974418_PMC7974418.jpg), [plate_29](plates/plate_29_intra_paper_PMC7974418_PMC7974418.jpg) — `PMC7974418` Bar charts for distinct siRNAs (`siDmkn1/2`, `siUpk3b1/2`, `siMsln1/2`) — **BENIGN (different data)**
- [plate_33](plates/plate_33_intra_paper_PMC9643298_PMC9643298.jpg) — `PMC9643298` Sequential antibody transcytosis cartoon frames — **BENIGN (mechanism diagram)**

## 3. Data Hygiene & Limitations
- Only legally accessible OA figures from `pmc-oa-opendata.s3.amazonaws.com` were downloaded and screened; subscription-only journals (e.g., *J. Med. Chem.*, *Eur. J. Med. Chem.* without PMCIDs) remain outside OA image-forensics coverage.
- Zero `/home/` paths and zero raw email addresses exist in synced JSON/MD artifacts.
- Bulky temporary assets (`raw_assets/`, `panels_cache/`) were deleted from R2 after plate rendering (19 MB remaining on R2).
