# Legal OA Image Forensics Audit — Yong Liu (刘勇)

- **Batch / Rank**: Batch 9 #1 — R41
- **Target Author**: Yong Liu (刘勇), College of Life Sciences / Frontier Science Center for Immunology and Metabolism, Wuhan University (formerly Institute for Nutritional Sciences, SIBS CAS Shanghai)
- **ORCID**: `0000-0001-7771-4181` | **OpenAlex**: `A5100371096`
- **Career Span**: 1996–2026
- **Policy**: Strictly legal Open Access only (AWS S3 `pmc-oa-opendata` native figures/PDFs + HTTP-200 publisher OA PDFs; zero paywall/403 bypass). Heavy compute executed exclusively on remote Linux compute node.

---

## 1. Corpus Disambiguation & Extreme Homonym Purge

OpenAlex profile `A5100371096` was found to be **heavily conflated** across dozens of unrelated "Yong Liu" authors (Nankai University, Shandong Second Medical University, Henan University, Tianjin Medical University, etc.), with the target ORCID stamped onto non-ORCID OpenAlex records. To guarantee zero homonym contamination, OpenAlex profile attribution alone was disallowed; retention required direct presence in `pub.orcid.org/v3.0/0000-0001-7771-4181`, EuropePMC author-level ORCID match with WHU/SIBS or domain confirmation, or verified Wuhan University / SIBS CAS Nutritional Sciences affiliation + domain anchor.

| Metric | Count |
| --- | ---: |
| Raw merged records (OpenAlex + ORCID + EuropePMC + PubMed notices) | 257 |
| **Purged homonyms** | **121** |
| Prior notices (Correction/Erratum) | 1 |
| **Identity-pinned primary papers** | **135** |
| — `orcid_verified` | 121 |
| — `whu_sibs_verified` | 10 |
| — `epmc_orcid+whu_sibs_or_domain` | 4 |
| Papers with PMCID | 73 |

---

## 2. Legal OA Harvest & Panel Extraction

| Metric | Count |
| --- | ---: |
| Primary papers evaluated | 135 |
| **`oa_harvested`** | **42** |
| — AWS S3 `pmc-oa-opendata` native figures | 30 |
| — Publisher direct OA PDF (HTTP 200 `%PDF`) | 10 |
| — AWS S3 `pmc-oa-opendata` OA PDF | 2 |
| `paywalled_or_403` (skipped, no bypass) | 33 |
| `no_oa_url` | 59 |
| `http_200_non_pdf` | 1 |
| Papers with extracted panels | **41** |
| **Total panels extracted** | **2,349** (1,336 full + 1,013 atomic sub-panels) |

---

## 3. Bounded Scalable Matching Results

- **Feature-indexed atomic panels**: 1,957
- **Intra-paper exhaustive pairs checked**: 51,843
- **Cross-paper BoVW/LSH shortlist**: 2,000 (capped from 67,986 raw voted pairs)
- **Total geometrically verified hits**: 570 (`intra_samefig`: 311, `intra_xfig`: 206, `intra_fliprot`: 29, `cross`: 19, `cross_fliprot`: 5)
- **Auto-tags**: `none`: 221, `same_fig_plot_template`: 184, `plot_or_text_template`: 86, `same_fig_channel_split`: 74, `same_fig_roi_inset`: 5
- **Candidate plates rendered & visually inspected**: **32 / 32** (1.90 MB total)

---

## 4. Visual Adjudication Summary

- **Confirmed L1 unretracted image duplications (different experimental conditions / fabrication)**: **0 / 41 (0.00%)**
- **Confirmed L2 undisclosed same-control representative image reuse**: **1 / 41 (2.44%)**
- **Benign plates visually inspected & cleared**: **31 / 32**
- **Prior Correction Notice (FP9)**: **1** (`PMC7040005` / `10.1038/s41419-020-2346-y`)

### Notable Findings Verified on Full-Page PDFs

1. **L2 — Undisclosed Same-Control Reuse (`Plate 22`, `PMC6805898`)**
   - **Paper**: Yan et al., *Cell Death & Disease* (2019) 10:800 (`10.1038/s41419-019-2039-6`, PMID `31641108`), *"IRE1 promotes neurodegeneration through autophagy-dependent neuron death in the Drosophila model of Parkinson's disease."*
   - **Panels**: **Fig. 1a** (top-left light micrograph, labeled `GMR-Gal4 > +`) vs **Fig. 5d** (right block, top-left light micrograph, labeled `GMR-Gal4 > +`).
   - **Metrics**: `inliers=47/52`, `NCC=0.808`, `scale=1.02`, `rot=-0.2°` (paired SEM micrographs are distinct).
   - **Adjudication**: Both panels represent the **exact same wild-type control genotype (`GMR-Gal4 > +`)** within the same article; therefore this is **not** data fabrication or misrepresentation of distinct experimental conditions (**not L1**). However, the reuse of the control light micrograph from Fig. 1a in Fig. 5d is **not explicitly acknowledged** in the Fig. 5d caption or in the published 2020 Correction (`10.1038/s41419-020-2346-y`, `PMC7040005`, PMID `32094323`, which corrected mislabeled fly stocks in Methods and Supplementary Fig. 5 only). Classified fairly as **L2 (undisclosed same-control representative image reuse)**.

2. **Benign — Same-Cohort Baseline Continuation (`Plate 18`, `PMC10325996`)**
   - **Paper**: *Nature Communications* (2023) 14:3982 (`10.1038/s41467-023-39713-w`).
   - **Panels**: **Fig. 2g** vs **Fig. 3c** energy expenditure (`EE`, kcal/kg/hr) curves for `WT` vs `H1.2AKO` (`n = 6/group`).
   - **Adjudication**: Full-page verification confirms the left (`Light`) phase corresponds to the same 22 °C baseline period of the same cohort, while the right (`Dark`) phase diverges under 6 °C cold exposure in Fig. 3c. **Benign.**

3. **Remaining 30 Plates**:
   - Bar-chart plot templates (`Plates 01–10, 12–13, 15–16, 19–21, 24`)
   - Pathway schematic base-anatomy template (`Plate 11`, `PMC11343597` mouse vs human model diagrams)
   - Text/scalebar match across distinct IF micrographs (`Plate 14`, `PMC6805898`)
   - 90°-rotated IF panel grid layouts (`Plates 17, 23`, `PMC12895024`)
   - Same-figure fluorescence channel splits (`Plates 25–27, 29–31`)
   - Overlapping schematic sub-crops (`Plate 28`, `PMC9446657`)
   - Same-figure scRNA-seq embedding plots (`Plate 32`, `PMID43015466`)

All plates, verification pages, and JSON manifests are archived under [images](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yong_liu/images/).
