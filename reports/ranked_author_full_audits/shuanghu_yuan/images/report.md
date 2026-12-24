# Modality 3: Legal OA Image Forensics — Rank 123: Shuanghu Yuan (`袁双虎`)

- **Target**: Shuanghu Yuan (`袁双虎`), Shandong Cancer Hospital & Institute / University of Science and Technology of China (USTC)
- **ORCID**: `0000-0002-8327-2524` | **OpenAlex**: `A5056719999`
- **Seeds**: `10.1155/2020/2576563` (`PMC7315287`, 2020, last author — **clean**), `10.3389/fonc.2024.1490348` (`PMC11688372`, 2024, last author — **clean**)

## 1. Strict Disambiguation & Corpus Denominators
Anchored on ORCID `0000-0002-8327-2524` plus PubMed EFetch XML checking both `"Yuan, Shuanghu"` and `"Yuan, Shuang-Hu"` (and `"Yuan, Shuang Hu"`), verified against Shandong Cancer Hospital / USTC / Anhui Provincial Cancer Hospital / Shandong First Medical University / University of Michigan (radiation oncology) affiliations and thoracic oncology co-author network.

| Subset | Total | `pre-2022` | `2022–2026` | `last/corr` | `middle` | `first` |
|---|---:|---:|---:|---:|---:|---:|
| Verified Total Records | 165 | 69 | 96 | 94 | 63 | 8 |
| Verified PMC OA Records | 102 | 40 | 62 | 67 | 31 | 4 |

- **Rejected homonyms / failed firewall**: **7** PubMed records (including 1 non-target andrology homonym at Jiangxi Medical College and 6 records missing author-level affiliation; manual XML review rescued `PMID: 42190130` / `PMC13637748` as the official 2026 *Oncotarget* Retraction of verified corpus paper `PMC5342035`).

## 2. AWS S3 Harvest & 2-Stage CV Screening (R2, `OMP_NUM_THREADS=4`, 4 workers)
- **Harvested**: **102** targeted PMCIDs -> **84** papers with readable extracted panels (**83** `s3_native_figs` + **2** `s3_pdf_embedded`, 17 unavailable).
- **Assets**: **392** native figures, **1,111** extracted subpanels (**1,069** feature-extracted, 42 low-texture skipped).
- **Comparisons**: **17,682** intra-paper pairs + **570,846** cross-paper Stage-1 pairs (**534** Stage-2 RootSIFT+RANSAC+Bio-HP-NCC pairs).
- **Candidates**: **216** total (`130` intra-figure, `84` intra-paper cross-figure, **`2` cross-paper**).
- **Visual Gate**: **26** compact comparison plates (`<=200 KB` JPG, side-by-side + CLAHE + 4× Inferno diffmap) synced and inspected locally at high resolution via `read_file`.

## 3. Verified Findings (`0%` FP)

### A. `L2` — Undisclosed Cross-Paper Analytical Figure Reuse (`last & corr` author on BOTH papers)
- **Paper A (2024)**: `PMC10961297` (`10.1186/s13244-024-01647-2`, *Insights into Imaging*, Cui J et al., **Yuan S** last & corr). Retrospective cohort: **n = 122** ESCC patients (`85` train / `37` val), **2015–2019**, Shandong Cancer Hospital and Institute. **Does NOT cite Paper B.**
- **Paper B (2023)**: `PMC10127317` (`10.1186/s40364-023-00480-x`, *Experimental Hematology & Oncology*, Cui J et al., **Yuan S** last & corr). Retrospective cohort: **n = 118** ESCC patients (`82` train / `36` val), **2015–2019**, Shandong Cancer Hospital and Institute.
- **Evidence**:
  - `plates/plate_01_cross_paper_PMC10961297_PMC10127317.jpg`: **Pixel-identical ICC feature-stability scatter plot** (`Fig. 2` in 2024 vs `Fig. 3` in 2023; `score=0.898`, `inliers=54`, `hp_ncc=0.981`, `raw_ncc=0.995`, `overlap=0.904`). Both manuscripts extract **851** Pyradiomics features and retain exactly **638** stable features at `ICC >= 0.8`.
  - `plates/plate_02_cross_paper_PMC10961297_PMC10127317.jpg`: The 2024 graphical abstract (`Figa_HTML`) embeds the exact workflow diagram from 2023 `Fig. 2` (identical CT slices, ROI panels, and thumbnail ICC scatter plot).
- **Live Crossref status**: Neither paper carries a retraction or erratum notice (`updated-by=False`).
- **Fair attribution**: Classified conservatively as **`L2` (undisclosed cross-paper analytical figure reuse between overlapping retrospective cohorts, n=118 vs n=122)**, not fabrication.

### B. Official 2026 Retraction (External — `middle` author 6/7, NOT corresponding author)
- **Original Paper**: `PMC5342035` (`10.18632/oncotarget.12190`, `PMID: 27677076`, *Oncotarget* 2016; 7(45): 74059–74073) — *"MicroRNA-98 acts as a tumor suppressor in hepatocellular carcinoma via targeting SALL4"*. Corresponding author: **Ning Cong**; **Shuanghu Yuan** is **6th of 7 authors** (middle author).
- **Retraction Notice**: `PMC13637748` (`10.18632/oncotarget.28884`, `PMID: 42190130`, **2026-05-20**; verified live on Crossref, Retraction Watch record `70996`).
- **Reason**: Investigation by *Oncotarget* Scientific Integrity office identified multiple image duplications across Transwell assays (`Fig. 3C, 3D, 7C, 7D`), wound healing assays (`Fig. 3A, 3B, 7A, 7B`), Western blots (`Fig. 4A, 4B, 4C, 4D, 5F, 8A–8C`), and tumor images (`Fig. 10C`) involving unrelated articles. None of the authors responded or provided original data.

### C. `L3` — Benign Publisher/Production File Mismatches (No Integrity Misconduct)
- **`PMC11496198`** (`10.1111/1759-7714.15451`, *Thoracic Cancer* 2024; `plates/plate_09_intra_paper_cross_fig_PMC11496198_PMC11496198.jpg`): `tca15451-fig-0001` and `tca15451-fig-0002` in PMC S3 are both the proton vs photon depth-dose schematic (mismatching `FIGURE 2` caption).
- **`PMC11161728`** (`10.1002/1878-0261.13600`, *Molecular Oncology* 2024; `plates/plate_08_intra_paper_cross_fig_PMC11161728_PMC11161728.jpg`, `plate_12`): `MOL2-18-1649-g002` and `MOL2-18-1649-g003` in PMC S3 are both the study flowchart (mismatching KM/nomogram captions).

### D. Cleared Technical / Clinical-Imaging Controls (`0%` FP)
- **`PMC5268643`** (`plate_11`): Illustrative pre-RT PET/CT slice reused between `Fig. 1` (MTV delineation) and `Fig. 2` (pre-RT vs dur-RT comparison) — legitimate clinical illustration.
- **`PMC12802987`** (`plates 03–07, 13`): Publisher online-color (`_OC`) vs print-BW (`_PB`) duplicate KM assets.
- **`PMC6026610`** (`plate_10`): Distinct bar charts (`T2 FLAIR rings` vs `Lip value`) sharing identical axes template.
- **`PMC7840845`** (`plates 14–22`): Distinct ROC curves (`AUC 0.78±0.02` vs `0.82±0.03` vs `0.85±0.11`) sharing identical legend/axes template.
- **`PMC13679123`** (`plate_23`): Repeated vertical organ-list axis label; (`plates 24–26`): legitimate radiotherapy dosimetry plan comparisons on identical planning CT slices (distinct beam geometries & doses).
