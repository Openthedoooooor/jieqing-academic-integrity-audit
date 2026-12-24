# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel OOXML Audit — Bo Zhong (钟波)

- **Rank / Batch**: Rank #13 (Batch 3)
- **Canonical Name**: Bo Zhong (钟波)
- **Institution**: College of Life Sciences / Medical Research Institute, Wuhan University (武汉大学生命科学学院 / 医学研究院)
- **ORCID**: `0000-0002-3832-2895` | **OpenAlex ID**: `A5000618507`
- **Audit Scope**: Full career (`2006–2026`), strict zero-homonym disambiguation, Crossref + PubMed official notice census, and verbatim raw OOXML (`xl/worksheets/*.xml`) forensics across all legal OA Source Data Excel workbooks.

---

## 1. Executive Summary

| Metric | Value |
|---|---|
| Raw candidate records (OpenAlex `A5000618507`/ORCID + PubMed) | **286** |
| Homonyms & non-article records purged | **179** (incl. 2 WHU geodesy/GRACE papers inside OpenAlex `A5000618507` & 6 *Phys. Rev. Lett.* physics collaboration papers) |
| **True disambiguated career corpus (`true_career_corpus_n`)** | **103** research/review papers (`2006–2026`) + **4** standalone notice records |
| Author role breakdown (`n = 103`) | First: **11** \| Last: **23** \| Co-senior/penultimate: **19** \| Co-author: **50** |
| Crossref metadata checked | **112** DOIs (covering 100% of career articles with DOIs) |
| Official **Retractions** / **Expressions of Concern (EOC)** | **0** / **0** |
| Official **Author Corrections / Errata / Corrigenda** records | **13** linked records (9 distinct articles + 4 standalone notice records) |
| Legal OA Source Data Excel papers audited | **12** papers (**43** `.xlsx` workbooks, **0** `.xls`) |
| **Seed L1 Excel papers re-verified verbatim from raw XML** | **5 / 5** (all unretracted; all Bo Zhong corresponding/co-corresponding!) |
| **Additional non-seed L1 Excel papers** | **1 / 7** (`10.1038/s41467-025-59621-5`, *Nat Commun* 2025 — Bo Zhong is **middle co-author**, corr: Jinfang Zhang\* et al.) |
| **Clean Excel controls** | **6 / 7** non-seed (`85.7%`); **6 / 12** overall (`50.0%`) |
| **Bo Zhong corresponding/co-corresponding Excel L1 rate** | **5 / 7 (`71.4%`)** |

---

## 2. Strict Zero-Homonym Disambiguation

- **Pinned Identity**: ORCID `0000-0002-3832-2895` + Wuhan University immunology lineage (innate immunity, MITA/STING, MAVS, USP25/USP2/RNF115 ubiquitination; Hong-Bing Shu PhD mentor & MD Anderson Chen Dong postdoc lineage).
- **Major Homonyms Explicitly Purged (179 total)**:
  - OpenAlex `A5051845910` (Harbin Institute of Technology, 226 works)
  - OpenAlex `A5056733015` (CAS Aerospace Information Research Institute, 130 works)
  - OpenAlex `A5101752846` (China Academy of Engineering Physics / Laser Fusion, 63 works)
  - OpenAlex `A5087253826` (WHU School of Geodesy & Geomatics / Chongqing Univ. of Posts & Telecom, 58 works — including **2 GRACE hydrology/gravity papers** `10.1016/j.geog.2016.04.007` and `10.1016/j.geog.2015.07.004` that OpenAlex had erroneously merged into `A5000618507`)
  - **6 *Physical Review Letters* particle-physics collaboration papers** (`10.1103/physrevlett.116.042001`, `.117.042002`, `.121.081802`, `.130.081901`, `.130.231901`, `.133.021901`)
  - Non-article records (`10.7554/elife.78301.sa2` author response, `10.5061/dryad.x3ffbg7h1` dataset)
  - **Restored True Paper**: `10.1186/s12915-021-01211-0` (*BMC Biology* 2022, WHU bio lineage).

