# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Ling Zheng (郑凌)

**ORCID**: `0000-0002-6545-4180` *(verified split ORCID on 8 WHU College of Life Sciences papers: `0000-0002-7918-6682`, OpenAlex `A5101745103`)* | **OpenAlex**: `A5100626162`  
**Affiliation**: College of Life Sciences / Hubei Key Laboratory of Cell Homeostasis / TaiKang Center for Life and Medical Sciences, Wuhan University (武汉大学生命科学学院)  
**Deliverables**: [career_ledger.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ling_zheng/excel_career/career_ledger.csv) | [official_notices.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ling_zheng/excel_career/official_notices.csv) | [excel_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ling_zheng/excel_career/excel_verdicts.json) | [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ling_zheng/excel_career/summary.json)

---

## 1. Strict Zero-Homonym Disambiguation & Fair Attribution

- **Raw candidates** (OpenAlex `A5100626162` + split `A5101745103` + PubMed ORCID/WHU queries; homonym `A5051311447` SJTU/DUT excluded upfront): **`304`**
- **Homonyms / non-papers purged**: **`190`** (massive OpenAlex author pollution including Monash/Alfred Hospital lung transplant, HKU/Queen Mary Hospital, Anhui Medical University, Case Western non-collab, Lanzhou, Fujian, Tsukuba, Rutgers, Ruhrlandklinik, Westmead/Sydney, and WHU clinical/non-Life-Sciences homonyms).
  - *Methodological safeguard*: OpenAlex's *inferred* ORCID stamps on `A5100626162` were **never** trusted alone; identity relied strictly on authoritative PubMed XML ORCIDs, Wuhan University College of Life Sciences / Cell Homeostasis / TaiKang Center affiliations, `lzheng@whu.edu.cn`, and verified Kun Huang (HUST) collaborations.
- **True disambiguated career corpus**: **`114` papers** (`2007–2026`, `4/4` seed L1s present).
  - Author role breakdown: First author **`4`**, Last author **`38`**, Corresponding author **`65`**.
  - **Kun Huang (HUST) co-authorship stratification**:
    - **With Kun Huang**: **`90 / 114` (`78.9%`)**
    - **Independent (without Kun Huang)**: **`24 / 114` (`21.1%`)**
- **Attribution note**: **All `4 / 4` seed confirmed L1 papers** are co-authored WITH **Kun Huang** (live PubMed/OpenAlex metadata confirmed Kun Huang is also on `10.1038/s41467-023-39713-w`). `0` new unretracted L1 Excel papers were found across the `4` non-seed OA Excel controls (`2` with Kun Huang, `2` independent).

---

## 2. Official Notice Census (`114 / 114` Crossref + PubMed)

| Status | Count | Details | Co-authored w/ Kun Huang |
|---|---:|---|---|
| **Retraction** | **0** | None detected | — |
| **Removal** | **0** | None detected | — |
| **Expression of Concern** | **0** | None detected | — |
| **Author Correction / Erratum** | **2 papers** (`4` records) | (1) *Diabetes* 2007 `10.2337/db06-0789` — PubMed `ErratumIn`<br>(2) *Nat Commun* 2018 `10.1038/s41467-017-02413-3` → Author Correction `10.1038/s41467-018-03177-0` | (1) Yes<br>(2) No |

---

## 3. Legal OA Source Data Excel OOXML Audit (`6` papers, `23` `.xlsx` + `1` `.xls`)

### A. Seed L1 Status & Verbatim Raw-XML Re-Verification

