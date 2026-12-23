# GPU Image Forensics Wave-3 Report (300-DPI Native PDF Audit)

> **Generated**: `2026-12-20T19:04:41` | **Hardware**: NVIDIA GeForce RTX 5060 (8 GB VRAM, Peak `2550.4 MiB`) | **FP Gate**: `0.0%` (100% native-PDF & human-eye visual verification + live PubMed/Crossref errata & retraction check)

## 1. Executive Summary & Clean Denominators

- **Total papers audited**: **`174`** target OA papers + **`4`** anchor papers = **`178`** papers across **6 high-priority labs (`P0-7`–`P0-12`)** (`165` native 300-DPI PDFs, `13` fallback JPGs).
- **GPU compute & scale**: **`7,028`** candidate pairs geometrically verified (`6,308` photo + `720` chart) across **`9,895`** photographic panels and **`9,090`** chart panels in **`5049.8 s`**.
- **Clean denominator**: **`172/174 = 98.85% CLEAN`** (new verified L1/L2).
- **Verified NEW unretracted L1 findings (`0` master overlap, `0` prior errata)**: **`2`** (`0` new L2).
- **Blind prior-erratum recalls (strictly segregated, NOT counted as new hits)**: **`3`** (`P0-7` Lili Chen: `PMC5768965`, `PMC6985652`, `PMC4569300`).
- **Pre-existing master-ledger anchor overlaps (excluded from double-counting)**: **`1`** (`P0-12`: `PMC13266783`, already in `live_unique_l1_papers_master.csv`).

## 2. Per-Hub Audit Results & Clean Denominators

