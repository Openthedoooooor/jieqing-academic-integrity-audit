# Task Force BH-6: Bo Huang Campus-IP / Non-OA Forensic Audit Report

**Date:** 2026-12-20  
**Corpus:** `121` disambiguated true-Immunologist Bo Huang papers (`true_bohuang_non_oa_manifest.csv`)  
**Policy Compliance:** Polite HTTP (`0.85s` sleep, zero CAPTCHA/Cloudflare bypass, strict `403` stop).

## Executive Summary
| Metric | Count |
|---|---:|
| Disambiguated input papers | **121** |
| Papers unlocked with downloaded PDF / Source Data files | **31** |
| Main + supplemental PDFs downloaded (verified `%PDF`) | **31** |
| Source Data archives/workbooks downloaded (`.xlsx` / `.zip`) | **16** (+ 7 unpacked EMBO `.xlsx`) |
| Novel verified **L1** hits (`doi_overlap == 0`, 0.0% FP) | **1** |
| Novel verified **L2** hits | **0** |
| Candidate flags audited & **rejected as benign** | **3** (`29491374`, `26268733`, `33274785`) |
| Previously audited hits excluded (`doi_overlap == 0`) | **1** (`35377064`, BH-1 L2) |
| Papers remaining blocked / needing user browser download | **86** |

## Verified Novel L1 Hit (`doi_overlap == 0`)

### `PMID 38099490` — *The Journal of Clinical Investigation* (2023 Dec 15)
- **Title:** *Aryl hydrocarbon receptor sulfenylation promotes glycogenolysis and rescues cancer chemoresistance*
- **DOI:** `10.1172/jci170753` | **PMCID:** `PMC10721154`
- **Authors:** **Nannan Zhou** (1st) ... **Huafeng Zhang** (11th), **Ke Tang** (12th), **Jingwei Ma** (13th), **Jiadi Lv** (14th), **Bo Huang** (15th/15, last author)
- **OOXML Provenance:** `JCI170753.sdval.xlsx` (`docProps/core.xml` `dc:creator="周楠楠"`, `created=2023-05-12T11:15:00Z`, `modified=2023-11-16T16:09:23Z`)
- **Live Status:** **LIVE, UNRETRACTED, ZERO ERRATA** (`Crossref update-to: None`, verified 2026-12-20)
- **Forensic Evidence (Three Independent Zero-Formula Signatures):**
  1. **Cross-Panel Verbatim Copy + Exact `±100.0000000` Integer Shift (`Supplementary Figure 7`, `S7L` vs `S7M`):**
     - Official caption (`JCI170753_supp.pdf`, p.17): *(L) MMTV-PyMT mice were administrated with DDP. The tumor growth was monitored. (M) Tumor growth kinetics of the three groups of mice (Non-R/Control, R-Ctrl/Resistance and R-DDP/Resistance with DDP). H, I, K, L, M, n=5 mice.*
     - Comparing `S7L` **`ddp` group Days 30–38 (`R266:R270`)** vs `S7M` **`PyMT non-R` Control group Days 0–8 (`R275:R279`)**:
       - **Days 0, 2, 6, 8 (`R275, R276, R278, R279`)**: **20/20 cells** are exact verbatim copies to **6 decimal places**.
       - **Day 4 (`R277` vs `R268`)**: **ALL 5/5 mice** undergo exact **`±100.0000000` integer shifts** preserving all 6–7 decimal digits:
         - Mouse 1: `548.4201984` → `448.4201984` (**`-100.0000000`**)
         - Mouse 2: `263.723472` → `363.723472` (**`+100.0000000`**)
         - Mouse 3: `469.459288` → `369.459288` (**`-100.0000000`**)
         - Mouse 4: `241.818048` → `341.818048` (**`+100.0000000`**)
         - Mouse 5: `444.8832` → `344.8832` (**`-100.0000000`**)
  2. **Systemic Zero-Formula Hardcoded Midpoints (`Figure 5B` & `Supplementary Figure 5B`):**
     - `sheet5.xml` (`Figure 5B`, `<f>=0`) and `sheet12.xml` (`Supp Fig 5B`, `<f>=0`): **28/28 consecutive rows** (`7/7` control + `7/7` ddp; `7/7` control + `7/7` 5fu) have `col3 == (col1 + col2)/2` exact to **9–10 decimal digits** (max error `5.0e-10`) with **zero `<f>` formulas**.
  3. **Keyboard-Typed 7-Decimal Runs:**
     - `Figure 2`: `0.5012345` (`R17C14`), `0.3114321` (`R3C5`), `0.9564321` (`R5C3`), shared 5-digit tail `.26547` across two columns on the same row (`0.28026547` & `3.0026547`).
     - `Supp Fig 3`: `0.5432132` (`R4C7`).
     - `Supp Fig 7`: `4.234561` (`R28C9`).

## Per-Publisher Denominators
| Publisher | Total | Unlocked w/ Files | HTML 200 (No Data) | Blocked / Needs Browser | PDFs | Data Files | New L1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nature Portfolio (nature.com) | 28 | 22 | 6 | 0 | 22 | 0 | 0 |
| Springer / BMC | 10 | 7 | 3 | 0 | 7 | 14 | 0 |
| JCI (jci.org / CloudFront) | 2 | 1 | 1 | 0 | 2 | 1 | 1 |
| EMBO Press (embopress.org) | 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| Elsevier / Cell Press | 22 | 0 | 0 | 22 | 0 | 0 | 0 |
| AACR | 13 | 0 | 0 | 13 | 0 | 0 | 0 |
| Wiley | 10 | 0 | 0 | 10 | 0 | 0 | 0 |
| Taylor & Francis | 8 | 0 | 0 | 8 | 0 | 0 | 0 |
| Science / AAAS | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| Other | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| J Immunol (AAI) | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| PNAS | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| Frontiers (frontiersin.org) | 2 | 0 | 2 | 0 | 0 | 0 | 0 |
| MDPI (mdpi.com) | 2 | 0 | 2 | 0 | 0 | 0 | 0 |
| ASH (Blood) | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| ACS | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| Oxford Univ Press | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| Rockefeller Univ Press (JEM) | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| SAGE | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| Wolters Kluwer / CMJ | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| Research / AAAS SPJ | 1 | 0 | 0 | 1 | 0 | 0 | 0 |

## Rejected Candidates (0.0% False Positive Discipline)
- **`PMID 29491374` (`10.1038/s41467-018-03225-9`, *Nat Commun* 2018):** `dHash Hamming=1` on page 4 visually verified as benign empty white FACS histogram frames (`Fig. 2g/h`, distinct peaks `9.40/2.35/11.0/8.63` and `16.4/2.59/14.6/12.0`).
- **`PMID 26268733` (`10.1038/ncomms8951`, *Nat Commun* 2015):** `vector_curve_dups` (`n_pts=15`) visually verified as repeated printed diagram/asterisk glyphs on pages 9 and 12.
- **`PMID 33274785` (`10.15252/embj.2020106123`, *EMBO J* 2021):** `EV2B` / `EV2C` 2-dp AFM stiffness tables (`creator="X1-yuying"`) failed column-permutation null test (`EV2B`: `0.242` vs `0.220±0.020`, `z=+1.10`; `EV2C`: `0.068` vs `0.059±0.011`, `z=+0.82`).
- **`PMID 35377064` (`10.1007/s13238-022-00915-5`, *Protein & Cell* 2022):** Already recorded in BH-1 as **L2** (`excluded`, `doi_overlap == 0`).
