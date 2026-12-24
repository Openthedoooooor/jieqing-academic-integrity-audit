# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel OOXML Audit: Quan Yuan (袁泉)

- **Subject**: Quan Yuan (袁泉), West China Hospital of Stomatology, Sichuan University (四川大学华西口腔医院)
- **ORCID**: `0000-0002-2836-1081`
- **OpenAlex ID note**: `A5045136980` is **severely conflated** in OpenAlex (449 works mixing Sichuan University stomatology with Xiamen University virology, Ningbo University of Technology, Tongji/HUST plastic surgery, Case Western chemistry, etc.). Strict paper-level affiliation + ORCID + domain disambiguation was mandatory.
- **Audit Scope**: Full career (`2007-2026`), **0% false-positive policy**, all computation executed on remote Linux host.

## 1. Zero-Homonym Career Disambiguation

| Metric | Count |
|---|---:|
| Raw merged candidates (OpenAlex ORCID ∪ `A5045136980` ∪ PubMed ∪ ORCID public API) | **632** |
| Homonyms purged (non-WCHS/non-stomatology institutions & SCU non-dental departments) | **341** |
| **True disambiguated career corpus (`true_career_corpus_n`)** | **291** |
| Publication year span | `2007-2026` |
| First author (positional) | 18 |
| Last author (positional) | 111 |
| Corresponding author (OpenAlex/PubMed metadata) | 134 |
| Seed L1 papers recovered in career corpus | **4/4** |

### Major Purged Homonym Groups
- **No WCHS affiliation & no explicit ORCID match**: 208 (e.g., Case Western Reserve chemistry, China Medical Univ / Shengjing Hospital, etc.)
- **Sichuan Univ / Chengdu non-WCHS homonyms**: 94 (incl. 4 manually reviewed: Polymer Research Institute `10.1002/app.56877`, `10.1021/acs.iecr.4c01017`; School of Architecture `10.1016/j.ijimpeng.2024.105158`; West China Hospital Ophthalmology `10.3389/fphar.2022.1029584`)
- **Explicit homonym institutions**: 39 (Xiamen Univ virology/vaccinology, Ningbo Univ of Technology, HUST/Tongji plastic surgery, Wuhan/Hunan Univ chemistry, etc.)

*(Manually verified keeps: 6 genuine WCHS/SCU dental implant/titanium papers from borderline review, including Springer monograph `10.1007/978-3-030-28557-9`, plus 2 ORCID public API records `10.1074/jbc.a113.546523` and `10.12016/j.issn.2096-1456.2021.03.001`.)*

## 2. Official Notices Census (Crossref + PubMed + OpenAlex)

Checked **100%** of the `291` disambiguated career papers via PubMed XML (`pub_types` + `CommentsCorrections`) and Crossref REST API (`update-to`, `updated-by`, `relation`, `title`), with `272` Crossref DOIs resolving `200 OK` (18 DOI-404 older/regional items, 1 no-DOI item).

| Official Notice Category | Count |
|---|---:|
| **Retractions** | **0** |
| **Expressions of Concern (EOC)** | **0** |
| **Removals** | **0** |
| **Author Corrections / Corrigenda / Errata (unique original papers)** | **11** |
| PLOS `new_version` updates | 2 |
| False-positive title match excluded (`Anterior retraction`, orthodontic movement, `10.2319/041624-302.1`) | 1 |

