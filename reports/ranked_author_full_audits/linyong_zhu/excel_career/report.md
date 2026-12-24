# Full-Career Integrity & Source Data Excel OOXML Audit — R32 Linyong Zhu

- **ORCID**: `0000-0002-0398-7213` | **OpenAlex**: `A5006050211`
- **Primary Institutional Timeline (OpenAlex / PubMed)**: Technical Institute of Physics and Chemistry, CAS (1999–2009) → Washington State University (2005–2012) → East China University of Science and Technology (ECUST, 2009–2025; State Key Laboratory of Bioreactor Engineering, 2014–2025) → Shanghai Jiao Tong University (SJTU, 2021–2026)
- **Total Retained Career Papers**: **168** (`corresponding_last`: 79, `co_corresponding`: 20, `first`: 9, `middle`: 60)
- **Purged Homonyms / Unverified Records**: **6** (1 confirmed industrial homonym: *Taizhou Repow Chemical & Material Institute*, 2005 epoxy resin curing agent; 5 unattributed/erratum records lacking parsed author names)
- **Official Notices Sweep (Crossref + PubMed + EuropePMC)**: **0 Retractions**, **0 Expressions of Concern**, **5 Errata / Corrections** (`10.1038/nmeth.4306` ↔ `10.1038/nmeth0917-928b`; `10.1016/j.devcel.2020.02.017` ↔ `10.1016/j.devcel.2026.09.013`; `10.1039/d2cc05677a` ↔ `10.1039/d3cc90186f`; `10.1038/s41589-024-01629-x` ↔ `10.1038/s41589-025-01892-6`; *Adv Mater* 2014;26(29):4919 ErratumIn for PMID `24652710`)

## Source Data Excel OOXML Audit — 100% Clean Denominators

| Cohort | Total with Source Data | Confirmed L1 | Qualified L2 (prior seed) | Audited Clean |
|---|---:|---:|---:|---:|
| **All papers (13 Springer Nature papers, 69 files)** | **13** | **4** (2 seed + **2 NEW**) | **1** | **8** |
| **Corresponding / Last (`corresponding_last` + `co_corresponding`)** | **9** | **4** | **1** | **4** |
| **Middle author** | **4** | **0** | **0** | **4** |

## Confirmed L1 Findings (`<f>=0`, `P < 1e-6`, verbatim cell proofs)

### 1. NEW DISCOVERY — `10.1038/s41592-023-01997-7` (*Nature Methods* 2023, `co_corresponding`)
- **File**: `41592_2023_1997_MOESM7_ESM.xlsx`, sheet `Figure 1g`, `<f>=0`
- **Mechanism**: Exact 48-row block copy (+ 49th float-equivalent match) inside single-cell fluorescence column `C` (`NBSI` / `Clivia`, `No.1`–`No.100`). Columns `D`–`H` (`Mock`/`Chili`) are **0/48** identical across the same rows.
- **Exact Cell Proofs**:
  - `C4:C51` (`No.1`–`No.48`) == `C55:C102` (`No.52`–`No.99`): **48/48 verbatim matches** (`P < 1e-200`)
  - Sample pairs: `C4==C55` (`2013.795699`), `C5==C56` (`2169.310976`), `C6==C57` (`1646.063415`), `C7==C58` (`1969.807018`), `C8==C59` (`730.2340426`), `C50==C101` (`913.6`), `C51==C102` (`1637.766169`)
  - Plus `C54` (`No.51`: `1315.040404`) vs `C103` (`No.100`: `1315.0404040404`)

### 2. NEW DISCOVERY — `10.1038/s41467-025-58204-8` (*Nature Communications* 2025, `corresponding_last`)
- **File**: `41467_2025_58204_MOESM10_ESM.xlsx`, sheet `Supplementary figure 18`, `<f>=0`
- **Mechanism**: Exact multi-point rebleeding-profile clone between Rabbit 1 (`col L`) and Rabbit 5 (`col P`) in `Supplementary fig 18c` (`Surgicel` control block, rows 17–24; note `BICMs` rows 5–15 are distinct).
- **Exact Cell Proofs**: 5 non-zero exact 3-decimal matches (`P < 1e-12`):
  - `L18==P18` (T=0m): `1.618`, `L21==P21` (T=15m): `10.299`, `L22==P22` (T=20m): `0.131`, `L23==P23` (T=25m): `19.024`, `L24==P24` (T=30m): `2.632`

