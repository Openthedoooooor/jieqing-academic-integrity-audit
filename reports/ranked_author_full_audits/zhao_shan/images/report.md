# Modality 3: Legal OA Image Forensics — Rank 88: Zhao Shan (单昭)

- **ORCID**: `0000-0001-5064-1023`
- **OpenAlex**: `A5077703539`
- **Institution**: Center for Life Sciences, School of Life Sciences / Yunnan Key Laboratory of Cell Metabolism and Diseases, Yunnan University (earlier career: Department of Anesthesiology, McGovern Medical School, UTHealth Houston)
- **Audit Date (UTC)**: `2026-12-24`
- **Overall Verdict**: **CLEAN** — **0 confirmed image duplications, 0 confirmed cross-paper misconduct duplications, 0 confirmed splices, 0 retracted papers / 0 errata** across **12 scanned OA papers (1,080 panels, 612 continuous-tone)**. One transparent, benign cross-paper author-response rebuttal overlap (`shared_with_bin_qi = false`) and three benign intra-paper overlaps (schematic diagrams / zoomed inset) were documented.

---

## 1. Corpus Disambiguation & Clean Denominators

| Metric | Count |
|---|---:|
| Canonical verified works | 16 |
| Works with PMCID (probed in AWS S3 `pmc-oa-opendata`) | 14 |
| Works without PMCID (skipped; no paywall/403 bypass) | 2 |
| S3 `v1` prefix found / files downloaded | 14 / 13 (128 files) |
| S3 empty (`PMC13684463`, bioRxiv) | 1 |
| Vector-only review PDF with 0 extractable rasters (`PMC7180226`) | 1 |
| **OA papers scanned with panels** | **12** (6 shared w/ Bin Qi, 6 independent) |
| **Total extracted sub-panels** | **1,080** (592 shared w/ Bin Qi, 488 independent) |
| Continuous-tone panels / RootSIFT-indexed panels | 612 / 1,062 |
| Hflip RootSIFT continuous-tone panels | 591 |
| Exact pixel SHA-256 duplicate pairs | 0 |
| Intra-paper pairs checked / raw hits / cont-tone hits | 62,456 / 1,879 / 590 |
| Intra-paper hflip / rotated cont-tone hits | 2 / 18 |
| Cross-paper BoVW top-K pairs checked / raw hits / cont-tone hits | 2,000 / 19 / 8 |
| **300-DPI evidence plates generated & visually inspected** | **38** (2.85 MB) |
| **Confirmed misconduct duplications / splices / retractions** | **0 / 0 / 0** |

> **Live Errata / Retractions**: Checked PubMed XML `CommentsCorrectionsList` for all 15 verified Zhao Shan PMIDs: **0 retractions, 0 expressions of concern, 0 errata**. (The *Nat Aging* 2025 erratum pair PMID `40931112`/`41125944` returned by the Yunnan affiliation query did **not** include Zhao Shan and was excluded as a homonym.)

---

## 2. Shared-Lab Guardrail (`shared_with_bin_qi`)

| PMCID | Year | Journal | Zhao Shan Role | `shared_with_bin_qi` | Bin Qi Role | Mode | Panels |
|---|---:|---|---|---:|---|---|---:|
| `PMC13845084` | 2026 | EMBO Molecular Medicine | last | `true` | penultimate | `s3_pdf` | 183 |
| `PMC13707374` | 2026 | eLife | last | `false` | — | `s3_pdf` | 171 |
| `PMC13684463` | 2026 | bioRxiv | penultimate | `true` | last | `s3_empty` | 0 |
| `PMC13309125` | 2026 | eLife | last | `false` | — | `s3_figures` | 113 |
| `PMC13211875` | 2026 | eLife | last | `false` | — | `s3_figures` | 102 |
| `PMC12956088` | 2026 | PLoS Biology | last | `true` | penultimate | `s3_figures` | 154 |
| `PMC12494379` | 2025 | eLife | penultimate | `true` | last | `s3_figures` | 92 |
| `PMC12462476` | 2025 | Nature Communications | middle | `true` | last | `s3_figures` | 56 |
| `PMC11618335` | 2024 | Nature Communications | penultimate | `true` | last | `s3_figures` | 54 |
| `PMC11458176` | 2024 | eLife | last | `true` | penultimate | `s3_figures` | 53 |
| `PMC9895469` | 2023 | Cell Regeneration (review) | last | `false` | — | `s3_figures` | 3 |
| `PMC9847341` | 2023 | Antibody Therapeutics | middle | `false` | — | `s3_figures` | 43 |
| `PMC8233036` | 2021 | eLife | first | `false` | — | `s3_figures` | 56 |
| `PMC7180226` | 2020 | Frontiers in Immunology (review) | first | `false` | — | `s3_pdf_vector_only` | 0 |

---

## 3. Visual Inspection Gate Outcomes (38 / 38 Plates Inspected at High Resolution)

Every generated evidence plate (all 8 cross-paper continuous-tone hits, both hflip hits, top 8 rotated hits, top 8 independent intra-paper hits, top 8 shared intra-paper hits, and top 4 high-pass NCC hits) was visually inspected at high resolution.

1. **`BENIGN_CROSS_PAPER_AUTHOR_RESPONSE_REBUTTAL` (1 plate — `shared_with_bin_qi = false`)**:
   - `plates/plate_cross_01_PMC13211875_PMC13309125.jpg` (`inl=47`, `wNCC=+0.911`, `wHP=+0.414`, `ov=0.77`):
     - `PMC13211875` (`elife-109206-sa3-fig3.jpg`, **peer-review author-response file**, Zhao Shan last author) vs `PMC13309125` (`elife-107023-fig7.jpg`, main Figure 7, Zhao Shan last author).
     - Exact same `WT` / `Chi3l1-/-` / `Chi3l1-/- + rChi3l1` TIM4/2-NBDG/DAPI fluorescence microscopy panel and glucose uptake scatter plot. Because `sa3-fig3.jpg` is an **author-response rebuttal figure**, this represents transparent peer-review sharing of related sister-manuscript data rather than concealed duplication.
2. **`BENIGN_SCHEMATIC_DIAGRAM` (2 plates — `shared_with_bin_qi = false`)**:
   - `plates/plate_intra_ind_01_PMC13707374_PMC13707374.jpg` & `plates/plate_intra_ind_02_PMC13707374_PMC13707374.jpg`: Repeated hepatic lobule schematic (CV/Mid/PV) across summary figures in the same eLife PDF.
3. **`BENIGN_ZOOMED_INSET` (1 plate — `shared_with_bin_qi = false`)**:
   - `plates/plate_intra_ind_04_PMC13707374_PMC13707374.jpg` (`wNCC=+0.972`, `wHP=+0.934`, `ov=1.00`): High-magnification inset of the exact same central vein IHC field on PDF page 11 (`p11_x412` vs `p11_x414`).
4. **`FP_VISUAL` (34 plates)**:
   - All remaining cross-paper hits (7), both hflip hits (2), all rotated hits (8), and all remaining intra-paper hits (17) were verified false positives driven by matching text labels (`Ctrl IgG`, `Normal`, `Patient`, `Control RNAi`), GraphPad bar/scatter plot axes, significance brackets (`****`), or repeated layout templates across distinct microscopy/blot fields.
