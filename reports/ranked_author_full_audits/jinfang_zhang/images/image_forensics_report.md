# Modality 3 — Legal OA Image Forensics Report: Jinfang Zhang (张金方, Rank 76)

- **Identity Anchor**: ORCID `0000-0001-8487-6007` | OpenAlex `A5100692119` | **Medical Research Institute, Wuhan University** (`WHU_PI` era) & earlier **Beth Israel Deaconess Medical Center / Harvard Medical School, Wenyi Wei lab** (`BIDMC_postdoc` era).
- **Homonym Guardrail**: OpenAlex `A5100692119` erroneously merges unrelated homonyms (Guangzhou University of Chinese Medicine, Hong Kong Baptist University, CUHK, Tianjin Agricultural University, etc.) and also encountered `HTTP 429` shared-IP daily quota. Corpus discovery was therefore strictly anchored via **ORCID + EuropePMC + NCBI ID Converter** to `WHU_PI` and `BIDMC_postdoc` affiliations (`8` homonym records purged).
- **Overall Result**: **`0` confirmed image duplications (L1)**, **`0` qualified visual concerns (L2)** across **`17` harvested legal OA papers** (`11` `WHU_PI`, `6` `BIDMC_postdoc`), **`350` screened biological image panels**, **`1,290` Stage-1 candidate pairs**, and **`12` high-resolution visually inspected evidence plates** (`12/12` cleared as benign layout/template matches; `0%` false positives).

## 1. Exact Clean Denominators

| Stage | Count | Breakdown |
|---|---:|---|
| Disambiguated corpus records kept | **62** | `28` `WHU_PI` (2019–2026) + `34` `BIDMC_postdoc` (pre-2022/Wei lab) |
| Purged homonyms | **8** | Non-WHU/non-BIDMC homonyms excluded |
| Records with PMCID | **49** | Incl. 2 correction notices |
| Errata / Author Correction notices | **4** | `0` retractions |
| Target OA/PMCID papers probed on PMC OA S3 | **47** | Excludes correction notices |
| Papers with full-res S3 figures extracted | **17** | **`11` `WHU_PI`** (2022–2026) + **`6` `BIDMC_postdoc`** (2016–2021) |
| Raw sub-panels extracted | **667** | `blot_candidate` 192, `blot_or_gray` 177, `chart_or_diagram` 176, `histology_or_ihc` 72, `fluorescence_like` 25, `tem_or_gray_micro` 14, `other_image` 11 |
| Bio-image panels passing junk filter | **350** | Screened intra-paper & cross-paper (dihedral transforms) |
| Stage-1 candidate pairs | **1,290** | `1,285` extra intra-paper ORB pairs |
| Stage-2 verified figure-pairs | **12** | `12` intra-paper, **`0` cross-paper** (`16` total panel pairs) |
| Visually inspected plates (`read_file`, `high`) | **12** | **`0` L1, `0` L2, `12` clean benign** |

## 2. Live Errata & Retractions Check

No retractions were found. Four published **Author Correction / Correction** notices are linked to this author:
1. **[2025] *Nature Communications*** (`10.1038/s41467-025-61049-w`, `PMC12181289`) — Author Correction to *ERK and USP5 govern PD-1 homeostasis via deubiquitination to modulate tumor immunotherapy* (`WHU_PI`).
2. **[2023] *Cell Death and Differentiation*** (`10.1038/s41418-022-00978-1`) — Correction to *Prostate-specific oncogene OTUD6A promotes prostatic tumorigenesis via deubiquitinating and stabilizing c-Myc*.
3. **[2021] *Cell Research*** (`10.1038/s41422-020-00406-4`) — Author Correction to *Skp2 dictates cell cycle-dependent metabolic oscillation between glycolysis and TCA cycle*.
4. **[2019] *Nature*** (`10.1038/s41586-019-1351-8`) — Author Correction to *Cyclin D-CDK4 kinase destabilizes PD-L1 via cullin 3-SPOP to control cancer immune surveillance* (`BIDMC_postdoc`).

## 3. High-Resolution Visual Inspection Ledger (12/12 Cleared Benign)

