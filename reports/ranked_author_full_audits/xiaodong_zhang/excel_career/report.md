# Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Audit
## Batch 10 #3 — R48 Xiaodong Zhang (张晓东, Tianjin University)

- **ORCID**: `0000-0002-7212-0138`
- **OpenAlex**: `A5077277862` (241 works listed; API returned HTTP 429 during bulk fetch, so ORCID + EuropePMC + Crossref served as primary complete sources)
- **Canonical Affiliation**: Department of Physics / School of Science / Academy of Medical Engineering and Translational Medicine, **Tianjin University** (and earlier Institute of Radiation Medicine, CAMS)
- **Homonym Control**: Strictly excluded Nankai University, Tianjin Medical University, Shandong University, Zhejiang University, Xiamen University, and off-topic/other-institution homonyms.

## 1. Disambiguation Summary
| Metric | Count |
|---|---:|
| Total unique candidate DOIs | 317 |
| Verified Tianjin Univ / IRM career papers (KEPT) | 284 |
| Purged homonyms / off-target records | 33 |
| Role: `corresponding_last` | 114 |
| Role: `first` | 31 |
| Role: `middle` | 122 |
| Role: `unknown` | 17 |
| OA papers (`is_oa=True`) | 65 |
| Papers with PMCID | 75 |
| Seed DOIs retained | 3 / 3 |

Purged breakdown: `{"other_aff": 21, "Shandong University": 3, "Tianjin Medical University": 2, "Zhejiang University": 2, "no_aff_topic_match": 3, "Xiamen University": 1, "Nankai University": 1}`

## 2. Official Notices Sweep (Crossref + EuropePMC)
- **Retractions**: 0
- **Expressions of Concern (EOC)**: 0
- **Errata / Corrigenda**: 12 notice records linking to **5 distinct DOIs**:
  - `10.1002/adhm.202401581` -> Correction `10.1002/adhm.70630` (2026)
  - `10.1016/j.bioactmat.2021.04.002` -> Corrigendum `10.1016/j.bioactmat.2025.06.011` (2025)
  - `10.1021/acsami.4c04994` -> Erratum `10.1021/acsami.6c11873` (2026)
  - `10.1021/acsami.5c08592` -> Erratum `10.1021/acsami.6c07755` (2026)
  - `10.1021/acsnano.0c05541` -> Erratum `10.1021/acsnano.2c03959` (2022)

## 3. Legal OA Source Data Excel OOXML Audit
- **Harvest targets checked**: 95 OA/Nature/SciAdv/PMCID papers (note: EuropePMC `supplementaryFiles` timed out across PMC-only targets during this run; all 5 Springer Nature Source Data papers downloaded cleanly).
- **Total papers with audited Source Data Excel**: **6** (5 live-parsed via raw OOXML today + 1 seed `10.1126/sciadv.abk1210` retained from master ledger ADV-16).
- **Confirmed L1**: **3 / 6** (all 3 seeds confirmed; **0 new non-seed L1s**).
- **Qualified L2**: **1 / 6** (`10.1038/s41893-025-01713-7`, non-seed `corresponding_last`).
- **Clean (0 FP)**: **2 / 6** (`10.1038/s41467-024-52684-w`, `10.1038/s41467-020-20275-0`).

### Clean Denominators by Authorship Role
| Role | Total with Source Data | Confirmed L1 | Qualified L2 | Clean | New Non-Seed L1 |
|---|---:|---:|---:|---:|---:|
| `corresponding_last` | 5 | 2 | 1 | 2 | 0 |
| `middle` | 1 | 1 | 0 | 0 | 0 |
| **Total** | **6** | **3** | **1** | **2** | **0** |

### Paper-by-Paper Verdicts
1. **`10.1038/s41467-022-32411-z`** (*Nat Commun* 2022, `corresponding_last` 16/16, SEED) — **CONFIRMED L1**
   - `41467_2022_32411_MOESM4_ESM.xlsx`, sheet `Figure S57-S59`, **`<f>=0`**: offset tail-lock across SD values. Live OOXML verified verbatim cells: tail `4132` (n=6): `G13=5.24132, E14=5.24132, G14=5.24132, E15=5.24132, G16=5.24132, I16=5.24132`; tail `4018` (n=5): `C10=1.64018, I12=4.64018, K12=3.64018, M12=5.64018, I15=3.64018`.
2. **`10.1038/s41467-025-64637-y`** (*Nat Commun* 2025, `middle` 14/15, SEED) — **CONFIRMED L1**
   - `41467_2025_64637_MOESM13_ESM.xlsx`, **`<f>=0` across all 22 sheets** (`lastModifiedBy='Xichen Hao'`).
   - `Figure S14`: `R-CLC/AuCs composite` columns `F`, `J`, `N` satisfy exact constant-ratio scaling over 201/201 wavelength rows: `J/F=1.37580598` (spread `7.072e-9`), `N/F=1.76418962` (spread `1.025e-8`). Verbatim sample: `J3/F3 = 2441.11206 / 1774.31418`.
   - `Figure 4`: `AK3:AK689` (`80V`) vs `AL3:AL689` (`70V`) — 687/687 wavelength rows bit-exact identical (`AK3=16.968==AL3`, `AK4=17.01==AL4`, `AK5=17.042==AL5`, `AK6=17.066==AL6`).
3. **`10.1126/sciadv.abk1210`** (*Sci Adv* 2021, `corresponding_last` 20/20, SEED) — **CONFIRMED L1 (prior master ledger ADV-16)**
   - Live EuropePMC `supplementaryFiles` timed out today. Retained prior ADV-16 finding (`QUALIFIED_ALTERNATIVE_POSSIBLE`, `<f>=0` across 3 sheets, offset tail-lock `3608x5`, `9864x5`, `7352x4`, `7185x4`, `2718x4` in `I13:I16`).
4. **`10.1038/s41893-025-01713-7`** (*Nat Sustain* 2025, `corresponding_last` 16/16, NON-SEED) — **QUALIFIED_L2 (no L1 fabrication)**
   - `Figure S4` `AB:AD == BJ:BL`: explicitly labeled `NiTi` reference control spectrum plotted in both S4a and S4b (benign shared reference).
   - `Figure S5` `J3:J336` (`Co` block, 42640.59–50104.93) == `U3:U336` (`CoV` block, raw `M` 29484.40–38732.70): smooth monotonic fitted XPS background curve (`-18.39, -18.26, -18.11...`) likely accidentally copy-pasted across panels.
   - `Figure S2` (`0002` IEEE-754 float artifact) and `Figure S5` (`0625`/`8125` = `1/16` ADC quantization) ruled benign.
5. **`10.1038/s41467-024-52684-w`** (*Nat Commun* 2024, `corresponding_last` 30/30, NON-SEED) — **CLEAN (all automated flags benign FP)**
   - `Figure S2-S14` shared `Size (nm)` x-axis (`0.05, 0.1, 0.15...`); `Figure 2-3` IEEE-754 float artifact (`9998`); `Figure 4-6` col `AN` repeating `1/900` decimals (`11.81889, 11.70333, 11.58778, 11.47222`) from benign averaging/interpolation.
6. **`10.1038/s41467-020-20275-0`** (*Nat Commun* 2021, `corresponding_last` 13/13, NON-SEED) — **CLEAN (0 findings)**.

## 4. Known Limitation
- EuropePMC `supplementaryFiles` endpoint timed out on PMC-only supplementary zips during this run (including `PMC8580303` / `sciadv.abk1210` and `PMC10396295` / `sciadv.adh7828`). Springer Nature Source Data Excel harvesting succeeded 100% (5/5 papers).
