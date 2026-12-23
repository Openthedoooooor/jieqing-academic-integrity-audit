# GPU Image Forensics Wave-6 Report: Multi-Modal Co-Occurrence Expansion (8 New Hubs)

> **Hardware**: Local NVIDIA GeForce RTX 5060 (8 GB VRAM, Peak **`2551.3 MiB`**, strictly `<= 5.5 GiB`, `OMP_NUM_THREADS=1`)
> **Deduplication**: `0` overlap against `3,773` PMCIDs / `4,325` PMIDs / `5,706` DOIs from `GPU W1–W5`, `BH-GPU`, `M30`, and `r1_*_image_*`
> **FP Gate**: **`0.0%`** (100% full-page PDF visual verification + caption/disclosure audit + live Crossref/PubMed errata check)

## 1. Executive Summary — Multi-Modal Co-Occurrence Law **REPLICATED**

- **Wave-6 Hub-level Co-Occurrence**: **`3 / 8 = 37.5%`** (`W6-H5` Lian-Wen Qi, `W6-H6` Jinghao Sheng, `W6-H8` Yi Zhang).
- **Pooled `GPU-W5 + GPU-W6` Replication**: **`7 / 16 = 43.75%`** hub-level co-occurrence | **`8 / 218 = 3.67%`** paper-level verified L1 rate!
- **Wave-6 Scale**: **`117`** OA papers (**`116`** native 300-DPI S3 PDFs) | **`7,423`** photo panels + **`4,603`** chart panels = **`12,026` total panels** | **`6,698`** pairs geometrically verified.
- **Wave-6 Paper-level Yield**: **`3 / 117 = 2.56%`** verified L1 image duplications (**`114/117 = 97.44%` CLEAN**).

## 2. Per-Hub Co-Occurrence Results

| Code | Hub / PI | Prior Excel/Primer L1 | Papers (PDF) | Photo Panels | Chart Panels | Pairs Verified | Verified Image L1 | Co-Occ Rate | Co-Occ? | VRAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| `W6-H1` | Xiaolong Liang (梁晓龙) — PKU Third Hospital | 1 (`C210/C217`) | 15 (15) | 1,245 | 621 | 840 | **0** | 0.00% | **NO** | 2550.3 |
| `W6-H2` | Yanjie Lu / Baofeng Yang (吕延杰 / 杨宝峰) — HMU Pharmacology | 1 (`C220`) | 15 (15) | 980 | 711 | 840 | **0** | 0.00% | **NO** | 2272.5 |
| `W6-H3` | Fan Xia (夏帆) — CUG Wuhan / HUST | 1 (`C222`) | 15 (14) | 831 | 374 | 840 | **0** | 0.00% | **NO** | 2551.3 |
| `W6-H4` | Youjun Yang (杨有军) — ECUST | 1 (`C225`) | 12 (12) | 420 | 263 | 841 | **0** | 0.00% | **NO** | 2551.3 |
| `W6-H5` | Lian-Wen Qi (齐炼文) — China Pharmaceutical Univ | 1 (`C185/C211`) | 15 (15) | 815 | 691 | 840 | **1** | 6.67% | **YES** | 2549.8 |
| `W6-H6` | Jinghao Sheng (盛景浩) — ZJU SRRSH | 1 (`C208`) | 15 (15) | 1,075 | 764 | 840 | **1** | 6.67% | **YES** | 2403.7 |
| `W6-H7` | Xiaojun Han (韩晓军) — Harbin Institute of Technology | 1 (`C206`) | 15 (15) | 893 | 336 | 817 | **0** | 0.00% | **NO** | 2550.4 |
| `W6-H8` | Yi Zhang (张毅) — Zhengzhou Univ First Affiliated Hospital | 1 (`BH-5`) | 15 (15) | 1,164 | 843 | 840 | **1** | 6.67% | **YES** | 2333.1 |
| **TOTAL** | **8 New Confirmed Excel/Primer Hubs** | — | **117 (116)** | **7,423** | **4,603** | **6,698** | **3** | **2.56%** | **3/8** | **2551.3** |

## 3. Visually Verified L1 Image Duplications (0.0% FP Gate)

### `WAVE6_L1_001` — `PMC8566582` (*Cell Death Dis* 2021) — `W6-H8 Yi Zhang (张毅)`
- **DOI / PMID**: `10.1038/s41419-021-04315-1` / `34732693` | **Attribution**: **CO-AUTHOR (2/6: Peng Z, Zhang Y, Shi D, Jia Y, Shi H, Liu H)**
- **Prior Excel/Primer L1**: 1 (BH-5 Nat Cancer 2026 P<1e-52 Excel L1)
- **Anomaly**: **90-Degree Rotated Crystal-Violet Colony-Formation Duplication** (`ori=rot90`, `ch=rgb`, `inliers=294`, `NCC=0.8498`, `HP=0.8653`)
  - **[A]**: Fig. 2E (p.4) shNC (top-left colony well, ~115 colonies)
  - **[B]**: Fig. 2E (p.4) Vector (bottom-left colony well, ~140 colonies)
