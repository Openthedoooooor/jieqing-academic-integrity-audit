# Modality 3 Image Forensics Report — Rank 131: Wenjie Zheng (`郑文洁`, PUMCH)

- **Subject**: Wenjie Zheng (`郑文洁`), Department of Rheumatology and Clinical Immunology, Peking Union Medical College Hospital (CAMS & PUMC)
- **Identifiers**: ORCID `0000-0002-3165-8185` | OpenAlex `A5008382096`
- **Seeds**: `10.1038/s41467-024-53528-3` (`PMC11513106`, 2024, `last/corr`) & `10.1038/s41467-025-63348-8` (`PMC12405474`, 2025, `last/corr`)
- **Compute**: All harvesting, 2-stage CV (`OMP_NUM_THREADS=4`, 4 workers), and diffmap rendering executed remotely on R2; visual verification performed locally via high-resolution `read_file`.

---

## 1. Strict Homonym Firewall & Clean Denominators

Unfiltered `"Wenjie Zheng"` queries were strictly prohibited to prevent contamination from **Wenjie Zheng (`郑文杰`, Jinan University chemistry/selenium/nanomedicine)** and **Wenjie Zheng (Wenzhou Medical University pediatric rheumatology)**. Corpus construction anchored exclusively on ORCID `0000-0002-3165-8185`, EuropePMC, and PubMed EFetch XML author/affiliation checks (`Zheng, Wenjie` and `Zheng, Wen-Jie` + PUMCH/CAMS rheumatology). Note: OpenAlex API returned HTTP 429 during retrieval due to concurrent load; PubMed/EuropePMC EFetch XML covered all `154` unique candidate PMIDs.

| Metric | Total | `pre-2022` | `2022–2026` | `last/corr` | `first` | `middle` |
|---|---:|---:|---:|---:|---:|---:|
| Verified non-notice papers | **112** | 67 | 45 | 45 | 7 | 60 |
| Verified published notices (Errata/Corrections) | **3** | 1 | 2 | 3 | 0 | 0 |
| Legal OA PMCID corpus targeted (AWS S3) | **46** | 29 | 17 | 13 | 1 | 32 |
| Successfully harvested (`s3_native_figs`) | **44** | — | — | — | — | — |
| Unavailable on S3 (`PMC6757281`, `PMC5649106`) | **2** | — | — | — | — | — |

- **Rejected homonyms**: **39** (`insufficient_pumch_evidence`: 29 [including Wenzhou Medical University pediatric rheumatology papers], `no_target_author_name`: 9, `jinan_homonym_coauthor`: 1).
- **Firewall edge-case transparency**: 1 rejection (`jinan_homonym_coauthor`) caught a 2013 primary Sjögren's syndrome Han Chinese GWAS paper due to a generic co-author name collision.

---

## 2. 2-Stage CV Screening Summary

- **Native figures harvested**: `193` across `44` papers
- **Extracted sub-panels**: `637` (`636` feature-extracted, `1` skipped low-texture)
- **Intra-paper pairs checked**: `11,910`
- **Cross-paper pairs screened**: `201,930` (Stage 1 vectorized dHash + HP-NCC) → `266` verified (Stage 2 SIFT/RANSAC)
- **CV candidates flagged**: `112` (`intra_figure`: `94`, `intra_paper_cross_fig`: `18`, **`cross_paper`: `0`**)
- **Seed papers (`PMC11513106`, `PMC12405474`)**: **`0` CV candidates** in either seed paper.
- **`last/corr` OA papers (`13` papers)**: **`1` CV candidate** total (`PMC7901995`, cleared as benign flow cytometry `29.5%` vs `41.5%`).

---

## 3. Confirmed Findings (Visual + Pixel + Caption + Crossref Verified)

