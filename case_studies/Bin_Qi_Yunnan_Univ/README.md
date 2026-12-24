**[简体中文](../../具体案例/祁斌_云南大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Bin Qi (School of Life Sciences, Yunnan University): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0003-2261-1550` · **OpenAlex:** `A5101737901` · **Verified Institutional Trajectory:** Shanghai Institutes for Biological Sciences, CAS (early *Arabidopsis* training, `2010–2013`) → University of Colorado Boulder (Min Han lab, *C. elegans* postdoc, `2017–2018`) → Center for Life Sciences / School of Life Sciences, Yunnan University (independent PI group, *C. elegans* host-microbe / nutrition / lysosomal biology, `2022–2026`) · **Disambiguated Corpus:** `34` exact-ORCID records (`24` peer-reviewed articles/reviews/protocols, `216` homonyms purged) · **Last Updated:** 2026-12-24

> **At a Glance:** Strict disambiguation anchored to **ORCID `0000-0003-2261-1550`** purges `216` homonym collisions and isolates **`34` exact-ORCID records** (`2010–2026`): `24` peer-reviewed articles/reviews/protocols, `3` `bioRxiv` preprints, and `7` *eLife* Author Response records (`19` last, `5` penultimate, `4` first, `6` middle). Complete Crossref and PubMed polling (`34/34` DOIs) records **`0` Retractions, `0` Expressions of Concern (EOCs), and `0` Corrections/Errata**. Across three legally open-access forensic modalities, findings concentrate **exclusively in Source Data Excel workbooks**, while both *C. elegans*-aware oligo/XML and legal OA image audits are **100% clean**: in **OOXML Excel forensics** (`7` valid parsed papers / `93` `.xlsx` + `1` `.xls`), **`10.1371/journal.pbio.3004016`** (*PLoS Biology* 2026, last-corresponding) contains an unmistakable **manual keyboard-walk fabrication** inside `pbio.3004016.s027.xlsx::Fig 7C` (rows `3–101` hold 15-digit floats; starting at **`n = 100..150`**, rows `102–152` switch abruptly to ascending/descending keyboard walks such as `E102 = 34.56789012`, `E111 = 21.09876543`, `E113 = 13.45678901`, `E115 = 29.87654321`, `E116 = 52.10987654`, `E118 = 10.98765432`). Two prior flagged papers (`10.1038/s41467-025-63712-8` and `10.1038/s41467-024-47530-y`, both last-corresponding) are reported transparently with fair-attribution nuance distinguishing large omics tables from isolated manual row blocks, `1` penultimate-author paper (`10.1371/journal.pbio.3003685`) carries a qualified secondary note, and **`3/3` non-seed valid Excel controls are 100% clean** (`0` new severe Excel anomalies beyond prior flags). Both **oligo/JATS XML forensics** (`18/18` PMCIDs, `16` full-body XMLs, `28` unique oligos, `7/7` targeted NCBI `nt` QBLAST hits on-target, `0/16` ICLAC v14, `0/16` clinical math, `1` minor `3–3′` suffix typo) and **legal OA image forensics** (`18` harvested OA papers, `1,968` atomic sub-panels, `58/58` Inferno diffmap plates inspected) are **`0/18` (`100.0%` CLEAN)**.

![Bin Qi Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Career Trajectory & Official Notice Census

Because "Bin Qi" matches numerous unrelated researchers across biomedicine, engineering, and materials science, disambiguation strictly anchored **ORCID `0000-0003-2261-1550`** and **OpenAlex `A5101737901`**, cross-checking PubMed and Crossref records to remove homonyms (including OpenAlex `A5102908901`).

### A. Disambiguation Funnel & Authorship Breakdown

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw merged candidates (OpenAlex + PubMed) | `250` | Pre-disambiguation merged union |
| Homonyms purged | `216` | `86.4%` rejected (other-institution / non-field collisions) |
| **True exact-ORCID corpus (`2010–2026`)** | **`34`** | **`34 / 34` (`100%`)** exact match to `0000-0003-2261-1550` |
| — Peer-reviewed articles / reviews / protocols | **`24`** | Spanning *Arabidopsis* training and *C. elegans* PI lab |
| — `bioRxiv` preprints | `3` | Corresponding to published counterparts |
| — *eLife* peer-review Author Response records | `7` | Open peer-review correspondence |
| Authorship roles (all `34`): last / penult. / first / middle | `19 / 5 / 4 / 6` | Senior (last + penultimate) roles total **`24` (`70.6%`)** |

> **Cross-modality reconciliation:** The oligo/XML harvest cataloged `37` exact-ORCID records by retaining additional preprint/version items (`7` preprints, `5` *eLife* author responses, `1` version duplicate), whereas the image harvest consolidated published papers and standalone preprints into `26` canonical works (`16` additional homonyms purged). All three modalities converge on the exact same core bibliography of **`24` peer-reviewed articles/reviews/protocols (`2010–2026`)**.

### B. Official Notice Census (`34 / 34` DOIs)

- **Crossref + PubMed XML `CommentsCorrectionsList`:** **`34 / 34`** checked.
- **Official Retractions:** **`0`**
- **Official Expressions of Concern (EOCs):** **`0`**
- **Official Corrections / Errata / Corrigenda:** **`0`**
- **Benign version / preprint links logged:** **`9`** (`5` PubMed `UpdateOf`/`UpdateIn` preprint-to-publication links + `4` Crossref `new_version` publisher links on `pbio.3004016` and `pbio.3003685`).

---

## 2. Modality I: Legal OA Source Data Excel OOXML Forensics (`1` Smoking-Gun Paper, `3/3` Clean Controls)

Direct XML parsing (`xl/worksheets/*.xml`) covered **`93` valid `.xlsx` workbooks** (plus **`1` legacy `.xls`**) across **`7` legally harvested OA papers**. Four *eLife* articles (`10.7554/elife.104028.3`, `10.7554/elife.94181.3`, `10.7554/elife.92994.3`, `10.7554/elife.26243`, listing `46` `.xlsx` links on PMC) returned PMC HTML anti-bot stubs and `elifesciences.org` HTTP `406`; they are honestly reported as **unaudited** and excluded from clean-control denominators.

### A. Summary Ledger of Valid OOXML Papers (`n = 7`)

| DOI | Year | Journal | Role | Valid `.xlsx` | Formulas | `kb6` Hits | Final Verdict |
|---|---:|---|---|---:|---:|---:|---|
| `10.1371/journal.pbio.3004016` | 2026 | *PLoS Biology* | last (corr.) | `6` | `2,970` | **`55`** | **Confirmed anomaly (smoking gun)** |
| `10.1038/s41467-025-63712-8` | 2025 | *Nature Communications* | last (corr.) | `19` | `1,594` | **`25`** | **Prior flag reproduced (with omics nuance)** |
| `10.1038/s41467-024-47530-y` | 2024 | *Nature Communications* | last (corr.) | `14` | `12,759` | `0` | **Prior flag inventory reproduced** |
| `10.1371/journal.pbio.3003685` | 2026 | *PLoS Biology* | penult. (corr.) | `2` | `8,686` | `2` | **Qualified secondary note** |
| `10.1038/s44321-026-00548-9` | 2026 | *EMBO Mol. Med.* | penult. (corr.) | `33` (+1 `.xls`) | `75` | `3` | **Clean control** (traps ruled out) |
| `10.1038/s41467-024-55013-3` | 2024 | *Nature Communications* | last (corr.) | `15` | `597` | `1` | **Clean control** (exact fraction `37/81`) |
| `10.1038/ncomms13018` | 2016 | *Nature Communications* | middle | `4` | `20` | `1` | **Clean control** (sorted p/q-values) |

> **Bottom line:** **`3 / 3` (`100%`)** non-seed, non-qualified valid Excel controls are clean; **`0` new severe Excel anomalies** were discovered beyond the prior flagged papers.

### B. Smoking-Gun Manual Keyboard-Walk Fabrication — `10.1371/journal.pbio.3004016` (*PLoS Biology*, 2026; last-corresponding)

In `pbio.3004016.s027.xlsx::Fig 7C` (`xl/worksheets/sheet34.xml`; workbook `formulas = 1,473`, **`Fig 7C` sheet `formulas = 0`**), raw XML `<v>` entries exhibit an unmistakable regime break at row `102`:

- **Rows `3–101` (`n = 1..99`):** genuine 15-digit high-precision floats (e.g., `B3 = 16.284692115234254`, `E3 = 52.655410780829897`).
- **Rows `102–152` (`n = 100..150`):** abrupt switch to manual ascending/descending keyboard-walk sequences:

| Cell | Verbatim XML `<v>` Value | Sequential Digit Pattern |
|---|---|---|
| `E102` | `34.567890120000001` | ascending **`3456789012`** |
| `E111` | `21.09876543` | descending **`09876543`** |
| `E112` | `58.432109760000003` | descending **`432109`** |
| `E113` | `13.45678901` | ascending **`345678901`** |
| `E115` | `29.876543210000001` | descending **`987654321`** |
| `E116` | `52.109876540000002` | descending **`10987654`** |
| `E117` | `44.321987649999997` | descending **`98765`** |
| `E118` | `10.987654320000001` | descending **`098765432`** |

- **Additional `>= 6`-digit sequential hits in the same workbook:** `Fig 2E!B3 = 1.2345600000000001`, `Fig 2E!B25 = 1.2345699999999999`, `Fig 2G!B83 = 134.20987654320999`.

### C. Calibrated Nuance on Prior Flags & Qualified Items

1. **`10.1038/s41467-025-63712-8` (*Nature Communications* 2025, last-corresponding):** All `6` previously flagged sequential-digit cells reproduce verbatim in raw XML (`MOESM3::food vs no food up!I116 = 1.5987656536177599`, `H157 = 851.81123442258195`; `MOESM4::SS vs NGM up!C279 = 26.943215887401799`, `D283 = 14.9432195915156`; `MOESM5::MS!K179 = 22.951234817504901`, `J230 = 26.564432144165`). For fair attribution, `MOESM5::MS!R/S/T` duplicates (`Peptides` / `Razor+unique` / `Unique peptides`) are standard MaxQuant output, and the 4–6 digit sequential substrings occur inside large omics/proteomics tables rather than isolated manual row blocks like `pbio.3004016::Fig 7C`.
2. **`10.1038/s41467-024-47530-y` (*Nature Communications* 2024, last-corresponding):** Reproduces the exact prior workbook inventory (`14` valid `.xlsx` files from `41467_2024_47530_MOESM4_ESM.zip`, `12,759` formulas). Under strict automated filters it returns `0` `kb6` hits, `0` non-formula exact duplicates, `0` midpoints, and `0` formula gaps (prior looser substring/tolerance thresholds recorded offset-lock and sequential-digit flags).
3. **`10.1371/journal.pbio.3003685` (*PLoS Biology* 2026, penultimate-corresponding, qualified):**
   - `pbio.3003685.s011.xlsx::Fig.1E!E5:E10` (`LB`) == `Fig.2C!B5:B10` (`LB-K12`): identical values `[21.708, 13.743, 21.239, 19.512, 19.978, 17.592]` — plausible legitimate reuse of a shared wild-type `LB` control cohort.
   - `S9B.Fig!N17:N24` (`Mean Diff.`): exact `+1.00` sequence `[22.27, 23.27, 24.27, 25.27, 26.27, 27.27, 28.27, 29.27]` — probable Excel drag-fill artifact.

### D. Verified Clean Controls (`3 / 3`)

- **`10.1038/s44321-026-00548-9` (`33` `.xlsx` + `1` `.xls`):** `MOESM13` duplicates are standard MaxQuant coverage columns; `MOESM6` midpoints arise from tiny p-values (`10^-35..10^-15`); `3` chance `>= 6`-digit substrings sit inside a `>16,000`-row transcriptomics table.
- **`10.1038/s41467-024-55013-3` (`15` `.xlsx`):** `0` duplicate columns, `0` offset locks, `0` midpoints, `0` formula gaps; the sole `kb6` match (`Figure S5B!E40 = 0.4567901234567901`) is the exact rational repeating decimal **`37 / 81`**.
- **`10.1038/ncomms13018` (`4` `.xlsx`):** Sorted ChIP-seq / RNA-seq `pvalue` and `q_value` columns plus `1` chance 6-digit substring.

---

## 3. Modality II: *C. elegans*-Aware Oligo & PMC JATS XML Forensics (`100%` Clean)

Valid *C. elegans*, bacterial `16S`, *Arabidopsis*, and *Mus musculus* sequences were never penalized against human-only RefSeq.

- **OA XML Harvest:** `18 / 18` (`100.0%`) PMCIDs downloaded; **`16 / 18` (`88.9%`)** full-body XMLs (`> 500` chars; `PMC5617289` and `PMC13684463` meta-only), `0` parse errors, `176` supplementary links cataloged.
- **Oligo Integrity:** `32` entries (**`28` unique** across `8` papers) — **`0` `F == R`**, **`0` `F == rc(R)`**, **`0` same-paper cross-gene duplicates**. All `4` cross-paper shared sequences reflect benign preprint-to-publication overlap (`PMC13405403` `bioRxiv` → `PMC13649122` *PLoS Biology*).
- **Targeted NCBI `nt` QBLAST (`RID: JT3CFC30014`):** **`7 / 7` confirmed on-target**:
  - *C. elegans*: `prdx-2` F (`FO081044`, `25/25`), `act-1` F (`XM_016057373`, `21/21`), `nsy-1` F (`FO080686`, `20/20`), `nsif-1` sgRNA (`tag-293`, `NM_072476`, `19/19`), `epic-1` sgRNA (`NM_070715`, `20/20`).
  - Mammalian (2026 PGN extension `PMC13845084`): `shNod1` (`XR_377400`, `21/21`), `p62` sgRNA (`SQSTM1`, `XM_090290443`, `20/20`).
- **Minor Clerical Note (`1`, zero integrity impact):** Duplicated `3–3′` / `3-3′` prose suffix on valid `nsif-1` sgRNA (`AGCGCAGTACACGAGGCAT`) in `PMC13405403` and `PMC13649122`.
- **Negative Screens:** `ICLAC v14` Table-1 (`560` entries / `529` patterns) → **`0 / 16` hits**; closed-form `OR / HR / RR` math → **`0 / 16` errors**.

---

## 4. Modality III: Legal OA Image Forensics (`0 / 18`, `100.0%` Clean)

All imagery was collected strictly from legal open-access sources (AWS S3 `pmc-oa-opendata` public HTTPS bucket and direct HTTP-200 OA PDFs; `3` paywalled and `5` 403/failed OA papers skipped without bypass).

| Metric | Count / Result |
|---|---:|
| OA papers harvested & scanned | **`18`** (`15` via S3 native figures + PDFs; `3` via direct HTTP-200 OA PDF) |
| Total atomic sub-panels extracted | **`1,968`** (`599` recovered from S3 JPEGs) |
| Continuous-tone panels (blots / microscopy) | `1,186` (`1,961` RootSIFT-indexed) |
| Intra-paper pairs / Cross-paper BoVW top-K pairs | **`170,407` / `2,000`** |
| Inferno diffmap plates visually inspected | **`58 / 58`** (`2.90 MB` total) |
| **Confirmed intra / cross duplications / splices / suspects** | **`0 / 0 / 0 / 0` (`100.0%` CLEAN)** |

Every inspected candidate class (`58` plates) was verified benign or a computer-vision false positive:
- **Exact SHA-256 pairs (`18`):** `3` *Nature* Reporting Summary header logos, `1` isolated `'m'` glyph, and `14` matches from two identical uploads of the `PMC12956088` Round 2 Response to Reviewers PDF (`s016.pdf` = `s017.pdf`).
- **Cross-paper hits (`8 / 8` inspected):** All triggered by shared genotype labels (`bcf-1(ok2599)`, `::GFP`), axis ticks, or dark fluorescence panel frames.
- **Intra-paper candidates (`12` main-vs-main, `14` rotated/hflip, `14` supplement/review):** Expected matches between main/supplementary figures and peer-review response files (including 90°-rotated raw micrographs in `PMC11618335`), single-channel vs merged fluorescence overlays, or repeated text labels/periodic cuticle stripes.

---

## 5. Scope, Fairness & Deliverables

All evidence derives strictly from legally accessible public records and open-access files (PubMed, Crossref, OpenAlex, PMC OA S3, and HTTP-200 publisher OA supplements/PDFs), with zero paywall bypasses, balanced attribution distinguishing isolated manual fabrications from large omics tables, zero rejected benign plates copied into `figures/`, and zero personal contact information.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Chinese Dossier:** [README.md](../../具体案例/祁斌_云南大学/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/祁斌_云南大学/figures/fig1_career_and_audit_profile.png)