- **Live Status**: UNRETRACTED (Crossref updated-by: []; PubMed refs: []; zero errata)
- **Summary**: Exact same 6-well crystal-violet colony-formation plate rotated 90 degrees and reused as two distinct negative-control transfections (shNC lentivirus vs Vector plasmid), separately quantified at different colony counts (~115 vs ~140) in the adjacent bar chart.
- **Proof Plate**: [proof_01_W6H8_YiZhang_PMC8566582_CDD2021_Fig2E_shNC_vs_Vector_rot90.jpg](proofs/proof_01_W6H8_YiZhang_PMC8566582_CDD2021_Fig2E_shNC_vs_Vector_rot90.jpg) (140.3 KB)

### `WAVE6_L1_002` — `PMC9233706` (*Commun Biol* 2022) — `W6-H6 Jinghao Sheng (盛景浩)`
- **DOI / PMID**: `10.1038/s42003-022-03597-1` / `35752711` | **Attribution**: **SECOND AUTHOR (2/5: Vanli N, Sheng J, Li S, Xu Z, Hu GF)**
- **Prior Excel/Primer L1**: 1 (C208 Nat Commun 2026 31-pair zero-variance shifts)
- **Anomaly**: **Cross-Experiment Immunofluorescence (DAPI/TUNEL/MERGE) Duplication** (`ori=orig`, `ch=rgb`, `inliers=450`, `NCC=0.9271`, `HP=0.9109`)
  - **[A]**: Fig. 7e (p.10) RNASE4 mAb 10 mg/kg — Day 64 tumor-establishment study (n=6, ~28% TUNEL+)
  - **[B]**: Fig. 8d (p.11) RNASE4 mAb 10 mg/kg — Day 39 established-tumor study (n=6, ~30% TUNEL+)
- **Live Status**: UNRETRACTED (Crossref updated-by: []; PubMed refs: []; zero reuse disclosure)
- **Summary**: Exact same DAPI/TUNEL/MERGE microscopy field (450 LightGlue inliers, NCC=0.9271, HP=0.9109) reused across two completely independent in vivo xenograft experiments (treatment started Day 1 / sacrificed Day 64 vs treatment started Day 21 / sacrificed Day 39) with distinct bar-chart quantifications (~28% vs ~30%) and zero caption disclosure.
- **Proof Plate**: [proof_02_W6H6_JinghaoSheng_PMC9233706_CommBiol2022_Fig7e_vs_Fig8d_TUNEL.jpg](proofs/proof_02_W6H6_JinghaoSheng_PMC9233706_CommBiol2022_Fig7e_vs_Fig8d_TUNEL.jpg) (175.0 KB)

### `WAVE6_L1_003` — `PMC5986788` (*Cell Death Dis* 2018) — `W6-H5 Lian-Wen Qi (齐炼文)`
- **DOI / PMID**: `10.1038/s41419-018-0708-5` / `29867110` | **Attribution**: **LAST AUTHOR (10/10: Lu YT, ..., Qi LW)**
- **Prior Excel/Primer L1**: 1 (C185 Nat Commun 2026 keyboard mash + C211 L2)
- **Anomaly**: **Undisclosed Cross-Figure Confocal Image Reuse (Same Treatment Label)** (`ori=orig`, `ch=rgb`, `inliers=107`, `NCC=0.9326`, `HP=0.9228`)
  - **[A]**: Fig. 2g (p.6) Sodium succinate 200 uM (MitoTracker + Inset, NRVMs)
  - **[B]**: Fig. 4c (p.8) Sodium succinate 200 uM (MitoTracker + Inset, NRVMs)
- **Live Status**: UNRETRACTED (Crossref updated-by: []; PubMed refs: []; zero reuse disclosure)
- **Summary**: Undisclosed reuse of the exact same MitoTracker confocal field and tilted green ROI Inset between Fig. 2g and Fig. 4c (same biological label: Sodium succinate 200 uM alone in NRVMs; note fairness distinction vs cross-condition fabrication). Zero disclosure in either caption.
- **Proof Plate**: [proof_03_W6H5_LianWenQi_PMC5986788_CDD2018_Fig2g_vs_Fig4c_MitoTracker.jpg](proofs/proof_03_W6H5_LianWenQi_PMC5986788_CDD2018_Fig2g_vs_Fig4c_MitoTracker.jpg) (148.0 KB)
