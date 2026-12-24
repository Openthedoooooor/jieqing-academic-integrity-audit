# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Jianbo Tian (田剑波)

**ORCID**: `0000-0001-9493-694X` | **OpenAlex**: `A5011075675`  
**Affiliation**: School of Public Health / Taikang Center for Life and Medical Sciences, Wuhan University (formerly Tongji Medical College, Huazhong University of Science and Technology)  
**Deliverables**: [career_ledger.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jianbo_tian/excel_career/career_ledger.csv) | [official_notices.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jianbo_tian/excel_career/official_notices.csv) | [excel_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jianbo_tian/excel_career/excel_verdicts.json) | [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jianbo_tian/excel_career/summary.json)

---

## 1. Full-Career Disambiguation & Fair Attribution

- **Raw candidates** (OpenAlex `A5011075675` + ORCID + 5 Wuhan/HUST split profiles + PubMed `esearch`/`efetch`): **`130`**
- **Purged**: **`2`**
  1. `10.3390/ma19050991` (PMID `41828257`, *Materials* 2026) — genuine civil-engineering homonym (Xi'an University of Technology).
  2. `10.4049/jimmunol.2000981` (PMID `33298617`, *J Immunol* 2021) — same HUST Tongji department, co-authored with Xiaoping Miao, but listed under an alternate ORCID (`0000-0002-4641-0262`); strictly excluded under the target-ORCID disambiguation rule.
- **True disambiguated career corpus**: **`128` papers** (`2015–2026`, `6/6` seed L1s present).
- **Author role breakdown**: First author **`13`**, Last author **`14`**, Corresponding author **`43`**.
- **Xiaoping Miao co-authorship stratification**:
  - **With Xiaoping Miao**: **`100 / 128` (`78.1%`)**
  - **Independent (without Xiaoping Miao)**: **`28 / 128` (`21.9%`)**
  - *(With Ying Zhu: `93 / 128`, `72.7%`)*
- **Critical attribution finding**: **ALL `6 / 6` seed confirmed L1 papers** are co-authored WITH **both Xiaoping Miao and Ying Zhu** (live PubMed/Crossref XML confirmed that even `10.1038/s41467-025-62826-3` includes Xiaoping Miao and Ying Zhu). `0` seed L1s and `0` new L1s were found in Jianbo Tian's `28` independent papers (note: none of the 28 independent papers exposed downloadable legal OA Springer Nature Excel Source Data workbooks).

---

## 2. Official Notice Census (`128 / 128` Crossref + PubMed)

| Status | Count | Details (Original Paper → Notice) | Co-authored w/ Xiaoping Miao |
|---|---:|---|---|
| **Retraction** | **1** | *Nat Cancer* 2025 `10.1038/s43018-025-01031-z` (PMID `40854986`) → Retraction Note `10.1038/s43018-026-01317-w` (PMID `43155190`, `2026-12-08`) | Yes |
| **Removal** | **1** | *J Hazard Mater* 2026 `10.1016/j.jhazmat.2026.142905` (PMID `42748818`) → Crossref `removal` (`2026-07-07`) | Yes |
| **Author Correction** | **3** | (1) *Nat Immunol* 2024 `10.1038/s41590-024-01945-3` (PMID `39223350`, **seed L1**) → `10.1038/s41590-026-02602-7` (`2026-07-06`)<br>(2) *Nat Commun* 2018 `10.1038/s41467-018-06136-x` (PMID `30206226`) → `10.1038/s41467-025-58613-9` (`2025-04-11`)<br>(3) *eLife* 2024 `10.7554/elife.98238` (PMID `39320349`) → `10.7554/elife.113472` (`2026-10-14`) | Yes (3/3) |
| **Expression of Concern** | **0** | None detected | — |

*(Total notice records in `official_notices.csv`: `9` = `5` original papers + `4` linked PubMed notice entries.)*

---

## 3. Legal OA Source Data Excel OOXML Audit (`10` papers, `128` `.xlsx` workbooks, `0` `.xls`)

### A. Seed L1 Verbatim Raw-XML Re-Verification (`6 / 6` Verified)

> Note: API-only bibliographic lock corrected minor PMID transcription drift in legacy cluster CSVs; all PMIDs below are live PubMed XML verified.

| DOI | Live PMID (PMCID) | Journal (Year) | Jianbo Tian Role | Workbook (`wb_total_f` / target `<f>`) | Verbatim Raw `xl/worksheets/*.xml` Confirmation |
|---|---|---|---|---|---|
| `10.1038/s41467-026-70222-8` | `41786719` (`PMC13087138`) | *Nat Commun* (2026) | 23/25, Corr | `MOESM13` (`0` / `0`) | `Fig.6d` (`sheet15.xml`): 8/9 reps `G4:G9,G11:G12` vs `H4:H9,H11:H12` satisfy `GG = AG - 0.030` exactly (`0.089→0.059`, `0.107→0.077`, `0.125→0.095`, `0.102→0.072`, `0.080→0.050`, `0.058→0.028`, `0.069→0.039`, `0.051→0.021`). `Fig.6c` (`sheet14.xml`): exact arithmetic sequences (`AG` `+0.023×3, +0.022×5`; `GG` `-0.015, -0.016×7`). |
| `10.1038/s41467-023-41690-z` | `37749132` (`PMC10520073`) | *Nat Commun* (2023) | 27/28, Corr | `MOESM11` (`19` / `0`) | `Fig.S10e` (`sheet54.xml`): `H38:H40` (`440773, 405826, 420212`) vs `L38:L40` (`540773, 605826, 520212`, exact `+100k/+200k/+100k`). `Fig.5e` (`sheet34.xml`): `AB21:AB23` == `AN21:AN23` (`16.527929306030273, 16.352382659912109, 16.666128158569336`). `Fig.3h` vs `Fig.3j`: `35/35` exact matches in `C6:G12`. |
| `10.1038/s41467-025-62826-3` | `40796918` (`PMC12344015`) | *Nat Commun* (2025) | 18/18, Last, Corr | `MOESM17` (`0` / `0`) | `Sheet 1` (`sheet1.xml`): `R5 (Th8|BMI)` == `R11 (Th8|LDL_C)` (`P=2.9467091373239601E-243`, `OR=4.8132930158004896`); `R12 (Th8|Hb)` == `R14 (Th8|WBC)` (`OR=5.7996093219001397`). |
| `10.1038/s41590-024-01945-3` | `39223350` | *Nat Immunol* (2024) | 31/32, Corr | `MOESM5` 2026-06-29 patched (`17,744` in `Fig.4i` / `0` in `Fig.7*`) | **Survives 2026-07-06 Author Correction**: `Fig.7h!E4 (1460.672)→7m!E10 (1260.672, -200)`, `E6 (1773.78)→7m!F10 (1793.78, +20)`, `E8 (1974.048)→7m!B10 (2274.048, +300)`, `E9 (2285.276)→7m!P10,T10 (1785.276, -500)`, `E19 (573.362)→7l!O10 (773.362, +200)`, `F16==7l!B10 (2765.38)`, `F6==F17 (2784.301)`; `Fig.7o`: `L3→V3 (-3)`, `M3→W3 (+2)`, `R5→AB5 (+10)`, `U5==AE5 (149.058)`. |
| `10.1038/s41467-025-67238-x` | `41387722` (`PMC12804750`) | *Nat Commun* (2025) | 20/20, Last, Corr | `MOESM16` (`0` / `0`) | `Supplementary Data 14` (`sheet1.xml`): **`414 / 414` cells** (46/46 rows × 9 cols `C:K`) bit-for-bit identical between `UC` (`R362:R407`) and `Crohn` (`R413:R458`). |
| `10.1186/s13073-025-01578-7` | `41275212` (`PMC12751435`) | *Genome Med* (2025) | 20/20, Last, Corr | `MOESM2` (`0` / `0`) | `Table S20` (`sheet21.xml`): `R5 (AAA|Omega-6-by-Omega-6)` == `R168 (Liver_cancer|M-VLDL-P)` with 9-dp vs 16-dp truncation asymmetry (`p_diff=0.999`). `Table S23` vs `Table S24`: `24/28` exact identical AUCs. |

### B. Non-Seed OA Excel Papers (`4` papers)

- **Retracted Notice Corroboration (`1 / 4`, excluded from new unretracted L1s)**:
  - `10.1038/s43018-025-01031-z` (*Nat Cancer* 2025, `19` `.xlsx`, **RETRACTED `2026-12-08`**): `43018_2025_1031_MOESM3_ESM.xlsx :: Supplementary Table9` (*Differential ATAC-seq regions*) contains **cross-chromosome exact row clones** across `CRC001_N..CRC010_N`:
    - `R124` (`Peak4038`, `chr2:20101374-20101929`) == `R6192` (`Peak17`, `chr10:38692068-38692223`) exact match across all 10 shown samples.
    - `R433` (`Peak2373`, `chr18:11033182-11033953`) == `R5265` (`Peak2372`, `chr1:161053159-161053682`) across all 10 shown samples with **9-dp vs 16-dp truncation asymmetry** (e.g., `F433=2.076674096` vs `F5265=2.0766740963332402`).
- **Clean Controls (`3 / 3` non-seed unretracted OA Excel papers CLEAN, `0` hard anomalies)**:
  - `10.1038/s41467-023-43771-5` (*Nat Commun* 2023, `25` `.xlsx`) — benign FUMA multi-trait eQTL mappings sharing gene/tissue (`UBE2Q2L` AS vs AL).
  - `10.1186/s40779-024-00539-2` (*Mil Med Res* 2024, `1` `.xlsx`) — benign rounded zeros/ties.
  - `10.1186/s12916-024-03682-8` (*BMC Med* 2024, `1` `.xlsx`) — benign shared GTExv8 hippocampal reference weights mapped across hippocampal subregions.

---

*Prepared under calibrated forensic standards: raw OOXML anomalies document reproducible quantitative discrepancies requiring primary lab-notebook/instrument-file review and author response; zero PII, zero server credentials, zero PDFs.*
