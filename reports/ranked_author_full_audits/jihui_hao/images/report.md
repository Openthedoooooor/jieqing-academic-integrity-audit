# Full-Career Legal OA Image Forensics Audit — Jihui Hao (郝继辉)

- **Target Author**: Jihui Hao (郝继辉), Tianjin Medical University Cancer Institute and Hospital (TMUCIH)
- **ORCID**: `0000-0002-1607-1730` (OpenAlex: `A5079537374`)
- **Modality**: Legal Open-Access Image Forensics (Intra-paper exhaustive + Cross-paper BoVW Top-`2,000`, RootSIFT + RANSAC + Bio-HP-NCC)
- **Audit Date**: `2026-12-24`
- **Headline Verdict**: **`1` Confirmed L1 Image Violation (RE-VERIFIED Seed `PMC13121634` / STTT Apr 2026, Fig. 7d ultrasound), `0` New Additional L1 Image Violations on Jihui Hao's `88` strictly disambiguated legal OA papers** across `34/34` visually inspected 300-DPI Inferno diffmap plates (`3.51 MB`).

> [!IMPORTANT]
> **Strict Disambiguation Catch (0% False Attribution)**: Post-harvest PubMed `ForeName` verification identified and **purged `28` non-Jihui `Hao J` homonyms** inside the initial `116` harvested OA pool (including `17 Jie Hao`, `5 Jian Hao`, `2 Jiaru Hao`, etc.). One of those purged homonyms — **`PMID 27190997` (`10.1155/2016/7396392`, *BioMed Research International*, 2016; author `Jian Hao`, PI `Xiong-Zhi Wu`, TMUCIH)** — contains a genuine unflagged Transwell duplication in Fig. 2c (`324/324` inliers, `raw_ncc = 0.9800`, `hp_ncc = 0.9771`), which is logged below strictly as an **excluded incidental homonym finding** and **NOT** attributed to Jihui Hao.

## 1. Strict Author Disambiguation & Exact Denominators

| Metric | Count |
|---|---:|
| Strictly verified primary papers (`Jihui Hao` / `Ji-Hui Hao` / ORCID) | **186** |
| Total homonyms purged (`36` initial + `47` PubMed `ForeName` check) | **83** |
| Separate verified Errata / Corrections logged | **4** |
| Separate verified Retraction records logged | **4** |
| Legally harvested OA papers (AWS S3 `pmc-oa-opendata`, verified Jihui Hao) | **88** (2012-2026) |
| Verified native S3 figures (Jihui Hao) | **607** |
| Atomic sub-panels & rasters screened (full harvested pool incl. purged homonyms) | **6,006** (`5,985` S3 + `21` PDF) |
| Exhaustive intra-paper pairs tested (`IoA < 0.35`) | **249,239** |
| Cross-paper BoVW top-K pairs tested (`K <= 2,000`) | **2,000** |
| Raw geometric hits (`intra` / `cross`) | **3,835** (`3,829` / `6`) |
| Plates rendered & **visually inspected** (`< 4.5 MB` budget) | **34** (`3.51 MB`) |
| Confirmed **L1** image duplication (Jihui Hao) | **1** (Re-verified Seed `PMC13121634`) |
| New additional **L1** image duplication (Jihui Hao) | **0** |
| Excluded incidental homonym **L1** (`Jian Hao` / `Xiong-Zhi Wu`) | **1** (`PMC4844873`, not attributed to Jihui Hao) |

## 2. Re-Verified Confirmed Seed L1 (Jihui Hao*)

