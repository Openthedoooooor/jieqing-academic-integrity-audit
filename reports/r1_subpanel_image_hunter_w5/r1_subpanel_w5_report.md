# R1 Two-Stage Sub-Panel & Western Blot Image Hunter — Wave-5 Final Forensic Report

- **Generated**: 2026-12-16 09:12:34
- **Compute & Guardrails**: R1 48-core server (`--threads 12` cap); 3-engine classical CV stack (Engine 1 Masked Whole-Fig RootSIFT `Orig+HFlip`, Engine 2 Non-Overlapping Sub-Panel RootSIFT + 8-orientation $D_4$ `dHash`, Engine 3 Vectorized `24x96` WB Strip Matcher `Orig/HFlip/VFlip/Rot180`)
- **Zero-Overlap Exclusion**: Checked against **2,516** prior image-audited PMCIDs (Wave-1..Wave-4, Agent 19 W1..W4, R2 W1..W3, C47, `pi_01..pi_20`) + **32,932** Retraction Watch PMIDs (**0** overlaps admitted; **58** prior overlaps + **13** RW retractions excluded pre-scan)
- **Independent Full-Given-Name & JATS XML Homonym Purge**: **2,207** homonyms purged total (**3** post-harvest `Hua-Xiang Xu` FUSCC papers `PMC6584922`, `PMC7559054`, `PMC8168461` caught by full-given-name audit and cleanly subtracted from `W5-1` -> **209 / 209** verified zero-homonym OA papers!)
- **Scale**: **209** clean OA papers | **1,416** unique figures | **9,570** sub-panels (**8,973** photo/fluo + **597** WB strips) | **4,018,105** pairwise checks (**210,526** intra-paper + **3,807,579** within-hub cross-paper) | **100%** visual QA (**133** clean candidates across 15 sheets) | **0% FP**

## Executive Summary of Verified Findings

| Metric | Verified Count | Details |
|---|---:|---|
| **Strictly Unflagged L1 Hits** | **1** | **`W5_L1_01` — `PMC11926273`** (*Diabetes*, Apr 2025, `Sifan Chen* & Li Yan*`, SYSMH Endocrinology, NSFC `82222014` Youqing) |
| **Strictly Unflagged / Uncovered L2 Hits** | **0** | All remaining unflagged candidates visually verified as benign |
| **Segregated Already-Corrected Erratum Recall Validation** | **1** | **`W5_ERR_01` — `PMC11657131`** (*J Hematol Oncol*, 2024, `Guoxiang Cai*`, FUSCC) — autonomous `-89.18 deg` (`90 deg`) rotation detection, confirmed already corrected `2025-03-18` (`DOI: 10.1186/s13045-025-01685-3`); **NOT** counted as unflagged |
| **Benign False Positives Rejected (Visual + XML + Full-DPI PDF)** | **131** | Including `PMC12875703` (explicitly disclosed WB GAPDH control) and `PMC9780327` (same-field `90 deg` rotated Merge tile + clean `3.8 MB` Source Data `.xlsx`) |
| **Paywalled / S3-Unavailable / Above-Cap Backlog Logged** | **1,419** | Preserved in `need_institutional_pdf.csv` for institutional PDF follow-up |

---

## 1. Strictly Unflagged L1 Hit (`W5_L1_01`)

### `W5_L1_01` — `PMC11926273` (*Diabetes*, Apr 2025, Vol. 74, pp. 596–610) — `Sifan Chen*` & `Li Yan*` (SYSMH Endocrinology)

