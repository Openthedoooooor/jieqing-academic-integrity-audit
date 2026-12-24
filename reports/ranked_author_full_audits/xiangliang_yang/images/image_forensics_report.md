# Modality 3: Legal OA Image Forensics — Rank 77: Xiangliang Yang (杨祥良)

- **Institution**: College of Life Science and Technology, Huazhong University of Science and Technology (HUST), Wuhan, China
- **Identifiers**: ORCID `0000-0003-0683-8763` | OpenAlex `A5029849389`
- **Modality**: 2-Stage D4-Invariant pHash + Native-DPI SIFT/RANSAC/NCC Verification + Mandatory Visual `read_file` Gate (`MediaResolution="high"`)
- **Legal OA Source**: NIH/NLM PMC Open Data AWS S3 (`pmc-oa-opendata.s3.amazonaws.com`)

## 1. Exact Clean Denominators

| Stage / Metric | Count |
|---|---:|
| ORCID works (`orcid_dois`) | 471 (`403`) |
| EuropePMC unique fetched | 412 |
| EuropePMC homonyms purged | 10 |
| Disambiguated total corpus | 509 |
| Corpus with PMCID (`2009–2026`) | 112 |
| Papers with legal S3 OA full-res figures | **105** |
| Papers not in S3 OA assets | 7 |
| Raw full-res figures downloaded | **816** |
| Atomic sub-panels extracted | **5,396** |
| Clean non-flat sub-panels indexed | **5,394** |
| Stage 1 D4 cross-paper candidates | 280 |
| Stage 1 D4 intra-paper candidates | 238 |
| Stage 2 native-DPI pairs verified | **518** (100%) |
| Stage 2 cross-paper native hits | 8 |
| Stage 2 intra-paper native hits | 107 |
| Evidence plates rendered & visually inspected (Wave 1 + Wave 2 + Context + L1 plate) | **45** |
| **Visually confirmed L1 duplications (unretracted)** | **1** (`1/105 = 0.95%` OA papers) |
| **Visually confirmed L2 duplications** | **0** |
| Visually ruled benign FPs / schematic / erratum / single-channel pairs | 41 |

## 2. Verified L1 Finding (Priority Investigation)

### `L1` — `PMC5823071` | *International Journal of Nanomedicine* (2018)
- **Title**: *Polyaspartic acid-anchored mesoporous silica nanoparticles for pH-responsive doxorubicin release*
- **Identifiers**: DOI `10.2147/ijn.s146955` | PMID `29497295` | PMCID `PMC5823071`
- **Live Status**: **Unretracted**, **no erratum, corrigendum, or retraction** (verified via live EuropePMC API and Crossref API `updated-by: null`, `update-to: null`).
- **Authorship Role**: `[7/7]` Last / Senior Author (`Xiangliang Yang`; authors: Abdul Hakeem, Fouzia Zahid, Guiting Zhan, Ping Yi, Hai Yang, Lu Gan, Xiangliang Yang).
- **Affected Figure**: **Figure S2** (`ijn-13-1029s2.tif`), a 4×4 matrix of DOX concentration (`1, 2, 3, 4 µg/mL`) × incubation time (`1, 2, 4, 6 h`).
- **Duplicated Panels**:
  - **Panel A** (`bbox: [514, 794, 402, 334]`): **Row 3 (`4 h`), Column 2 (`2 µg/mL` DOX)**
  - **Panel B** (`bbox: [97, 1143, 401, 334]`): **Row 4 (`6 h`), Column 1 (`1 µg/mL` DOX)**
- **Quantitative CV Metrics**: `D4 = id`, direct `NCC = 0.9353`, `warped_ncc = 0.9057`, `SIFT inliers = 35/37` (initial `35/35` at ratio `0.72`), affine shift `tx = -0.92 px`, `ty = -1.90 px`.
- **Visual Assessment**: Sub-cellular match across 10+ red fluorescent cells (including identical ring-shaped cells, bright crescent cell at top-right, left-edge cell, bright dot adjacent to the bottom-left scale bar, and bottom-right doublet) representing two distinct `(time, concentration)` experimental conditions. Cyan/Red overlay collapses to neutral grayscale; 4× Inferno diffmap is predominantly dark outside minor compression and sub-pixel shift edges.
- **Evidence Plates**:
  - Annotated 4×4 Context + Overlay + Diffmap: `plates/EVIDENCE_L1_XY33_PMC5823071_ijn13_1029s2.jpg`
  - Raw Wave-2 Comparison Plate: `plates/XY_33_intra2_PMC5823071_ci40.jpg`
  - Full Parent Context Figure: `plates/CONTEXT_XY33_PMC5823071_s2.jpg`

*(Calibrated note: Without raw microscope acquisition files and author explanations, this establishes a reproducible image-duplication anomaly warranting priority investigation.)*

## 3. Notable Benign / Prior-Notice Exclusions Inspected

- **`XY_01`** (`PMC12714758`, 2025 *Nat Commun* Review vs `PMC10015032`, 2023 *Nat Commun*): Same lab's schematic cartoon (`RES-Blockade`) reproduced/adapted inside a 2025 review article — benign.
- **`XY_02` & `XY_07`** (`PMC8825593`, 2022 *Theranostics* Erratum `10.7150/thno.70279` vs `PMC7069090`, 2020 *Theranostics* `10.7150/thno.39507`): Republished bar charts in published erratum notice — benign prior erratum pair.
- **`XY_30`** (`PMC4356700`, 2015 *Int J Nanomedicine*, Fig. 8): Verified against full parent figure (`plates/CONTEXT_XY30_PMC4356700_Fig8.jpg`) as single-channel `DAPI` vs `Merge` of the same field — benign.
- **Other prior corrections flagged in corpus (not counted as new hits)**:
  - `10.1038/s41551-021-00694-0` (2021 Author Correction, *Nature Biomedical Engineering*)
  - `10.1038/s41551-026-01752-1` (2026 Author Correction, *Nature Biomedical Engineering*)
  - `10.7150/thno.70279` / `PMC8825593` (2022 Erratum, *Theranostics*)
- **Clean Baseline**: **104/105 (99.0%)** legally harvested OA papers showed no visually confirmed image duplication under this 2-stage D4 pHash + native-DPI SIFT/NCC screening protocol.
