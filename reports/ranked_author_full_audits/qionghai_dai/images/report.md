# Modality 3 Image Forensics Report — Rank 122: Qionghai Dai (戴琼海)

- **Institution**: Tsinghua University
- **ORCID**: `0000-0001-7043-3061` | **OpenAlex**: `A5080722708` (`works_count=908`)
- **Seeds**: `10.1038/s41467-024-45745-7`, `10.1038/s41467-024-48575-9` (both live Crossref HTTP 200, `updates: []`)
- **Overall Verdict**: **CLEAN — 0 verified image integrity findings (`0` L3, `0` L2, `0` L1; `0` cross-paper candidates)**

## 1. Disambiguation & Clean Denominators
Corpus discovery used EuropePMC `resultType=core` across `AUTHORID:"0000-0001-7043-3061"`, both name forms (`Qionghai Dai` / `Qiong-Hai Dai`), and strict Tsinghua/coauthor homonym firewalling. (OpenAlex `/works` returned HTTP 429 due to shared IP daily budget exhaustion; `/authors/A5080722708` confirmed ORCID & `works_count=908`.)

| Metric | Count |
|---|---:|
| Total unique candidate records merged | 341 |
| Rejected (homonym / unanchored / non-research type) | 29 |
| Accepted verified PMCID papers (`is_oa=85`) | **92** |
| Match reasons | `orcid_verified`: 42, `exact_name_tsinghua`: 48, `seed_doi`: 2 |
| Targeted 92 by era | `pre-2022`: 36, `2022–2026`: 56 |
| Targeted 92 by role | `last_or_corr`: 63, `middle`: 29 |
| **Harvested with readable panels (AWS S3 `pmc-oa-opendata`)** | **84 / 92 (91.3%)** (`83` native S3 figs, `1` S3 PDF embedded, `8` unavailable) |
| Harvested 84 by era | `pre-2022`: 29, `2022–2026`: 55 |
| Harvested 84 by role | `last_or_corr`: 60, `middle`: 24 |
| Harvested 84 (`era × role`) | `2022–2026 last/corr`: 38, `2022–2026 middle`: 17, `pre-2022 last/corr`: 22, `pre-2022 middle`: 7 |

Unavailable PMCIDs (no OA image/PDF bundle on S3): `PMC10353924`, `PMC8058278`, `PMC8086472`, `PMC7249815`, `PMC6774994`, `PMC6913411`, `PMC5119594`, `PMC4574646`.

## 2. Two-Stage CV Screening Summary (R2, `OMP_NUM_THREADS=4`)
- **Total native figures harvested**: `622`
- **Total subpanels indexed**: `2,515` (`2,479` feature-extracted, `36` low-texture skipped)
- **Intra-paper pairs checked**: `82,736`
- **Cross-paper pairs screened (Stage 1 vectorized dHash + HP-NCC)**: `3,071,481` (`3,422` Stage-2 RootSIFT+RANSAC checks)
- **Cross-paper CV candidates**: **`0`**
- **Intra-paper CV candidates**: **`498`** (`350` `intra_figure`, `148` `intra_paper_cross_fig`; `496` `translation_or_scale`, `2` `rot35`)
- **Runtime**: `90.2 s`

## 3. Mandatory High-Resolution Visual Gate (`22` Diverse Plates Inspected)
All **22** diverse compact comparison plates (`61–179 KB` JPGs, covering every unique top `intra_paper_cross_fig` paper cluster, both `rot35` candidates in `PMC6631029`, and top `intra_figure` hits across major optics/bioimaging papers) were visually inspected locally using `read_file(ImageOptions={"MediaResolution": "high"})`.

Every single inspected overlap (**22 / 22**) was verified as **100% legitimate computational imaging/optics science**:
- **Same-FOV algorithm/SNR comparisons**: `PMC9712118` (`SNR = 40 dB` vs `20 dB`, flying heron & PCB target), `PMC10336069` (6-method SIM reconstruction grid across Fig. 13/14), `PMC12807867` (same-FOV super-resolution fluorescence microscopy with inset zoom), `PMC12935546` (3D holographic print benchmark).
- **Standard public benchmarks**: `PMC4901273` (`Lenna` & `USAF 1951` resolution target under Poisson vs Gaussian noise).
- **Standard atlas templates / plotting layouts**: `PMC10172132` & `PMC11567969` (Allen Mouse Brain CCF cortical atlas), `PMC10518589` (ROC plots with distinct AUCs), `PMC10625523` (line plots with distinct series/host counts), `PMC9499857` (Extended Data Table 2 vs Table 3).
- **Graphical abstracts / thumbnails / schematics / multi-view poses**: `PMC11955029`, `PMC13247480`, `PMC8316327`, `PMC12807867` (network diagram), `PMC13808881` (Airscope setup schematic), `PMC6002378` (moving target optical diagram `a` vs `c`), `PMC6631029` (multi-view human pose frames & 3D skeleton plots, including both `rot35` detections).

Detailed plate-by-plate verdicts are recorded in [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/qionghai_dai/images/image_verdicts.json), structured metrics in [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/qionghai_dai/images/summary.json), and comparison plates under `plates/`.

## 4. Hygiene Verification
- Bulky temporary directories (`raw_figs/`, `pdfs/`, `xmls/`, `panels/`) deleted from R2 after screening.
- Programmatic scan confirmed **0 home-directory path leaks** and **0 raw email leaks** in all deliverable JSON and MD files.
