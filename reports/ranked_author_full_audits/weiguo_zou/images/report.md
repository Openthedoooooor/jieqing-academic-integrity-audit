# Full-Career Legal OA Image Forensics Audit — Weiguo Zou (邹卫国)

- **Rank / Batch**: Rank #16 (Batch 4)
- **ORCID**: `0000-0003-2516-0302` | **OpenAlex ID**: `A5022404028`
- **Primary Affiliation**: CAS Center for Excellence in Molecular Cell Science (CEMCS/SIBCB), University of Chinese Academy of Sciences (UCAS)
- **Audit Date**: `2026-12-24`
- **Access Policy**: Strictly legal Open Access only (`pmc-oa-opendata` AWS S3 public bucket + direct HTTP-200 OA publisher PDFs; **zero** paywall or 403 bypasses).

## Executive Summary

| Metric | Result |
|---|---:|
| Disambiguated main research papers (2001–2026) | **118** |
| Official editorial / notice records (logged separately) | **3** |
| Homonyms / ambiguous records excluded | **0** |
| Papers with PMCID | **74** |
| Legal OA targets attempted | **85** |
| Legal OA PDFs successfully harvested | **56** (65.9% of OA targets; 47.5% of career) |
| OA PDFs yielding valid atomic sub-panels | **55** |
| Raw / boilerplate-purged / valid / RootSIFT-indexed sub-panels | 3,109 / 65 / 3,044 / **3,011** |
| Exhaustive intra-paper pairs checked | **90,005** (276 raw hits) |
| Cross-paper BoVW/FLANN top-K pairs checked (`K ≤ 2,000`) | **2,000** (1 raw hit) |
| Horizontal-flip (`hflip`) intra-paper pairs checked | **2,500** (0 raw hits) |
| Compact 300-DPI Inferno diffmap plates rendered & visually inspected | **28** (**1.73 MB** total) |
| **Confirmed L1 cross-treatment image fabrication** | **0** |
| **Qualified L2 undisclosed control reuse** | **0** |
| **Suspicious / unresolved image candidates** | **0** |

> **Verdict**: Across the **55 legal OA papers (3,011 RootSIFT-indexed sub-panels)** scanned in this image forensics audit, **0** confirmed image duplications, fabrications, or undisclosed control reuses were found. Every one of the **28 visually inspected top-ranked candidate plates** (including the sole cross-paper hit) was adjudicated as a **benign artifact** (PDF overlay layers, repeated text/axis labels, journal logo, schematic icons, same-FOV channel split/merge, nested sub-crop, or distinct plots sharing an identical template).

## Official Publisher Notices (Logged Separately — FP9 Separation)

The following **3** publisher notice records linked to Weiguo Zou (`0000-0003-2516-0302`) were identified during bibliography disambiguation and are tracked separately from the automated CV image scan:

1. **2026 — Retraction** (`10.1172/jci204387`, `PMC12867159`, *Journal of Clinical Investigation*, Zou position: `last`)  
   *Retraction for Lkb1 deletion in periosteal mesenchymal progenitors induces osteogenic tumors through mTORC1 activation*
2. **2021 — Correction / Erratum** (`10.1038/s41413-021-00160-2`, `PMC8313643`, *Bone Research*, Zou position: `last`)  
   *Correction: H3K36 methyltransferase NSD1 regulates chondrocyte differentiation for skeletal development and fracture repair*
3. **2018 — Reply Letter** (`10.1038/s41556-018-0076-5`, *Nature Cell Biology*, Zou position: `first`)  
   *Reply to ‘Dissecting the role of miR-140 and its host gene’*

*(Note: The original 2021 Bone Research paper `10.1038/s41413-021-00148-y` / `PMC8185073` is in the harvested OA image corpus; its only top CV hit, Plate #06, was a benign PDF overlay layer containing dotted digit outlines.)*

## Visual Inspection Breakdown (All 28 Rendered Plates)

| Artifact Class | Count | Inspected Plates |
|---|---:|---|
| Repeated text / treatment x-axis labels | 7 | #08, #09, #10, #15, #18, #19, #25 |
| PDF layered composite / overlay xrefs | 6 | #02, #03, #04, #05, #06, #22 |
| Cartoon schematic icons | 5 | #12, #13, #17, #26, #27 |
| Same-FOV fluorescence channel split / merge | 2 | #11, #14 |
| Distinct bar charts (identical template) | 2 | #20, #21 |
| Publisher journal logo (*PLOS Biology*) | 1 | #01 (**sole cross-paper hit**) |
| Repeated y-axis label crop | 1 | #07 |
| Nested sub-panel crop self-overlap | 1 | #16 |
| Distinct microscopy images sharing text labels | 1 | #23 |
| Distinct Circos plots (identical ring template) | 1 | #24 |
| Distinct ATAC/ChIP-seq heatmaps (shared template) | 1 | #28 |
| **Total inspected** | **28** | **0 confirmed duplications** |

### Key Adjudication Highlights

- **Sole cross-paper hit — Plate #01** ([plate_01_cross_PMC6629148_PMC6233919.jpg](plates/plate_01_cross_PMC6629148_PMC6233919.jpg)): `NCC=1.0000`, `191/191` inliers — identical *PLOS Biology* journal header logo across `10.1371/journal.pbio.3000350` (2019) and `10.1371/journal.pbio.2006522` (2018).
- **Highest-ranked intra-paper hits — Plates #02–#04** ([plate_02_intra_PMC5635215_PMC5635215.jpg](plates/plate_02_intra_PMC5635215_PMC5635215.jpg)): `NCC=0.9999–1.0000`, `284–293` inliers — PDF layered composite (`xref_100` vs `xref_102`) on page 7 of `10.1038/cdd.2017.110` (2017).
- **Cross-page intra-paper hits — Plates #13, #17, #23**: Cartoon mouse/fracture icon (`10.1038/s41418-024-01429-9`), cartoon scaffold/mouse icon (`10.1038/s41467-022-32868-y`), and distinct `TUNEL/DAPI` images sharing text labels (`10.1038/s41418-026-01809-3`).

## Scope & Limitations

- Only strictly legal OA papers accessible via public `pmc-oa-opendata` AWS S3 or HTTP-200 publisher OA PDFs were downloaded (**56/85** OA targets; **29** targets were unavailable or returned HTTP 403/non-PDF responses and were skipped without bypass).
- Cross-paper comparison used BoVW/FLANN TF-IDF cosine retrieval capped at the top `K = 2,000` cross-paper pairs; intra-paper comparison was exhaustive (`90,005` pairs).
- All deliverables in this directory contain **zero** PDFs, **zero** owner PII, **zero** SSH connection details, and **zero** remote server paths.
