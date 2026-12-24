# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Haiming Wei (魏海明)

- **Subject**: Haiming Wei (魏海明), Division of Life Sciences and Medicine, University of Science and Technology of China (USTC) / First Affiliated Hospital of USTC
- **Identifiers**: ORCID `0000-0002-1675-6502`; OpenAlex `A5012198733`, `A5124152151`
- **Scope**: Full-career disambiguation + official notice census (PubMed + Crossref) + legal OA Source Data Excel raw OOXML forensics (`xl/worksheets/*.xml` + legacy `.xls` via `xlrd`)
- **Seed Count (from ranking CSV)**: **5** confirmed L1 (Source Data Excel) + **1** qualified (note: only the 5 confirmed L1 DOIs are enumerated in the ranking CSV)

---

## 1. Full-Career Disambiguation (Zero-Homonym Protocol)

| Metric | Count | Notes |
|---|---|---|
| Raw unified candidates | **361** | ORCID (`274` DOIs) + OpenAlex (`A5012198733`, `A5124152151` + USTC split IDs) + PubMed (`333` XML records) |
| Homonyms / non-matches purged | **32** | Non-USTC/non-collab homonyms, Guangxi People's Hospital pathology `Hai-Ming Wei`, non-bio USTC, ambiguous `Wei H` |
| **True career corpus (total records)** | **329** | **1994–2026** |
| Primary / review articles | **322** | Excludes 7 standalone published notice/erratum records |
| Standalone notice records | **7** | Published errata/corrections |

**Author Role Breakdown (Primary/Review, `n = 322`):**
- `middle`: **185**
- `last_and_corr`: **85**
- `co_corr_nonlast`: **26**
- `last_only`: **10**
- `first`: **9**
- `unknown`: **7**

> **Critical Homonym Contamination Caught & Purged from OpenAlex `A5012198733`:**
> OpenAlex erroneously merged **Johns Hopkins University `H. Wei`**'s *Oncogene* 2023 **Retraction Note** (`10.1038/s41388-023-02720-8`) and 2021 Correction (`10.1038/s41388-020-01618-z`) into `A5012198733`. Both were explicitly verified as Baltimore/Johns Hopkins and **purged** — preventing a false retraction attribution. Also purged: Guangxi People's Hospital pathology `Hai-Ming Wei` (`10.1097/md.0000000000009799`, `10.1371/journal.pone.0178692`, `10.1016/j.ultrasmedbio.2019.05.013`), Yangtze University `H Wei` (`eurrev_202004_20816`, `eurrev_201810_16036`), and Weifang TCM `H Wei` (`eurrev_201807_15355`).

---

## 2. Official Notice Census (PubMed + Crossref, 100% Career Coverage)

- **Retractions**: **0 / 322**
- **Expressions of Concern (EOC)**: **0 / 322**
- **Corrected / Erratum Primary Papers**: **9 / 322** (33 raw PubMed/Crossref linkage rows):
  1. `10.1002/hep.21872` (*Hepatology*, 2007) — `ErratumIn`
  2. `10.1002/hep.23983` (*Hepatology*, 2011) — `ErratumIn`
  3. `10.1084/jem.20140625` (*J Exp Med*, 2014) → `10.1084/jem.2014062511242014c`
  4. `10.1038/ncomms13839` (*Nat Commun*, 2017) → `10.1038/ncomms15265`
  5. `10.1038/s41467-018-07405-5` (*Nat Commun*, 2018) → `10.1038/s41467-018-07854-y`
  6. `10.1158/0008-5472.can-18-1049` (*Cancer Res*, 2018) → `10.1158/0008-5472.can-19-0630`
  7. `10.1038/s41413-022-00232-x` (*Bone Res*, 2022) → `10.1038/s41413-022-00238-5`
  8. `10.1182/blood.2022015474` (*Blood*, 2022) → `10.1182/blood.2023020134`
  9. `10.1038/s41416-025-03065-7` (*Br J Cancer*, 2025) → `10.1038/s41416-025-03220-0`

*(See [official_notices.csv](official_notices.csv) for all 33 raw linkage entries.)*

