# R1 Flagship Image Hunt Wave-6 Report
**Half-Patched Image Errata Goldmine + W5 Image-Hub Ring-1 Sweep**

- **Date**: 2026-12-20
- **Compute**: R1 (`<REMOTE_HOST>:<R1_PORT>`, `~/audit_r1_flagship_w6/`, strictly capped at **8 threads**)
- **Zero-Overlap Verification**: **`0` PMCID / `0` DOI / `0` PMID overlap** against **`9,888` prior PMCIDs** (W1–W5 + GPU runs + subpanel W4–W7 + C47 + local reports), **`1,211` master L1 DOIs**, **`1,108` master L1 PMIDs**, **`114,572` Retraction Watch DOIs**, and **`63,935` Retraction Watch PMIDs**.
- **Scan Volume**: **`139` fresh OA papers** (`120` Subpool A + `19` Subpool B), **`1,064` figures**, **`11,095` atomic tiles**, **`803,953` pairs checked** (`550,949` intra-paper + `253,004` cross-paper).
- **False-Positive Rate on Confirmed Findings**: **`0.0%`** (all candidates checked against live PubMed retraction status, full PMC XML erratum bodies, and full-res raw figure JPGs).

## Executive Summary

| Cohort | Audited | New `L1` | New `L2` | Clean (no new L1/L2) | Clean Rate | Segregated Prior-Erratum Recalls |
|---|---:|---:|---:|---:|---:|---:|
| **Subpool A (`half_patched_erratum_w6`)** | **120** | **2** | **0** | **118** | **98.33%** | **7** (`5.83%`) |
| **Subpool B (`w5_image_hubs_r1`)** | **19** | **0** | **0** | **19** | **100.00%** | **0** |
| **GRAND TOTAL (W6)** | **139** | **2** | **0** | **137** | **98.56%** | **7** (`5.04%`) |

> **Key Takeaway**: Across 120 Chinese OA papers with published errata in 8 flagship journals (2016–2025), our Wave-6 CV pipeline achieved **`9/120 = 7.50%` total true-positive image-duplication detection** (`7` exact prior-erratum recalls + **`2` brand-new UNPATCHED `L1` papers** missed by non-image errata). By contrast, W5's non-seed Ring-1 sweep yielded **`19/19 = 100.0%` clean** (`15` Shanghai Tongji Hosp `Dong Li / Zujun Sun`, `4` SYSU `Li-Jun Zhou`; `0` disjoint OA matches returned for `Ke Huang / Zhihua Chen`).

## Confirmed Brand-New Unpatched `L1` Findings (`0.0%` FP)

### 1. `PMC6323742` (`PMID: 30616627`, *JECCR* 2019) — **3× Unpatched Transwell Duplications**
- **DOI**: `10.1186/s13046-018-1003-0` | **Status**: UNRETRACTED
- **PI**: `Yuzhou Zhao*` (Affiliated Cancer Hospital of Zhengzhou University) & `Yingwei Xue*` (Harbin Medical University Cancer Hospital)
- **Erratum Missed**: `PMC6485172` (`PMID: 31027488`, Apr 2019) corrected **author order and affiliations only** — zero image errors disclosed or patched.
- **Verified Unpatched Panels**:
  - **`W6_036`**: Fig. 4b **MKN45 `TANs` vs `TANs+IgG`** — **`rot_62deg`**, **`224/225 inliers (99.6%)`**, `HP-NCC=0.909`, `OV-NCC=0.943`
  - **`W6_100`**: Fig. 4a **MKN74 `TANs` vs `TANs+IgG`** — **`orig` horizontal shift**, **`96/99 inliers (97.0%)`**, `HP-NCC=0.876`, `OV-NCC=0.953`
  - **`W6_009`**: Fig. 4b **MKN45 `TANs+IgG` vs Fig. 5d MKN45 `TANs+DMSO`** — **`rot_25deg`**, **`33/37 inliers (89.2%)`**, `HP-NCC=0.846`, `OV-NCC=0.917`
