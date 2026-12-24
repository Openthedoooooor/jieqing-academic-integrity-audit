# Full-Career Legal OA Image Forensics Audit — Jie Zhang (张杰)

- **Rank / Batch**: #11 (Batch 3)
- **Author**: Jie Zhang (张杰)
- **ORCID**: `0000-0003-1040-5848` (OpenAlex `A5100436845`)
- **Primary Affiliation**: Institute of Neuroscience, School of Medicine / First Affiliated Hospital of Xiamen University; Fujian Provincial Key Laboratory of Neurodegenerative Disease and Aging Research (also affiliated with Fujian Medical University on select joint/corresponding publications)
- **Audit Date (UTC)**: 2026-12-24
- **Audit Scope**: Strictly Legal Open Access (AWS S3 `pmc-oa-opendata` + direct HTTP-200 OA publisher PDFs; zero paywall/403/Cloudflare bypass)

---

## Executive Summary

| Metric | Value |
| :--- | ---: |
| Verified career papers (2008–2026) | **63** |
| Homonyms strictly purged | **39** (30 initial + 9 late-purged) |
| Papers with PMCID | 32 |
| Legal OA papers harvested & scanned | **24** (21 S3 native figure sets + 3 HTTP-200 OA PDFs) |
| Paywalled / unavailable (skipped) | 21 |
| OA fetch failed / HTTP 403 / 429 (skipped without bypass) | 17 |
| Retracted papers | 0 |
| Already-corrected papers (notice skipped) | **1** (`10.1038/s42255-022-00643-4` / Author Correction `10.1038/s42255-022-00682-x`) |
| Atomic sub-panels extracted (`0` zero-panel papers) | **1,285** |
| Panels with `>= 10` RootSIFT keypoints | 1,283 |
| Exact SHA-256 duplicate pairs | **0** |
| Intra-paper pairs checked (exhaustive, `IoA >= 0.35` suppressed) | **55,441** (514 raw hits) |
| Cross-paper pairs checked (BoVW/FLANN top-K, `K = 2,000`) | **2,000** (1 raw hit) |
| Continuous-tone blot/microscopy triage hits | 78 |
| Visually inspected curated plates retained | **22** (`2.60 MB`, strictly `< 4.5 MB`) |
| **Confirmed image duplications (intra-paper)** | **0** |
| **Confirmed image duplications (cross-paper)** | **0** |
| **Confirmed image splices** | **0** |
| **Unresolved suspected findings** | **0** |

**Bottom-Line Verdict**: **0 confirmed image integrity violations** and **0 unresolved suspected pairs** across all **24 legally accessible full-text/figure-set OA papers** (1,285 atomic sub-panels). Every automated raw hit surfaced for visual inspection — including the sole cross-paper candidate, both `hflip` candidates, top rotated matches, and the highest-scoring continuous-tone Western blot / immunofluorescence pairs — was unambiguously excluded under strict 0% false-positive visual criteria.

---

## 1. Strict Author Disambiguation & Homonym Purge

OpenAlex `A5100436845` and ORCID `0000-0003-1040-5848` were merged with Europe PMC, PubMed, and seed DOI records (`10.1038/s41380-025-03217-4`, `10.1038/s41593-026-02317-w`, `10.1038/s42255-022-00643-4`, `10.1038/s43587-025-01026-6`, `10.1371/journal.pbio.3002033`). Because *Jie Zhang* is a very common name, **39 homonyms** were strictly purged:
- **30 initial rejections**: 21 non-XMU homonyms, 7 weak XMU matches, 1 non-biology paper, 1 non-neuroscience paper.
- **9 late-purged homonyms** after raw-affiliation & ORCID verification:
  - `10.1016/j.neuropharm.2025.110565` (different ORCID `0000-0003-4335-3546`, Hebei Medical University)
  - `10.1002/chem.201403024` (XMU/Lanzhou State Key Laboratory of Applied Organic Chemistry)
  - `10.1006/nbdi.1996.0011` (1996 Washington University in St. Louis)
  - `10.1016/j.cej.2025.160237` (Jiangnan University chemical engineering)
  - `10.1002/oby.23023` (First Affiliated Hospital of Nanchang University)
  - `10.3389/fncel.2020.00280` (Kunming University of Science and Technology)
  - `10.1093/jnen/nly102` (Army Medical University)
  - `10.4103/0973-1296.196309` (Shanghai University of TCM)
  - 1 empty-DOI untraceable record