---

## 3. Official Retractions / EOC / Corrections Census

- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Corrections / Errata / Corrigenda**: **13** flagged records in [official_notices.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/bo_zhong/excel_career/official_notices.csv) (including *PNAS* 2015, *Virology* 2017/2026, *Immunity* 2017, *EBioMedicine* 2017/2020, *Cell Discovery* 2018, *Cell Research* 2020, *Cell Insight* 2022/2023). None of the 5 seed L1 papers or the 6th co-author L1 paper carry any official retraction, EOC, or correction notice.

---

## 4. Verbatim Raw OOXML Verification of All 5 Seed L1s + 1 Co-Author L1

All cell values below were re-read directly from raw `xl/worksheets/sheet*.xml` bytes (`<v>` raw text, `<f>` formula check):

### 4.1 Seed L1 #1 — `10.1038/s41418-026-01838-y` (*Cell Death & Differentiation*, 2026, Unretracted)
- **Role**: Bo Zhong\* & Dandan Lin\* (Co-Corresponding; penultimate) | **Workbooks**: 4 `.xlsx` | **`lastModifiedBy`**: `Administrator`, `洪旭 李`
- **File / Sheets / Range**: `41418_2026_1838_MOESM6_ESM.xlsx` → `Figs.S2!AW9:AW78`; `Figs.S8!B6:C10`
- **Verbatim Evidence**: **52 hardcoded constant-step linear progressions (`f=None`)** in xCELLigence RTCA curves. `Figs.S2!AW9:AW78` runs 70 consecutive hours with exact step `+0.0234`: `AW9=6.1199999999999997E-2`, `AW10=8.4599999999999995E-2`, `AW11=0.108`, `AW12=0.13139999999999999`, `AW13=0.15479999999999999` … `AW76=1.629`, `AW77=1.6524000000000001`, `AW78=1.6758`. `Figs.S8!B6:B10` (`0.3252, 0.4183, 0.5114, 0.6045, 0.6976`, step `+0.0931`) and `C6:C10` (`0.3086, 0.4266, 0.5446, 0.6626, 0.7806`, step `+0.1180`). Zero comparable linear progressions exist in any of the other 11 audited workbooks.

### 4.2 Seed L1 #2 — `10.1038/s41423-024-01131-3` (*Cellular & Molecular Immunology*, 2024, Unretracted)
- **Role**: Bo Zhong & Dandan Lin\* (Co-Corresponding; penultimate) | **Workbooks**: 2 `.xlsx` | **`lastModifiedBy`**: `Administrator`
- **File / Sheet / Range**: `41423_2024_1131_MOESM3_ESM.xlsx` → `Information of each patients` (`xl/worksheets/sheet2.xml`), `R36:T51` & `P45:U45 == P48:U48`
- **Verbatim Evidence** (`f=None`): SLE patient cohort 14–16 digit `ISG15` tail cloning with exact integer / `0.1`-multiple offsets:
  - Patient 14 `R17=1.9191108899422142` → Patient 46 `R49=5.9191108899422096` (`+4.0`), `S49=2.91911088994221` (`+1.0`), `T49=1.91911088994221` (`+0.0`).
  - `R21=3.2790648480046349` → `R37=4.2790648480046301` (`+1.0`); `R8=1.0051750887909621` → `S37=T37=5.5051750887909598` (`+4.5`).
  - `R11=0.82198190284593309` → `R38=0.92198190284593295` (`+0.1`); `R27=0.87851793487143059` → `S38=1.37851793487143` (`+0.5`), `T38=3.37851793487143` (`+2.5`).
  - Duplicate distinct patients Row 45 (ID=42) == Row 48 (ID=45): `P=8`, `Q=5.0799999999999998E-2`, `R=2.0196683641305602`, `S=2.323649864343361`, `T=3.3236498643433601`, `U=3.56`.

