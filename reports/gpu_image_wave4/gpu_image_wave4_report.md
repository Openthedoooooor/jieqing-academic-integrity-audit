# GPU Image Forensics Wave-4 Report (300-DPI Native PDF Audit)

> **Generated**: `2026-12-20T23:07:03` | **Hardware**: NVIDIA GeForce RTX 5060 (8 GB VRAM, Peak `2551.3 MiB`) | **FP Gate**: `0.0%` (100% native-PDF & human-eye visual verification + live PubMed/Crossref errata & retraction check)

## 1. Executive Summary & Clean Denominators

- **Total papers audited**: **`173`** target OA papers (`173` native S3 PDFs) across **6 high-risk hubs (`P0-13`–`P0-18`)**, prioritizing 2015–2024 histology/confocal/WB/transwell/flow/tumor-photo rich PDFs.
- **Strict zero-overlap deduplication**: `0` PMCID / `0` PMID / `0` DOI overlap against `3,181` PMCIDs, `4,891` PMIDs, and `5,073` DOIs from `live_unique_l1_papers_master.csv`, `gpu_image_wave1..3`, and `r1_*_image_*`.
- **GPU compute & scale**: **`7,075`** candidate pairs geometrically verified (`6,355` photo + `720` chart) across **`8,719`** photo panels and **`6,916`** chart panels in **`4111.5 s`**.
- **Clean denominator**: **`170/173 = 98.27% CLEAN`**.
- **Verified L1 findings (0% FP)**: **`3`** papers (`5` distinct duplicated microscopy panel pairs; `0` new L2; `1` bonus ICLAC v14 `L2` context noted inside `PMC6756895`).
- **`P0-14` Affiliation Tagging (`Zhimin Lu / Daqian Xu`)**: `ZJU_FAHZU`: `17`, `US_MD_ANDERSON`: `11`, `MIXED_ZJU_AND_MDACC`: `1`, `OTHER`: `1`.

## 2. Per-Hub Audit Results & Clean Denominators

| Hub | Lab / PI | Target Papers | Clean (`%`) | Photo Panels | Chart Panels | Verified Pairs | Verified L1 | Verified L2 | GPU (s) | Peak VRAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `P0-13` | Liang Jin (金亮) / Haiping Hao (郝海平) / Lijuan Cao (曹丽娟) — CPU | 30 | 28/30 (93.3%) | 2,052 | 1,904 | 1,173 | **2** | 0 | 513.6 | 2550.4 |
| `P0-14` | Zhimin Lu (吕志民) / Daqian Xu (许大千) — ZJU FAHZU [vs MD Anderson tagged] | 30 | 30/30 (100.0%) | 1,805 | 1,043 | 1,170 | **0** | 0 | 703.3 | 2189.2 |
| `P0-15` | Pengfei Tu (屠鹏飞) / Kewu Zeng (曾克武) — PKU School of Pharm Sci | 30 | 29/30 (96.7%) | 1,223 | 855 | 1,209 | **1** | 0 | 803.2 | 2550.4 |
| `P0-16` | Yuxia Zhang (张玉霞) / Deyin Guo (郭德银) / Du Feng (冯杜) — GZLab / SKLRD / SYSU | 30 | 30/30 (100.0%) | 964 | 1,176 | 1,183 | **0** | 0 | 455.2 | 2551.3 |
| `P0-17` | Jinfang Zhang (张金方) / Youjun Li (李友军) / Guoliang Qing (卿国良) — WHU MRI | 23 | 23/23 (100.0%) | 1,023 | 1,138 | 1,170 | **0** | 0 | 871.5 | 2188.0 |
| `P0-18` | Gang Liu (刘刚) — XMU (2015-2024 pre-Proofig + historical OA) | 30 | 30/30 (100.0%) | 1,652 | 800 | 1,170 | **0** | 0 | 764.7 | 2549.5 |
| **TOTAL** | **6 Hubs (`P0-13`–`P0-18`)** | **173** | **170/173 (98.27%)** | **8,719** | **6,916** | **7,075** | **3** | **0** | **4111.5** | **2551.3** |

## 3. Verified L1 Findings (0% FP Visual Gate)

### `WAVE4_GPU_L1_001` — `PMC6385178` (*Cell Death & Disease* 2019, 10:176) — `HALF_PATCHED_ERRATUM`
- **DOI / PMID**: `10.1038/s41419-019-1437-0` / `30792382`
- **Hub & Fair Attribution**: `P0-13` **Liang Jin (金亮)**, China Pharmaceutical University — **LAST / CO-CORRESPONDING AUTHOR (`13/13`)** (`ljstemcell@cpu.edu.cn`; co-corr: `Yi Pan`; co-first: `You Wu, Wanyue Shi, Tingting Tang`).
- **Live Status**: **UNRETRACTED**. 2019 Correction (`Cell Death Dis. 2019 Nov 12;10(11):856`, `PMC6851078`, `PMID 31719521`, `DOI 10.1038/s41419-019-2096-x`) fixed **`Fig. 4d` ONLY** and **reprinted `Fig. 4b` with the transposed duplicate STILL UNCORRECTED**.
- **Finding**: **Transposed Crystal-Violet Transwell Duplication** (`ori=transpose`, `174` LightGlue inliers, NCC=`0.9208`, HP=`0.8592`):
  - **Fig. 2b (PDF p.6)**: `MCF-7 Spheroid, control inhibitor, migration`
  - **Fig. 4b (PDF p.9 & Correction PMC6851078 p.2)**: `MCF-7, SUV420H2 siRNA, invasion`
  - **Forensic Smoking Gun**: Upright `100 µm` scale bars sit horizontally at bottom-right in both panels, proving scale bars were placed **after** transposing the underlying microscopy image.