- **Hub**: `W5-2_SYSMH_MultiDept` | **PMID**: `39854218` | **DOI**: `10.2337/db24-0701` | **Tier**: **`L1`** | **Modality**: `Image Forensics (CV / GPU)`
- **Authors**: Tingting Zeng (1st), Kan Sun, Lifang Mai, Xiaosi Hong, Xiaodan He, Weijie Lin*, **Sifan Chen***, **Li Yan*** (Department of Endocrinology, Sun Yat-sen Memorial Hospital, Sun Yat-sen University)
- **Grants**: `NSFC 82222014` (Youqing), `32271185`, `82200902`, `2020B1111170009`, `202102100004`, `2023A03J0706`
- **Prior Flag Status**: **STRICTLY UNFLAGGED** (`0` Errata, `0` Retractions, `0` PubPeer verified Dec 2026)
- **Full-DPI Native PDF Verification**: Extracted lossless native rasters directly from `PMC11926273.1.pdf` (`Fig. 4`: `1667x687`, `Fig. 5`: `1682x919`); **`40` full-DPI SIFT inliers** align the entire Matrigel capillary network, circular well meniscus, and black-bordered bottom-left magnified inset to sub-pixel precision (Scanner: `30` inliers, `Bio-HP-NCC = 0.823`, `Raw-NCC = 0.927`, `scale = 1.194`, `angle = -0.1 deg`).
- **Why This Is an Irrefutable L1 (NOT a Benign Shared Control)**:
  1. **Cross-Figure Photographic & Inset Clone**: **Fig. 4K (`NC` — miRNA mimic negative control)** and **Fig. 5H (`NC mimics` — rescue co-transfection negative control)** show the **exact same Matrigel endothelial tube-formation photograph AND identical magnified bottom-left inset**.
  2. **Distinct Companion Experiments**: The companion wound-healing panels (`24h/48h` in Fig. 4K vs `0h/24h` in Fig. 5H) and crystal-violet Transwell invasion micrographs in the exact same `NC` vs `NC mimics` columns are **completely different images**, proving Fig. 4K and Fig. 5H depict separate independent experiments.
  3. **Mutually Contradictory Quantification Bar Charts**: Directly adjacent bar graphs report irreconcilable numerical measurements for the identical photograph — **Fig. 4K `NC`** reports **`Total tube length ≈ 55 mm/mm²`** (dots `~42–67`) & **`~48 tubes/field`**, whereas **Fig. 5H `NC mimics`** reports **`Total tube length ≈ 22 mm/mm²`** (< half!) & **`~180 tubes/field`** (`~3.8×` higher!). Zero disclosure appears in legends or text.
- **Exhaustive Intra-Paper Sweep**: All 15 cross-figure pairs across `Fig. 1–Fig. 6` were audited; the only other cross-figure match (`Fig. 3A` vs `Fig. 6A`) is a benign reused experimental timeline cartoon schematic.
- **Evidence Plate**: `verified_evidence/W5_L1_01_PMC11926273_Diabetes2025_SifanChen_Fig4K_vs_Fig5H_TubeFormation.jpg`

---

## 2. Segregated Already-Corrected Erratum Recall Validation (`W5_ERR_01` — NOT Counted as Unflagged)

### `W5_ERR_01` — `PMC11657131` (*Journal of Hematology & Oncology*, 2024) — `Guoxiang Cai*` (FUSCC)

- **Hub**: `W5-1_Fudan_SHMC_Zhongshan` | **PMID**: `39696364` | **DOI**: `10.1186/s13045-024-01643-5` | **Grants**: `82003317`, `8217112384`, `82303318`
- **Autonomous Detection**: Engine 1 (`WHOLE_SELF`) autonomously detected **Fig. 7F `Liver tumor 2 — LvPWAR6`** as a **`-89.18 deg` (`90 deg`) rotated clone** of **`Liver tumor 1 — Control`** (`26` inliers, `Bio-HP-NCC = 0.779`, `Raw-NCC = 0.805`, identical DAPI nuclear constellations with NK1.1 red dots attenuated).
- **Live Erratum Segregation**: Confirmed already corrected on **March 18, 2025** (*J Hematol Oncol* 18, 31; `DOI: 10.1186/s13045-025-01685-3`, specifically replacing `Fig. 7F LvPWAR6`). Segregated out of unflagged counts and `verified_image_hits_w5.csv` to maintain strict zero-inflation discipline.
- **Evidence Plate**: `verified_evidence/W5_ERR_01_SEGREGATED_PMC11657131_JHO2024_GuoxiangCai_Fig7F_Rot90.jpg`

