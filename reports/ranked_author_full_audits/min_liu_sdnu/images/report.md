# Modality 3 Report — Rank 118: Min Liu (刘敏) Legal OA Image Forensics

- **Target**: Min Liu (`刘敏`, Center for Cell Structure and Function / College of Life Sciences, Shandong Normal University; formerly Nankai University — cytoskeleton / microtubules / cilia / Jun Zhou lab)
- **ORCID**: `0000-0002-1626-7100` | **OpenAlex**: `A5100343883`
- **Seeds**: `10.1038/s41467-026-76995-2` (`PMC13590520`, **CLEAN**), `10.1371/journal.pbio.3003975` (`PMC13541193`, **CLEAN**)
- **Overall Verdict**: **CLEAN (`0` verified L1/L2 image duplications across `50/50 = 100.0%` core-lab papers; `1/1` quarantined same-university non-core-lab paper also CLEAN)**

## 1. Extreme Homonym Firewall & Shared-Lab Attribution

- **Stage-1 purged homonyms**: **120** (`external_institution_homonym`: 37; `no_min_liu_author_exact`: 57; `homonym_non_core_lab`: 24; `homonym_nonbio_chem_materials`: 2).
- **Stage-2 same-university non-core-lab quarantine**: **4** papers from SDNU *Institute of Biomedical Sciences* (not Center for Cell Structure and Function, not Jun Zhou lab, not cytoskeleton/cilia): PMIDs `36815049` (Changliang Shan), `35070495` (Chenghao Xuan, `PMC8760531`), `33307143` (Yan Chen), and `32931886` (Yijie Wang), plus linked erratum `40486830` (`10.1016/j.apsb.2025.02.006`).
- **Linked core-lab notice**: `32373226` (`10.7150/thno.45566`, erratum for `10.7150/thno.9727`, Nankai/Jun Zhou lab; original article not in S3 OA harvest).

## 2. Exact Clean Denominators (R2 AWS S3 Native-DPI Harvest)

| Metric | Count |
|---|---:|
| PMCID articles attempted (AWS S3 `pmc-oa-opendata`) | 89 |
| Downloaded successfully (`pmc_s3_native_figs`) | 51 (`50` core-lab + `1` quarantined `PMC8760531`) |
| Unavailable in S3 OA bucket | 38 |
| **Core-lab native-DPI figures** | **306** |
| **Core-lab extracted atomic panels** | **1,625** (`1,669` incl. quarantined) |
| Valid RootSIFT panels (`step3_cv_screen.py`) | 1,623 |
| Intra-paper pairs checked | 41,000 |
| Cross-paper candidates | **0** |
| Intra-paper CV candidates | 146 (`50` with `hp_ncc >= 0.75`) |
| Deduplicated evidence plates rendered | 52 |
| Plates visually inspected locally (`MediaResolution="high"`) | 46 (plus MD5 confirmation of 8 S3 duplicate HTML plates in `PMC12238530`) |
| **Verified L1 / L2 cross-condition duplications** | **0 / 0** |

### Core-Lab Breakdown (`n = 50` Harvested Papers)
- **Institution/Era**: `SDNU_China`: **38**, `Nankai_China`: **12**
- **Proofig Era**: Pre-Proofig (`<=2020`): **38** (`76.0%`), Post-Proofig (`>=2021`): **12** (`24.0%`)
- **Co-authorship with Jun Zhou**: `shared_with_Jun_Zhou = True`: **44**, `False`: **6**
- **Author Role**: `last`: **16**, `senior_co`: **21**, `middle`: **11**, `first`: **2**

## 3. Notable Automated CV Alerts Resolved as Benign / Packaging Artifacts (0% FP)

- **`PMC12238530` (*EMBO reports* 2025, `plate_01`–`plate_08`)**: MD5 hash confirmed **4 byte-identical duplicate figure files** in the PMC OA S3 package (`Fig10_HTML==Fig6_HTML`, `Fig12_HTML==Fig8_HTML`, `Fig2_HTML==Fig3_HTML`, `Fig4_HTML==Fig7_HTML`) — publisher packaging artifact, NOT cross-condition reuse.
- **Seed papers (`PMC13590520`, `PMC13541193`)**: All CV hits verified at high resolution as legitimate split-channel fluorescence views, condensate merge diagrams, text labels (`IB: GFP`, `IB: ADMA`), or distinct Western blots (e.g., Retina vs Kidney).
- **Remaining 2014–2026 plates**: All verified as benign schematics, structural docking comparisons (`Y247`/`Y247F`/`Y247D`), shared baseline table rows, chart/grid layout template similarities, or distinct Western blots.

## 4. Hygiene & Cleanup
- Bulky temporary directories (`tmp_raw_figs`, `tmp_panels`, `tmp_xml`) deleted on R2.
- Zero server home-directory path leaks and zero raw emails across synced JSON/MD deliverables.
