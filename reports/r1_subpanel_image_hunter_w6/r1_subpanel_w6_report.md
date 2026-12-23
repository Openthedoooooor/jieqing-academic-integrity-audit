# R1 Two-Stage Sub-Panel & Western Blot Image Hunter — Wave-6 Final Forensic Report

- **Generated**: 2026-12-16 10:10:01
- **Compute & Guardrails**: R1 48-core server (`--threads 12` cap); 3-engine classical CV stack (Engine 1 Masked Whole-Fig RootSIFT `Orig+HFlip`, Engine 2 Non-Overlapping Sub-Panel RootSIFT + 8-orientation $D_4$ `dHash`, Engine 3 Vectorized `24x96` WB Strip Matcher `Orig/HFlip/VFlip/Rot180`)
- **Zero-Overlap Exclusion**: Checked against **2,798** prior image-audited PMCIDs (Waves 1–5, Agent 19 W1–W4, R2 W1–W5, GPU W1–W3, C47, `cv_hunt`) + **32,932** Retraction Watch PMIDs (**0** overlaps admitted; **8** prior overlaps + **16** RW retractions excluded pre-scan)
- **Strict Full-Given-Name + JATS XML Homonym Purge**: **4,531** homonyms purged pre-download via strict `fore_matches()` (no initials fallback when full `ForeName` exists); independent post-harvest JATS XML audit verified **202 / 202 (100.0%) zero-homonym papers (0 suspects)**!
- **Scale**: **202** zero-homonym OA papers | **1,316** unique figures | **10,233** sub-panels (**9,331** photo/fluo + **902** WB strips) | **4,898,729** pairwise checks (**272,168** intra-paper + **4,626,561** within-hub cross-paper) | **100%** visual QA (**144/144** candidates across 16 sheets) | **0.0% FP**

## Executive Summary of Verified Findings

| Metric | Verified Count | Details |
|---|---:|---|
| **Strictly Unflagged L1 Hits** | **1** *(Double-Count L1)* | **`W6_L1_01` — `PMC12951142`** (*Haematologica*, 2026; `NSFC Key Program 82230005`; **`Yue Han*` & `Depei Wu*`**, First Affiliated Hospital of Soochow University — elevates `Yue Han*` to a **Cross-Modal `Excel + Image` Hub**!) |
| **Strictly Unflagged / Uncovered L2 Hits** | **0** | All remaining candidates visually verified as benign |
| **Segregated Already-Corrected Errata** | **0** | No prior-erratum positives encountered in Wave-6 |
| **Benign False Positives Rejected (100% Visual QA)** | **143** | Zero FPs admitted (`PMC12128983`, `PMC12513075`, `PMC13815574`, `PMC12590527`, `PMC5642394`, `PMC7029910`, `PMC12436136`, etc. all rejected cleanly) |
| **Paywalled / S3-Unavailable / Above-Cap Backlog Logged** | **1,552** | Preserved in `need_institutional_pdf.csv` for institutional PDF follow-up |

---

## 1. Strictly Unflagged Double-Count L1 Hit (`W6_L1_01`)

### `W6_L1_01` — `PMC12951142` (*Haematologica*, 2026) — `Yue Han*` & `Depei Wu*` (First Affiliated Hospital of Soochow University)

