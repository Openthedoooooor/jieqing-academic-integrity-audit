# Full-Career Legal OA Image Forensics Audit — Yufeng Zhang (张玉峰)

- **Rank / Batch:** Rank #21 (Batch 5)
- **Institution:** School and Hospital of Stomatology, Wuhan University
- **ORCID:** `0000-0001-8702-5291`
- **Overall Image Forensics Verdict:** **`CLEAN_NO_UNACKNOWLEDGED_DUPLICATION_FOUND`** (`0` confirmed unacknowledged image duplications across 64 legally accessible OA papers; `16/16` curated 300-DPI Inferno diffmap plates visually inspected)

## 1. Strict Disambiguation & Corpus Scope

- OpenAlex author profile `A5100459676` (`559` works) conflates multiple homonymous researchers across unrelated institutions (e.g., Capital Medical University, Sichuan University, Dalian University of Technology, Boston College). We strictly filtered the corpus using **exact ORCID `0000-0001-8702-5291`** and/or **exact name + Wuhan University Stomatology/Dental/Oral affiliation**, producing **`245` unique DOI papers** (`2006–2026`):
  - `exact_name_whu_stomat_pubmed`: `114`
  - `exact_orcid_pubmed`: `106`
  - `exact_orcid_openalex`: `25`
- All **4 previously flagged priority DOIs** are included, harvested, and scanned:
  - `10.1038/s41368-023-00225-4` (`PMC10192316`) — harvested & scanned (`P14`: benign inset zoom)
  - `10.1038/s41368-023-00270-z` (`PMC10902347`) — harvested & scanned (`P15`: benign grid-layout template)
  - `10.1038/s41368-026-00443-6` (`PMC13187029`) — harvested & scanned (`0` candidate hits)
  - `10.1038/s41467-020-18267-1` (`PMC7479592`) — harvested & scanned (`P16`: benign SEM vs fluorescence grid template)

## 2. Legal OA Harvest & Automated Screening Pipeline

- **OA Candidates Identified:** `82` (PMCID or direct OA PDF URL)
- **Harvested Legally:** `64` papers via direct AWS S3 `pmc-oa-opendata` (`pmc_s3_direct`)
  - `http_403` respected (never bypassed): `8`
  - `not_in_pmc_s3`: `6`
  - `pdf_error`: `3`, `s3_error`: `1`
- **Extraction:** `389` informative figures → `1,814` atomic sub-panels (`1,811` with `>= 12` RootSIFT keypoints across `62` papers)
- **Matching Scope:**
  - Exhaustive intra-paper RootSIFT + RANSAC affine + NCC/grad-NCC (`IoA >= 0.35` self-overlap suppression): **`57,141` pairs** (`1,096` raw hits)
  - BoVW intra-paper rotation/hflip pass: **`600` pairs** (`0` hits)
  - BoVW top-K cross-paper pass (`K = 2,000`, `orig` + `hflip` + `rot90/180/270`): **`2,000` pairs** (`163` raw hits)
- **Deduplication:** Stripping graphical abstract mirrors (`ga1` vs `gr1`), Springer HTML previews (`Figa`/`Figb`), and published `Correction:`/`Erratum:` reprints yielded **`276` unique figure pairs**.

## 3. Published Corrections / Errata Identified in Corpus

Automated cross-paper screening independently matched three published Correction/Erratum notices against their original articles (plus one additional notice in corpus metadata):

1. `PMC13624250` (2026, *Nano-Micro Letters*) — `Correction:` to `PMC8187671` (2020, *Nano-Micro Letters*)
2. `PMC13683241` (2026, *IJMS*) — `Correction:` to `PMC5343867` (2017, *IJMS*)
3. `PMC8825593` (2022, *Theranostics*) — `Erratum:` to `PMC7069090` (2020, *Theranostics*)
4. `PMC12439465` — `Correction:`/`Erratum:` detected in corpus metadata

## 4. Visual Inspection Results (`16/16` Curated 300-DPI Plates, `4.10 MB`)

All 16 curated 300-DPI Inferno diffmap plates (`plates/P01–P16`) were visually inspected at high resolution:

| Plate | Pair | Transform | Inliers | NCC | gNCC | Verdict | Visual Basis |
|---|---|---|---:|---:|---:|---|---|
| `P01` | `PMC4890584` `srep26925-f3` (intra) | `orig` | 299/343 | 0.815 | 0.801 | `BENIGN_FALSE_POSITIVE` | Bar-chart template; distinct y-axes (`0–0.48` vs `0–0.24`) and heights |
| `P02` | `PMC5343867` `ijms-18-00331-g005` (intra) | `orig` | 196/300 | 0.942 | 0.894 | `BENIGN_FALSE_POSITIVE` | Bar-chart template; distinct gene heights & markers |
| `P03` | `PMC8060184` `Fig2` vs `Fig4` (intra) | `orig` | 206/277 | 0.837 | 0.859 | `BENIGN_FALSE_POSITIVE` | Forest-plot layout; distinct meta-analysis tables/CIs |
| `P04` | `PMC8187671` `Fig4` (intra) | `orig` | 193/229 | 0.881 | 0.875 | `BENIGN_FALSE_POSITIVE` | Line-plot template (`808 nm` vs `690 nm` GNCs) |
| `P05` | `PMC13679832` `pcbi.1014788.s012` (intra) | `orig` | 172/172 | 0.959 | 0.914 | `BENIGN_FALSE_POSITIVE` | Merged `OCN/OSX/DAPI` vs matching `DAPI` single-channel panel |
| `P06` | `PMC13679832` `pcbi.1014788.s005` (intra) | `orig` | 166/169 | 0.981 | 0.930 | `BENIGN_FALSE_POSITIVE` | Shared scRNA-seq UMAP embedding with different coloring |
| `P07` | `PMC13429674` `MOESM4_ESM` (intra) | `orig` | 167/194 | 0.826 | 0.663 | `BENIGN_FALSE_POSITIVE` | Grid template: `5 M` vs `2 M` micro-CT bones (distinct morphology) |
| `P08` | `PMC13429674` `MOESM7_ESM` (intra) | `orig` | 125/139 | 0.931 | 0.914 | `BENIGN_FALSE_POSITIVE` | Shared UMAP embedding with different marker expression |
| `P09` | `PMC8187671` `Fig4` vs `Fig7` (intra) | `rot270` | 143/166 | 0.949 | 0.503 | `BENIGN_SCHEMATIC` | Illustrative 3D nanosphere schematic reused across figures |
| `P10` | `PMC8187671` `Fig7` (intra) | `orig` | 117/134 | 0.945 | 0.761 | `BENIGN_SCHEMATIC` | Illustrative 3D nanosphere cargo-release state diagram |
| `P11` | `PMC13428090` vs `PMC7648315` (cross) | `orig` | 193/235 | 0.991 | 0.965 | `BENIGN_REVIEW_REPRODUCTION` | 2025 *Periodontology 2000* review reproducing 2020 PRF tube photo |
| `P12` | `PMC13428090` vs `PMC7648315` (cross) | `orig` | 136/168 | 0.995 | 0.913 | `BENIGN_REVIEW_REPRODUCTION` | 2025 *Periodontology 2000* review reproducing 2020 pipetting schematic |
| `P13` | `PMC13428090` vs `PMC7693325` (cross) | `orig` | 125/130 | 0.989 | 0.965 | `BENIGN_REVIEW_REPRODUCTION` | 2025 *Periodontology 2000* review reproducing 2020 H-PRF clot photo |
| `P14` | `PMC10192316` `Fig1` (flagged) | `orig` | 32/32 | 0.609 | 0.474 | `BENIGN_INSET_ZOOM` | Magnified inset (A) matching dashed box inside overview (B) |
| `P15` | `PMC10902347` `Fig3` (flagged) | `orig` | 14/19 | 0.797 | 0.720 | `BENIGN_FALSE_POSITIVE` | Grid template; distinct fluorescence tissue contours |
| `P16` | `PMC7479592` `Fig3` (flagged) | `rot180` | 27/53 | 0.715 | 0.270 | `BENIGN_FALSE_POSITIVE` | Grid template: SEM (A) vs fluorescence (B), low `gNCC` |

## 5. Limitations

- Scope is strictly limited to legally accessible OA articles (`64/245` unique DOIs); `8` OA PDF URLs returned HTTP `403` and were never bypassed.
- Cross-paper comparison used BoVW top-K retrieval (`K = 2,000`) rather than exhaustive all-vs-all.
- Standard journal copyright/caption attribution should be verified for the three reproduced figures in the 2025 *Periodontology 2000* review (`PMC13428090`).
