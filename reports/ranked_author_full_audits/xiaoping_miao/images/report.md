# Full-Career Legal OA Image Forensics Audit — Xiaoping Miao (缪小平)

> **Scope**: Wuhan University School of Public Health / formerly HUST Tongji School of Public Health / CAMS Cancer Genetics (`ORCID: 0000-0002-6818-9722`)  
> **Audit Date**: `2026-12-24`  
> **Access Policy**: Strictly legal Open Access only (AWS S3 `pmc-oa-opendata`; zero 403/Cloudflare/paywall bypass).  
> **Zero-FP Standard**: RootSIFT + RANSAC + Bio-HP-NCC (`orig` + `hflip` + rotation-invariant $D_4$, `IoA >= 0.35` self-overlap suppression) followed by mandatory visual inspection of Inferno diffmap plates (`read_file`) enforcing FP-8 & FP-9.

## 1. Executive Verdict

- **New Confirmed Image Duplications (`L1`)**: **`0 / 95` scanned OA papers (`0.0%`)**
- **New Qualified Image Anomalies (`L2`)**: **`0 / 95` scanned OA papers (`0.0%`)**
- **Visually Inspected Plates**: **`28 / 28` (`4.78 MB` total, `< 5 MB`)** — **all `28` rejected as benign under FP-8 & FP-9** (`0.0%` visual false positives)
- **Known Existing Journal Notices (outside new-hit count)**:
  - **`1` Retraction Notice**: `PMID 43155190` (*Nat Cancer* 2026, `10.1038/s43018-026-01317-w`, last author) retracting `PMID 40854986` (*Nat Cancer* 2025 Nov;6(11):1777-1799, `10.1038/s43018-025-01031-z`) — *"Characterization of cis-regulatory elements and functional variants in colorectal cancer using epigenomics and CRISPRi screenings"*. (PubMed record contains no abstract detailing the retraction reason.)
  - **`4` Errata/Corrigenda**: *Nat Immunol* 2026 (`42409950`, last), *Nat Commun* 2025 (`40216770`, last), *eLife* 2026 (`42873657`, middle), *Environ Int* 2020 (`32888709`, middle).

## 2. Full-Career Disambiguation & OA Harvest Denominators

| Stage | Count | Notes |
|---|---:|---|
| Unique PubMed candidates retrieved | **626** | Full-name + affiliation + Dongxin Lin co-author queries |
| Strictly excluded (homonyms / out-of-scope) | **301** | `58` full-name non-WHU/HUST/CAMS (incl. HKU postdoc Hirschsprung papers), `200` initial-only, `43` non-Miao |
| Disambiguated primary career papers (`2002–2026`) | **320** | Plus `5` separate notice documents |
| Legal OA candidates with `PMCID` | **124** | — |
| Harvested from AWS S3 `pmc-oa-opendata` | **104** (`83.9%`) | `89` native-fig papers (`412` files) + `15` PDF papers + `103` JATS XMLs; `20` unavailable skipped |
| Papers yielding valid sub-panels (`>= 22` RootSIFT kpts) | **95** | `<=2015`: `38` · `2016–2020`: `30` · `2021–2026`: `27` |
| Total atomic sub-panels indexed | **1,311** | `869` chart/plot panels (`white_frac >= 0.70`) vs `91` dense/wet-lab panels (`white_frac < 0.40`) |
| Pairs screened (post `IoA >= 0.35` suppression) | **54,612** | `18,947` intra-paper + `35,665` BoVW-shortlisted cross-paper |
| Raw automated CV hits | **218** | `214` intra (`8` cross-fig, `206` same-fig) + `4` cross-paper |

> **Domain Context**: Xiaoping Miao's OA portfolio is predominantly **cancer genetics, GWAS, molecular epidemiology, and bioinformatics** (`869/1,311 = 66.3%` panels have `white_frac >= 0.70`). Consequently, automated CV raw hits are dominated by chart/axis templates, forest plots, ROC curves, heatmaps, decision-tree boxes, and image-encoded PLoS ONE tables.

## 3. Notable FP-8 / FP-9 Intercepts (Demonstrating Why Visual Diffmap Gating Is Mandatory)

1. **Cross-paper logo/masthead traps (`insp_01`, `insp_02`)**: Identical Elsevier tree logo (`HP-NCC=1.000`) and *Scientific Reports* masthead banner (`HP-NCC=1.000`).
2. **Cross-paper TCGA anatomical schematic (`insp_15`)**: `PMC7778991` (2021 *NAR*) vs `PMC6324030` (2019 *NAR*) share the same human-body SVG template with updated TCGA cohort counts (`THCA n=503 vs 502`, `BRCA n=1092 vs 1090`, `LAML n=123 vs 122`).
3. **High-NCC Western blot text-label traps (`extra_02`, `extra_09`)**:
   - `PMC13205582` (*Adv Sci* 2026, `HP-NCC=0.8196, Raw-NCC=0.9355`): `BxPC-3` vs `PANC-1` matched solely on identical `Control/OE-ST7L` and protein/`kDa` text labels; Inferno diffmap proves all 5 bands are completely distinct.
   - `PMC6134090` (*Nat Commun* 2018, `HP-NCC=0.6764, Raw-NCC=0.7444`): `siPKN1` (3 lanes) vs `Lestaurtinib` (2 lanes) matched solely on identical `130/55/40 kDa` labels.
4. **EMSA annotation-block template (`extra_10`)**: `PMC9433068` (*Chin Med J* 2022, `rs4887783`): identical bottom probe legend block, while lanes 6–10 show visibly distinct band positions/intensities.
5. **Survival/PRS curves (`insp_06`, `extra_08`)**: `PMC11470718` (*BMC Med* 2024, Fig. 7, UK Biobank `N=441,731`) shows diverging curves (`Intermediate HR 1.13 vs 1.07`); `PMC11170922` (*Genome Med* 2024, Fig. 5) shows distinct curves (`HR 1.17/1.55 vs 1.42/2.47`) and risk tables.

## 4. Limitations

- **Closed-access / non-S3 papers**: `196/320` primary papers have no PMCID, and `20/124` PMCID papers had no legal `pmc-oa-opendata` S3 package. This audit strictly covers the **95 legally accessible OA papers** with extractable figure/PDF panels (`2002–2026`).
- **2025 *Nat Cancer* retraction (`PMID 40854986`)**: Outside our S3 OA panel pool and already formally retracted by the journal in 2026 (`PMID 43155190`).
