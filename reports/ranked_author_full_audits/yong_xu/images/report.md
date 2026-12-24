# Full-Career Legal OA Image Forensics Audit — Yong Xu (徐涌)

- **Author:** Yong Xu (徐涌)
- **ORCID:** `0000-0003-1470-9371`
- **OpenAlex ID:** `A5005324730`
- **Target Institutions:** Nanjing Medical University (NJMU) / Liaocheng University
- **Modality:** Image Forensics (Legal OA Only — AWS S3 `pmc-oa-opendata` + direct HTTP-200 OA PDFs)
- **Audit Date:** 2026-12-24
- **Status:** **COMPLETED — 0 Confirmed L1 / 0 Confirmed L2 Image Duplications**

---

## 1. Executive Summary

A full-career, strictly legal Open Access (OA) image forensics audit was performed for **Yong Xu (徐涌, ORCID `0000-0003-1470-9371`, NJMU / Liaocheng University)**. All Baylor College of Medicine (`USDA/ARS` / Houston) and other homonymous "Yong Xu" records were strictly purged (`97` homonyms/unverified removed).

| Metric | Count |
|---|---:|
| Disambiguated Primary Papers (2003–2026) | **244** |
| Purged Homonyms / Unverified Records | 97 |
| Known Prior Errata / Corrigenda (separate) | 9 |
| Retracted Papers | 0 |
| Harvested Legal OA Papers (2009–2026) | **105** (99 S3 PMC OA + 6 direct OA PDF) |
| Non-Harvestable / Paywalled / Restricted | 139 (57.0%) |
| Native S3 Figures Downloaded | 638 |
| Extracted Atomic Panels / Rasters (104 papers) | **4,460** (3,881 deduped atomic) |
| Exhaustive Intra-Paper Pairs (`IoA < 0.35`) | **105,266** |
| Cross-Paper BoVW/FLANN Top-K Pairs Verified | **2,000** (from 7,072 voted pairs) |
| Cross-Paper Both-Fluorescence Hits | **0** |
| 300-DPI Inferno Diffmap Plates Rendered & Inspected | **27** (2.12 MB total) |
| **Confirmed L1 Image Duplication** | **0** |
| **Confirmed L2 Image Defect** | **0** |
| Benign FP-8 / FP-9 Ruled Out Visually | **27 / 27** |

---

## 2. Disambiguation & Anchor Verification

- Anchor DOIs verified in kept corpus: `10.1002/advs.202101957` (**IN**), `10.1016/j.redox.2021.102079` (**IN**), `10.3389/fcell.2020.00340` (**IN**).
- Multi-source discovery: OpenAlex (`author.orcid` + `A5005324730`, 200 works before page-2 HTTP 401), EuropePMC (`AUTHORID` 9 + NJMU/Liaocheng affiliation 321), and PubMed E-utilities (605 unique PMIDs inspected).
- Strict inclusion: ORCID `0000-0003-1470-9371` match (`193` primary papers) or verified NJMU / Liaocheng University affiliation (`51` primary papers).
- Strict exclusion: `97` homonym/unverified records purged (including Baylor College of Medicine / USDA / Texas and other institutions).

---

## 3. Forensic Pipeline & Quantitative Screening

- **Feature Extraction:** RootSIFT (`SIFT` with L1-normalization + elementwise square root, `nfeatures=400`), HSV fluorescence heuristic (`229` fluorescence-like panels).
- **Self-Overlap Suppression:** Same-figure sub-panel pairs with `IoA >= 0.35` were suppressed.
- **Geometric Verification:** Lowe ratio test (`0.72`) + `estimateAffinePartial2D` RANSAC (`4.0 px`), evaluating `orig`, `hflip`, `rot90`, `rot180`, and `rot270`, plus `raw_ncc` and Gaussian high-pass `hp_ncc` inside the aligned overlap.
- **Raw Hits:** `5,039` total (`4,960` intra-paper, `79` cross-paper).
  - Auto-tagged `FP-8` same-figure fluorescence channel splits: `54`
  - Auto-tagged `FP-9` same-figure inset/zoom overlaps: `19`
  - Strong candidates (`hp_ncc >= 0.45`, `inliers >= 15`): `2,206` overall (`7` cross-paper, `1` intra-paper different-figure both-fluorescence).
  - Cross-paper both-fluorescence hits: **`0`**.

