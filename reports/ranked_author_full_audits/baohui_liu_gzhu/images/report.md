# Modality 3 Image Forensics Report — Rank 144 (`overall_rank 146`): Baohui Liu (`刘宝辉`)

- **Target Identity**: Baohui Liu (`刘宝辉`), School of Life Sciences / Innovative Center of Molecular Genetics and Evolution, **Guangzhou University** (formerly Northeast Institute of Geography and Agroecology, CAS, Harbin)
- **Identifiers**: ORCID `0000-0003-3491-8293` | OpenAlex `A5055177100`
- **Seeds**: `10.1038/s41467-021-25800-3` (`PMC8440769`, **CLEAN**) & `10.1038/s41467-024-50623-3` (`PMC11263555`, **CLEAN**)
- **Compute**: Remote server **R2** (AWS S3 `pmc-oa-opendata.s3.amazonaws.com`, `OMP_NUM_THREADS=4`, 2-stage dHash + dihedral + RootSIFT/RANSAC + Bio-HP-NCC); local high-resolution `read_file` visual gate on all 24 curated plates + 4 full native figures.

## 1. Identity Disambiguation & Homonym Firewall

| Metric | Count |
|---|---:|
| Unique PubMed candidate PMIDs fetched (`"Liu, Baohui"` + `"Liu, Bao-Hui"` + seeds) | 253 |
| **Accepted verified GZHU / NEIGA-CAS soybean papers** | **140** |
| — Era `pre-2022` / `2022–2026` | 69 / 71 |
| — Initial PubMed role (`last/corr` / `middle` / `first`) | 26 / 110 / 4 |
| — Match source (`gzhu_neiga_aff` / `xml_orcid` / `soybean_coauthor_network` / `seed`) | 115 / 14 / 9 / 2 |
| **Accepted verified papers with PMCID** | **80** |
| — OA Era `pre-2022` / `2022–2026` | 38 / 42 |
| — OA Initial PubMed role (`last/corr` / `middle` / `first`) | 12 / 65 / 3 |
| **Purged homonyms (TOTAL)** | **113** |
| — Wuhan Univ Renmin Hospital neurosurgery / glioma homonyms | 94 |
| — Other non-plant homonyms (cardiac surgery, pharmacy, mechanical eng.) | 19 |

## 2. OA Figure Harvest & 2-Stage CV Screening Denominators

| Metric | Count |
|---|---:|
| Verified PMCID papers targeted (AWS S3 `pmc-oa-opendata`) | 80 |
| Papers with readable native figures extracted | **65** |
| Papers with no figures in S3 / timed out (`PMC2567397`, `PMC2759197`) | 13 / 2 |
| Total native figures / extracted sub-panels | **463 / 1,549** |
| Feature-extracted panels (low-texture skipped) | 1,464 (85 skipped) |
| JATS XML caption files parsed | 61 |
| Intra-paper panel pairs checked | **27,073** |
| Cross-paper panel pairs screened (Stage 1 → Stage 2) | **1,070,916 → 2,098** |
| CV candidates surfaced (`intra_figure` / `intra_paper_cross_fig` / `cross_paper`) | **270** (262 / 8 / 0) |
| Rotated/flipped candidates (`rot90` / `rot180` / `rot72`) | 4 / 1 / 1 |
| Curated comparison plates visually inspected locally (`read_file` high-res) | **24** |
| Full native figures visually inspected locally (`read_file` high-res) | **4** |

## 3. Confirmed Finding (`L1` — Visual + Full-Figure + XML Metadata Verified)

