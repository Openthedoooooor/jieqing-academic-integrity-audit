# Full-Career Legal OA Image Forensics Audit — Xiao Yu (于晓)

- **Rank / Batch**: Batch 7 #4 (R34)
- **ORCID**: `0000-0003-1119-8334`
- **OpenAlex**: `A5045686444`
- **Institution**: Department of Physiology, School of Basic Medical Sciences, Shandong University
- **Audit Date**: 2026-12-24
- **Access Policy**: Strictly legal Open Access only (`AWS S3 pmc-oa-opendata` + direct publisher HTTP-200 OA PDFs; zero paywall/403 bypass).

## 1. Identity-Pinned Corpus & Homonym Disambiguation

| Metric | Count |
|---|---:|
| OpenAlex `A5045686444` raw works | 156 |
| EuropePMC ORCID `0000-0003-1119-8334` raw works | 76 |
| ORCID API works | 54 |
| EuropePMC (`Xiao Yu` + `Shandong University`) raw candidates | 1,500 |
| Skipped PDB/dataset entries | 1 |
| **Purged homonyms** (`1,329` non-anchored + `36` unanchored `epmc_sdu`-only clinical/radiology homonyms) | **1,365** |
| **Identity-pinned main papers kept (`1999–2026`)** | **151** |
| — `shared_with_JinPeng_Sun` | **109** |
| — `independent_of_JinPeng_Sun` | **42** |
| Papers with PMCID | 66 |
| OA or PMCID candidate targets | 96 |
| Retracted flag / EoC | 0 / 0 |
| Unique erratum / correction notices segregated | 4 |

### Segregated Erratum / Correction Notices (4)
- `10.1038/s41392-023-01599-x` (2023) — Correction: *NPRC deletion mitigated atherosclerosis by inhibiting oxidative stress, inflammation...*
- `10.3389/fevo.2022.900818` (2022) — Corrigendum: *Sex Pheromone Receptors of Lepidopteran Insects*
- `10.1074/jbc.aac119.007803` (2019) — Correction: *Allosteric modulation of the catalytic VYD loop in Slingshot...*
- `10.7554/elife.110882` (2026) — Correction: *Gq activity- and β-arrestin-1 scaffolding-mediated ADGRG2/CFTR coupling...*

## 2. Legal OA Harvest Denominator

| Metric | Count |
|---|---:|
| Clean manifest papers (DOI/PMCID/PMID-keyed) | 149 |
| OA / PMCID targets attempted | 96 |
| **Legal OA papers harvested** | **45** |
| — `shared_with_JinPeng_Sun` | **30** |
| — `independent_of_JinPeng_Sun` | **15** |
| PDFs downloaded (`AWS S3 pmc-oa-opendata`: 41, direct HTTP-200 OA: 4) | 45 |
| Papers with native S3 figures (`334` total figures) | 40 |
| `paywalled_or_403` | 37 |
| `paywalled_or_no_oa` | 53 |
| `oa_unavailable` | 14 |

## 3. Bounded Scalable Image Forensics Scan

| Metric | Count |
|---|---:|
| Raw sub-panels extracted | 928 |
| Boilerplate / logo / tiny panels purged | 730 |
| **Valid panels indexed** (`45/45` harvested papers) | **702** |
| Intra-paper pairs checked (exhaustive, `IoA < 0.35`) | 18,657 |
| Cross-paper BoVW/dHash shortlisted pairs verified (`K <= 2,000` cap) | 2,000 |
| Raw CV hits (`cross_paper`: 17, `intra_same_page`: 171, `intra_cross_page`: 639) | 827 |
| Auto-tagged benign flags (`likely_plot_or_fsc`: 148, `low_ncc_weak`: 321, `same_figure_roi_zoom`: 8, `possible_channel_split`: 4, `tiny_overlap`: 4) | 485 |
| **Plates rendered & visually inspected via `read_file`** | **30** (1.85 MB total) |

## 4. Verified Final Verdicts (0% False Positive Visual Gate)

- **Confirmed L1 Image Fabrication**: **0** (`0` shared with Jin-Peng Sun, `0` independent)
- **Qualified L2 Image Reuse**: **0** (`0` shared with Jin-Peng Sun, `0` independent)
- **Benign Rejected Inspected Plates**: **30 / 30**
  - **Publisher logos / banners**: 2 (`Scientific Reports`, `Nature Research`)
  - **Bar chart / cryo-EM workflow & FSC templates**: 3 (`Plate 05`, `Plate 06`, `Plate 24`)
  - **Common structural ribbon scaffold layers (`10.1038/s41586-020-03083-w` p26)**: 3 (`Plates 26–28`)
  - **Distinct Western blot stacks matched on Arial font labels / black box frames / cohort headers**: 22 (`Plates 03–04`, `07–23`, `25`, `29–30`)
- **Clean papers in legal OA image corpus**: **45 / 45**

All 30 side-by-side + Inferno diffmap plates are stored in `plates/` and indexed in `image_verdicts.json`. No original PDFs were synced locally.
