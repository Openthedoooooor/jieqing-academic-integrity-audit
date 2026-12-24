# Modality 3 Image Forensics Report — Rank 86: Yi Yang (杨弋)

**Author**: Yi Yang (杨弋) — School of Pharmacy, East China University of Science and Technology (ECUST), Shanghai  
**Anchors**: ORCID `0000-0001-7896-1184` | OpenAlex `A5022054064`  
**Pipeline**: 2-Stage D4-Invariant CV Screening + Native-DPI Verification (`bio_hp_ncc`, `SIFT+RANSAC`, `rg_swap_hp_ncc`) + Mandatory Local Visual `read_file` Gate (`MediaResolution="high"`)  
**Compute**: R2 (`4` workers, `OMP_NUM_THREADS=4`). Bulky raw images, PDFs, and thumbnails were deleted on R2 after verification (`7.6 MB` compact archive retained).

## Verdict

> **CLEAN (0 visually confirmed suspicious image duplications)** across **43** legally accessible PMC OpenData OA papers (**302** raw figures, **1,269** atomic biological sub-panels).  
> **Live Integrity Notices**: **0 retractions**, **0 expressions of concern**, **2 confirmed Nature-family corrections** (1 Author Correction, 1 Publisher Correction).

## Clean Denominators

| Metric | Count | Notes |
| --- | ---: | --- |
| ORCID `0000-0001-7896-1184` works | 146 DOIs / 6 PMIDs | Primary identity anchor |
| OpenAlex `A5022054064` author metadata | 193 works | Verified ECUST / Brigham & Women's / Harvard; works pagination hit HTTP 429 daily IP limit on R2 |
| EuropePMC unique records fetched | 160 | ORCID + ECUST + collaborator/topic queries |
| EuropePMC homonyms purged | 3 | Strict ECUST/ORCID/topic guardrail |
| Disambiguated clean corpus | **157** | Merged ORCID + EuropePMC |
| Records with PMCID | **72** | Targets for NCBI PMC OpenData S3 bucket |
| Papers with S3 OA figures/PDFs | **43** | 16 not in S3 OA bucket; 13 remaining returned no extractable OA figures |
| Raw figures extracted | **302** | Live-cell fluorescence, ratiometric pseudocolor, blots, gels, brightfield, bioluminescence |
| Atomic sub-panels indexed | **1,269** | Clean non-chart biological sub-panels (`>= 72 px`) |
| Stage-1 D4 candidates (cross / intra) | 732 / 262 | Patch-correlation screening (`orig`, `hflip`, `vflip`, `rot90/180/270`) |
| Stage-2 native-DPI checked | 300 | Top 120 cross-paper + top 180 intra-paper |
| Stage-2 native-DPI hits (cross / intra) | 2 / 40 | Passed CV threshold prior to mandatory visual gate |
| Evidence plates rendered & visually inspected | **24 / 24** | Every rendered plate inspected via `read_file` at high resolution |
| **Visually confirmed suspicious duplications** | **0** | **0% false positives** |

## Live Errata & Retractions Check

Verified live via EuropePMC (`AUTHORID:"0000-0001-7896-1184"`) and Crossref:

- **Retractions**: 0
- **Expressions of Concern**: 0
- **Confirmed Corrections (2)**:
  1. **2025 — *Nature Chemical Biology*** (`10.1038/s41589-025-01892-6`): *Author Correction: Imaging the dynamics of messenger RNA with a bright and stable green fluorescent RNA.*
  2. **2020 — *Nature Biotechnology*** (`10.1038/s41587-019-0389-3`, updates `10.1038/s41587-019-0335-4`): *Publisher Correction: Harnessing the intracellular triacylglycerols for titer improvement of polyketides in Streptomyces.*
- **Note**: `2009 | 10.1074/jbc.a511295200 | PMC2757248` (*Journal of Biological Chemistry*) returned `update-to: None` in Crossref and did not appear in the EuropePMC correction/retraction filter.

## Visual `read_file` Gate — All 24 Evidence Plates