- **Paper**: *Signal Transduction and Targeted Therapy* (Apr 2026) | `PMID 42045172` | `PMCID PMC13121634` | DOI `10.1038/s41392-026-02641-4`
- **Title**: *Targeting GPR34 in damage-associated macrophages enhances anti-tumor immunity and the efficacy of Surufatinib in pancreatic cancer.*
- **Finding (`Fig. 7d` orthotopic pancreatic tumor ultrasound)**: **Col 7 Row 2** (`Combined with GPR34a -> Surufatinib -> Last test`) is **pixel-for-pixel identical** to **Col 8 Row 1** (`Combined with GPR34a -> Chemotherapy + Surufatinib -> Day 0`). Re-verified directly from freshly harvested native Figure 7 (`plate_00_seed_L1_PMC13121634_Fig7d.jpg`): **`31/32` RootSIFT inliers (`96.9%`), `scale = 0.983×`, `angle = -0.04°`, `raw_ncc = 0.8706`, `hp_ncc = 0.7960`**. Also independently rediscovered in the full-career run (`plate_06_seed_reverify_42045172_vs_42045172.jpg`: `23/40` inliers, `raw_ncc = 0.832`, `hp_ncc = 0.795`).

## 3. Excluded Incidental Homonym L1 Discovery (NOT Jihui Hao)

- **Paper**: *BioMed Research International* (2016) | `PMID 27190997` | `PMCID PMC4844873` | DOI `10.1155/2016/7396392`
- **Actual Authors**: `Xiu-Li Ding, Ya-Nan Man, Jian Hao, Cui-Hong Zhu, Chang Liu, Xue Yang, Xiong-Zhi Wu` (Zhong-Shan-Men In-Patient Department, TMUCIH). **NOT `Jihui Hao` (`0000-0002-1607-1730`).**
- **Finding (`Fig. 2c` Transwell migration)**: **Panel (A)** (untreated control) == **Panel (D)** (`100 μg/mL GSPP`): **`324/324` inliers (`100.0%`), `orig +0.01°`, `1.001×`, `raw_ncc = 0.9800`, `hp_ncc = 0.9771`** (`plate_31_same_fig_27190997_vs_27190997.jpg`). Strictly excluded from Jihui Hao's tally.

## 4. Visual Inspection Verdict Table (All 34/34 Plates)

