# Modality 3 Report — Legal OA Image Forensics: Rank 106 Hao Wang (NCNST)

- **Target**: Hao Wang (NCNST, CAS Key Lab for Biomedical Effects of Nanomaterials)
- **ORCID**: `0000-0002-1961-0787` | **OpenAlex**: `A5100446107`
- **Seeds**: `10.1038/s41467-023-44665-2`, `10.1038/s41565-026-02355-2`
- **Audit Date**: `2026-12-24`
- **Verdict**: **CLEAN (`0/28` readable legal OA papers; `0` confirmed L1/L2 image integrity findings)**

## 1. Strict Homonym Firewall & Legal OA Denominators

| Stage | Count | Notes |
|---|---:|---|
| Raw candidates | 518 | PubMed/ORCID anchored pool |
| Purged homonyms | **285** | Unrelated `Hao Wang` records & non-biomedical engineering/CS |
| Verified NCNST career papers | **254** | With `48` PMCIDs and `15` Nature portfolio DOIs |
| OA manifest target set | **54** | Checked NCBI `idconv` + EuropePMC REST API + Nature OA |
| Legal OA papers harvested | **29** | `181` figures via AWS S3 `pmc-oa-opendata` (`45` XMLs) |
| Readable papers screened (CV) | **28** | `11` LAST, `18` MIDDLE downloaded (`PMC9281129` unreadable JPGs) |
| Sub-panels segmented | **809** | Across `181` figures |

## 2. 2-Stage CV Screening & High-Resolution Visual Gate

All CV execution (intra-figure SIFT/RANSAC, intra-paper dihedral HP-NCC, cross-paper pHash + dihedral HP-NCC) ran on R2 (`OMP_NUM_THREADS=4`, 4 workers):
- **Raw candidates**: `39` intra-figure SIFT hits, `30` intra-paper cross-panel hits (`27` from `PBS/M1` bar charts in `PMC8776730`), **`0` cross-paper hits**.
- **Strictly disjoint (`IoU == 0.0`) intra-figure unique candidates**: `18`.
- **Mandatory local `read_file` high-res visual gate**: Inspected `19` distinct comparison plates (all top-ranked hits across every category + full disjoint sweep). **Every single candidate was confirmed benign**:
  - Split-channel confocal overlays (`PMC5935695` Fig. 6a);
  - Paired surgical view / no-dye overlay (`PMC13247500` Fig. 8b);
  - Sequential time-lapse live-cell imaging (`PMC5667348` Fig. 4) & pre/post-injection photoacoustic aorta imaging (`PMC12590527` Fig. 2b);
  - Repeated bar charts / tables / text labels / schematics / crystal unit cells (`PMC8776730`, `PMC8824734`, `PMC8892090`, `PMC6929632`, `PMC8302598`, `PMC13128863`, `PMC13247500`, `PMC5667348`);
  - Distinct tissue/cell panels (`PMC13115431`, `PMC12521527`);
  - **Crucial 0%-FP visual catch (`PMC5668255`, *Nat Commun* 2017, `10.1038/s41467-017-01296-8`)**: Automated CV (`plate_22`, `IoU=0.103`) flagged `FITC-P7` vs `FITC-P9` due to overlapping bounding boxes causing `FITC-P9` sub-panels to self-match across box edges. Inspection of the full context crop (`VERIFIED_PMC5668255_Fig3f_3h_context.jpg`) conclusively proved **`FITC-P7` and `FITC-P9` are completely distinct cell fields** across MCF7, HeLa, Normoxia, and Hypoxia. Live Crossref (`update_to=null`, `updated_by=null`) & PubMed checks confirmed no erratum or retraction.

## 3. Conclusion & Limitations

Across **`28` readable legal OA papers** (`181` figures, `809` sub-panels) anchored strictly to ORCID `0000-0002-1961-0787` (**Hao Wang, NCNST**), **no verified cross-condition raster duplication was detected (`0/28 = 0.0%`; `100.0% CLEAN`)**. Only **1** S3 bundle (`PMC9281129`, *J Nanobiotechnology* 2022) failed OpenCV image decoding.
