# Rank 128 — Wei Xing (`邢伟`) Modality 3: Legal OA Image Forensics Report

- **Target Author**: Wei Xing (`邢伟`), Department of Radiology, Third Affiliated Hospital of Soochow University / Changzhou First People's Hospital
- **ORCID**: `0000-0003-2140-2685` | **OpenAlex**: `A5100786633`
- **Seed DOIs**: `10.1186/s13244-024-01623-w` (`PMC10973314`), `10.3389/fonc.2023.1118351` (`PMC10036756`)
- **Overall Verdict**: **CLEAN (0 uncorrected L1/L2/L3 duplications; 1 already-published Correction pair verified live)**

## 1. Extreme Homonym Firewall (Soochow Radiology `邢伟` vs CIAC CAS Electrochemistry `邢巍`)
- **CIAC CAS / electrochemistry leaks in accepted corpus**: **0**
- **Raw candidates before dedup**: `165` (EuropePMC ORCID `18`, EuropePMC Name+Soochow/Changzhou+Radiology `145`, explicit seeds `2`)
- **Unique candidates**: `145`
- **Accepted clean corpus**: **`140`** papers
  - Era: **`75`** (`2022–2026`), **`65`** (`pre-2022`)
  - Role: **`65`** (`last_or_corr`), **`72`** (`middle`), **`3`** (`first`)
- **Rejected homonyms / unanchored**: **`5`** (`4` `reject_insufficient_anchor`, `1` `reject_wrong_paper_inst`)

## 2. Legal OA Figure Harvesting (AWS S3 `pmc-oa-opendata`)
- **PMC OA papers targeted**: **`59`** (`40` `2022–2026`, `19` `pre-2022`; `31` `last_or_corr`, `27` `middle`, `1` `first`)
- **Papers harvested with native S3 figures**: **`45`** (`14` unavailable on S3 bucket)
- **Native figures harvested**: **`233`**
- **Panels indexed**: **`698`** (`688` kept with RootSIFT features; `10` skipped low-texture)

## 3. Two-Stage CV Screening (Dihedral dHash + RootSIFT + RANSAC Homography + Bio-HP-NCC)
- **Intra-paper pairs checked**: `9,308`
- **Cross-paper pairs screened (Stage 1 vectorized dHash + HP-NCC)**: `236,328`
- **Cross-paper pairs verified (Stage 2 RANSAC)**: `196`
- **Total CV candidates**: `408` (`400` `intra_paper_cross_fig`, `8` `cross_paper`)
- **Runtime**: `28.2 s` on R2 (`OMP_NUM_THREADS=4`)

## 4. Mandatory High-Resolution Visual Gate (`20/20` Plates Inspected)
- **Uncorrected `L1` / `L2` / `L3` image duplication findings**: **`0`**
- **Cross-paper hits (`8/8`)**: **ALL 8** belong to a single legitimate publisher Correction reprint pair:
  - Original: `PMC9675154` (`10.1186/s12880-022-00939-7`, 2022, `last_or_corr`) — *"Evaluating renal iron overload in diabetes mellitus by blood oxygen level-dependent magnetic resonance imaging: a longitudinal experimental study."*
  - Correction: `PMC10964500` (`10.1186/s12880-024-01243-2`, 2024, `last_or_corr`) — *"In the original article, the wrong image was used in the hematoxylin and eosin staining image of DI group at week 0."*
  - Plate: [plate_01_XP_CORR_PMC10964500__12880_2024_1243.jpg](plates/plate_01_XP_CORR_PMC10964500__12880_2024_1243.jpg)
- **Intra-paper hits (`400`)**: Visual inspection of top distinct candidates across every major paper confirmed **0 false positives**:
  - **ROI overlays on same lesion** (`PMC10973314` Seed 1, `PMC7797822`)
  - **Longitudinal same-patient CT** (`PMC7584506`: `2019/8/26` vs `2020/4/29`)
  - **Multiparametric renal CEST MRI** (`PMC12602669`: distinct parametric % maps)
  - **Standard brain atlas / connectivity templates** (`PMC13553259`, `PMC13524760`, `PMC8951449`, `PMC6612101`)
  - **Distinct ROC / DCA / survival / mediation / VOSviewer plots** (`PMC10036756` Seed 2, `PMC10757114`, `PMC11149539`, `PMC12006006`, `PMC13265288`, `PMC12286805`)
  - **Distinct Western blots** (`PMC11149539` Fig. 5 MES 21 vs MES 505) & **distinct flow cytometry histograms** (`PMC10979243` Fig. 3)

## 5. Live Crossref Notice Verification
- **DOIs checked**: `131 / 132` clean corpus DOIs
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Corrections**: **`1`** (`10.1186/s12880-022-00939-7` updated by `10.1186/s12880-024-01243-2`)
