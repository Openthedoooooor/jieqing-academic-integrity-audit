# Modality 3: Legal OA Image Forensics — Rank 63: Shengxi Wu (武胜昔)

- **Institution**: Air Force Medical University (Fourth Military Medical University)
- **ORCID**: `0000-0002-3210-9567` | **OpenAlex**: `A5100770373`
- **Pipeline**: 2-Stage CV (D4-invariant RootSIFT + RANSAC + Bio-HP-NCC + cross-paper MiniBatchKMeans BoW TF-IDF) + Mandatory High-Res Visual `read_file` Gate

## Exact Clean Denominators

| Metric | Count |
|---|---:|
| Disambiguated papers (ORCID + EuropePMC) | **249** |
| Legal OA papers with PMCID | **132** |
| Available in `pmc-oa-opendata` S3 & screened | **99** |
| Not in PMC OA S3 (unscreened) | 33 |
| Figure images screened (incl. 1 PDF-only extracted) | **804** |
| Usable atomic sub-panels extracted | **5,556** |
| Intra-paper pairs checked | **244,313** |
| Cross-paper BoW candidates verified | **16,762** |
| Evidence plates rendered & visually inspected (`high`) | **22** |
| Prior published errata/corrigenda segregated | 3 |
| **Clean papers (among 99 screened)** | **96 / 99 (96.97%)** |
| **Papers with visually verified anomalies** | **3 papers (2 distinct anomaly pairs)** |

*(Note: 100% of verified hits occurred on papers where Shengxi Wu is **last and corresponding author**. All 3 papers are live, unretracted, and have zero PubMed-linked errata as verified via PubMed `esummary`/`esearch`.)*

---

## Visually Verified Anomalies (Priority Investigation)

### 1. `SW-IMG-01` — Intra-Paper Panel Duplication (`PMC13801280`)
- **Paper**: *Viral-fMOST Reveals Region-Specific and Lateralized Remodeling of Whole-Brain GABAergic Neurons in Shank3 KO Mice* (*Brain Sciences*, 2026; PMID `43088310`; DOI `10.3390/brainsci16111194`)
- **Author Role**: Shengxi Wu **11/11 (Last & Corresponding)**
- **Live Status**: Unretracted, no erratum
- **Finding**: In **Figure 2B**, the 3D confocal z-stack (`60 µm`) labeled **`WT`** and the adjacent 3D confocal z-stack labeled **`Shank3 KO`** are **100% pixel-identical** across all somata, dendritic branches, and background puncta (4× Inferno diffmap shows only faint compression noise).
- **CV Metrics**: `inliers = 128`, `HP-NCC = 0.974`, `Raw-NCC = 0.996`, `overlap = 0.69`, `angle = 0.0°`, `scale = 1.00`, `flipped = False`
- **Controls Checked**: Adjacent **Figure 2A** whole-brain sagittal images (`WT` vs `Shank3 KO`) are legitimately distinct brains. `extra_01` (`g004` vs `g005`) is a shared coronal reference plane displaying different ROI boxes (`PIR` vs `RSP`) — benign.
- **Evidence Plates**:
  - [plate_15_intra_same_figure_PMC13801280_vs_PMC13801280.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/shengxi_wu/images/plates/plate_15_intra_same_figure_PMC13801280_vs_PMC13801280.jpg)
  - [extra_03_PMC13801280_Fig2_full.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/shengxi_wu/images/plates/extra_03_PMC13801280_Fig2_full.jpg)

### 2. `SW-IMG-02` — Cross-Paper Three-Chamber Trajectory Reuse (`PMC6379301` vs `PMC6843030`)
- **Paper A**: *Brain mGluR5 in Shank3B−/− Mice Studied With in vivo [18F]FPEB PET Imaging and ex vivo Immunoblotting* (*Frontiers in Psychiatry*, 2019; PMID `30809159`; DOI `10.3389/fpsyt.2019.00038`) — Shengxi Wu **13/13 (Last & Corresponding)** — **Figure 1C (`KO`: `Empty / Milddle Chamber / Stranger`)**
- **Paper B**: *Decrease of GSK-3β Activity in the Anterior Cingulate Cortex of Shank3b−/− Mice Contributes to Synaptic and Social Deficiency* (*Frontiers in Cellular Neuroscience*, 2019; PMID `31749684`; DOI `10.3389/fncel.2019.00447`) — Shengxi Wu **11/11 (Last & Corresponding)** — **Figure 5A (`Shank3b−/− Con`: `Non-social / Social`, 3 weeks post-viral injection from 4-week-old mice)**
- **Live Status**: Both unretracted, no erratum
- **Finding**: Every loop, crossing, and path segment of the three-chamber mouse tracking trajectory in Paper A **Figure 1C (`KO`)** is identically reused in Paper B **Figure 5A (`Shank3b−/− Con`)** representing a different experimental paradigm/cohort. The `"Milddle Chamber"` text label from Paper A was removed in Paper B while preserving the identical underlying trajectory map.
- **CV Metrics**: `inliers = 15`, `HP-NCC = 0.745`, `Raw-NCC = 0.768`, `overlap = 0.76`, `angle = 0.1°`, `scale = 1.30`, `flipped = False`
- **Evidence Plates**:
  - [plate_04_cross_paper_PMC6379301_vs_PMC6843030.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/shengxi_wu/images/plates/plate_04_cross_paper_PMC6379301_vs_PMC6843030.jpg)
  - [extra_04_PMC6379301_g001_vs_PMC6843030_g005_full.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/shengxi_wu/images/plates/extra_04_PMC6379301_g001_vs_PMC6843030_g005_full.jpg)

---

## Rejected Benign Candidates (Visual Gate)
- **Plates 01–03, 05–06, `extra_02`**: Generic bar-chart axes/rectangles/y-axis text labels (`Relative mRNA...`, etc.)
- **Plates 07–12**: Shared experimental timeline cartoon schematics (underlying brain slice photos are distinct)
- **Plate 13**: Distinct bar charts (`Arg1` vs `IL-4`)
- **Plate 14 (`PMC9389418` Fig. 8D vs 8F)**: Same-brain RSP analysis views
- **Plates 16, 18**: Single-channel fluorescence vs Merge of the same field
- **Plate 17 (`PMC13538097` Fig. 6)**: Shared hub gene (`TMEM107`) plotted across two distinct cohorts (PV vs AD)
- **`extra_01` (`PMC13801280` Fig. 4A vs 5A)**: Shared coronal brain reference plane showing distinct ROI boxes (`PIR` vs `RSP`)
