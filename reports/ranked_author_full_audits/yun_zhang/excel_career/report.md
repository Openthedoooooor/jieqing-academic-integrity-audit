# Rank 74 — Yun Zhang (张运, Qilu Hospital of Shandong University)
## Modality 1: Career Disambiguation + Official Notices + Legal OA Source Data Excel OOXML Forensics

- **ORCID**: `0000-0003-4432-6144`
- **Primary OpenAlex ID**: `A5100356854` (note: OpenAlex merges 787 noisy works across homonyms; NOT trusted raw)
- **Verified Primary Affiliation**: Department of Cardiology & Key Laboratory of Cardiovascular Remodeling and Function Research (and State Key Laboratory for Innovation and Transformation of Luobing Theory), **Qilu Hospital of Shandong University**, Jinan, China.
  - *Affiliation noise note*: Master CSV CAMS/PUMC noise originates from the joint laboratory name *"Key Laboratory of Cardiovascular Remodeling and Function Research of MOE, NHC, CAMS and SDU"*.

---

## 1. Career Disambiguation & Homonym Purge

| Metric | Count |
|---|---:|
| PubMed broad `"Zhang, Yun"[Author]` | 4,888 |
| PubMed targeted Qilu/SDU/CardiovascRemodel/Jinan (full name) | 873 |
| PubMed targeted `Zhang Y` + Qilu/CardiovascRemodel | 2,436 |
| EuropePMC `AUTH:"Yun Zhang"` + Qilu/CardiovascRemodel | 548 |
| Unique candidate PMIDs parsed (`efetch` full XML) | 2,856 |
| **Purged homonyms / non-matching `Y. Zhang`** | **2,260** |
| **Kept deduplicated total (career)** | **596** |
| — Primary works | **575** |
| — Official notice records (PubMed pub_type) | **21** |
| Seeds retained (`s41392-023-01560-y`, `s41467-024-49315-9`, `s41467-024-51030-4`) | **3 / 3** |

### Purged Breakdown (0% FP Guardrail)
- `different_foreName_Y_Zhang`: 1,884
- `homonym_other_shandong_inst`: 168
- `homonym_other_institution`: 113
- `sdu_non_cardio_unrelated`: 39
- `qilu_unrelated_dept_possible_homonym`: 16
- `homonym_cams_pumc`: 11
- `homonym_other_shandong_hospital`: 11
- `homonym_peking_univ`: 9
- `no_Yun_Zhang_author`: 8
- `qilu_internal_homonym_retraction_excluded` (`10.26355/eurrev_201807_15508`, esophageal cancer): 1

### Primary Works Split (n = 575)
- **By Yuguo Chen (`陈玉国`, R6 Qilu Hospital SDU) co-authorship**:
  - Shared with R6 Yuguo Chen: **52**
  - Independent of Yuguo Chen: **523**
- **By author role** (`role_final`, refined by Nature HTML correspondence where available):
  - `middle`: 377
  - `last` (non-Nature / unverified solo vs co-corr): 181
  - `co_corresponding` (verified Nature HTML): 8
  - `corresponding_last` (verified Nature HTML): 1
  - `first`: 8

---

## 2. Full-Career Official Notices (PubMed + Crossref 450/521 DOIs resolved)

| Notice Type | Total | Shared w/ R6 Yuguo Chen | Independent of Yuguo Chen |
|---|---:|---:|---:|
| **Retractions / Withdrawals** | **6** | 0 | **6** |
| **Expressions of Concern** | **0** | 0 | 0 |
| **Corrections / Corrigenda / Errata** | **32** | 2 | 30 |

### Verified Retractions / Withdrawals (all 6 independent of Yuguo Chen)
1. `10.1677/joe-07-0230` (*J Endocrinol* 2008, `middle` 7/8) → retracted `10.1677/joe-07-0230r` (2010-10)
2. `10.1016/j.biopha.2010.10.012` (*Biomed Pharmacother* 2010, `last` 6/6) → withdrawn (2010-11-05)
3. `10.1007/s00109-011-0723-9` (*J Mol Med (Berl)* 2011, `last` 11/11) → retracted `10.1007/s00109-013-1018-0` (2013-05)
4. `10.1161/circresaha.112.272567` (*Circ Res* 2012, `middle` 12/14) → retracted `10.1161/res.0b013e318292b85b` (2013-04-12)
5. `10.1371/journal.pone.0073035` (*PLoS One* 2013, `middle` 9/10) → retracted `10.1371/journal.pone.0353531` (**2026-07-13**)
6. `10.1016/j.bbrc.2016.08.167` (*Biochem Biophys Res Commun* 2016, `middle` 9/11) → WITHDRAWN (`10.1016/j.bbrc.2016.08.167`)