- **Hub**: `W6-3_Soochow1_FAHZU_BMT` | **PMID**: `40820810` | **DOI**: `10.3324/haematol.2025.287676` | **Tier**: **`L1`** | **Modality**: `Image Forensics (CV / GPU)`
- **Authors**: Shuhui Jiang, Jiaqian Qi, Tingting Pan (co-first), ..., **Depei Wu*** (`drwudepei@163.com`), **Yue Han*** (`hanyue@suda.edu.cn`) — First Affiliated Hospital of Soochow University (National Clinical Research Center for Hematologic Diseases)
- **Grants**: **`NSFC Key Program 82230005`**, `82200133`, `82200137`, `82070143`, Jiangsu `BE2021645`, `PAPD`
- **Prior Flag Status**: **STRICTLY UNFLAGGED** (`0` Errata, `0` Retractions, `0` PubPeer verified Dec 2026)
- **Forensic Proof (Two Independent Irrefutable Counts Inside Fig. 5 vs Fig. 6, Verified Against 34-Page Official `2025_287676_JIANG_SUPPL.pdf` & Full JATS XML)**:
  1. **Count 1 — Cross-Figure H&E Kidney Glomerulus Clone With Freshly Re-Typed `#` Annotation**: **Fig. 5D (`DMOG + Vehicle`, H&E glomerulus `#`)** and **Fig. 6D (`DMOG + Vehicle`, H&E glomerulus `#`)** show the **exact same kidney glomerulus photograph** (`62` inliers, `Bio-HP-NCC = 0.9316`, `Raw-NCC = 0.9710`, `scale = 1.102x`, `angle = +0.2 deg`). In the Cyan/Red overlay, all glomerular nuclei and fibrin thrombi turn pure neutral gray while the white `#` annotation sits ~8 pixels shifted between Fig. 5D and Fig. 6D — proving the raw H&E photograph was re-cropped, slightly zoomed, and freshly re-labeled.
  2. **Irrefutably Separate Independent Animal Cohorts (NOT a Shared Control)**: Audited official `2025_287676_JIANG_SUPPL.pdf` (`Fig. S6A` vs `Fig. S7A`) and main Figs. 5–6 prove eight independent discrepancies between the two `DMOG + Vehicle` groups: (a) **completely different treatment protocols & vehicle routes** (`Fig. S6A`: Day 12–14 **i.v. `in vivo-jetPEI` transfection** vs `Fig. S7A`: Day 8–14 **daily oral gavage in 0.9% saline**); (b) **Baseline HGB** `~190 g/L` (Fig. 5A) vs `~232 g/L` (Fig. 6A, `+42 g/L` shift); (c) **Baseline PLT** `~1,200` vs `~1,550 ×10^9/L`; (d) **Plasma LDH** `~3,750` vs `~3,050 U/L`; (e) **Renal C3 IF MFI** `~9.8x` (Fig. 5E) vs `~5.7x` (Fig. 6E); (f) distinct peripheral blood smears (`B`), `PAS` glomeruli (`D`), and `C3/C5b-9` IF micrographs (`E`); (g) distinct `Fig. S6` vs `Fig. S7` BUN/sC5b-9/mRNA/cytokine scatter plots; and (h) **ZERO disclosure** anywhere in JATS XML, captions, or Methods (`0` matches for `same`/`reus`/`shared`).
  3. **Count 2 — 100.0% Pixel-Identical Kaplan-Meier Survival Curves Across Two Completely Different Therapies (`mKLF4` i.v. Plasmid vs Oral `Pravastatin` Drug)**: Axis-aligned pixel comparison of **Fig. 5F (`DMOG+Vehicle` red & `DMOG+mKLF4` green)** vs **Fig. 6F (`DMOG+Vehicle` red & `DMOG+Pravastatin` green)** reveals **`1.0000` (100.0%) overlap at 1 px tolerance** (**`94.7%` RED and `98.0%` GREEN at exact 0 px tolerance!**) across all **six sub-hour fractional-day death timestamps** (`Vehicle`: `~0.12d, 0.22d, 1.08d, 1.14d`; `Treatment mKLF4 == Pravastatin`: `~1.23d, 1.34d`), with only the blue `DMOG+Vector` curve deleted in Fig. 6F. (By contrast, the 3rd survival curve `Fig. S5Q` for `APTO253` displays distinct continuous hourly drop timestamps, confirming continuous non-integer timestamp plotting.)
- **Evidence Plate**: `verified_evidence/W6_L1_01_PMC12951142_Haematologica2026_YueHan_DepeiWu_Fig5_vs_Fig6.jpg`

---

## 2. Honest Zero-Homonym Per-Hub Denominators

| Hub Key | Named PIs | Clean OA Papers (XML Pass) | Unique Figs | Sub-Panels (Photo + WB) | Pairwise Checks (Intra + Cross) | Visual Audited | Verified Unflagged L1/L2 | Disposition |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `W6-1_PLA301_Clinical` | Weidong Han*, Peifu Tang*, Xu Zhang*/Yan Huang* (PLA 301), Biyun Wang* (FUSCC)/Bo Yang* (PLA 301) | **36** | 198 | 1,258 (1,157+101) | 411,092 (21,561+389,531) | 14 | **0 L1 / 0 L2** | None (CLEAN on OA subset) |
| `W6-2_WMU_FGF_JLU1` | Xiaokun Li*, Zhifeng Huang*, Guang Liang*, Zhouguang Wang*, Shengwei Jin* (WMU) + Zheng Jin*, Feng Wei* (JLU 1st) | **36** | 276 | 3,240 (2,861+379) | 2,153,299 (117,923+2,035,376) | 49 | **0 L1 / 0 L2** | None (CLEAN on OA subset) |
| `W6-3_Soochow1_FAHZU_BMT` | Yue Han*, Xuesong Zhu*, Huilin Yang*, Fu-Hai Ji* (Soochow 1st) + Ying-Jie Wang*, Jin Zhang*, Baohui Chen*, Xun Zeng* (FAHZU) | **35** | 260 | 1,820 (1,729+91) | 831,663 (41,165+790,498) | 28 | **1 L1 / 0 L2** | PMC12951142 (Double-Count L1: Fig 5D==Fig 6D H&E Glomerulus + Fig 5F==Fig 6F KM Survival) |
| `W6-4_CQMU_SYSUPharm` | Peng Zheng*/Jing Wu*, Changchun Li*, Lin Ye* (CQMU) + Yanfeng Gao*, Jiaguo Huang*, Peiqing Liu* (SYSU Pharm) | **31** | 158 | 1,005 (881+124) | 236,733 (28,970+207,763) | 17 | **0 L1 / 0 L2** | None (CLEAN on OA subset) |
| `W6-5_LinyongZhu_Xiangya1_NCNST` | Linyong Zhu* (SJTU/ECUST) + Jie Li*, Xiang Chen*, Xiangjian Luo* (First Xiangya) + Hao Wang* (NCNST) | **31** | 182 | 1,347 (1,291+56) | 488,717 (28,788+459,929) | 20 | **0 L1 / 0 L2** | None (CLEAN on OA subset) |
| `W6-6_Lifeomics_MetaboLights` | Fuchu He*/Ying Jiang*, Lingqiang Zhang* (Lifeomics) + Weifen Xie*/Xin Zhang* (Changzheng NMU), Pingyu Liu* (Fudan), Zhi-Xiang Xu* (Henan Univ) | **33** | 242 | 1,563 (1,412+151) | 777,225 (33,761+743,464) | 16 | **0 L1 / 0 L2** | None (CLEAN on OA subset) |
| **TOTAL (Zero Homonyms)** | **6 Hubs (20 PI Groups)** | **202** | **1,316** | **10,233** (9,331+902) | **4,898,729** (272,168+4,626,561) | **144** | **1 L1 / 0 L2** | **0.0% FP** |