- **Retained non-XMU legitimate papers**: 2 early Rutgers Cdk5 postdoc papers (`10.4161/cc.7.22.7045`, `10.4161/cc.10.8.15328`) and verified joint-affiliation Fujian Medical University / exact-ORCID neuroscience publications (`10.1038/s42255-022-00682-x` explicitly links Jie Zhang to both Xiamen University and Fujian Medical University).

---

## 2. Seed DOI & Official Notice Coverage

| Seed DOI | Year | Status | Notes |
| :--- | ---: | :--- | :--- |
| `10.1038/s41380-025-03217-4` | 2025 | Scanned (`PMC12602357`, 6 S3 figures) | Clean |
| `10.1371/journal.pbio.3002033` | 2023 | Scanned (`PMC10019680`, 24 S3 figures) | Clean (sole cross-paper raw hit was y-axis label `'Latency to Fall'`) |
| `10.1038/s42255-022-00643-4` | 2022 | Paywalled (unverifiable) | Has published **Author Correction** (`10.1038/s42255-022-00682-x`, skipped as notice) |
| `10.1038/s43587-025-01026-6` | 2025 | Paywalled (unverifiable) | Not legally downloadable |
| `10.1038/s41593-026-02317-w` | 2026 | Paywalled (unverifiable) | Not legally downloadable |

---

## 3. Summary of Visually Inspected Candidates (`plates/`)

All **22 curated Inferno diffmap plates** (`2.60 MB` total) were visually inspected directly:

| Plate | Raw Rank | Scope | Papers / Parent Figs | Mode / Rot | Inliers / NCC / HP-NCC | Verdict / Exclusion Category |
| :--- | ---: | :--- | :--- | :--- | :--- | :--- |
| `cross_162.jpg` | 162 | cross | `PMC10019680` (`s009`) vs `PMC9751129` (`pg8_x119`) | `orig` / `0.0°` | 33 / 0.910 / 0.894 | **FP** — Shared y-axis text label (`'Latency to Fall'`) |
| `cand_01_intra.jpg` | 1 | intra | `PMC12233908` (`s002`) | `orig` / `0.0°` | 262 / 0.977 / 0.932 | **FP** — Shared y-axis label (`Gnb5 protein relative expression`) |
| `cand_04_intra.jpg` | 4 | intra | `PMC12233908` (`s006` vs `s007`) | `orig` / `0.0°` | 209 / 0.944 / 0.961 | **FP** — Shared y-axis label (`BACE1 mRNA relative expression`) |
| `cand_07_intra.jpg` | 7 | intra | `PMC12436194` (`Fig2`) | `orig` / `0.0°` | 208 / 0.924 / 0.877 | **FP** — Experimental timeline schematic |
| `cand_08_intra.jpg` | 8 | intra | `PMC9751129` (`pg10_x160`) | `orig` / `0.0°` | 198 / 0.865 / 0.810 | **FP** — Distinct Western blots (`GFP-CDK5` vs `GFP-CDK5-KD`) |
| `cand_11_intra.jpg` | 11 | intra | `PMC12436194` (`Fig2` vs `Fig6`) | `orig` / `0.1°` | 191 / 0.882 / 0.687 | **FP** — Experimental timeline schematic |
| `cand_14_intra.jpg` | 14 | intra | `PMC7853145` (`pg6_x109`) | `orig` / `0.0°` | 130 / 0.977 / 0.947 | **FP** — Shared y-axis label (`Relative p35 levels`) |
| `dp_PMC9751129_21.jpg` | 21 | intra | `PMC9751129` (`pg6_x83` vs `pg8_x119`) | `orig` / `0.0°` | 123 / 0.905 / 0.902 | **FP** — Shared y-axis label (`Alternation Triplet`) |
| `dp_PMC13056667_49.jpg` | 49 | intra | `PMC13056667` (`g003` vs `g004`) | `orig` / `-0.1°` | 79 / 0.953 / 0.723 | **FP** — Multi-analyte spatial MSI maps on same tissue section |
| `hflip_396.jpg` | 396 | intra | `PMC12233908` (`s002`) | `hflip` / `0.1°` | 29 / 0.620 / 0.561 | **FP** — Bar-chart axis/asterisks (`**`, `12h`) |
| `hflip_454.jpg` | 454 | intra | `PMC13056667` (`g007`) | `hflip` / `-179.9°` | 24 / 0.782 / 0.476 | **FP** — Circular PPI network diagram template |
| `rot_91.jpg` | 91 | intra | `PMC7853145` (`pg4_x74` vs `pg9_x143`) | `orig` / `-90.4°` | 58 / 0.828 / 0.695 | **FP** — Rotated axis label (`Relative levels (A.U.)`) |
| `rot_198.jpg` | 198 | intra | `PMC7853145` (`pg9_x143`) | `orig` / `-90.5°` | 46 / 0.587 / 0.498 | **FP** — Rotated axis label (`Relative levels (A.U.)`) |
| `photo_02_raw17.jpg` | 17 | intra | `PMC7853145` (`pg7_x120`) | `orig` / `0.0°` | 126 / 0.941 / 0.913 | **FP** — Distinct co-IP blots (`Myc-p35 / HA-RR1`) |
| `photo_03_raw38.jpg` | 38 | intra | `PMC12233908` (`s002`, Fig S2G vs S2I) | `orig` / `0.2°` | 161 / 0.759 / 0.202 | **FP** — Distinct blots (`3 Months` vs `6 Months`); row-by-row hp-NCC negative for `Gnb5`/`APP` |
| `photo_04_raw35.jpg` | 35 | intra | `PMC12233908` (`s005`) | `orig` / `0.0°` | 174 / 0.800 / 0.140 | **FP** — Distinct IF markers (`Gfap` vs `Iba1`) |
| `photo_05_raw54.jpg` | 54 | intra | `PMC12436194` (`Fig2`) | `orig` / `0.7°` | 97 / 0.886 / 0.361 | **FP** — Brain atlas schematic + distinct IF panels |
| `photo_06_raw102.jpg` | 102 | intra | `PMC12436194` (`Fig2` vs `Fig6`) | `orig` / `-0.1°` | 49 / 0.870 / 0.801 | **FP** — Mouse brain atlas schematic cartoon |
| `photo_07_raw151.jpg` | 151 | intra | `PMC12233908` (`s004`) | `orig` / `-0.2°` | 56 / 0.753 / 0.342 | **FP** — Distinct IF fields across treatment groups |
| `photo_08_raw133.jpg` | 133 | intra | `PMC7853145` (`pg6_x109`) | `orig` / `0.1°` | 64 / 0.591 / 0.466 | **FP** — Distinct blots (`beta-actin` vs `RR1/HA-RR1`) |
| `photo_09_raw153.jpg` | 153 | intra | `PMC12436194` (`Fig4`) | `orig` / `0.0°` | 45 / 0.797 / 0.605 | **FP** — Pie-chart template (`H` vs `I`) |
| `photo_10_raw187.jpg` | 187 | intra | `PMC12436194` (`Fig1`) | `orig` / `0.8°` | 46 / 0.727 / 0.393 | **FP** — Pie-chart template (`Low` vs `High`) |

