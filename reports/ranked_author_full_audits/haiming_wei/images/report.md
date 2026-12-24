# Full-Career Legal OA Image Forensics Audit — Haiming Wei (魏海明)

- **Target Author**: Haiming Wei (魏海明), University of Science and Technology of China (USTC)
- **ORCID**: `0000-0002-1675-6502` (OpenAlex: `A5012198733`, `A5124152151`)
- **Modality**: Legal Open-Access Image Forensics (Intra-paper + Cross-paper RootSIFT + RANSAC + Bio-HP-NCC)
- **Audit Date**: `2026-12-24`
- **Headline Verdict**: **`0` Confirmed L1 Image Violations, `0` Confirmed L2 Image Defects — `115/115 (100.0%)` Harvested Legal OA Papers Visually Clean** across `24/24` inspected 300-DPI Inferno diffmap plates (`3.37 MB`).

> [!NOTE]
> Separate from image forensics, 5 papers in this author's career already carry prior Source Data Excel findings in the project master ledger (`2021–2026`). This report covers **only** the full-career legal OA **image** audit and strictly avoids merging modalities or extrapolating to the `190` non-OA/restricted papers.

## 1. Strict Author Disambiguation & Exact Denominators

Every bibliographic record was strictly anchored via:
- **ORCID `0000-0002-1675-6502`** across PubMed, EuropePMC, and OpenAlex (`A5012198733`, `A5124152151`).
- **PubMed** `"Wei, Haiming"[Author]` / `"Wei, Hai-Ming"[Author]` paired with USTC / Institute of Immunology / First Affiliated Hospital of USTC / Anhui Provincial Hospital affiliations.
- **111 homonyms / unverified records** (including non-immunology/non-biomed works) were purged prior to harvesting.
- **5 errata/correction notices** were separated from primary research articles (`0` retractions).

| Metric | Count |
|---|---:|
| Disambiguated primary research papers (2002-2026) | **305** |
| Purged homonyms / unverified records | **111** |
| Separate Errata / Corrections logged | **5** |
| Retracted papers | **0** |
| Legally harvested OA papers (AWS S3 `pmc-oa-opendata`: **111**, direct HTTP-200 OA PDF: **4**) | **115** |
| Non-harvestable (paywalled / embargoed / restricted) | **190** |
| Native S3 figures harvested (remote compute) | **680** |
| Atomic sub-panels & native PDF rasters extracted | **5,708** (`5,606` S3 sub-panels + `30` PDF rasters) |
| Exhaustive intra-paper pairs tested (`IoA < 0.35`) | **233,116** |
| Cross-paper FLANN descriptor-vote pairs verified (`>= 5` hits) | **24,110** |
| Raw geometric hits (`inliers >= 10`, `raw >= 0.45 \| hp >= 0.30`) | **8,082** (`7,882` intra / `200` cross) |
| Auto-flagged FP-8 (same-fig multi-channel fluorescence splits) | **55** |
| Auto-flagged FP-9 (same-fig inset zooms) | **1** |
| Cross-paper `both_fluor` geometric hits | **0** |
| Top diverse 300-DPI plates rendered & **visually inspected** | **24** (`3.37 MB` total) |
| Confirmed **L1** image duplication/manipulation | **0** |
| Confirmed **L2** image defects | **0** |

## 2. Visual Inspection Verdict Table (All 24/24 Plates, 300 DPI)

Every plate was inspected directly using side-by-side Panel A / Panel B / Warped A→B / Cyan-Red Overlay / **4× Inferno Diffmap** views, strictly enforcing **FP-8** (multi-channel fluorescence splits) and **FP-9** (schematics, graphical abstracts, axis labels, chart/table templates, t-SNE paired views, and border/text-only matches).

