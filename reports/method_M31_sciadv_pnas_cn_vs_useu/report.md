# Methodology Wave M31: Zero-Pre-Subtraction, Blinded *Science Advances* & *PNAS* Source Data Excel Benchmark (CN vs US/EU)

- **Design**: Exact journal-matched `60` pure Mainland China (`30 Sci Adv + 30 PNAS`) vs `60` pure US/EU (`30 Sci Adv + 30 PNAS`) = **`120` papers (`301` valid Source Data workbooks)**, `2023–2026` OA papers downloaded directly from AWS S3 `pmc-oa-opendata` on R2.
- **Sampling & Zero Pre-Subtraction**: Strictly ordered by publication date (`sort=P_PDATE_D desc`) via Europe PMC REST API with **zero pre-subtraction** of known hits. Multi-region CN+US/EU collaborations and HK/MO/TW affiliations were excluded from both arms for clean attribution.
- **Strict Blinding**: All 120 papers were masked under SHA-256 derived opaque IDs (`M31-001`..`M31-120`) BEFORE forensic scanning and manual triage. All candidate sheets were audited with **full untruncated sheet names and row/column headers** and zero `<f>` formula ambiguity. Grades were cryptographically locked in `blind_grades_locked.json` (`sha256: 193edcd488f9898092edd8fc2000498e82415b344efeba7a1e0d91a2ec6dc1f0`) **prior** to unblinding.

## Head-to-Head Unbiased Results (CN vs US/EU)

| Stratum | Arm | N Papers | Attempted (Yield) | Workbooks | L1 | L1 Rate (95% Wilson CI) | L2 | Fisher Exact p (two-sided) |
|---|---|---:|---:|---:|---:|---|---:|---|
| **Overall** | Mainland China | 60 | 237 (25.3%) | 139 | **1** | **1.67%** [0.29%, 8.86%] | 1 | `OR = 1.00, p = 1.0000` |
| **Overall** | US/EU | 60 | 310 (19.4%) | 162 | **1** | **1.67%** [0.29%, 8.86%] | 0 | — |
| ***Science Advances*** | Mainland China | 30 | 133 (22.6%) | 65 | **1** | **3.33%** [0.59%, 16.67%] | 1 | `OR = 1.00, p = 1.0000` |
| ***Science Advances*** | US/EU | 30 | 138 (21.7%) | 75 | **1** | **3.33%** [0.59%, 16.67%] | 0 | — |
| ***PNAS*** | Mainland China | 30 | 104 (28.8%) | 74 | **0** | **0.00%** [0.00%, 11.35%] | 0 | `OR = nan, p = 1.0000` |
| ***PNAS*** | US/EU | 30 | 172 (17.4%) | 87 | **0** | **0.00%** [0.00%, 11.35%] | 0 | — |

- **Sub-region Breakdown**: `CN|Sci Adv`: 30; `CN|PNAS`: 30; `US|Sci Adv`: 18; `EU|Sci Adv`: 11; `EU+US|Sci Adv`: 1; `US|PNAS`: 19; `EU|PNAS`: 11.

## Cross-Publisher Firewall Matrix Comparison

| Publisher / Cohort | Design (CN vs US/EU) | CN L1 Rate | US/EU L1 Rate | Firewall Tier |
|---|---|---:|---:|---|
| ***PNAS* (M31)** | 30 vs 30 | **0.00%** | **0.00%** | **Tier-1 Ultra-Tight** |
| ***JCI* (M27)** | 60 vs 60 | **0.00%** | **1.67%** | **Tier-1 Ultra-Tight** |
| ***EMBO Press* (ref)** | 60 | **1.67%** | — | **Tier-1 Ultra-Tight** |
| ***Nature* Flagships (M26)** | 100 vs 100 | **3.00%** | **0.00%** | **Tier-2 Moderate** |
| ***Science Advances* (M31)** | 30 vs 30 | **3.33%** | **3.33%** | **Tier-2 Moderate (Parity)** |
| ***PLOS Biol / eLife* (M28)** | 60 vs 60 | **3.33%** | **0.00%** | **Tier-2 Moderate** |
| ***Nature Communications* (M16 ref)** | 80 | **8.75%** | — | **Open / Low-Friction Baseline** |

## Pre-Unblinding Locked Findings

### Mainland China Hits (`verified_new_hits.csv` ONLY)

