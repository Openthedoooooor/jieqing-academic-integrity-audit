# Full-Career Legal OA Image Forensics Audit — Yong Tian (田勇)

- **Target Author**: Yong Tian (田勇) — Institute of Biophysics, Chinese Academy of Sciences (IBP CAS)
- **ORCID**: `0000-0002-8790-1148` | **OpenAlex**: `A5006758650` | **Rank / Batch**: #27 (Batch 6)
- **Access Policy**: Strictly legal Open Access only (AWS S3 `pmc-oa-opendata` + direct HTTP-200 OA PDFs; no paywall/403 bypass).

## 1. Final Outcome

- **Confirmed Image Duplications / Reuse**: **0**
- **Suspected / Unresolved Pairs**: **0**
- **Visually Inspected Candidate Plates**: **28** (`2.63 MB`, `2,761,681` bytes total) — **28 / 28 classified as `FALSE_POSITIVE`** (axis/template charts, parallel ChIP-qPCR promoter tiling plots, structural/plasmid schematics, distinct parallel Western blots/fluorescence grids, or tiny blank-margin crop artifacts).

## 2. Strict Disambiguation Summary

OpenAlex profile `A5006758650` showed substantial homonym pollution (`126` `orcid`-only records outside IBP CAS, e.g., *Poultry Science*, *Ore Geology Reviews*, *Public Health*, psychology). Strict dual-anchor filtering (`ORCID + IBP CAS` affiliation plus manual EuropePMC author first-name verification) removed **165** homonym records, including **6** IBP/name-collision papers belonging to **Yu Tian**, **Yanjie Tian**, and **Yuan Tian** (×4).

- **Verified Career Corpus**: **54 papers** (`53` `orcid+ibp` + `1` verified Correction notice: `10.1038/s41422-020-0352-3` / `PMC7414023`, *Cell Research* 2020).
- **Seed DOIs Matched**: **4 / 4** (`10.1038/s41467-018-03008-2`, `10.1038/s41467-021-26718-6`, `10.1038/s41467-022-32322-z`, `10.1038/s41556-018-0194-0`).

## 3. Forensic Screening Coverage

- **Verified Papers with Extracted Panels**: **26** (**856** atomic sub-panels; **171** homonym panels excluded before matching).
- **Exhaustive Intra-Paper Pairs Tested**: **18,680** (`orig` + precomputed `hflip` RootSIFT; `IoA >= 0.35` same-figure self-overlap suppression).
- **Cross-Paper BoVW/FLANN Top-K Pairs Tested**: **2,000** (from `5,439` candidate pairs with BoVW cosine similarity `>= 0.42`).
- **Raw Geometric Hits**: **300** (`287` intra-paper, `13` cross-paper; `5` `hflip` hits).
- **Matching Runtime**: `185.2 s` (single-threaded OpenCV / BLAS).

## 4. Visual Inspection Summary (28 Plates)

All 22 top diverse candidate plates (`plate_01`–`plate_22`: 10 cross-paper + 12 intra-paper) **plus** 6 additional unrendered high-NCC tail plates (`plate_23`–`plate_28`, including `hp_ncc >= 0.80` / `raw_ncc >= 0.85` hits) were visually inspected with amplified 4× Inferno absolute-difference heatmaps:

| Category | Count | Example Plates |
| :--- | ---: | :--- |
| Axis / template bar, dot, or line charts | 13 | `plate_01`–`06`, `08`, `10`, `19`, `21`, `22`, `26`, `28` |
| Parallel ChIP-qPCR promoter tiling charts | 4 | `plate_11`, `12`, `17`, `18` |
| Structural / plasmid schematic illustrations | 4 | `plate_13`, `15`, `16`, `27` |
| Distinct fluorescence / organoid grids | 3 | `plate_07`, `09`, `25` |
| Distinct parallel Western blot panels | 2 | `plate_14`, `20` |
| Blank-margin crop overlap artifacts (`ov <= 0.16`) | 2 | `plate_23`, `24` |

## 5. Caveats & Notes

- Paywalled / non-OA articles (including seed `10.1038/s41556-018-0194-0`) without legal OA copies on `pmc-oa-opendata` or direct HTTP-200 OA PDFs were not accessed.
- One prior published Correction notice was noted in the verified corpus: `10.1038/s41422-020-0352-3` (`PMC7414023`, *Cell Research* 2020).
- Detailed per-plate verdicts are stored in [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yong_tian/images/image_verdicts.json) and structured metrics in [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yong_tian/images/summary.json).