### Deep-Dive Verification: `photo_03_raw38.jpg` (`PMC12233908`, `10.1371/journal.pbio.3003259`, S2 Fig)
Because `photo_03_raw38.jpg` showed high typography-driven matching (`161` inliers) across two 8-lane Western blot stacks, the full high-resolution S2 Fig was inspected and row-by-row correlations computed:
- Panel G = **Cortex (3 Months)**; Panel I = **Cortex (6 Months)**.
- **`Gnb5` (39 kDa)**: `raw_NCC = 0.6196`, **`hp_NCC = -0.3065`** (distinct band profiles).
- **`APP` (87 kDa)**: `raw_NCC = 0.5951`, **`hp_NCC = -0.5638`** (distinct band profiles).
- **`alpha-Tubulin` (54 kDa)**: `raw_NCC = 0.7322`, `hp_NCC = 0.5263`, with visibly distinct lane 3/4 geometry, edge sharpness, and background grain.
- **Conclusion**: **Unambiguously distinct blots** — excluded as a false positive.

---

## 4. Limitations & Fairness Statement

- **38 of 63 verified papers** (21 paywalled + 17 returning HTTP 403/429 or lacking legal OA PDF/S3 assets) could not be image-audited under strict legal-OA rules. No inference of integrity or misconduct is drawn for paywalled or inaccessible papers.
- This report audits **image forensics only**; Source Data Excel and primer/shRNA sequence audits are tracked separately.
- **Zero** external PDFs, **zero** SSH credentials/paths, and **zero** owner PII are stored in this deliverable directory.