### 11 Original Papers with Official Corrections / Errata
1. `10.1038/s41422-018-0049-z` (*Cell Research*, 2018) → Author Correction `10.1038/s41422-019-0180-5` (2019, PMID `31110248`)
2. `10.1038/s41413-019-0058-7` (*Bone Research*, 2019) → Correction `10.1038/s41413-020-00114-0` (2020, PMID `33083096`)
3. `10.1074/jbc.m113.546523` (*J. Biol. Chem.*, 2014) → Correction `10.1074/jbc.a113.546523` (2017)
4. `10.1111/cpr.13075` (*Cell Proliferation*, 2021) → Correction `10.1111/cpr.13159` (2022, PMID `35060634`)
5. `10.15252/embj.201899398` (*The EMBO Journal*, 2018) → Erratum `10.15252/embj.2020105578` (2020)
6. `10.1371/journal.pone.0095689` (*PLoS ONE*, 2014) → Correction `10.1371/journal.pone.0099972` (2014)
7. `10.1073/pnas.1721814115` (*PNAS*, 2018) → Correction `10.1073/pnas.1820917116` (2019)
8. `10.1177/00220345221092752` (*J. Dent. Res.*, 2022) → Correction `10.1177/00220345221133403` (2022)
9. `10.1038/boneres.2017.44` (*Bone Research*, 2017) → Correction `10.1038/s41413-020-0093-4` (2020, PMID `32257529`)
10. `10.1016/j.bbrc.2015.01.080` (*BBRC*, 2015) → Corrigendum `10.1016/j.bbrc.2025.152010` (2025)
11. `10.1038/srep23041` (*Scientific Reports*, 2016) → Author Correction `10.1038/s41598-020-65651-4` (2020, PMID `32514042`)

*(PLOS `new_version`: `10.1371/journal.pbio.3003739` [2026], `10.1371/journal.pgen.1010425` [2022].)*

## 3. Legal OA Source Data Excel OOXML Audit

- **Legal OA target papers screened**: `162` (all papers with PMCID or Nature/Springer/BMC/JCI/JCI Insight/eLife DOI)
- **Papers with legal OA Excel URLs discovered**: `14`
- **Papers successfully downloaded & audited**: **`12/14`** (**`25` `.xlsx` workbooks**, **`292` worksheets**, `0` `.xls`)
- **Papers unavailable via official OA APIs** (PMC HTML challenge + EuropePMC ZIP timeout at 15s cap; no bypass attempted): **`2/14`** (`10.1016/j.stem.2017.02.003`, `10.1016/j.gendis.2020.07.004`)
- **Seed Excel L1s re-verified verbatim from raw `xl/worksheets/*.xml`**: **`2/2`**
- **NEW unretracted L1 Excel papers discovered**: **`0`**
- **Clean non-seed unretracted Excel controls**: **`10/10`**

### 3.1 Verbatim Raw XML Re-Verification of Seed Excel L1s

1. **`10.1038/s41467-020-19360-1`** (*Nature Communications*, 2020, PMID `33154378`, `PMC7645772`; **Last & Corresponding Author**)
   - **Workbook**: `41467_2020_19360_MOESM3_ESM.xlsx` (`1,674,647` bytes)
   - **Sheet / XML**: `Supplementary figure2` (`xl/worksheets/sheet9.xml`)
   - **Range**: `I6:N6` (`Suppl Fig. 2a`, `0.25%AKG`, `2w`) vs `I14:N14` (`Suppl Fig. 2b`, `AKG`, `2m`); **all 12 cells hardcoded (`<f>=null`)**
   - **Verbatim raw floats**:
     - `I`: `30.82` → `20.82` (`Δ = -10.00`)
     - `J`: `31.8` → `21.8` (`Δ = -10.00`)
     - `K`: `32.4` → `22.4` (`Δ = -10.00`)
     - `L`: `32.81` → `22.81` (`Δ = -10.00`)
     - `M`: `33.93` → `23.93` (`Δ = -10.00`)
     - `N`: `39.19` → `25.19` (`Δ = -14.00`)
   - **Verdict**: **`CONFIRMED_SEED_L1_REVERIFIED_XML`** (5/6 exact `-10.00 g` and 1/6 exact `-14.00 g` hardcoded shifts across age cohorts).
   - **Secondary non-L1 / FP notes**: `Figure7` (`xl/worksheets/sheet7.xml`) repeats 18 `IgG` negative-control values to 17 digits between `Fig. 7d` (`H3K9me3`) and `Fig. 7e` (`H3K27me3`), which is permissible if shared from the same chromatin ChIP batch. `Figure1` (`Fig. 1b`) repeated 16-digit floats reflect quantized standard-curve back-calculation and are excluded as FP.