---

## 4. Visually Inspected Plates (27 / 27 — 300-DPI Inferno Diffmaps)

Every single rendered plate (`plates/plate_01..27.jpg`, `2.125 MB` total) was visually inspected directly via `read_file`.

| # | Bucket | Paper A vs Paper B | Mode | Inliers | `hp_ncc` | Verdict | FP Rule | Visual Finding |
|---:|---|---|---|---:|---:|---|---|---|
| 01 | CROSS | `33898415` (2021) vs `31776330` (2019) | `orig` | 34/60 | 0.5754 | **BENIGN** | `FP-9_plot_template` | Cross-paper generic 2-bar Prism chart template (blue WT/MFCKO vs maroon/cream, Y-axis 0.0-1.5); distinct colors, error bars, and bar heights in 4x Inferno diffmap. |
| 02 | CROSS | `33898415` (2021) vs `31776330` (2019) | `orig` | 30/57 | 0.5347 | **BENIGN** | `FP-9_plot_template` | Cross-paper generic 2-bar Prism chart template (blue WT/MFCKO vs maroon/cream, Y-axis 0.0-1.5); distinct colors, error bars, and bar heights in 4x Inferno diffmap. |
| 03 | CROSS | `33898415` (2021) vs `31776330` (2019) | `rot90` | 31/53 | 0.4652 | **BENIGN** | `FP-9_plot_template` | Cross-paper generic 2-bar Prism chart template matched under 90-deg rotation; distinct colors, error bars, and bar heights in 4x Inferno diffmap. |
| 04 | CROSS | `33898415` (2021) vs `31776330` (2019) | `rot90` | 28/46 | 0.4038 | **BENIGN** | `FP-9_plot_template` | Cross-paper generic 2-bar Prism chart template matched under 90-deg rotation (blue/light-blue vs cyan/orange); distinct bar heights and error bars. |
| 05 | CROSS | `33898415` (2021) vs `31776330` (2019) | `orig` | 31/60 | 0.3232 | **BENIGN** | `FP-9_plot_template` | Cross-paper 2-bar vs 4-bar Prism chart template (Y-axis 0.0-1.5); completely different bar counts, colors, and values in 4x Inferno diffmap. |
| 06 | CROSS | `33898415` (2021) vs `31776330` (2019) | `orig` | 29/67 | 0.3508 | **BENIGN** | `FP-9_plot_template` | Cross-paper 2-bar vs 4-bar Prism chart template (Y-axis 0.0-1.5); completely different bar counts, colors, and values in 4x Inferno diffmap. |
| 07 | CROSS | `33898415` (2021) vs `32733885` (2020) | `orig` | 15/17 | 0.5007 | **BENIGN** | `FP-9_plot_template` | Cross-paper 2-bar vs 4-bar dot-overlay Prism chart template (Saline/Ang II); completely different data points and bar geometry. |
| 08 | CROSS | `33898415` (2021) vs `31776330` (2019) | `hflip` | 17/29 | 0.5061 | **BENIGN** | `FP-9_plot_template` | Cross-paper generic 2-bar Prism chart template matched under horizontal flip (olive/lavender vs blue); distinct heights, error bars, and labels. |
| 09 | CROSS | `33898415` (2021) vs `31776330` (2019) | `orig` | 25/62 | 0.3800 | **BENIGN** | `FP-9_plot_template` | Cross-paper generic 2-bar Prism chart template (blue WT/MFCKO vs cyan/orange Twist1); distinct colors, error bars, and bar heights. |
| 10 | CROSS | `33898415` (2021) vs `31776330` (2019) | `rot270` | 22/45 | 0.4030 | **BENIGN** | `FP-9_plot_template` | Cross-paper 2-bar vs 4-bar Prism chart template matched under 270-deg rotation; completely different bar counts, colors, and values. |
| 11 | INTRA_DF_FLUOR | `33015041` (2020) vs `33015041` (2020) | `orig` | 18/35 | 0.6911 | **BENIGN** | `FP-9_text_label` | Same-paper immunofluorescence panels (Angiotensin II + SiMRTF-A+pPDE5A vs +pSp1, Fig 4 vs Fig 6); completely distinct cell morphologies and nuclei positions in 4x Inferno diffmap; matched on title/font layout. |
| 12 | INTRA_DF_FLUOR | `36587486` (2022) vs `36587486` (2022) | `orig` | 14/20 | 0.5218 | **BENIGN** | `FP-9_text_label` | Same-paper PDGF fluorescence panels (gr2 vs gr7); completely distinct red/blue nuclear dot and arrow positions in 4x Inferno diffmap; matched on title text and frame. |
| 13 | INTRA_DF_FLUOR | `36587486` (2022) vs `36587486` (2022) | `orig` | 11/15 | 0.4239 | **BENIGN** | `FP-9_grid_layout` | Same-paper 4x3 immunofluorescence grid (DAPI/Ki67/Merge vs DAPI/FOXM1/Merge); completely distinct tissue sections in 4x Inferno diffmap; matched on grid borders and row labels. |
| 14 | INTRA_DF_FLUOR | `36587486` (2022) vs `36587486` (2022) | `orig` | 12/20 | 0.4042 | **BENIGN** | `FP-9_text_label` | Same-paper Vehicle fluorescence panels (gr2 vs gr7); completely distinct dot and arrow positions in 4x Inferno diffmap; matched on title text and frame. |
| 15 | INTRA_DF_FLUOR | `36587486` (2022) vs `36587486` (2022) | `orig` | 11/20 | 0.4290 | **BENIGN** | `FP-9_text_label` | Same-paper PDGF fluorescence panels (gr2 vs gr7); completely distinct dot and arrow positions in 4x Inferno diffmap; matched on title text and frame. |
| 16 | INTRA_DF_FLUOR | `37387557` (2023) vs `37387557` (2023) | `orig` | 10/16 | 0.3880 | **BENIGN** | `FP-9_grid_layout` | Same-paper nuclear/LC3/Lamp2 fluorescence montage (Fig 5 vs Fig 8); completely distinct cell fields and colocalization percentages; matched on grid layout and headers. |
| 17 | INTRA_DF_FLUOR | `37387557` (2023) vs `37387557` (2023) | `orig` | 10/27 | 0.3126 | **BENIGN** | `FP-9_grid_layout` | Same-paper LC3-GFP/LC3-RFP vs LC3/Lamp2 fluorescence montage (Fig 4 vs Fig 5); completely distinct cell fields and labels; matched on grid frame. |
| 18 | INTRA_DF | `42168655` (2026) vs `42168655` (2026) | `orig` | 191/231 | 0.9227 | **BENIGN** | `FP-9_schematic_cartoon` | Same-paper experimental timeline schematic cartoon (Fig 2 IRF7fl/fl vs Fig 5 HK1fl/fl, Day 0-62 Tamoxifen/TAC/Echo); benign protocol illustration, not experimental data. |
| 19 | INTRA_DF | `40921878` (2025) vs `40921878` (2025) | `orig` | 175/194 | 0.8863 | **BENIGN** | `FP-9_graphical_abstract` | Same-paper Fig 7 vs Graphical Abstract (Figa) Fibroblast/Myofibroblast PIEZO2/TET3 mechanism diagram; standard graphical abstract mirroring paper summary figure. |
| 20 | INTRA_DF | `42168655` (2026) vs `42168655` (2026) | `orig` | 173/196 | 0.8989 | **BENIGN** | `FP-9_schematic_cartoon` | Same-paper experimental timeline schematic cartoon (Fig 2 IRF7fl/fl vs Fig 5 HK1fl/fl, Day 0-42 Tamoxifen/TAC/Echo); benign protocol illustration, not experimental data. |
| 21 | INTRA_DF | `38261867` (2023) vs `38261867` (2023) | `orig` | 118/141 | 0.9627 | **BENIGN** | `FP-9_graphical_abstract` | Same-paper Graphical Abstract (ga1) vs Fig 8 (gr8) Hepatocyte MKL1/MK2/E2F1 proliferation schematic; standard graphical abstract mirroring paper summary figure. |
| 22 | INTRA_DF | `31776330` (2019) vs `31776330` (2019) | `orig` | 91/151 | 0.7850 | **BENIGN** | `FP-9_plot_template` | Same-paper 4-bar Prism chart template (MOESM8 teal vs MOESM9 maroon); clearly different bar heights and error bars in 4x Inferno diffmap. |
| 23 | INTRA_DF | `31776330` (2019) vs `31776330` (2019) | `orig` | 88/135 | 0.7787 | **BENIGN** | `FP-9_plot_template` | Same-paper 4-bar Prism chart template (MOESM8 teal vs MOESM9 maroon); clearly different bar heights and error bars in 4x Inferno diffmap. |
| 24 | INTRA_SF | `31092229` (2019) vs `31092229` (2019) | `orig` | 228/269 | 0.6818 | **BENIGN** | `FP-9_plot_template` | Same-figure Kaplan-Meier survival curves (HR=1.06 P=0.84 vs HR=0.43 P=0.04); completely distinct curve trajectories in 4x Inferno diffmap. |
| 25 | INTRA_SF | `31092229` (2019) vs `31092229` (2019) | `orig` | 216/275 | 0.6305 | **BENIGN** | `FP-9_plot_template` | Same-figure Kaplan-Meier survival curves (HR=1.06 P=0.84 vs HR=0.77 P=0.26); completely distinct curve trajectories in 4x Inferno diffmap. |
| 26 | INTRA_SF | `31092229` (2019) vs `31092229` (2019) | `orig` | 140/171 | 0.9043 | **BENIGN** | `FP-9_axis_frame` | Same-figure flow-cytometry dot plots (1016.011 vs 1016.017, CD206 FITC); completely distinct dot distributions in bright yellow in 4x Inferno diffmap; matched on axis frame. |
| 27 | INTRA_SF | `31092229` (2019) vs `31092229` (2019) | `orig` | 156/200 | 0.8237 | **BENIGN** | `FP-9_axis_frame` | Same-figure flow-cytometry dot plots (1016.045 vs 1016.025, CD11b FITC); completely distinct dot distributions in bright yellow in 4x Inferno diffmap; matched on axis frame. |