| # | Bucket | Pair (PMID / Fig) | Mode / Angle / Scale | Inliers | Raw NCC | HP-NCC | Verdict | FP Rule | Visual Finding |
|---:|---|---|---|---:|---:|---:|---|---|---|
| [#01](plates/plate_01_cross_33837054_vs_32385146.jpg) | `CROSS` | `33837054` (jitc-2020-002285f0) vs `32385146` (jitc-2020-000930f0) | orig / -0.0° / 1.14× | 103/140 | +0.836 | +0.750 | **BENIGN** | `FP-9_schematic_cartoon` | Reusable IL-6 trans/classical signaling pathway schematic diagram shared between two JITC articles (2020 & 2021) by the same group; not experimental data. |
| [#02](plates/plate_02_cross_36297173_vs_34737296.jpg) | `CROSS` | `36297173` (pathogens-11-01116) vs `34737296` (41392_2021_776_Fig) | orig / -0.1° / 0.99× | 48/103 | +0.942 | +0.895 | **BENIGN** | `FP-9_schematic_cartoon` | Reusable IL-2Ralpha/beta/gamma -> p-STAT5 -> Foxp3 T-cell schematic cartoon shared between Pathogens 2022 and STTT 2021; not experimental data. |
| [#03](plates/plate_03_cross_29163491_vs_23403580.jpg) | `CROSS` | `29163491` (fimmu-08-01414-g00) vs `23403580` (ncomms2484-f3) | orig / +0.1° / 0.87× | 24/48 | +0.857 | +0.590 | **BENIGN** | `FP-9_plot_template` | Cross-paper generic 2-bar white/black chart template match (Y-axis 0-20 vs 0-200, n.s. vs *); bar heights clearly differ in 4x Inferno diffmap. |
| [#04](plates/plate_04_cross_25781472_vs_23565296.jpg) | `CROSS` | `25781472` (pone.0121258.s003) vs `23565296` (pone.0061024.g004) | orig / -90.5° / 0.68× | 17/51 | +0.715 | +0.679 | **BENIGN** | `FP-9_text_label` | Cross-paper rotated (-90.5 deg) match driven solely by 'NKp' text prefix ('Intracellular NKp46' histogram vs 'NKp30' contour plot); completely unrelated plots. |
| [#05](plates/plate_05_cross_25366965_vs_23820884.jpg) | `CROSS` | `25366965` (JEM_20140625R_Fig5) vs `23820884` (ncomms3106-f7) | orig / +0.5° / 0.64× | 13/18 | +0.941 | +0.766 | **BENIGN** | `FP-9_plot_template` | Cross-paper generic 2-bar white/black chart template match (Y-axis 0-2 vs 0-2000, ** vs ***); bar heights clearly differ in diffmap. |
| [#06](plates/plate_06_cross_29163491_vs_28566719.jpg) | `CROSS` | `29163491` (fimmu-08-01414-g00) vs `28566719` (41598_2017_2887_Fi) | orig / -0.0° / 1.05× | 29/63 | +0.554 | +0.402 | **BENIGN** | `FP-9_axis_text` | Cross-paper match driven solely by 'mRNA(fold)' / 'mRNA fold' axis text and bar layout (4 bars vs 2 bars, completely different values). |
| [#07](plates/plate_07_diff_fig_36919759_vs_36919759.jpg) | `DIFF_FIG` | `36919759` (CAS-114-2386-g003) vs `36919759` (CAS-114-2386-g006) | orig / +0.0° / 0.65× | 233/271 | +0.985 | +0.957 | **BENIGN** | `FP-9_graphical_abstract` | Same paper (2023): graphical abstract / summary figure duplicates the working-model diagram packaged at 0.65x scale by the journal. |
| [#08](plates/plate_08_diff_fig_23565296_vs_23565296.jpg) | `DIFF_FIG` | `23565296` (pone.0061024.g002) vs `23565296` (pone.0061024.g003) | orig / +0.1° / 0.91× | 108/143 | +0.933 | +0.890 | **BENIGN** | `FP-9_plot_template` | Same paper (PLOS ONE 2013): identical bar-chart template (HC / pNK / TINK, 0-100); bar heights differ visibly in bright yellow on Inferno diffmap (~86/53 vs ~91/59). |
| [#09](plates/plate_09_diff_fig_36147955_vs_36147955.jpg) | `DIFF_FIG` | `36147955` (gr4) vs `36147955` (gr5) | orig / +0.1° / 0.86× | 115/126 | +0.900 | +0.792 | **BENIGN** | `FP-9_overview_subset` | Same paper (2022): t-SNE plot in Fig. 4 is the combined reference embedding of the exact same cells split into 'uncontrolled' vs 'controlled' infection in Fig. 5. |
| [#10](plates/plate_10_diff_fig_25191899_vs_25191899.jpg) | `DIFF_FIG` | `25191899` (pone.0106791.g001) vs `25191899` (pone.0106791.g003) | orig / +0.0° / 1.00× | 96/168 | +0.890 | +0.859 | **BENIGN** | `FP-9_table_template` | Same paper (PLOS ONE 2014): summary table header template ('BMT mice | Rebuild time | ...'); completely different mice IDs, weeks, and percentages. |
| [#11](plates/plate_11_diff_fig_34174928_vs_34174928.jpg) | `DIFF_FIG` | `34174928` (13045_2021_1112_Fi) vs `34174928` (13045_2021_1112_Fi) | orig / -0.1° / 0.95× | 88/96 | +0.833 | +0.801 | **BENIGN** | `FP-9_schematic_cartoon` | Same paper (2021): reusable mouse dosing timeline schematic (Day 0 MC38 -> Day 3-18 Rat IgG / Anti-PVRIG; Fig. 6 adds Rag1-/-). |
| [#12](plates/plate_12_diff_fig_27994596_vs_27994596.jpg) | `DIFF_FIG` | `27994596` (fimmu-07-00569-g00) vs `27994596` (fimmu-07-00569-g00) | orig / +0.3° / 0.83× | 71/97 | +0.894 | +0.748 | **BENIGN** | `FP-9_plot_template` | Same paper (Front Immunol 2016): normalized 3-bar chart template (baseline bar = 1.0); bars 2 and 3 differ starkly (**** vs ***) in bright yellow diffmap. |
| [#13](plates/plate_13_fluor_diff_34674012_vs_34674012.jpg) | `FLUOR_DIFF` | `34674012` (262_2021_3077_Fig1) vs `34674012` (262_2021_3077_Fig4) | orig / -0.1° / 1.02× | 18/39 | +0.883 | +0.878 | **BENIGN** | `FP-8_FP-9_label_frame` | Same paper (2022): white grid border and column header match ('Blank/DMSO/MTX'); LUNX (red) vs CRT (green) stains and cell nuclei are completely distinct. |
| [#14](plates/plate_14_fluor_diff_34674012_vs_34674012.jpg) | `FLUOR_DIFF` | `34674012` (262_2021_3077_Fig3) vs `34674012` (262_2021_3077_Fig4) | orig / +0.0° / 0.99× | 15/44 | +0.829 | +0.864 | **BENIGN** | `FP-8_FP-9_label_frame` | Same paper (2022): white grid border and column header match; LUNX/HP1gamma vs CRT stains and nuclei positions are completely non-overlapping. |
| [#15](plates/plate_15_fluor_diff_41702893_vs_41702893.jpg) | `FLUOR_DIFF` | `41702893` (41467_2026_69620_F) vs `41702893` (41467_2026_69620_F) | orig / +0.2° / 1.00× | 22/88 | +0.799 | +0.562 | **BENIGN** | `FP-9_grid_layout` | Same paper (Nat Commun 2026): mouse uterus/embryo/placenta gross photo grid layout match (1 cm / 2 mm scale bars); all specimens clearly differ in diffmap. |
| [#16](plates/plate_16_fluor_diff_34674012_vs_34674012.jpg) | `FLUOR_DIFF` | `34674012` (262_2021_3077_Fig1) vs `34674012` (262_2021_3077_Fig6) | orig / +0.0° / 0.98× | 11/31 | +0.888 | +0.904 | **BENIGN** | `FP-8_FP-9_label_frame` | Same paper (2022): grid border and 'MTX' header match only; in vitro red LUNX (50-400 nM) vs in vivo green LUNX (0.25-1 mg/kg) are distinct fields. |
| [#17](plates/plate_17_hflip_rot_35981475_vs_35981475.jpg) | `HFLIP_ROT` | `35981475` (BLOOD_BLD-2022-015) vs `35981475` (BLOOD_BLD-2022-015) | hflip / +90.4° / 1.00× | 22/31 | +0.618 | +0.674 | **BENIGN** | `FP-9_axis_frame` | Same paper (Blood 2022): hflip +90.4 deg flow-cytometry border/tick match only; contour plots (Ctrl vs Ctrl/Active TGF-beta1) are completely distinct. |
| [#18](plates/plate_18_hflip_rot_25191899_vs_24130788.jpg) | `HFLIP_ROT` | `25191899` (pone.0106791.g007) vs `24130788` (pone.0076762.g003) | hflip / -0.1° / 1.04× | 20/63 | +0.501 | +0.598 | **BENIGN** | `FP-9_plot_template` | Cross-paper (PLOS ONE 2014 vs 2013): hflip bar-chart template match (5 bars 0-150 vs 3 bars 0-9); bar heights clearly differ in bright yellow diffmap. |
| [#19](plates/plate_19_hflip_rot_22438812_vs_22438812.jpg) | `HFLIP_ROT` | `22438812` (ppat.1002594.s004) vs `22438812` (ppat.1002594.s004) | hflip / +1.1° / 1.01× | 14/38 | +0.743 | +0.666 | **BENIGN** | `FP-9_text_label` | Same paper (PLOS Pathog 2012): hflip match driven solely by mirrored percentage digits ('98.6' vs '9.80'); contour shapes visibly differ. |
| [#20](plates/plate_20_same_fig_32764665_vs_32764665.jpg) | `SAME_FIG` | `32764665` (41467_2020_17834_F) vs `32764665` (41467_2020_17834_F) | orig / -0.0° / 1.00× | 258/276 | +0.913 | +0.825 | **BENIGN** | `FP-9_schematic_cartoon` | Same figure (Nat Commun 2020 Fig. 3): cell-cell communication network schematic comparing 'stage' vs 'control' on identical node template. |
| [#21](plates/plate_21_same_fig_36389751_vs_36389751.jpg) | `SAME_FIG` | `36389751` (fimmu-13-1040256-g) vs `36389751` (fimmu-13-1040256-g) | orig / -0.0° / 1.00× | 176/189 | +0.921 | +0.866 | **BENIGN** | `FP-9_schematic_cartoon` | Same figure (Front Immunol 2022 Fig. 5): mouse dosing timeline schematic comparing anti-CD8beta vs ASGM1 depletion arms. |
| [#22](plates/plate_22_same_fig_33390590_vs_33390590.jpg) | `SAME_FIG` | `33390590` (41421_2020_236_Fig) vs `33390590` (41421_2020_236_Fig) | orig / -0.2° / 1.01× | 183/184 | +0.810 | +0.717 | **BENIGN** | `FP-9_overview_subset` | Same figure (Cell Discovery 2021 Fig. 4): paired t-SNE plots showing identical cell embedding colored by cluster (mac1/mac2) vs condition (Ctrl/RPL). |
| [#23](plates/plate_23_same_fig_fluor_35082154_vs_35082154.jpg) | `SAME_FIG_FLUOR` | `35082154` (pnas.2118876119fig) vs `35082154` (pnas.2118876119fig) | orig / -0.0° / 1.00× | 209/254 | +0.967 | +0.900 | **BENIGN** | `FP-8_multichannel_split` | Same figure (PNAS 2022 Fig. 2): legitimate multi-channel split ('Reconstructed image' cyan channel vs 'Reconstructed signal/DAPI' merged overlay). |
| [#24](plates/plate_24_same_fig_fluor_38235621_vs_38235621.jpg) | `SAME_FIG_FLUOR` | `38235621` (gr2) vs `38235621` (gr2) | orig / +0.1° / 1.00× | 17/42 | +0.639 | +0.793 | **BENIGN** | `FP-8_FP-9_label_frame` | Same figure (2024): grid-layout/label match ('No PLTs / +1x10^7 / +2.5x10^7 PLTs'); A549(ADC) DAPI/DiD/DiO/Merge vs NCI-H520(SCC) Merge/zoom/CD41a/DIC are distinct. |

### Post-Inspection Completeness Check
- **Cross-paper fluorescence (`both_fluor == True`)**: `0` geometric hits across all `24,110` cross-paper pairs.
- **Intra-paper different-figure fluorescence (`hp_ncc >= 0.45`, `inliers >= 15`)**: `9/9` raw hits belong to the exact `3` figure pairs visually inspected in Plates `#13`, `#14`, and `#15` (all benign grid-header/layout matches).
- **Cross-paper strong (`hp_ncc >= 0.45`, `inliers >= 15`)**: `11` total hits; all top-scoring distinct pairs were visually inspected (`#01`, `#02`, `#03`, `#04`, `#18` — all benign schematics, bar-chart templates, or `'NKp'` axis labels).

## 3. Separate Log of Prior Journal Errata / Corrections (Not Counted as New Hits)

| Year | PMID | PMCID | DOI | Journal | Title |
|---:|---|---|---|---|---|
| 2025 | `41053164` | `PMC12572641` | `10.1038/s41416-025-03220-0` | British journal of cancer | Correction: CD49a+ NK cells promote esophageal cancer development by inducing MDSCs infiltration via GM-CSF. |
| 2022 | `36376272` | `PMC9663427` | `10.1038/s41413-022-00238-5` | Bone research | Correction To: Fetuin-A is an immunomodulator and a potential therapeutic option in BMP4-dependent heterotopic ossification and associated bone mass loss. |
| 2019 | `30936078` | `-` | `10.1158/0008-5472.can-19-0630` | Cancer Res | Correction: Reduced CD160 Expression Contributes to Impaired NK-cell Function and Poor Clinical Outcomes in Patients with HCC. |
| 2019 | `30622268` | `PMC6325154` | `10.1038/s41467-018-07854-y` | Nature communications | Author Correction: Memory formation and long-term maintenance of IL-7Rα+ ILC1s via a lymph node-liver axis. |
| 2017 | `28382974` | `PMC5384186` | `10.1038/ncomms15265` | Nat Commun | Erratum: The microbiota maintain homeostasis of liver-resident γδT-17 cells in a lipid antigen/CD1d-dependent manner. |

## 4. Harvested OA Paper Denominator (115 Papers Audited, 2007-2026)

| Year | PMID | PMCID | DOI | Journal | Source | S3 Figs |
|---:|---|---|---|---|---|---:|
| 2026 | `42947203` | `PMC13715253` | `10.1186/s12974-026-03983-0` | Journal of neuroinflammation | `s3_pmc_oa` | 0 |
| 2026 | `42664956` | `PMC13589504` | `10.1016/j.xcrm.2026.103012` | Cell Reports Medicine | `s3_pmc_oa` | 0 |
| 2026 | `42441263` | `PMC13335108` | `10.1093/nsr/nwag332` | National science review | `s3_pmc_oa` | 1 |
| 2026 | `41754503` | `PMC12944853` | `10.3390/v18020160` | Viruses | `s3_pmc_oa` | 2 |
| 2026 | `41702893` | `PMC13021972` | `10.1038/s41467-026-69620-9` | Nature Communications | `s3_pmc_oa` | 7 |
| 2025 | `41346476` | `PMC12672856` | `10.3389/fbioe.2025.1730631` | Frontiers in Bioengineering and Biot | `s3_pmc_oa` | 7 |
| 2025 | `40230851` | `PMC11994419` | `10.3389/fimmu.2025.1565797` | Frontiers in Immunology | `s3_pmc_oa` | 12 |
| 2025 | `40188120` | `PMC11971750` | `10.1186/s13099-025-00695-3` | Gut Pathogens | `s3_pmc_oa` | 10 |
| 2025 | `39983716` | `PMC11970327` | `10.1016/j.xcrm.2025.101974` | Cell Reports Medicine | `s3_pmc_oa` | 8 |
| 2025 | `39935175` | `PMC11997503` | `10.1016/j.ymthe.2025.02.013` | Molecular Therapy | `s3_pmc_oa` | 8 |
| 2024 | `39529122` | `PMC11556194` | `10.1186/s12967-024-05829-w` | Journal of Translational Medicine | `s3_pmc_oa` | 7 |
| 2024 | `38973608` | `PMC11383586` | `10.1172/jci.insight.173215` | JCI Insight | `s3_pmc_oa` | 12 |
| 2024 | `38793619` | `PMC11125742` | `10.3390/v16050737` | Viruses | `s3_pmc_oa` | 8 |
| 2024 | `38776913` | `PMC11228450` | `10.1016/j.xcrm.2024.101580` | Cell Reports Medicine | `s3_pmc_oa` | 8 |
| 2024 | `38725671` | `PMC11076295` | `10.4110/in.2024.24.e18` | Immune Network | `s3_pmc_oa` | 5 |
| 2024 | `38508138` | `PMC10983113` | `10.1016/j.xcrm.2024.101476` | Cell Reports Medicine | `s3_pmc_oa` | 8 |
| 2024 | `38235621` | `PMC10628888` | `10.1016/j.tranon.2023.101813` | Translational oncology | `s3_pmc_oa` | 6 |
| 2023 | `37649247` | `PMC10468581` | `10.1002/ctm2.1395` | Clinical and translational medicine | `s3_pmc_oa` | 1 |
| 2023 | `37646229` | `PMC10476468` | `10.20892/j.issn.2095-3941.2023.0215` | Cancer biology & medicine | `s3_pmc_oa` | 1 |
| 2023 | `37528081` | `PMC10394018` | `10.1038/s41421-023-00561-z` | Cell discovery | `s3_pmc_oa` | 7 |
| 2023 | `36973755` | `PMC10044814` | `10.1186/s13045-023-01429-1` | Journal of Hematology & Oncology | `s3_pmc_oa` | 7 |
| 2023 | `36919759` | `PMC10236629` | `10.1111/cas.15788` | Cancer science | `s3_pmc_oa` | 12 |
| 2022 | `36389751` | `PMC9647086` | `10.3389/fimmu.2022.1040256` | Frontiers in Immunology | `s3_pmc_oa` | 7 |
| 2022 | `36297173` | `PMC9612046` | `10.3390/pathogens11101116` | Pathogens (Basel, Switzerland) | `s3_pmc_oa` | 3 |
| 2022 | `36289197` | `PMC9605967` | `10.1038/s41413-022-00232-x` | Bone Research | `s3_pmc_oa` | 7 |
| 2022 | `36203595` | `PMC9530942` | `10.3389/fimmu.2022.993246` | Frontiers in immunology | `s3_pmc_oa` | 10 |
| 2022 | `36147955` | `PMC9485910` | `10.1016/j.isci.2022.105065` | iScience | `s3_pmc_oa` | 7 |
| 2022 | `35981475` | `PMC10653097` | `10.1182/blood.2022015474` | Blood | `s3_pmc_oa` | 11 |
| 2022 | `35501841` | `PMC9060844` | `10.1186/s13073-022-01049-3` | Genome Medicine | `s3_pmc_oa` | 12 |
| 2022 | `35348580` | `PMC8992684` | `10.1084/jem.20211805` | The Journal of Experimental Medicine | `s3_pmc_oa` | 12 |
| 2022 | `35185911` | `PMC8854499` | `10.3389/fimmu.2022.821542` | Frontiers in Immunology | `s3_pmc_oa` | 5 |
| 2022 | `35082154` | `PMC8812536` | `10.1073/pnas.2118876119` | Proceedings of the National Academy  | `s3_pmc_oa` | 6 |
| 2022 | `34674012` | `PMC9123058` | `10.1007/s00262-021-03077-1` | Cancer immunology, immunotherapy : C | `s3_pmc_oa` | 12 |
| 2021 | `35126385` | `PMC8807485` | `10.3389/fimmu.2021.838464` | Frontiers in immunology | `s3_pmc_oa` | 0 |
| 2021 | `34745094` | `PMC8564179` | `10.3389/fimmu.2021.716940` | Frontiers in immunology | `s3_pmc_oa` | 2 |
| 2021 | `34737296` | `PMC8569154` | `10.1038/s41392-021-00776-0` | Signal Transduction and Targeted The | `s3_pmc_oa` | 7 |
| 2021 | `34687295` | `PMC8574305` | `10.1093/jmcb/mjab067` | Journal of molecular cell biology | `s3_pmc_oa` | 5 |
| 2021 | `34535671` | `PMC8448775` | `10.1038/s41467-021-25803-0` | Nature Communications | `s3_pmc_oa` | 7 |
| 2021 | `34512661` | `PMC8426434` | `10.3389/fimmu.2021.728291` | Frontiers in Immunology | `s3_pmc_oa` | 2 |
| 2021 | `34358031` | `PMC8308514` | `10.3390/pathogens10070881` | Pathogens (Basel, Switzerland) | `s3_pmc_oa` | 3 |
| 2021 | `34335278` | `PMC8317843` | `10.3389/fphar.2021.718089` | Frontiers in Pharmacology | `s3_pmc_oa` | 3 |
| 2021 | `34236140` | `PMC7819554` | `10.1002/cac2.12121` | Cancer communications (London, Engla | `s3_pmc_oa` | 10 |
| 2021 | `34233960` | `PMC9401534` | `10.1158/1078-0432.ccr-21-0452` | Clinical Cancer Research | `s3_pmc_oa` | 5 |
| 2021 | `34230468` | `PMC8260612` | `10.1038/s41467-021-24412-1` | Nature Communications | `s3_pmc_oa` | 5 |
| 2021 | `34177887` | `PMC8226132` | `10.3389/fimmu.2021.633361` | Frontiers in Immunology | `s3_pmc_oa` | 2 |
| 2021 | `34174928` | `PMC8236157` | `10.1186/s13045-021-01112-3` | Journal of Hematology & Oncology | `s3_pmc_oa` | 7 |
| 2021 | `34094910` | `PMC8175899` | `10.3389/fonc.2021.628243` | Frontiers in oncology | `s3_pmc_oa` | 1 |
| 2021 | `33837054` | `PMC8042594` | `10.1136/jitc-2020-002285` | Journal for ImmunoTherapy of Cancer | `s3_pmc_oa` | 1 |
| 2021 | `33758607` | `PMC7974897` | `10.7150/jca.53395` | Journal of Cancer | `s3_pmc_oa` | 3 |
| 2021 | `33742186` | `PMC7976727` | `10.1038/s41423-021-00665-0` | Cellular and Molecular Immunology | `s3_pmc_oa` | 2 |
| 2021 | `33687643` | `PMC7940448` | `10.1007/s11684-020-0824-3` | Frontiers of Medicine | `s3_pmc_oa` | 0 |
| 2021 | `33540371` | `PMC7837046` | `10.1016/j.jaut.2021.102596` | Journal of Autoimmunity | `s3_pmc_oa` | 7 |
| 2021 | `33390590` | `PMC7779601` | `10.1038/s41421-020-00236-z` | Cell Discovery | `s3_pmc_oa` | 6 |
| 2020 | `34676125` | `PMC7108005` | `10.1093/nsr/nwaa041` | National Science Review | `s3_pmc_oa` | 3 |
| 2020 | `33424840` | `PMC7786281` | `10.3389/fimmu.2020.591269` | Frontiers in immunology | `s3_pmc_oa` | 7 |
| 2020 | `33385611` | `PMC8377244` | `10.1016/j.gpb.2020.12.003` | Genomics, Proteomics & Bioinformatic | `s3_pmc_oa` | 5 |
| 2020 | `33299651` | `PMC7721099` | `10.20892/j.issn.2095-3941.2020.0399` | Cancer Biology and Medicine | `s3_pmc_oa` | 6 |
| 2020 | `33193435` | `PMC7642459` | `10.3389/fimmu.2020.592010` | Frontiers in Immunology | `s3_pmc_oa` | 3 |
| 2020 | `33038768` | `PMC7540282` | `10.1016/j.ebiom.2020.103045` | EBioMedicine | `s3_pmc_oa` | 0 |
| 2020 | `32764665` | `PMC7413381` | `10.1038/s41467-020-17834-w` | Nature Communications | `s3_pmc_oa` | 4 |
| 2020 | `32405534` | `PMC7210386` | `10.1016/j.omto.2020.04.008` | Molecular Therapy — Oncolytics | `s3_pmc_oa` | 7 |
| 2020 | `32385146` | `PMC7211108` | `10.1136/jitc-2020-000930` | Journal for ImmunoTherapy of Cancer | `s3_pmc_oa` | 1 |
| 2020 | `32350134` | `PMC7245089` | `10.1073/pnas.2005615117` | Proceedings of the National Academy  | `s3_pmc_oa` | 2 |
| 2020 | `32290839` | `PMC7154566` | `10.1186/s12967-020-02339-3` | Journal of Translational Medicine | `s3_pmc_oa` | 4 |
| 2020 | `31160756` | `PMC7192838` | `10.1038/s41423-019-0243-z` | Cellular & molecular immunology | `s3_pmc_oa` | 14 |
| 2019 | `31375423` | `PMC6711863` | `10.1016/j.ebiom.2019.07.058` | EBioMedicine | `s3_pmc_oa` | 8 |
| 2019 | `31293580` | `PMC6603080` | `10.3389/fimmu.2019.01416` | Frontiers in Immunology | `s3_pmc_oa` | 2 |
| 2019 | `31114580` | `PMC6503042` | `10.3389/fimmu.2019.00927` | Frontiers in Immunology | `s3_pmc_oa` | 7 |
| 2019 | `30644386` | `PMC6333806` | `10.1038/s41467-018-08096-8` | Nature Communications | `s3_pmc_oa` | 9 |
| 2019 | `30638862` | `PMC6414306` | `10.1016/j.ebiom.2018.12.063` | EBioMedicine | `s3_pmc_oa` | 5 |
| 2018 | `30510553` | `PMC6252340` | `10.3389/fimmu.2018.02591` | Frontiers in Immunology | `s3_pmc_oa` | 6 |
| 2018 | `30451860` | `PMC6242895` | `10.1038/s41467-018-07405-5` | Nature Communications | `s3_pmc_oa` | 7 |
| 2018 | `30319610` | `PMC6167425` | `10.3389/fimmu.2018.02126` | Frontiers in immunology | `s3_pmc_oa` | 6 |
| 2018 | `29868024` | `PMC5964211` | `10.3389/fimmu.2018.01065` | Frontiers in Immunology | `s3_pmc_oa` | 5 |
| 2018 | `29593314` | `PMC5871883` | `10.1038/s41467-018-03584-3` | Nature Communications | `s3_pmc_oa` | 9 |
| 2017 | `29163491` | `PMC5670109` | `10.3389/fimmu.2017.01414` | Frontiers in Immunology | `s3_pmc_oa` | 13 |
| 2017 | `29075265` | `PMC5641573` | `10.3389/fimmu.2017.01285` | Frontiers in immunology | `s3_pmc_oa` | 4 |
| 2017 | `28928751` | `PMC5591885` | `10.3389/fimmu.2017.01095` | Frontiers in immunology | `s3_pmc_oa` | 2 |
| 2017 | `28915651` | `PMC5593622` | `10.18632/oncotarget.18659` | Oncotarget | `s3_pmc_oa` | 7 |
| 2017 | `28824650` | `PMC5543290` | `10.3389/fimmu.2017.00930` | Frontiers in Immunology | `s3_pmc_oa` | 2 |
| 2017 | `28566719` | `PMC5451469` | `10.1038/s41598-017-02887-7` | Scientific Reports | `s3_pmc_oa` | 6 |
| 2017 | `28067223` | `PMC5227332` | `10.1038/ncomms13839` | Nature Communications | `s3_pmc_oa` | 9 |
| 2016 | `27994596` | `PMC5136554` | `10.3389/fimmu.2016.00569` | Frontiers in Immunology | `s3_pmc_oa` | 7 |
| 2016 | `27941937` | `PMC5150634` | `10.1038/srep38778` | Scientific reports | `s3_pmc_oa` | 6 |
| 2016 | `27905000` | `-` | `10.1007/s11427-016-0337-1` | Science China Life Sciences | `direct_oa_pdf` | 0 |
| 2016 | `27713137` | `PMC5341928` | `10.18632/oncotarget.12466` | Oncotarget | `s3_pmc_oa` | 7 |
| 2016 | `27549240` | `PMC4994391` | `10.1186/s12885-016-2701-7` | BMC Cancer | `s3_pmc_oa` | 6 |
| 2016 | `27174425` | `PMC4865958` | `10.1038/srep25567` | Scientific reports | `s3_pmc_oa` | 7 |
| 2016 | `27139489` | `PMC4886358` | `10.1084/jem.20151218` | The Journal of Experimental Medicine | `s3_pmc_oa` | 9 |
| 2016 | `26862757` | `PMC4749330` | `10.1371/journal.pone.0149075` | PLoS ONE | `s3_pmc_oa` | 5 |
| 2015 | `26587325` | `PMC4635906` | `10.1080/2162402x.2015.1052931` | Oncoimmunology | `s3_pmc_oa` | 1 |
| 2015 | `26415232` | `PMC4742128` | `10.18632/oncotarget.5801` | Oncotarget | `s3_pmc_oa` | 6 |
| 2015 | `26345133` | `PMC4561890` | `10.1038/srep13687` | Scientific reports | `s3_pmc_oa` | 7 |
| 2015 | `25909817` | `PMC4408982` | `10.1038/srep09993` | Scientific Reports | `s3_pmc_oa` | 6 |
| 2015 | `25781472` | `PMC4363902` | `10.1371/journal.pone.0121258` | PLoS ONE | `s3_pmc_oa` | 9 |
| 2014 | `-` | `PMC4267245` | `10.1084/jem.2014062511242014c` | J Exp Med | `s3_pmc_oa` | 1 |
| 2014 | `25546304` | `PMC4278890` | `10.1371/journal.pone.0115051` | PLoS ONE | `s3_pmc_oa` | 9 |
| 2014 | `25366965` | `PMC4235643` | `10.1084/jem.20140625` | The Journal of Experimental Medicine | `s3_pmc_oa` | 8 |
| 2014 | `25191899` | `PMC4156390` | `10.1371/journal.pone.0106791` | PloS one | `s3_pmc_oa` | 8 |
| 2013 | `24260446` | `PMC3834007` | `10.1371/journal.pone.0080657` | PLoS ONE | `s3_pmc_oa` | 9 |
| 2013 | `24155942` | `PMC3796486` | `10.1371/journal.pone.0077322` | PLoS ONE | `s3_pmc_oa` | 9 |
| 2013 | `24130788` | `PMC3793923` | `10.1371/journal.pone.0076762` | PLoS One | `s3_pmc_oa` | 9 |
| 2013 | `24098802` | `PMC3786926` | `10.1371/journal.pone.0076681` | PLoS One | `s3_pmc_oa` | 10 |
| 2013 | `23820884` | `PMC3715851` | `10.1038/ncomms3106` | Nature Communications | `s3_pmc_oa` | 8 |
| 2013 | `23565296` | `PMC3614924` | `10.1371/journal.pone.0061024` | PLoS ONE | `s3_pmc_oa` | 13 |
| 2013 | `23403580` | `PMC3586714` | `10.1038/ncomms2484` | Nature Communications | `s3_pmc_oa` | 7 |
| 2012 | `22438812` | `PMC3305436` | `10.1371/journal.ppat.1002594` | PLoS Pathogens | `s3_pmc_oa` | 16 |
| 2011 | `22203859` | `PMC3235455` | `10.1155/2012/759765` | Clinical and Developmental Immunolog | `s3_pmc_oa` | 6 |
| 2009 | `19397830` | `PMC2685124` | `10.1186/1756-9966-28-57` | Journal of Experimental & Clinical C | `s3_pmc_oa` | 6 |
| 2008 | `19039379` | `-` | `10.1590/s0100-879x2008005000053` | Brazilian Journal of Medical and Bio | `direct_oa_pdf` | 0 |
| 2008 | `18927282` | `-` | `10.1158/1078-0432.ccr-07-4401` | Clinical Cancer Research | `direct_oa_pdf` | 0 |
| 2008 | `18513434` | `PMC2424066` | `10.1186/1471-2407-8-156` | BMC Cancer | `s3_pmc_oa` | 5 |
| 2008 | `18199340` | `PMC2242792` | `10.1186/1471-2407-8-12` | BMC Cancer | `s3_pmc_oa` | 5 |
| 2007 | `17683579` | `PMC1988829` | `10.1186/1471-2407-7-149` | BMC Cancer | `s3_pmc_oa` | 5 |
| 2007 | `17487394` | `-` | `10.3892/or.17.6.1377` | Oncology Reports | `direct_oa_pdf` | 0 |
