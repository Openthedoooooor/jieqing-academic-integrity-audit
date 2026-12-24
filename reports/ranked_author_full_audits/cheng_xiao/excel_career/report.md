# Modality 1 Career & Source Data Excel OOXML Audit — Rank 97: Cheng Xiao (`肖诚`)

- **ORCID**: `0000-0001-9649-7450` | **OpenAlex**: `A5067786455` (note: `/works` returned HTTP 429; anchored on ORCID + PubMed XML + EuropePMC + Crossref)
- **Primary Affiliation**: Jiangsu Province Key Laboratory of Anesthesiology / School of Anesthesiology, Xuzhou Medical University (`2016–present`)
- **Prior Verified Affiliations**: California Institute of Technology (`2006–2016`, Senior Research Fellow), Rutgers New Jersey Medical School (`2004–2006`, Research Associate)
- **Seed DOIs Verified**: `10.1038/s41467-025-59857-1` (`PMID:40379709`, `PMC12084612`), `10.1371/journal.pbio.3003923` (`PMID:42545964`, `PMC13432146`)
- **Compute Placement**: R2 (104 CPUs, `OMP_NUM_THREADS=4`)

---

## 1. Career Disambiguation Denominators

- **Candidate PMIDs screened**: `147`
- **Verified career papers retained**: **`72`** (`0` missing ORCID DOIs; `1` Caltech *Nat Protoc* 2015 protocol paper `PMID:26492141` manually rescued after keyword check)
- **Excluded homonyms / non-matching candidates**: `75` (including China-Japan Friendship Hospital immunology, genomics, chemistry, sensors, cancer DNA methylation `PMID:36291754`)

| Era / Geography | Count |
|---|---:|
| `US_Caltech_Rutgers` | 35 |
| `Xuzhou_Med_China` | 31 |
| `Other_Unclassified` (2003–2005 China pre-US hippocampal papers) | 4 |
| `US_China_collab` | 2 |

| Authorship Role | Count |
|---|---:|
| `middle` | 38 |
| `corresponding_last` | 13 |
| `first` | 13 |
| `co_corresponding` | 8 |

---

## 2. Official Notices Audit (`72/72` Crossref + PubMed XML)

- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Author Corrections / Errata**: `0`
- **Excluded-homonym notice logged for transparency**: `PMID:32699374` (`10.1038/s41587-020-0640-y`, *Nat Biotechnol* 2020) — belongs to excluded genomics `Xiao C` paper `PMID:32541955`, NOT Cheng Xiao.

---

## 3. Legal OA Source Data Excel OOXML Forensics (`0%` FP Raw-Cell Verified)

- **Candidate OA/major-publisher papers scanned**: `61`
- **Papers with valid real `.xlsx` Source Data**: **`9`** (`11` real `.xlsx` workbooks; `2` misnamed non-xlsx zips skipped)
- **Clean papers**: **`3 / 9` (`33.3%`)** (`36522327`, `37069246`, `42156381`)
- **Papers with quantitative anomalies (unretracted)**: **`6 / 9`** (`2` confirmed seeds + **`2` net-new Priority Investigation `L1`** + **`2` net-new Qualified `L2`**)

| PMID | Year | Journal | DOI | Role | Seed? | Tier | Key Verified Observation |
|---|---:|---|---|---|---|---|---|
| `40379709` | 2025 | *Nat Commun* | `10.1038/s41467-025-59857-1` | `corresponding_last` | **Yes** | **Priority (`L1`)** | `Fig 4!M3:M17` (`NOR`) == `AA3:AA17` (`Social`): **15/15** bit-identical 5-decimal values (`mean=5.607663`). `wb_f=662`, `sheet_f=40`, `range_f=0/15`. |
| `42545964` | 2026 | *PLoS Biol* | `10.1371/journal.pbio.3003923` | `corresponding_last` | **Yes** | **Priority (`L1`)** | `S7 Fig!AE2:AE17` (`CNO`) == `AH2:AH17` (`SNI-CNO`): **16/16** bit-identical 6-decimal values (`492.944855, 223.669991, ...`). `wb_f=187`, `sheet_f=0`, `range_f=0/16`. |
| `38386616` | 2024 | *PLoS Biol* | `10.1371/journal.pbio.3002518` | `middle` (8/9) | **No** | **Priority (`L1`)** | `s014.xlsx` `S2 Fig` Panel G `Naïve-EYFP` (`F2:F38`) == `SNI-EYFP` (`G2:G38`): **37/37** bit-identical 9-decimal floats (`1.858946045, ...`); same trace shifted across `eYFP (heat)` and `eYFP(vF)` (with sign flip in `C23`). `wb_f=0`. |
| `42986870` | 2026 | *PLoS Biol* | `10.1371/journal.pbio.3004096` | `middle` (5/7) | **No** | **Priority (`L1` — verify)** | `s010.xlsx` `Fig 7!AZ1512:AZ2000` (`eYFP(633nm)`) == `SFig 7!A1512:A2000` (`GCaMP6s`): **500/500** bit-identical 6-decimal floats (`1.83096, 2.130189, ...`). `wb_f=0`. |
| `40392890` | 2025 | *PLoS Biol* | `10.1371/journal.pbio.3003170` | `middle` (6/7) | **No** | **Qualified (`L2`)** | `Figure 5` Panel E (`CHR2 | Ipsilateral | Off`, `J4:J11`) == Panel G (`NpHR | Ipsilateral | Off`, `Z4:Z11`): **8/8** exact 2-decimal values; rows 12–13 echo Panel E `Contralateral`/`Ipsilateral Off`. `wb_f=15`, `sheet_f=0`. |
| `42156761` | 2026 | *Nat Commun* | `10.1038/s41467-026-73206-w` | `co_corresponding` | **No** | **Qualified (`L2`)** | `Fig.7` Panel g `off` (`P2:P9`) == Panel h `Contra` (`V2:V9`): **8/8** exact 2-decimal values (`7.5, 5.93, 7.97, ...`), while Panel h has its own `off`/`Ipsi`. `S.Fig.5` shared `eYFP` excluded as benign. `wb_f=0`. |
| `36522327` | 2022 | *Nat Commun* | `10.1038/s41467-022-35474-0` | `co_corresponding` | No | **CLEAN** | Shared baseline `Control-Pre` cohort across `S. Fig. 4` Panel b & Panel c. |
| `37069246` | 2023 | *Nat Commun* | `10.1038/s41467-023-37968-x` | `corresponding_last` | No | **CLEAN** | Aggregated `All Figures` mirror + shared `VP-ChAT-eGFP` baseline & `crs`/`cums` control cohorts. |
| `42156381` | 2026 | *Nat Commun* | `10.1038/s41467-026-73205-x` | `co_corresponding` | No | **CLEAN** | Right-side plotting mirrors in `Sfig. 1` (`Panel c`/`Panel d`). |

---

## 4. Calibrated Forensic Language Note

All observations above represent reproducible quantitative anomalies in legally published open-access Source Data Excel workbooks; without lab notebooks, raw instrument files, and author replies, they are classified as investigation priority tiers rather than determinations of intent. Notably, the **2 net-new `L1` anomalies** (`38386616`, `42986870`) and `40392890` carry `middle` authorship for Cheng Xiao (though `core.xml` records `Cheng Xiao` as creator/lastModifiedBy on `38386616` and `40392890`), and must be evaluated accordingly alongside the `corresponding_last` seed findings (`40379709`, `42545964`).
