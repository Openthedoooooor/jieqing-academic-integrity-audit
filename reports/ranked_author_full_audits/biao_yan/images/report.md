# Full-Career Legal OA Image Forensics Audit — R36 Biao Yan (颜标)

**Batch:** Batch 8 #1  
**Identity:** Biao Yan (`ORCID 0000-0002-7338-6413`, `OpenAlex A5058567619`)  
**Affiliations:** Eye & ENT Hospital of Fudan University / Affiliated Eye Hospital of Nanjing Medical University / Shanghai Jiao Tong University  
**Mode:** Strictly Legal Open Access Only (AWS S3 `pmc-oa-opendata`, EuropePMC OA, direct HTTP-200 OA PDFs)  

## 1. Corpus & Legal OA Coverage Denominator

| Metric | Count |
|---|---:|
| Raw candidates (OpenAlex + ORCID + EuropePMC) | 171 |
| Purged homonyms | 19 |
| **Verified career papers** | **152** |
| Papers with PMCID (in EuropePMC) | 84 |
| Correction/retraction notices skipped | 3 |
| **Legally harvested OA papers** | **79** |
| — AWS S3 `pmc-oa-opendata` native figures | 68 |
| — AWS S3 `pmc-oa-opendata` PDFs | 6 |
| — OpenAlex direct HTTP-200 OA PDFs | 5 |
| Paywalled or HTTP 403 | 17 |
| OA unreachable or HTML-only | 14 |
| No OA URL available | 39 |

- **Total native S3 figures harvested:** 473 (plus 14 OA PDFs)
- **Total extracted images:** 3,256 (587 parent figures + 2,669 atomic sub-panels)
  - `plot_or_white_bg`: 1,214 | `brightfield_or_color`: 1,201 | `fluorescence_dark`: 479 | `western_or_gray`: 362
- **Matching coverage:** 2,797 atomic units indexed; 71,507 intra-paper pairs checked; 2,000 bounded BoVW/dHash cross-paper candidates verified; 33 explicit seed-pair hits; 2,706 total geometric hits (37 cross-paper, 2,669 intra-paper).

## 2. Priority Seed Re-Verification (Master Ledger)

The master ledger contained **2 Image Forensics L1 seeds** (`10.1002/mco2.728` and `10.1167/iovs.66.4.26`) and **1 Primer/shRNA BLAST L1 seed** (`10.1186/s12951-024-03079-y`, `PMC11756024`, ICAM-1 primer copy-paste — kept in the image sweep, no image duplication confirmed).

### Confirmed L1 Seed Pair: **RE-VERIFIED (UNCORRECTED)**
- **Paper A:** *MedComm* (2024), `10.1002/mco2.728` (`PMC11450254`), `MCO2-5-e728-g007.jpg` (Fig. 7F), labeled **`M3 OE`** (Flag-METTL3 overexpression group)
- **Paper B:** *IOVS* (2025), `10.1167/iovs.66.4.26` (`PMC12005444`), `iovs-66-4-26-f002.jpg` (Fig. 2), labeled **`Scr siRNA`** (negative-control group)
- **Forensic Plate:** [`seed_reverify_01_PMC11450254_vs_PMC12005444.jpg`](plates/seed_reverify_01_PMC11450254_vs_PMC12005444.jpg)
- **Quantitative Alignment:** High-density SIFT (4,000 keypoints/figure) yields **50/160 inliers**, **scale = 1.89**, **rotation = −0.1°**, **warped gray correlation = 0.976**.
- **Visual Inspection:** Every DAPI (blue) and EdU+ (magenta) nucleus aligns pixel-for-pixel across the entire field of view; the Warped Inferno `|A−B|` difference map is pitch-black throughout the microscopy image, with bright residuals restricted solely to the contradictory text labels (`M3 OE` vs `Scr siRNA`) and adjacent panel borders.
- **Live Errata / Retraction Status:**
  - `10.1002/mco2.728`: **No erratum or retraction** on Crossref/EuropePMC.
  - `10.1167/iovs.66.4.26`: Has a published erratum **`10.1167/iovs.66.6.26`** (`PMC12155654`, PMID `40478564`, June 2025). Full-text XML verification confirms that erratum corrects **ONLY Figure 1B (`cKIF6` group DAPI image)** and does **NOT** acknowledge or correct **Figure 2 (`Scr siRNA` EdU/DAPI)**.

## 3. Visual Review of Remaining Top Candidate Plates (0% FP Discipline)

- **Net-new confirmed L1 image duplications:** **0**
- **Net-new confirmed L2 image duplications:** **0**
- **Rejected / benign after visual inspection:**
  - `plate_03`, `plate_05`, `plate_10`, `plate_11`, `plate_13`, `plate_14`: Benchmark fluorescein fundus angiography (FFA) retinal images reused across three deep-learning microaneurysm detection papers (`PMC10740408` *Bioengineering* 2023, `PMC11220251` *Front Med* 2024, `PMC8770497` *Sci Rep* 2022) to compare object-detection/segmentation model predictions.
  - `plate_07`: Creative Commons CC BY-NC-ND license icon (`PMC12005444` vs `PMC13589398`).
  - `plate_23`: Same OCT B-scan shown under two contrast/enhancement settings (`PMC8238965` Fig. 4).
  - `plate_25`: Same spatial-transcriptomics tissue outline showing two marker overlays (`PMC13501727`).
  - Remaining top intra-paper hits were `s3_fig` vs `pdf_raster` duplicates of the same figure within a single paper (`PMC11756024`, `PMC12005444`).