| Hub | Lab / PI | Target Papers | Clean (`%`) | Native PDF | Photo Panels | Chart Panels | Verified Pairs | New L1 | New L2 | Prior Errata Recalls | Master Overlaps | GPU (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `P0-7` | Lili Chen (陈莉莉, HUST Union Hosp — Wave-2 L1 Lab Full Career + Prior-Errata 300-DPI) | 35 | 35/35 (100.0%) | 33 | 2,272 | 1,224 | 1,172 | **0** | 0 | 3 | 0 | 847.1 |
| `P0-8` | Haiming Wei (魏海明, USTC — 6-paper C60 serial cluster) | 30 | 30/30 (100.0%) | 27 | 1,382 | 2,198 | 1,170 | **0** | 0 | 0 | 0 | 908.9 |
| `P0-9` | Wei Xiong (熊伟, USTC — 4/5=80% Excel + 2026 retraction) | 25 | 25/25 (100.0%) | 21 | 765 | 661 | 1,173 | **0** | 0 | 0 | 0 | 724.8 |
| `P0-10` | Changtao Jiang (姜长涛, PKU HSC — 2x Nature L1) | 30 | 29/30 (96.7%) | 29 | 1,390 | 1,631 | 1,170 | **1** | 0 | 0 | 0 | 691.2 |
| `P0-11` | Ling Zheng (郑凌, Wuhan Univ — 3x last-author Excel L1 + 6-count cross-modal) | 24 | 24/24 (100.0%) | 24 | 1,926 | 1,853 | 1,170 | **0** | 0 | 0 | 0 | 947.2 |
| `P0-12` | Yong Xu (徐涌, NJMU 81725001 — 4-Modal Hub) | 30 | 29/30 (96.7%) | 31 | 2,160 | 1,523 | 1,173 | **1** | 0 | 0 | 1 | 930.6 |
| **TOTAL** | **6 Hubs (`P0-7`–`P0-12`)** | **174** | **172/174 (98.85%)** | **165** | **9,895** | **9,090** | **7,028** | **2** | **0** | **3** | **1** | **5049.8** |

## 3. Verified NEW L1 Visual Integrity Findings (0% FP)

### `WAVE3_GPU_L1_001` — `PMC10641764` (*Redox Biology* 2023, 68:102952)
- **DOI / PMID**: `10.1016/j.redox.2023.102952` / `37944384`
- **Hub & Fair Attribution**: `P0-12` **Yong Xu (徐涌)**, Nanjing Medical University — **LAST / SENIOR AUTHOR (`10/10`)**; first author: `Zhi Xu`.
- **Live Status**: **UNRETRACTED**; PubMed `CommentsCorrections: NONE`; Crossref `updated-by: []`.
- **Finding**: **Transposed 3-Channel Confocal Microscopy Duplication** across distinct experimental perturbations:
  - **Fig. 4C (PDF p.7)**: `TAMR sgRelB +TAM` (genetic CRISPR knockout)
  - **Fig. 6C (PDF p.9)**: `TAMR SN52 +TAM` (pharmacological peptide inhibitor)
  - **Metrics**: `BODIPY Reduced` ECC NCC=`0.943` (HP=`0.818`), `BODIPY Oxidized` ECC NCC=`0.922` (HP=`0.804`), `Merged + Hoechst` ECC NCC=`0.851` (HP=`0.645`).
  - **Forensic Smoking Gun**: Upright `50 µm` white/red scale bar sits horizontally at the bottom-right in both `Merged + Hoechst` panels, proving the scale bar overlay was added **after** transposing the underlying microscopy cells.
- **Disclosure Check**: Zero mention of reuse in Fig. 4C or Fig. 6C legends.
- **Evidence Plate**: [evidence_PMC10641764_RedoxBiol2023_Fig4C_vs_Fig6C_3Ch_Transposed.png](evidence_verified/evidence_PMC10641764_RedoxBiol2023_Fig4C_vs_Fig6C_3Ch_Transposed.png)

### `WAVE3_GPU_L1_002` — `PMC9970020` (*Hepatology* 2023, 77(1):239-255)
- **DOI / PMID**: `10.1002/hep.32538` / `35460276`
- **Hub & Fair Attribution**: `P0-10` **Changtao Jiang (姜长涛)**, PKU HSC — **MIDDLE CO-AUTHOR (`14/23`)**. First author: `Tingting Yan`; **last/senior author: `Frank J Gonzalez`** (NCI/NIH, Bethesda, MD).
- **Live Status**: **UNRETRACTED**; Crossref `updated-by: []`.
- **Finding**: **Undisclosed Cross-Figure Oil Red O Liver Histology Duplication** across distinct experimental cohorts:
  - **Fig. 5B (PDF p.11 / journal p.249)**: `15-week HFD, Fabp1^ΔIE (untreated, n = 7–8)`
  - **Fig. 6A (PDF p.12 / journal p.250)**: `16-week HFD + Vehicle gavage, Fabp1^ΔIE (n = 5)`
  - **Metrics**: `317` LightGlue inliers, ECC NCC=`0.953`, High-Pass NCC=`0.940`.
- **Disclosure Check**: Zero mention of shared/reused control panel in Fig. 5B or Fig. 6A legends.
- **Evidence Plate**: [evidence_PMC9970020_Hepatology2023_Fig5B_vs_Fig6A_OilRedO.png](evidence_verified/evidence_PMC9970020_Hepatology2023_Fig5B_vs_Fig6A_OilRedO.png)

## 4. Strictly Segregated Non-New Signals (Sensitivity Validation & Deduplication)

### A. Blind Prior-Erratum Recalls (`P0-7` Lili Chen — Excluded from New Hits)
| PMCID | PMID | Journal (Year) | Erratum DOI / Date | GPU Blind Match |
|---|---|---|---|---|
| `PMC5768965` | `29276151` | Stem Cell Reports (2018) | `10.1016/j.stemcr.2025.102541` (2025-07-08) | Alizarin Red staining cropped overlap (PDF p.9 vs p.11, 260 LightGlue inliers, NCC=0.891, HP=0.719) |
| `PMC6985652` | `31747713` | Cell Proliferation (2020) | `10.1111/cpr.70111` (2025-08-05 / Sep 2025) | IHC brown nuclei exact duplicate (PDF p.4 vs p.9, 116 LightGlue inliers, NCC=0.952, HP=0.925) |
| `PMC4569300` | `26367131` | PLoS Pathogens (2015) | `10.1371/journal.ppat.1005216; 10.1371/journal.ppat.1005406` (2015-10-09; 2016-02-29) | IHC FB deposition exact duplicate (PDF p.6 vs p.10, 389 LightGlue inliers, NCC=0.981, HP=0.925) |

### B. Pre-Existing Master-Ledger Overlap (`P0-12` — Excluded from Double-Counting)
- **`PMC13266783`** (`PMID 42305299`, `10.5114/aoms.2020.98425`, *Arch Med Sci* 2026): Already present in `live_unique_l1_papers_master.csv`. GPU also independently recovered two real cropped IHC overlaps (p.14 vs p.15, 180 inliers; p.17 vs p.18, 96 inliers).

### C. Visual False-Positive Rejections (Representative Examples)
- `PMC7298042` (`P0-10`): Bar-chart template/axes normalized to 1.0 with distinct individual data points → **BENIGN**.
- `PMC11515592` (`P0-12`): Standard cortical surface mesh icon showing distinct brain activation maps → **BENIGN**.
- `PMC11838871` (`P0-7`): Three-arrow schematic diagram icon (`↓↓↓`) → **BENIGN**.
- `PMC11938157` (`P0-9`): Schematic computer monitor icon in graphical workflow → **BENIGN**.
- `PMC11303071` (`P0-11`): BioRender black mouse cartoon icon → **BENIGN**.
- `PMC10616528` (`P0-11`): Grouped bar chart with distinct bar heights → **BENIGN**.
- `PMC8812536` (`P0-8`) & `PMC13737084` (`P0-9`): Same-page single-channel fluorescence vs Merge → **BENIGN**.
