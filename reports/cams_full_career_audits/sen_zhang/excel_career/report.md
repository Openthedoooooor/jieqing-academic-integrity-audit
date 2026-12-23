# Full-Career Bibliography, Official Notices Census & OA Source Data Excel Audit: Sen Zhang (CAMS IMM)

- **Agent ID**: `CAMS-SZ-1`
- **Target Investigator**: Sen Zhang (张森), Institute of Materia Medica, Chinese Academy of Medical Sciences & Peking Union Medical College (Beijing, China)
- **Verified Identifiers**: ORCID `0000-0003-1409-5795` | OpenAlex `A5100378899`
- **Deliverables**: `career_ledger.csv`, `official_notices.csv`, `excel_verdicts.json`, `summary.json`, `report.md`
- **Privacy & Policy**: Legal OA sources only; zero personal contact details, emails, or infrastructure hostnames included.

---

## 1. Full-Career Disambiguation & Homonym Purge

Candidate records were harvested across **PubMed** (`esearch`/`efetch` XML), **OpenAlex** (all 230 paginated works under `A5100378899` / ORCID `0000-0003-1409-5795`), and **EuropePMC** (`592` core records), deduplicated by DOI/PMID/PMCID, and disambiguated strictly via:
- Exact ORCID match (`0000-0003-1409-5795`)
- Exact given name `Sen` + CAMS Institute of Materia Medica affiliation (explicitly excluding CACMS `Institute of Chinese Materia Medica` and all other Beijing/China/overseas institutions)
- Verified IMM co-author cluster overlap (`Guanhua Du`, `Wan Li`, `Hong Yang`, `Xiaoguang Chen`, `Jinhua Wang`, `Yihui Yang`, `Yizhi Zhang`, etc.)

| Metric | Count |
|---|---:|
| Total unique candidate records screened | **787** |
| **Homonyms purged** (`HOMONYM_PURGED`) | **689** |
| — Non-`Sen` `Zhang S.` given names | 483 |
| — `Sen Zhang`, non-IMM affiliation | 121 |
| — OpenAlex-only non-IMM / homonyms | 48 |
| — `Sen Zhang`, no IMM link | 20 |
| — Initial-only `S. Zhang`, insufficient co-author link | 15 |
| — Conflicting ORCID (`0000-0003-3849-6817`) | 2 |
| **True career corpus (`TRUE_CAMS_IMM`)** | **98** (2009–2026) |
| — Unique research/review articles | **93** (11 first, 15 last, 67 middle) |
| — Paired official correction notice records | **5** |
| — Corresponding-author entries (incl. last/corr) | **29** |
| — Records with PMCID / OA status | **50 PMCID / 61 OA** |

---

## 2. Official Retractions, EOCs & Corrections Census

100% of the 98 true career records were audited against **PubMed `CommentsCorrectionsList` / `PublicationTypeList`** (`90/90` PubMed records), **Crossref API** (`96/96` DOIs, **100% HTTP 200**), and **OpenAlex `is_retracted`**:

- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Published Corrections / Corrigenda**: **5** (`5/93 = 5.38%` of unique articles; the 5 paired notice records account for `98 - 93 = 5`):
  1. `10.1038/s41401-020-00568-2` (*Acta Pharmacol Sin* 2021, PMID `33303991`) → Author Correction `10.1038/s41401-020-00607-y` (PMID `33514856`)
  2. `10.1038/s41401-021-00752-y` (*Acta Pharmacol Sin* 2022, PMID `34433903`) → Author Correction `10.1038/s41401-022-00971-x` (PMID `35970923`)
  3. `10.1016/j.phrs.2022.106376` (*Pharmacol Res* 2022, PMID `35914680`) → Corrigendum `10.1016/j.phrs.2024.107248` (PMID `38876906`)
  4. `10.3389/fphar.2023.1108518` (*Front Pharmacol* 2023, PMID `36778026`) → Corrigendum `10.3389/fphar.2023.1155574` (PMID `36865916`)
  5. `10.1186/s12935-023-03191-3` (*Cancer Cell Int* 2024, PMID `38341584`) → Correction `10.1186/s12935-024-03473-4` (PMID `39153985`)
- Note: **`10.1038/s42003-023-05581-9`** (*Commun Biol* 2023, PMID `37993541`) has **0 retractions, 0 EOCs, and 0 corrections**.

---

## 3. Complete Career OA Source Data Excel Audit

62 OA/PMCID/publisher-candidate papers were legally scanned for `.xlsx`/`.xls`/`.zip` Source Data supplements via publisher OA pages and EuropePMC/PMC XML:
- **Downloaded & audited**: **3 papers (4 Excel workbooks)**
- **URL seen but blocked/timed out (not bypassed)**: **2 papers** (`UNVERIFIABLE_NO_RAW_ARTIFACT`)
  - `PMC9914184` (`10.3389/fphar.2023.1108518`, `Table1.xlsx`): PMC HTML interstitial + EuropePMC `supplementaryFiles` timeout.
  - `PMC10138966` (`10.3390/ijms24087150`, `ijms-24-07150-s001.zip`): MDPI HTML challenge page (not bypassed). Prior `C163` audit noted 2 ICLAC L2 misidentified cell lines (`SGC-7901`, `MGC-803`) in full text.
