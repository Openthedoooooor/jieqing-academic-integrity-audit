# Full-Career Scientific Integrity Audit — Xiaofeng Fang (方晓峰, R49)

- **ORCID**: `0000-0003-1161-9186` | **OpenAlex**: `A5044195620`
- **Primary Affiliation**: Center for Plant Biology, School of Life Sciences, Tsinghua University (postdoc: John Innes Centre)
- **Audit Scope**: Full-career disambiguation, official notices sweep, and legal OA Source Data Excel raw OOXML audit

## Summary Denominators

| Metric | Value |
| --- | ---: |
| Career papers retained | **72** |
| Purged homonyms | **23** (incl. Xianyang Fang `10.1038/s41467-021-26616-x`) |
| Official Retractions / EOCs | **0 / 0** |
| Official Author Corrections | **3** (2 *Nat Plants* Dec 2026, 1 *Cell Res* Jul 2025) |
| Papers with audited Source Data Excel | **17** (143 `.xlsx` files) |
| **Confirmed Hard L1** | **4 / 17 (23.5%)** |
| Qualified L2 | **0 / 17** |
| Audited Clean | **13 / 17** |

### Authorship Role Split (Source Data Audited)

| Role Bucket | Audited | Confirmed L1 | Qualified L2 | Clean |
| --- | ---: | ---: | ---: | ---: |
| Corresponding / Co-corresponding | 6 | **3** | 0 | 3 |
| First author | 1 | **1** | 0 | 0 |
| Middle / Other | 10 | **0** | 0 | 10 |

## Official Notices (3 Author Corrections, 0 Retractions, 0 EOCs)

1. `10.1038/s41477-026-02482-7` (PMID `42972006`, *Nat Plants* 2026 Dec) — Author Correction to `10.1038/s41477-025-02154-y` (PMID `41233565`, SAIR1 condensation).
2. `10.1038/s41477-026-02479-2` (PMID `42995245`, *Nat Plants* 2026 Dec) — Author Correction to `10.1038/s41477-024-01679-y` (PMID `38714768`, TZP phase separation).
3. `10.1038/s41422-025-01134-3` (PMID `40437049`, *Cell Res* 2025 Jul) — Author Correction to `10.1038/s41422-025-01125-4` (PMID `40360668`, FUST1 stress granules).

## Confirmed Hard L1 Findings (4/17)

### 1. NEW DISCOVERY — `10.1038/s41586-019-1165-8` (*Nature* 2019, `first` author)
- Title: *Arabidopsis FLL2 promotes liquid–liquid phase separation of polyadenylation complexes*
- Zero formulas (`<f>=0`) across both workbooks.
- **`41586_2019_1165_MOESM13_ESM.xlsx :: 1i`**: `M4:M64` (`Droplet 11`) == `N4:N64` (`Droplet 12`) — **61/61 exact 17-digit XML floats** ($P < 10^-213$). Verbatim start: `0.14643875717713872`, `0.36465518324475776`, `0.50961139798726018`, `0.61538703152287266`, `0.67325644214943525`.
- **`41586_2019_1165_MOESM18_ESM.xlsx :: 2h`**: FRAP time series (`Time [s]` 0–600 s) contains **three exact triplicated curves (121/121 exact 17-digit XML floats each, $P < 10^-423$)**:
  - `C3:C123` (`puncta 1`) == `F3:F123` (`puncta 4`) == `I3:I123` (`puncta 7`) (`5.511702146846463E-2`, `5.7834396436150709E-2`, `6.3774145259322942E-2`, ...)
  - `D3:D123` (`puncta 2`) == `G3:G123` (`puncta 5`) == `J3:J123` (`puncta 8`) (`5.9197300824095078E-2`, `6.178361919988714E-2`, `6.7749785453134745E-2`, ...)
  - `E3:E123` (`puncta 3`) == `H3:H123` (`puncta 6`) == `K3:K123` (`puncta 9`) (`6.3650461072244521E-2`, `6.500585958308179E-2`, `7.1066680871716553E-2`, ...)
  - Column `L` (`AVG`) equals the mean of those three triplicated curves (`L3 = 5.9321594454934741E-2`).

### 2. SEED — `10.1038/s41586-026-10591-8` (*Nature* 2026, `corresponding_last`, 6/6)
- `41586_2026_10591_MOESM10_ESM.xlsx :: 3k`: `E24:E43` (`Buffer+3% DEXTRAN`) == `F24:F43` (`Buffer+4% DEXTRAN`) — **20/20 exact XML floats** ($P < 10^-70$), zero formulas in `E24:F43` (`7` sheet formulas are strictly `TTEST()` in `N4:N10`). Verbatim: `2.415753`, `2.411956`, `2.422361`, `2.4071500000000001`, `2.429433`, ..., `2.43899`.

### 3. SEED — `10.1038/s41467-025-61528-0` (*Nat Commun* 2025, `co_corresponding`, 16/18)
- `41467_2025_61528_MOESM13_ESM.xlsx`: **23 exact zero-formula FRAP curve pairs** (26–30/30 exact 9-decimal floats, $P < 10^-91$ to $10^-105$) across `Fig.1`, `Fig.3`, `Supplementary Fig 1`, and `Supplementary Fig 5`.

### 4. SEED — `10.1038/s41589-022-01196-z` (*Nat Chem Biol* 2022, `corresponding_last`, 7/7)
- Zero formulas across all 18 sheets (`f=0`):
  - `MOESM10 :: Fig_4d ! I4:I19 (IDR1dH 0 sec)` == `K4:K19 (20 sec)` (16/16 exact 9-decimal FRET values, $P < 10^-56$).
  - `MOESM8 :: Fig_1f ! C5:C35 (FRAP 01)` == `Fig_1h ! D4:D34 (FRAP 02)` (31/31 shifted exact values, $P < 10^-108.5$).
  - `MOESM8 :: Fig_1f ! E13:E35 (FRAP 03)` == `Fig_1h ! G12:G34 (FRAP 05)` (23/23 shifted/deleted-frame exact values, $P < 10^-80.5$).

## Candidate Hits Dismissed as Benign FP Traps (5 papers → CLEAN)

- `10.1038/s41467-025-58146-1` (*Nat Commun* 2025): Shared `42C` / `MORF8` WT turbidity reference curve between `Fig. 2h` and `Fig. 2i`.
- `10.1093/plphys/kiaf456` (*Plant Physiology* 2025): Identical MaxQuant sequence-coverage columns when all peptides are unique.
- `10.1038/s44318-025-00394-4` (*The EMBO Journal* 2025): Shared `FCAwt`/`FCArrm` reference data plotted across Fig 1D and Fig 3D/3E.
- `10.1038/s41556-024-01354-6` (*Nat Cell Biol* 2024): `Extended Data 4` subset of `Enriched set` MobiDB disorder table.
- `10.1038/s41556-020-00606-5` (*Nat Cell Biol* 2020): Shared `No BFP-SE` / `BFP-SE` reference curves re-plotted from `Fig. 3b` into `Fig. 3e`.
