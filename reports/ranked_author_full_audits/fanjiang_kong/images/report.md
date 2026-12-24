# Full-Career Legal OA Image Forensics Audit — Fanjiang Kong (孔凡江)

**Rank #25 (Batch 5)**  
- **ORCID**: `0000-0001-7138-1478`  
- **OpenAlex ID**: `A5081419044`  
- **Affiliations**: Guangzhou University (Innovative Center of Molecular Genetics and Evolution, School of Life Sciences); Northeast Institute of Geography and Agroecology, CAS (Harbin); formerly Hokkaido University (Japan)  
- **Career Span**: 2001–2026  
- **Audit Date (UTC)**: 2026-12-24  

## Headline Verdict

- **Confirmed unretracted L1 image duplications**: **0 / 110 (0.00%)**  
- **Confirmed L2 image concerns**: **0 / 110 (0.00%)**  
- **Visually inspected high-risk Inferno diffmap plates**: **30 / 30** (`3.81 MB` total, all **BENIGN** / non-misconduct artifacts)  
- **Prior correction notices (FP9, separated)**: **2**  
- **Overall legal OA image-forensics status**: **CLEAN**

## 1. Publication Discovery & Disambiguation

| Metric | Count |
|---|---:|
| OpenAlex works (`A5081419044`, works_count=209) | 200 fetched |
| Europe PMC unique candidates (ORCID + affiliation/domain queries) | 205 |
| Merged unique records | 224 |
| Verified research articles | **218** |
| Verified prior correction/corrigendum notices (`FP9`) | **2** |
| Excluded homonyms / conservative filter exclusions | **4** |
| Duplicate PMCIDs / DOIs among verified articles | **0 / 0** |

### Prior Correction Notices (`FP9`)
1. **2024** — *The Crop Journal* — `10.1016/j.cj.2024.01.003`: *Corrigendum to “GmTOC1b negatively regulates resistance to Soybean mosaic virus” [Crop J. 11 (2023) 1762–1773]*
2. **2024** — *aBIOTECH* — PMID `38974860` / `PMC11224158` / `10.1007/s42994-024-00161-9`: *Correction: Current overview on the genetic basis of key genes involved in soybean domestication*

### Excluded Records
- `10.3389/fpsyt.2022.976159` (PMID `36276313`, *Frontiers in Psychiatry*, 2022): Confirmed homonym (Shenzhen TCM Hospital clinical psychiatry study).
- *Artificial insemination assistor* (2012): Unrelated patent/record.
- `10.1016/j.plantsci.2026.113278` (PMID `42314839`, *Plant Science*, 2026): Conservative exclusion (inverted author string `Fanjiang K` in EPMC; non-OA / no PMCID / no direct PDF URL).
- `10.21203/rs.3.rs-205409/v1` (Research Square preprint, 2021): Conservative exclusion (missing affiliation metadata).

## 2. Legal Open-Access Harvest (Zero Paywall / 403 Bypass)

| Source Mode | Papers |
|---|---:|
| OA candidates (PMCID or direct PDF URL) | **143** (100 PMCID + 43 non-PMC direct PDF) |
| Harvested via AWS S3 `pmc-oa-opendata` native figures | **78** |
| Harvested via AWS S3 `pmc-oa-opendata` PDF fallback | **7** |
| Harvested via direct HTTP-200 legal OA PDF | **25** |
| **Total papers harvested & scanned** | **110** (`1,002` raw assets) |
| Skipped HTTP 403 (strictly no bypass) | 23 |
| Skipped HTTP 200 non-PDF landing pages | 10 |

## 3. Forensic Image Scan Pipeline & Results

- **Segmentation & indexing**: Atomic sub-panel extraction + native full-figure indexing yielded **4,450 indexed panels** (`3,884` sub-panels, `566` full figures; `2,463` classified bio-like).
- **Algorithms**: RootSIFT + BoVW TF-IDF (`K=512`, top-`2,000` cross-paper pairs) + exhaustive intra-paper verification + RANSAC partial-affine (`orig` + `hflip`, rotation-invariant) + interior `HP-NCC` / `NCC` / `Grad-NCC` + `IoA >= 0.35` self-overlap suppression.
- **Pairs verified**:
  - **Intra-paper**: **94,837** pairs screened (`5,767` raw hits: `3,137` cross-figure, `2,630` same-figure, `292` flip/rotated).
  - **Cross-paper**: **2,000** BoVW-shortlisted pairs verified (`131` raw hits, `60` bio-like).
  - **Exact cross-paper MD5 groups**: `34` — all attributable to duplicate OA indexing of the same article (e.g., `PMC10869327` vs `DOI_2d1cf1d621`, `PMC10236065` vs `DOI_c98496f76e`) or shared repository cover logos (`Hokkaido University Collection`).

## 4. Visual Inspection Summary (`30 / 30` Plates, `3.81 MB`)

Every single rendered Inferno diffmap plate in [plates/](file:///d:/coding/论文审查/reports/ranked_author_full_audits/fanjiang_kong/images/plates) was inspected visually:

- **Plates 01–07 (`cross`)**: Duplicate OA indexing of identical articles (`PMC10869327`/`DOI_2d1cf1d621` pages 15–20; `PMC10236065`/`DOI_c98496f76e` page 14) — **BENIGN**.
- **Plate 08 (`cross`)**: Hokkaido University Collection of Scholarly and Academic Papers repository cover logo — **BENIGN**.
- **Plates 09–18 (`intra_xfig`)**: Duplicate figure files inside AWS S3 PMC native buckets (`PMC10037154` `fig01–11` vs `fig13–23`; `PMC10363759` `fig01–06` vs `fig08–13`) — **BENIGN**.
- **Plates 19–20 (`intra_samefig`)**: Bar charts sharing identical axis/frame templates (`DOI_4167bb4cc7`, `PMC11917018`) with clearly distinct bar heights — **BENIGN**.
- **Plates 21–22, 24 (`intra_samefig`)**: Repeated schematic cartoon soybean plant anatomical diagram icons (`PMC12295661`, `DOI_b9e1c9a091`, `PMC8590347`) — **BENIGN**.
- **Plate 23 (`intra_samefig`)**: Repeated text label `"Domain"` (`PMC5033254`) — **BENIGN**.
- **Plates 25–27 (`intra_fliprot`)**: Rotated text/axis labels (`"35S:GFP-P"`, `"plant"`/`"dry"`, `"Plant height (cm)"`) — **BENIGN**.
- **Plates 28–30 (`intra_fliprot`)**: Two-bar chart panels (`PMC9129076`) matched after horizontal flip; Inferno diffmap confirms distinct bar heights and error bars — **BENIGN**.

### Secondary Non-Duplicate Top-100 Check
After filtering out duplicate-paper OA entries and S3 format duplicates from the top 100 hits:
- **11 remaining cross-paper hits**: exclusively Hokkaido University / publisher cover logos on `_p01.png`.
- **30 remaining intra-paper hits**: exclusively bar chart axis templates, cartoon soybean anatomical icons, and repeated text labels.

No photographic, Western-blot, gel, microscopy, or field-phenotype image duplication was found across the 110 audited legal OA publications.

## 5. Deliverables
- [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/fanjiang_kong/images/summary.json)
- [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/fanjiang_kong/images/image_verdicts.json)
- [report.md](file:///d:/coding/论文审查/reports/ranked_author_full_audits/fanjiang_kong/images/report.md)
- [plates/](file:///d:/coding/论文审查/reports/ranked_author_full_audits/fanjiang_kong/images/plates) (30 compact inspected JPEG plates, `3.81 MB`)