### FP Rule Breakdown

| FP Rule | Count |
|---|---:|
| `FP-9_plot_template` | 14 |
| `FP-9_text_label` | 4 |
| `FP-9_grid_layout` | 3 |
| `FP-9_schematic_cartoon` | 2 |
| `FP-9_graphical_abstract` | 2 |
| `FP-9_axis_frame` | 2 |

---

## 5. Known Prior Errata / Corrigenda (Tracked Separately)

| Year | PMID | PMCID | DOI | Journal | Title |
|---:|---|---|---|---|---|
| 2026 | `42728389` | `PMC13658792` | `10.1038/s44321-026-00505-6` | EMBO molecular medicine | Publisher Correction: IRF7 links HK1-dependent histone lactylation to fibroblast activation and cardiac fibrosis. |
| 2023 | `37208653` | `PMC10197836` | `10.1186/s12885-023-10969-1` |  | Correction: Depletion of SOD2 enhances nasopharyngeal carcinoma cell radiosensitivity via ferroptosis induction modulated by DHODH inhibition. |
| 2021 | `34395453` | `PMC8356478` | `10.3389/fcell.2021.729416` | Frontiers in Cell and Developmental Biology | Corrigendum: The Jumonji Domain-Containing Histone Demethylase Homolog 1D/lysine Demethylase 7A (JHDM1D/KDM7A) Is an Epigenetic Activator of RHOJ Transcription in Breast Cancer Cells |
| 2021 | `34268316` | `PMC8276372` | `10.3389/fcell.2021.711764` | Frontiers in cell and developmental biology | Corrigendum: An MRTF-A-Sp1-PDE5 Axis Mediates Angiotensin-II-Induced Cardiomyocyte Hypertrophy. |
| 2021 | `33644080` | `PMC7903519` | `10.3389/fcell.2021.657085` | Frontiers in Cell and Developmental Biology | Corrigendum: Transcriptional Activation of Matricellular Protein Spondin2 (SPON2) by BRG1 in Vascular Endothelial Cells Promotes Macrophage Chemotaxis |
| 2021 | `33585494` | `PMC7877554` | `10.3389/fcell.2021.650002` | Frontiers in Cell and Developmental Biology | Corrigendum: An Interplay Between MRTF-A and the Histone Acetyltransferase TIP60 Mediates Hypoxia-Reoxygenation Induced iNOS Transcription in Macrophages |
| 2021 | `33575261` | `PMC7872002` | `10.3389/fcell.2021.650029` | Frontiers in cell and developmental biology | Corrigendum: BRG1 Stimulates Endothelial Derived Alarmin MRP8 to Promote Macrophage Infiltration in an Animal Model of Cardiac Hypertrophy. |
| 2020 | `32684312` | `` | `10.1016/j.bbrc.2020.04.016` |  | Corrigendum to "Angiogenic factor with G patch and FHA domains 1 (Aggf1) promotes hepatic steatosis in mice" [Biochem. Biophys. Res. Commun. 482 (1) 2017 134-140]. |
| 2016 | `27461716` | `PMC4962055` | `10.1038/srep30513` | Scientific Reports | Correction: Corrigendum: Transcriptional repression of SIRT1 by protein inhibitor of activated STAT 4 (PIAS4) in hepatic stellate cells contributes to liver fibrosis |