| # | Bucket | Pair (PMID) | Mode / Angle / Scale | Inliers | Raw NCC | HP-NCC | Verdict | FP Rule | Visual Finding |
|---:|---|---|---|---:|---:|---:|---|---|---|
| [#00](plates/plate_00_seed_L1_PMC13121634_Fig7d.jpg) | `SEED_L1_REVERIFY` | `42045172` vs `42045172` | orig / -0.0° / 0.98× | 31/32 | +0.871 | +0.796 | **CONFIRMED_L1** | `NONE_REAL_DUP` | RE-VERIFIED SEED L1 (PMC13121634 / STTT Apr 2026, Fig. 7d ultrasound): Col 7 Row 2 (GPR34a+Surufatinib Last test) == Col 8 Row 1 (GPR34a+Chemo+Surufatinib Day 0). 31/32 inliers (96.9%), scale=0.983x, ang=-0.04 deg, raw_ncc=0.8706, hp_ncc=0.7960; near-black 4x Inferno diffmap across entire ultrasound field, inflating Col 8 baseline ~10x. |
| [#01](plates/plate_01_seed_reverify_42045172_vs_42045172.jpg) | `SEED_REVERIFY` | `42045172` vs `42045172` | orig / -0.0° / 1.00× | 30/63 | +1.000 | +0.986 | **BENIGN** | `FP-9_segmentation_subcrop` | Same figure (STTT 2026 Fig. 7): segmentation sub-crop overlap between full bioluminescence row and right-most 3-mouse sub-block (pitch-black diffmap on exact identical sub-region). |
| [#02](plates/plate_02_seed_reverify_42045172_vs_42045172.jpg) | `SEED_REVERIFY` | `42045172` vs `42045172` | orig / +0.2° / 0.88× | 31/38 | +0.879 | +0.858 | **BENIGN** | `FP-9_plot_template` | Same paper (STTT 2026 Fig. 5): 4-bar log-scale chart template (10^0-10^5); bar heights and individual dots visibly differ in bright yellow on 4x Inferno diffmap. |
| [#03](plates/plate_03_seed_reverify_42045172_vs_42045172.jpg) | `SEED_REVERIFY` | `42045172` vs `42045172` | orig / -0.2° / 0.97× | 60/69 | +0.542 | +0.424 | **BENIGN** | `FP-9_plot_template` | Same figure (STTT 2026 Fig. 2): paired Kaplan-Meier survival curves (n=48/61 vs n=20/22); completely distinct step trajectories and risk tables. |
| [#04](plates/plate_04_seed_reverify_42045172_vs_42045172.jpg) | `SEED_REVERIFY` | `42045172` vs `42045172` | orig / -0.0° / 0.98× | 37/67 | +0.767 | +0.657 | **BENIGN** | `FP-9_plot_template` | Same paper (STTT 2026 Fig. 5): 4-group paired bar chart template (10^0-10^5); Control/MK2206/AZD5363/AZD8835 bar heights and dots differ clearly. |
| [#05](plates/plate_05_seed_reverify_42045172_vs_42045172.jpg) | `SEED_REVERIFY` | `42045172` vs `42045172` | orig / +0.7° / 0.97× | 27/31 | +0.788 | +0.717 | **BENIGN** | `FP-9_plot_template` | Same paper (STTT 2026 Fig. 5): 4-bar log-scale template; individual dots and bar heights differ visibly in diffmap. |
| [#06](plates/plate_06_seed_reverify_42045172_vs_42045172.jpg) | `SEED_REVERIFY` | `42045172` vs `42045172` | orig / +0.1° / 0.99× | 23/40 | +0.832 | +0.795 | **CONFIRMED_L1** | `NONE_REAL_DUP` | AUTOMATIC FULL-CAREER REDISCOVERY OF SEED L1 (PMC13121634 / STTT Apr 2026, Fig. 7d ultrasound): Col 7 Row 2 (Last test) == Col 8 Row 1 (Day 0), 23/40 inliers, scale=0.99x, ang=+0.1 deg, raw_ncc=0.832, hp_ncc=0.795; independently confirms plate #00. |
| [#07](plates/plate_07_cross_41392982_vs_35227284.jpg) | `CROSS` | `41392982` vs `35227284` | hflip / -90.2° / 0.80× | 11/28 | +0.897 | +0.861 | **BENIGN** | `FP-8_FP-9_grid_layout` | Cross-paper (41392982 vs 35227284, non-Jihui homonym grid): hflip -90.2 deg white grid-border match only; all nuclei/stains completely distinct in Inferno diffmap. |
| [#08](plates/plate_08_cross_41392982_vs_37831098.jpg) | `CROSS` | `41392982` vs `37831098` | orig / -0.2° / 0.77× | 11/19 | +0.918 | +0.764 | **BENIGN** | `FP-8_FP-9_grid_layout` | Cross-paper (41392982 vs 37831098, non-Jihui homonym grid): white border + DAPI/Merge header match only; nuclei and PLA/gammaH2AX signals clearly distinct. |
| [#09](plates/plate_09_cross_37831098_vs_35227284.jpg) | `CROSS` | `37831098` vs `35227284` | orig / +0.2° / 0.85× | 17/44 | +0.697 | +0.484 | **BENIGN** | `FP-8_FP-9_grid_layout` | Cross-paper (37831098 vs 35227284, non-Jihui homonym grid): white border + RPA2/DAPI header match only; all nuclei/signals completely distinct. |
| [#10](plates/plate_10_cross_41392982_vs_37831098.jpg) | `CROSS` | `41392982` vs `37831098` | orig / +0.1° / 0.77× | 12/23 | +0.842 | +0.600 | **BENIGN** | `FP-8_FP-9_grid_layout` | Cross-paper (41392982 vs 37831098, non-Jihui homonym grid): white border + DAPI/Merge header match only; S9.6 vs gammaH2AX nuclei completely distinct. |
| [#11](plates/plate_11_cross_41392982_vs_37831098.jpg) | `CROSS` | `41392982` vs `37831098` | orig / -0.0° / 0.77× | 10/49 | +0.497 | +0.689 | **BENIGN** | `FP-8_FP-9_grid_layout` | Cross-paper (41392982 vs 37831098, non-Jihui homonym grid): white border + DAPI/Merge header match only; TOPBP1/EdU vs PLA nuclei completely distinct. |
| [#12](plates/plate_12_cross_41392982_vs_37831098.jpg) | `CROSS` | `41392982` vs `37831098` | orig / -0.8° / 0.77× | 10/24 | +0.779 | +0.608 | **BENIGN** | `FP-8_FP-9_grid_layout` | Cross-paper (41392982 vs 37831098, non-Jihui homonym grid): white border + DAPI/Merge header match only; EdU:RPA vs PLA nuclei completely distinct. |
| [#13](plates/plate_13_cross_41392982_vs_35227284.jpg) | `CROSS` | `41392982` vs `35227284` | hflip / -90.2° / 0.80× | 11/28 | +0.897 | +0.861 | **BENIGN** | `FP-8_FP-9_grid_layout` | Cross-paper duplicate grid pair of #07 (white border + label template only; completely distinct cells). |
| [#14](plates/plate_14_cross_41392982_vs_37831098.jpg) | `CROSS` | `41392982` vs `37831098` | orig / -0.2° / 0.77× | 11/19 | +0.918 | +0.764 | **BENIGN** | `FP-8_FP-9_grid_layout` | Cross-paper duplicate grid pair of #08 (white border + label template only; completely distinct cells). |
| [#15](plates/plate_15_fluor_diff_37831098_vs_37831098.jpg) | `FLUOR_DIFF` | `37831098` vs `37831098` | orig / -0.4° / 0.77× | 29/71 | +0.864 | +0.711 | **BENIGN** | `FP-8_FP-9_grid_layout` | Same paper (37831098, non-Jihui homonym): Fig. 4 vs Fig. 6 white border + DAPI/Merge template; completely distinct nuclei. |
| [#16](plates/plate_16_fluor_diff_37831098_vs_37831098.jpg) | `FLUOR_DIFF` | `37831098` vs `37831098` | orig / +0.2° / 1.06× | 40/62 | +0.758 | +0.411 | **BENIGN** | `FP-8_FP-9_grid_layout` | Same paper (37831098, non-Jihui homonym): Fig. 3 vs Fig. 4 white border + row template; completely distinct nuclei. |
| [#17](plates/plate_17_fluor_diff_37517143_vs_37517143.jpg) | `FLUOR_DIFF` | `37517143` vs `37517143` | orig / +0.5° / 1.04× | 31/53 | +0.917 | +0.409 | **BENIGN** | `FP-9_inset_zoom_frame` | Same paper (37517143, non-Jihui homonym Jie Hao): Fig. 3 vs Fig. 6 H&E + IF zoom-box layout template; distinct tissues and stains. |
| [#18](plates/plate_18_fluor_diff_40125634_vs_40125634.jpg) | `FLUOR_DIFF` | `40125634` vs `40125634` | orig / +0.2° / 1.06× | 25/41 | +0.844 | +0.728 | **BENIGN** | `FP-8_FP-9_grid_layout` | Same paper (40125634, non-Jihui homonym Jingran Hao): white border + 50 um scale-bar template; distinct tissues (LoxP/Gdf10TG vs WT/Gdf10KO). |
| [#19](plates/plate_19_fluor_diff_35227284_vs_35227284.jpg) | `FLUOR_DIFF` | `35227284` vs `35227284` | orig / -0.2° / 1.10× | 21/58 | +0.921 | +0.855 | **BENIGN** | `FP-8_FP-9_grid_layout` | Same paper (35227284, non-Jihui homonym): live-cell time-lapse grid border match (DsRed-RPA1 vs DsRed-LAP2alpha); distinct foci trajectories. |
| [#20](plates/plate_20_fluor_diff_37831098_vs_37831098.jpg) | `FLUOR_DIFF` | `37831098` vs `37831098` | orig / +0.5° / 0.79× | 16/53 | +0.851 | +0.781 | **BENIGN** | `FP-8_FP-9_grid_layout` | Same paper (37831098, non-Jihui homonym): Fig. 5 vs Fig. 6 white border + PLA/DAPI/Merge template; distinct nuclei. |
| [#21](plates/plate_21_fluor_diff_37831098_vs_37831098.jpg) | `FLUOR_DIFF` | `37831098` vs `37831098` | orig / -0.2° / 0.90× | 12/41 | +0.799 | +0.796 | **BENIGN** | `FP-8_FP-9_grid_layout` | Same paper (37831098, non-Jihui homonym): Fig. 4 vs Fig. 7 white border + scale-bar template; distinct nuclei. |
| [#22](plates/plate_22_fluor_diff_28333072_vs_28333072.jpg) | `FLUOR_DIFF` | `28333072` vs `28333072` | orig / +1.2° / 0.74× | 15/17 | +0.634 | +0.613 | **BENIGN** | `FP-9_text_label` | Same paper (28333072): FISH nuclei match driven solely by 'A' and '5 um' labels; 1 central nucleus vs 2 arrow-marked nuclei. |
| [#23](plates/plate_23_diff_fig_39280611_vs_39280611.jpg) | `DIFF_FIG` | `39280611` vs `39280611` | orig / -0.0° / 1.43× | 190/193 | +0.948 | +0.870 | **BENIGN** | `FP-9_graphical_abstract` | Same paper (39280611): graphical abstract (fx1) vs Figure 4 (gr4) molecular docking structure diagram; not experimental micrograph data. |
| [#24](plates/plate_24_diff_fig_36476328_vs_36476328.jpg) | `DIFF_FIG` | `36476328` vs `36476328` | orig / +0.0° / 1.00× | 183/227 | +0.903 | +0.838 | **BENIGN** | `FP-9_plot_template` | Same paper (36476328): GO Cellular Component enrichment bar charts; visibly different bar lengths in bright yellow diffmap. |
| [#25](plates/plate_25_diff_fig_40125634_vs_40125634.jpg) | `DIFF_FIG` | `40125634` vs `40125634` | orig / +0.0° / 1.69× | 149/164 | +0.920 | +0.826 | **BENIGN** | `FP-9_graphical_abstract` | Same paper (40125634, non-Jihui homonym Jingran Hao): graphical abstract vs working-model schematic diagram; not experimental data. |
| [#26](plates/plate_26_diff_fig_39280611_vs_39280611.jpg) | `DIFF_FIG` | `39280611` vs `39280611` | orig / -0.1° / 0.77× | 97/99 | +0.989 | +0.983 | **BENIGN** | `FP-9_graphical_abstract` | Same paper (39280611): graphical abstract (fx1) vs Figure 1 (gr1) 3D protein ribbon structure; not experimental data. |
| [#27](plates/plate_27_diff_fig_41132830_vs_41132830.jpg) | `DIFF_FIG` | `41132830` vs `41132830` | orig / +0.0° / 1.13× | 91/143 | +0.915 | +0.793 | **BENIGN** | `FP-9_graphical_abstract` | Same paper (41132830): graphical abstract (ga1) vs Figure 7 (gr7) PCK1/PP2A pathway schematic; not experimental data. |
| [#28](plates/plate_28_hflip_rot_36971107_vs_36971107.jpg) | `HFLIP_ROT` | `36971107` vs `36971107` | hflip / +0.0° / 1.00× | 40/59 | +0.891 | +0.800 | **BENIGN** | `FP-9_schematic_cartoon` | Same figure (36971107): hflip match of mirrored 'Defender vs Attacker' balance scale cartoon schematic; not experimental data. |
| [#29](plates/plate_29_hflip_rot_27991933_vs_27991933.jpg) | `HFLIP_ROT` | `27991933` vs `27991933` | orig / -31.7° / 1.00× | 38/78 | +0.809 | +0.775 | **BENIGN** | `FP-9_text_label` | Same figure (27991933): rotated (-31.7 deg) match driven solely by legend text 'pLV-FOXP3+IgG / pLV-FOXP3+CCL5Ab'. |
| [#30](plates/plate_30_hflip_rot_41795000_vs_41795000.jpg) | `HFLIP_ROT` | `41795000` vs `41795000` | orig / +40.0° / 1.13× | 38/40 | +0.807 | +0.595 | **BENIGN** | `FP-9_schematic_cartoon` | Same figure (41795000, Communications Biology 2026): rotated (+40.0 deg) 3D protein crystal structure comparison; not experimental micrograph data. |
| [#31](plates/plate_31_same_fig_27190997_vs_27190997.jpg) | `SAME_FIG` | `27190997` vs `27190997` | orig / +0.0° / 1.00× | 324/324 | +0.980 | +0.977 | **INCIDENTAL_HOMONYM_L1** | `EXCLUDED_HOMONYM_JIAN_HAO` | PURGED HOMONYM (PMID 27190997 / PMC4844873 / DOI 10.1155/2016/7396392, BioMed Res Int 2016 — author is Jian Hao, PI Xiong-Zhi Wu at TMUCIH, NOT Jihui Hao!). Fig. 2c Panel A (untreated control) == Panel D (100 ug/mL GSPP): 324/324 inliers (100.0%), orig +0.01 deg, 1.001x, raw_ncc=0.9800, hp_ncc=0.9771. Strictly excluded from Jihui Hao's count. |
| [#32](plates/plate_32_same_fig_37697370_vs_37697370.jpg) | `SAME_FIG` | `37697370` vs `37697370` | orig / +0.0° / 1.00× | 308/316 | +0.979 | +0.965 | **BENIGN** | `FP-9_overview_subset` | Same figure (37697370): paired UMAP/t-SNE single-cell embeddings colored by different gene expression/annotations on identical coordinates. |
| [#33](plates/plate_33_same_fig_36685583_vs_36685583.jpg) | `SAME_FIG` | `36685583` vs `36685583` | orig / -0.0° / 0.99× | 248/326 | +0.993 | +0.989 | **BENIGN** | `FP-9_text_label` | Same figure (36685583): identical rotated text-label crop from a matrix/heatmap figure ('Co-stimulation / Inflammation-promoting / Parainflammation'). |

## 5. Separate Log of Verified Prior Errata & Retractions

### Errata / Corrections (4)
| Year | PMID | PMCID | DOI | Title |
|---:|---|---|---|---|
| 2019 | `31565190` | `PMC6756862` | `10.18632/oncotarget.27205` | Correction: Inhibition of HIF-1α by PX-478 enhances the anti-tumor effect of gemcitabine by inducing immunogenic cell death in pancreatic ductal adenocarcinoma. |
| 2022 | `34890971` | `-` | `10.1016/j.biomaterials.2021.121296` | Corrigendum to "Co-delivery of HIF1α siRNA and gemcitabine via biocompatible lipid-polymer hybrid nanoparticles for effective treatment of pancreatic cancer" [Biomaterials 46 (2015) 13-25]. |
| 2024 | `38177109` | `PMC10766595` | `10.1038/s41392-023-01721-z` | Correction: BICC1 drives pancreatic cancer progression by inducing VEGF-independent angiogenesis. |
| 2025 | `40517065` | `-` | `10.1016/j.drup.2025.101268` | Corrigendum to "A novel platinum(IV) prodrug, gramine-Pt(IV) enhances chemoimmunotherapy by activating cGAS-STING and modulating TGF-β-MHC-I axis" [Drug Resist. Updates 81 (2025) 101252]. |

### Retractions (4 records)
| Year | PMID | PMCID | DOI | Title |
|---:|---|---|---|---|
| 2019 | `30922919` | `-` | `10.1016/j.canlet.2019.03.036` | RETRACTED: HIF-1α mediates tumor-nerve interactions through the up-regulation of GM-CSF in pancreatic ductal adenocarcinoma. |
| 2023 | `37443111` | `PMC10344882` | `10.1038/s41392-023-01478-5` | BICC1 drives pancreatic cancer progression by inducing VEGF-independent angiogenesis. |
| 2026 | `41484065` | `PMC12764464` | `10.1038/s41392-025-02561-9` | Retraction Note: BICC1 drives pancreatic cancer progression by inducing VEGF-independent angiogenesis. |
| 2013 | `24198204` | `-` | `10.1007/s12032-013-0756-8` | The hypoxia-inducible factor-1 regulates the microRNA185 expression through binding to hypoxia response elements sequence 2. |
