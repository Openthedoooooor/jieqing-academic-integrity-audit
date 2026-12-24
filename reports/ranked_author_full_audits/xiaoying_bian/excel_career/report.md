# Full-Career Scientific Integrity & OOXML Source Data Audit — Xiaoying Bian (卞小莹, R50)

## 1. Identity Disambiguation
- **Canonical Name**: Xiaoying Bian (卞小莹)
- **ORCID**: `0000-0002-1356-3211` (96 ORCID DOIs retrieved via JSON API)
- **OpenAlex ID**: `A5036716997` (`works_count=110`; API works pagination rate-limited on shared IP, covered via ORCID + EuropePMC + PubMed)
- **Primary Affiliation**: Helmholtz International Lab for Anti-Infectives, State Key Laboratory of Microbial Technology, Shandong University (`[REDACTED_EMAIL]`)
- **Total raw candidates**: `301`
- **Retained career papers**: **`142`**
- **Purged homonyms**: **`159`** (including clinical/lupus `10.1007/s10875-019-00695-4`, retracted psychology `10.1007/s10803-023-06095-3`, and Qingdao spiny-lobster `Xueqiong Bian` `10.1038/s41597-024-03512-9`)
- **Master Ledger Seeds Retained**: **3/3** (`10.1038/s41467-021-24645-0`, `10.1038/s41467-023-42387-z`, `10.1038/s41467-024-54191-4`)