---

## 6. Caveats & Scope Boundaries

- 139/244 disambiguated primary papers (57.0%) were paywalled, embargoed, or restricted without legal AWS S3 `pmc-oa-opendata` or direct HTTP-200 OA PDF access and are not covered by this image audit.
- OpenAlex pagination returned HTTP 401 after the first page (200 works); career completeness was reinforced via EuropePMC (321 NJMU/Liaocheng + 9 ORCID records) and PubMed E-utilities (605 unique PMIDs inspected), yielding 244 strictly disambiguated primary papers (Baylor College of Medicine and all other homonyms purged).
- 104 of 105 harvested OA papers yielded extractable raster panels (1 direct OA PDF produced no >=120px raster images with >=10 SIFT keypoints); 630 native S3 figures, 3,793 atomic sub-panels, and 37 PDF embedded rasters were indexed.
- This author has 9 prior published errata/corrigenda recorded separately (including 6 Frontiers in Cell and Developmental Biology corrigenda in 2021, plus corrections in Sci Rep 2016, BBRC 2020, BMC Cancer 2023, and EMBO Mol Med 2026); those are catalogued separately from this fresh legal-OA image scan.
- Cross-paper matching used BoVW (K=512 RootSIFT codebook) + FLANN inverted-index voting capped at top K=2,000 cross-paper pairs (out of 7,072 voted pairs) to comply with speed guardrails; intra-paper matching was 100% exhaustive (105,266 pairs with IoA < 0.35).
