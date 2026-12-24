# Modality 3 — Legal OA Image Forensics: Lige Leng (冷历歌)

- **Rank**: 61
- **ORCID**: `0000-0002-4288-4743`
- **OpenAlex ID**: `A5041284688`
- **Institution**: Institute of Neuroscience, School of Medicine, Xiamen University
- **Audit Date (UTC)**: 2026-12-24
- **Confirmed Image Duplications**: **0**
- **Confirmed Cross-Paper Duplications**: **0**
- **Confirmed Splices**: **0**
- **Unresolved Suspected**: **0**
- **Incidental Non-Duplication Observations**: **1** (minor pie-chart label/total typos in `PMC12436194` Fig. 4L/4N/4O; see below)

## 1. Corpus Disambiguation & Exact Denominators

| Metric | Value | Notes |
| --- | ---: | --- |
| Total raw candidates | 29 | Europe PMC (ORCID + name/XMU) + PubMed (XMU) |
| Rejected homonyms | 8 | Incl. `PMC13444352` (Zhejiang Univ.) & `PMC10791098` (Medical Education Online) |
| Retained career papers (2018–2026) | 21 | 20 `shared_with_jie_zhang=True` + 1 Author Correction (`10.1038/s42255-022-00682-x`) |
| Papers with PMCID | 11 | Incl. backfilled `PMC13020865` |
| Legally OA image papers scanned | **8** | All 8 via AWS S3 `pmc-oa-opendata` native figures; **8/8 shared with Jie Zhang** |
| Zero-figure OA papers | 1 | `10.1038/s42255-022-00682-x` (Author Correction text PDF) |
| Paywalled / HTTP-403 skipped | 12 | Zero bypass attempted |
| Total sub-panels extracted | **652** | 275 continuous-tone microscopy/IF/IHC/blot candidates |
| Panels with RootSIFT (≥ 10 kps) | 621 | Extracted via SIFT + RootSIFT normalization |
| Exact SHA-256 pairs (non-self) | **0** | |
| Intra-paper pairs checked | **47,908** | Exhaustive orig + hflip, IoA ≥ 0.35 self-overlap suppression |
| Intra-paper raw hits | 294 | 179 continuous-tone (`cont_both=True`) |
| Cross-paper top-K pairs checked | **2,130** | Cosine top-K retrieval on normalized mean RootSIFT |
| Cross-paper raw hits | **0** | |
| Evidence plates rendered & visually inspected | **19** | All 19 inspected locally via `read_file` (`MediaResolution="high"`) |

> Note on API limits: OpenAlex author metadata confirmed `A5041284688` (`works_count=35`), while the unauthenticated OpenAlex works list endpoint returned HTTP 429 (shared-IP daily budget exhausted). ORCID public works API returned 0 groups.

## 2. Scanned OA Corpus (All 8 `shared_with_jie_zhang=True`)

| Year | PMCID | DOI | Journal | Role (Pos) | Shared w/ Jie Zhang | Raw Figs | Panels |
| ---: | --- | --- | --- | --- | :---: | ---: | ---: |
| 2023 | `PMC9804080` | `10.1111/cns.13982` | CNS Neurosci. Ther. | `last_non_corr` (7/7) | Yes | 3 | 11 |
| 2023 | `PMC10019680` | `10.1371/journal.pbio.3002033` | PLoS Biology | `first` (1/16) | Yes | 24 | 284 |
| 2023 | `PMC10233783` | `10.4103/1673-5374.367842` | Neural Regen. Res. | `first` (1/2) | Yes | 1 | 7 |
| 2024 | `PMC10837338` | `10.1002/advs.202305659` | Advanced Science | `first` (1/18) | Yes | 7 | 66 |
| 2024 | `PMC11167441` | `10.1016/j.isci.2024.110006` | iScience | `middle` (14/22) | Yes | 6 | 50 |
| 2024 | `PMC11200012` | `10.1002/advs.202307953` | Advanced Science | `middle` (2/17) | Yes | 7 | 60 |
| 2025 | `PMC11884605` | `10.1002/advs.202409105` | Advanced Science | `middle` (9/10) | Yes | 7 | 57 |
| 2025 | `PMC12436194` | `10.1038/s41380-025-03061-6` | Molecular Psychiatry | `middle` (3/12) | Yes | 6 | 117 |

## 3. Visual Verification Gate Summary (19 / 19 Plates Inspected)

All 19 rendered evidence plates (top 15 continuous-tone intra-paper hits + 4 additional top-ranked non-continuous-tone hits; zero exact SHA-256 hits; zero cross-paper hits) were visually inspected at high resolution with Inferno diffmaps. **Every candidate was cleanly excluded as a false positive**:

| Exclusion Category | Plates | Count |
| --- | --- | ---: |
| `SCHEMATIC_ATLAS_TEMPLATE` (reused coronal brain injection schematic in `PMC12436194`) | 02, 03, 05, 07, 08, 09, 12, 13 | 8 |
| `PIE_CHART_LEGEND_TEMPLATE` (distinct pie charts/legends in `PMC12436194`) | 10, 11, 14, 19 | 4 |
| `SAME_FIELD_MULTI_CHANNEL` (Merge vs single channel in `PMC10019680`) | 01, 04, 18 | 3 |
| `GRAPHICAL_ABSTRACT_SCHEMATIC` (`PMC11167441` `fx1`) | 06 | 1 |
| `BAR_CHART_TEMPLATE_AND_LABELS` (`PMC10837338` Sucrose Pref. vs Consump.) | 15 | 1 |
| `EXPERIMENTAL_TIMELINE_SCHEMATIC` (`PMC12436194` Fig. 2 vs Fig. 5) | 16 | 1 |
| `CONTINGENCY_TABLE_TEMPLATE` (`PMC12436194` Fig. 1 Fisher's exact tables) | 17 | 1 |

## 4. Incidental Non-Duplication Observation

During high-resolution visual inspection of `plate_10_cont_10_PMC12436194.jpg`, `plate_11_cont_11_PMC12436194.jpg`, and `plate_14_cont_14_PMC12436194.jpg` (**`PMC12436194`**, *Molecular Psychiatry* 2025, `10.1038/s41380-025-03061-6`, Lige Leng = middle author `3/12`, `shared_with_jie_zhang=True`):
- **Fig. 4L**: displays `Total=11` with counts `D=1 n=2` (`18.18%`), `D=3 n=3` (labeled **`23.27%`**; exact `3/11 = 27.27%`), `D=4 n=6` (`54.55%`); displayed percentages sum to `96.00%`.
- **Fig. 4N**: label displays **`Total=19`**, while displayed counts sum to **`14`** (`1+1+4+8`; displayed percentages `7.14%`, `7.14%`, `28.57%`, `57.15%` are correctly computed over `n=14`).
- **Fig. 4O**: label displays **`Total=19`**, while displayed counts sum to **`12`** (`1+4+7`; displayed percentages `8.33%`, `33.33%`, `58.34%` are correctly computed over `n=12`).

These are **not** image duplications and are logged solely as minor incidental typographical/label errors.
