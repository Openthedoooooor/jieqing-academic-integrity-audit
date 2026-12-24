# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Xiaoping Miao (缪小平)

## 1. Author Disambiguation & Career Corpus

- **Canonical Identity**: **Xiaoping Miao (缪小平)**
- **ORCID**: `0000-0002-6818-9722`
- **Primary OpenAlex Author ID**: `A5005035346` (merged with early Chinese CAMS split profile `A5016817384` and missing ORCID works; plus `10.1038/s43018-025-01031-z` added via its retraction note `10.1038/s43018-026-01317-w`)
- **Career Trajectory**: CAMS Cancer Institute / Hospital (PhD, 2000–2005) → University of Hong Kong, Dept. of Surgery (postdoc, 2005–2009) → Tongji Medical College, HUST (School of Public Health, 2009–present/transition) → Wuhan University (School of Public Health / Taikang Center for Life and Medical Sciences, current)
- **Disambiguation Counts**:
  - Raw candidate records merged: **427**
  - Homonyms / false links purged inside merged set: **10** (6 Hangzhou Normal Univ developmental biology, 1 Jiangzhiyuan Fishery `10.1155/anu/9923321`, 1 ORCID typo *Applied Catalysis A* `10.1016/j.apcata.2006.02.038`, 1 popular science article, 1 eLife *Ctnnb1* correction `10.7554/elife.113472`)
  - Homonyms in external search profiles excluded: **45** (PLA Army Engineering Univ, Sun Yat-sen Univ image processing, Zhongkai Univ of Agriculture, etc.)
  - **True Career Corpus (`true_career_corpus_n`)**: **417** records (including 359 articles, 31 reviews, 9 preprints, 6 errata, 1 retraction note)
- **Author Role Breakdown** (all 417 records):
  - First author: **12**
  - Last author: **90**
  - Middle author: **312**
  - Corresponding author: **122**
  - First / Last / Corresponding (union): **143**

---

## 2. Official Notices Census (PubMed + Crossref, 100% of Disambiguated Corpus)

- **Retractions: 2**
  1. **`10.1038/s43018-025-01031-z`** (*Nature Cancer*, published 2025-08-25; retracted **2026-12-08** via `10.1038/s43018-026-01317-w`, PMID `40854986`, retraction note PMID `43155190`) — **Last & Corresponding author** (Wuhan University).
  2. **`10.1111/j.1469-1809.2007.00403.x`** (*Annals of Human Genetics*, published 2007-12-13; retracted **2009-01-01** via `10.1111/j.1469-1809.2008.00491.x`, PMID `18081917`) — **Middle co-author, non-corresponding** (HKU era).
- **Expressions of Concern (EOC): 0**
- **PubMed-linked Errata / Author Corrections: 11 papers**
  - Includes **`10.1038/s41590-024-01945-3`** (*Nature Immunology* 2024; patched by Author Correction `10.1038/s41590-026-02602-7`, 2026-07-06 — **which failed to resolve the anomalies verified below**), `10.1038/s41467-018-06136-x` (*Nat Commun* 2018; `10.1038/s41467-025-58613-9`), `10.7554/elife.98238.3`, `10.1093/cid/ciaa1022`, `10.1016/j.envint.2019.04.021`, `10.1038/srep24353`, `10.1002/humu.22302`, `10.1371/journal.pgen.1002687`, `10.1038/ng.2411`, `10.1093/hmg/ddq196`, `10.1053/j.gastro.2008.01.028`.

---

## 3. Full-Career Legal OA Source Data Excel OOXML Forensics

- **Coverage**: 254 OA / publisher candidate papers probed → **117 legal OA Excel files downloaded across 14 DOIs** → **113 ZIP-valid `.xlsx/.xlsm` workbooks across 11 unique DOIs** parsed directly from raw `xl/worksheets/*.xml` (plus 2 legacy OLE2 `.xls` files in `10.1038/ng.2687` and 2 PMC HTML bot-check stubs skipped).
- **Overall Audited `.xlsx` Verdict**: **7 / 11 (63.6%) L1 confirmed unretracted** (6 known seed L1 + 1 non-seed L1) vs **4 / 11 (36.4%) clean controls**.

### 3.1 Verbatim Re-Verification of All 6 Known Seed L1 DOIs (Raw XML)

