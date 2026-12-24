# Modality 3 Image Forensics Report — Rank 141 (`overall_rank 143`): Zhenji Gan (`甘振继`)

- **Institution**: Model Animal Research Center, Nanjing University / Nanjing Drum Tower Hospital
- **Identity Anchors**: ORCID `0000-0001-5940-207X` | OpenAlex `A5059667799`
- **Seed DOIs**: `10.1038/s41467-023-42690-9` (`PMC10628247`), `10.1038/s41467-025-66684-x` (`PMC12749971`)
- **Final Image Integrity Verdict**: **CLEAN — `0` L1 / `0` L2 / `0` L3** confirmed or suspicious image duplications across **24** legal OA papers (**203** native figures, **912** extracted subpanels).

## 1. Strict Homonym-Firewalled Corpus Denominators

| Dimension | Total Verified (n=54) | With PMCID (n=37) |
|---|---:|---:|
| **Era: pre-2022** | 27 | 20 |
| **Era: 2022–2026** | 27 | 17 |
| **Affiliation: NJU** | 46 | 32 |
| **Affiliation: US** | 2 | 2 |
| **Affiliation: unknown** | 6 | 3 |
| **Role: last / corr** | 21 | 14 |
| **Role: middle** | 29 | 20 |
| **Role: first** | 4 | 3 |

- **PubMed ESearch PMIDs**: 54 (`openalex_raw_works_scanned`: 0; corpus anchored via PubMed EFetch XML + EuropePMC ORCID/OA).
- **Rejected Homonyms / Unverified Records**: **6** (early SIBS-era or blank-affiliation PubMed records that did not pass the strict automated NJU/US/ORCID firewall).

## 2. Legal OA Figure Harvest & 2-Stage CV Screening

- **Harvest source**: AWS S3 `pmc-oa-opendata` (4 workers, `OMP_NUM_THREADS=4`).
- **Papers harvested with native figures**: **24 / 37** PMCID papers (`13` unavailable on S3). Both seed papers were harvested at native resolution (`PMC10628247`: 8 figs / 50 panels; `PMC12749971`: 9 figs / 62 panels).
- **Figures / panels screened**: **203** native figures → **912** extracted subpanels (`900` feature-extracted, `12` skipped low-texture).
- **Pairs screened**: **22,696** intra-paper pairs + **404,550** cross-paper Stage-1 dHash/Bio-HP-NCC pairs (**338** cross-paper Stage-2 RootSIFT/RANSAC verified).
- **CV candidates surfaced**: **39** (`27` intra-figure, `12` intra-paper cross-figure, **`0`** cross-paper).

## 3. Mandatory High-Resolution Visual Gate (`read_file`, 0% FP)

- **Plates inspected locally (`MediaResolution="high"`)**: **29** image plates covering **28** unique candidate pairs (top 26 ranked pairs + 2 extra blot/photo pairs + 1 zoomed stacked membrane verification plate for `PMC10849678` Fig 4F).
- **Remaining 11 unrendered candidates**: all low-scoring (`score <= 0.539`) chart/plot pairs (`chart_or_blot`).
- **Outcome**: **28 / 28 benign false positives (FP)** — including graphical abstract schematic reuse (`PMC9008465` Fig 9 ↔ GA), KEGG/GO diagrams, GSEA/GTT/ITT/O2-flux/bar charts, distinct Co-IP/blue-native/TFEB Western blots, distinct `BsaWI` restriction-digest gels, distinct `MitoTimer` fiber micrographs, and distinct `Hil6rKO` vs `HStat3KO` cardiac cohorts.
- **Extra deep-check (`PMC10849678`, `10.1126/sciadv.adj2752`, Fig 4F)**: `plate_27_zoom_stacked_PMC10849678.jpg` confirmed that the `WT FNIP1 Tg` and `FNIP1 S220A Tg` immunoblots are **distinct physical membranes/exposures** (different `CTL/Torin1` `TFEB` sharpness/ladder profiles, distinct dust dots above `Exe S220A Tg` `pTFEB`, distinct `TFEB` band spacing; high NCC was solely from parallel 10-lane layout geometry).

## 4. Live Crossref Retraction / Correction Audit (All 54 Verified Papers)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Author Corrections (2, both paywalled / outside S3 OA image set)**:
  - `10.1038/s41556-023-01155-3` (*Nature Cell Biology* 2023) → Author Correction `10.1038/s41556-026-02156-8` (2026)
  - `10.1038/s42255-024-01176-8` (*Nature Metabolism* 2025) → Author Correction `10.1038/s42255-025-01232-x` (2025)
- **Self-update notice**: `10.1371/journal.pgen.1009488` (`PMC8031738`, `new_version`).
