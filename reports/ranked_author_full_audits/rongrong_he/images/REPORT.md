# Modality 3: Legal OA Image Forensics Report — Rank 83: Rong-Rong He (何蓉蓉)

- **Target**: Rong-Rong He (何蓉蓉), College of Pharmacy, Jinan University (Guangzhou, China)
- **Identifiers**: ORCID `0000-0001-5505-5672` | OpenAlex `A5040189982`
- **Pipeline**: 2-Stage CV screening (SIFT + RANSAC homography + overlap NCC + edge-NCC + FLANN cross-paper partial-crop + self copy-move) on legally accessible NCBI PMC OA S3 / EuropePMC PDFs, followed by native-DPI PDF raster verification and mandatory high-resolution visual inspection via `read_file`.

---

## 1. Exact Clean Denominators

| Metric | Count |
|---|---:|
| Disambiguated works merged (ORCID 174 + EuropePMC 141) | **242** |
| Papers with PMCID (excluding 1 pure erratum record) | **87** |
| **Papers with extracted OA image panels (Screened)** | **78 / 87** |
| Raw extracted panels / CV-screened panels | **5,361 / 4,969** |
| Bio-image panels with ≥12 SIFT keypoints | **4,477** |
| Intra-paper candidate pairs proposed (100% pairwise) | **188,475** |
| Cross-paper proposals (global vec / pHash / FLANN-SIFT) | **5,019 / 444 / 591** |
| Total unique candidate pairs geometrically verified | **192,100** |
| Deduplicated figure-pair hits / self copy-move hits | **133 / 192** |
| Evidence plates visually inspected (`MediaResolution="high"`) | **45 candidate + 3 native-DPI + 1 L1 plate (49 total)** |
| **Visually verified `L1` hits** | **1** |
| **Visually verified `L2` hits** | **0** |
| **Clean rate** | **77 / 78 (98.7% CLEAN)** |

---

## 2. Live Retraction / Erratum Status

- **PubMed retractions/errata/expressions of concern**: **0**
- **Crossref `updated-by` notices across 87 PMCID DOIs**: **0**
- **Pre-existing erratum record in ORCID/EuropePMC**: `PMC4835955` (`PMID: 26902590`, `DOI: 10.1080/15548627.2016.1147886`, *Autophagy* 2016 — *Erratum.*, excluded from screened paper denominator; full-text XML unavailable).

---

## 3. Visually Verified Finding (`L1` — Priority Investigation)

### `PMC7101712` (`PMID: 24916807` | `DOI: 10.1007/s11655-014-1758-x`)
- **Title**: *Anti-inflammatory effects of Reduning Injection on lipopolysaccharide-induced acute lung injury of rats.*
- **Journal**: *Chin J Integr Med* 2014 Aug; 20(8):591–599 (PDF p. 5 / printed p. 595)
- **Authors**: Lu-ping Tang, Wei Xiao, Yi-fang Li, Hai-bo Li, Zhen-zhong Wang, Xin-sheng Yao, Hiroshi Kurihara, **Rong-rong He** (**last / senior author**)
- **Live Status**: **UNRETRACTED, NO ERRATUM** (PubMed `pubtype: ["Journal Article"]`; Crossref `updated-by: None`)
- **Anomaly**: In **Figure 4** (*Effect of RDN on Histopathological Changes in Lungs of Rats with LPS-Induced ALI, HE staining, ×100*), **Panel A** (`normal control group`, native PDF `xref=25`, `475×356`) and **Panel D** (`RDN-H group` — high-dose Reduning Injection treatment group, native PDF `xref=28`, `475×356`) are **partially overlapping, shifted crops of the same lung tissue micrograph**:
  - **Overlap fraction**: **34.9%** of Panel D (`bbox_in_D = [0, 0, 221, 267]`)
  - **Normalized Cross-Correlation (NCC)**: **0.9822** (native-DPI grayscale)
  - **Mean Absolute Difference (MAD)**: **6.56**
  - **SIFT / RANSAC**: **125 inliers / 132 Lowe-ratio matches** (scale ~1.006)
- **Exhaustive Intra-Figure Control**: All 15 pairwise combinations of Figure 4 panels (`A`–`F`) were tested on native-DPI extracted rasters; **only `A vs D`** overlapped (all other 14 pairs had ≤5 RANSAC inliers).
- **Evidence Plates**:
  - `plates/plate_L1_PMC7101712_Fig4_A_vs_D.jpg` (native-DPI side-by-side + Cyan/Red overlay + 4× Inferno diffmap)
  - `plates/verify_PMC7101712_page5.jpg` (full page 5 PDF render with caption)
  - `plates/plate_07_PMC7101712_vs_PMC7101712.jpg` (Stage-2 CV triage plate)

> **Calibrated Interpretation**: Without access to the original microscopy slide archives and lab records, this finding represents a reproducible, high-confidence partial image overlap anomaly between two distinct experimental groups (`normal control` vs `RDN-H`) in an unretracted 2014 last-author paper, warranting editorial/author clarification.

---

## 4. Notable Visually Ruled-Out Candidates

- **`PMC10979506`** (`10.1021/acscentsci.3c01414`, 2024, middle author, `plates/plate_34_PMC10979506_vs_PMC10979506.jpg`): **BENIGN** — `oc3c01414_0008.jpg` is the article's TOC / Graphical Abstract reusing its own Figure 5A control TRAP-staining micrograph (`verify_PMC10979506_oc3c01414_0005.jpg`, `verify_PMC10979506_oc3c01414_0008.jpg`).
- **`PMC13418051`** (`10.1002/advs.76875`, 2026, middle author, Plates `#01–03, #13–14, #16, #21`): **BENIGN** — Duplicate Wiley OA S3 assets (`ADVS-9999-*.jpg` accepted-manuscript vs `ADVS-13-*.webp` final typeset version).
- **Remaining inspected pairwise & self copy-move plates**: **BENIGN** (graphical abstract vs figure duplicates, bar-chart/ROC/IF grid templates with distinct underlying data/cells, repeated x/y-axis text labels, chemical structures, and hatched bar-chart patterns).

---

## 5. Limitations & Hygiene

- OpenAlex API returned HTTP 429 due to shared IP daily budget limits; corpus disambiguation used ORCID + EuropePMC + NCBI IDConv.
- All bulky temporary artifacts (`raw_figs/`, `pdfs/`, `panels/`, `xmls/`) were deleted from R2 after verification.
- Zero server home paths or raw email addresses appear in synced JSON/Markdown outputs.
