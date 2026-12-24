# Modality 3 — Legal OA Image Forensics Report: Yongjin J. Zhou (Rank 53)

- **Author**: Yongjin J. Zhou (周雍进, Dalian Institute of Chemical Physics, CAS)
- **ORCID**: `0000-0002-2369-3079`
- **OpenAlex**: `A5010716351` (profile confirmed: `works_count = 158`; bulk `/works` query hit shared-IP HTTP 429 budget limit, so corpus disambiguation relied on EuropePMC ORCID + verified DICP/Chalmers affiliation + PubMed E-utilities + Unpaywall metadata)
- **Verdict**: **CLEAN — 0 visually verified image duplications or manipulations** across the legally accessible OA PDF corpus.

## 1. Corpus Disambiguation & Clean Denominators

| Metric | Value | Notes |
| --- | ---: | --- |
| EuropePMC records by ORCID | 87 | `AUTHORID:"0000-0002-2369-3079"` |
| EuropePMC records by name + DICP/Chalmers affiliation | 129 | Filtered strictly for Yongjin/YJ Zhou + DICP/Chalmers |
| PubMed unique PMIDs retrieved | 128 | 126/128 matched in merged corpus |
| **Merged disambiguated research records** | **133** | Deduplicated by DOI / PMID / PMCID |
| Records with PMCID | 55 | Years 2011–2026 |
| Records marked OA (EuropePMC / Unpaywall) | 66 | Remaining records paywalled/closed |
| Raw legal OA PDFs downloaded | 38 | Direct publisher OA / bioRxiv / ResearchSquare / SpringerOpen / Nature / OUP / ACS (EuropePMC `ptpmcrender.fcgi` returned HTTP 403 and was not bypassed) |
| **Unique legal OA PDFs (SHA-256 deduplicated)** | **37** | `PMC12663439` and `10.21203_rs.3.rs-6079167_v1` are byte-identical SHA-256 PDFs (`s41467-025-65793-x.pdf`) |
| **Total PDF pages scanned** | **524** | Extracted via PyMuPDF |
| PDFs with embedded raster images | 33 | Remaining PDFs vector-only or text-only |
| Raw extracted non-trivial panels | 219 | Filtered logos/icons `<100px`, extreme aspect ratio `>10`, near-uniform backgrounds |
| **Canonical panels screened** | **217** | Post SHA-256 PDF dedup |
| Likely photo / rich experimental panels | 63 | Includes agar plates, spot assays, fluorescence microscopy, PCR gels, Western blots, fermentation photos, structural renders, and complex composite figures |

## 2. Two-Stage CV + SIFT RANSAC Screening Summary

| Screening Stage | Count | Outcome |
| --- | ---: | --- |
| All-pairs global hash screening (D4 `dHash` / `pHash` / `16×16` norm corr) | 23,436 | 355 raw hash flags |
| Stage-2 SIFT + Lowe ratio (`0.72`) + RANSAC homography verification | 2,386 | Verified all hash flags, all intra-paper pairs, and all cross-paper `photo=True` pairs |
| Exact cross-PDF image MD5 groups | 12 | **All 12** are `same_work=True` (`10.1101_2024.06.14.598782` vs `PMC12358858`, identical bioRxiv preprint version, title similarity 1.00) |
| Raw cross-paper SIFT candidates | 38 | Top 4 visually inspected — **0 true positives** |
| Raw intra-paper SIFT candidates | 246 (69 photo-tagged) | Top 4 photo-tagged visually inspected — **0 true positives** |
| Raw intra-panel self-copy-move candidates | 140 (30 photo-tagged) | Top 4 photo-tagged visually inspected — **0 true positives** |
| **Visually verified experimental-image duplications/manipulations** | **0** | **CLEAN** |

## 3. High-Resolution Visual Inspection (`read_file`, `MediaResolution="high"`)

Every generated 300-DPI evidence plate (12 candidate plates) and both photo/rich panel contact sheets covering all **63** photo-tagged panels were visually inspected locally:

### Cross-Paper Top Candidates (4/4 False Positives)
1. `plate_cross_01_PMC12117142_36371032.jpg` (36 SIFT inliers): Process flow schematic (CO/CO₂ biomanufacturing, *Nature Communications* 2025) vs bioreactor growth curve & fermentation photos (*Metabolic Engineering* 2023). Completely unrelated.
2. `plate_cross_02_PMC12117142_24495153.jpg` (36 inliers): Sustainability circular diagram (*Nature Communications* 2025) vs yeast agar plates (*FEMS Yeast Research* 2014). Completely unrelated.
3. `plate_cross_03_42608277_PMC13303079.jpg` (31 inliers): Evolution growth/titer composite figure (*Trends in Biotechnology* 2026) vs protein ribbon structure (*Nature Chemical Biology* 2026). Completely unrelated.
4. `plate_cross_04_PMC12117142_24495153.jpg` (28 inliers): Process flow schematic (*Nature Communications* 2025) vs Western blot membrane (*FEMS Yeast Research* 2014). Completely unrelated.

### Intra-Paper Top Photo-Tagged Candidates (4/4 Benign / False Positives)
1. `plate_intra_photo_01_24495153.jpg` (92 inliers): Genuine yeast agar plates on p.5 (`pPGK+HYG` / `pGPD+HYG`) vs p.6 (`pGPD+NAT` / `pPGK+BLE`). SIFT matched repeated column header text (`Sample`, `WT`, `Phenotype confirmation`). All individual plates exhibit distinct colony distributions, streak morphologies, rim reflections, and agar scratches.
2. `plate_intra_photo_02_PMC13303079.jpg` (83 inliers): Two distinct structural biology visualizations (active-site ribbon closeup vs electrostatic surface + C-alpha trace).
3. `plate_intra_photo_03_PMC12117142.jpg` (58 inliers): Two distinct conceptual sustainability schematics.
4. `plate_intra_photo_04_PMC12400123.jpg` (55 inliers): Decorative gear icons (orange vs blue) on a graphical abstract / cover graphic.

### Self-Copy-Move Top Photo-Tagged Candidates (4/4 Benign Text/Label Matches)
1. `plate_self_photo_01_PMC12117142_p04.jpg` (107 inliers): Repeated diagram labels (`Feedstock supply`, `3-HP production`, `3-HP`) across Scenario 1 and Scenario 2 columns.
2. `plate_self_photo_02_42185663_p05.jpg` (62 inliers): Repeated sequence alignment labels (`NAD` / `NADP` residue column).
3. `plate_self_photo_03_24495153_p06.jpg` (60 inliers): Repeated molecular-weight ladder labels (`kDa`, `34`, `26`, `17`) between `NAT` (~26 kDa) and `BLE` (~17 kDa) Western blots; both blots have distinct background coloration, target band positions, and artifacts.
4. `plate_self_photo_04_36371032_p08.jpg` (54 inliers): Repeated gene-name labels between two stacked transcriptomic heatmaps (Glucose phase vs Ethanol phase).

### Full Contact-Sheet Sweep (63/63 Photo/Rich Panels)
- `contact_sheet_photos_1.jpg` (panels 1–36) and `contact_sheet_photos_2.jpg` (panels 37–63) inspected in full: genuine experimental images include yeast agar plates and PCR/Western blots (`24495153`), yeast spot assays (`PMC4894961 p.4`, distinct colony sizes and serial dilutions across both panels), fluorescence microscopy (`10.21203_rs.3.rs-6079167_v1 p.6`, `PMC10991524 p.6`), fermentation flasks/crystals (`36371032 p.9`), and protein structures (`PMC13303079`, `42185663`, `PMC6452516`). No duplicated experimental image panels were observed.

## 4. Cleanup & Scope Notes
- Bulky temporary PDFs and extracted panel images on R2 were deleted after generating and syncing compact plates and sanitized JSON/MD outputs (remaining R2 directory size: `8.5M`).
- Zero absolute remote home paths or raw email addresses remain in synced JSON or Markdown artifacts.
- **Coverage limitation**: 95 of 133 corpus papers were either paywalled/closed-access or unavailable via non-challenge legal OA endpoints (e.g., EuropePMC PDF renderer returned HTTP 403). Results apply strictly to the **37 unique legally accessible OA PDFs** (524 pages).