## 2. Official Notices Sweep (Crossref + PubMed + EuropePMC)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Unique Corrected Papers**: **2** (**3 notice DOIs**):
  1. `10.1038/s41467-024-54191-4` (*Nat Commun* 2024, Seed #3) → Author Correction `10.1038/s41467-025-56968-7` (PMID `39948095`, 2025)
  2. `10.1016/j.engmic.2021.100007` (*Engineering Microbiology* 2022, PMID `39628616`) → Erratum `10.1016/j.engmic.2023.100125` (2023) & Erratum `10.1016/j.engmic.2025.100195` (PMID `40538710`, 2025)

## 3. Full-Career Source Data Excel OOXML Audit Denominators
- **Total papers with legally harvested Source Data `.xlsx`**: **5** (all 5 are corresponding/co-corresponding!)
- **Confirmed L1**: **4 / 5 (80.0%)** — **3/3 seeds reproduced + 1 NEWLY DISCOVERED L1**
- **Qualified L2**: **0 / 5 (0.0%)**
- **Audited Clean**: **1 / 5 (20.0%)** — `10.1038/s41467-020-20548-8` (*Nat Commun* 2021, 11/11 co-corresponding, 4 xlsx, 12 sheets, `<f>=0`)
- **Split by Authorship Role**:
  - Sole corresponding last (`corresponding_last`): **3 / 3 (100.0%) Confirmed L1**
  - Co-corresponding (`co_corresponding`): **1 / 2 (50.0%) Confirmed L1**, 1 clean
  - Middle author: **0** Source Data `.xlsx` papers

## 4. Exact Cell-Level Proof of All 4 Confirmed L1 Papers

### A. NEWLY DISCOVERED L1 — `10.1038/s41589-026-02413-9` (*Nature Chemical Biology* 2026/2027, PMID `43224019`)
- **Role**: `8/8` (`corresponding_last`, sole corresponding)
- **File / Sheet**: `41589_2026_2413_MOESM6_ESM.xlsx` → `Cytotoxicity screening` (`<f>=0`)
- **Finding (`symmetric_midpoints`, `P ≈ 6.9e-11`)**: Positive control `doxorubicin` rows `E46:J48` (6 independent cell lines) are **6/6 strictly sorted ascending AND exact `R47 = (R46 + R48)/2` to IEEE precision (`err = 0`)**:
  - `HepG2` (`E46:E48`): `0.69`, `1.23`, `1.77` (±`0.54`)
  - `ACHN` (`F46:F48`): `0.57`, `0.98`, `1.39` (±`0.41`)
  - `H1299` (`G46:G48`): `1.51`, `1.63`, `1.75` (±`0.12`)
  - `HT-29` (`H46:H48`): `1.18`, `1.71`, `2.24` (±`0.53`)
  - `AGS` (`I46:I48`): `0.73`, `0.96`, `1.19` (±`0.23`)
  - `AC-16` (`J46:J48`): `0.46`, `0.53`, `0.6` (±`0.07`)
- **Fair Attribution Note**: Unlike Seed #1 (`DC5` unsorted `.xx5` half-steps), `E46:J48` are strictly sorted (`R46 < R47 < R48`), which is mathematically consistent with either synthetic midpoint generation or accidental backfill of `[mean - SD, mean, mean + SD]` into 3 replicate rows. In contrast, `R03:R36` on the same sheet are unsorted raw replicates.
- **Benign FP Traps Cleared**: `MOESM5` `Comparative proteomics data` `D2:D105 == F2:F105` (duplicate plotting column `P-VALUE` vs `P-VALUE(plot)`); `MOESM6` `Swarming motility test` (day headers `1..7` and discrete `0.1`-cm ruler measurements).

### B. Seed #1 — `10.1038/s41467-021-24645-0` (*Nat Commun* 2021, PMID `34301933`)
- **Role**: `16/16` (`corresponding_last`, sole corresponding)
- **File / Sheet**: `41467_2021_24645_MOESM7_ESM.xlsx` → `growth curve-Fig. 2a, 3a` (block `<f>=0`, sheet summary `<f>=15`)
- **Finding (`symmetric_midpoints`)**:
  - Strain `DC5` (`R23:R25`): **14/14** consecutive timepoints satisfy `R23 = (R24 + R25)/2` to exact IEEE precision (e.g., `C`: `0.731, 0.774, 0.688`; `D`: `0.975, 1.02, 0.93`; `E`: `1.16, 1.22, 1.10`; `F`: `1.695, 1.74, 1.65`; `G`: `1.835, 1.86, 1.81`).
  - Strain `DT8` (`R63:R65`): **7/14** timepoints satisfy exact symmetric midpoints (`C`: `0.754, 0.757, 0.76`; `E`: `5.44, 5.48, 5.52`; `F`: `7.61, 7.72, 7.83`; `G`: `10.04, 9.96, 9.88`; `I`: `10.42, 10.46, 10.5`).

### C. Seed #2 — `10.1038/s41467-023-42387-z` (*Nat Commun* 2023, PMID `37857663`)
- **Role**: `11/11` (`corresponding_last`, sole corresponding)
- **File / Sheet**: `41467_2023_42387_MOESM6_ESM.xlsx` → `Fig.5, Fig.S30` (block `<f>=0`, sheet summary `<f>=51`)
- **Finding (`affine_ratio_synthesis`)**: Independent mutants share locked 7-sig-fig inter-replicate ratios:
  - `RzmA* M1` (`A5:C5`): `470.4439, 465.5388, 468.5998` → `r2/r1 = 0.9895735`, `r3/r1 = 0.9960801`
  - `RzmA* M2` (`E5:G5`): `708.4999, 701.1126, 705.7226` → `r2/r1 = 0.9895733`, `r3/r1 = 0.9960800`
  - `HolA M6` (`E14:G14`): `140.0398, 130.3509, 135.5453` → `r2/r1 = 0.9308132`, `r3/r1 = 0.9679056`
  - `HolA M7` (`I14:K14`): `46.67993, 43.45029, 45.18176` → `r2/r1 = 0.9308131`, `r3/r1 = 0.9679055`
  - `HolA M8` (`M14:O14`): `54.61552, 50.83684, 52.86266` → `r2/r1 = 0.9308131`, `r3/r1 = 0.9679055`

### D. Seed #3 — `10.1038/s41467-024-54191-4` (*Nat Commun* 2024, PMID `39532871`)
- **Role**: `11/12` (`co_corresponding`) — **Author Correction `10.1038/s41467-025-56968-7`**
- **File / Sheet**: `41467_2024_54191_MOESM7_ESM.xlsx` → `fig.7` (`<f>=0`)
- **Finding (`constant_ratio_col_partial_lock`)**: `B4:C106` (`Malonyl-CoA` vs `Glidobactins`): **94/103** independent mutants have EXACT `B/C = 1.24000000` (`C/B = 0.80645161`), while **9/103** deviate (`R46: 1.480x`, `R48: 1.416x`, `R61: 1.383x`, `R67: 1.417x`, `R71: 1.339x`, `R76: 1.855x`), ruling out benign unit conversion.
