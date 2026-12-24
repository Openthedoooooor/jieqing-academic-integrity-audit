# Full-Career Legal OA Image Forensics Audit — Xia Zhu (朱霞)

- **Target Author**: Xia Zhu (朱霞), University of Science and Technology of China (USTC) — Division of Life Sciences and Medicine / First Affiliated Hospital of USTC
- **ORCID**: `0000-0001-6732-9570` | **OpenAlex**: `A5021264172`
- **Modality**: Legal Open-Access Image Forensics (Intra-paper exhaustive + Cross-paper bounded FLANN/RootSIFT/RANSAC/Bio-HP-NCC)
- **Audit Date**: `2026-12-24`
- **Headline Verdict**: **`0` Confirmed L1 Image Violations, `0` Confirmed L2 Image Defects — `5/5 (100.0%)` Harvested Legal OA Papers Visually Clean** across `34/34` visually inspected Inferno diffmap plates (`2.67 MB` total).

## 1. Strict Author Disambiguation & Exact Denominators

Homonyms — including Fourth Military Medical University psychology, Anhui Medical University pathology (`PMID 36417878`), and USTC electrochemistry/chemistry (`PMID 42112771`, `42677357`, `43223877`) — were strictly purged (`purged_homonyms = 8`). All `18` retained USTC neuroscience primary research papers (`2019–2026`) are co-authored with Zhi Zhang (`18/18` `shared_with_Zhi_Zhang`, `0` `independent_of_Zhi_Zhang`).

| Metric | Count |
|---|---:|
| Disambiguated USTC neuroscience primary papers (`2019–2026`) | **18** |
| — `shared_with_Zhi_Zhang` | **18** |
| — `independent_of_Zhi_Zhang` | **0** |
| Separate Errata / Corrections logged | **3** |
| Retracted papers | **0** |
| Purged homonyms (FMMU / Anhui Med Univ / USTC chem / other) | **8** |
| Legally harvested OA papers with images (`S3 pmc-oa-opendata`) | **5** |
| Paywalled / HTTP 403 / XML-only (not harvestable legally) | **13** |
| Native S3 figures harvested (on remote compute) | **33** |
| Atomic sub-panels (`387`) + PDF embedded rasters (`81`) extracted | **468** |
| Fluorescence-like panels detected | **107** |
| Exhaustive intra-paper pairs tested (`IoA < 0.35`, `0` papers capped) | **27,435** |
| Cross-paper FLANN voted pairs (`24,001` raw → capped top `K <= 2,000`) | **2,000** |
| Raw geometric hits (`inliers >= 10`, `raw >= 0.45 \| hp >= 0.30`) | **902** (`891` intra / `11` cross) |
| Auto-tagged FP-8 (same-fig fluorescence channel splits) | **17** |
| Auto-tagged FP-9 (same-fig ROI zoom insets) | **9** |
| Top diverse + targeted S3-vs-S3 plates rendered & **visually inspected** | **34** (`2.67 MB`) |
| Confirmed **L1** image duplication / manipulation | **0** |
| Confirmed **L2** image defects | **0** |

## 2. Stratified Findings by Zhi Zhang Overlap

| Cohort Stratum | Primary Papers | Legal OA Audited | L1 Image | L2 Image |
|---|---:|---:|---:|---:|
| `shared_with_Zhi_Zhang` | **18** | **5** | **0** | **0** |
| `independent_of_Zhi_Zhang` | **0** | **0** | **0** | **0** |

## 3. Visually Inspected Plates Summary (34/34 Benign)