### `R144-IMG-L1-01` — Rotated (`90°` / `180°`) Multi-Row BiFC Microscopy Reuse Across 4 Experimental Rows
- **Paper**: *Genome-wide association study and RNA-seq identifies GmWRI1-like transcription factor related to the seed weight in soybean.*
- **Journal / Date**: *Frontiers in Plant Science*, 2023-11-17
- **Identifiers**: DOI `10.3389/fpls.2023.1268511` | PMID `38046612` | PMCID `PMC10691256`
- **Role / Fair Attribution**: **Co-corresponding author** — Baohui Liu is position **6 of 7** and is explicitly listed in Frontiers JATS XML `<corresp>` alongside Qin Di (first author, Zhongkai Univ. of Agriculture and Engineering) and Guohui Yu (last author, Zhongkai Univ. of Agriculture and Engineering).
- **Figure**: **Figure 6C** (`fpls-14-1268511-g006.jpg`, native `767×911 px`).
- **Live Notice Check**: **NONE** — Crossref (`updated-by=[]`, `update-to=[]`) and PubMed (`CommentsCorrections=[]`) show **no retraction, erratum, or expression of concern**.
- **Exact Verified Duplication Matrix (mapped to full-figure row coordinates via `cv2.matchTemplate`, `match >= 0.998`)**:
  - **Row 1** (`norm_y=0.354`, `GmWRI14-GFP-C + CYP78A69-GFP-N`, **positive test**) ↔ **Row 2** (`norm_y=0.497`, `GmWRI14-GFP-C + CYP78A50-GFP-N`, **positive test**): **`rot90`**, `inliers=97`, `hp_ncc=0.920`, `raw_ncc=0.969`, `ov=0.78`, `score=0.931` (`plates/plate_07_intra_figure_PMC10691256_PMC10691256.jpg`).
  - **Row 3** (`norm_y=0.640`, `GmWRI14-GFP-C + GFP-N`, **negative control**) ↔ **Row 4** (`norm_y=0.784`, `CYP78A50-GFP-N + GFP-C`, **negative control**): **`rot180`**, `inliers=101`, `hp_ncc=0.906`, `raw_ncc=0.951`, `ov=0.96`, `score=0.940` (`plates/plate_06_intra_figure_PMC10691256_PMC10691256.jpg`).
  - **Row 4 BF** ↔ **Row 1 Merge**: **`rot90`**, `inliers=45`, `hp_ncc=0.795`, `raw_ncc=0.878`, `score=0.739` (`plates/plate_08_intra_figure_PMC10691256_PMC10691256.jpg`).
  - **Row 3 BF+Merge** ↔ **Row 1 Merge**: **`rot90`**, `inliers=40`, `hp_ncc=0.752`, `raw_ncc=0.834`, `score=0.708` (`plates/plate_09_intra_figure_PMC10691256_PMC10691256.jpg`).
  - **Row 1 BF** ↔ **Row 2 Merge**: **`rot90`**, `inliers=20`, `hp_ncc=0.568`, `raw_ncc=0.716`, `score=0.520` (`plates/plate_10_intra_figure_PMC10691256_PMC10691256.jpg`).
  - **Full Figure Evidence**: `plates/evidence_PMC10691256_Fig6_full.jpg`.
  - **Internal Negative Control Check**: Row 5 (`CYP78A69-YFP-N + YFP-C`, `s18`/`s19`, `plate_15`) is a visually distinct epidermal cell field (normal same-row BF vs Merge split-channel pair).

## 4. Informational Note (Non-Integrity) & Key Exclusions (`0%` FP)

- **`PMC12863015` (`10.1111/jipb.70079`, 2026 Perspective/Commentary)**: Identical uncaptioned soybean field photograph uploaded as both `JIPB-68-297-g001.jpg` and `g002.jpg` (`plate_01`). Classified as **`INFO_NON_INTEGRITY`** (likely publisher/PMC graphical-abstract duplicate upload).
- **`PMC6443190` (`10.1371/journal.pgen.1007993`, Fig S4)**: Full-figure inspection confirmed 4 distinct BiFC rows; `plate_14` (`s4 <-> s5`) is a normal same-row brightfield vs merged pair with empty YFP channel (**`FP_SPLIT_CHANNEL`**).
- **`PMC12394650` (Fig 4 Co-IP Western blots)**: `plate_19` (`GmLEC1a-FLAG` vs `GmLEC1b-FLAG`) shows visually distinct blots with different band heights, contours, and backgrounds (**`CLEAN_DISTINCT_BLOTS`**).
- **Seed papers (`PMC8440769`, `PMC11263555`)**: **CLEAN** (`PMC8440769` hits `plate_05`, `plate_12`, `plate_13` were template/map/bar-chart layouts; `PMC11263555` had `0` CV candidates).
- All remaining 15 inspected plates were cleanly ruled out as text labels, gene names, motif boxes, schematic icons, GWAS Manhattan plots, or normal same-row split-channel overlays.
