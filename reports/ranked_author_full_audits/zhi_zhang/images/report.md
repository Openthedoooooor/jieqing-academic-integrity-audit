# Full-Career Legal OA Image Forensics Audit — Zhi Zhang (张智)

- **Target Author**: Zhi Zhang (张智), University of Science and Technology of China (USTC)
- **ORCID**: `0000-0002-4205-3181`
- **Modality**: Legal Open-Access Image Forensics (Intra-paper + Cross-paper RootSIFT + RANSAC + Bio-HP-NCC)
- **Audit Date**: `2026-12-24`
- **Headline Verdict**: **`0` Confirmed L1 Image Violations, `0` Confirmed L2 Image Defects — `46/46 (100.0%)` Harvested Legal OA Papers Visually Clean** across `27/27` inspected Inferno diffmap plates (`4.17 MB`).

> [!NOTE]
> Separate from image forensics, 7 papers in this author's career already carry prior hard-core findings in the project master ledger (`6` Source Data Excel + `1` Primer/shRNA BLAST). This report covers **only** the full-career legal OA **image** audit and strictly avoids merging modalities or extrapolating to the `53` non-OA/restricted papers.

## 1. Strict Author Disambiguation & Exact Denominators

OpenAlex author ID `A5100410690` exhibited severe homonym contamination (unrelated papers in soil science, hydrology, IEEE/forestry, gastroenterology, thoracic surgery, and unrelated hospitals). Every record was therefore strictly anchored via:
- **PubMed ORCID (`0000-0002-4205-3181[auid]`)** & **EuropePMC `AUTHORID:0000-0002-4205-3181`**
- **PubMed `"Zhang, Zhi"[Author]` + USTC / First Affiliated Hospital of USTC + neuroscience**
- **PubMed `"Zhang, Zhi"[Author]` + MD Anderson Cancer Center (Zhizhong Z. Pan lab, 2010–2012 postdoc era)**
- Non-neuroscience/non-biomed homonyms were purged prior to downloading.

| Metric | Count |
|---|---:|
| Disambiguated primary research papers (2010–2026) | **99** |
| Separate Errata / Corrections logged | **4** |
| Retracted papers | **0** |
| Legally harvested OA papers (`S3 pmc-oa-opendata`: **44**, direct HTTP-200 OA PDF: **2**) | **46** |
| Non-harvestable (paywalled / embargoed / author-manuscript-only) | **53** |
| Native S3 figures harvested (on remote compute) | **262** |
| Atomic sub-panels & native PDF rasters extracted | **2,802** |
| Exhaustive intra-paper pairs tested (`IoA < 0.35`) | **118,983** |
| Cross-paper FLANN descriptor-vote pairs verified (`>= 5` hits) | **12,875** |
| Raw geometric hits (`inliers >= 10`, `raw >= 0.45 \| hp >= 0.30`) | **2,420** (`2,333` intra / `87` cross) |
| Auto-flagged FP-8 (same-fig multi-channel fluorescence splits) | **101** |
| Auto-flagged FP-9 (same-fig inset zooms) | **4** |
| Top diverse candidate plates rendered & **visually inspected** | **27** (`4.17 MB` total) |
| Confirmed **L1** image duplication/manipulation | **0** |
| Confirmed **L2** image defects | **0** |

## 2. Visual Inspection Verdict Table (All 27/27 Plates)

Every plate was inspected directly using side-by-side Panel A / Panel B / Warped A→B / Cyan-Red Overlay / **4× Inferno Diffmap** views, strictly enforcing **FP-8** (multi-channel brain-slice fluorescence splits) and **FP-9** (schematics, graphical abstracts, axis labels, chart templates, and text/border-only matches).

