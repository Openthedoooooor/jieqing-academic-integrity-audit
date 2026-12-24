# Modality 3: Legal OA Image Forensics — Rank 133: Xiao-Qiu Zhou (周小秋)

- **Institution**: Animal Nutrition Institute, Sichuan Agricultural University (SICAU)
- **ORCID**: `0000-0001-5266-0041` | **OpenAlex**: `A5027278305`
- **Seed DOIs**: `10.1016/j.aninu.2025.03.018` (`PMC12391779`), `10.1186/s40104-025-01224-7` (`PMC12275285`)
- **Overall Image Forensics Verdict**: **CLEAN (`0` confirmed `L1`/`L2`/`L3` duplications or manipulations)**

## 1. Strict Disambiguation & Clean Denominators

Candidates were aggregated via **EuropePMC** (`AUTHORID` + exact name variants `"Zhou, Xiao-Qiu"`, `"Zhou, Xiaoqiu"`, `"Zhou, Xiao Qiu"` + SICAU affiliation/co-author queries) and seed DOI resolution, then strictly verified against **PubMed EFetch XML** (256 / 256 fetched; OpenAlex returned HTTP 429 during harvest).

| Metric | All Verified (non-notice) | OA PMCID Corpus |
|---|---:|---:|
| Raw candidate PMIDs | 256 | — |
| Rejected homonyms / non-matches | 3 | — |
| **Verified papers** | **252** | **83** |
| `2022–2026` (incl. 1 early-2027 `PMC13888081`) | 96 | 56 |
| `pre-2022` | 156 | 27 |
| `last/corr` author role | 212 | 69 |
| `middle` author role | 40 | 14 |

**Rejected homonyms/non-matches (3)**:
- `PMID:24052363` (`10.1007/s12011-013-9785-6`, 2013): ambiguous initials `Zhou, X Q` without SICAU affiliation.
- `PMID:26387020` (`10.3168/jds.2015-9445`) & `PMID:25465548` (`10.3168/jds.2014-8433`): dairy papers with no matching Xiao-Qiu Zhou author.

**Published Notices (PubMed `CommentsCorrectionsList`)**:
- `0` retractions, `0` expressions of concern.
- `1` published corrigendum: `10.1016/j.fsi.2024.110040` (`PMID:39613705`, 2025) correcting the non-OA 2020 paper `10.1016/j.fsi.2020.08.008` (`PMID:32800984`, *Fish & Shellfish Immunology*).

## 2. Legal OA Figure Harvesting & 2-Stage CV Screening (R2)

Harvested directly on R2 from AWS S3 `pmc-oa-opendata.s3.amazonaws.com` (`OMP_NUM_THREADS=4`, 4 workers, `timeout<=25s`).

- **Targeted OA PMCIDs**: `83`
- **Harvested at full native resolution (`s3_native_figs`)**: `82` (`1` unavailable: `PMC10679820`)
- **Total native figures**: `601`
- **Total segmented subpanels**: `1,998` (`1,952` feature-extracted; `46` skipped as low-texture)
- **Intra-paper pairs checked (exhaustive)**: `34,407`
- **Cross-paper pairs screened (Stage 1 vectorized dHash + HP-NCC)**: `1,904,176`
- **Cross-paper pairs verified (Stage 2 RootSIFT + RANSAC)**: `5,586`
- **Total CV candidates**: `294` (`193` `intra_figure`, `101` `intra_paper_cross_fig`, **`0` `cross_paper`**; `293` `translation_or_scale`, `1` `rot54` bar-chart artifact)

## 3. Mandatory Local High-Res `read_file` Visual Gate (`0%` FP)

A total of **35 comparison plates** (26 primary top-ranked plates + 8 targeted extra photo-like `intra_figure` plates + 1 native-resolution Western blot side-by-side zoom) were rendered on R2 and visually inspected locally using `read_file(ImageOptions={"MediaResolution": "high"})`:

- **Confirmed `L1` / `L2` / `L3` duplication or manipulation**: **`0`**
- **Legitimate `same_sample_different_channel` immunofluorescence (`3`)**:
  - `PMC13809411` Fig 2 (`s1` vs `s8`): dual-color IF on the same hepatopancreas section (identical DAPI nuclei, green vs red markers; `plate_24`).
  - `PMC13809411` Fig 4 (`s8` vs `s11`): green vs DAPI blue channel of the same field (`150 μm` scale bar; `extra_03`).
  - `PMC10867611` Fig 8 (`s18` vs `s19`): `VD15.2` DAPI blue vs green channel on the same intestinal villus section (`50 μm` scale bar; `extra_08`).
- **Clear false positives (`32`)**:
  - Bar-chart / table / multi-panel IF-grid template matches with distinct data, scatter points, post-hoc letters, or tissue sections (`plate_01`–`06`, `08`–`09`, `11`–`16`, `18`, `20`–`23`, `25`–`26`, `extra_01`–`02`, `extra_04`–`07`).
  - Distinct Western blot membranes matched on text labels (`PMC8963965` `p-STAT1`/`T-STAT1`/`p-STAT3`/`β-Actin` in `plate_10`, `17`, `19`; `PMC9618983` in `plate_13`).
  - **Key zoomed check — `PMC12914810` Fig 1A vs Fig 6D** (`plate_07` & `zoom_PMC12914810_fig1A_vs_fig6D.jpg`): native-resolution inspection confirms both target blots (`TRF` 77 kDa vs `PGC-1α` 113 kDa) and both `Normoxia-GAPDH` / `Hypoxia-GAPDH` loading controls are clearly distinct membranes (different band shapes and horizontal slopes across lanes 1–6).

## 4. Deliverables & Hygiene

- [summary.json](summary.json)
- [image_verdicts.json](image_verdicts.json)
- [report.md](report.md)
- Comparison plates (35 JPGs, all `<= 167 KB`) in `plates/`
- Temporary bulky directories (`raw_figs/`, `pdfs/`, `xmls/`, `panels/`) deleted on R2 after final verification.