| Plate | Scope | PMCID(s) | Visual Classification | Reason |
| --- | --- | --- | --- | --- |
| [plate_01_cross_paper_PMC9412237.jpg](plates/plate_01_cross_paper_PMC9412237.jpg) | Cross | PMC9412237 vs PMC6677722 | Benign FP | Distinct circular wells (ELISpot vs crystal violet); `SIFT=0` |
| [plate_02_cross_paper_PMC9412237.jpg](plates/plate_02_cross_paper_PMC9412237.jpg) | Cross | PMC9412237 vs PMC6677722 | Benign FP | Distinct circular wells (ELISpot vs crystal violet); `SIFT=0` |
| [plate_03_intra_paper_PMC11608672.jpg](plates/plate_03_intra_paper_PMC11608672.jpg) | Intra | PMC11608672 (2024) | Benign FP | Distinct fluorescence stains (`BODIPY` green vs `TUNEL` red) |
| [plate_04_intra_paper_PMC7564032.jpg](plates/plate_04_intra_paper_PMC7564032.jpg) | Intra | PMC7564032 (2020) | Benign FP | Distinct Fig 5G treatment columns; dark bg + white divider (`SIFT=0`) |
| [plate_05_intra_paper_PMC7564032.jpg](plates/plate_05_intra_paper_PMC7564032.jpg) | Intra | PMC7564032 (2020) | Benign FP | Distinct Fig 5G treatment columns; dark bg + white divider (`SIFT=0`) |
| [plate_06_intra_paper_PMC10068762.jpg](plates/plate_06_intra_paper_PMC10068762.jpg) | Intra | PMC10068762 (2023) | Benign FP | Distinct brightfield `AML#2` vs `AML#3` micrographs |
| [plate_07_intra_paper_PMC7564032.jpg](plates/plate_07_intra_paper_PMC7564032.jpg) | Intra | PMC7564032 (2020) | Benign FP | Distinct Fig 5G treatment columns; dark bg + white divider (`SIFT=0`) |
| [plate_08_intra_paper_PMC9077360.jpg](plates/plate_08_intra_paper_PMC9077360.jpg) | Intra | PMC9077360 (2018) | Benign GA Reuse | RSC Graphical Abstract reusing Figure 1 |
| [plate_09_intra_paper_PMC9077360.jpg](plates/plate_09_intra_paper_PMC9077360.jpg) | Intra | PMC9077360 (2018) | Benign GA Reuse | RSC Graphical Abstract reusing Figure 1 |
| [plate_10_intra_paper_PMC9981852.jpg](plates/plate_10_intra_paper_PMC9981852.jpg) | Intra | PMC9981852 (2023) | Benign FP | Distinct organoid stains (`TMRM` red vs `CellRox` blue/red) |
| [plate_11_intra_paper_PMC6677722.jpg](plates/plate_11_intra_paper_PMC6677722.jpg) | Intra | PMC6677722 (2019) | Benign FP | Distinct nearly empty colony-formation wells (`SIFT=0`) |
| [plate_12_intra_paper_PMC5587853.jpg](plates/plate_12_intra_paper_PMC5587853.jpg) | Intra | PMC5587853 (2017) | Benign FP | Distinct flow cytometry plots (`70.1%` vs `14.4%` PI+) |
| [plate_13_intra_paper_PMC9077360.jpg](plates/plate_13_intra_paper_PMC9077360.jpg) | Intra | PMC9077360 (2018) | Benign GA Reuse | RSC Graphical Abstract reusing Figure 1 |
| [plate_14_intra_paper_PMC3401233.jpg](plates/plate_14_intra_paper_PMC3401233.jpg) | Intra | PMC3401233 (2012) | Benign Chart FP | Two black bars in bar chart (`DTT` vs `rRNase A`) |
| [plate_15_intra_paper_PMC10029753.jpg](plates/plate_15_intra_paper_PMC10029753.jpg) | Intra | PMC10029753 (2023) | Benign Schematic | Repeated plasmid construct diagram (Fig 3A vs Fig 3D) |
| [plate_16_intra_paper_PMC6677722.jpg](plates/plate_16_intra_paper_PMC6677722.jpg) | Intra | PMC6677722 (2019) | Benign FP | Distinct nearly empty colony-formation wells (`SIFT=0`) |
| [plate_17_intra_paper_PMC13694716.jpg](plates/plate_17_intra_paper_PMC13694716.jpg) | Intra | PMC13694716 (2026) | Benign FP | Distinct 2D BN/SDS-PAGE blot conditions (`G1/S` vs `Mitosis`) |
| [plate_18_intra_paper_PMC10029753.jpg](plates/plate_18_intra_paper_PMC10029753.jpg) | Intra | PMC10029753 (2023) | Benign Schematic | Repeated plasmid construct diagram (Fig 2G vs Fig 3A) |
| [plate_19_intra_paper_PMC10105765.jpg](plates/plate_19_intra_paper_PMC10105765.jpg) | Intra | PMC10105765 (2023) | Benign Multi-Channel | Same time-lapse yeast field in `DIC` vs `GFP` channels |
| [plate_20_intra_paper_PMC6677722.jpg](plates/plate_20_intra_paper_PMC6677722.jpg) | Intra | PMC6677722 (2019) | Benign FP | Distinct nearly empty colony-formation wells (`SIFT=0`) |
| [plate_21_intra_paper_PMC10105765.jpg](plates/plate_21_intra_paper_PMC10105765.jpg) | Intra | PMC10105765 (2023) | Benign Multi-Channel | Same time-lapse yeast field in `GFP` vs `mCherry-SULI` channels |
| [plate_22_intra_paper_PMC13694716.jpg](plates/plate_22_intra_paper_PMC13694716.jpg) | Intra | PMC13694716 (2026) | Benign FP | Distinct 2D BN/SDS-PAGE blot conditions (`G1/S` vs `Mitosis+NDUFA3 KD`) |
| [plate_23_intra_paper_PMC4824083.jpg](plates/plate_23_intra_paper_PMC4824083.jpg) | Intra | PMC4824083 (2016) | Benign Heatmap | Quantitative heatmaps (`GAVPO/rtTA` vs `GAVPO/tTA`) with distinct bottom rows |
| [plate_24_intra_paper_PMC13694716.jpg](plates/plate_24_intra_paper_PMC13694716.jpg) | Intra | PMC13694716 (2026) | Benign PDF Dup | Same embedded figure extracted from p8 vs p14 of same PMC PDF |

## Limitations

- Screening covers legally accessible PMC OpenData S3 OA figures/PDFs (**43/72** PMCID papers); subscription-only non-OA papers (e.g., paywalled *Cell Metabolism*, *Nature Chemical Biology*, *Nature Methods* articles not deposited in PMC OA S3) are outside the automated legal OA image corpus.
- OpenAlex works pagination returned HTTP 429 (daily IP budget exhausted) on R2; corpus disambiguation therefore relied on ORCID `0000-0001-7896-1184` + EuropePMC.
