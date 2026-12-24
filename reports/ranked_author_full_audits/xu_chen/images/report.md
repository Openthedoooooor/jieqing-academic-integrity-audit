# Modality 3: Legal OA Image Forensics Audit — Xu Chen (Rank 51)

- **Rank**: `R51`
- **ORCID**: `0000-0002-8425-036X`
- **OpenAlex**: `A5100385737`
- **Institution**: Sun Yat-sen Memorial Hospital, Sun Yat-sen University
- **Year Span**: `2009–2026`
- **Verdict Summary**:
  - **`0` unpatched L1 image duplications**
  - **`1` historical L1 duplication — ALREADY CORRECTED by publisher** (`PMC7057441` / `10.1136/jitc-2019-000157`, *JITC* 2020, corrected Apr 28, 2020 via `10.1136/jitc-2019-000157corr1` / `PMC7213908`)
  - **`1` paper (`2` plates) L2 transparency/redundancy note** (`PMC13623153` / `10.1371/journal.pone.0358533`, *PLOS One* 2026, first author)
  - **`37` rejected benign false positives** (strict 0% FP visual adjudication)

## 1. Identity-Pinned Corpus & Legal OA Coverage Denominator

| Metric | Count |
|---|---:|
| Total unified records (ORCID + EuropePMC, SYSU-pinned) | `196` |
| Primary research papers | `187` |
| Notices separated (errata / corrections / retractions) | `9` |
| Homonyms strictly purged (no ORCID & no SYSU affiliation) | `80` |
| Shared with R33 Tianxin Lin (primary papers) | `46` |
| Pre-Proofig (`<= 2021`) primary papers | `91` |
| **Legal OA papers harvested & scanned** | **`103 / 187` (`55.1%`)** |
| — via AWS S3 `pmc-oa-opendata` native figures | `98` (`667` native figures) |
| — via AWS S3 `pmc-oa-opendata` PDFs | `5` |
| — harvested papers shared with Tianxin Lin | `28` |
| — harvested Pre-Proofig (`<= 2021`) papers | `39` |
| Paywalled / closed / unavailable | `84` |

**Authorship roles (`N = 187`)**: `middle`: `128`, `last_author`: `29`, `first`: `24`, `unknown`: `6`.

> **Note on OpenAlex**: Author ID `A5100385737` was confirmed mapped to ORCID `0000-0002-8425-036X`; the OpenAlex `/works` endpoint returned HTTP 429 (shared-IP daily budget exhausted), so corpus assembly relied cleanly on ORCID + SYSU-pinned EuropePMC.

## 2. 2-Stage CV Screening Pipeline (Remote Linux Server, `OMP_NUM_THREADS=4`)

- **Total panels extracted**: `4,998` (`3,466` `bio_photo` + `1,532` `plot_or_diagram`)
- **Intra-paper exhaustive matching**: `181,749` pairs checked → `463` bio-photo verified hits (`71` intra-diff-figure, `392` intra-same-figure)
- **Cross-paper vectorized screening (8-orientation pHash + ORB/RANSAC + NCC)**: `76` shortlisted → `19` verified hits
- **Benign auto-tagged hits**: `381`
- **Elapsed matching time**: `20.0s`

## 3. Mandatory Visual Verification (`40` Evidence Plates + `3` Full Figures Inspected)

### Historical L1 Duplication — Already Corrected (`1`)
- **`PMC7057441` / `10.1136/jitc-2019-000157`** (*Journal for ImmunoTherapy of Cancer*, 2020; middle author; `shared_with_tianxin_lin=false`; `plates/plate_33.jpg`, `plates/verify_PMC7057441_Fig3.jpg`):
  - Blind CV detection flagged the right-most scatter plots in **Figure 3C** (Validation cohort `CD4+` T cells stratified by `HHLA2`) and **Figure 3D** (Validation cohort `CD4+` T cells stratified by `PD-L1`) with `pHash=2`, `NCC=0.9357`, `ORB_inliers=32`.
  - Live S3 notice verification confirmed this exact error is **already officially corrected** by **`10.1136/jitc-2019-000157corr1` (`PMC7213908`, published Apr 28, 2020)**: *"In this article, the last panels in figure 3C and 3D incorrectly show the same image. The corrected figure 3 is shown below."*
  - Strong positive-control validation of pipeline sensitivity; **NOT an unpatched issue**.

### L2 Transparency / Redundancy Note (`1` paper, `2` plates)
- **`PMC13623153` / `10.1371/journal.pone.0358533`** (*PLOS One*, 2026; first author; `shared_with_tianxin_lin=false`; `plates/plate_18.jpg`, `plates/plate_29.jpg`):
  - Identical TCGA-KIRC TIMER V2.0 correlation scatter plots (`cor=-0.254, p=3.05e-08` and `cor=-0.338, p=8.27e-14`) appear in both main **Fig 5** and Supplementary **S3 Fig** (whose caption describes *"Additional immune infiltration correlation analyses"*), with no explicit cross-reference. Genuine public-database plots; **minor transparency/redundancy note only, NOT fabrication**.

### Rejected Benign False Positives (`37` plates)
- Verified full-figure context exclusions:
  - `plates/plate_31.jpg` (`PMC6363426` / `10.1084/jem.20180661`, verified via `plates/verify_PMC6363426_Fig4.jpg`): legitimate split-channel fluorescence ROI enlargement (`DAPI/DiD/luciferase` vs `DAPI/luciferase`).
  - `plates/plate_34.jpg` (`PMC11407034` / `10.1016/j.jbo.2024.100626`, verified via `plates/verify_PMC11407034_gr4.jpg`): legitimate segmentation algorithm comparison (`Our method` vs `GoogLeNet`) on the same input CT slice.
- Distinct fluorescence / DAPI / colony-well / cell-cycle histogram / FACS / bar-chart / Kaplan-Meier pairs (`plate_01..14`, `plate_20..28`, `plate_30`, `plate_36`, `plate_38`, `plate_40`).
- Publisher graphical-abstract / mechanism-figure mirrors (`plate_15..17`, `plate_19`), UMAP recoloring (`plate_37`), repeated flowchart icons/legends (`plate_32`, `plate_35`, `plate_39`).

## 4. Live Crossref / EuropePMC Notices Among Candidate DOIs (`27` DOIs checked)

- `10.1038/s41467-026-71327-w` → Correction `10.1038/s41467-026-77322-5` (`shared_with_tianxin_lin=true`)
- `10.1136/jitc-2019-000157` → Correction `10.1136/jitc-2019-000157corr1` (`PMC7213908`, directly confirms `plate_33.jpg`)

## 5. Overlap with R33 Tianxin Lin & Hygiene

- `28 / 103` harvested OA papers are shared with **Tianxin Lin (R33)**; **0 unpatched L1 issues** were found in the shared subset (fully concordant with R33's `0` L1 image audit).
- Zero original PDFs synced locally; zero `/home/` paths or raw emails in any deliverable; bulky raw PDFs/images/panels cleaned on R2.