---

## 3. Honest Zero-Homonym Per-Hub Denominators

| Hub Key | PIs / Institution | Clean OA Papers (XML Pass) | Unique Figs | Sub-Panels (Photo + WB) | Pairwise Checks (Intra + Cross) | Visual Audited | Verified Unflagged L1/L2 | Segregated Errata | Disposition |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `W5-1_Fudan_SHMC_Zhongshan` | Huixiong Xu* (Zhongshan), Guoxiang Cai* (FUSCC), Chao Zhao* (Fudan Med Mol Virol) | **36** | 233 | 1,410 (1,331+79) | 522,930 (26,171+496,759) | 22 | **0 L1 / 0 L2** | 1 | None (CLEAN unflagged on OA subset; 1 segregated Mar-2025 erratum recall PMC11657131) |
| `W5-2_SYSMH_MultiDept` | Sifan Chen* (Endocrinol), Jun Shen* (Radiol), Jinsong Li*/Song Fan* (Oral Surg) — SYSMH | **38** | 234 | 1,677 (1,591+86) | 735,255 (31,503+703,752) | 19 | **1 L1 / 0 L2** | 0 | PMC11926273 |
| `W5-3_GZLab_SKLRD` | Deyin Guo* (GZLab), Yuxia Zhang* (82125015), Du Feng* (SKLRD), Huisheng Liu* (GZLab) | **34** | 240 | 2,024 (1,884+140) | 924,238 (59,058+865,180) | 40 | **0 L1 / 0 L2** | 0 | None (CLEAN on OA subset) |
| `W5-4_SYSUPharm_TMUCIH` | Xianzhang Bu*/Zhenwei Peng* (SYSU), Demeng Chen* (SYSU 1st Hosp), Zhiqiang Liu* (TMUCIH Myeloma) | **32** | 204 | 1,455 (1,361+94) | 665,077 (35,083+629,994) | 8 | **0 L1 / 0 L2** | 0 | None (CLEAN on OA subset) |
| `W5-5_Xiangya2_HMU_CMU` | Feng Liu*/Yang Xiao*/Xia Li* (CSU 2nd Xiangya), Wanhai Xu* (HMU), Yongsheng Chang*/Jinwei Tian* (TMU/HMU) | **36** | 264 | 1,441 (1,316+125) | 553,044 (26,743+526,301) | 30 | **0 L1 / 0 L2** | 0 | None (CLEAN on OA subset; 1 explicitly disclosed WB GAPDH control PMC12875703) |
| `W5-6_SMHC_SUSTech_Ruijin` | Ti-Fei Yuan* (SMHC), Guozhi Xiao* (SUSTech), Jieming Qu* (SJTU Ruijin Hosp) | **33** | 241 | 1,563 (1,490+73) | 617,561 (31,968+585,593) | 14 | **0 L1 / 0 L2** | 0 | None (CLEAN on OA subset) |
| **TOTAL (Zero Homonyms)** | **6 Hubs (16 Named PIs)** | **209** | **1,416** | **9,570** (8,973+597) | **4,018,105** (210,526+3,807,579) | **133** | **1 L1 / 0 L2** | **1** | **0% FP** |

---

## 4. Zero-FP Verification Log — Notable Benign Rejections & Purged Homonyms

### Post-Harvest Full-Given-Name Homonyms Purged from `W5-1` (3 Papers Subtracted Exactly)
- `PMC6584922` (*J Cancer* 2019), `PMC7559054` (*JITC* 2020), `PMC8168461` (*Front Immunol* 2021): matched `Xu HX` initials at FUSCC, but full given name in JATS XML is **Hua-Xiang Xu** (FUSCC Pancreatic Surgery), not `Huixiong Xu*` (Zhongshan Hospital Ultrasound). All 3 papers (`5` unique figs, `35` sub-panels, `2` candidates) were subtracted cleanly from `W5-1`.

