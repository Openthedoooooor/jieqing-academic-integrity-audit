# Modality 1 Audit Report — Zhenji Gan (`甘振继`, Rank 141 / CSV `overall_rank 143`)

- **ORCID**: `0000-0001-5940-207X` | **OpenAlex**: `A5059667799` (`works_count=65` ref)
- **Current Affiliation**: Model Animal Research Center, Medical School of Nanjing University / Nanjing Drum Tower Hospital (2013–present)
- **Prior Affiliations**: Sanford-Burnham Medical Research Institute at Lake Nona (2008–2013, Daniel P. Kelly lab); Institute for Nutritional Sciences, SIBS, CAS (PhD, 2003–2008)
- **Audit Scope**: Full-career disambiguation + live PubMed/Crossref official notices + legal OA Source Data Excel OOXML forensics (AWS S3 `pmc-oa-opendata`, 12 detectors + 11 FP traps + Guardrails #2/#3/#5/#7/#8)

## 1. Full-Career Disambiguation Summary

| Metric | Count |
|---|---:|
| Raw PubMed/EuropePMC XML candidates | `92` |
| Purged homonyms (`Gan, Ziyi`, `Gan, Zhixing`, `Gan, Zhenhua`, etc.) | **`38`** (`0` false purges verified) |
| Verified career records (incl. 2 Author Corrections) | **`54`** (`52` non-notice papers) |
| Missing ORCID works not in PubMed XML | **`0`** |
| Year span | `2006–2026` |
| Papers with DOI / PMCID | `54` / `37` |

- **Era / Geography Split (`N=54`)**: `NJU_China = 45`, `China_SIBS_PhD = 4`, `US_SanfordBurnham_WashU = 3`, `Official_Notice = 2`
- **Authorship Role Split (`N=54`)**: `corresponding_last = 21`, `co_corresponding = 3`, `first = 2`, `middle = 28`

## 2. Live Official Notices (PubMed XML + Crossref API)

- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Published Errata / Author Corrections**: **`2`**
  1. `10.1038/s41556-023-01155-3` (*Nat Cell Biol* 2023, PMID `37217599`) → **Author Correction** `10.1038/s41556-026-02156-8` (2026-11-25, PMID `43086422`): *Proteolytic rewiring of mitochondria by LONP1 directs cell identity switching of adipocytes.*
  2. `10.1038/s42255-024-01176-8` (*Nat Metab* 2025, PMID `39747484`) → **Author Correction** `10.1038/s42255-025-01232-x` (2025-03, PMID `39934458`): *Cellular Feimin enhances exercise performance by suppressing muscle thermogenesis.*
  - Note: Direct `nature.com` HTML fetches for both correction notices returned `HTTP 503: Backend is unhealthy` and were documented transparently without bypass. `10.1371/journal.pgen.1009488` carries only a Crossref `new_version` publisher update (non-correction).

## 3. Legal OA Source Data Excel OOXML Forensics (`7` papers / `18` workbooks)

AWS S3 `pmc-oa-opendata` was probed across all `37` PMCID papers (`fail=0`). `PMC5048369` (`EMMM-8-1212-s008.zip`) contained only PDFs (3 files, 0 Excel workbooks).

| PMCID | Year | Journal | DOI | Role | Seed? | Wbs | Total `<f>` | Target `<f>` | Verdict |
|---|---:|---|---|---|---:|---:|---:|---:|---|
| `PMC10628247` | 2023 | *Nat Commun* | `10.1038/s41467-023-42690-9` | `corresponding_last` | Yes | 1 | 587 | 0 | **🔴 L1 Priority (Seed Reproduced)** |
| `PMC12749971` | 2025 | *Nat Commun* | `10.1038/s41467-025-66684-x` | `corresponding_last` | Yes | 6 | 644 | 0 | **🔴 L1 Priority (Seed Reproduced)** |
| `PMC8850466` | 2022 | *Nat Commun* | `10.1038/s41467-022-28557-5` | `corresponding_last` | **Net-new** | 1 | 0 | 0 | **🔴 L1 Priority (NET-NEW)** |
| `PMC13223318` | 2026 | *Nat Commun* | `10.1038/s41467-026-71529-2` | `corresponding_last` | Net-new | 1 | 0 | 0 | **CLEAN** |
| `PMC8031738` | 2021 | *PLoS Genet* | `10.1371/journal.pgen.1009488` | `corresponding_last` | Net-new | 1 | 0 | 0 | **CLEAN** |
| `PMC4567341` | 2015 | *PLoS One* | `10.1371/journal.pone.0137432` | `middle` | Net-new | 7 | 0 | 0 | **CLEAN** |
| `PMC11851484` | 2024 | *Life Med* | `10.1093/lifemedi/lnaf001` | `middle` | Net-new | 1 | 0 | 0 | **CLEAN** |

**Clean Denominators**:
- All OA Excel papers scanned: **`3/7` L1 Priority (`42.9%`)**, **`4/7` CLEAN (`57.1%`)**
- Net-new (excluding 2 seeds): **`1/5` L1 Priority (`20.0%`)**, **`4/5` CLEAN (`80.0%`)**
- *Nature Communications* (`corresponding_last`): **`3/4` L1 Priority (`75.0%`)**, **`1/4` CLEAN (`25.0%`)**

### Key Evidence Summaries (Calibrated Investigation Tiers)

1. **🔴 SEED 1 Reproduced — `10.1038/s41467-023-42690-9` (`PMC10628247`, *Nat Commun* 2023, `41467_2023_42690_MOESM4_ESM.xlsx`)**:
   - `Figure 1` **`PDGFRβ` (`B92:B109`)** vs `Figure 6` **`NG2` (`E104:E121`)** share **`8/18` exact matching pericyte density values** in identical row order across two distinct markers and two distinct rescue cohorts (`FNIP1 TgKO` vs `Fnip1-/-;PGC-1αf/f/MCK-Cre`): `WT-1 (55)`, `WT-2 (101)`, `WT-5 (74)`, `WT-6 (91)`, `KO-1 (276)`, `KO-2 (203)`, `Rescue-1 (79)`, `Rescue-2 (95)`.
   - *FP-Trap Transparency*: Pericyte densities are exact integer counts multiplied by constant field-area factor `5.533727766380923`; coincidence is evaluated on integer counts rather than naive 15-dp floats.
   - *Formula Separation*: `workbook_total_formulas = 587` (`Figure 1`: 42; `Figure 6`: 57), target pericyte cells `<f> = 0`.
   - *Minor secondary note*: `Supplementary Figure 6` `Vegfb167` (`C28=F28=0.961480`) and `Vegfb186` (`C29=F29=0.921355`) share identical WT-2/WT-5 values.

2. **🔴 SEED 2 Reproduced — `10.1038/s41467-025-66684-x` (`PMC12749971`, *Nat Commun* 2025, `41467_2025_66684_MOESM10_ESM.xlsx`)**:
   - Sheet `extended fig 1`: **`AchRδ` (`AE3:AE14`, WT-1..6 & MKO-1..6)** and **`Utrn` / Utrophin (`AE75:AE86`, WT-1..6 & MKO-1..6)** are **`12/12` bit-identical to 6 decimal places** (`0.972813, 0.73735, 0.937019, 1.18081, 1.055183, 1.116825, 0.626092, 0.812209, 0.626158, 0.817623, 0.914507, 0.676573`), while intervening genes (`AchRγ`, `Agrn`, `Rapsn`, `GABPA`) are completely distinct.
   - *Formula Separation*: `workbook_total_formulas = 644`, `extended fig 1` sheet formulas = `64`, target ranges `AE3:AE14` & `AE75:AE86` formulas = `0`.
   - *Benign LC-MS Isomer Qualification (`MOESM4_ESM.xlsx`, `total_formulas=0`)*: `Homoarginine` vs `Nω-Methylarginine` (`24/24` identical, both `C7H16N4O2`) and `2-Hydroxybutyric acid` vs `3-Hydroxybutyric acid` (`17/24` identical, both `C4H8O3`) are constitutional isomers sharing exact molecular formula/mass and are fairly **excluded** from L1 fabrication claims.

3. **🔴 NET-NEW L1 Priority — `10.1038/s41467-022-28557-5` (`PMC8850466`, *Nat Commun* 2022, `41467_2022_28557_MOESM4_ESM.xlsx`)**:
   - Sheet `Fig. 5` (`Fig.5h`, `myotube1..myotube247`, `workbook_total_formulas = 0`, `target_range_formulas = 0`):
     - Row 194 **`Ad-control`** (`n=247`, mean `19.780`, SD `8.544`) and Row 195 **`Ad-Cre`** (`n=247`, mean `15.661`, SD `4.876`) share **`21` exact 6-decimal-place values** (`13/21` are non-3-dp `.xxx333/.xxx667` fractions from averaging 3 readings to `0.001`).
     - **`19` of the first `24` sorted `Ad-control` cells (`C194..Z194`)** appear verbatim inside **`Ad-Cre` (`D195..CL195`) in strictly monotonic order**, plus `FG194 = IC195` (`19.470333`) and `AD194 = CV195` (`29.390333`).
     - Internal duplicates: `Ad-control = 1` value, `Ad-Cre = 0` values. Expected cross-group overlap on the `1/3000` grid (1-µm binned empirical density): **`λ = 0.98`** (Poisson **`P(X ≥ 21 | λ=0.98) = 5.064 × 10⁻²¹`**; even on a coarser `1/1000` grid `λ = 2.94`).
     - *Calibrated Interpretation*: Establishes a reproducible quantitative anomaly (partial reuse/mixing of 21 control myotube measurements into the sorted `Ad-Cre` group) warranting raw-data inspection; cannot determine intent without lab notebooks.
     - *Benign re-plots cleared*: `Fig. 1` `LONP1/Tubulin` (`R120/R132`), `CLPP/Tubulin` (`R125/R138`), `occupation ratio` (`R133/R139/SF1-R101`), and `Suppl.Fig. 1` `OPA1/Tubulin` (`R92/R100`) are verified legitimate re-plots of the same 4–5 patient samples (`Human1..Human5`) for correlation scatter panels.

## 4. Hygiene & Privacy Verification

- Zero third-party Excel `docProps/core.xml` creator/lastModifiedBy usernames reported.
- Zero server-internal path leaks and zero raw email leaks programmatically asserted across all 5 synced deliverables.
