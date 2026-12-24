# Modality 3: Legal OA Image Forensics Audit — Rank 72 Qing Jiang / Qing Yan Jiang (蒋青)

- **Target**: Qing Jiang / Qing Yan Jiang (蒋青), Division of Sports Medicine and Adult Reconstructive Surgery, Department of Orthopedic Surgery, Nanjing Drum Tower Hospital, Affiliated Hospital of Medical School, Nanjing University
- **Identifiers**: ORCID `0000-0002-2552-9686` | OpenAlex `A5049981926`
- **Access Policy**: Strictly legal Open Access only (AWS S3 `pmc-oa-opendata` dot-prefix native high-res figures + direct HTTP-200 legal OA PDFs). Zero paywall/403/CAPTCHA bypassing.
- **Privacy & Hygiene**: Zero server-home paths and zero raw emails in all synced deliverables; relative `plates/...` links only.

## 1. Two-Stage Homonym Disambiguation & Legal OA Denominators

| Metric | Count |
| --- | ---: |
| Raw EuropePMC records retrieved (ORCID + NJU/Drum Tower query) | **242** (206 post-dedup + 36 Stage-1 purged) |
| Stage-1 purged homonyms (`epmc_non_nju_drumtower`: 26, `epmc_non_biomed_domain`: 10) | **36** |
| Stage-2 purged residual homonyms (`njucm`: 3, `drumtower_labmed_nnu`: 2, `other_non_ortho`: 2) | **7** |
| **Total purged non-target homonyms** | **43** |
| **Clean identity-pinned corpus (2011–2027)** | **199** |
| — ORCID-verified works | **85** |
| — Works with PMCID | **135** |
| — **Shared with Baosheng Guo (`shared_with_baosheng_guo`)** | **23** |
| — Author role breakdown | `middle`: 111, `last_unconfirmed_corr`: 86, `first`: 1, `unknown`: 1 |
| Skipped official notices (1 Retracted meta-analysis + 4 Errata/Corrigenda) | **5** |
| **Clean legally harvested OA papers (`clean_oa_harvested`)** | **120** |
| — via AWS S3 `pmc-oa-opendata` native high-res figures | **112** (**780** native figures) |
| — via direct HTTP-200 legal OA PDFs (unique non-S3) | **8** |
| — Shared with Baosheng Guo harvested | **15** |
| Paywalled / no OA link | **57** |
| HTTP 403 / non-PDF | **17** |
| Failed OA link | **0** |

> **Critical Homonym Catch**: Three 2026 *cervical/ovarian cancer* bioinformatics papers (`PMC13357390`, `PMC13486414`, `PMC13357056`) initially passed the `"Nanjing University"` substring filter but belong to **`Jiang Q` at Nanjing University of Chinese Medicine** (`Lin C` group), and two HBV virology papers (`PMC13808018`, `PMC13671438`) belong to **`Jiang Q` at Department of Laboratory Medicine, Drum Tower Hospital / Nanjing Normal University**. All 7 residual homonyms were strictly purged from the clean denominator.

## 2. Sub-Panel Extraction & 2-Stage SIFT/pHash Forensic Matching

- **Total sub-panels extracted** (pre-Stage-2 purge across 127 raw harvested papers): **6,477** (`4,279` rich non-plot + `2,198` likely-plot)
- **Intra-paper exhaustive pairs checked** (`IoA < 0.35`, flip-aware): **163,386**
- **Cross-paper pHash + flip shortlist evaluated**: **1,258** (`1,263` raw `d <= 12`)
- **Clean CV geometric hits** (after purging 7 residual homonyms): **3,371**
  - `cross_paper`: **1** (same-study Research Square preprint `rs-853204/v1` vs published `PMC8643007`)
  - `cross_figure_intra`: **991**
  - `same_figure`: **2,379**
  - Hits involving `shared_with_baosheng_guo` papers: **670**
