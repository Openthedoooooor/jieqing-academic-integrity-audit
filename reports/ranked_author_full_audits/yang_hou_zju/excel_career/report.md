# Modality 1 Audit Report — Yang Hou (侯阳), Zhejiang University

- **Rank**: Rank 136 (`overall_rank 138` in CSV; skipping 137 Yan Wang `COMPLETED_CAMS`)
- **Identity**: **Yang Hou (`侯阳`)**, College of Chemical and Biological Engineering, Zhejiang University (ZJU)
- **ORCID**: `0000-0001-9795-8503` (ResearcherID: `J-9472-2017`; OpenAlex: `A5074169832`)
- **Seed DOIs**: `10.1038/s41467-025-62290-z` (`PMC12307728`), `10.1038/s41467-026-73899-z` (`PMC13396357`)
- **OpenAlex Note**: `/authors/A5074169832` returned HTTP 200 (`works_count: 549`, mixed with homonyms); `/works` returned HTTP 429, so corpus assembly relied strictly on ORCID Public API + EuropePMC + PubMed EFetch XML + Crossref.

## 1. Full-Career Disambiguation & Homonym Purging
- **Verified Career Corpus**: **`192`** papers (**`2009–2026`**)
- **Anchoring**: `ORCID_ANCHORED = 100`, `VERIFIED_AFFILIATION_EPMC = 67`, `ORCID_ONLY = 25`
- **Purged Homonyms**: **`310`** papers (`HOMONYM_INSTITUTION_EPMC = 140` — primarily China Medical University / Shengjing Hospital radiology `Yang Hou` — plus `UNVERIFIED_AFF_EPMC = 170`)
- **Career Eras**:
  - ZJU_Hangzhou (2015/2016-present): **139**
  - Other_Verified_ORCID_or_Coauthor: **27**
  - UW_Milwaukee_USA (2013-2017): **12**
  - DUT_Dalian_PhD (2008-2015): **7**
  - UC_Riverside_USA (2012-2015): **5**
  - TU_Dresden_Germany (2016-2019): **2**

- **Authorship Roles**:
  - `middle`: **99**
  - `corresponding_last`: **54**
  - `unknown`: **25**
  - `first`: **14**

## 2. Official Notices (PubMed EFetch XML + EuropePMC + Crossref)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Published Corrections / Errata**: **1**
  - `10.1007/s40820-020-00463-9` (`PMID 34138124`, 2020-06-24, *Nano-Micro Letters*): Official publisher **Correction** to `10.1007/s40820-020-00443-z` (2020-05-09, *"A Universal Principle to Accurately Synthesize Atomically Dispersed Metal–N4 Sites for CO2 Electroreduction"*), confirmed via Crossref `update-to`. *(PubMed `ArticleIdList` on the paired `ErratumIn` record `PMID 34138102` carries a mismatched DOI string `10.1166/jnn.2019.16589`, noted for transparency.)*

## 3. Legal OA Source Data Excel Forensics (AWS S3 `pmc-oa-opendata`)
- **PMCIDs probed on AWS S3**: **44** (11 with Excel/ZIP keys; 10 *Nature Communications* papers, **11 workbooks** scanned via the 12-detector OOXML engine + FP-safe electrocatalysis/spectroscopy Y-axis verifier).
- **Skips logged transparently**: `PMC12381035/41467_2025_63361_MOESM3_ESM.zip` was not a valid ZIP archive (`MOESM5_ESM.xlsx` was scanned in full). `PMC9579180/SI Figs Data.xlsx` (33 MB) timed out in the pairwise Y-axis sweep after completing the 12-detector OOXML pass.

### A. Confirmed Seed L1 Verdicts (2 / 2 Reproduced Exactly)
1. **`10.1038/s41467-026-73899-z` (`PMC13396357`, 2026 *Nature Communications*)** — `workbook_total_formulas = 0`, `target_range_formulas = 0`:
   - Sheet `Figure S19` (Raman spectra): `Col C (-0.2 V)` vs `Col D (-0.3 V)`, **`560/560` points**, **`k = 0.833333 (= 5/6)`**, `c = 1.526e-6`, `max_residual = 3.778e-6`, `rel_residual = 5.20e-10`, **`0/560` vs `370/560` non-integers** (e.g., `22374 → 18645`, `22502 → 18751.66667`).
   - Sheet `Figure S19`: `Col I (-0.8 V)` vs `Col J (-0.9 V)`, **`560/560` bit-identical integer counts** (`uniq = 513/513`, `nonint = 0/0`, e.g., `21674, 21690, 21864, 21828, 21803`).
