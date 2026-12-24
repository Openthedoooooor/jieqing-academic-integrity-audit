# Full-Career Legal OA Image Forensics Audit — R35 Baosheng Guo (郭保生)

- **Target**: Baosheng Guo (郭保生), Nanjing Drum Tower Hospital / Nanjing University Medical School (earlier Hong Kong Baptist University / CUHK)
- **Identifiers**: ORCID `0000-0002-4510-5418` | OpenAlex `A5080047229`
- **Batch**: Batch 7 #5 — R35
- **Legal Access Policy**: Strictly legal Open Access only (`pmc-oa-opendata` AWS S3 native high-res figures + direct HTTP-200 OA PDFs). Zero paywall/403 bypassing.

## 1. Corpus Disambiguation & Legal OA Coverage Denominator

| Metric | Count |
| --- | ---: |
| Identity-pinned career corpus (2008–2026) | **109** |
| Purged homonyms (20 EuropePMC + 1 OpenAlex Shengjing Hospital IJMM) | **21** |
| Works with PMCID | **46** |
| OA-flagged works | **57** |
| **Legally harvested OA papers (`oa_harvested`)** | **42** |
| — via AWS S3 `pmc-oa-opendata` native figures | **39** (280 native figures) |
| — via direct legal OA PDF (unique non-S3 papers) | **3** (21 PDFs total incl. overlap) |
| Paywalled / HTTP 403 / no OA link | **61** (54 no OA link + 7 HTTP 403/non-PDF) |
| OA link failed | **1** |
| Skipped corrections / errata | **5** |

## 2. Sub-Panel Extraction & Bounded SIFT/BoVW Matching

- **Total panels extracted**: **1,782** (`1,143` rich non-plot panels + `639` likely-plot/white-bg panels)
- **Panels SIFT-indexed**: **1,129**
- **Intra-paper exhaustive pairs checked** (`IoA < 0.35`): **24,186** → **659** verified hits
- **Cross-paper BoVW + pHash shortlist** (capped `K = 2,000`): **2,000** evaluated → **1** verified hit
- **Total verified geometric hits**: **660** (`same_figure`: 417, `cross_figure_intra`: 242, `cross_paper`: 1)
- **Auto-tags**: `candidate`: 550, `same_fig_channel_split`: 100, `same_fig_roi_inset`: 10
- **Plates visually inspected via `read_file`**: **32** top ranked side-by-side + Inferno diffmap plates + **5** targeted high-resolution verification crops (**37 total**)

## 3. Adjudicated Verdicts (0% False-Positive Discipline)

### Confirmed L1 Finding (1, Uncorrected)

- **`R35-IMG-01` — `PMC4735824` (*Scientific Reports*, 2016; DOI `10.1038/srep20300`; PMID `26831566`)**
  - **Title**: *Icaritin requires Phosphatidylinositol 3 kinase (PI3K)/Akt signaling to counteract skeletal muscle atrophy following mechanical unloading*
  - **Authors**: Zhang ZK, Li J, Liu J, **Guo B**, Leung A, Zhang G, Zhang BT *(Baosheng Guo is **4th of 7**, middle author — NOT first or corresponding author)*
  - **Issue**: Inside **Figure 7B**, the left quantification bar chart for **`n-FOXO1`** and the right quantification bar chart for **`n-FOXO3a`** are **duplicated bar-for-bar** (all 8 bar heights, SEM error bars, and `*` / `*#+` significance markers match; **162 SIFT inliers, 86.2% ratio, NCC = 0.802, scale = 1.005, rot = 0.0°**, bar-only aligned Pearson `r = 0.8641`). The accompanying **`t-FOXO1`** vs **`c-FOXO3a`** bar charts likewise share near-identical heights/error bars (**177 SIFT inliers, 85.5% ratio, NCC = 0.649**, bar-only aligned Pearson `r = 0.6244`). By contrast, the Western blots shown directly above in Figure 7A show visibly distinct band patterns between `t-FOXO1`/`t-FOXO3a` and `n-FOXO1`/`n-FOXO3a`.
  - **Live Erratum / Retraction Status**: **None** (Crossref `updated-by: none`; PubMed elink erratum/retraction: `False`).
  - **Evidence**: [plate_11_same_figure_162inl.jpg](plates/plate_11_same_figure_162inl.jpg), [plate_15_same_figure_177inl.jpg](plates/plate_15_same_figure_177inl.jpg), [verify_PMC4735824_f7.jpg](plates/verify_PMC4735824_f7.jpg).
  - **Fair Attribution**: Middle-author (4th/7) collaboration from CUHK/Shenzhen; flagged as an uncorrected L1 figure-duplication error in the published article without attributing primary figure-assembly fault to a middle author.

### Confirmed L2 Findings
- **0** confirmed L2 image duplications.

### Rejected False Positives / Benign Reuses (36 of 37 inspected)
- **`PMC13137847` vs `PMC9745557` (`plate_01`)**: Sole cross-paper hit (19 inliers) matched solely on identical text labels (`CD63;Dapi`, `CON`, `GW4869`); underlying fluorescence micrographs are completely distinct.
- **`PMC10229770` (`plate_06`)**: Benign experimental-design workflow schematic (Fig. 1) previewing Day 3 3D confocal image from Fig. 6.
- **`PMC12095588` (`plate_28`)**: Distinct PKH26/DAPI micrographs (`Fig. 2O` vs `Fig. 2G`) verified at high resolution; SIFT matched only text/dashed-line overlay.
- **`PMC13173924`, `PMC13780036`, `PMC12648000` (`plate_02–05, 10`)**: Benign graphical abstracts (`Figa`/`ga1`) repeating a schematic/figure from the same paper.
- **`PMC5798567` (`plate_07–09, 12, 14, 16–21, 27, 29–32`)**: Bar-chart text templates (`LNP-siRNA (Ihh+GAPDH)` / `siRNA (Ihh+GAPDH)`) with clearly different bar heights.
- **`PMC5269586`, `PMC11287067`, `PMC4632726`, `PMC13355937`, `PMC12415871`, `PMC5334543`, `PMC9745557`**: Repeated schematics, Venn-diagram layouts, distinct bar-chart heights, or fluorescence column-header templates.