- **Excel L1 Rate among auditable papers**: **1 / 3 (33.3%)**

### Summary of Per-Paper Verdicts

| Paper | Journal (Year) | Workbook(s) | Total `<f>` | Verdict |
|---|---|---|---:|---|
| `10.1038/s42003-023-05581-9` (`PMC10665342`, last/corr) | *Commun Biol* (2023) | `MOESM4_ESM.xlsx` (14 sheets), `MOESM5_ESM.xlsx` (1 sheet) | **6** (`MOESM4`), 0 (`MOESM5`) | **`CONFIRMED_PRIORITY_L1`** (3 distinct defects in `MOESM4`!) |
| `10.1038/s41401-021-00752-y` (`PMC8724275`, middle) | *Acta Pharmacol Sin* (2022) | `MOESM5_ESM.xlsx` (10×5 inhibition summary) | 0 | `CLEAN_EXCEL` (note: paper has separate Correction) |
| `10.1186/s12935-021-02068-7` (`PMC8276423`, middle) | *Cancer Cell Int* (2021) | `MOESM4_ESM.xlsx` (3-sheet GO gene list) | 0 | `CLEAN_EXCEL` (`lastModifiedBy='Zhang Sen'`, no numeric replicates) |

---

## 4. Detailed Findings in `10.1038/s42003-023-05581-9` (`MOESM4_ESM.xlsx`)

`docProps/core.xml`: `creator='治玲 小'`, **`lastModifiedBy='Sen Zhang'`**, `created='2023-10-08T07:51:44Z'`, `modified='2023-10-20T13:52:00Z'`.

1. **`SZ-E1` — `C145` Re-verified & STRENGTHENED (Live Shared Fabrication Formulas, 6/6)**
   - **Location**: `figure1!AA15:AA20` (`MN+vehicle`) vs `AB15:AB20` (`MN+MMF`), **Fig. 1b `IL-18`**.
   - **Finding**: `C145` reported 2 live formulas (`AB15`, `AB16`) and treated `AB17:AB20` as pasted values. Raw OOXML XML proves **all 6/6 cells are live formulas** (`workbook_total_formulas = 6`: `2` explicit + `4` drag-filled shared formula slaves `si="0"`):
     - `AB15`: `<f>AA15*0.571617</f>` (`2.1627137678167836`)
     - `AB16`: `<f t="shared" ref="AB16:AB20" si="0">AA16*0.571617</f>` (`1.9077476599870575`)
     - `AB17:AB20`: `<f t="shared" si="0" />` (exact ratio `0.571617000`, `CV = 1.94e-16`)
   - **Zero** other formulas exist anywhere in the 14-sheet workbook. All 13 FP traps ruled out.

2. **`SZ-E2` — NEW DISCOVERY (Exact `×1.250000` Synthetic Scaling, 10/10)**
   - **Location**: `figure2!FC3:FC12` (`MN+vehicle`) vs `FE3:FE12` (`MN+HP(30mg/kg)`), **Fig. 2h `Acetic acid` ("Acefic acid")**.
   - **Finding**: **All 10/10 biological replicates** of the high-dose test drug group `MN+HP(30mg/kg)` are literally `MN+vehicle × 1.250000` rounded to 6 decimal places (pasted values, 0 formulas in `figure2`). Mean ratio = **`1.250000110`**, `CV = 3.16e-07`.
   - Adjacent `Sham` (`FB`) and `MN+MMF(20mg/kg)` (`FD`) columns are completely independent, ruling out normalization/unit conversion/shared-control explanations.

3. **`SZ-E3` — NEW DISCOVERY (Exact Cross-Group Duplicate Block, 6/6)**
   - **Location**: `Supplementary figureS10!AM3:AM8` (`MN+Vehicle`) == `AO3:AO8` (`MN+HP30mg/kg`), **`5-Hydroxyindoleacetaldehyde`**.
   - **Finding**: **All 6/6 multi-decimal biological replicates** are bit-identical between untreated disease model and high-dose drug group: `[222.383, 147.2, 208.149, 183.04, 155.419, 126.68]`, while `MN+MMF20mg/kg` (`AN3:AN8`) and `Sham` (`AL3:AL8`) are distinct.
   - *Fair-attribution note*: Standalone, an identical column copy could theoretically reflect accidental compilation; occurring in the same `MOESM4_ESM.xlsx` workbook alongside `SZ-E1` and `SZ-E2`, it reinforces systemic Source Data integrity failure.

4. **`SZ-E4` — Secondary Supporting Signal Only**
   - Strictly 2-decimal measurements across `MOESM4_ESM.xlsx` show `129/1167` (**11.05%** vs 8.00% uniform null; binomial `p = 1.486e-4`) ending in ascending adjacent pairs `{.12, .23, .34, .45, .56, .67, .78, .89}`. Reported strictly as secondary context, not standalone L1 evidence.
