# R37 Guozhi Xiao (肖国芝) — Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Audit

- **Canonical Author**: Guozhi Xiao (肖国芝), Southern University of Science and Technology (SUSTech) (earlier Rush University Medical Center / University of Pittsburgh)
- **ORCID**: `0000-0002-4269-2450` | **OpenAlex**: `A5043349197` (merged split profile `A5102978976`)
- **Retained Career Works**: **256** (222 `independent_of_Xiaochun_Bai`, 34 `shared_with_Xiaochun_Bai`)
- **Purged Homonyms**: **3** (including OpenAlex `A5075524767`, Kunming Institute of Botany, 65 works)
- **Note**: 3 SUSTech/HIT-collaborator papers (`10.1002/jsp2.70006`, `10.1016/j.gendis.2024.101241`, `10.1172/jci.insight.131692`) initially flagged by EuropePMC's first-author affiliation string were verified via OpenAlex and **retained**.

## Official Notices Sweep (Crossref + PubMed + EuropePMC)
- **3 Full Retractions (all 3 are `middle`-author collaborations — 0 senior/last/corresponding retractions)**:
  1. `10.1038/s41413-022-00208-x` (*Bone Research* 2022; retracted 2024-06-24 via `10.1038/s41413-024-00348-2`, PMID `38910170`; Guozhi Xiao role: `middle`, last: `Peng S`)
  2. `10.1002/jcp.25015` (*J Cell Physiol* 2015; retracted 2024-12 via `10.1002/jcp.31455`, PMID `39376009`; Guozhi Xiao role: `middle`, last: `Im HJ`)
  3. `10.1136/annrheumdis-2015-208444` (*Ann Rheum Dis* 2016; retracted 2024-06-12 via `10.1136/annrheumdis-2015-208444ret`, PMID `38649190`; Guozhi Xiao role: `middle`, last: `Im HJ`)
- **5 Errata / Corrigenda**: `10.1016/j.jbc.2023.105601` (2024 Correction `10.1016/j.jbc.2024.105738`), `10.1136/annrheumdis-2019-216713` (2020), `10.1016/j.gene.2013.04.003` (2017), `10.1002/art.38195` (2015), `10.4049/jimmunol.1300790` (2013). Unrelated mBio hit (`10.1128/mbio.01005-18`) excluded.

## Legal OA Source Data Excel OOXML Audit (Stratified by Xiaochun Bai Overlap & Role)
Total screened: 165 candidate OA/Springer/eLife/PMC papers; **8 papers** yielded legally downloadable, fully parsed `.xlsx` OOXML workbooks (**344 sheets total**).

| Stratum | Parsed Excel | Confirmed L1 | New L1 | Review L2 | Clean |
|---|---:|---:|---:|---:|---:|
| `independent_of_Xiaochun_Bai` (`co_corresponding_last`) | 1 | **1** (`10.1038/s41467-022-28692-z`) | 0 | 0 | 0 |
| `independent_of_Xiaochun_Bai` (`middle`) | 3 | 0 | 0 | 0 | **3** |
| `shared_with_Xiaochun_Bai` (`co_corresponding_last`) | 4 | **3** (`s43587-021-00165-w`, `elife.81792`, `s41467-019-14186-y`) | 0 | 0 | **1** (`s42003-021-01950-4`) |
| **TOTAL** | **8** | **4** (3 seeds + 1 prior master L1) | **0** | **0** | **4** |

### Key Raw-OOXML Cell-Level Proofs (All 4/4 L1s Reproduced Verbatim)
1. **`10.1038/s41467-022-28692-z` (*Nat Commun* 2022 — INDEPENDENT, `co_corresponding_last`, 113 sheets, `<f>=0`)**:
   - `Supplementary Fig. 2a`: ALL **13/13 mice** (`Ctrl+NCD` B:G n=6, `Het+NCD` I:O n=7) gain exact **`+0.6 g`** (W4→W5) and exact **`+0.8 g`** (W5→W6) — total `+1.4 g` exact across all 13 mice (`B6:B8=25.2→25.8→26.6`, `I6:I8=24.1→24.7→25.5`, `N6:N8=27.3→27.9→28.7`).
   - `Fig. 1h` vs `Fig. 1i`: `FAS B4:E4 == FASN B6:E6` identical to 15 sig figs; `db/db G4:J4 → G6:J6` shifted by exact `(0, -1, -1, -3)`; `Kindlin-2 G5:J5 → G7:J7` shifted by exact `(-1, -1, -1.7, 0)`.
2. **`10.1038/s43587-021-00165-w` (*Nat Aging* 2022 — SHARED w/ Xiaochun Bai, `co_corresponding_last`, 49 sheets)**:
   - `Fig. 3t`: 27 strong findings — exact 15-sig-fig block copies (`P3:P6 == V3:V6`, e.g. `1.0779631508415601`, `1.0433047836151808`, `0.94378276775499925`, `0.98525862217167037`) and exact constant offset `-5.5976` (`M5:M6 → O5:O6`).
3. **`10.7554/elife.81792` (*eLife* 2023 — SHARED w/ Xiaochun Bai, `co_corresponding_last`, 13 workbooks / 72 sheets, `<f>=0`)**:
   - `Figure 5-Source data1.xlsx`: `Fig 5k` (`C5:H8` vs `I5:N8`) and `Fig 5l` (`C5:H8` vs `I5:N8`) — ALL 6 columns of `TNFR-/-` are exact constant multiples of `con` (`0.980000×`, `1.105000×`, `0.910000×`, `0.960000×`, `1.110000×`, `0.970000×` to 6 decimal places).
4. **`10.1038/s41467-019-14186-y` (*Nat Commun* 2020 — SHARED w/ Xiaochun Bai, `co_corresponding_last`, 67 sheets; prior master L1)**:
   - `Fig 3e` (`D` vs `E`, 24/81 matched): exact constant offset `-22.3` to 13+ decimals (`D24 28.8482726422005 → E24 6.5482726422005`, `D25 28.8341530216524 → E25 6.5341530216524`).

### Cleared Clean Papers (Strict Anti-FP Controls)
- `10.1038/s42003-021-01950-4` (*Comm Biol* 2021, shared, `co_corresponding_last`, 13 sheets): smooth uCT loading curves (`P→R` diff `-0.000876` to `+0.001430`) — **CLEAN**.
- `10.1038/s42255-021-00468-7` (*Nat Metab* 2021, independent, `middle`, 11 OOXML files misnamed `.xls`, 68 sheets, 13,104 cells): VO2/VCO2 3-decimal rounding binomial `P = 0.006–0.064` (non-significant after ~66 pairs) — **CLEAN**.
- `10.7554/elife.80327` (*eLife* 2023, independent, `middle`, 9 sheets, 885 cells): 0 findings — **CLEAN**.
- `10.7554/elife.80013` (*eLife* 2022, independent, `middle`, 13 sheets, 118 cells): 0 findings — **CLEAN**.