- **Evidence**: `evidence/W6_036_PMC6323742_JECCR2019_Fig4_TANs_vs_TANsIgG_Rot62deg.jpg`, `evidence/W6_100_PMC6323742_JECCR2019_Fig4_MKN45_vs_MKN74_Orig.jpg`, `evidence/W6_009_PMC6323742_JECCR2019_Fig4_vs_Fig5_Rot25deg.jpg`

### 2. `PMC6549185` (`PMID: 31165722`, *Cell Death & Disease* 2019) — **Pixel-Identical FACS Dot-Plot Duplication**
- **DOI**: `10.1038/s41419-019-1631-0` | **Status**: UNRETRACTED
- **PI**: `Bo Yu*` (Department of Neurosurgery, Shengjing Hospital of China Medical University)
- **Erratum Missed**: `PMC6704151` (`PMID: 31434870`, Aug 2019) added an omitted **NSFC grant number (`81571868`) only** — zero image errors disclosed or patched.
- **Verified Unpatched Panel**:
  - **`W6_084`**: Fig. 3C **`Control` vs `pre-NC+anti-NC`** — **`orig`**, **`228/229 inliers (99.6%)`**, `HP-NCC=0.854`, **`OV-NCC=0.990`**. All four quadrant statistics match identically (`Q1-UL 1.9%`, `Q1-UR 16.2%`, `Q1-LL 62.2%`, `Q1-LR 19.7%`).
- **Evidence**: `evidence/W6_084_PMC6549185_CDD2019_Fig3_FACS_C_vs_D.jpg`

## Segregated Prior-Erratum Recalls (`ground_truth_recalls`, NOT Counted as New Hits)
- **`PMC6385178`** (`W6_003`, *Cell Death & Disease* 2019): Fig. 2 vs Fig. 4d `anti_transpose` (`169 inliers`) — replaced by `PMC6851078` (Nov 2019).
- **`PMC6704702`** (`W6_004`, *Molecular Cancer* 2019): Fig. 3j vs Fig. 5k (`118 inliers`) — disclosed & replaced by `PMC7099789` (Mar 2020).
- **`PMC6815431`** (`W6_007`, *Molecular Cancer* 2019): Fig. 3 vs Fig. 7d (`131 inliers`) — replaced by `PMC7071760` (Mar 2020).
- **`PMC10369257`** (`W6_017`, *Advanced Science* 2023): Fig. 3 vs Fig. 7 (`49 inliers`) — Fig. 7 replaced by `PMC10754127` (Dec 2023).
- **`PMC6155292`** (`W6_092`, *Cell Death & Disease* 2018): Fig. 5j (`171 inliers`) — replaced by `PMC6504849` (May 2019).
- **`PMC5433060`** (`W6_086`, *JECCR* 2017): Fig. 3A/3D (`169 inliers`) — replaced by `PMC6720070` (2019) & `PMC8978414` (2022).
- **`PMC6280546`** (`W6_079/W6_080`, *JECCR* 2018): `MOESM3_ESM.jpg` Migration vs Invasion (`391 inliers`, `HP-NCC=0.962`) — archival unpatched ESM residue of the exact Fig. 6 duplication already disclosed & fixed in `PMC6972003` (Jan 2020).

## Rejected Benign Candidates (`0%` FP Gate)
- `PMC10638394` (`W6_032`): Fig. 3J vs Fig. 6P TOM20 mitochondria — clearly distinct cells in raw full-res JPG (matched on rotated text label).
- `PMC11773820` (`W6_093`): Fig. 6 SCENIC regulon t-SNE plots (`SP1` vs `SP1_extended`) — normal bioinformatics overlay.
- `PMC6385178` (`W6_087/W6_095`): Fig. 7 declared `10×` vs `40×` inset zoom.
- `W6_001/W6_002`: cross-paper GAPDH text-label matches (distinct WB bands).
- All `42` Bucket `E_nonaligned_fluor` hits: same-panel text overlays (`1 ng/ml CXCL12`), Merge-vs-Single-channel splits, or live-cell time-lapse frames.
