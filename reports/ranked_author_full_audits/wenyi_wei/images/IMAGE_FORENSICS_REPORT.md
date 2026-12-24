# Modality 3: Legal OA Image Forensics Report — Rank 64: Wenyi Wei (魏文毅)

- **Subject**: Wenyi Wei (Beth Israel Deaconess Medical Center, Harvard Medical School)
- **ORCID**: `0000-0003-0512-3811`
- **OpenAlex**: `A5005394879`
- **Compute**: Remote R2 (`OMP_NUM_THREADS=4`, 4 worker threads; bulky `raw_figs/` and `panels/` cleaned post-audit)
- **Verification Gate**: Every candidate plate visually inspected locally via `read_file` (`MediaResolution="high"`). Zero unverified CV claims.

---

## 1. Clean Corpus & Screening Denominators

| Metric | Count | Notes |
| --- | ---: | --- |
| EuropePMC `IN_PMC:y` affiliation query | 246 | `AUTH:"Wenyi Wei"` + BIDMC/HMS |
| EuropePMC `IN_PMC:y` ORCID query | 67 | `AUTHORID:0000-0003-0512-3811` |
| Verified unique PMC-archived articles | **175** | After homonym & notice separation |
| Papers with legally downloaded figures | **147** | 47 strict `OPEN_ACCESS:y` + 100 NIH author-manuscript/PMC full-text |
| Total legal OA figures downloaded | **819** | Up to 14 figures/paper from `cdn.ncbi.nlm.nih.gov/pmc/blobs/` |
| Non-degenerate sub-panels extracted & screened | **6,464** | Pass 1 (all panel types) |
| Continuous-tone bio-only sub-panels screened | **2,592** | Pass 2 (filtered out pure vector/text/clipart) |

### Attribution Breakdown Across the 147 Papers With Figures (JATS XML Author-Level)

| Collaboration Tag | Papers | % |
| --- | ---: | ---: |
| `US_only` | **86** | 58.5% |
| `US_China_collab` | **61** | 41.5% |
| `China_only` | **0** | 0.0% |

| Wenyi Wei Exact Role | Papers | % |
| --- | ---: | ---: |
| `last_and_corr` | **71** | 48.3% |
| `last` | **35** | 23.8% |
| `middle` | **32** | 21.8% |
| `middle_corr` | **8** | 5.4% |
| `first` | **1** | 0.7% |

---

## 2. Two-Pass CV Screening & Visual `read_file` Gate

| Screening Pass | Stage-1 Pairs (4 orientations) | Stage-2 Verified | Plates Rendered | Visually Inspected | Visually Verified Unpatched Duplications |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Pass 1** (all 6,464 panels) | 292 (`intra=231`, `cross=61`) | 135 (`bio_like=79`) | 32 | **32** | **0** |
| **Pass 2** (2,592 bio-only continuous-tone panels) | 200 (`intra=143`, `cross=57`) | 63 | 20 | **13 new** (7 overlap Pass 1) | **0** |
| **Total Unique** | — | — | **45** | **45** | **0** |

### Visual Inspection Disposition (Zero False Positives Enforced)
- **Pass 1 (`plate_01`–`plate_32`)**: All 32 candidates were visually confirmed to be non-duplication artifacts: vector schematics/clipart (PROTAC, proteasome, Cullin, Fbw7, URM1, ABT-737, mouse icons), chemical structure drawings, plot legends, MS peak text annotations, or bar charts with distinct numerical values.
- **Pass 2 (`bio_07`, `bio_09`–`bio_20`)**: Real experimental panels surfaced by the continuous-tone filter were all visually confirmed to be **distinct biological data** (not duplicated):
  - `bio_07` (`PMC8621139`, *Cell Reports* 2021, `US_only`, `middle_corr`): Fig 7E (SKBR3) vs Fig 7F (BT-20) — distinct Western blot band morphologies.
  - `bio_09` (`PMC12395470`, *JACS* 2025, `US_only`, `last`): Fig 3C (MS4170) vs Fig 3D (MS4172) — distinct VHL/HIF1a/Vinculin blots.
  - `bio_10` (`PMC6511010`, *PNAS* 2019, `US_China_collab`, `middle`): Fig 2F (LATS1) vs Fig 2G (LATS2) — distinct ubiquitination smears & bands.
  - `bio_12` (`PMC6511010`, *PNAS* 2019, `US_China_collab`, `middle`): Fig 6A (Myc/GFP) vs Fig 6C (Diap-GFP/Tubulin) — distinct IF tissue fields.
  - `bio_16` (`PMC3405505`, *J Exp Med* 2012, `US_only`, `last_and_corr`, **already has 2025 ErratumIn**): Fig 5A (migration) vs Fig 5C (tube formation) — distinct microscopy assays.
  - `bio_18` (`PMC6511010`, *PNAS* 2019, `US_China_collab`, `middle`): Fig 6G (*GMR>Yki*) vs Fig 6H (*GMR>Yki3SA*) — distinct *Drosophila* eye photographs.
  - `bio_20` (`PMC5772495`, *Nat Commun* 2018, `US_China_collab`, `middle`): Fig 5g (Control/EPZ-5676) vs Fig 5h (shControl/shDOT1L) — distinct IF nuclei fields.
  - Remaining Pass 2 plates (`bio_11`, `bio_13`, `bio_14`, `bio_15`, `bio_17`, `bio_19`) were schematic ovals/proteasome/Cullin clipart.