| DOI | Journal (Year) | Ling Zheng Role | Kun Huang | Workbook (`wb_f`) | Raw `xl/worksheets/*.xml` Verification / Modality |
|---|---|---|---|---|---|
| `10.1038/s41467-023-39713-w` | *Nat Commun* (2023) | 15/15, Last, Corr | Yes | `41467_2023_39713_MOESM4_ESM.xlsx` (`338` / data `0`) | **RE-VERIFIED VERBATIM**:<br>1. `Fig.5` (`sheet5.xml`, `sheet_f=17`): Different genes **`C/EBPa`** (`B19:G19`) == **`Cidec`** (`B27:G27`, Fig. 5d) — 6/6 identical floats (`1.065477, 0.966271, 0.972992, 1.074749, 0.967947, 0.868742`) and identical formula `P=0.67588231849521474`.<br>2. `Fig.8` (`sheet8.xml`, `Fig 8g` WT vs H1.2AKO) vs `Fig. S14` (`sheet23.xml`, `Fig.S14i` WT+Il10rα vs H1.2AKO+Il10rα): **90/90 cells** (`B44:K52` vs `B88:K96`) match, including **truncation asymmetry**: `Fig.8!G47=0.9347297` vs `Fig. S14!G91=0.93472999999999995`.<br>*(Context/possible shared baseline: `Fig 7j WT == Fig 9l WT`, `36/36`; `Fig 7g == Fig.S13e`, `18/18`.)* |
| `10.1038/s41467-023-40036-z` | *Nat Commun* (2023) | 18/18, Last, Corr | Yes | `41467_2023_40036_MOESM4_ESM.xlsx` (`37` / `sheet5.xml` `0`) | **RE-VERIFIED VERBATIM**:<br>`Figure5` (`sheet5.xml`), **`Fig. 5f`**: 6/6 consecutive 16-digit float values bit-for-bit identical between opposite genotypes **`Cas9+Cis`** (`I446:I451`) and **`KIM1 KO+Cis`** (`L446:L451`): `1.00551178787879, 1.0098258008658001, 1.00110805194805, 1.0152987099567099, 1.0408347359307399, 1.0738519220779199`. Adjacent `R452` shifts by exact `+0.011053` (`1.1011253246753301` → `1.1121783246753301`). |
| `10.1002/advs.202416401` | *Adv Sci* (2025) | 22/22, Last, Corr | Yes | Wiley (`s3_ADVS-12-2416401-s001.xlsx`) | Prior confirmed in `cluster_C69_report.md` (`range_f=0`); not mirrored on PMC OA and not re-fetched here due to publisher gate. |
| `10.1038/s41419-026-08944-2` | *Cell Death Dis* (2026) | 15/15, Last, Corr | Yes | No OA Excel (`0` files) | **Non-Excel seed L1**: Primer/shRNA BLAST (`ADV15_REPORT.md`) — claimed mouse `Il12` primer pair amplifies mouse `Cxcl12` (`NM_001012477.2`, `0/0 mm`, `96 bp`). |

### B. Non-Seed Legal OA Excel Controls (`4 / 4` CLEAN, `0` new L1s)

1. `10.1038/s41467-022-31476-0` (*Nat Commun* 2022, `1` `.xlsx`, `34` sheets, `wb_f=31`, Kun=True, `16/16` Last+Corr) — **CLEAN**: repeated vectors are benign (same cohort `Ser (mmol/L)` in Fig 5 vs Fig S6; same `UtxPax2 KO+HFD` / `UtxAdi KO+HFD` series inside Fig S2; 3× horizontal replicate summaries in Fig S1i).
2. `10.1038/s41467-024-53086-8` (*Nat Commun* 2024, `1` `.xlsx`, `64` sheets, `wb_f=4970`, Kun=True, `17/19`) — **CLEAN**: `Fig. S7e` vs `Fig. S8d` share identical `E46K` condition; `Fig. 3f` duplicate column is Raman Shift wavenumber x-axis.
3. `10.1038/s42255-022-00631-8` (*Nat Metab* 2022, `19` `.xlsx`, `wb_f=0`, Kun=False, `13/23` middle author) — **CLEAN**: `ED Fig. 1d` (`MOESM18`) subsets 4 of 6 `Ern1fl/fl` and `Ern1AKO` mice within the same sheet for plotting.
4. `10.1038/srep45103` (*Sci Rep* 2017, `1` legacy `.xls`, `5` sheets, Kun=False, `9/9` Last) — **CLEAN**: all `179` cross-sheet duplicate float rows share identical UniProt protein IDs across `Supplemental Tables 1–3` (`0` duplicate float rows with differing protein IDs).

---

*Prepared under calibrated forensic standards: raw OOXML anomalies document reproducible quantitative discrepancies requiring primary lab-notebook/instrument-file review and author response; zero PII, zero server credentials, zero PDFs.*