### 3. SEED 1 — `10.1038/s41467-019-10004-7` (*Nature Communications* 2019, `co_corresponding`)
- **File**: `41467_2019_10004_MOESM12_ESM.xlsx`, sheets `Figure 5` (`<f>=0`) & `Figure S6` (`<f>=0`)
- **Mechanism**: Three-biomarker cross-assay matrix cloning (`BNP` rows `9–13`, `cTn-T` rows `30–34`, `LDH` rows `37–41`: 25 verbatim 5-dp cloned cells) + `Figure S6` 3/3 cross-group clone (`I13:I15 == J13:J15`).
- **Exact Cell Proofs**: `N9==N30==N37` (`1178.08397`), `N10==N31==N38` (`1364.21039`), `N11==N32==N39` (`1112.26773`), `N12==N33==N40` (`1788.78694`), `N13==N34==N41` (`1347.57874`), `O9==O30==O37` (`1420.28838`), `O10==O31==O38` (`1172.35435`), `O11==O32==O39` (`1457.03193`), `O12==O33==O40` (`1400.21217`), `O13==O34==O41` (`797.5367`), `P30==P37` (`657.36094`), `P31==P38` (`562.82043`), `P32==P39` (`450.6774`), `P33==P40` (`604.80192`), `P34==P41` (`545.89035`); `Figure S6 I13==J13` (`5.6179`), `I14==J14` (`5.61784`), `I15==J15` (`3.74532`).

### 4. SEED 2 — `10.1038/s41467-021-21964-0` (*Nature Communications* 2021, `co_corresponding`)
- **File**: `41467_2021_21964_MOESM3_ESM.xlsx`, sheet `Figure3A` (`<f>=0`)
- **Mechanism**: 63 exact `lag=21` periodic cycle repetitions in col `D` (`2.5% HA-NB/HA-CDH+6%PL`).
- **Exact Cell Proofs**: `D22==D43` (`5.621`), `D23==D44` (`5.677`), `D24==D45` (`5.644`), `D25==D46` (`5.589`), `D26==D47` (`5.566`), `D27==D48` (`5.677`), `D29==D50` (`5.544`), `D30==D51` (`5.589`), `D31==D52` (`5.533`).

### 5. SEED 3 (Qualified L2 in this run / Prior ADV-17 L1 seed) — `10.1038/s41592-026-03061-6` (*Nature Methods* 2026, `corresponding_last`)
- All 14 Source Data Excel files downloaded (`<f>=0` across all 14 files). The top raw automated clone (`Figure 5a!E3:E142 [LSSmO-Em]` == `Figure 5c!F3:F142 [LSSmO]`) was **strictly excluded** as a shared reference fluorophore spectrum re-plotted across panels (0% FP discipline). Prior ADV-17 ledger flags `exact_block_copy; symmetric_midpoints` — retained as Qualified L2 pending separate targeted symmetric-midpoint verification.

## Audited Clean (False Positives Strictly Ruled Out)
- `10.1038/s41467-021-20913-1` (middle, 2021): `Fig. 4j` vs `Suppl. Fig. 13b` — both explicitly labeled `Dark` control group re-plotted for comparison.
- `10.1038/s41589-024-01629-x` (co_corr, 2024): `SFig 10c` — 9,996 cells span only 37 discrete values (quantized foci/ratio binning).
- `10.1038/s41589-024-01633-1` (co_corr, 2024): `<f>` Excel normalization formulas (`MOESM3`/`MOESM7`) and detector baseline floor (`MOESM4`, `-1.38122`).
- `10.1038/s41563-023-01648-4` (corr_last, 2023): Discrete instrument quantization steps (`0.00234`, `0.00196`) in force/modulus curves.
- `10.1038/s41467-026-78658-8` (middle, 2026): Fluorescence spectrum `0.00001` ADC quantization step.
- `10.1038/s41587-021-01112-1`, `10.1038/s41589-021-00884-6`, `10.1038/s41596-026-01343-z`: Zero automated hits.