- **Visual `read_file` Gate (`MediaResolution="high"`)**: **32** ranked side-by-side + Red/Cyan overlay + 4× Inferno diffmap plates + **4** full native-resolution verification figures (**36 images inspected total**).

## 3. Adjudicated Verdicts (0.0% False-Positive Discipline)

- **Confirmed Unretracted `L1` Image Duplications**: **`0`**
- **Confirmed Unretracted `L2` Image Duplications**: **`0`**
- **Clean Legally Harvested OA Image Rate**: **`120 / 120 = 100.0% CLEAN`** (note: `57` paywalled and `17` HTTP-403 papers remain outside legal OA visibility).

### Key Visually Verified Non-Findings (Selected)
- **`PMC9773491` (*Biomaterials Research*, 2022; `DOI:10.1186/s40824-022-00335-w`; `last_unconfirmed_corr`)** — [plate_23_same_figure_915inl.jpg](plates/plate_23_same_figure_915inl.jpg), [verify_PMC9773491_Fig3.jpg](plates/verify_PMC9773491_Fig3.jpg): 915 inliers (NCC = 0.993) in Fig. 3a DDFS row verified on full native figure as **benign channel split** (`Calcein AM` live green vs `Merge` = `Calcein AM + PI` with sparse red signal).
- **`PMC8643007` vs `10.21203/rs.3.rs-853204/v1`** — [plate_01_cross_paper_239inl.jpg](plates/plate_01_cross_paper_239inl.jpg): Sole clean cross-paper hit (239 inliers, NCC = 0.991) verified as **same-study preprint + published article pair** (identical intraoperative radiographs).
- **`PMC9367155` (*BMC Musculoskeletal Disorders*, 2022; `last_unconfirmed_corr`)** — [plate_27_same_figure_209inl.jpg](plates/plate_27_same_figure_209inl.jpg), [verify_PMC9367155_Fig1.jpg](plates/verify_PMC9367155_Fig1.jpg): Same ultrasound frame demonstrating linear diameters (`a`) vs area/perimeter (`b`) measurement overlays (**benign**).
- **`PMC13355937` & `PMC13780036` & `PMC12648000` (`shared_with_baosheng_guo=true`)** — [plate_05](plates/plate_05_cross_figure_intra_981inl.jpg), [plate_07](plates/plate_07_cross_figure_intra_634inl.jpg), [plate_14](plates/plate_14_cross_figure_intra_397inl.jpg), [plate_17](plates/plate_17_cross_figure_intra_276inl.jpg), [plate_18](plates/plate_18_cross_figure_intra_304inl.jpg), [plate_20](plates/plate_20_cross_figure_intra_301inl.jpg): Benign Wiley S3 early-view/issue duplicate assets (`ADVS-9999` vs `ADVS-13`) and graphical-abstract repeats (`ga1`/`Figa`).

### Existing Official Notices in Clean Corpus (Segregated — NOT New Hits)
- **1 Retracted Publication**: `10.1111/iwj.14369` (`PMID 37649253`, `PMC10781890`, *Int Wound J* 2024, meta-analysis, `shared_with_baosheng_guo=false`).
- **4 Errata / Corrigenda**:
  1. `10.1038/s43587-026-01156-5` (`PMID 42286377`, *Nature Aging* 2026 Author Correction, `shared_with_baosheng_guo=true`).
  2. `10.1021/acs.nanolett.5c00421` (`PMID 39919994`, *Nano Letters* 2025 Correction, `shared_with_baosheng_guo=false`).
  3. `10.1021/acs.nanolett.3c04196` (`PMID 38014907`, *Nano Letters* 2023 Correction, `shared_with_baosheng_guo=false`).
  4. `10.1016/j.bioactmat.2022.04.018` (`PMID 35574060`, `PMC9079781`, *Bioactive Materials* 2023 Corrigendum, `shared_with_baosheng_guo=false`).
