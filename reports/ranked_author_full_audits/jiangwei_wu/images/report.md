# Modality 3: Legal OA Image Forensics Report — Rank 108: Jiang Wei Wu (`吴江维`)

- **Target PI**: Jiang Wei Wu (`吴江维`), College of Animal Science and Technology, Northwest A&F University
- **Identifiers**: ORCID `0000-0002-6183-6368` | OpenAlex `A5108608848`
- **Seed DOIs**: `10.1371/journal.pbio.3003581` (`PMC12851441`), `10.1371/journal.pbio.3004061` (`PMC13686457`)
- **Audit Date**: 2026-12-24
- **Compute**: Remote Linux server R2 (104 CPUs), strictly `4` workers / `cv2.setNumThreads(1)`

---

## 1. Disambiguated OA Corpus & Exact Clean Denominators

- **Disambiguated Works Harvested**: `46` unique works (`Jiawei Wu` / `Jianwei Wu` homonyms strictly purged via ORCID + affiliation matching).
- **PMCID OA Works**: `23` total (`1` pure review excluded: `PMC8321846`, *Advances in Nutrition* 2021).
- **Primary Research OA Papers Harvested (AWS S3 `pmc-oa-opendata.s3.amazonaws.com`)**: **`22 / 22 (100.0%)`** (`20` via `s3_imgs`, `2` via `s3_pdf` extraction).
  - Total full high-resolution figures: **`245`**
  - Total segmented atomic sub-panels: **`2,133`** (`1,685` non-sparse panels screened across `D4` orientations)
  - Exact SHA-256 byte-identical full-figure duplicates: **`0`**

| Metric | Count / Rate |
|---|---|
| Primary OA papers screened | **22** (2013–2026) |
| Full figures / Sub-panels | **245** / **2,133** |
| **L1** (Hard Raster/Blot/Microscopy Manipulation or Fabrication) | **0 / 22 (0.0%)** |
| **L2** (Confirmed Panel-Assembly / Duplicated-Chart Error) | **1 / 22 (4.5%)** |
| Clean primary papers (no L1) | **22 / 22 (100.0%)** |
| Clean primary papers (no L1 or L2) | **21 / 22 (95.5%)** |

---

## 2. Two-Stage CV Screening & Mandatory Local High-Res Visual Gate

- **Stage 1 & 2 Automated CV (`D4 dHash` + `FLANN-SIFT/RANSAC` + `Bio-HP-NCC`)**:
  - Total automated candidates: `694` (`455` same-figure, `206` cross-figure, `33` cross-paper)
  - Additional photo/blot/microscopy-only filtered pool: `89` (`59` same-figure, `29` cross-figure, `1` cross-paper)
- **Stage 3 Mandatory Local High-Res Visual Gate (`read_file`, `MediaResolution="high"`)**:
  - Inspected **`40` comparison plates** locally (`24` general top plates + `15` photo/blot/microscopy-only plates + `1` dedicated native-DPI verification plate for `PMC7072480`).
  - **39 / 40 plates** were confirmed **100% BENIGN false positives** (repeated chart text legends, bar rectangles, significance brackets, split-channel IF overlays, or distinct microscopy fields).
  - **1 / 40 (`PMC7072480`, Fig. 4C vs Fig. 5C)** was confirmed as a genuine **L2 unretracted panel-assembly / chart-duplication error**.

---

## 3. Verified Finding (`L2` — Panel-Assembly Error, Not Data Fabrication)

### `PMC7072480` — *Cells* (2020), `10.3390/cells9020331`, `PMID 32023857`
- **Title**: *A Potential Nutraceutical Candidate Lactucin Inhibits Adipogenesis through Downregulation of JAK2/STAT3 Signaling Pathway-Mediated Mitotic Clonal Expansion*
- **Authorship Role**: **Last / senior author** (`Jiang Wei Wu`)
- **Affected Panels**: **Figure 4C** vs **Figure 5C**
- **Evidence**:
  - Figure 4's caption and panels (`Fig. 4B`: 3 flow-cytometry plots `CTL`, `MDI`, `MDI+LA`; `Fig. 4D`: 2 groups `Control`, `Lactucin`) do **not** test or mention `Colivelin`.
  - Yet **Figure 4C** displays a **5-bar stacked chart** (`Ctrl`, `MDI`, `Colivelin`, `Lactucin`, `Lactucin+Colivelin`) that is **identical** to **Figure 5C** (where `Colivelin` is formally tested across 5 flow-cytometry plots in `Fig. 5B`).
  - Quantitative alignment metrics: `SIFT good matches = 38`, `RANSAC inliers = 21`, `hp_ncc = 0.889`, `raw_ncc = 0.976`, mean measured stacked-bar percentage difference = `1.31%` (within JPEG anti-aliasing tolerance).
- **Live Notice / Retraction Status**:
  - **Crossref API**: `updated-by: None`, `update-to: None`
  - **PubMed API (`esummary`)**: Unretracted (`pubtype: ['Journal Article', "Research Support, Non-U.S. Gov't"]`)
- **Verified Plate**: [VERIFIED_L2_PMC7072480_Fig4C_vs_Fig5C.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jiangwei_wu/images/plates/VERIFIED_L2_PMC7072480_Fig4C_vs_Fig5C.jpg)
- **Calibrated Interpretation**: Editorial / figure-assembly copy-paste error (`L2`, **not** evidence of data fabrication). A brief publisher corrigendum replacing Figure 4C with the 3-condition chart corresponding to Figure 4B would fully resolve the discrepancy.

---

## 4. Hygiene & Cleanup Verification

- All synced JSON/MD deliverables verified free of server home-directory paths and raw email addresses.
- Bulky temporary image/PDF/panel/XML directories on R2 cleaned up after plate generation and verification.