1. **`M31-034` — L1** (CN, *Science Advances* 2026)
   - **DOI**: `10.1126/sciadv.aed2040` | **PMCID**: `PMC13787463` | **Senior Author**: Zhou T (Jiangnan University, Wuxi, China)
   - **Title**: *Roseburia intestinalis* counteracts TBEP-exacerbated atherosclerosis.
   - **Evidence**: Sheet `'Figure 1E-I'` (`<f>=0`): **20/20** exact 9-decimal-place clones between **Figure 1H** (`Intestinal TBEP(ng/g)`, col P, R3–R22) and **Figure 1I** (`Fecal TBEP(ng/g)`, col T, R3–R22) across `Mild1`–`Mild10` and `Severe1`–`Severe10` (e.g., `0.018053682`, `0.023144806`, `0.012046397`, `0.123447041`, `0.150427953`). Note: inadvertent copy-paste vs intentional reuse cannot be adjudicated from Excel alone.

2. **`M31-047` — L2** (CN, *Science Advances* 2026)
   - **DOI**: `10.1126/sciadv.aec0867` | **PMCID**: `PMC13715693` | **Senior Author**: Zhang B (Shenzhen Bay Laboratory / Peking University, China)
   - **Title**: Trans-synaptic interaction of orphan GPCR GPR88 and adhesion GPCR BAI3 through C1ql1 maintains synapse integrity.
   - **Evidence**: Sheet `'Figure 4'` (`Panel E`, `Gq`, `I3:K10`) === Sheet `'Figure S10'` (`Panel D`, `GPR88`, `AI3:AK10`), `24/24` exact cells (`<f>=0`). Likely legitimate reuse of the same WT `GPR88+Gq` positive-control curve across main and supplementary panels; conservatively graded L2 (not counted in L1).

### US/EU Quarantined Control Hit (`international_control_hits.csv` ONLY)

1. **`M31-067` — L1** (US, *Science Advances* 2026 — **QUARANTINED**)
   - **DOI**: `10.1126/sciadv.aec6421` | **PMCID**: `PMC13885342` | **Senior Author**: Kaiser RI (University of Hawai'i at Manoa, Honolulu, HI, USA)
   - **Title**: Photochemistry of singly levitated benzene ice crystals and implications to Titan's atmospheric hydrocarbon cycle.
   - **Evidence**: Sheet `'Raman spectra during reaction'` (`<f>=0`, `999` spectral points):
     - `t=1600` vs `t=1400`: **999/999 exact identical points** (`mean_ratio = 1.00000000, std = 0.0`)
     - `t=1200` vs `t=1400`: **999/999** points equal `1.02548278 × t=1400` (`cv = 5.83e-6`)
     - `t=1800` vs `t=1400`: **999/999** points equal `0.94361739 × t=1400` (`cv = 5.89e-5`)
     - `t=2000` vs `t=1400`: **999/999** points equal `0.87399999 × t=1400` (`cv = 1.52e-7`)
     - Early timepoints `t=0..800` are fully independent (`cv = 3.14–13.10`). Raw detector spectra are required to distinguish steady-state rescaling/copy error from synthetic fabrication.

## Benign False-Positive Traps Ruled Out (0.0% FP Discipline)
- **`M31-011`** (`offset_formula`): `*295`, `*9500`, `*74000`, `*43`, `*19`, `*39` dilution/unit scaling; `2^-ΔCt` vs `Related to 1` qPCR normalization (`ratio=2.7`, `cv=1.6e-15`).
- **`M31-018`** (`exact_midpoint`): Symmetric confidence interval `D2 = (D2_CI1 + D2_CI2)/2`.
- **`M31-028`** (`const_ratio`): Thermodynamic partition calculation `H2O-Phl calc*` vs `H2O-Melt calc**` (`1/0.58`).
- **`M31-039`** (`offset_formula`): Division by `46` chromosomes/samples.
- **`M31-053`** (`exact_col_clone`): `Fig 1L Bitten` vs `Fig 3E BWT` (`Bitten WT` reference group replotted).
- **`M31-061`** (`keyboard_walk`): 5 random 6-dp substrings in smooth OD600 growth curves.
- **`M31-064`** (`exact_midpoint`): `SNP position = (Gene start + Gene end)/2` (±250 kb window).
- **`M31-114`** (`exact_col_clone`): `var(β)` identical across balanced-N timepoints (`day1==day7`, `day0==day3`) from pooled-variance linear mixed model.
- **`M31-117`** (`exact_midpoint`): `BaseMean_DESeq2 = (BaseMean_KHB + BaseMean_8-oxoGTP)/2`.
- **`M31-119`** (`exact_col_clone`): 2-source mixing model `SE(p) === SE(1-p)`.

## Quarantine & Attribution Policy
- Mainland China hits are written **ONLY** to `verified_new_hits.csv`.
- US/EU hits are strictly quarantined in `international_control_hits.csv`.