---

## 3. Legal OA Source Data Excel Forensics (10 Papers Downloaded, 36 Workbooks Parsed)

### A. Re-Verification of All 5 Seed L1 DOIs (Exact Raw OOXML / `.xls` + Fair Attribution)

| DOI | Year | Journal | Pos / N | Role (Co-Corresponding) | WBs | `<f>` | Raw OOXML Verdict | Key Verbatim Evidence |
|---|---|---|---|---|---:|---:|---|---|
| `10.1038/s41467-021-24412-1` | 2021 | *Nat Commun* | 14/14 | **LAST + CO-CORR** (`Zimin Sun; Zhigang Tian; Haiming Wei`) | 1 | 0 | **CONFIRMED_L1_RAW_OOXML** | `MOESM4` sheet `Figure 2g`: **multiple 1-day-shifted exact 15-day clones** across **PES and Non-PES groups** — `B366:B380` (PES Day 1–15) == `N367:N381` (Non-PES Day 2–16) `[1.3, 1.17, 0.82, 0.27, 0.09, 0, 0, 0, 0, 0, 0.1, 0.25, 0.47, 0.75, 1.11]`; `C366:C380` == `G367:G381` `[0.28, 0.31, 0.15, 0.1, 0, 0, 0, 0.02, 0, 0, 0.02, 0.04, 0.06, 0.12, 0.28]`; `F366:F380` == `H367:H381` `[0.63, 0.57, 0.34, 0.1, 0, 0, 0, 0, 0, 0, 0.07, 0.22, 0.53, 0.93, 1.87]`. Same 1-day shifts in `Figure 2f` (`C:G`, `F:H`, `B:N`, `L:O`). |
| `10.1038/s41467-026-69620-9` | 2026 | *Nat Commun* | 6/7 | **CO-CORR (non-last)** (`H. Wei; Binqing Fu`) | 1 | 2,889* | **CONFIRMED_L1_RAW_OOXML** | `MOESM4` sheet `Fig7e`: **internal duplication of 9 consecutive fetal lengths within the same `DMEM` column** — `A3:A11 == A12:A20 = [8.35, 8.53, 8.76, 8.18, 8.27, 7.76, 8.26, 8.3, 8.87]` (mm). Also `Fig7e!F17:F25 == Fig S9g!E20:E28` (`MHV` fetal weights g: `[0.0526, 0.0455, 0.0567, 0.0591, 0.0563, 0.0485, 0.0464, 0.0549, 0.0597]`). *All 2,889 formulas are benign `=VLOOKUP()` links (`Fig1b`: 216, `Fig S5e`: 288, `Fig S10g`: 2,385).* |
| `10.1038/s41590-025-02178-8` | 2025 | *Nat Immunol* | 9/10 | **CO-CORR (non-last)** (`Dongyao Wang; Chen Ding; Haiming Wei; Yi Wang`) | 2 | 0 | **CONFIRMED_L1_RAW_OOXML** | `MOESM5` (`.xls` via `xlrd`): **`Fig.1q` (`R278:R291`) vs `Fig.2j` (`R159:R172`)** plot the **same 7 `Annexin V+ K562 (%)` values** (`6.62, 7.45, 8.07, 9.96, 13.45, 16.17, 17.85`) against **incompatible `Green/Red` X-coordinates** — rows `+1..+4` match on both X & Y, but rows `+5..+7` keep identical X (`0.953216, 0.955951, 0.974644`) while Y diverges (`[13.45, 16.17, 17.85]` vs `[11.28, 12.12, 13.45]`), shifting `13.45/16.17/17.85` to X=`[0.974644, 1.061774, 1.090935]` in `Fig.2j`. |
| `10.1016/j.xcrm.2024.101476` | 2024 | *Cell Rep Med* | 12/12 | **LAST + CO-CORR** (`Weidong Zhao; Binqing Fu; Haiming Wei`) | 0 | — | **NOT_HARVESTED_IN_R2_AUTO_RUN** | `PMC10983113` returned automated-access challenge HTML; Europe PMC supplementary stream timed out. Not bypassed. |
| `10.3389/fimmu.2025.1565797` | 2025 | *Front Immunol* | 11/11 | **LAST + CO-CORR** (`Haiming Wei`) | 0 | — | **NOT_HARVESTED_IN_R2_AUTO_RUN** | Frontiers supplementary files are JS-rendered; `PMC11994419` returned challenge HTML. Not bypassed. |

