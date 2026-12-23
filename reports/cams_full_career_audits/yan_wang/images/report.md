# Full-Career OA Image Forensics Report — Yan Wang (SKLMO, Cancer Hospital CAMS & PUMC)

- **Mission**: `CAMS-YW-3`
- **Target Identity (ORCID-Disambiguated)**: **Yan Wang** (State Key Laboratory of Molecular Oncology, Cancer Hospital, CAMS & PUMC), ORCID `0000-0003-2563-255X`
- **Overall Image Forensics Verdict**: **CLEAN (0 confirmed image duplications / 0 qualified anomalies across 29 OA papers, 165 full-resolution figures, and 100,472 evaluated tile pairs)**

---

## 1. Strict Disambiguation & Clean Denominator

Querying EuropePMC and PubMed E-utilities for `Yan Wang` + `State Key Laboratory of Molecular Oncology` + CAMS/PUMC revealed **three distinct researchers** sharing the name and overlapping affiliations. Using ORCID disambiguation prevented cross-author contamination:

- **Target PI (`0000-0003-2563-255X`)**: **52** EuropePMC works (epigenetics / CRL4B / KDM5B / SETDB1 / MTA1-MTA3 / JARID2 / NuRD / breast & colorectal cancer).
- **Excluded (`0000-0002-8302-3704`)**: 13 works (distinct researcher, esophageal cancer / PKU).
- **Excluded (`0000-0002-1582-1317`)**: 5 works (distinct researcher, nursing / medical oncology).
- **Flagged `NO_ORCID` SKLMO epigenetics candidates**: **4** additional records (2 with OA PMCID figures downloaded and included in scanning: `PMC11347313`, `PMC9492236`).

| Metric | Count |
|---|---:|
| Combined cohort records (ORCID + flagged NO_ORCID) | 56 |
| Records with PMCID (XML fetched) | 36 |
| **OA papers with full-res figures downloaded & CV-scanned** | **29** |
| XML-only (no downloadable figures in PMC OA package, e.g., `PMC13713549`) | 7 |
| Non-PMC (`no_pmcid`, not image-scanned) | 20 |
| **Full-resolution figures scanned** | **165** |
| **Atomic 1px tight-grid tiles extracted** | **1,813** |
| — `photo_microscopy` | 856 |
| — `wb_membrane` | 541 |
| — `facs` | 299 |
| — `fluorescence_rgb` | 117 |
| **Total tile pairs verified (RootSIFT SGEMM + USAC_MAGSAC)** | **100,472** |
| — Exhaustive intra-paper pairs | 77,897 |
| — Cross-paper global FLANN (`orig` + `hflip`) pairs | 22,575 |

---

## 2. CV Screening Funnel & 300-DPI Visual Verification

- **Raw RootSIFT/USAC_MAGSAC hits**: `239`
- **Suppressed nested self-overlap boxes** (`IoA >= 0.35`, same figure): `59`
- **Suppressed aligned same-figure split-channel fluorescence `orig` matches**: `34`
- **Priority candidates**: `146`
  - `A_cross_paper`: **6** (all 6/6 visually inspected via `read_file`)
  - `B_diff_fig`: **4** (all 4/4 visually inspected via `read_file`)
  - `C_flipped_rot`: **0**
  - `E_nonaligned_fluor`: **9** (all 9/9 visually inspected via `read_file`)
  - `D_samefig_nonfluor`: **127** (82 from `PMC10190619` Fig 6 circadian 0–24 h light/dark axis-bar template; top band-only NCC pairs + all representative `photo_microscopy`, `facs`, and `wb_membrane` plates visually inspected)

### Key Visual Verification Outcomes (41/41 plates inspected -> `RETRACT_CLAIM_FP`)
- **Cross-paper hits (`C001`–`C006`)**: All **6/6** are Western blot border/typography collisions (`CUL4B`, `DDB1`, `ROC1` font labels and black crop boxes) across distinct assays (`GST-pull-down` vs `IP`). Zero matching band morphology.
- **Different-figure fluorescence hits (`C007`–`C010`)**:
  - `C007` (`PMC5342396` Fig 3I vs Fig 7H): SIFT locked onto vertical label `Flag-GPER-V375A` and scale bar. Fig 3I shows two oval cells; Fig 7H shows one triangular cell.
  - `C008`–`C010` (`PMC5380967` Fig 2 vs Fig 5): White grid borders and header typography; visually distinct nuclei and stains.
- **Same-figure non-aligned fluorescence (`C011`–`C019`)**:
  - `C011` (`PMC5342396` Fig 7A vs Fig 7G): Textbook **FP-8 benign channel overlay** (green `Flag` single channel vs merged `Flag/NHERF1/DAPI` of the same cell).
  - `C012`–`C019` (`PMC5380967` Fig 2/5): Grid template & typography matches; distinct nuclei.
- **High-similarity `PMC10190619` Fig 6 loading strips (`C025`, `C028`, `C032`, `C035`, `C061`)**: Matched by shared vector circadian light/dark axis bar (`0 4 8 12 16 20 24`). Band-only NCC check + visual inspection of the top-ranked plates confirmed distinct band widths, spacing, and edge profiles across all 7 lanes.
- **Other `photo_microscopy` / `facs` / `wb_membrane` plates (`C020`, `C021`, `C022`, `C026`, `C029`, `C030`, `C036`, `C041`, `C044`, `C050`, `C054`, `C062`, `C065`, `C067`, `C076`, `C085`, `C089`)**: All distinct WB strips, bar charts, Kaplan-Meier plots, FACS clouds, sequence logos, or SwissADME radar polygons.

---

## 3. Live Retraction / Erratum Check (FP-9)

- **Retracted**: **0 / 56**
- **Published Errata / Corrigenda**: **2**
  1. `PMID 19509332` (2009 *PNAS*, `no_pmcid`): Erratum published **2025-02-18** (`10.1073/pnas.2426753122`, `PMID 39913193`). Outside the OA image-scanned cohort.
  2. `PMID 27557628` (`PMC5007379`, 2016 *Nature Communications*): Corrigendum published **2016-11-04** (`10.1038/ncomms13462`, `PMID 27811853`, correcting Figure 1 formatting/presentation). Inside the OA scanned cohort; **0** unresolved image hits found.

---

## 4. Limitations & Artifacts

- **7 `xml_only` PMC records** (including 2026 *Oncogene* `PMC13713549`) did not contain downloadable figure files in the NCBI PMC OA package, and **20 `no_pmcid` records** were outside legal PMC OA access.
- Compact 300-DPI Inferno diffmap plates are stored in `plates/` (e.g., `cand_001`–`cand_029`, `cand_030`, `cand_032`, `cand_035`, `cand_036`, `cand_041`, `cand_044`, `cand_050`, `cand_054`, `cand_061`, `cand_062`, `cand_065`, `cand_067`, `cand_076`, `cand_085`, `cand_089`).
- Structured outputs: [image_verdicts.json](file:///d:/coding/论文审查/reports/cams_full_career_audits/yan_wang/images/image_verdicts.json) and [summary.json](file:///d:/coding/论文审查/reports/cams_full_career_audits/yan_wang/images/summary.json).