### `R131-IMG-01` — **`L1` Confirmed Intra-Figure Confocal Fluorescence Duplication (`middle` author)**
- **Paper**: *Substrate stiffness governs the initiation of B cell activation by the concerted signaling of PKCβ and focal adhesion kinase.* (*eLife* 2017; `10.7554/eLife.23060`; `PMID 28755662`; `PMC5536945`)
- **Author Role & Fair Attribution**: **Middle author (`#16 of 21`)** — NOT first, NOT last, NOT corresponding. The study is led by Wanli Liu's lab (`#21`, corresponding). The duplicated images are confocal B-cell mechanosensing micrographs rather than PUMCH clinical cohort data.
- **Exact Location**: **Figure 8G** — top-left cell micrograph labeled **`ICAM-1 / Stiffer`** is identical to the top-left cell micrograph labeled **`VCAM-1 / Stiffer`**.
- **Caption Context**: *"Representative confocal images showing the synaptic accumulation of BCRs from either B1-8 Primary B cells or CH27 B cells that were placed on antigen-presenting substrates with the additional condition of lacking (NC) or presenting adhesion molecules. Scale bar is 3 µm."*
- **Pixel-Level Verification**:
  - Panel-level SIFT/RANSAC: `score = 0.864`, `inliers = 44`, `hp_ncc = 0.962`
  - Cropped cell alignment: `shift = (0, 0)`, **`red_NCC = 0.99325`**, **`hp_NCC = 0.95085`**, **`MAE = 4.24 / 255`** (JPEG residual level; 4× Inferno diffmap is near-uniformly black across the entire cell silhouette and internal speckles).
  - Adjacent controls: The bottom-left, top-right, and bottom-right cells in the same 2×2 grids, as well as the `NC` column, are visually distinct.
- **Live Crossref Notice Status**: **None** (no Correction, Erratum, Expression of Concern, or Retraction on `10.7554/eLife.23060`).
- **Verification Plates**:
  - [VERIFIED_PMC5536945_fig8G_ICAM1_vs_VCAM1_Stiffer.jpg](plates/VERIFIED_PMC5536945_fig8G_ICAM1_vs_VCAM1_Stiffer.jpg)
  - [extra_01_PMC5536945_fluorescence.jpg](plates_extra/extra_01_PMC5536945_fluorescence.jpg)

---

## 4. Published Corrections / Errata Verified on `last/corr` Papers

Three `last/corr` Published Errata / Corrections exist in Wenjie Zheng's verified corpus (distinct from unaddressed CV findings):
1. **`10.1038/s41467-024-55702-z`** (`PMID 39753557`, `PMC11698940`, 2025-01-03) — Author Correction linked on Crossref (`updated-by`) to seed paper `10.1038/s41467-024-53528-3`.
2. **`10.1186/s13075-022-02962-z`** (`PMID 36527058`, `PMC9756686`, 2022) — Correction (*Arthritis Research & Therapy*).
3. **`10.1007/s10067-020-05206-0`** (`PMID 32519047`, 2020) — Correction to `10.1007/s10067-020-05026-2` (*Clinical Rheumatology*).

---

## 5. Summary Verdict for Rank 131 (`Wenjie Zheng`, PUMCH)

- **`last/corr` & `first` author confirmed image duplications**: **`0`**
- **Seed papers (`10.1038/s41467-024-53528-3`, `10.1038/s41467-025-63348-8`)**: **`0` CV candidates** (note 2025 Author Correction `10.1038/s41467-024-55702-z` on the 2024 seed).
- **`middle` author confirmed `L1` finding**: **`1`** (`PMC5536945` / `10.7554/eLife.23060`, *eLife* 2017, Fig. 8G, author `#16/21`).
- **Remaining `111` CV candidates**: All visually cleared as `L0` benign (`_OB`/`_PB` XML duplicates, split-channel fluorescence overlay, Haploview LD plots, CT phantom CNR/SNR plots, distinct flow cytometry dot plots, template heatmaps, hatched bar charts, and shared `DT40-WT` reference bars).