2. **`10.1038/s41467-025-62290-z` (`PMC12307728`, 2025 *Nature Communications*)** — `workbook_total_formulas = 0`, `target_range_formulas = 0`:
   - Sheet `Figure S11` — **4 simultaneous `k ≠ 1` scalar-scaled LSV/current-density curves** across `Figure S11a` (`B, D, F, H`) vs `Figure S11b` (`L, N, P, R`), **`n = 997` points each**:
     - `CAU-17` (`B` vs `L`): **`k = 1.25000 (= 5/4)`**, `max_res = 5.076e-6`, `rel_res = 5.03e-8` (`0.24486 → 0.30608`).
     - `UC-CAU-17-6:3` (`D` vs `N`): **`k = 1.55556 (= 14/9)`**, `max_res = 8.527e-14`, `rel_res = 5.56e-16` (`0.46485 → 0.7231`).
     - `UC-CAU-17-7:2` (`F` vs `P`): **`k = 1.32267`**, `max_res = 4.930e-6`, `rel_res = 2.64e-8` (`1.1481 → 1.51855`).
     - `UC-CAU-17-8:1` (`H` vs `R`): **`k = 1.16471`**, `max_res = 4.026e-6`, `rel_res = 3.03e-8` (`0.6171 → 0.71874`).

### B. Net-New L1 Findings (2 Additional *Nature Communications* Papers)
1. **`10.1038/s41467-026-79066-8` (`PMC13824453`, 2026 *Nature Communications*)** — `workbook_total_formulas = 67`, **`target_range_formulas = 0`** in `Figure S12` cols `B, C`:
   - Sheet `Figure S12` (`Figure S12a`, XRD `2θ (°)` vs `Intensity`): **`Col B (PE/RM)` vs `Col C (PE/HF)`** are **`3,501 / 3,501` bit-identical non-integer intensities** (`uniq = 3,501/3,501`, `nonint = 3,500/3,501`; e.g., `107749.44476, 107545.46317, 108008.18159, 108012.5`). The third sample `Col D (PE/HA)` is completely distinct (`88112.5, 86420.8`). Requires author clarification (accidental copy-paste vs improper reuse).
2. **`10.1038/s41467-025-63361-x` (`PMC12381035`, 2025 *Nature Communications*)** — `workbook_total_formulas = 0`, `target_range_formulas = 0`:
   - Sheet `Figure S6` (`Figure S6a`, XPS `Binding energy (eV)` `1350 →` vs `Intensity (a.u.)`): **`Col B (NiMoO4)` vs `Col D (e-NiMoO4)`** are **`1,361 / 1,361` bit-identical XPS intensities** (`uniq = 1,358/1,358`, `nonint = 1,254/1,361`; e.g., `83951.3, 83752.7, 82340.2, 81085.0`).
   - Sheet `Figure S19` (CV `Current density (mA cm-2)`): **`Col T (25 mV)` vs `Col Z (20 mV)`** follow an exact affine transform over **`201/201` points**: **`k = 1.02858`**, **`c = -0.2057`**, `max_residual = 8.372e-6`, **`rel_residual = 2.69e-6`** (`0.8774 → 0.69676`, `0.34322 → 0.14731`).

### C. False-Positive Controls Properly Purged
- `PMC12381035`: `Figure 2` `k = -1` (cathodic sign flip); `Figure 3` `NiMoO4 | OCP` replotted reference curve.
- `PMC12630917`: `Figure 5b`, `Figure S8`, `Figure S9` identical/shifted arrays verified as **x-axis columns**, not measured Y intensities.
- `PMC13586381`: `Fig. 2f-h` `ISA` EXAFS reference replotted in adjacent panel; `Fig. 2i-k` smooth 2D contour grid.
- `PMC9617936`: `Figure 4a` identical arrays verified as **Raman shift x-axis**.
- `PMC10798983` & `PMC12808694` & `PMC9579180 (Manuscript Figs Data.xlsx)`: **0 genuine Y-axis anomalies**.

## 4. Privacy & Hygiene
- No non-author third-party `docProps/core.xml` creator/modifier usernames are printed.
- Zero raw email addresses and zero remote home-directory paths appear in any synced deliverable.
- Bulky temporary downloads removed from R2 after deliverable generation.
