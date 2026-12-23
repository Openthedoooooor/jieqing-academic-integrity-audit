# GPU Image Forensics Wave-5 Report: Multi-Modal Co-Occurrence Test on Confirmed Excel/Primer Hubs

> **Hardware**: Local NVIDIA GeForce RTX 5060 (8 GB VRAM, Peak **`2550.4 MiB`**, strictly `<= 5.5 GiB`, `OMP_NUM_THREADS=1`)
> **Deduplication**: `0` overlap against `3,669` PMCIDs / `4,224` PMIDs / `5,597` DOIs from `GPU W1–W4`, `BH-GPU`, `M30`, and `r1_*_image_*`
> **FP Gate**: **`0.0%`** (100% full-page PDF visual verification + caption/disclosure audit + live Crossref/PubMed errata check)

## 1. Executive Summary — Multi-Modal Co-Occurrence Law **CONFIRMED**

- **Hub-level Co-Occurrence**: **`4 / 8 = 50.0%`** of previously confirmed Excel/primer hubs exhibit **verified, independent image/WB/microscopy duplication L1 hits**!
- **Scale**: **`101`** OA papers (**`99`** native 300-DPI S3 PDFs) | **`5,722`** photo panels + **`4,371`** chart panels = **`10,093` total panels** | **`6,263`** pairs geometrically verified.
- **Paper-level Yield**: **`5 / 101 = 4.95%`** verified L1 image duplications (**`96/101 = 95.05%` CLEAN**), roughly **3× higher** than Wave-4's general high-risk cohort (`3/173 = 1.73%`).
- **Key Scientific Finding**: Three of the five verified L1 hits (`PMC12494379`, `PMC6433914`, `PMC10664894`) are **LAST-AUTHOR papers** of the exact same PI previously caught on Source Data Excel fabrication!

## 2. Per-Hub Co-Occurrence Results

| Code | Hub / PI | Prior Excel/Primer L1 | Papers (PDF) | Photo Panels | Chart Panels | Pairs Verified | Verified Image L1 | Co-Occ Rate | Co-Occ? | VRAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| `W5-H1` | Pinglong Xu (徐平龙) — ZJU LSI | 4 (`C189/C195`) | 15 (14) | 1,231 | 492 | 840 | **0** | 0.00% | **NO** | 2476.1 |
| `W5-H2` | Bin Qi (祁斌) — Yunnan University | 3 (`M28/C200`) | 10 (10) | 774 | 415 | 840 | **1** | 10.00% | **YES** | 2260.2 |
| `W5-H3` | Cliff Y. Yang — SYSU ZSSOM | 2 (`C183/C194`) | 5 (5) | 105 | 222 | 540 | **0** | 0.00% | **NO** | 1604.5 |
| `W5-H4` | Zhuo-Wei Hu / Bing Cui (胡卓伟 / 崔冰) — CAMS IMM | 4 (`C131/C148/C163/BH-9`) | 16 (16) | 752 | 802 | 841 | **0** | 0.00% | **NO** | 2550.3 |
| `W5-H5` | Zhenwei Pan (潘振伟) — HMU | 1 (`C188/C196`) | 15 (15) | 940 | 966 | 840 | **1** | 6.67% | **YES** | 2045.9 |
| `W5-H6` | Jianqing Wu (吴剑卿) — JS1H / NJMU | 1 (`C187/C197`) | 14 (14) | 925 | 788 | 840 | **1** | 7.14% | **YES** | 2261.7 |
| `W5-H7` | Guangxun Meng (孟广勋) — CAS SIII/IPS | 1 (`C200`) | 14 (14) | 755 | 497 | 840 | **2** | 14.29% | **YES** | 2550.4 |
| `W5-H8` | Ye Zhang (张叶) — CAMS IBMS | 1 (`C163`) | 12 (11) | 240 | 189 | 682 | **0** | 0.00% | **NO** | 1935.9 |
| **TOTAL** | **8 Confirmed Excel/Primer Hubs** | — | **101 (99)** | **5,722** | **4,371** | **6,263** | **5** | **4.95%** | **4/8** | **2550.4** |

