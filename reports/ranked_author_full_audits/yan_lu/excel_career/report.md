# Modality 1 Audit Report: Rank 66 — Yan Lü (`陆炎`)

**ORCID:** `0000-0003-3468-2241`  
**OpenAlex:** `A5002413682` (severely polluted mega-homonym cluster, 155 works across 12+ institutions), `A5126971140` (1 work)  
**Verified Chinese Name:** **陆炎** (Researcher / PI; **not** 吕艳, **not** 陆琰, **not** 陆燕)  
**Current Affiliation:** Institute of Metabolism and Regenerative Medicine / Shanghai Diabetes Institute, Shanghai Sixth People's Hospital Affiliated to Shanghai Jiao Tong University School of Medicine, Shanghai, China  
**Prior Affiliation:** Department of Endocrinology and Metabolism, Zhongshan Hospital, Fudan University, Shanghai, China (and historical email `[REDACTED_EMAIL]`)  
**Seed DOIs Verified:** `10.1038/s41590-025-02100-2`, `10.1038/s41590-026-02454-1`, `10.1038/s42255-022-00627-4`

---

## 1. Career Disambiguation & Homonym Purge Summary

Because **Yan Lu / Yan Lü** is an extremely common Chinese name and OpenAlex `A5002413682` mixes **12+ unrelated institutions** (including a prolific Fudan University population-genetics homonym collaborating with Li Jin on *Mol Biol Evol* and *Nature*, plus orthopedics, dermatology, neurology, and Xiamen Zhongshan Hospital surgery), we anchored exclusively on **ORCID `0000-0003-3468-2241` + Crossref + EuropePMC + PubMed E-utilities** (OpenAlex API returned HTTP 429 during pagination).

| Metric | Count |
|---|---:|
| Crossref ORCID-tagged works | 18 |
| EuropePMC ORCID-tagged works | 14 |
| EuropePMC affiliation-based `"Yan Lu"` works | 146 |
| PubMed ORCID PMIDs | 14 |
| PubMed affiliation + metabolism topic PMIDs (`Lu Y` / `Yan Lu`) | 357 |
| PubMed non-`Yan Lu` records immediately excluded (e.g., Ying/Yong/Yu Lu) | **239** |
| Merged candidate pool (`Yan Lu` / ambiguous initial) | 150 |
| Purged homonyms / unrelated / unverified (incl. population genetics, Xiamen Zhongshan, homonym erratum `s12915-023-01657-4`) | **62** |
| **Clean kept career records** (2016–2026) | **88** (**87 primary articles + 1 linked erratum notice**) |
| ORCID-verified primary articles | 18 |
| Role breakdown (primary articles, *n* = 87) | `last`: **23**, `co_senior_near_last`: **15**, `first`: **1**, `middle`: **48** |

*Note on collaborators & pre-2016 records:* Co-senior collaborators verified on seed/recent papers include **Cheng-Chao Ruan** (`10.1038/s41590-026-02454-1`), **Duojiao Wu** (`10.1038/s41590-025-02100-2`), and **Cheng Hu** (`10.1038/s42255-022-00627-4`, `10.1038/s41467-022-34998-9`). Note that 227 PubMed `Lu Y/Yan` hits matched Ruijin Hospital + metabolism keywords; those without ORCID or explicit full-name disambiguation were not merged into the clean denominator to maintain 0% homonym contamination.

---

## 2. Full-Career Official Notices Audit (Crossref + PubMed)

- **Crossref DOIs checked:** 86  
- **Retractions:** **0**  
- **Expressions of Concern:** **0**  
- **Verified Author Corrections / Errata:** **3** (plus **1** homonym erratum purged: `10.1186/s12915-023-01657-4`, population genetics)

| Paper DOI | Paper PMID | Year | Journal | Notice DOI | Notice PMID | Notice Type |
|---|---:|---:|---|---|---:|---|
| `10.2337/db18-0184` | 30181160 | 2018 | *Diabetes* | `10.2337/db19-er01b` | 30401721 | Erratum / Correction (2019-01) |
| `10.1016/j.apsb.2021.07.006` | 34900533 | 2021 | *Acta Pharmaceutica Sinica B* | `10.1016/j.apsb.2022.12.015` | 36873171 | Published Erratum (2023-02) |
| `10.1016/j.cmet.2024.07.014` | 39146936 | 2024 | *Cell Metabolism* | `10.1016/j.cmet.2026.07.013` | 42492517 | Erratum (2026-09) |

---

## 3. Legal OA Source Data Excel OOXML Forensics

- **ESM files discovered & downloaded:** **80 / 80** (Nature / Springer / BMC public Source Data & ESM links)  
- **Excel workbooks inspected (after ZIP expansion):** **79** across **8 unique DOIs** (0 parse errors)  
- **Total `<f>` formula cells:** **20** (9 cells `=B2/104*100` in `s41590-026-02454-1` `MOESM10_ESM.xlsx`; 11 cells `=-LOG10(C2)` in `s41590-025-02100-2` `MOESM6_ESM.xlsx` — **100% benign**)  
- **Suspicious RNG / offset formulas:** **0**  
- **Hidden sheets:** **0**  
- **Comments / threadedComments:** **0**