*(Excluded Qilu internal homonym retraction: `10.26355/eurrev_201807_15508`, esophageal cancer radiation oncology, NOT Cardiology Yun Zhang.)*

---

## 3. Legal OA Source Data Excel OOXML Forensics

- **Nature-family (`10.1038/*`) DOIs scanned**: **46** (HTTP 200: **29**)
- **Papers with downloadable MOESM Source Data `.xlsx`/`.zip`**: **6** (**9** workbooks audited via raw OOXML)
- **Verdicts**: **1 `CONFIRMED_L1` (NEW, uncorrected)** | **1 `QUALIFIED_L2` (already corrected 2026-11-04)** | **4 `AUDITED_CLEAN`**

| DOI | Year | Role | Shared w/ R6 Yuguo Chen | WBs | Verdict | Key Finding |
|---|---:|---|---|---:|---|---|
| `10.1038/s41467-023-41567-1` | 2023 | `middle` (15/16, sole corr: Wencheng Zhang) | No | 1 | **`CONFIRMED_L1` (NEW)** | **48/48 exact 6-decimal float matches** between Fig 7B (`L5:S10`: veh/captopril/cap+B1/cap+B2) and Fig 7G (`BJ5:BQ10`: veh/Ang II/veh+cap/Ang II+cap); cross-sheet `supFig5!M33:Q39` (`Ang II+CTR`) === `supFig6!U4:Z10` (`lisinopril`/`ARB`); within-sheet `Fig 6` (`T5:W11` vs `Z5:AB11`), `supFig5` (`L` vs `O`), `supFig6` (`W` vs `AI`), and cross-sheet `Fig 4!CG4:CG10` vs `Fig 5!R5:R11`. **0** prior corrections/retractions. |
| `10.1038/s41467-019-10348-0` | 2019 | `middle` (13/16) | No | 2 | **`QUALIFIED_L2`** | Already officially corrected **2026-11-04** (`10.1038/s41467-026-79109-0`) for Source Data Fig. 3g & Sup. Fig. 2d copy-paste. Automated time-axis serial repeats in Fig. 3 (`0.3125 = 07:30`) are benign. |
| `10.1038/s41467-024-51030-4` | 2024 | `co_corresponding` (11/14, 4 corr) | **Yes** | 3 | `AUDITED_CLEAN` | SEED. 0 `<f>`, 0 comments, 0 dup blocks. |
| `10.1038/s41467-024-49315-9` | 2024 | `co_corresponding` (10/12, 3 corr) | **Yes** | 1 | `AUDITED_CLEAN` | SEED. 0 `<f>`, 0 comments, 0 dup blocks. |
| `10.1038/s41467-025-57404-6` | 2025 | `middle` (15/18) | No | 1 | `AUDITED_CLEAN` | 37 `<f>` formulas inspected individually — all benign row-wise `AVERAGE()`. 0 comments, 0 dup blocks. |
| `10.1038/s41467-023-36409-z` | 2023 | `middle` (12/13) | No | 1 | `AUDITED_CLEAN` | 0 `<f>`, 0 comments, 0 dup blocks. Prior Author Correction (`10.1038/s41467-023-38092-6`) is grant-number omission only. |

### Split Summary (Source Data Excel Audit, n = 6 papers)
- **Shared with R6 Yuguo Chen** (`co_corresponding`): `0/2` L1, `0/2` L2, `2/2` CLEAN
- **Independent of Yuguo Chen** (`middle`): `1/4` **NEW `CONFIRMED_L1`**, `1/4` `QUALIFIED_L2` (already corrected), `2/4` CLEAN
- **Seed note**: `10.1038/s41392-023-01560-y` (STTT 2023, `co_corresponding` 3, independent of Yuguo Chen) had 0 downloadable `.xlsx`/`.xls`/`.zip` Source Data links on Nature HTML; has prior Fig. 2b image correction `10.1038/s41392-023-01599-x` (2023-09-04).
