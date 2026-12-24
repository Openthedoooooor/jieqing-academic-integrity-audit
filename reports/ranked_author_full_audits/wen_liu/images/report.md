# Full-Career Legal OA Image Forensics Audit — Wen Liu (刘文)

- **Author:** Wen Liu (刘文) — ORCID `0000-0003-3434-4162`
- **Institution:** School of Pharmaceutical Sciences / State Key Laboratory of Cellular Stress Biology, Xiamen University (厦门大学药学院)
- **Career Span Audited:** 2010–2026 (including UCSD Rosenfeld lab period)
- **Date (UTC):** 2026-12-24
- **Legal OA Compliance:** Strictly AWS S3 `pmc-oa-opendata` public HTTPS bucket + direct HTTP-200 OA publisher PDFs. Zero paywall/403/Cloudflare bypass.

## 1. Coverage & Disambiguation Summary

| Metric | Count |
| --- | ---: |
| `career_total` (verified exact `Wen Liu`) | **87** |
| Rejected homonyms (OpenAlex/PubMed/XMU-Med/Wen\* Liu) | **133** |
| `pmcid_count` | **74** |
| Legal OA papers harvested (`29` native S3 figure sets + `28` PDFs) | **57** |
| `oa_image_papers_scanned` | **56** |
| `total_figures_screened` (atomic sub-panels) | **3,213** |
| `unverifiable_paywalled` | **30** |
| Retracted / already-corrected papers (FP-9) | **0** |
| **Confirmed visual duplications / splices (0% FP)** | **0** |
| Cross-paper genuine duplications | **0** |

> **Disambiguation note:** OpenAlex ID `A5100320351` merged multiple unrelated Chinese authors named "Wen Liu". Strict affiliation checks removed 122 unrelated papers, plus 1 Xiamen University Medical College 2008 quantum-dot paper, plus 10 late-purged non-exact `Wen* Liu` entries (`Wenjie Liu`, `Wensheng Liu`, `Wende Liu`, including `PMC8167654` and `PMC6670124`).

## 2. Screening Pipeline & False-Positive Enforcement

1. **Extraction & Splitting:** Lossless native raster extraction (`pymupdf` + S3 figure images) followed by recursive white/black gutter compound sub-panel splitting (`3,213` atomic sub-panels from `56` verified OA papers).
2. **Geometric Verification:** Pre-filtered tiny icons, thin-line plots, and sparse charts/diagrams (`FP-8`), then ran intra-paper and cross-paper exact pixel SHA-256 + 64-bit dHash LSH + mean RootSIFT retrieval followed by `RootSIFT + USAC_MAGSAC/RANSAC + Pearson NCC + high-pass residual NCC` across `orig`, `hflip`, and `rot90/180/270` with self-overlap suppression (`IoA >= 0.35`).
3. **Visual Inspection:** Rendered **28** diverse 300-DPI side-by-side comparison plates with Inferno `|A-warp(B)| × 3` diffmaps (`< 3 MB` total), retained **27** verified Wen Liu plates after purging 2 homonym plates (`C06`, `C13`), and visually inspected every plate directly.

## 3. Final Verdict & Key Acquittals

**Verdict: `NO_CONFIRMED_IMAGE_DUPLICATIONS_IN_LEGAL_OA_CORPUS` (0 confirmed duplications, 0% FP).**

- **Cross-paper hits (`C04`, `C05`):** Both matched the shared **Ivyspring** publisher emblem on Page 1 of *Int. J. Biol. Sci.* / *Theranostics* PDFs (`NCC = 1.000`, `FP-8` acquitted).
- **Non-`orig` orientation hits (`C01`, `C02`, `C03`):**
  - `C01` & `C03` (`PMC7403662`, *EMBO Reports* 2020): split-channel fluorescence overlays of the exact same cells (single grayscale channel vs merged green/red; PDF CTM orientation explains `hflip`, `FP-8` acquitted).
  - `C02` (`PMC10786316`, *PNAS* 2024): matched rotated y-axis text `"Relative mRNA level"` (`FP-8` acquitted).
- **Zoomed Western-blot deep-check (`C18`, `PMC6643226`, *Int. J. Biol. Sci.* 2019, `PMID 31360115`, Wen Liu co-corresponding):** `KLF5`, `c-MYC`, `FGFBP`, and `p21` blots are clearly distinct. A dedicated zoomed 300-DPI Inferno diffmap (`plates/C18_ZOOM_GAPDH_PMC6643226.jpg`) confirmed the two saturated `GAPDH` loading-control strips are **distinct blots** with independent vertical band-edge shifts across all 6 lanes (`raw NCC = 0.8947`, `HP_NCC = 0.3224`).
- **Remaining plates (`C07`–`C12`, `C14`–`C17`, `C19`–`C28`):** All acquitted under `FP-8` (repeated legends, bar-chart/stacked-bar templates, exon-skipping schematic icons, graphical-abstract mirror `fx1` vs `gr10`, split-channel IF overlays, and visually distinct Western blots/microscopy sharing label layouts).

## 4. Limitations

- **30** papers (`34.5%` of the 87-paper disambiguated career corpus) were paywalled or lacked legal OA raster full-text/figures and are classified as `unverifiable_paywalled`.
- Zero owner PII, SSH hostnames/ports/usernames, or raw PDFs are stored in this deliverable directory.