- **Evidence**: [evidence_PMC6385178_CDD2019_Fig2b_vs_Fig4b_Transposed_HalfPatched.png](evidence_verified/evidence_PMC6385178_CDD2019_Fig2b_vs_Fig4b_Transposed_HalfPatched.png)

### `WAVE4_GPU_L1_002` — `PMC6542786` (*Acta Pharmaceutica Sinica B* 2019) — `NEW_UNCORRECTED`
- **DOI / PMID**: `10.1016/j.apsb.2018.11.004` / `31193776`
- **Hub & Fair Attribution**: `P0-13` **Haiping Hao (郝海平)**, China Pharmaceutical University — **LAST / SENIOR AUTHOR (`10/10`)** (first author: `Jiyu Zhou`).
- **Live Status**: **UNRETRACTED**; PubMed `CommentsCorrections: []`; Crossref `updated-by: []`.
- **Finding**: **Undisclosed Cross-Figure TUNEL Liver Histology Duplication** (`447` LightGlue inliers, NCC=`0.8460`, HP=`0.8131`) across distinct `CCl4` animal cohorts (Caspase-9 in `CCl4` group: `~330` in Fig. 3B vs `~500` in Fig. 5H):
  - **Fig. 3A (PDF p.6 / p.531)**: `Ctrl` (TUNEL staining)
  - **Fig. 5F (PDF p.8 / p.533)**: `Ctrl` (TUNEL staining)
- **Disclosure Check**: Zero mention of reused/shared control image in either Fig. 3 or Fig. 5 legend.
- **Evidence**: [evidence_PMC6542786_APSB2019_Fig3A_vs_Fig5F_Ctrl_TUNEL.png](evidence_verified/evidence_PMC6542786_APSB2019_Fig3A_vs_Fig5F_Ctrl_TUNEL.png)

### `WAVE4_GPU_L1_003` — `PMC6756895` (*Aging (Albany NY)* 2019) — `NEW_UNCORRECTED`
- **DOI / PMID**: `10.18632/aging.102240` / `31503007`
- **Hub & Fair Attribution**: `P0-15` **Kewu Zeng (`6/10`)** & **Peng-Fei Tu (`8/10`)** are **MIDDLE CO-AUTHORS** (listed under BUCM Modern Research Center for TCM). First author: `Lijun Zhao`; **last/senior author: `Limin Han`** (PKU Research Center on Aging).
- **Live Status**: **UNRETRACTED**; PubMed `CommentsCorrections: []`; Crossref `updated-by: []`.
- **Finding**: **TRIPLE Cross-Cell-Line & Cross-Perturbation Transwell Duplication**:
  1. Main **Fig. 4I (`HepG2 PLKO.1`, ~830 cells)** == Supp **p.22 `M` (`SMMC-7721 PLKO.1`, ~980 cells)** (`345` inliers, NCC=`0.9250`, HP=`0.9127`).
  2. Supp **p.20 `G` (`HepG2 NC`, ~450 cells)** == Supp **p.24 `G` (`SMMC-7721 NC`, ~280 cells)** (`409` inliers, NCC=`0.8993`, HP=`0.8505`).
  3. Supp **p.21 `H` (`SMMC-7721 sh-miR-22`)** == Supp **p.24 `G` (`SMMC-7721 miR-22+sirt1`, cropped/shifted)** (`336` inliers, NCC=`0.8210`, HP=`0.7885`).
- **Bonus ICLAC v14 `L2` Context**: Active wet-lab use of `SMMC-7721` (Table-1 HeLa-contaminated hepatoma cell line).
- **Evidence Plates**: [Pair 1](evidence_verified/evidence_PMC6756895_Aging2019_Fig4I_HepG2_vs_SuppM_SMMC7721.png) | [Pair 2](evidence_verified/evidence_PMC6756895_Aging2019_p20G_HepG2_vs_p24G_SMMC7721.png) | [Pair 3](evidence_verified/evidence_PMC6756895_Aging2019_p21H_shmiR22_vs_p24G_miR22sirt1.png)

## 4. Notable 0% FP Visual Rejections (Representative)
- `PMC8682994` (*Sci Adv* 2021) vs `PMC9163678` (*Front Chem* 2022) (`P0-18` Gang Liu): Exact MRI reuse `Hjv-/- 0h/8h`, **explicitly cited & attributed** in `PMC9163678` Fig. 1 legend as `"(Lin et al., 2021). Science Advances."` → **BENIGN**.
- `PMC6281029` (`P0-16`): Same-patient clinical rash photo repeated from graphical abstract to Fig. 1A → **BENIGN**.
- `PMC5646326` (`P0-16`): Same-page confocal single-channel (`GFP`) vs `Merge` → **BENIGN**.
- `PMC9005924` (`P0-17`), `PMC9294135` (`P0-18`), `PMC7375239` (`P0-18`): Cartoon/graphical abstract schematics → **BENIGN**.
- `PMC8855812` (`P0-17`): Z-score heatmaps with clearly distinct color patterns → **BENIGN**.
- `PMC9088184` (`P0-14`): Generic 2-band WB rows misaligned under `rot180` → **BENIGN**.
- `PMC5775568` (`P0-14`), `PMC6385178` (`CHART_028`), `PMC8469674` (`P0-15`): Text labels (`AG-NC`, axis labels, `OCH`) & `APSB`/MDPI journal logos → **BENIGN**.
