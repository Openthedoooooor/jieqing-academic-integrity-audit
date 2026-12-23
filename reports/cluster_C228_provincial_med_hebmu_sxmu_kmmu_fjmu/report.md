# Cluster C228 鈥?4 Uncovered Provincial Medical Universities Cohort #2 (N=80, Zero Pre-Sub)

- **Generated**: `2026-12-21T02:13:01Z`
- **Design**: Zero pre-subtraction, strictly stratified `N=20` distinct last-author PIs per campus (`80` papers, `80` distinct PIs, `210` Source Data Excel files, `80` PMC JATS XMLs).
- **Post-Hoc Checks**: Prior-cluster DOI/PMID overlap = **`41/80`** across `237` prior cluster dirs (reported honestly with zero pre-subtraction); Crossref/PubMed retractions = **`0/80`**; errata = **`0/80`**.
- **Headline Result**: **`1/80 (1.25%)`** verified Hard-Core **Excel L1** (`0.0%` FP, brand-new `prior_overlap=[]`), **`0/80`** `L1_ICLAC_FALSE_STR`, **`1/80 (1.25%)`** **`L2_ICLAC`** (`SMMC-7721` / `ICLAC-00160`), **`78/80`** `scanned_clean`.

## Per-University Denominators

| Hub | University | Papers | Distinct PIs | Excel Files | Excel L1 (%) | ICLAC L1 | ICLAC L2 | Total L2 | Scanned Clean | Prior Overlap | Retracted |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `HebMU` | Hebei Medical University | 20 | 20 | 35 | 1 (5.00%) | 0 | 0 | 0 | 19 | 12 | 0 |
| `SXMU` | Shanxi Medical University | 20 | 20 | 59 | 0 (0.00%) | 0 | 0 | 0 | 20 | 15 | 0 |
| `KMMU` | Kunming Medical University | 20 | 20 | 44 | 0 (0.00%) | 0 | 0 | 0 | 20 | 3 | 0 |
| `FJMU` | Fujian Medical University | 20 | 20 | 72 | 0 (0.00%) | 0 | 1 | 1 | 19 | 11 | 0 |
| **TOTAL** | **4 Provincial Med Univs (#2)** | **80** | **80** | **210** | **1 (1.25%)** | **0** | **1** | **1** | **78** | **41** | **0** |

## Verified L1 Finding (0.0% FP, Brand-New)

- **`HebMU` 鈥?`PMID=41392079` | `DOI: 10.1038/s41467-025-67707-3` | *Nature Communications* (2025) | Last Author: `Mei Han` (Hebei Medical University)**
  - **File**: `41467_2025_67707_MOESM6_ESM.xlsx` (`Supple-Figure 8` vs `Figure 2`). Prior-cluster overlap: **`NONE (brand-new)`**.
  - **Evidence**: Between `Supplementary Fig. 8a` (`WT+DSS`, n=10 mice) and `Figure 2b` (`Sm22伪fl/fl+DSS`, n=10 mice), **48/61** numeric `% of initial weight` values (Days 1鈥?) are identical to 5 decimal places, **while 13 cells are selectively edited/altered**, including **5 exact integer shifts preserving all 5 fractional digits**:
    - `Day 5 Mouse#6`: `85.32948` vs `91.32948` (**diff = `-6.00000`**)
    - `Day 6 Mouse#7`: `75.55814` vs `82.55814` (**diff = `-7.00000`**)
    - `Day 7 Mouse#5`: `72.98844` vs `73.98844` (**diff = `-1.00000`**)
    - `Day 7 Mouse#6`: `69.52941` vs `73.52941` (**diff = `-4.00000`**)
    - `Day 7 Mouse#7`: `64.67442` vs `72.67442` (**diff = `-8.00000`**)
    - Plus `Day 3 Mouse#2` (`101` vs `100`), `Day 5 Mouse#7` (`86` vs `90`), and **3 dead-to-alive discrepancies** (`鈥斺€擿 in `SFig 8a` vs `85.02994`, `78.14208`, `73.22404` in `Fig 2b`). Joint probability under natural measurement or honest shared-control reuse: $P < 10^{-25}$.
  - **Status**: Unretracted, no erratum found.

## Verified L2 Finding (ICLAC v14 Misidentified Cell Line)

- **`FJMU` 鈥?`PMID=40185866` | `PMC11971430` | `DOI: 10.1038/s42003-025-07867-6` | *Communications Biology* (2025) | Last Author: `Yuanzhong Chen` (Fujian Medical University)**
  - **Line**: **`SMMC-7721`** (`ICLAC-00160`, HeLa-contaminated; **17 mentions** including in vitro proliferation/migration/invasion, nude-mouse xenografts, and tail-vein metastasis). Prior-cluster overlap: **`C105,M1,M6`**.
  - **Grading rationale**: States cells purchased from *National Collection of Authenticated Cell Cultures (Shanghai, China)*; no explicit false STR authentication claim, hence graded **`L2_ICLAC`** (not `L1_ICLAC_FALSE_STR`).
  - **Status**: Unretracted, no erratum found.

## False Positives Ruled Out (0.0% FP Discipline)

- **ICLAC v14 numeric FPs rejected (2/2)**: `HebMU 40011699` (`222` inside table string `22.2`) and `SXMU 41275070` (`n = 200, 493, 918, 222` sample size).
- **Excel benign FPs rejected**: `FJMU 40883562` (`=H6/1.178661868` control-mean normalization), `FJMU 41290612` (FTIR wavenumber x-axis), `FJMU 41350535` (shared UV-vis baseline curve), `FJMU 41634025` (microbiome reference matrix in Fig 1a/S5), `FJMU 40069413` (ELISA curve), `FJMU 42830288` (scRNA-seq expression matrix), `FJMU 40050691` (Time x-axis), `HebMU 40200050` (pooled vs stratified control cohort), `SXMU 42736288`/`KMMU 42336864` (KEGG `p.adjust`/`qvalue`), `SXMU 37741915` (blank-subtracted OD).
