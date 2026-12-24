# Rank 87: Yulin Li (李玉林) — Legal OA Image Forensics Report (Modality 3)

## 1. Subject & Homonym Guardrail
- **Author**: Yulin Li (李玉林)
- **Primary Affiliation**: Beijing Anzhen Hospital, Capital Medical University / Beijing Institute of Heart, Lung and Blood Vessel Diseases
- **Identifiers**: ORCID `0000-0001-7909-0763` | OpenAlex `A5100413223`
- **Homonym Guardrail**: Strictly anchored to ORCID `0000-0001-7909-0763` and Anzhen / Heart, Lung and Blood Vessel Diseases affiliations (cardiovascular remodeling, coauthor Jie Du). Jilin University pathologist `Yulin Li` and ECUST biomaterials `Yulin Li` were excluded (`0` homonym leaks in the final screened corpus).

## 2. Clean Corpus & Screening Denominators
| Metric | Count | Notes |
|---|---:|---|
| Disambiguated research articles | 101 | Plus 1 separate correction notice tracked independently |
| Non-OA / paywalled (excluded) | 36 | No legal PMC or direct publisher OA PDF |
| Legal OA / PMCID targets attempted | 65 | NCBI PMC OA S3 bucket + direct Nature/publisher OA |
| **OA papers with raster images screened** | **52** | 47 PMC OA S3 + 1 Nature OA + 4 publisher OA |
| Downloaded PDF with no raster images | 1 | Excluded from image count |
| PMCID not in open-data S3 bucket | 5 | Unavailable via legal OA S3 API |
| Lacked direct OA PDF link | 7 | No legal open PDF endpoint |
| Raw native-DPI figures extracted | 528 | No downscaling during PDF extraction |
| Segmented sub-panels screened | 2,182 | 1,091 blot/echo/gray; 372 histology/color; 387 mixed; 332 IF |
| Intra-paper 6-transform dHash pairs | 84,345 | 0°, 90°, 180°, 270°, H-flip, V-flip |
| Cross-paper 6-transform dHash pairs | 2,295,126 | All-pairs across 52 papers |
| Intra-paper ORB + RANSAC pairs | 48,900 | CLAHE-normalized local features |
| Copy-move panels checked | 2,076 | Spatial-exclusion ORB self-matching |
| Raw CV verified pair candidates | 349 | 68 cross-paper, 49 intra-paper, 232 intra-same-figure |
| Raw CV copy-move candidates | 385 | Mostly grid lines, text, pictograms, periodic bands |
| **300-DPI evidence plates visually inspected** | **49** | 37 pair plates + 12 copy-move plates (`read_file` high-res) |
| Native-DPI PDF verification crops inspected | 3 | `PMC5727192` p. 3 & p. 4; `PMC11358155` p. 26 |
| Live errata/retraction papers checked | 22 | EuropePMC + Crossref: 0 retracted, 0 EOC, 0 corrections |

## 3. Summary Verdict (0% False-Positive Standard)
- **Hard-Core Image Fabrication / Condition-Swapping (`L1`)**: **`0 / 52` (`0.00%`)**
- **Undisclosed Same-Condition Shared-Control Reuse (`L2`)**: **`1 / 52` (`1.92%`)**
- **Benign CV Artifacts Cleared Visually**: **`48 / 49`** evidence plates (`100%` inspected at high resolution)

## 4. Detailed Finding (`L2` — NOT `L1` Fabrication)

### `YULIN_LI_IMG_01` — Undisclosed Same-Condition Shared-Control Reuse (`L2`)
- **Paper**: *Complement C3a signaling facilitates skeletal muscle regeneration by regulating monocyte function and trafficking.* (*Nature Communications*, 2017)
- **Identifiers**: `PMC5727192` | PMID `29233958` | DOI `10.1038/s41467-017-01526-z` (ORCID-verified; coauthor Jie Du)
- **Live Status**: Not retracted, no Expression of Concern, no published correction (checked via EuropePMC & Crossref).
- **Panels Compared**:
  - **Panel A**: Fig. 2a (p. 3) — `WT, CTX 0 day` (WGA green + DAPI blue)
  - **Panel B**: Fig. 3a (p. 4) — `WT, CTX 0 day` (WGA green channel only, DAPI removed, ~1.17× crop/rescale)
- **Quantitative Match**: `138 / 150` ORB RANSAC inliers, `NCC = 0.653` (depressed only by the removed DAPI blue channel), `dHash = 7`, `scale = 1.171`, `rot = 0.0°`.
- **Visual Verification Evidence**:
  - Side-by-side & aligned R/G overlay plate: `plates/cand_12_intra_paper_PMC5727192_PMC5727192.jpg`
  - Native PDF page 3 (Fig. 2a + caption): `plates/verify_PMC5727192_p3.jpg`
  - Native PDF page 4 (Fig. 3a + caption): `plates/verify_PMC5727192_p4.jpg`
- **Fair Attribution & Assessment**: Both panels are identically labeled **`WT, CTX 0 day`** (same baseline uninjured control group; Fig. 2b and Fig. 3b both report mean WT 0-day myofiber CSA ≈ 1,600 μm²). There is **no** swapping across genotypes or timepoints. However, neither figure caption discloses that the representative `WT, CTX 0 day` image in Fig. 3a reuses the green channel of Fig. 2a. Accordingly, this is classified fairly as **`L2` (minor editorial disclosure / shared-control reuse)** and **not** `L1` fabrication.

## 5. Key Cleared Candidates (Notable Benign Controls)
- `cand_01`–`cand_08`: Journal mastheads/logos (*Advanced Science* "A", *RCM* heart logo, CC-BY badge, *Frontiers* gradient banner).
- `cand_09`–`cand_11`, `cand_18`, `cand_20`, `cand_37`, `cm_02`, `cm_05`, `cm_07`: Distinct bar charts / statistical brackets sharing similar axis geometry.
- `cand_13`, `cand_17`, `cand_21`, `cand_23`, `cand_25`: Distinct flow cytometry dot plots within standardized gating boxes (`PMC11358155`).
- `cand_14`, `cand_16`, `cand_19`, `cand_22`, `cand_26`, `cand_32`, `cand_33`, `cm_08`, `cm_10`: Multi-panel IF layouts matched on white grid lines/headers; fluorescence cell patterns are distinct.
- `cand_15`: Legitimate scRNA-seq UMAP cluster vs highlighted-subset display (`PMC11358155`).
- `cand_30`, `cand_31`, `cand_34`, `cand_35`, `cand_36`, `cm_06`: Legitimate split-channel vs merged/brightfield views within the same figure.
- `cm_09` (`PMC11358155`, *Nature Cardiovascular Research* 2024, Extended Data Fig. 8g): Verified at native DPI (`plates/verify_PMC11358155_p26_bot.jpg`); `WT Sham` and `ATF3-CKO Sham` CD31 vessel rings and DAPI fields are distinct.
- `cm_12` (`PMC11829982`, *Nature Communications* 2025): Periodic Western blot lanes across a single gel; each lane exhibits unique band curvature and speckling.