### 4.3 Seed L1 #3 — `10.1038/s43018-020-0089-4` (*Nature Cancer*, 2020, Unretracted)
- **Role**: Bo Zhong\* (Last/Corresponding) | **Workbooks**: 16 `.xlsx` | **`lastModifiedBy`**: `Zhong Bo`, `wangx`
- **Files / Sheets / Ranges**: `43018_2020_89_MOESM{10,13,20}_ESM.xlsx` → `Figure S5`, `Figure 5`, `Figure 7`
- **Verbatim Evidence**:
  - `MOESM20::Figure S5` `Il1b` row 14: `C14=21.7016` → `F14=30.7016` (`+9.0`), `D14=34.5223` → `G14=24.5223` (`-10.0`), `I14=27.5075` → `L14=37.5075` (`+10.0`), `J14=33.3144` → `M14=13.3144` (`-20.0`), `K14==N14=30.411`.
  - `MOESM10::Figure 5` offsets: `H54=3.127483` → `L54=4.127483` (`+1.0`), `I55=4.94054` → `L55=2.94054` (`-2.0`), `G55=12.09622` → `E63=32.09622` (`+20.0`), `C56==E56=36.11334`, `C57=8.434125` → `E57=6.434125` (`-2.0`), `I57==L57=2.348215`, `C58=1.924847` → `G58=1.624847` (`-0.3`), `I58=0.736005` → `L58=0.936005` (`+0.2`).
  - Cross-workbook `TNKS` **12/12 exact identical**: `MOESM10::Figure 5!C89:N89 == MOESM20::Figure S5!C72:N72` (`8.074643, 9.68656 ... 5.002469`).
  - Cross-panel `SOCS3` **5/5 exact identical**: `MOESM13::Figure 7e!H28:L28 == Figure 7j!H62:L62` (`2.758973, 6.164141, 6.973167, 5.498837, 5.754081`).
  - Note: `43018_2020_89_MOESM2_ESM.xlsx` was non-ZIP on publisher server (skipped cleanly).

### 4.4 Seed L1 #4 — `10.1038/s41467-020-19318-3` (*Nature Communications*, 2020, Unretracted)
- **Role**: Bo Zhong\* (Last/Corresponding) | **Workbooks**: 1 `.xlsx` (from `.zip`) | **`lastModifiedBy`**: `Zhong Bo`
- **File / Sheets / Ranges**: `41467_2020_19318_MOESM3_ESM.zip :: numerical source data.xlsx` → `Figure 4`, `Figure S5`, `Figure S6`
- **Verbatim Evidence** (`f=None`): **84/84 bit-for-bit identical cells**:
  - `Figure 4!C4:D8,C10:D14` (SeV) == `S4:T8,S10:T14` (EMCV): **20/20** exact (`C4=30.48==S4`, `D4=42.18==T4`, `C10=64.51321==S10`, `D14=227.3353==T14`).
  - `Figure S5!E35:L38` (`Ifnb`) == `E40:L43` (`Ip10`): **32/32** exact.
  - `Figure S6!E21:L24` (`Ifnb`) == `E26:L29` (`Il6`): **32/32** exact.

### 4.5 Seed L1 #5 — `10.1038/s41467-020-19973-6` (*Nature Communications*, 2020, Unretracted)
- **Role**: Bo Zhong\* (Last/Corresponding) | **Workbooks**: 2 `.xlsx` | **`lastModifiedBy`**: `NING MEI`
- **File / Sheets / Ranges**: `41467_2020_19973_MOESM5_ESM.xlsx` → `Figure 2`, `Figure 4 & Figure 5`, `Figure 1`
- **Verbatim Evidence**:
  - `Figure 2e` 6-digit tumor sizes: `R9:R15 == S8:S14` (**7/7** exact, e.g., `298318`) and `R16:R24 == S16:S24` (**9/9** exact, e.g., `233740`) = **16/17** top KP vs KP7 tumors identical.
  - Cross-experiment exact `0.4000×` scaling: `Figure 4!I27:I32` (`543.6888, 498.4032, 707.8163, 641.8512, 1388.671, 409.1409`) → `Figure 5!Q41:Q46` (`217.4512, 199.3856, 283.105, 256.7704, 555.4504, 163.6696`), ratios `0.39996–0.40005`.
  - `Figure 1a` vs `1b` exact `2.5000×` scaling: `T4=0.2427→Q7=0.6068`, `V4=1.3395→S7=3.3488`, `W4=0.9561→T7=2.3902`.

