# Modality 3: Legal OA Image Forensics Report — Rank 100: Feifan Guo (郭非凡)

- **ORCID**: `0000-0001-6628-7647`
- **OpenAlex**: `A5084253854`
- **Seeds**: `10.1038/s41467-026-71581-y`, `10.1038/s42003-022-03609-0`
- **Final Verdict**: **CLEAN (`0/34` confirmed duplications across `216` screened figures; 0.0% FP verified locally)**

## 1. Exact Clean Denominators & Scope

| Metric | Count |
|---|---:|
| Disambiguated clean career papers (EuropePMC + PubMed) | 84 |
| Homonyms purged (electrochemistry, liquid metal, unrelated `F. Guo`) | 25 |
| OA / Nature-family targets probed | 47 |
| **Legal OA papers harvested & image-screened** | **34** |
| **Native-DPI figures screened** | **216** |
| Within-paper cross-figure pairs tested (`Orig`, `HFlip`, `VFlip`, `Rot180`) | 695 |
| Cross-paper pre-filtered pairs tested (`sim >= 0.72`) | 4 |
| Raw / deduplicated CV alerts (`HP-NCC >= 0.48–0.50`) | 84 / 84 |
| **Top candidate plates visually verified locally (`MediaResolution="high"`)** | **25 (+1 deep-dive plate = 26)** |
| **Confirmed cross-condition / cross-experiment raster duplications** | **0** |

## 2. Era & Authorship Role Split (Screened OA Papers)

- **Era split**: `Fudan_Univ`: **15**, `SINH_SIBS_CAS`: **19**, `Penn_State_US`: **0** (note: early Penn State papers were non-OA/unavailable on `pmc-oa-opendata`).
- **Authorship role split**: `last_or_corresponding`: **23**, `senior_co`: **3**, `middle`: **8**.
- **Harvest source split**: AWS S3 `pmc-oa-opendata` direct HTTPS: **22** papers; HTTP-200 Nature/Springer media: **12** papers. Zero Cloudflare/CAPTCHA bypasses.
- **Note on historical erratum**: PubMed records 1 prior erratum in the SINH/SIBS era (`PMID 28982653` / `PMC5697940`, *Diabetes* 2017 Erratum on *Deletion of ATF4 in AgRP Neurons Promotes Fat Loss Mainly...*), outside the harvested OA figures.

## 3. Mandatory Local High-Resolution Visual Verification Summary

All **25** top-ranked comparison plates (`verify_01`–`verify_25`) plus **1** full-resolution per-channel RGB/ECC deep-dive plate (`deep_PMC5965899_Fig6L_vs_Fig7D.jpg`) were inspected locally via `read_file` with `MediaResolution="high"`:

- **Repeated text / axis / legend labels (benign)**: Plates `#01`, `#02`, `#03`, `#04`, `#06`, `#10`, `#11`, `#12`, `#14`, `#18`, `#20`, `#22`
- **Brain-slice atlas / review icons / cartoon insets (benign)**: Plates `#08`, `#09` (*Adv Sci* 2025 Paxinos atlas schematics), `#15`, `#17`, `#23` (*Nat Aging* 2025 review icons), `#21`, `#24`, `#25` (*Nat Commun* 2022 schematic insets/microtube)
- **Symmetric self-overlap HFlip of identical WB strip (benign)**: Plates `#13` (`PMC6358569` Fig 5D), `#16` (`PMC3712031` Fig 1A), `#19` (`PMC3916120` Fig 5A)
- **Visually distinct Western blots (benign)**: Plate `#07` (`PMC5965899` *PLoS Biol* 2018 Fig 1A `iBAT` vs Fig 3H `iWAT cold`, distinct band shapes/smears, `HP-NCC = 0.575`)
- **Deep-dive IF panel check (benign grid FP)**: Plate `#05` (`PMC5965899` *PLoS Biol* 2018 Fig 6L `IF:UCP-1` vs Fig 7D `IF:PKA C`, `iWAT-SVF`; Feifan Guo is **#13/20 middle author**, last author Hao Ying; live Crossref unretracted/no erratum). Whole-panel `ECC = 0.885` was caused solely by the identical `2x3` black-panel white-border grid; high-res visual inspection of `deep_PMC5965899_Fig6L_vs_Fig7D.jpg` proves **completely distinct cells, distinct DAPI nuclear positions, and distinct lipid-droplet morphologies**.

## 4. Screened OA Papers Table (34 Papers, 216 Figures)

| Year | Key | DOI | Era | Role | Journal | Figs | Source |
|---:|---|---|---|---|---|---:|---|
| 2026 | PMC13243562 | `10.1038/s41467-026-71581-y` | Fudan_Univ | last_or_corresponding | Nature communications | 9 | nature_media_200_ok |
| 2025 | PMC12517170 | `10.1093/lifemedi/lnaf027` | Fudan_Univ | middle | Life medicine | 1 | s3_opendata_direct_ok |
| 2025 | PMC12279160 | `10.1002/advs.202502421` | Fudan_Univ | last_or_corresponding | Advanced science (Weinheim,  | 6 | s3_opendata_direct_ok |
| 2025 | 10.1038_s43587-025-00935-w | `10.1038/s43587-025-00935-w` | Fudan_Univ | middle | Nature aging | 4 | nature_media_200_ok |
| 2024 | PMC11391058 | `10.1038/s41467-024-52059-1` | Fudan_Univ | last_or_corresponding | Nature communications | 8 | nature_media_200_ok |
| 2024 | PMC11095201 | `10.1002/advs.202309255` | Fudan_Univ | last_or_corresponding | Advanced science (Weinheim,  | 8 | s3_opendata_direct_ok |
| 2023 | PMC9840628 | `10.1038/s42003-023-04425-w` | Fudan_Univ | last_or_corresponding | Communications biology | 4 | nature_media_200_ok |
| 2023 | PMC11748975 | `10.1093/lifemeta/load004` | Fudan_Univ | last_or_corresponding | Life metabolism | 6 | s3_opendata_direct_ok |
| 2023 | PMC10570141 | `10.1038/s43587-023-00479-x` | Fudan_Univ | middle | Nature aging | 8 | nature_media_200_ok |
| 2023 | PMC10175747 | `10.1073/pnas.2215590120` | Fudan_Univ | last_or_corresponding | Proceedings of the National  | 6 | s3_opendata_direct_ok |
| 2023 | PMC10154316 | `10.1038/s41467-023-38141-0` | Fudan_Univ | last_or_corresponding | Nature communications | 8 | nature_media_200_ok |
| 2022 | PMC9592609 | `10.1038/s41467-022-33932-3` | Fudan_Univ | middle | Nature communications | 8 | nature_media_200_ok |
| 2022 | PMC9547924 | `10.1038/s41392-022-01170-0` | Fudan_Univ | last_or_corresponding | Signal transduction and targ | 1 | nature_media_200_ok |
| 2022 | PMC9249868 | `10.1038/s42003-022-03609-0` | Fudan_Univ | last_or_corresponding | Communications biology | 4 | nature_media_200_ok |
| 2022 | PMC9192766 | `10.1038/s41467-022-31154-1` | SINH_SIBS_CAS | middle | Nature communications | 8 | nature_media_200_ok |
| 2022 | PMC8829800 | `10.1016/j.molmet.2021.101393` | SINH_SIBS_CAS | last_or_corresponding | Molecular metabolism | 3 | s3_opendata_direct_ok |
| 2022 | 10.1038_s42255-022-00687-6 | `10.1038/s42255-022-00687-6` | Fudan_Univ | senior_co | Nature metabolism | 7 | nature_media_200_ok |
| 2021 | PMC7995702 | `10.1186/s12986-021-00564-1` | SINH_SIBS_CAS | last_or_corresponding | Nutrition & metabolism | 5 | s3_opendata_direct_ok |
| 2020 | PMC7551358 | `10.1016/j.molmet.2020.101084` | SINH_SIBS_CAS | last_or_corresponding | Molecular metabolism | 6 | s3_opendata_direct_ok |
| 2020 | PMC7275074 | `10.1038/s41467-020-16662-2` | SINH_SIBS_CAS | last_or_corresponding | Nature communications | 7 | nature_media_200_ok |
| 2019 | PMC6804630 | `10.2337/db18-1233` | SINH_SIBS_CAS | senior_co | Diabetes | 7 | s3_opendata_direct_ok |
| 2019 | PMC6358569 | `10.1016/j.molmet.2018.12.003` | SINH_SIBS_CAS | last_or_corresponding | Molecular metabolism | 6 | s3_opendata_direct_ok |
| 2018 | PMC5965899 | `10.1371/journal.pbio.2004225` | SINH_SIBS_CAS | middle | PLoS biology | 15 | s3_opendata_direct_ok |
| 2017 | PMC5579599 | `10.3390/nu9080805` | SINH_SIBS_CAS | senior_co | Nutrients | 6 | s3_opendata_direct_ok |
| 2017 | PMC5359910 | `10.1186/s13578-017-0141-y` | SINH_SIBS_CAS | middle | Cell & bioscience | 1 | s3_opendata_direct_ok |
| 2016 | PMC5325395 | `10.18632/oncotarget.11626` | SINH_SIBS_CAS | last_or_corresponding | Oncotarget | 5 | s3_opendata_direct_ok |
| 2016 | PMC5008012 | `10.1098/rsob.160131` | SINH_SIBS_CAS | last_or_corresponding | Open biology | 7 | s3_opendata_direct_ok |
| 2014 | PMC3916120 | `10.1111/jcmm.12166` | SINH_SIBS_CAS | last_or_corresponding | Journal of cellular and mole | 9 | s3_opendata_direct_ok |
| 2013 | PMC3749345 | `10.2337/db13-0182` | SINH_SIBS_CAS | last_or_corresponding | Diabetes | 7 | s3_opendata_direct_ok |
| 2013 | PMC3712031 | `10.2337/db12-1050` | SINH_SIBS_CAS | last_or_corresponding | Diabetes | 7 | s3_opendata_direct_ok |
| 2013 | PMC3554364 | `10.2337/db12-0244` | SINH_SIBS_CAS | middle | Diabetes | 9 | s3_opendata_direct_ok |
| 2012 | PMC3447917 | `10.2337/db11-1278` | SINH_SIBS_CAS | last_or_corresponding | Diabetes | 7 | s3_opendata_direct_ok |
| 2011 | PMC3046835 | `10.2337/db10-1246` | SINH_SIBS_CAS | last_or_corresponding | Diabetes | 7 | s3_opendata_direct_ok |
| 2010 | PMC2797918 | `10.2337/db09-0929` | SINH_SIBS_CAS | last_or_corresponding | Diabetes | 6 | s3_opendata_direct_ok |
