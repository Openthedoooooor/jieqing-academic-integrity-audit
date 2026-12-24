# Modality 3: Legal OA Image Forensics — Rank 127: Wei Kong (孔炜, PKU HSC)

- **ORCID**: `0000-0001-6720-6810` | **OpenAlex**: `A5032109161`
- **Affiliation**: Department of Physiology and Pathophysiology, School of Basic Medical Sciences, Peking University Health Science Center (PKU HSC)
- **Seed papers**: `10.1038/s41586-025-08792-8` (*Nature* 2025) & `10.1038/s44161-023-00364-1` (*Nature Cardiovascular Research* 2023)
- **Compute placement**: All AWS S3 `pmc-oa-opendata` harvests, 2-stage RootSIFT/RANSAC/Bio-HP-NCC/dHash CV (`OMP_NUM_THREADS=4`), and diffmap plate rendering ran on remote server **R2**; all 22 comparison plates + 4 full native-resolution figures were visually verified locally via `read_file(MediaResolution="high")`.

## 1. Homonym Firewall & Clean Denominators

An extreme homonym firewall anchored on ORCID `0000-0001-6720-6810`, exact author name (`Wei Kong` / `Kong Wei`), and PKU HSC cardiovascular affiliation/co-author context purged **53 / 122** evaluated PubMed XML records:
- `unrelated_domain_homonym`: **32**
- `no_pku_affiliation_for_wei_kong`: **12**
- `jilin_vaccine_virology_homonym` (Jilin Univ `孔维` AIDS vaccine / HIV cluster): **4**
- `pku_non_cardio_unanchored`: **4**
- `no_exact_wei_kong_author`: **1**

**Verified non-notice corpus**: **68 papers** (`pre-2022`: 37, `2022–2026`: 31; `last_or_corr`: 39, `co_senior_last2`: 8, `middle`: 21).
- Neither seed paper (`10.1038/s41586-025-08792-8`, `10.1038/s44161-023-00364-1`) is in PMC Open Access. Note that `10.1038/s44161-023-00364-1` has a live PubMed Author Correction notice (`10.1038/s44161-025-00720-3`, PMID `40890368`, 2025).
- **Legal OA PMCID targeted**: **39** (`4` unavailable on S3; **`35` screened with harvested native-resolution figures**).

| Era | `last_or_corr` | `middle_or_first` | Total Screened |
|---|---:|---:|---:|
| `pre-2022` | 6 | 16 | 22 |
| `2022–2026` | 5 | 8 | 13 |
| **Total** | **11** | **24** | **35** |

## 2. Two-Stage CV Screening Metrics

- Native-resolution S3 figures harvested: **295** (`1,186` extracted subpanels; `1,148` feature-extracted, `38` skipped low-texture)
- Exhaustive intra-paper pairs checked: **30,264**
- Cross-paper pairs Stage-1 screened: **658,378** (`816` Stage-2 checked; **0 cross-paper CV candidates**)
- Total CV candidates: **224** (`77` true cross-figure, `147` intra-figure, `2` rotated/flipped)
- Plates visually inspected locally: **22 comparison plates** + **4 full native-resolution figures**
- Visual gate rejection of benign hits: **20 / 22 plates** (channel-vs-merge confocal rows, bar/scatter/network axis templates, graphical abstract thumbnail)

## 3. Confirmed Findings (Fair Attribution)

> **Key takeaway**: **0 findings** (`0` L1, `0` L2, `0` L3) were detected in Wei Kong's **11 `last_or_corr` OA PMCID papers**. Both confirmed items below occur in **collaborative middle-author papers** led by other groups.

### `WK-IMG-01` — **`L1`**: Verbatim Cross-Figure Chart Duplication & Mislabeled Panel Header (`PMC10008839`, middle author)
- **Paper**: `10.1038/s41392-023-01313-x` (*Signal Transduction and Targeted Therapy*, 2023; middle author: Wei Kong)
- **CV metrics**: `inliers=48`, `hp_ncc=0.900`, `raw_ncc=0.929`, `overlap=0.87`
- **Live notice status**: No retraction, EOC, or correction on Crossref/PubMed.
- **Evidence**:
  - `Fig. 7b` (`Plasma BUN (mg/dL)`, 5th group labeled `2K1C+HHcy+Fer-1`) reproduces the exact same data-point constellations, bar heights, and error bars as `Fig. 1b` (`Plasma BUN (mg/dL)`, 5th group labeled `2K1C+HHcy+RTX`) across all 5 groups including the 5th treatment group, with only the x-axis label changed.
  - Contrastingly, `Plasma Cre` (`Fig. 1a` vs `Fig. 7a`) and `urinary microalbumin` / `glomerular sclerosis score` (`Fig. 1c` vs `Fig. 7c`) show distinct datasets.
  - Corroborated by a direct copy-paste template artifact in **`Fig. 7d`**, where the 5th histology column header still reads **`HHcy+RTX`** instead of `HHcy+Fer-1` (though the HE/PAS micrographs themselves in `Fig. 7d` are distinct fields of view from `Fig. 1d`).
- **Evidence plates**:
  - [plate_12_intra_paper_cross_fig_PMC10008839_PMC10008839.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/wei_kong_pku/images/plates/plate_12_intra_paper_cross_fig_PMC10008839_PMC10008839.jpg)
  - [PMC10008839_Fig1_full.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/wei_kong_pku/images/plates/PMC10008839_Fig1_full.jpg)
  - [PMC10008839_Fig7_full.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/wei_kong_pku/images/plates/PMC10008839_Fig7_full.jpg)

### `WK-IMG-02` — **`L2`**: Undisclosed Same-Condition Cross-Figure Section Reuse (`PMC5839696`, middle author)
- **Paper**: `10.7554/eLife.33432` (*eLife*, 2018; middle author: Wei Kong)
- **CV metrics**: `inliers=24`, `hp_ncc=0.948`, `raw_ncc=0.978`, `overlap=0.90`
- **Live notice status**: A 2026 Correction (`10.7554/eLife.110882`, `PMC12875608`) corrected only Figures 2 and 3; **Figure 1B and Figure 1—figure supplement 1B were NOT addressed**.
- **Evidence**: Both `Figure 1B` (DAPI channel) and `Figure 1—figure supplement 1B` (DAPI channel) display the same WT mouse efferent ductule histological section. Because both represent the same WT biological condition, this is an **undisclosed same-condition reuse** (reporting note, not cross-condition fabrication).
- **Evidence plates**:
  - [plate_18_intra_paper_cross_fig_PMC5839696_PMC5839696.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/wei_kong_pku/images/plates/plate_18_intra_paper_cross_fig_PMC5839696_PMC5839696.jpg)
  - [PMC5839696_Fig1_full.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/wei_kong_pku/images/plates/PMC5839696_Fig1_full.jpg)
  - [PMC5839696_Fig1supp1_full.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/wei_kong_pku/images/plates/PMC5839696_Fig1supp1_full.jpg)

## 4. Crossref & PubMed Live Status Summary (68 Verified DOIs)

- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Crossref Corrections**: `3` (`10.1152/ajpcell.00448.2024`, `10.7554/elife.33432`, `10.1161/circresaha.117.311450`)
- **PubMed-only Author Correction**: `1` (`10.1038/s44161-023-00364-1` → `10.1038/s44161-025-00720-3`, PMID `40890368`)