### 4.6 Co-Author L1 #6 — `10.1038/s41467-025-59621-5` (*Nature Communications*, 2025, Unretracted)
- **Role**: Bo Zhong is **middle co-author** (Corresponding: Jinfang Zhang\* et al.) | **Workbooks**: 1 `.xlsx` | **`lastModifiedBy`**: `盼盼 代`
- **File / Sheets / Ranges**: `41467_2025_59621_MOESM4_ESM.xlsx` → `Figure 4` vs `Supplementary Fig. 7`; `Figure 6!C45:G51`
- **Verbatim Evidence**: Selective round-integer inflation of PD-1 mAb arm (`P8=270.582 vs T8=170.582 [-100]`, `O9=400.77 vs S9=300.77 [-100]`, `M10=850 vs Q10=650 [-200]`, `N10=620.723 vs R10=660.723 [+40]`, `O10=635.028 vs S10=535.028 [-100]`, `P10=652.5375 vs T10=592.5375 [-60]`, `M11=1292.8075 vs Q11=892.8075 [-400]`, `N11=1025.57 vs R11=952.57 [-73]`, `P11=1058.696 vs T11=1021.696 [-37]`); plus `Figure 6` Vehicle keyboard-mashed descending digits (`C50=987.654`, `D50=543.098`, `G50=990.876`, `F51=1098.654`, `C45=23.876`, `D45=35.987`, `F45=31.098`, `G45=32.109`, `F46=34.321`, `C47=125.987`, `G47=121.098`, `C48=231.765`, `E48=211.987`, `F49=150.987`).

---

## 5. Clean Control Denominator (6 / 12 Overall; 6 / 7 Non-Seed)

| Year | DOI | Journal | Bo Zhong Role | `.xlsx` | Verdict |
|---:|---|---|---|---:|---|
| 2024 | `10.1038/s41467-024-45977-7` | *Nature Communications* | Co-author (Corr: Chaohong Liu\*) | 2 | **CLEAN** |
| 2023 | `10.1038/s41422-023-00890-4` | *Cell Research* | Co-author (Corr: Shu Li\*) | 1 | **CLEAN** |
| 2023 | `10.1038/s41423-023-00991-5` | *Cellular & Molecular Immunology* | Co-corresponding (w/ Dandan Lin\*) | 2 | **CLEAN** |
| 2022 | `10.1038/s41467-022-33671-5` | *Nature Communications* | Co-corresponding (w/ Dandan Lin\*) | 1 | **CLEAN** |
| 2019 | `10.1038/s41467-019-11258-x` | *Nature Communications* | Co-author (Corr: Xiao-Dong Zhang\*) | 1 | **CLEAN** |
| 2019 | `10.1038/s41586-019-0979-8` | *Nature* | Co-author (Corr: Chen Dong\*) | 10 | **CLEAN** |

---

## 6. Deliverables Index
- [career_ledger.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/bo_zhong/excel_career/career_ledger.csv)
- [official_notices.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/bo_zhong/excel_career/official_notices.csv)
- [excel_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/bo_zhong/excel_career/excel_verdicts.json)
- [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/bo_zhong/excel_career/summary.json)
- [report.md](file:///d:/coding/论文审查/reports/ranked_author_full_audits/bo_zhong/excel_career/report.md)