2. **`10.1172/jci177220`** (*Journal of Clinical Investigation*, 2024, PMID `39255038`, `PMC11473147`; **Last & Corresponding Author**)
   - **Workbook**: `JCI177220.sdval.xlsx` (`64,285` bytes)
   - **Sheet / XML**: `FigureS13` (`xl/worksheets/sheet17.xml`)
   - **Range**: `G7:L7` (`m+3 PEP`) vs `G8:L8` (`m+3 PYR`) in `Figure S13B` (`WT` n=3 `G:I`, `Prrx1-Cre;Mettl1fl/fl` n=3 `J:L`); **all 12 cells hardcoded (`<f>=null`)**
   - **Verbatim raw floats (6/6 exact IEEE-754 matches)**:
     - `G7 == G8`: `59.164900000000003`
     - `H7 == H8`: `58.718119999999999`
     - `I7 == I8`: `59.594819999999999`
     - `J7 == J8`: `60.59478`
     - `K7 == K8`: `61.161549999999998`
     - `L7 == L8`: `63.382010000000001`
   - **Verdict**: **`CONFIRMED_SEED_L1_REVERIFIED_XML`** (6/6 exact 17-digit identity between `m+3 PEP` and `m+3 PYR` across both genotypes under 1 mM unlabeled pyruvate tracing).
   - **Explicit FP exclusion in same workbook**: `Figure4!B2:B193 == FigureS14!A1:A192` (`192/192` exact) are both explicitly labeled `TE-non` (same unchanged reference gene set compared against `TE-down` in Fig. 4B and `TE-up` in Fig. S14).

### 3.2 Clean Non-Seed Unretracted Excel Controls (10/10)

| Year | DOI | Journal | Workbooks | Verdict & FP Exclusion Note |
|---|---|---|---:|---|
| 2018 | `10.1038/s41467-018-06898-4` | *Nature Communications* | 1 | `CLEAN_CONTROL` |
| 2023 | `10.1172/jci170173` | *JCI* | 1 | `CLEAN_CONTROL` |
| 2024 | `10.1038/s41467-024-48468-x` | *Nature Communications* | 5 | `CLEAN_CONTROL` (`Fig 7K/7L` = explicit `ΔFS`/`ΔEF` derivatives of `Fig 7I/7J`; `Fig S13C` = summary of `Fig 3I/3J`) |
| 2024 | `10.1172/jci.insight.183684` | *JCI Insight* | 1 | `CLEAN_CONTROL` |
| 2025 | `10.1007/s00418-025-02360-x` | *Histochemistry and Cell Biology* | 2 | `CLEAN_CONTROL` |
| 2026 | `10.1038/s41413-026-00524-6` | *Bone Research* | 1 | `CLEAN_CONTROL` |
| 2026 | `10.1172/jci.insight.194068` | *JCI Insight* | 1 | `CLEAN_CONTROL` |
| 2026 | `10.1172/jci.insight.201852` | *JCI Insight* | 1 | `CLEAN_CONTROL` (`Figure 6H` & `Supp Fig 14B` identically labeled `aKG release` companion plot; `Supp Fig 19A` 1-dp chance collisions) |
| 2026 | `10.1371/journal.pbio.3003739` | *PLOS Biology* | 4 | `CLEAN_CONTROL` (1 benign README comment in `xl/comments1.xml`) |
| 2026 | `10.1371/journal.pgen.1012307` | *PLOS Genetics* | 6 | `CLEAN_CONTROL` |

## 4. Other Seed Modalities (Not Audited by Excel Pipeline)
- `10.1002/advs.202308786` (*Advanced Science*, 2024, PMID `38696610`, `PMC11234428`): Primer/shRNA BLAST seed L1 (covered by sequence audit pipeline).
- `10.1002/advs.202407346` (*Advanced Science*, 2024, PMID `39499780`, `PMC11653653`): Primer/shRNA BLAST seed L1 (covered by sequence audit pipeline).

## 5. Deliverables
- `career_ledger.csv` (291 rows)
- `official_notices.csv` (54 records)
- `excel_verdicts.json` (14 papers, 25 audited `.xlsx` workbooks)
- `summary.json` (machine-readable totals)
- `report.md` (this report)
