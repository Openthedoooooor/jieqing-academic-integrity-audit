# Modality 1 Audit Report — Rank 98: Cheng-Chao Ruan (`阮承超`)

- **ORCID**: `0000-0001-5229-9428` (`Cheng-Chao Ruan`)
- **OpenAlex**: `A5005379148` (`works_count`: 81; `/works` endpoint unavailable/guarded, anchored on ORCID + EuropePMC + PubMed XML + Crossref)
- **Institution Eras (ORCID verified)**:
  - **2011–2020**: Shanghai Institute of Hypertension / Ruijin Hospital, Shanghai Jiao Tong University School of Medicine (`Ruijin_SJTU`)
  - **2020–present**: Department of Physiology and Pathophysiology, School of Basic Medical Sciences, Fudan University (`Fudan_Univ`; plus Shanghai Chest Hospital listed 2025–present on ORCID)
- **Seed DOIs Retained**: `10.1038/s41467-024-46357-x` (PMID `38443404`), `10.1038/s41590-026-02454-1` (PMID `41760906`) — **both verified and retained (2/2)**.

## 1. Full-Career Disambiguation & Attribution Denominators

| Metric | Count |
|---|---:|
| Verified PubMed records (incl. 2 erratum notices) | **65** |
| Verified non-notice articles | **63** |
| Rejected ambiguous/non-matching candidates | **74** |
| Shared with **Rank 66 Yan Lü (`陆炎`)** | **3** |
| Independent of Rank 66 Yan Lü | **62** |
| Era: `Ruijin_SJTU` | **32** |
| Era: `Fudan_Univ` | **28** |
| Era: `Both_Fudan_and_Ruijin_SJTU` | **5** |
| Role (all 65): `corresponding_last` / `first` / `middle` | **10 / 6 / 49** |

### Papers Co-Authored with Rank 66 Yan Lü (`陆炎`)
| Year | Journal | DOI | PMID | Ruan Role | Era | Excel Status |
|---:|---|---|---|---|---|---|
| 2024 | *Mol Metab* | `10.1016/j.molmet.2024.102030` | `39293565` | middle (10/15) | `Fudan_Univ` | No OA Excel found |
| 2025 | *JCI Insight* | `10.1172/jci.insight.174600` | `40043713` | middle (6/14) | `Fudan_Univ` | 5 Excel files listed on PMC (`PMC11981629`); HTML stub skipped cleanly |
| 2026 | *Nat Immunol* | `10.1038/s41590-026-02454-1` | `41760906` | **corresponding_last (11/11)** | `Both_Fudan_and_Ruijin_SJTU` | **PRIORITY_INVESTIGATION (`L1`, `MOESM22`) — Seed** |

## 2. Official Notices Audit (PubMed XML + Crossref)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Papers with Errata / Author Corrections**: **3**
  1. `10.1016/j.cmet.2018.06.013` (*Cell Metab* 2018, PMID `30017353`, **first author**, `Ruijin_SJTU`) → Erratum `10.1016/j.cmet.2020.08.018` (*Cell Metab* 2020, PMID `33027676`).
  2. `10.1161/JAHA.122.026378` (*J Am Heart Assoc* 2022, PMID `35904197`, **middle author**, `Fudan_Univ`) → Correction `10.1161/JAHA.122.020899` (*J Am Heart Assoc* 2023, PMID `36789862`).
  3. `10.1038/s41467-024-46357-x` (*Nat Commun* 2024, PMID `38443404`, **corresponding_last**, `Fudan_Univ`, **Seed**) → Author Correction `10.1038/s41467-024-49969-5` (*Nat Commun* 2024, PMID `38961169`).

## 3. Legal OA Source Data Excel OOXML Forensics (0% FP Gate)

- **Candidate OA/major-publisher papers checked**: **45**
- **Papers yielding valid Excel workbooks**: **3 papers / 23 workbooks** (all Nature Portfolio via `static-content.springer.com`)
- **Cleanly skipped PMC HTML redirect stubs**: **7 papers** (incl. `PMC11981629` *JCI Insight* 2025, `PMC10393074` *Eur Heart J* 2023, `PMC10477848` *Adv Sci* 2023)

| Paper | Journal (Year) | Workbooks | Role / Shared R66 | Verdict | Key Raw-Evidence Notes |
|---|---|---:|---|---|---|
| `10.1038/s41590-026-02454-1` (Seed) | *Nat Immunol* (2026) | 20 | `corresponding_last` / **R66=true** | **PRIORITY_INVESTIGATION (`L1`)** | `MOESM22_ESM.xlsx` (`<f>=0` workbook & target): exact 6-dp clones across independent animal models `9c` vs `9m` (`IL-6 Spa17`, `TNF-α Saline`→`IL-1β Saline`), exact `[-0.1, 0, +0.1]` mean-preserving edit (`IL-6 Saline`), plus `VCAM-1 Saline` (`[+1e-6, 0, 0]`) and `ICAM-1 Saline` (`[-0.300012, -0.01, +0.30998]`). `MOESM7`, `MOESM10`, `MOESM12`, `MOESM13` cleared as benign. |
| `10.1038/s41467-024-46357-x` (Seed) | *Nat Commun* (2024) | 2 | `corresponding_last` / R66=false | **ALREADY_CORRECTED_OR_EOC** | Existing Author Correction (`10.1038/s41467-024-49969-5`). Secondary observation: `MOESM6` `Fig. 2H` (`n=5/7`) reuses `Fig. S5D` (`n=3`) verbatim at 6 dp followed by appended 2-dp values. `MOESM4` (RNA-seq) & `Fig. 5F/5G` Prism `SE of diff.` cleared as benign. |
| `10.1038/s41467-026-77050-w` (Net-new) | *Nat Commun* (2026) | 1 | `middle` / R66=false | **CLEAN** | PMID `42805954`; `MOESM4_ESM.xlsx` (`<f>=86`): all flagged duplicates/midpoints verified as live Excel normalization formulas (`=D3/$D$10`), discrete cell counts, and a standard time axis (`step=0.133333`). |

**Net-New Excel `L1` Hits**: **0** (`1/1` net-new harvested Nature Portfolio paper verified **CLEAN**).  
**Seed Excel `L1` Hits**: **1** (`10.1038/s41590-026-02454-1`, expanded from 2 to **5** `9c`→`9m` Saline/Spa17 comparisons verified in `MOESM22_ESM.xlsx`).

> **Note (Calibrated Forensic Language)**: Findings document reproducible quantitative anomalies in legally obtained Source Data files and warrant formal editorial/institutional clarification; they do not by themselves establish individual intent without original raw instrument records and author responses.