### Verified Finding #1 (`VERIFIED_ERROR_COAUTHOR_MIDDLE`)
- **Paper:** `10.1038/s41467-022-34998-9` (*Nature Communications* 2022, *GPSM1*)
- **Role / Fair Attribution:** Yan Lü is **middle author [17/21]**; corresponding author is **Cheng Hu**.
- **File / Sheet / Ranges:** `Source data file.xlsx` (inside `41467_2022_34998_MOESM5_ESM.zip`), sheet **`figure s5`** (`fig s5b`, `lean mass (g)`): **`K24:K35` (`GPSM1f/f`)** vs **`L24:L35` (`GPSM1f/f;lyz2-cre`)**.
- **Evidence:** All 9 individual mouse lean-mass values (`21.49167, 19.00967, 18.79500, 19.63433, 19.21467, 21.48667, 20.80967, 21.34700, 19.60900`), plus the **Mean** (`20.1552977777778`), **SEM** (`0.37313056724593302`), and **n** (`9`), are **bit-for-bit identical** across the control and knockout columns (12 consecutive cells).
- **Live Errata Check:** **None** on Crossref, PubMed, or the Nature article page.
- **Assessment:** High-confidence Source Data copy-paste/export error. Consistent with an inadvertent spreadsheet mistake, **not** proof of intentional fabrication.

### Held Item #2 (`NEEDS_CAPTION_CHECK_HEADER_MISMATCH_COAUTHOR_MIDDLE`)
- **Paper:** `10.1038/s41467-026-69724-2` (*Nature Communications* 2026, *RORγ*)
- **Role / Fair Attribution:** Yan Lü is **middle author [7/11]**.
- **File / Sheets / Ranges:** `41467_2026_69724_MOESM7_ESM.xlsx`, sheets **`FS8B`** vs **`FS9B`**:
  - `FS8B G3:G8` (`RTKO+Rorγ` BUN) == `FS9B E3:E8` (`WT+Ctrl` BUN) (*n* = 6)
  - `FS8B G12:G17` (`RTKO+Rorγ` Renal cholesterol) == `FS9B E12:E17` (`WT+Ctrl` Renal cholesterol) (*n* = 6)
  - `FS8B C12:C17` (`RTKO+Rorγ` UACR) == `FS9B A12:A17` (`WT+Ctrl` UACR) (*n* = 6)
- **0% FP Assessment:** Because `KW/BW` in `FS9B` is normalized around 100 (`WT+Ctrl`), this pattern could reflect either a reused reference cohort or copied column headers in `FS9B`. Full-text XML timed out from R2, so this item is held as **unconfirmed pending caption verification**, not counted as a confirmed error.

### Confirmed Benign Workbooks
- `10.1038/s41590-025-02100-2` (*Nature Immunology* 2025, `MOESM9_ESM.xlsx`): All 8 duplicate sequences between sheets `7g` and `7h` are the identical human cohort cross-stratified by age (`<60` vs `>=60`) vs disease severity (`None-severe` vs `Severe`).
- `10.1038/s41467-022-34998-9` (`figure 10 W4:W95` vs `Z4:Z95`, `figure s12 C5:C10` vs `figure 9 D4:D9`): Same patient cohort correlated across clinical traits / shared LPS positive control.
- `10.1038/s41467-026-69724-2` (`FS11A` vs `F1E`, `FS1F`, `FS1H`): Same human cohort expression vectors correlated against multiple traits (`Age`, `p21`, `p53`).
- All **21** Source Data workbooks for seed `10.1038/s42255-022-00627-4` (*Nature Metabolism* 2022, `last` author), **20** workbooks for seed `10.1038/s41590-026-02454-1` (*Nature Immunology* 2026, co-senior), **7** workbooks for `10.1038/s41467-018-07185-y`, **7** for `10.1038/s41467-021-26642-9`, and **4** for `10.1186/s42826-026-00272-y`: **CLEAN**.

---

## 4. Bottom-Line Conclusion

- **Zero** retractions, **zero** expressions of concern, and **zero** verified Source Data errors on Yan Lü's **senior/corresponding-author** OA Excel workbooks (`s42255-022-00627-4`, `s41590-026-02454-1`, `s41590-025-02100-2`).
- **3** verified career Author Corrections / Errata (*Diabetes* 2018, *Acta Pharm Sin B* 2021, *Cell Metab* 2024).
- **1** verified Source Data copy-paste error (`GPSM1` lean mass control duplicated into knockout column, *Nat Commun* 2022 `10.1038/s41467-022-34998-9`, **middle author 17/21**, corresponding author Cheng Hu, no erratum).
- **1** unconfirmed `FS8B`/`FS9B` header/reuse discrepancy (`RORγ`, *Nat Commun* 2026 `10.1038/s41467-026-69724-2`, **middle author 7/11**), held pending full caption check.