## 3. Verified L1 Image Duplications (0.0% FP Gate)

### `WAVE5_L1_001` — `PMC12494379` (*Elife* 2025) — `W5-H2 Bin Qi (祁斌)`
- **DOI / PMID**: `10.7554/elife.104028` / `41042602` | **Attribution**: **LAST AUTHOR (8/8)**
- **Prior Excel/Primer L1**: 3 (M28 PLOS Biol 2026; C200 PMC11021419; C200 PMC12462476)
- **Anomaly**: **Cross-Cohort Color-Tinted Brightfield Microscopy Duplication** (`ori=orig`, `ch=rgb`, `inliers=380`, `NCC=0.9724`, `HP=0.8099`)
  - **[A]**: Fig. 3G (p.8) WT on SS (n=77, neutral gray)
  - **[B]**: Fig. 6C (p.15) WT on SS (n=94, yellow-tinted)
- **Live Status**: UNRETRACTED (Crossref updated-by: []; zero reuse disclosure)
- **Summary**: Exact same C. elegans brightfield microscopy field reused across two distinct experimental cohorts (n=77 vs n=94; paired nsy-1(ag3) cohorts n=90 vs n=83) with yellow white-balance/tint shift applied in Fig. 6C; zero disclosure in PDF.
- **Proof Plate**: [proof_01_W5H2_BinQi_PMC12494379_eLife2025_Fig3G_vs_Fig6C_WT.jpg](proofs/proof_01_W5H2_BinQi_PMC12494379_eLife2025_Fig3G_vs_Fig6C_WT.jpg) (138.4 KB)

### `WAVE5_L1_002` — `PMC6115437` (*Cell Death Dis* 2018) — `W5-H5 Zhenwei Pan (潘振伟)`
- **DOI / PMID**: `10.1038/s41419-018-0860-y` / `30158642` | **Attribution**: **CO-CORRESPONDING / 13/14 (last: Yue Li 14/14)**
- **Prior Excel/Primer L1**: 1 (C188/C196 PMC13473089)
- **Anomaly**: **Cross-Species (Human vs Rabbit) Shifted-Crop IHC Duplication** (`ori=orig`, `ch=rgb`, `inliers=140`, `NCC=0.8715`, `HP=0.7956`)
  - **[A]**: Fig. 1d (p.3) HUMAN Atrial AF (ATG7 IHC, n=5)
  - **[B]**: Fig. 3a (p.5) RABBIT Atrial ATG7-OE (ATG7 IHC, n=5)
- **Live Status**: UNRETRACTED (Crossref updated-by: []; zero errata)
- **Summary**: Two overlapping shifted crops of the exact same cardiac ATG7 IHC microscopy slide presented as different species and conditions: Human AF patient atrium (Fig. 1d) vs Rabbit ATG7-overexpression atrium (Fig. 3a); also detected in companion shifted-crop match PHOTO_003 (129 inl, NCC=0.8661).
- **Proof Plate**: [proof_02_W5H5_ZhenweiPan_PMC6115437_CDD2018_Fig1d_HumanAF_vs_Fig3a_RabbitATG7.jpg](proofs/proof_02_W5H5_ZhenweiPan_PMC6115437_CDD2018_Fig1d_HumanAF_vs_Fig3a_RabbitATG7.jpg) (168.0 KB)

### `WAVE5_L1_003` — `PMC6433914` (*Cell Death Dis* 2019) — `W5-H6 Jianqing Wu (吴剑卿)`
- **DOI / PMID**: `10.1038/s41419-019-1519-z` / `30911072` | **Attribution**: **LAST AUTHOR (12/12)**
- **Prior Excel/Primer L1**: 1 (C187/C197)
- **Anomaly**: **Cross-Condition Shifted-Crop Crystal-Violet Transwell Duplication** (`ori=orig`, `ch=rgb`, `inliers=159`, `NCC=0.7298`, `HP=0.7692`)
  - **[A]**: Fig. 2C (p.5) A549 shNC (Transwell migration)
  - **[B]**: Fig. 6C (p.9) A549 d:shTAZ-pEX3-AREG (Transwell migration)
