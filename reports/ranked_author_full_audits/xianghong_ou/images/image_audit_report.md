# Rank 65: Xiang-Hong Ou (欧湘红) — Modality 3 Legal OA Image Forensics Report

- **Author**: Xiang-Hong Ou (欧湘红)
- **Institution**: Guangdong Provincial People's Hospital / Guangdong Second Provincial General Hospital
- **ORCID**: `0000-0001-9047-1612` | **OpenAlex**: `A5057799757`
- **Modality**: Modality 3 — Legal OA Image Forensics (2-Stage CV: D4 dHash + Multi-Scale ORB + RANSAC + FLANN LSH + Native-DPI Verification + Mandatory Visual `read_file` Gate)
- **Overall Result**: **`0/47 (0.00%)` verified image integrity violations** (`47/47 = 100.0%` scanned CLEAN among legally accessible OA papers; `0` L1, `0` L2, `0` retractions).

## 1. Exact Clean Denominators

| Metric | Count |
|---|---:|
| Disambiguated merged records (ORCID `6`, EuropePMC `122`, PubMed `117`) | 123 |
| Excluded ambiguous records | 25 |
| Verified errata/retraction notices separated | 1 |
| **Verified research articles (2010–2026)** | **97** |
| Articles with PMCID | 56 |
| OA candidates attempted (PMC OA S3 + direct OA PDF) | 58 |
| Skipped cleanly due to publisher HTTP 403 (no bypass) | 10 |
| No OA link / paywalled | 40 |
| **Papers legally harvested & image-screened** | **47** |
| Native full-resolution PMC OA figures extracted | 340 |
| Non-trivial extracted panels screened | 1,760 |
| Panels with valid ORB descriptors | 1,726 |
| D4 dihedral dHash candidate pairs (`<= 7` bits) | 664 |
| Raw CV matches (intra-paper / cross-paper) | 27 (`26` / `1`) |
| **Deduplicated evidence plates visually inspected (`MediaResolution="high"`)** | **22** |
| Confirmed L1 / L2 image anomalies after visual gate | **0 / 0** |
| **Benign / false-positive CV alerts ruled out** | **22** |
| **Scanned CLEAN papers** | **47 / 47 (100.0%)** |

> **Harvested cohort authorship role breakdown**: `34` middle author, `13` last/senior author (`2017–2026`; top journals: *Nucleic Acids Research* 6, *Nature Communications* 6, *Advanced Science* 3, *Frontiers in Cell and Developmental Biology* 3, *Communications Biology* 2, *Aging* 2, *PLoS One* 2, *Frontiers in Genetics* 2).
>
> **Note on OpenAlex**: `api.openalex.org/works` returned HTTP 429 during Stage 1; full corpus disambiguation was completed via ORCID, EuropePMC, and PubMed E-utilities.

## 2. Visual Verification Summary (All 22 Plates Inspected)

All 22 deduplicated evidence plates (`plates/plate_01_*.jpg` – `plates/plate_22_*.jpg`) were visually inspected via `read_file` at `MediaResolution="high"`:

- **Plate 01** (`PMC12839539`, *NAR* 2026): Graphical abstract (`gkag040figgra1.jpg`) mirroring summary model (`gkag040fig9.jpg`). **BENIGN**.
- **Plate 02 [CROSS-PAPER]** (`PMC12864151`, *Hum Reprod* 2026 vs `PMC13212896`, *Nat Commun* 2026): Distinct immunofluorescence grids (`HFM1-WT/Mutation` vs `ND/HFD/HFD+FA/HFD+Pemt` EU staining); matched solely on black-background grid lines (`dhash_ncc`, `0` ORB inliers). **BENIGN / FP**.
- **Plate 03** (`PMC7429721`, *Reprod Biol Endocrinol* 2020, `10.1186/s12958-020-00643-7`): Flagged intra-paper match between `Fig. 3D` and `Fig. 4D` (`Tub+H2B` row). **Additional native-DPI full-figure verification performed** on both `plates/12958_2020_643_Fig3_HTML.jpg` (`1µM NS-8593`) and `plates/12958_2020_643_Fig4_HTML.jpg` (`5µM Mib` = Mibefradil): clearly **distinct oocytes, distinct chromosome/spindle positions, distinct polar body locations, and distinct drug treatments**; CV matched solely on identical `Tub+H2B` text label and black-grid layout. **BENIGN / FP**.
- **Plates 04, 08, 09, 10, 15, 18** (`PMC12134226`, *Commun Biol* 2025): Same histological ovary tissue outline reused across spatial transcriptomics panels for distinct gene/feature visualizations. **BENIGN**.
- **Plates 05, 22** (`PMC11289097`, *Nat Commun* 2024): Genomic TSS/TES heatmap template shapes and distinct DNA/Ser2p immunofluorescence grids. **BENIGN / FP**.
- **Plates 06, 21** (`PMC7429721`, *RB&E* 2020): Distinct live-cell oocyte movies matched on grid/text labels. **BENIGN / FP**.
- **Plates 07, 12, 16, 17, 20** (`PMC10373985`, `PMC11095938`, `PMC9295060`): Distinct bar charts matched on shared axis/bar templates. **BENIGN / FP**.
- **Plate 11** (`PMC12839539`, *NAR* 2026): Chord network diagram shown in full and panel view. **BENIGN**.
- **Plate 13** (`PMC8225347`, *Genetics* 2021): Distinct γH2A.X oocyte IF images matched solely on the `10 µm` scale bar. **BENIGN / FP**.
- **Plates 14, 19** (`PMC6326793`, *NAR* 2019): Distinct GFP/mCherry oocyte images matched solely on shared experimental schematic icons (`GV + milrinone -> 14 h`). **BENIGN / FP**.

## 3. Live Retraction & Errata Check

- **Retractions**: **`0`** found across PubMed and Crossref live API checks (`47/47` harvested papers checked via Crossref `updated-by`).
- **Existing Published Corrections (2 papers, both unretracted)**:
  1. `PMC12705455` (`10.1038/s41591-025-03984-1`, *Nature Medicine* 2025, PMID `41162652`) — Author Correction `10.1038/s41591-025-04113-8` (PMID `41266686`, Dec 2025).
  2. `PMC8562782` (`10.1371/journal.pone.0259518`, *PLoS One* 2021, PMID `34727132`) — Correction `10.1371/journal.pone.0263099` (PMID `35061847`, Jan 2022).

## 4. Artifacts & Hygiene

- All synced deliverables live under `images/`: `image_audit_summary.json`, `image_audit_report.md`, `disambiguation_summary.json`, `harvest_summary.json`, `match_summary.json`, `plates_manifest.json`, and `plates/` (`22` evidence plates + `2` native-DPI verification figures for `PMC7429721`).
- Raw temporary downloads and panel caches (`158 MB`) were removed from R2 after verification.
- Zero `/home/` server paths and zero raw email addresses appear in synced JSON/MD deliverables.