| # | Plate | PMCID (Year) | Era | Journal | Pair | Verdict | Reason |
|---:|---|---|---|---|:---:|:---:|---|
| 01 | `plates/plate_001_intra.png` | `PMC10424212` (2023) | `WHU_PI` | *JBC* | INTRA | CLEAN | Distinct GSEA plots (TCGA vs GSE16432; different NES/FDR & curves) |
| 02 | `plates/plate_002_intra.png` | `PMC13486727` (2026) | `WHU_PI` | *Cancer Commun* | INTRA | CLEAN | Distinct flow plots (BMDMs 13.8/18.5/11.9% vs *Sucnr1*⁻/⁻ 22.9/23.2/21.1%) |
| 03 | `plates/plate_003_intra.png` | `PMC10199079` (2023) | `WHU_PI` | *Nat Commun* | INTRA | CLEAN | Distinct blots (Fig 4b HA-KRAS/PD-1-cFlag vs Fig 4c Flag-BRAF/PD-1-cHA) |
| 04 | `plates/plate_004_intra.png` | `PMC11032464` (2024) | `WHU_PI` | *PNAS* | INTRA | CLEAN | Distinct blots (Fig 3F HCT116 vs Fig 3J SW620; header template match) |
| 05 | `plates/plate_005_intra.png` | `PMC13486727` (2026) | `WHU_PI` | *Cancer Commun* | INTRA | CLEAN | Distinct bar charts (NSUN2 vs NSUN2^MUT) |
| 06 | `plates/plate_006_intra.png` | `PMC10199079` (2023) | `WHU_PI` | *Nat Commun* | INTRA | CLEAN | Distinct Co-IP blots (Fig 2a Jurkat vs Fig 2b mouse primary CD3+ T cells) |
| 07 | `plates/plate_007_intra.png` | `PMC8971425` (2022) | `WHU_PI` | *Nat Commun* | INTRA | CLEAN | Distinct Ub blots (Fig 3n Flag-TRAF6 WT/C70A vs Fig 3o Flag-USP8 titration) |
| 08 | `plates/plate_008_intra.png` | `PMC5754234` (2018) | `BIDMC_postdoc` | *Nature* | INTRA | CLEAN | Distinct blots (Fig 5e/f HeLa IFNγ vs Fig 5g/h/k HA-c-Myc/MC38/B16-F10) |
| 09 | `plates/plate_009_intra.png` | `PMC10424212` (2023) | `WHU_PI` | *JBC* | INTRA | CLEAN | Distinct CHX chase blots (Fig 2G MV4-11 0/2/4/6h vs MOLM-13 0/3/6/9h) |
| 10 | `plates/plate_010_intra.png` | `PMC10199079` (2023) | `WHU_PI` | *Nat Commun* | INTRA | CLEAN | Distinct blots (Fig 3n IP:HA WT/T234A vs Fig 3p IP:PD-1 Trametinib) |
| 11 | `plates/plate_011_intra.png` | `PMC13538656` (2026) | `WHU_PI` | *Nat Commun* | INTRA | CLEAN | Distinct blots (Fig 3 *Listeria* splenic CD4+ T vs Fig 5 Th1 Input/IP:αSTAT4) |
| 12 | `plates/plate_012_intra.png` | `PMC13538656` (2026) | `WHU_PI` | *Nat Commun* | INTRA | CLEAN | Distinct blots (Fig 5 HA-HCK WT/mutants vs Fig 6J Th1 Scramble/shRPL36A) |

## 4. Harvested Legal OA Papers (`n = 17`)

- **`WHU_PI` era (`n = 11`)**: `PMC12955980` (2026, *Adv Sci*), `PMC13486727` (2026, *Cancer Commun*), `PMC13538656` (2026, *Nat Commun*), `PMC13658228` (2026, *Nat Commun*), `PMC12056969` (2025, *Cell Insight*), `PMC12084640` (2025, *Nat Commun*), `PMC11032464` (2024, *PNAS*), `PMC10199079` (2023, *Nat Commun*), `PMC10424212` (2023, *JBC*), `PMC8971425` (2022, *Nat Commun*), `PMC9005924` (2022, *Clin Transl Med*).
- **`BIDMC_postdoc` era (`n = 6`)**: `PMC8433397` (2021, *Nat Commun*), `PMC7484128` (2020, *Nat Cell Biol*), `PMC5754234` (2018, *Nature*), `PMC5768788` (2018, *Nat Commun*), `PMC5625299` (2017, *Nat Med*), `PMC4860961` (2016, *Cell Discov*).