---

## 3. Confirmed Live PubMed `ErratumIn` / Corrections (11 / 175 PMC Papers)

Per live PubMed `CommentsCorrections` queries across all 175 verified PMC articles (do **not** confuse with unpatched duplications):

| Year | PMCID | PMID | Journal | Collab Tag | WW Role | Live PubMed Notice |
| ---: | --- | --- | --- | --- | --- | --- |
| 2023 | `PMC10248872` | 37269817 | *Neoplasia* | `US_only` | `middle_corr` | `ErratumIn`: Neoplasia 2025;65:101167 (`PMID:40273836`) |
| 2023 | `PMC10199079` | 37208329 | *Nature Communications* | `US_China_collab` | `middle` | `ErratumIn`: Nat Commun 2025;16:5357 (`PMID:40541949`) |
| 2022 | `PMC9433443` | 35217790 | *Cell Death & Differentiation* | `US_China_collab` | `middle` | `ErratumIn`: Cell Death Differ 2023;30:224-225 (`PMID:35440730`) |
| 2021 | `PMC8602260` | 34795215 | *Nature Communications* | `US_only` | `last_and_corr` | `ErratumIn`: Nat Commun 2025;16:7014 (`PMID:40745173`) |
| 2021 | `PMC7852548` | 32669607 | *Cell Research* | `US_China_collab` | `last_and_corr` | `ErratumIn`: Cell Res 2021;31:104 (`PMID:32859994`) |
| 2018 | `PMC6252278` | 30287140 | *Trends Biochem Sci* | `US_only` | `last_and_corr` | `ErratumIn`: Trends Biochem Sci 2019;44:557 (`PMID:31036408`) |
| 2018 | `PMC5777296` | 29351847 | *Molecular Cell* | `US_China_collab` | `last` | `ErratumIn`: Mol Cell 2025;85:3002 (`PMID:40706598`) |
| 2018 | `PMC5754234` | 29160310 | *Nature* | `US_China_collab` | `last` | `ErratumIn`: Nature 2019;571:E10 |
| 2013 | `PMC3827117` | 24161930 | *Nature Cell Biology* | `US_only` | `last` | `ErratumIn`: Nat Cell Biol 2019;21:662-663 (`PMID:30783264`) |
| 2012 | `PMC3405505` | 22711876 | *J Exp Med* | `US_only` | `last_and_corr` | `ErratumIn`: J Exp Med 2025;222:e2011244608082025c (`PMID:40824205`) |
| 2012 | `PMC3375724` | 22708077 | *Cell Reports* | `US_only` | `last_and_corr` | `ErratumIn`: Cell Rep 2025;44:115626 (`PMID:40244848`) |

> **Methodological note on empty XML tags**: Some older PMC JATS XML records include empty `<related-article related-article-type="retraction-forward">` or `"expression-of-concern"` elements with no linked PubMed `CommentsCorrections` entry. Only the 11 confirmed PubMed `CommentsCorrections` records above are counted as verified errata/corrections; **0** papers in the 175-article PMC corpus are retracted (`is_retracted=False`).

---

## 4. Overall Modality 3 Conclusion

- **Visually verified unpatched image duplications found**: **0** across 147 legal PMC papers (819 figures, 6,464 extracted sub-panels, 2,592 continuous-tone bio-only sub-panels, 45 unique candidate plates visually inspected at high resolution).
- **Notable context**: Wenyi Wei's corpus exhibits an unusually elevated cluster of **2025 publisher Corrections/Errata** (6 of the 11 confirmed PubMed `ErratumIn` notices were published in 2025 alone, spanning both `US_only` [4] and `US_China_collab` [2] papers, including senior `last_and_corr`/`last` papers in *Nature Communications*, *Molecular Cell*, *J Exp Med*, and *Cell Reports*), which is a standard governance signal that does **not** by itself establish unpatched duplication in the legal OA figures screened here.
