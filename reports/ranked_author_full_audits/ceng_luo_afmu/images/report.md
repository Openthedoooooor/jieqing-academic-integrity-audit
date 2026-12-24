# Modality 3 Image Forensics Report — Ceng Luo (`罗层`, AFMU/FMMU)

- **Rank**: `148` (`overall_rank 150`)
- **Canonical Identity**: Ceng Luo (`罗层`), Air Force Medical University (AFMU / Fourth Military Medical University, Xi'an — Dept. of Neurobiology; incl. Heidelberg University neurobiology era)
- **ORCID**: `0000-0003-3742-7713` | **OpenAlex**: `A5020886964`
- **Seeds**: `10.1038/s12276-026-01857-2` (`PMC13737150`, harvested & CLEAN) | `10.1038/s41467-022-28429-y` (`PMC8821657`, no S3 OA image package)
- **Final Modality 3 Verdict**: **CLEAN (`0` confirmed image duplications or manipulations; `0` evidence plates retained; `0%` false-positive rate enforced)**

## 1. Homonym Firewall & Full-Career OA Corpus

| Metric | Count |
|---|---:|
| PubMed candidate PMIDs (ORCID + exact name + AFMU/FMMU + Heidelberg neuro + seeds) | 95 |
| Purged homonyms (`C. Luo` outside AFMU/FMMU/Heidelberg neurobiology) | 30 |
| Accepted papers (1998–2026) | 65 |
| — AFMU/FMMU era | 52 |
| — Heidelberg era | 5 |
| — Both / transitional | 8 |
| Accepted papers with PMCID (incl. 1 Correction notice `PMC10602978`) | 40 |
| Accepted research PMCIDs targeted for AWS S3 harvest | 39 |

*(Note: OpenAlex `/works` returned HTTP 429 during harvest; corpus construction relied on complete PubMed E-utilities XML + EuropePMC REST metadata with zero rate-limit loss.)*

## 2. Legal OA Image Harvest (AWS S3 `pmc-oa-opendata`)

- **Harvest source**: `https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={PMCID}.` (NCBI legacy `oa.fcgi` returned 404; zero anti-bot/Cloudflare bypass used).
- **Papers harvested with native-DPI figures**: **29 / 39** (`2` XML-only without S3 images; `8` without S3 OA package).
- **Total native-DPI figure images downloaded**: **240**
- **XML-verified authorship roles (29 harvested papers)**:
  - `first`: 1
  - `co_first`: 1
  - `corresponding_last`: 9
  - `corresponding_middle`: 8
  - `last` (unconfirmed corresponding): 1
  - `middle`: 9
  - *(19 / 29 downloaded OA papers are lead/corresponding roles)*

## 3. 2-Stage CV Pipeline Summary (R2)

| Stage / Metric | Value |
|---|---:|
| Full figures indexed | 198 |
| Segmented sub-panels indexed | 1,115 |
| Stage 1: D4 perceptual hash hits (`dist <= 5`, within + cross-paper) | 511 |
| Stage 2A: D4 dHash + NCC verified (`NCC >= 0.88`) | 4 |
| Stage 2B: Within-paper full-figure ORB + RANSAC (`inliers >= 18`) | 30 |
| Unique figure pairs flagged across both stages | 31 |
| Compact side-by-side + 4x CLAHE + Inferno diffmap plates generated | 25 |
| Mandatory high-res local visual inspections (`read_file`, `high`) | 11 |
| **Confirmed image duplications / manipulations** | **0** |
| Runtime on R2 (`OMP_NUM_THREADS=4`, `OPENBLAS_NUM_THREADS=4`) | 56.5 s |

## 4. Visual Inspection Summary (0% FP Gate)

Every strong CV candidate (`NCC >= 0.80`, `inliers >= 30`, or biological micrograph pair) was visually inspected at high resolution via `read_file`:

1. **`PMC12404743` (2025, middle) — Fig. 11 vs Graphical Abstract** (`NCC=0.9992`, `inliers=634`): **CLEAN / FP** — identical schematic model (`RA/RARB/LAMB1/CYP26`) exported as both Figure 11 and Graphical Abstract asset.
2. **`PMC11786554` (2025, corresponding_middle) — MOESM5 vs MOESM6** (`NCC=0.9121`, `dHash=3`): **CLEAN / FP** — distinct line/heatmap curves sharing identical axis template.
3. **`PMC7685578` (2020, corresponding_middle) — Fig. 2 vs Fig. 3** (`NCC=0.8657`, `inliers=66`): **CLEAN / FP** — distinct DRG vs spinal dorsal horn immunofluorescence micrographs sharing identical 4-column layout.
4. **`PMC7685578` (2020, corresponding_middle) — Fig. 5 vs Fig. 6** (`NCC=0.4959`, `inliers=58`): **CLEAN / FP** — legitimately reused experimental workflow schematic (SNS-Cre / spinal cord slice confocal setup).
5. **`PMC6009081` (2018, middle) — Fig. 3 vs Fig. 4** (`NCC=0.8868`, `inliers=43`): **CLEAN / FP** — distinct staining panels (VGLUT2/**SYN1** vs VGLUT2/**MAP2**) sharing grid layout.
6. **`PMC6009081` (2018, middle) — Fig. 2 vs Fig. 7** (`NCC=0.6844`, `inliers=35`): **CLEAN / FP** — shared y-axis label typo (`"Reletive protein expression"`) and normalized control bar.
7. **`PMC4644553` (2015, corresponding_last) — Fig. 5 vs Fig. 6** (`NCC=0.8348`, `inliers=31`): **CLEAN / FP** — acute (`0–24 h`) vs repeated (`1–21 d`) behavioral time-course charts sharing template.
8. **`PMC10245038` (2023, middle) — Fig. 4 vs Fig. 6** (`NCC=0.5527`, `inliers=22`, `flipH`): **CLEAN / FP** — distinct dendritic spine reconstructions and Sholl curves sharing graphic template.
9. **`PMC3650247`, `PMC13335541`, `PMC11786554` (rotated/axis hits)**: **CLEAN / FP** — bar-chart legends and rotated axis/text spurious keypoint matches.

The remaining 20 low-score pairs (`NCC` 0.05–0.79) were triaged as PLoS tables (`t001–t004`), CatWalk gait diagrams, volcano plots, and schematics with zero visual duplication.

## 5. Published Errata & Retractions Check

- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Already-published Corrections**: `1` — `PMC10602978` (`PMID: 37639184`, `10.1007/s12264-023-01105-x`, *Neurosci Bull.* 2023 Nov;39(11):1747–1748), a published correction for `PMC10603013` (`PMID: 37523099`, `10.1007/s12264-023-01083-0`). Excluded from new findings per `0%` FP / already-corrected protocol.