Every plate (`plate_01`–`plate_34`) was visually inspected via side-by-side Panel A / Panel B / Warped A→B / Cyan-Red Overlay / **4× Inferno Diffmap**:
- **Plates #01–#06 (`CROSS`)**: 3 bar-chart Y-axis tick templates (`FP-9_plot_template`, `38446848` vs `33428940`) + 3 IF 2×2 grid/label chrome matches (`FP-9_if_grid_label_chrome`, `41484127` vs `38446848`). Distinct tissues and data.
- **Plates #07–#10, #13, #14, #18, #19, #28 (`S3 vs PDF self-match`)**: Same panel extracted from both S3 native JPG and embedded PDF raster (including `#19`, where source PDF raster is horizontally mirrored relative to rendered figure layout, labels included).
- **Plates #11, #12, #17 (`FLUOR_DIFF` / `DIFF_FIG`)**: `FP-8_same_fig_fluor_channel_split` (single-channel green/magenta vs merged composite from separate PDF xrefs).
- **Plates #15, #21, #22, #26, #29, #31 (`plot_template`)**: Bar-chart axes/star templates with visibly distinct individual data points across `38446848` and `39984470`.
- **Plates #16, #20, #23, #27, #30, #33, #34 (`schematic_cartoon`)**: Mouse brain viral-tracing, fiber-photometry, and slice-electrophysiology schematic cartoons (including `#34`, benign reusable slice-recording illustration shared between *Nat Commun* 2026 `41484127` and *Adv Sci* 2025 `39487959`).
- **Plates #24, #25 (`SAME_FIG` EPM heatmaps)**: `FP-9_plot_heatmap_template`; occupancy distributions differ sharply in Inferno diffmap.
- **Plate #32 (`S3_FLUOR_33428940`)**: `gr3` (`BLA: ChR2-mCherry`) vs `gr4` (`CeA: ChR2-mCherry`); matching header frame only (`hp_ncc = -0.089`).

Full per-plate verdicts are stored in [image_verdicts.json](image_verdicts.json).

## 4. Separate Log of Prior Journal Errata / Corrections

| Year | PMID | DOI | Journal | Title |
|---:|---|---|---|---|
| 2019 | `31576056` | `10.1038/s41593-019-0522-0` | Nature neuroscience | Publisher Correction: A neural circuit for comorbid depressive symptoms in chronic pain. |
| 2026 | `41691625` | `10.1016/j.celrep.2026.116958` | Cell reports | Correction: Electroacupuncture suppresses premature ventricular complexes occurring post-myocardial infarction through corticothalamic circuit. |
| 2026 | `42839107` | `10.1038/s42255-026-01648-z` | Nature metabolism | Author Correction: Brain regulation of gastric dysfunction induced by stress. |

## 5. Harvested Legal OA Paper Denominator (5 Papers Audited)

| Year | PMID | PMCID | DOI | Journal | Zhi Zhang Overlap | S3 Figs |
|---:|---|---|---|---|---|---:|
| 2026 | `41484127` | `PMC12868878` | `10.1038/s41467-025-68057-w` | Nature communications | `shared` | 7 |
| 2025 | `39487959` | `PMC11714174` | `10.1002/advs.202406766` | Advanced science | `shared` | 7 |
| 2025 | `39984470` | `PMC11845469` | `10.1038/s41467-025-57050-y` | Nature communications | `shared` | 6 |
| 2024 | `38446848` | `PMC10945766` | `10.1073/pnas.2312136121` | PNAS | `shared` | 6 |
| 2021 | `33428940` | `PMC7948800` | `10.1016/j.jbc.2021.100277` | Journal of biological chemistry | `shared` | 7 |

## 6. Key Limitations & Fair Attribution

1. **Paywalled / Restricted Coverage Gap**: `13/18` (`72.2%`) disambiguated primary papers lacked legally accessible S3/EuropePMC/direct OA image packages (`10` paywalled non-PMC incl. *Nature Neuroscience*, *Neuron*, *Nature Metabolism*, *Cell Reports*, *Pain*, *Anesthesiology*; `2` *Acta Pharmacologica Sinica* PMCIDs returned HTTP 403; `1` *Cell Reports* 2019 `PMC7020652` provided XML only with HTTP 403 on PDF). No paywalls or 403s were bypassed.
2. **OpenAlex 429 Handling**: OpenAlex API returned HTTP 429 during discovery; corpus completeness was cross-anchored via PubMed ORCID, EuropePMC ORCID, and USTC/Hefei/collaborator PubMed searches.
3. **Homonym Hygiene**: All FMMU psychology, Anhui Medical University pathology, and USTC electrochemistry/chemistry homonyms were strictly purged prior to harvesting.
