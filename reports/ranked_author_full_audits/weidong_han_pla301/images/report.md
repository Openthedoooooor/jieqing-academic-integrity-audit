# Rank 130 — Modality 3 Legal OA Image Forensics Report
**Author:** Weidong Han (韩为东), Department of Bio-therapeutic, First Medical Center, Chinese PLA General Hospital (301 Hospital) & Nankai University  
**Identifiers:** ORCID `0000-0003-3207-3899` | OpenAlex `A5067287490`  
**Seeds:** `10.1038/s41467-020-20696-x` & `10.1038/s41467-024-51495-3` (both verified in corpus; Crossref `updated_by=0`, `update_to=0`)

## Executive Verdict
- **Overall M3 Image Forensics Verdict:** **CLEAN (`0` L3 / `0` L2 / `0` L1 confirmed image duplications or manipulations)** across **108 harvested legal OA PMCID papers** (**603 native figures**, **2,394 extracted panels**).
- **Retractions / Expressions of Concern:** **0 retractions, 0 expressions of concern** across all 207 verified PMIDs.
- **Errata / Author Corrections logged (6 total):**
  1. `10.1038/onc.2013.340` → Erratum `10.1038/onc.2015.28` (*Oncogene*, 2016)
  2. `10.1007/s13238-017-0415-5` → Erratum `10.1007/s13238-017-0427-1` (*Protein Cell*, 2018)
  3. `10.7554/eLife.27301` → Correction `10.7554/eLife.57666` (*eLife*, 2020)
  4. `10.1186/s13045-020-00856-8` → Correction `10.1186/s13045-020-00878-2` (*J Hematol Oncol*, 2020)
  5. `10.1186/s13045-021-01120-3` → Correction `10.1186/s13045-021-01154-7` (*J Hematol Oncol*, 2021)
  6. `10.1038/s41423-021-00749-x` → Author Correction `10.1038/s41423-026-01478-9` (*Cell Mol Immunol*, **2026-12-02**)

## Homonym Firewall Summary
- **No unfiltered `"Weidong Han"` query was executed.** Corpus was anchored strictly on ORCID `0000-0003-3207-3899` (212 DOIs), EuropePMC `AUTHORID:"0000-0003-3207-3899"` (205 works), and PubMed EFetch XML author-level affiliations (208/208 resolved).
- **214** raw candidates evaluated → **207 accepted**, **7 rejected** (`no_pla301_aff_match`, mostly unresolvable supplement/comment records), **0 Zhejiang Univ / Sir Run Run Shaw Hospital (`韩卫东`) homonym leaks** (all 10 papers mentioning Zhejiang/Hangzhou in co-author affiliations were manually verified to list Weidong Han directly at `Department of Bio-therapeutic, Chinese PLA General Hospital, Beijing 100853`).

## Clean Corpus & OA Screening Denominators
| Metric | Total | `pre-2022` | `2022–2026` | `last_or_corr` | `middle` | `first` | `unknown` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Verified PLA 301 Corpus | 207 | 156 | 51 | 147 | 46 | 5 | 9 |
| Legal OA PMCIDs | 124 | 84 | 40 | 92 | 28 | 2 | 2 |
| Harvested OA Papers (w/ panels) | 108 | 72 | 36 | 77 | 27 | 2 | 2 |

- **AWS S3 Harvest:** 108/124 PMCIDs harvested (**603 native figures**, **2,394 panels**: 1,492 `chart_or_blot`, 274 `blot_or_grayscale`, 253 `histology_or_color`, 197 `mixed_photo`, 178 `fluorescence`; 16 PMCIDs unavailable on S3).
- **2-Stage CV Screening (RootSIFT + RANSAC Homography + Bio-HP-NCC + Dihedral dHash):**
  - 2,341 feature-extracted panels across 107 papers (53 skipped for low texture).
  - **49,719** intra-paper pairs checked; **2,738,970** cross-paper pairs screened (Stage 1) → **2,676** cross-paper pairs verified (Stage 2).
  - **0 cross-paper candidates**, **343 intra-paper raw candidates** (8 Taylor & Francis `_OC`/`_PB` duplicate publisher renders, 4 from eLife 2020 Correction notice `PMC7162650`, 10+ Kaplan–Meier plotting template matches in `PMC12082035`, multi-channel fluorescence splits, and nested subpanel crops).

## High-Resolution Visual Verification Gate (`0%` FP)
15 candidate comparison plates (all 8 non-`_OC/_PB`/non-KM cross-figure pairs including seed paper `PMC11322526`, plus 3 KM template plates and 4 top same-figure biological plates) were inspected visually at high resolution. Every single inspected pair was confirmed to be a **legitimate non-duplication**:
- `plates/xfig_01_PMC12866093.jpg` — Distinct `BCAP^ΔMye` vs `Rps6ka1-/-` experiments (Fig 4 vs Fig 5).
- `plates/xfig_02_PMC12971696.jpg` & `plates/xfig_03_PMC12971696.jpg` — Distinct univariate/multivariate Forest plots with different HRs/CIs.
- `plates/xfig_04_PMC3547883.jpg` — Text label match (`Merge/DAPI` vs `GAPDH`).
- `plates/xfig_05_PMC6160382.jpg` — Distinct tumor weight/volume plots.
- `plates/xfig_06_PMC6037817.jpg` — Distinct bar charts (`Ki67+ β cells/islet` vs `Fizz1+/CD11c+`).
- `plates/xfig_07_PMC11351689.jpg` — Distinct `WT mNK` vs `STING-/- mNK` histogram templates.
- `plates/xfig_08_PMC11322526.jpg` — Seed paper `10.1038/s41467-024-51495-3`: distinct dosing schematics (`FTY-720` d0–21 vs `a-PD-1/a-CTLA-4` d6–20).
- `plates/bio_01`–`03_XFIG_PMC12082035.jpg` — Distinct Kaplan–Meier survival curves sharing plotting template.
- `plates/bio_11`, `12`, `14`, `16_SAME_FIG_*.jpg` — Legitimate single-channel vs DAPI merge fluorescence splits and recursive subpanel crop overlap.

## Hygiene
- Temporary `raw_figs/`, `pdfs/`, `xmls/`, `panels/`, and intermediate plate directories on R2 have been deleted.
- Programmatic scan verified **0 home-directory path leaks** and **0 raw email leaks** in all synced JSON/MD deliverables.