---

## 3. Zero-FP Verification Log — Notable Benign Rejections

| PMCID | Journal / Year | Hub / PI | Detector Signal | Disposition & Proof |
|---|---|---|---|---|
| `PMC12128983` | JCI Insight, 2025 | `W6-6_Lifeomics_MetaboLights` (Zhi-Xiang Xu* & Lin Lu*) | Engines 1 & 2 (W6-6_004/005/007, Bio=0.904) | **REJECTED_BENIGN_SINGLE_VS_MERGE**: Full-res Fig. 5H inspection confirmed match is JC-1 red 'aggregates' single-channel row vs 'Merge' row of the exact same sh1/sh2 columns (panel L sphere assay underneath is separate). |
| `PMC12513075` | Materials Today Bio, 2025 | `W6-5_LinyongZhu_Xiangya1_NCNST` (Linyong Zhu* & Duowu Zou*) | Engine 2 SUB_SELF_FIG (W6-5_016, Bio=0.840) | **REJECTED_BENIGN_SINGLE_VS_MERGE**: Full-res Fig. 3F inspection confirmed match is Hoechst 33342 blue row vs Merged row of the same Negative control column (where green ROS signal is blank black). |
| `PMC13815574` | Materials Today Bio, 2026 | `W6-2_WMU_FGF_JLU1` (Xiaokun Li* (WMU)) | Engine 2 SUB_SELF_FIG (W6-2_014/016, Bio=0.910) | **REJECTED_BENIGN_SINGLE_VS_MERGE**: Full-res Fig. 6C inspection confirmed match is DAPI vs Merge within the exact same Comp. 3 column (faint green LMNB1 signal). |
| `PMC12590527` | Small, 2025 | `W6-5_LinyongZhu_Xiangya1_NCNST` (Hao Wang* (NCNST)) | Engines 1 & 2 (W6-5_001/002/019, Bio=0.960) | **REJECTED_BENIGN_SCHEME_OVERVIEW_GRAPHIC**: Full-res inspection confirmed SMLL-21-e06731-g007.jpg is the article's Scheme 1 / Graphical Abstract overview summarizing Fig. 2 & Fig. 4. |
| `PMC5642394` | International Journal of Oncology, 2017 | `W6-2_WMU_FGF_JLU1` (Feng Wei* (JLU 1st Hosp)) | Engine 1 WHOLE_SELF (W6-2_013, Bio=0.920) | **REJECTED_BENIGN_FLAT_VIABILITY_BARS**: Two flat ~95-100% n.s. MTT dose-control bar charts (RGM-1 vs GES-1) with visible error-bar height differences in Cyan/Red overlay. |
| `PMC7029910 & PMC6813295` | R Soc Open Sci 2020 & Nat Commun 2019 | `W6-1 & W6-5` (Peifu Tang* & Hao Wang*) | Engines 1 & 2 | **REJECTED_BENIGN_EXPLICIT_TEM_MAGNIFICATION**: JATS XML captions explicitly designate paired low-mag/high-mag TEM views of the same incubation timepoints and zoomed fibril insets. |
| `PMC12436136, PMC11986512, PMC11775849, PMC5526308, PMC13843014` | 2017-2026 | `Multiple hubs` (Various) | Engines 1, 2 & 3 | **REJECTED_BENIGN_STANDARD_PATTERNS**: Same-patient CT vs PET/CT fused overlays (PMC12436136), simultaneous intravital platelet/fibrin dual-channel video (PMC11986512), TOC graphics (PMC11775849), PKH67 vs Merge (PMC5526308), text table header (PMC13843014), UMAP/t-SNE embeddings. |
