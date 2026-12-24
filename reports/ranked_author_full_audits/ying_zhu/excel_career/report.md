# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Ying Zhu (朱颖)

**ORCID**: `0000-0002-3813-7577` | **OpenAlex**: `A5084126232`, `A5128132964` *(split profile also detected: `A5129086270`)*  
**Affiliation**: Department of Epidemiology and Biostatistics, School of Public Health / Taikang Center for Life and Medical Sciences, Wuhan University (formerly Tongji Medical College, Huazhong University of Science and Technology; institutional email `zhuying@whu.edu.cn`)  
**Deliverables**: [career_ledger.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ying_zhu/excel_career/career_ledger.csv) | [official_notices.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ying_zhu/excel_career/official_notices.csv) | [excel_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ying_zhu/excel_career/excel_verdicts.json) | [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ying_zhu/excel_career/summary.json)

---

## 1. Full-Career Disambiguation & Fair Attribution

- **Raw PubMed union candidates** (`0000-0002-3813-7577[auid]` + co-authorship with Xiaoping Miao / Jianbo Tian + WHU School of Public Health / Taikang): **`125`**.
- **Purged homonyms & non-target records**: **`16`**
  - **6 WHU Virology Ying Zhu** (`State Key Laboratory of Virology, College of Life Sciences`, distinct email `yingzhu@whu.edu.cn`): PMIDs `38438106`, `39069011`, `41052879`, `41782382`, `42058508`, `43098876`.
  - **2 McMaster University** (`35271968`, `37302874`), **1 Renmin Hospital Critical Care Medicine** (`39962509`), **1 Dept of Biomedical Engineering / Hubei Key Lab of Allergy** (`40733838`).
  - **6 records with no target Ying Zhu byline hit** (`15205355`, `15308044`, `22509336`, `23908149`, `24194831`, `27756247`).
  - *(OpenAlex `A5084126232` also mixes external homonyms from Nanjing Medical University `10.1016/j.jtho.2022.04.011`, Zhejiang University Women's Hospital `10.1016/j.jhazmat.2025.140617`, North China University of Science and Technology `10.1016/j.cellsig.2026.112693`, and `Chen Ying Zhu` `A5101632308` `10.1016/j.cgh.2022.08.003`; all purged.)*
- **True disambiguated PubMed career corpus**: **`109` records** *(note: 1 additional OpenAlex-only confirmed paper w/ Miao & Tian, `10.1093/annonc/mdx789`, PMID `29267898`, *Ann Oncol* 2017, is noted separately outside the PubMed union)*.
- **Critical same-paper homonym correction**: On **two** 2026 papers, **two distinct `Ying Zhu` authors appear on the same byline**:
  1. `10.1038/s41467-026-70222-8` (PMID `41786719`, **seed L1**): Target WHU SPH Ying Zhu (`0000-0002-3813-7577`) is **pos `5/25`, NOT corresponding**. Pos `21/25` (`zhuying@nieh.chinacdc.cn`, China CDC NIEH, Beijing) is the corresponding author. This corrects the legacy seed CSV (`corr_author_l1_count=4` → true **`3/4`** corresponding, **`0/4`** last author on the 4 seeds).
  2. `10.1016/j.jhazmat.2026.142905` (PMID `42748818`, **REMOVED 2026-07-07**): Target WHU SPH Ying Zhu is **pos `19/23`, corresponding** (`zhuying@whu.edu.cn`). Pos `15/23` is the China CDC NIEH homonym.
- **Stratification (`with_xiaoping_miao_or_jianbo_tian` vs `independent`)**:
  - **With Xiaoping Miao or Jianbo Tian**: **`98 / 109` (`89.9%`)** — `89` with Xiaoping Miao, `90` with Jianbo Tian.
  - **Independent (without Miao or Tian)**: **`11 / 109` (`10.1%`)** — predominantly WHU School of Public Health environmental-health / infectious-disease collaborations (`Ranran Song`, `Wei Liu`, `Yuanyuan Li`, `Xiao-Yi Lu`) plus 1 HUST Tongji 2015 *PLoS One* (`26079375`, last author).
- **Author role breakdown (PubMed XML)**: First **`4`**, Last **`3`**, Corresponding email `zhuying@whu.edu.cn` **`6`**, Target ORCID `0000-0002-3813-7577` **`8`**.
- **Fair attribution summary**: **100%** of confirmed unretracted L1 Excel papers (`6/6`), **100%** of retractions (`1/1`), **100%** of removals (`1/1`), and **100%** of Author Corrections (`2/2`) are co-authored **WITH both Xiaoping Miao AND Jianbo Tian**. In the **`11` independent papers**: **`0`** L1s, **`0`** retractions, **`0`** removals, **`0`** EOCs, **`0`** corrections.

---

## 2. Official Notice Census (`109 / 109` PubMed + Crossref)

| Status | Count | Original Paper → Official Notice | Co-authored w/ Miao & Tian | Ying Zhu Role |
|---|---:|---|---|---|
| **Retraction** | **1** | *Nat Cancer* 2025 `10.1038/s43018-025-01031-z` (PMID `40854986`) → Retraction Note `10.1038/s43018-026-01317-w` (PMID `43155190`, `2026-12-08`) | Yes | pos `35/37` (middle, non-corr) |
| **Removal** | **1** | *J Hazard Mater* 2026 `10.1016/j.jhazmat.2026.142905` (PMID `42748818`) → Crossref `Removal` (`2026-07-07`) | Yes | pos `19/23`, **Corr** (`zhuying@whu.edu.cn`) |
| **Author Correction** | **2** | (1) *Nat Immunol* 2024 `10.1038/s41590-024-01945-3` (PMID `39223350`, **shared L1**) → `10.1038/s41590-026-02602-7` (PMID `42409950`, `2026-07-06`)<br>(2) *Nat Commun* 2018 `10.1038/s41467-018-06136-x` (PMID `30206226`) → `10.1038/s41467-025-58613-9` (PMID `40216770`, `2025-04-11`) | Yes (2/2) | pos `4/32` & pos `3/25` (middle, non-corr) |
| **Expression of Concern** | **0** | None detected | — | — |

*(Total records in `official_notices.csv`: `7` = `4` original papers + `3` linked PubMed notice entries.)*

---

## 3. Legal OA Source Data Excel OOXML Audit (`30` Springer Nature probed → `11` DOIs, `109` `.xlsx`, `0` `.xls`, `0` PDFs)

### A. Confirmed Unretracted L1 Papers (`6 / 6` Verbatim Raw-XML Re-Verified; ALL `with_miao_or_tian=True`)

| DOI | Live PMID (PMCID) | Journal (Year) | Group | Ying Zhu Role | Workbook (`wb_f` / `sheet_f`) | Verbatim Raw `xl/worksheets/*.xml` Confirmation |
|---|---|---|---|---|---|---|
| `10.1038/s41467-025-62826-3` | `40796918` (`PMC12344015`) | *Nat Commun* (2025) | **Seed L1** (M+T) | pos `16/18`, **Corr**, ORCID | `MOESM17` (`0`/`0`) | `Sheet 1`: `R5 (Th8\|BMI)` == `R11 (Th8\|LDL_C)` exact clone (`C=2.9467091373239601E-243`, `D=4.8132930158004896`, `E=4.3540152505688603`, `F=5.3253006102795304`). |
| `10.1038/s41467-025-67238-x` | `41387722` (`PMC12804750`) | *Nat Commun* (2025) | **Seed L1** (M+T) | pos `18/20`, **Corr**, ORCID | `MOESM16` (`0`/`0`) | `Supplementary Data 14`: `ADAM15..TNFSF11` rows `R362:R407` (`UC`) == `R413:R458` (`Crohn`) verbatim clones. |
| `10.1038/s41467-026-70222-8` | `41786719` (`PMC13087138`) | *Nat Commun* (2026) | **Seed L1** (M+T) | pos `5/25`, **Non-corr**, ORCID | `MOESM13` (`0`/`0`) | `Fig.6d`: 8/9 reps `G4:G9,G11:G12` vs `H4:H9,H11:H12` satisfy `GG = AG - 0.030` exactly (`0.089→0.059`, `0.107→0.077`, `0.125→0.095`, `0.102→0.072`, `0.080→0.050`, `0.058→0.028`, `0.069→0.039`, `0.051→0.021`). |
| `10.1186/s13073-025-01578-7` | `41275212` (`PMC12751435`) | *Genome Med* (2025) | **Seed L1** (M+T) | pos `17/20`, **Corr** | `MOESM2` (`0`/`0`) | `Table S20`: `R5 (AAA\|Omega-6-by-Omega-6)` == `R168 (Liver_cancer\|M-VLDL-P)` with 9-dp vs 16-dp truncation asymmetry. |
| `10.1038/s41467-023-41690-z` | `37749132` (`PMC10520073`) | *Nat Commun* (2023) | **Shared L1** (M+T, non-seed) | pos `26/28`, non-corr | `MOESM11` (`19`/`0`) | `Fig.S10e`: `H38:H40` (`440773, 405826, 420212`) vs `L38:L40` (`540773, 605826, 520212`, exact `+100k/+200k/+100k`). `Fig.5e`: `AB21:AB23` == `AN21:AN23` (`16.527929306030273, 16.352382659912109, 16.666128158569336`). |
| `10.1038/s41590-024-01945-3` | `39223350` | *Nat Immunol* (2024) | **Shared L1** (M+T, non-seed, post-corr) | pos `4/32`, non-corr | `MOESM5` (`17744`/`0`) | **Survives `2026-07-06` Author Correction**: `Fig.7h!E4 (1460.672)→7m!E10 (1260.672, -200)`, `E6 (1773.78)→7m!F10 (1793.78, +20)`, `E8 (1974.048)→7m!B10 (2274.048, +300)`, `E9 (2285.276)→7m!P10,T10 (1785.276, -500)`, `F6==F17 (2784.301)`. |

### B. Retracted Corroboration (`1 / 1`, excluded from unretracted L1 count)

- `10.1038/s43018-025-01031-z` (*Nat Cancer* 2025, PMID `40854986`, pos `35/37`, w/ Miao & Tian, **RETRACTED `2026-12-08`**): `17` `.xlsx` downloaded & scanned (`5` flagged sheets, `3` formulas).

### C. Clean Controls (`4 / 4` CLEAN, `0` hard anomalies)

- **Shared Miao/Tian (`3 / 3` clean)**:
  - `10.1038/s41467-023-43771-5` (*Nat Commun* 2023, `24` `.xlsx`) — benign FUMA multi-trait eQTL mappings sharing gene/tissue.
  - `10.1186/s40779-024-00539-2` (*Mil Med Res* 2024, `1` `.xlsx`) — benign rounded zeros/ties.
  - `10.1186/s12916-024-03682-8` (*BMC Med* 2024, `1` `.xlsx`) — benign shared GTExv8 reference weights across subregions.
- **Independent of Miao & Tian (`1 / 1` clean)**:
  - `10.1038/s41597-022-01679-7` (*Sci Data* 2022, PMID `36088366`, pos `4/9`, `1` `.xlsx`, `1` sheet, `0` formulas, `0` flagged sheets).

---

*Prepared under calibrated forensic standards: raw OOXML anomalies document reproducible quantitative discrepancies requiring primary lab-notebook/instrument-file review and author response; zero PII, zero server credentials, zero PDFs.*