### Key Benign Candidates Rejected via XML Disclosure, Full-DPI PDF, Source Data Excel & Human-Eye Audit

| PMCID | Journal / Year | Hub / PI | Detector Signal | Disposition & Proof |
|---|---|---|---|---|
| `PMC12875703` | Chinese Medical Journal, 2026 | `W5-5_Xiangya2_HMU_CMU` (Yongsheng Chang) | Engine 3 WB_X_FIG (Bio-HP-NCC=0.975, Raw-NCC=0.992) | **REJECTED_BENIGN_EXPLICITLY_DISCLOSED**: JATS XML explicitly discloses verbatim: 'The bands corresponding to GAPDH in Figure 2A, Figure 4A, and Figure 5A are the same images.' |
| `PMC9780327` | Nature Communications, 2022 | `W5-1_Fudan_SHMC_Zhongshan` (Huixiong Xu*) | Engine 1 WHOLE_SELF (Inl=137 full-DPI at -89.90 deg, r=0.9730) | **REJECTED_BENIGN_SAME_FIELD_ROTATION_TYPO**: Native 350-DPI PDF raster audit (xref=132: 1798x1985) confirmed Fig. 3a 'MHS + US Merge' is accidentally rotated 90 deg CCW relative to its own DCFH-DA, DAPI, and BF channels of the exact same field of view (not cross-group reuse). Official MOESM4_ESM.xlsx (3.8 MB, 18 sheets) audited with 0 data-duplication hits. |
| `PMC8007762` | Frontiers in Cardiovascular Medicine, 2021 | `W5-5_Xiangya2_HMU_CMU` (Jinwei Tian*) | Engine 2 SUB_SELF_FIG (W5-5_015 / W5-5_024) | **REJECTED_BENIGN_ADJACENT_OVERLAP_INSETS**: Overlapping border strip between two immediately adjacent zoom boxes drawn side-by-side on the same arterial cross-section in Fig. 5A. |
| `PMC6787291` | Frontiers in Microbiology, 2019 | `W5-6_SMHC_SUSTech_Ruijin` (Jieming Qu*) | Engine 2 SUB_SELF_FIG (W5-6_009) | **REJECTED_BENIGN_EXPLICIT_MAGNIFIED_INSET**: Explicit arrow-linked magnified photograph of the same BAL (12 hrs) blood agar dish. |
| `PMC5342574` | Oncotarget, 2016 | `W5-1_Fudan_SHMC_Zhongshan` (Chao Zhao*) | Engine 1 WHOLE_SELF (W5-1_009) | **REJECTED_BENIGN_1D_COOMASSIE_LADDER**: 1D Coomassie whole-liver lysate SDS-PAGE bands show clear lane-to-lane band-height differences in Cyan/Red overlay. |
| `PMC5449988 & PMC5598550` | Nanomaterials 2017 & Int J Nanomedicine 2017 | `W5-2_SYSMH_MultiDept` (Jun Shen*) | Engine 2 SUB_SELF_FIG | **REJECTED_BENIGN_LONGITUDINAL_IN_VIVO_MRI**: Longitudinal 1W-8W in vivo rat brain T2-weighted MRI of the same live animal showing expected anatomical continuity. |
| `PMC7119081, PMC13408177, PMC11015237, PMC11086492, PMC12037843, PMC13796290, PMC11563685` | 2020-2026 | `Multiple hubs` (Various) | Engines 1 & 2 | **REJECTED_BENIGN_STANDARD_PATTERNS**: Single-channel vs Merge fluorescence panels, explicit zoomed insets, UMAP/spatial-transcriptomics coordinate layouts, and graphical abstract schematics. |
