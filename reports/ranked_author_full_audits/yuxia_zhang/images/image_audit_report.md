# Modality 3: Legal OA Image Forensics — Yuxia Zhang (Rank 67, GWCMC)

- **Target Author**: Yuxia Zhang (Guangzhou Women and Children's Medical Center / Guangzhou Institute of Paediatrics)
- **ORCID Anchor**: `0000-0003-2715-0925` (verified employments: GWCMC, Walter and Eliza Hall Institute of Medical Research, University of Cambridge Dept. of Pathology)
- **Homonym Guardrail**: OpenAlex `A5101439500` contained unrelated homonym affiliations (e.g., Hunan Institute of Science and Technology, Inner Mongolia University, Jiangnan University) and was excluded from direct ingestion. All 30 PMC research papers were individually verified at the **JATS XML `<contrib>/<aff>` level** (`30/30` verified, `0` homonyms leaked; Fudan/Zhongshan nursing homonyms excluded).

## Exact Audit Denominators

| Metric | Count |
|---|---:|
| ORCID works / EuropePMC ORCID works | 27 / 25 |
| Expanded PMC research candidates (after homonym purge) | 30 |
| JATS XML-verified papers | **30 / 30** (0 excluded homonyms) |
| Existing PMC notices/corrections | 1 (`PMC11436375`, references-only Author Correction to `PMC11147776`) |
| Papers with legally accessible OA figures | **23** (22 with PDFs; 7 without downloadable figs) |
| High-res figures downloaded & indexed (RootSIFT) | **141** |
| Subpanels extracted | **633** |
| Figure pairs screened (intra-paper + cross-paper, orig + hflip) | **9,870** |
| Raw CV candidates (intra same-fig / intra cross-fig / cross-paper) | **30** (25 / 5 / 0) |
| Evidence plates rendered & visually inspected (`read_file` high-res) | **28 / 28** |
| Visually verified benign plates (0% FP gate) | **27 / 28** |
| **Visually verified Priority Investigation hits** | **1** (`PMC11303720`, Fig. 1E) |
| **Clean rate (papers with OA figures)** | **22 / 23 = 95.7% CLEAN** |

## Verified Priority Investigation Finding (1 Hit)

### 1. `PMC11303720` — *Nature Communications* (2024)
- **Bibliographic Lock (API/XML-verified)**: PMID `39107301` | DOI `10.1038/s41467-024-50878-w`
- **Title**: *Heterozygous de novo dominant negative mutation of REXO2 results in interferonopathy*
- **Author Role**: **Corresponding author** (`14/15`, ORCID `0000-0003-2715-0925` verified in XML)
- **Live Status**: **UNRETRACTED**, no erratum/corrigendum (`PubMed esummary references = []`)
- **Affected Panel**: **Fig. 1E** (`41467_2024_50878_Fig1_HTML.jpg`, 772 × 1217)
- **Observation**: The two parental Sanger sequencing chromatograms labeled as distinct individuals — **Father (left square, `WT/WT`)** and **Mother (right circle, `WT/WT`)** — across `REXO2` `Q131–T132–P133` (`CAGACTCCT`) are duplicated copies of the same chromatogram trace image, including identical peak heights, shapes, and low-amplitude baseline dye-noise ripples.
- **Quantitative Verification**:
  - **Initial RootSIFT screen**: `65` inliers, `HP-NCC = 0.7960`, `Raw-NCC = 0.8591`, `MAD = 8.07`
  - **Sub-pixel ECC alignment (peaks only, zero text headers)**: `shift = (-1.659, +0.007) px`, **`ECC = 0.9971`**, **`RGB-NCC = 0.9876`** (`B = 0.9857`, `G = 0.9884`, `R = 0.9885`), `MAD_all = 3.88 / 255`
  - **Baseline-only (instrument noise) correlation**: **`NCC = 0.9922`** (`MAD = 3.34 / 255`)
  - **Pixel agreement**: `64.7%` within `|d| <= 3`, `84.4%` within `<= 8`, `95.1%` within `<= 15`
- **Calibrated Interpretation**: Classified as **Priority Investigation** pending raw `.ab1` trace files and author response. While an inadvertent copy-paste/template error during figure assembly cannot be excluded without raw data, independent parental Sanger traces are the primary genetic evidence supporting *de novo* inheritance of `WT/c.394A>G (p.Thr132Ala)`.
- **Evidence Plates**:
  - `plates/plate_12_intra_same_fig_PMC11303720_vs_PMC11303720.jpg`
  - `plates/verify_PMC11303720_Fig1E_full.jpg`
  - `plates/verify_PMC11303720_Fig1E_subpx.jpg`

## Existing Notice Check (Non-Image)
- `PMC11436375` (PMID `39251802`, DOI `10.1038/s41590-024-01969-9`, *Nature Immunology* 2024): Author Correction to `PMC11147776` (`10.1038/s41590-024-01846-5`) adding two missing references (refs. 36 and 37). **Not an image correction.**

## Benign Triage Breakdown (27/28 Plates + 2 Sub-Threshold Ranks)
- **Duplicate S3 low-res vs `_lrg` files** (4): Plates 01–04 (`PMC7169892`)
- **Graphical abstract legitimate reuse** (1): Plate 05 (`PMC6281029`)
- **Same-FOV single channel vs Merge** (1): Plate 08 (`PMC5996926`)
- **3D structure WT vs mutant comparison** (1): Plate 09 (`PMC11147776`)
- **Repeated text labels, MSA rows, or axis ticks** (10): Plates 07, 10, 13, 14, 15, 19, 20, 22, 24, 26
- **Layout / plot-grid / `hflip` self-symmetry** (10): Plates 06, 11, 16, 17, 18, 21, 23, 25, 27, 28
- **Below plate cutoff** (2): Rank 29 (`PMC13011034`, `hflip`, `MAD = 41.1`), Rank 30 (`PMC12891528`, `hp_ncc = 0.15`)