| # | DOI | Journal (Year) | Author Role | Flagged File | `<f>` Count (Flagged / Total) | Verbatim Raw XML Evidence |
|---:|---|---|---|---|---:|---|
| 1 | `10.1038/s41590-024-01945-3` | *Nature Immunology* (2024) | Last & Corr | `41590_2024_1945_MOESM5_ESM.xlsx` (`modified: 2026-06-29T19:29:18Z`) | 0 on Fig.7h/7l/7m/7o (17,744 wb) | **Survives July 2026 Author Correction (`10.1038/s41590-026-02602-7`)**: `Fig.7h!E4` (1460.672) → `Fig.7m!E10` (1260.672, exact `-200`); `E6` (1773.78) → `F10` (1793.78, `+20`); `E8` (1974.048) → `B10` (2274.048, `+300`); `E9` (2285.276) → `P10` & `T10` (1785.276, `-500` & `P10==T10`); `E19` (573.362) → `Fig.7l!O10` (773.362, `+200`); `F16==Fig.7l!B10` (2765.38); `Fig.7h!F6==F17` (2784.301); `Fig.7o!L3→V3` (`-3.0`), `M3→W3` (`+2.0`), `R5→AB5` (`+10.0`), `U5==AE5` (149.058). |
| 2 | `10.1038/s41467-023-41690-z` | *Nature Communications* (2023) | Last & Corr | `41467_2023_41690_MOESM11_ESM.xlsx` | 0 on flagged sheets (19 wb) | `Fig.S10e!H38:H40` (440773, 405826, 420212) → `L38:L40` (540773, 605826, 520212): exact `+100,000 / +200,000 / +100,000`; `D25:D27==L25:L27` & `I25:K25==M25:O25` exact copies; `Fig.5e!AB21:AB29 == AN21:AN29` (**9/9** 15-digit exact matches, e.g. `16.527929306030273`); `Fig.3h!C6:G12 == Fig.3j!C6:G12` (**35/35** exact matches). |
| 3 | `10.1186/s13073-025-01578-7` | *Genome Medicine* (2025) | Corr (middle) | `13073_2025_1578_MOESM2_ESM.xlsx` | 0 | `Table S20` `R5` (`AAA\|Omega-6-by-Omega-6`: `-2.9251653E-2`, `1.0068257E-2`) vs `R168` (`Liver_cancer\|M-VLDL-P`: `-2.92516529202549E-2`, `1.00682567004922E-2`); `Table S23!G3:G30 == Table S24!B3:B30` (**24/28** exact 15-digit AUC matches, e.g. `0.50027342816518305`). |
| 4 | `10.1038/s41467-025-67238-x` | *Nature Communications* (2025) | Corr (middle) | `41467_2025_67238_MOESM16_ESM.xlsx` | 0 | `Supplementary Data 14`: **46/46** rows of `Crohn` (`R413:R458`) are bit-for-bit identical across all 9 columns (`C:K`) to `UC` (`R362:R407`), e.g. `R362/R413 ADAM15 Beta=0.130078363933509`, `R407/R458 TNFSF11 Beta=-0.796072726000339`. |
| 5 | `10.1038/s41467-025-62826-3` | *Nature Communications* (2025) | Middle (non-corr) | `41467_2025_62826_MOESM17_ESM.xlsx` | 0 | **30** exact duplicate `(C,D,E,F)` trait pairs within the same BMFF region (`BMI==LDL_C` & `Hb==WBC`), e.g. `Th8!R5 (BMI) == R11 (LDL_C)` (`P=2.9467091373239601E-243`, `OR=4.8132930158004896`). |
| 6 | `10.1038/s41467-026-70222-8` | *Nature Communications* (2026) | Corr | `41467_2026_70222_MOESM13_ESM.xlsx` | 0 | `Fig.6d` Glycine `G4:H12`: **8/9** rows exact `GG = AG - 0.030` (`0.089→0.059`, `0.107→0.077`, ..., `0.051→0.021`); `Fig.6c` Cholesterol exact arithmetic step sequences (`AG`: `+0.023/+0.022`, `GG`: `-0.015/-0.016`); `Fig.3g` fractional `Gene_Count` (`14.3`, `18.3`, `15.3`). |

### 3.2 Non-Seed L1 Workbook Verified (Fair Attribution)

- **`10.1038/s41418-026-01838-y`** (*Cell Death and Differentiation* 2026; **unretracted**; **Xiaoping Miao is middle co-author, non-corresponding**): `41418_2026_1838_MOESM6_ESM.xlsx` (`<f>=0`, **207** hardcoded AP hits). `Figs.S2!AW9:AW78` increases by **EXACTLY `+0.0234` across 69/69 consecutive diffs** (70 straight hours, `0.0612` → `1.6758`, zero variance).

### 3.3 Clean Control Workbooks (`4/11` DOIs — All Alerts Adjudicated as Benign FP)

| DOI | Journal (Year) | Workbooks (`<f>` total) | Adjudication |
|---|---|---:|---|
| `10.1038/s41467-023-43771-5` | *Nature Communications* (2023) | 24 (198,208) | **CLEAN** — genomic coords repeated across tissues/traits, `exp(β)≈1+β`, random substrings. |
| `10.1186/s12916-024-03682-8` | *BMC Medicine* (2024) | 1 (9) | **CLEAN** — 22-bp window (`diff=22.0`), repeated SNP coord across 19 traits. |
| `10.1186/s40779-024-00539-2` | *Military Medical Research* (2024) | 1 (0) | **CLEAN** — 6-kb sliding window (`diff=6000.0`), 2dp OR ± 0.06 CI, random substrings. |
| `10.1038/ng.3568` | *Nature Genetics* (2016) | 1 (0) | **CLEAN** — zero raw scanner alerts. |

---

## 4. Deliverables

- `career_ledger.csv` (417 disambiguated career records)
- `official_notices.csv` (30 PubMed/Crossref official notice records)
- `excel_verdicts.json` (structured OOXML verdicts & verbatim cell proofs)
- `summary.json` (machine-readable summary metrics)
- `report.md` (this report)
