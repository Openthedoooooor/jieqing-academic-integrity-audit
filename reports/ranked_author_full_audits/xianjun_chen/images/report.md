# Rank 91: Xianjun Chen (陈显军, ECUST) — Modality 3 Legal OA Image Forensics Report

- **Target**: Xianjun Chen (`陈显军`, East China University of Science and Technology / ECUST)
- **Anchors**: ORCID `0000-0002-8475-332X`, OpenAlex `A5089562099`
- **Seeds**: `10.1038/s41467-023-37830-0` (`PMC10105765`, screened), `10.1038/s41592-026-03061-6` (Nature OA HTTP-200, screened)
- **Overall Verdict**: **CLEAN (`0` confirmed cross-condition raster duplications across 25 screened OA papers / 153 figures / 719 panels / 24 visually verified plates)**

## 1. Clean Denominators & R86 Yi Yang Collaboration Split

| Metric | Total | `shared_with_R86_Yi_Yang` | `independent` |
|---|---:|---:|---:|
| Disambiguated research/review papers (exact-DOI verified) | 60 | 58 | 2 |
| Verified exact-DOI PMCIDs (NCBI idconv + EuropePMC) | 21 | 20 | 1 |
| Legally harvested OA papers screened | **25** | **24** | **1** |
| Raw figures extracted (S3 `pmc-oa-opendata` + Nature OA HTTP-200) | **153** | 147 | 6 |
| Atomic sub-panels screened (excluding charts/text) | **719** | 686 | 33 |
| Stage 1 D4 high-pass candidate pairs | 207 | — | — |
| Stage 2 native-DPI verified candidates | 65 | — | — |
| Top candidate plates rendered & visually inspected locally (`high` res) | **24** | — | — |
| **Confirmed image duplications** | **0** | **0** | **0** |

> Note: Five older/paywalled PMCID papers (`PMC4427571`, `PMC5129885`, `PMC7323873`, `PMC7393259`, `PMC10560847`) were not present in the public AWS S3 `pmc-oa-opendata` bucket and had no legal HTTP-200 OA figure endpoint, so they are transparently excluded from the screened denominator. Earlier fuzzy-matched DOI/PMCID mismatches from an upstream career export were caught and purged via live exact-DOI NCBI `idconv` + EuropePMC verification.

## 2. Visual Verification Gate Summary (24/24 Plates Inspected Locally)

All 24 shortlisted plates (`plates/verify_01.jpg`–`plates/verify_24.jpg`, covering all 14 cross-paper hits, all 7 intra-paper diff-fig hits, and top 3 intra-paper same-fig hits) were inspected directly using `read_file` at `MediaResolution="high"`:

- **14 cross-paper candidates (`verify_01`–`verify_14`)**: 14/14 **BENIGN CV FPs** (unrelated microscopy/montages/bar charts/spectra matched on dark backgrounds, white montage gridlines, or frame borders).
- **7 intra-paper diff-fig candidates (`verify_15`–`verify_21`)**:
  - `verify_15`–`verify_17`: Standard *RSC Advances* Graphical Abstract reuse of Fig. 1 (`PMC9077360`).
  - `verify_18`–`verify_20`: Repeated plasmid construct / RNA secondary-structure vector schematics (`PMC10029753`, `PMC11511665`).
  - `verify_21`: Distinct experiments (`Clivia/Corn` in ESM Fig. 13b vs `Clivia/Broccoli` in Fig. 5e, `PMC11511665`), different cell fields matched on black gridlines.
- **Top 3 intra-paper same-fig candidates (`verify_22`–`verify_24`)**:
  - `verify_22`: Distinct `Broccoli-DFHBI-1T` vs `Corn-DFHO` fluorescence fields (`10.1038/s41587-019-0249-1` Fig. 1f).
  - `verify_23`: Repeated plasmid schematic within Fig. 3 (`PMC10029753`).
  - `verify_24`: Distinct quantitative heatmaps (`SD2` vs `SD17` with different intensity scales, `PMC7102963` Fig. 3D).

## 3. Existing Notice Context

- One Author Correction notice (`10.1038/s41589-025-01892-6`, 2025) was separated during corpus discovery (associated with *Nat Chem Biol* 2024 `10.1038/s41589-024-01633-1` / `PMC11511665`). All 17 figures (75 panels) of `PMC11511665` were screened with 0 confirmed raster duplications.

## 4. Methodology & Hygiene

- Compute executed strictly on R2 (`OMP_NUM_THREADS=4`, 4 harvest workers).
- Legal OA sources only: AWS S3 `pmc-oa-opendata.s3.amazonaws.com` and HTTP-200 Nature OA `media.springernature.com` URLs (zero CAPTCHA/Cloudflare/paywall bypass).
- Compact outputs and 24 verification plates synced locally; bulky raw figures/PDFs/panels cleaned from R2.
- Hygiene verified: `0` remote filesystem path leaks and `0` raw email addresses in deliverable files.