- **Live Status**: UNRETRACTED (Crossref updated-by: []; zero errata)
- **Summary**: Exact same A549 crystal-violet Transwell migration field shifted vertically/horizontally (~60% overlap, every cell & membrane pore matches pixel-for-pixel) with separate upright 200 um scale bars stamped at bottom-right in both panels.
- **Proof Plate**: [proof_03_W5H6_JianqingWu_PMC6433914_CDD2019_Fig2C_shNC_vs_Fig6C_shTAZ_Transwell.jpg](proofs/proof_03_W5H6_JianqingWu_PMC6433914_CDD2019_Fig2C_shNC_vs_Fig6C_shTAZ_Transwell.jpg) (184.9 KB)

### `WAVE5_L1_004` — `PMC10664894` (*PLoS Pathog* 2023) — `W5-H7 Guangxun Meng (孟广勋)`
- **DOI / PMID**: `10.1371/journal.ppat.1011789` / `37948454` | **Attribution**: **LAST AUTHOR (15/15)**
- **Prior Excel/Primer L1**: 1 (C200 PMC9901394)
- **Anomaly**: **Cross-Perturbation 4-Lane Western Blot Duplication (Uncorrected)** (`ori=orig`, `ch=rgb`, `inliers=248`, `NCC=0.9817`, `HP=0.8262`)
  - **[A]**: Fig. 2G (p.7) Spike WT/R685A, CB6-/+ (Lysates 250-100 kDa S/S1)
  - **[B]**: Fig. 3C (p.9) siCONTROL/siFURIN, CB6-/+ (Lysates 250-100 kDa S/S1)
- **Live Status**: UNCORRECTED_IMAGE (2025-08-04 Correction PMC12321135 fixed Funding statement ONLY)
- **Summary**: Exact same 4-lane Western blot (identical bands + faint degradation/background smears, 248 inliers, NCC=0.9817, HP=0.8262) reused between genetic Spike R685A mutant (Fig. 2G) and siFURIN knockdown (Fig. 3C). The 2025 Correction fixed only a missing NSFC Funding statement.
- **Proof Plate**: [proof_04_W5H7_GuangxunMeng_PMC10664894_PLoSPathog2023_Fig2G_vs_Fig3C_WB.jpg](proofs/proof_04_W5H7_GuangxunMeng_PMC10664894_PLoSPathog2023_Fig2G_vs_Fig3C_WB.jpg) (157.2 KB)

### `WAVE5_L1_005` — `PMC5694574` (*Oxid Med Cell Longev* 2017) — `W5-H7 Guangxun Meng (孟广勋)`
- **DOI / PMID**: `10.1155/2017/9692546` / `29230270` | **Attribution**: **CO-AUTHOR (8/9, last: Qing Su 9/9)**
- **Prior Excel/Primer L1**: 1 (C200 PMC9901394)
- **Anomaly**: **Cross-Genotype / Cross-Cohort TUNEL Immunofluorescence Reuse** (`ori=orig`, `ch=ch_G->ch_B`, `inliers=380`, `NCC=0.7984`, `HP=0.4519`)
  - **[A]**: Fig. 2(a) (p.5) NLRP3 KO + BSA (TUNEL, n=5)
  - **[B]**: Fig. 5(c) (p.7) AGEs + NAC (WT TUNEL, n=6)
- **Live Status**: UNRETRACTED (Crossref updated-by: []; zero errata)
- **Summary**: Exact same pancreatic islet DAPI/TUNEL microscopy field (380 LightGlue inliers across 100+ nuclei, NCC=0.7984, ch_G->ch_B) presented as NLRP3 KO + BSA (n=5 cohort, Fig. 2a) vs WT AGEs + NAC (n=6 cohort, Fig. 5c) with altered contrast and TUNEL spot intensity.
- **Proof Plate**: [proof_05_W5H7_GuangxunMeng_PMC5694574_OMCL2017_Fig2a_vs_Fig5c_TUNEL.jpg](proofs/proof_05_W5H7_GuangxunMeng_PMC5694574_OMCL2017_Fig2a_vs_Fig5c_TUNEL.jpg) (161.8 KB)