### B. 7 Additional Career OA Excel Papers Audited (7/7 Clean Controls!)

| DOI | Year | Journal | Pos / N | Role | WBs | `<f>` | Verdict | Key Notes |
|---|---|---|---|---|---:|---:|---|---|
| `10.1038/s41590-023-01462-9` | 2023 | *Nat Immunol* | 14/14 | **LAST + CO-CORR** | 14 | 21 | **CLEAN_CONTROL_VERIFIED** | `MOESM24` `Sheet1!C68:I75 == Sheet2!H16:N23` is a benign summary/plotting copy of the same Seahorse/kinetic time-course table (0–24 min). |
| `10.1186/s13073-022-01049-3` | 2022 | *Genome Med* | 11/13 | **CO-CORR (non-last)** | 1 | 142 | **CLEAN_CONTROL_VERIFIED** | `Table S3` is DESeq-normalized bulk RNA-seq counts (40k+ genes); repeated floats are low integer reads × size factor (benign). |
| `10.1038/s41390-026-04994-6` | 2026 | *Pediatr Res* | 10/10 | **LAST + CO-CORR** | 1 | 0 | **CLEAN_CONTROL_VERIFIED** | 0 formulas, 0 duplicate ≥5-cell vectors. |
| `10.1186/s12967-024-05829-w` | 2024 | *J Transl Med* | 8/8 | **LAST + CO-CORR** | 1 | 0 | **CLEAN_CONTROL_VERIFIED** | 0 formulas, 0 duplicate ≥5-cell vectors. |
| `10.1038/s41421-020-00236-z` | 2021 | *Cell Discov* | 19/20 | **MIDDLE** | 3 | 0 | **CLEAN_CONTROL_VERIFIED** | 0 formulas, 0 duplicate ≥5-cell vectors. |
| `10.1038/s41467-020-17834-w` | 2020 | *Nat Commun* | 21/24 | **MIDDLE** | 11 | 0 | **CLEAN_CONTROL_VERIFIED** | 0 formulas, 0 duplicate ≥5-cell vectors. |
| `10.1038/s41467-021-25803-0` | 2021 | *Nat Commun* | 11/14 | **MIDDLE** | 1 | 0 | **CLEAN_CONTROL_VERIFIED** | 0 formulas, 0 duplicate ≥5-cell vectors. |

---

## 4. Clean Control Rates & Fair Attribution Summary

- **Senior / Co-Corresponding Downloaded OA Excel Papers (`n = 7`)**:
  - **3 / 7** verbatim raw-OOXML/XLS **CONFIRMED L1** (`s41467-021-24412-1`, `s41467-026-69620-9`, `s41590-025-02178-8`)
  - **4 / 7** **VERIFIED CLEAN CONTROLS** (`s41590-023-01462-9`, `s13073-022-01049-3`, `s41390-026-04994-6`, `s12967-024-05829-w`)
- **Middle-Author Downloaded OA Excel Papers (`n = 3`)**: **3 / 3** verified clean controls (`s41421-020-00236-z`, `s41467-020-17834-w`, `s41467-021-25803-0`).
- **Overall Newly Audited OA Excel Controls**: **7 / 7 clean** (0 new unflagged anomalies found outside the seed L1s).
- **Non-Nature Seed L1s**: `10.1016/j.xcrm.2024.101476` and `10.3389/fimmu.2025.1565797` remain recorded as not re-harvested in this R2 automated run due to publisher JS-rendering / bot-check gates (no bypass attempted).

## 5. Deliverable Files

- [career_ledger.csv](career_ledger.csv)
- [official_notices.csv](official_notices.csv)
- [excel_verdicts.json](excel_verdicts.json)
- [summary.json](summary.json)
- [report.md](report.md)