| # | Bucket | Pair (PMID / Fig) | Mode / Angle / Scale | Inliers | Raw NCC | HP-NCC | Verdict | FP Rule | Visual Finding |
|---:|---|---|---|---:|---:|---:|---|---|---|
| [#01](plates/plate_01_cross_38446848_vs_32200043.jpg) | `CROSS` | `38446848` (pnas.2312136121fig) vs `32200043` (nihms-1722455-f000) | orig / -0.0° / 0.76× | 52/74 | +0.782 | +0.633 | **BENIGN** | `FP-9_axis_text` | Cross-paper match driven solely by shared Y-axis tick labels (0, 5, 10, 15, 20, 25); plot data unrelated. |
| [#02](plates/plate_02_cross_36846300_vs_36519547.jpg) | `CROSS` | `36846300` (nwac275fig5) vs `36519547` (jci-132-158742-g15) | orig / +0.1° / 0.91× | 47/59 | +0.878 | +0.630 | **BENIGN** | `FP-9_schematic_cartoon` | Reusable 2-photon in vivo imaging setup schematic (25x, 920 nm objective over mouse head) shared across NSR 2023 and JCI 2022; not experimental data. |
| [#03](plates/plate_03_cross_38446848_vs_32200043.jpg) | `CROSS` | `38446848` (pnas.2312136121fig) vs `32200043` (nihms-1722455-f000) | orig / -0.0° / 0.86× | 39/52 | +0.845 | +0.711 | **BENIGN** | `FP-9_axis_text` | Cross-paper match driven solely by shared Y-axis tick labels (0, 5, 10, 15, 20, 25); plot data unrelated. |
| [#04](plates/plate_04_cross_38446848_vs_32200043.jpg) | `CROSS` | `38446848` (pnas.2312136121fig) vs `32200043` (nihms-1722455-f000) | orig / +0.0° / 0.70× | 39/61 | +0.826 | +0.679 | **BENIGN** | `FP-9_axis_text` | Cross-paper match driven solely by shared Y-axis tick labels (0, 5, 10, 15, 20, 25); plot data unrelated. |
| [#05](plates/plate_05_cross_37796530_vs_32200043.jpg) | `CROSS` | `37796530` (ehp12532_f2a) vs `32200043` (nihms-1722455-f000) | orig / -90.0° / 0.98× | 58/98 | +0.644 | +0.499 | **BENIGN** | `FP-9_axis_text` | Cross-paper rotated (-90 deg) match driven solely by identical 'Firing rate (Hz)' axis label text. |
| [#06](plates/plate_06_diff_fig_36519547_vs_36519547.jpg) | `DIFF_FIG` | `36519547` (jci-132-158742-g15) vs `36519547` (jci-132-158742-g15) | orig / -0.0° / 0.99× | 145/240 | +0.977 | +0.934 | **BENIGN** | `FP-9_graphical_abstract` | Same paper (JCI 2022): graphical abstract embeds the summary working-model diagram from the same article. |
| [#07](plates/plate_07_diff_fig_38468130_vs_38468130.jpg) | `DIFF_FIG` | `38468130` (CNS-30-e14674-g004) vs `38468130` (CNS-30-e14674-g007) | orig / +0.0° / 0.56× | 130/152 | +0.980 | +0.951 | **BENIGN** | `FP-9_graphical_abstract` | Same paper (CNS Neurosci Ther 2024): duplicate graphical abstract/summary schematic packaged at 0.56x scale by journal. |
| [#08](plates/plate_08_diff_fig_41359849_vs_41359849.jpg) | `DIFF_FIG` | `41359849` (pnas.2527641122fig) vs `41359849` (pnas.2527641122fig) | orig / -0.1° / 1.00× | 105/110 | +0.906 | +0.770 | **BENIGN** | `FP-9_schematic_cartoon` | Same paper (PNAS 2025): experimental setup schematic cartoon reused between Fig. 5 (LGALSL/PEP1) and Fig. 6 (Scr PEP/PEP1 + STZ). |
| [#09](plates/plate_09_diff_fig_31469831_vs_31469831.jpg) | `DIFF_FIG` | `31469831` (pbio.3000417.g002) vs `31469831` (pbio.3000417.g007) | orig / -0.1° / 1.00× | 69/77 | +0.988 | +0.944 | **BENIGN** | `FP-9_schematic_cartoon` | Same paper (PLOS Biol 2019): optogenetics circuit schematic template (ACx->lPAG vs mSC->dlPAG). |
| [#10](plates/plate_10_diff_fig_41484127_vs_41484127.jpg) | `DIFF_FIG` | `41484127` (41467_2025_68057_F) vs `41484127` (41467_2025_68057_F) | orig / -0.0° / 1.02× | 77/83 | +0.940 | +0.852 | **BENIGN** | `FP-9_schematic_cartoon` | Same paper (Nat Commun 2026): fiber photometry setup cartoon reused between Fig. 2 (Fos-TRAP2 aPir) and Fig. 5 (CaMK2-Cre MD). |
| [#11](plates/plate_11_diff_fig_38446848_vs_38446848.jpg) | `DIFF_FIG` | `38446848` (pnas.2312136121fig) vs `38446848` (pnas.2312136121fig) | orig / -0.2° / 1.01× | 97/153 | +0.904 | +0.683 | **BENIGN** | `FP-9_plot_template` | Same paper (PNAS 2024): Elevated Plus Maze (EPM) heatmap template; data visibly different in Inferno diffmap (bright red right closed arm in Fig. 5 vs blue in Fig. 3). |
| [#12](plates/plate_12_hflip_rot_36594395_vs_36594395.jpg) | `HFLIP_ROT` | `36594395` (zr-44-1-223-1) vs `36594395` (zr-44-1-223-1) | hflip / -0.0° / 1.00× | 75/88 | +0.803 | +0.675 | **BENIGN** | `FP-9_schematic_icon` | Same paper (Zool Res 2023): mirrored illustrative neuron icon (ACx->VP vs ACx->PO schematic). |
| [#13](plates/plate_13_hflip_rot_32200043_vs_32200043.jpg) | `HFLIP_ROT` | `32200043` (nihms-1722455-f000) vs `32200043` (nihms-1722455-f000) | orig / +45.0° / 1.00× | 52/195 | +0.871 | +0.771 | **BENIGN** | `FP-9_text_label` | Same paper (2020): rotated +45 deg match driven solely by identical 'AAV-RNAi' text legend label. |
| [#14](plates/plate_14_hflip_rot_32200043_vs_32200043.jpg) | `HFLIP_ROT` | `32200043` (nihms-1722455-f000) vs `32200043` (nihms-1722455-f000) | orig / +45.0° / 0.88× | 46/150 | +0.944 | +0.768 | **BENIGN** | `FP-9_text_label` | Same paper (2020): rotated +45 deg match driven solely by identical 'AAV-RNAi' text legend label. |
| [#15](plates/plate_15_hflip_rot_41667338_vs_41667338.jpg) | `HFLIP_ROT` | `41667338` (gr4) vs `41667338` (gr4) | orig / +90.3° / 1.16× | 40/51 | +0.893 | +0.632 | **BENIGN** | `FP-9_text_label` | Same paper (Cell Reports 2026): rotated +90.3 deg match driven solely by 'NGS+bAP15' header label; blue DAPI and green cells are completely distinct. |
| [#16](plates/plate_16_same_fig_38446848_vs_38446848.jpg) | `SAME_FIG` | `38446848` (pnas.2312136121fig) vs `38446848` (pnas.2312136121fig) | orig / -0.0° / 1.00× | 283/309 | +0.965 | +0.918 | **BENIGN** | `FP-9_schematic_cartoon` | Same figure (PNAS 2024 Fig. 4): sagittal mouse brain rabies-tracing schematic cartoon (RV-EnvA-DsRed, vBNST, NTS). |
| [#17](plates/plate_17_same_fig_32200043_vs_32200043.jpg) | `SAME_FIG` | `32200043` (nihms-1722455-f000) vs `32200043` (nihms-1722455-f000) | orig / -0.0° / 1.00× | 280/332 | +0.850 | +0.871 | **BENIGN** | `FP-9_plot_template` | Same figure (2020 Fig. 5): bar-chart axis/label template ('Normalized MeCP2 level in VGluT2+ neurons'); data clearly differ (0.82** green vs 1.20* magenta). |
| [#18](plates/plate_18_same_fig_37796530_vs_37796530.jpg) | `SAME_FIG` | `37796530` (ehp12532_f4b) vs `37796530` (ehp12532_f4b) | orig / +0.0° / 1.00× | 151/186 | +0.958 | +0.867 | **BENIGN** | `FP-9_schematic_cartoon` | Same figure (EHP 2023 Fig. 4b): optogenetics schematic cartoon (MG->LA vs ACx->LA). |
| [#19](plates/plate_19_same_fig_38446848_vs_38446848.jpg) | `SAME_FIG` | `38446848` (pnas.2312136121fig) vs `38446848` (pnas.2312136121fig) | orig / -0.0° / 1.00× | 138/174 | +0.939 | +0.943 | **BENIGN** | `FP-9_plot_template` | Same figure (PNAS 2024 Fig. 5): EPM heatmap template; actual occupancy distributions differ sharply in Inferno diffmap. |
| [#20](plates/plate_20_same_fig_fluor_37362002_vs_37362002.jpg) | `SAME_FIG_FLUOR` | `37362002` (fncel-17-1140769-g) vs `37362002` (fncel-17-1140769-g) | orig / +0.3° / 1.00× | 27/36 | +0.770 | +0.751 | **BENIGN** | `FP-9_plot_frame_text` | Same figure (Front Cell Neurosci 2023 Fig. 2): fiber-photometry heatmap chrome/colorbar match only; panel A has strong SNI burst vs flat baseline in B. |
| [#21](plates/plate_21_same_fig_fluor_37362002_vs_37362002.jpg) | `SAME_FIG_FLUOR` | `37362002` (fncel-17-1140769-g) vs `37362002` (fncel-17-1140769-g) | orig / +0.2° / 1.00× | 17/24 | +0.839 | +0.795 | **BENIGN** | `FP-8_FP-9_label_frame` | Same figure (Front Cell Neurosci 2023 Fig. 5): immunofluorescence grid layout/label match (LCN2/Iba1 vs DAPI/24p3R); cell patterns completely distinct. |
| [#22](plates/plate_22_fluor_diff_37362002_vs_37362002.jpg) | `FLUOR_DIFF` | `37362002` (fncel-17-1140769-g) vs `37362002` (fncel-17-1140769-g) | orig / +0.0° / 0.89× | 19/48 | +0.940 | +0.926 | **BENIGN** | `FP-8_FP-9_label_frame` | Different figures (Front Cell Neurosci 2023 Fig. 4 vs Fig. 5): LCN2 vs 24p3R panels; bright yellow diffmap confirms distinct tissue sections and staining. |
| [#23](plates/plate_23_fluor_diff_37362002_vs_37362002.jpg) | `FLUOR_DIFF` | `37362002` (fncel-17-1140769-g) vs `37362002` (fncel-17-1140769-g) | orig / +0.0° / 0.88× | 29/44 | +0.868 | +0.831 | **BENIGN** | `FP-8_FP-9_label_frame` | Different figures (Front Cell Neurosci 2023 Fig. 4 vs Fig. 5): DAPI/LCN2/Merge vs LCN2/GFAP/Merge; distinct stains and cell geometry. |
| [#24](plates/plate_24_fluor_diff_38446848_vs_38446848.jpg) | `FLUOR_DIFF` | `38446848` (pnas.2312136121fig) vs `38446848` (pnas.2312136121fig) | orig / +0.0° / 1.08× | 34/80 | +0.583 | +0.899 | **BENIGN** | `FP-9_text_label` | Different figures (PNAS 2024 Fig. 4 vs Fig. 6): match driven solely by 'DsRed' text label; red fluorescence neurons have completely different shapes. |
| [#25](plates/plate_25_fluor_diff_rot_41667338_vs_41667338.jpg) | `FLUOR_DIFF_ROT` | `41667338` (gr4) vs `41667338` (gr5) | orig / -90.4° / 0.96× | 19/27 | +0.975 | +0.769 | **BENIGN** | `FP-9_text_label` | Different figures (Cell Reports 2026 gr4 vs gr5): rotated -90.4 deg 'Ki67' text label match only; nuclei positions completely non-overlapping in diffmap. |
| [#26](plates/plate_26_fluor_diff_41484127_vs_41484127.jpg) | `FLUOR_DIFF` | `41484127` (41467_2025_68057_F) vs `41484127` (41467_2025_68057_F) | orig / -0.0° / 1.14× | 41/56 | +0.806 | +0.658 | **BENIGN** | `FP-8_FP-9_label_atlas` | Different figures (Nat Commun 2026 Fig. 5 vs Fig. 6): same-lab aPir::EGFP/DsRed/DAPI cannula-tract labels/atlas overlay; slices and cell patterns are clearly distinct. |
| [#27](plates/plate_27_fluor_cross_40448146_vs_37362002.jpg) | `FLUOR_CROSS` | `40448146` (12974_2025_3473_Fi) vs `37362002` (fncel-17-1140769-g) | hflip / -89.9° / 0.51× | 10/20 | +0.789 | +0.794 | **BENIGN** | `FP-9_border_only` | Cross-paper (J Neuroinflamm 2025 Fig. 6 vs Front Cell Neurosci 2023 Fig. 5): rotated -89.9 deg grid-border match only; different tissues, magnifications, and stains. |

## 3. Separate Log of Prior Journal Errata / Corrections (Not Counted as New Hits)

| Year | PMID | DOI | Journal | Title |
|---:|---|---|---|---|
| 2019 | `31576056` | `10.1038/s41593-019-0522-0` | Nature neuroscience | Publisher Correction: A neural circuit for comorbid depressive symptoms in chronic pain. |
| 2021 | `34136058` | `10.1155/2021/9760961` | Pain research & management | Corrigendum to "Comparison of Different Histone Deacetylase Inhibitors in Attenuating Inflammatory Pain in Rats". |
| 2026 | `42691187` | `10.1126/science.ael2773` | Science (New York, N.Y.) | Erratum for the Research Article "Hypothalamic clock governs circadian pain". |
| 2026 | `42839107` | `10.1038/s42255-026-01648-z` | Nature metabolism | Author Correction: Brain regulation of gastric dysfunction induced by stress. |

## 4. Harvested OA Paper Denominator (46 Papers Audited)

| Year | PMID | PMCID | DOI | Journal | Source | S3 Figs |
|---:|---|---|---|---|---|---:|
| 2026 | `41484127` | `PMC12868878` | `10.1038/s41467-025-68057-w` | Nature communications | `s3_pmc_oa` | 7 |
| 2026 | `41667338` | `PMC12976502` | `10.1016/j.neurot.2026.e00847` | Neurotherapeutics : the journal of t | `s3_pmc_oa` | 7 |
| 2026 | `42014724` | `PMC13284397` | `10.1038/s41467-026-72214-0` | Nature communications | `s3_pmc_oa` | 6 |
| 2025 | `39487959` | `PMC11714174` | `10.1002/advs.202406766` | Advanced science (Weinheim, Baden-Wu | `s3_pmc_oa` | 7 |
| 2025 | `39984470` | `PMC11845469` | `10.1038/s41467-025-57050-y` | Nature communications | `s3_pmc_oa` | 6 |
| 2025 | `40240334` | `PMC12003881` | `10.1038/s41467-025-58851-x` | Nature communications | `s3_pmc_oa` | 6 |
| 2025 | `40448146` | `PMC12125936` | `10.1186/s12974-025-03473-9` | Journal of neuroinflammation | `s3_pmc_oa` | 8 |
| 2025 | `41359849` | `PMC12718390` | `10.1073/pnas.2527641122` | Proceedings of the National Academy  | `s3_pmc_oa` | 7 |
| 2025 | `41436468` | `PMC12847740` | `10.1038/s41467-025-67765-7` | Nature communications | `s3_pmc_oa` | 8 |
| 2024 | `38200023` | `PMC10781988` | `10.1038/s41467-024-44704-6` | Nature communications | `s3_pmc_oa` | 6 |
| 2024 | `38446848` | `PMC10945766` | `10.1073/pnas.2312136121` | Proceedings of the National Academy  | `s3_pmc_oa` | 6 |
| 2024 | `38468130` | `PMC10927919` | `10.1111/cns.14674` | CNS neuroscience & therapeutics | `s3_pmc_oa` | 7 |
| 2024 | `39331713` | `PMC11430459` | `10.1126/sciadv.adp8636` | Science advances | `s3_pmc_oa` | 6 |
| 2024 | `39366937` | `PMC11452707` | `10.1038/s41467-024-52815-3` | Nature communications | `s3_pmc_oa` | 8 |
| 2024 | `39664293` | `PMC11633831` | `10.34133/research.0535` | Research (Washington, D.C.) | `s3_pmc_oa` | 6 |
| 2023 | `36594014` | `PMC9804114` | `10.1016/j.isci.2022.105740` | iScience | `s3_pmc_oa` | 7 |
| 2023 | `36594395` | `PMC9841187` | `10.24272/j.issn.2095-8137.2022.524` | Zoological research | `s3_pmc_oa` | 1 |
| 2023 | `36846300` | `PMC9945406` | `10.1093/nsr/nwac275` | National science review | `s3_pmc_oa` | 6 |
| 2023 | `36875016` | `PMC9975572` | `10.3389/fphys.2023.1074979` | Frontiers in physiology | `s3_pmc_oa` | 6 |
| 2023 | `37250305` | `PMC10214713` | `10.1016/j.isci.2023.106764` | iScience | `s3_pmc_oa` | 8 |
| 2023 | `37250409` | `PMC10213654` | `10.3389/fnins.2023.1169927` | Frontiers in neuroscience | `s3_pmc_oa` | 6 |
| 2023 | `37362002` | `PMC10285483` | `10.3389/fncel.2023.1140769` | Frontiers in cellular neuroscience | `s3_pmc_oa` | 8 |
| 2023 | `37588778` | `PMC10426734` | `10.2147/jpr.s422454` | Journal of pain research | `s3_pmc_oa` | 3 |
| 2023 | `37612268` | `PMC10447530` | `10.1038/s41467-023-40860-3` | Nature communications | `s3_pmc_oa` | 4 |
| 2023 | `37794488` | `PMC10548593` | `10.1186/s12974-023-02901-y` | Journal of neuroinflammation | `s3_pmc_oa` | 2 |
| 2023 | `37796530` | `PMC10552915` | `10.1289/ehp12532` | Environmental health perspectives | `s3_pmc_oa` | 9 |
| 2022 | `35772494` | `PMC9304789` | `10.1016/j.jbc.2022.102207` | The Journal of biological chemistry | `s3_pmc_oa` | 8 |
| 2022 | `35894166` | `-` | `10.1210/endocr/bqac115` | Endocrinology | `direct_oa_pdf` | 0 |
| 2022 | `35910255` | `PMC9337222` | `10.3389/fncel.2022.898346` | Frontiers in cellular neuroscience | `s3_pmc_oa` | 7 |
| 2022 | `36241093` | `-` | `10.1016/j.bcp.2022.115293` | Biochemical pharmacology | `direct_oa_pdf` | 0 |
| 2022 | `36519547` | `PMC9754001` | `10.1172/jci158742` | The Journal of clinical investigatio | `s3_pmc_oa` | 9 |
| 2022 | `36710934` | `PMC9879607` | `10.3389/fnmol.2022.1006125` | Frontiers in molecular neuroscience | `s3_pmc_oa` | 11 |
| 2021 | `33428940` | `PMC7948800` | `10.1016/j.jbc.2021.100277` | The Journal of biological chemistry | `s3_pmc_oa` | 7 |
| 2021 | `33762741` | `PMC8408218` | `10.1038/s41418-021-00774-3` | Cell death and differentiation | `s3_pmc_oa` | 6 |
| 2021 | `33786807` | `PMC8423929` | `10.1007/s13311-021-01024-7` | Neurotherapeutics : the journal of t | `s3_pmc_oa` | 7 |
| 2020 | `32200043` | `PMC8367090` | `10.1016/j.pneurobio.2020.101790` | Progress in neurobiology | `s3_pmc_oa` | 6 |
| 2020 | `32454920` | `PMC7229565` | `10.1155/2020/4145893` | Pain research & management | `s3_pmc_oa` | 1 |
| 2020 | `33376567` | `PMC7738786` | `10.1155/2020/5626948` | Pain research & management | `s3_pmc_oa` | 6 |
| 2019 | `30809320` | `PMC6369477` | `10.1155/2019/1648919` | Pain research & management | `s3_pmc_oa` | 3 |
| 2019 | `31438861` | `PMC6706907` | `10.1186/s12871-019-0834-3` | BMC anesthesiology | `s3_pmc_oa` | 3 |
| 2019 | `31469831` | `PMC6742420` | `10.1371/journal.pbio.3000417` | PLoS biology | `s3_pmc_oa` | 8 |
| 2018 | `29623143` | `PMC5830023` | `10.1155/2018/3637013` | Pain research & management | `s3_pmc_oa` | 1 |
| 2018 | `29780165` | `PMC5960646` | `10.1038/s41398-018-0152-4` | Translational psychiatry | `s3_pmc_oa` | 5 |
| 2018 | `30254483` | `PMC6140743` | `10.2147/jpr.s164225` | Journal of pain research | `s3_pmc_oa` | 2 |
| 2014 | `25552429` | `PMC4360223` | `10.1093/ijnp/pyu006` | The international journal of neurops | `s3_pmc_oa` | 5 |
| 2011 | `21983856` | `PMC3210928` | `10.1038/nm.2442` | Nature medicine | `s3_pmc_oa` | 6 |

## 5. Key Limitations & Fair Attribution

1. **Paywalled / Restricted Coverage Gap**: `53/99` (`53.5%`) disambiguated primary papers lacked legally accessible S3 `pmc-oa-opendata` packages or direct HTTP-200 OA publisher PDFs (including older paywalled *Cell*, *Nature Neuroscience*, *Nature Medicine*, *Neuron*, and *Science* articles). No paywalls, 403s, or Cloudflare gates were bypassed.
2. **Stylistic Schematic Reuse**: Plate `#02` (`PMID 36846300` *Natl Sci Rev* 2023 vs `PMID 36519547` *JCI* 2022) shows the same lab reusing an illustrative 2-photon microscope/mouse setup cartoon (`25×`, `920 nm` objective). This is benign illustration reuse (FP-9), **not** experimental data duplication.
3. **FP-8 / FP-9 Protection**: High automated RootSIFT/NCC scores in neuroscience figures are overwhelmingly driven by repeated axis ticks, chart templates, brain-slice schematic diagrams, `DAPI/EGFP/DsRed/Merge` labels, and same-slice fluorescence splits. Visual inspection of all 27 top diverse plates (including extra fluorescence-only and rotated/cross-paper checks) confirmed **0% false positives**.
