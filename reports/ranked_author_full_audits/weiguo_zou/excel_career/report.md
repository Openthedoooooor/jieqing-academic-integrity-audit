# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Weiguo Zou (邹卫国)

- **Subject**: Weiguo Zou (邹卫国), Center for Excellence in Molecular Cell Science / Shanghai Institute of Biochemistry and Cell Biology (SIBCB), Chinese Academy of Sciences (CAS)
- **Identifiers**: ORCID `0000-0003-2516-0302`; OpenAlex `A5022404028`
- **Seed Count (from ranking CSV, overall rank 17)**: **4** confirmed L1 (3 Source Data Excel + 1 Primer/shRNA BLAST) + **1** qualified
- **Audit Scope**: Full-career zero-homonym disambiguation + 100% official notice census (PubMed + Crossref) + legal OA Source Data Excel raw OOXML forensics (`xl/worksheets/*.xml`)

---

## 1. Full-Career Disambiguation (Zero-Homonym Protocol)

| Metric | Count | Notes |
|---|---:|---|
| Raw unified candidates | **211** | ORCID (`19` DOIs) + OpenAlex `A5022404028` (`122` works) + PubMed (`197` XML records) |
| Homonyms / non-matches purged | **88** | 86 initial-only unverified `W. Zou` + 2 non-skeletal homonyms (`advs.202204906`, `jhazmat.2021.125321`) |
| **True career corpus (total records)** | **123** | **2002–2026** |
| Primary / review articles | **121** | Excludes 2 standalone published notice records |
| Standalone notice records | **2** | 1 Retraction Notice (`10.1172/jci204387`) + 1 Correction (`10.1038/s41413-021-00160-2`) |

**Author Role Breakdown (Primary/Review, `n = 121`):**
- `middle`: **55**
- `last_and_corr`: **30**
- `co_corr_nonlast`: **20**
- `first`: **12**
- `last_only`: **2** (includes restored `10.1172/jci124590`, 14/14)
- `unknown`: **2**

> **Critical Disambiguation Catch:** `10.1172/jci124590` (PMID `30830877`, 2019 *J Clin Invest*, #14/14 last author) initially lacked affiliation text in PubMed XML and was temporarily filtered out. Cross-checking the standalone Retraction Notice `10.1172/jci204387` (PMID `41623171`, Feb 2, 2026) restored it verbatim into the true career ledger.

---

## 2. Official Notice Census (PubMed + Crossref, 100% Career Coverage)

- **Retractions**: **1 / 121**
  - `10.1172/jci124590` (2019 *J Clin Invest*, PMID `30830877`, **Weiguo Zou #14/14 last author**) — **Retracted Feb 2, 2026** by `10.1172/jci204387` (PMID `41623171`, *Retraction for Lkb1 deletion in periosteal mesenchymal progenitors induces osteogenic tumors through mTORC1 activation*). *(Note: caught via PubMed `RetractionIn`/`RetractionOf`; Crossref `updated-by` returned `None`.)*
- **Expressions of Concern (EOC)**: **0 / 121**
- **Corrected / Erratum Primary Papers**: **1 / 121**
  - `10.1038/s41413-021-00148-y` (2021 *Bone Res*, PMID `34099628`, #9/9 last+corr) → `10.1038/s41413-021-00160-2` (PMID `34312364`, Correction)

*(See [official_notices.csv](official_notices.csv) for all 8 raw linkage rows.)*

---

## 3. Legal OA Source Data Excel Forensics (13 Papers Harvested, 25 Workbooks Parsed)

> **Key Systemic Finding — 4-Paper, 5-Year (2018–2022) `2×2` qPCR Housekeeping-Cross Pseudo-Replication Fingerprint:**
> Across four distinct **senior/corresponding-author** papers from the Zou lab (`2018 PLoS Biol`, `2019 PLoS Biol`, `2020 Nat Commun`, `2022 Nat Commun`), replicate qPCR columns exhibit exact **reciprocal constant ratios** `(c3/c1) × (c4/c2) = 1.000000` across multiple independent genes — mathematically consistent with 2×2 Cartesian crossing of 2 target measurements against 2 housekeeping measurements to inflate `n=2` to `n=4`.

### A. Confirmed L1 Raw OOXML Findings (7/13 Harvested Papers: 5 Senior/Corr + 2 Middle Co-Author)

| DOI | Year | Journal | Pos / N | Role | WB / `<f>` | Status | Exact Raw OOXML Coordinates & Verbatim Evidence |
|---|---|---|---|---|---|---|---|
| `10.1371/journal.pbio.2006522` | 2018 | *PLoS Biol* | 6/6 | **LAST + CORR** | `s001.xlsx` (`wb_<f>=606`, `sheet_<f>=16`) | **NEW L1 DISCOVERY** | `Figure 7C` (`xl/worksheets/sheet20.xml`): **Exact `2×2` reciprocal ratio lock** in **KO (`F3:I6`)** across 4/4 genes (`i1, i5, i7, i14`): `H/F = 0.9450670903`, `I/G = 1.0581259366`, `(H/F)×(I/G) = 1.000000000000` (12 dp exact). **WT (`B3:E6`)** shares the same lock (`D3/B3 = 1.07484135`, `E3/C3 = 0.93036986`, prod=`1.00000000`). Data rows `R3:R6` have 0 formulas. |
| `10.1371/journal.pbio.3000350` | 2019 | *PLoS Biol* | 10/11 | **CO-CORR** | `s019.xlsx` (`wb_<f>=468`, `sheet_<f>=24`) | **SEED L1 RE-VERIFIED** | `Figure S5A!B3:M6` (`sheet21.xml`): 12-digit cross-gene/cross-timepoint ratio lock across `Irx5/Alp/Osterix` (`D4/D0 == D10/D7`). `Figure S5B!B3:M6` (`sheet22.xml`): 10 verbatim `D0==D3` / `D1==D5` duplicates (`Irx5 R5`, `Cebpa R5`, `Pparg1 R3/R4/R6`). Data rows `R3:R6` have 0 formulas. |
| `10.1038/s41467-019-14146-6` | 2020 | *Nat Commun* | 6/6 | **LAST + CORR** (sole corr) | `MOESM4` (`wb_<f>=0`, `sheet_<f>=0`) | **RE-VERIFIED SENIOR L1** | `Figure S5!E13:L19` (`sheet10.xml`): 6/7 genes (`piezo1, alp, runx2, osx, bglap, bsp`) lock identically to WT `G/E = 1.042396`, `H/F = 0.959328` (prod=`1.000000`) & Prx1-CKO `K/I = 0.974321`, `L/J = 1.026356` (prod=`1.000000`); `col1a1` (`R14`) also reciprocal (`prod=0.99999975 / 1.00000082`). *(Corrects stale `22/22` author count in prior notes.)* |
| `10.1038/s41467-022-32138-x` | 2022 | *Nat Commun* | 9/9 | **LAST + CORR** | `MOESM4` (`wb_<f>=0`, `sheet_<f>=0`) | **SEED L1 RE-VERIFIED** | `Figure7!A17:L18 == A19:L20` (`sheet11.xml`): 12 verbatim duplicated 6-dp floats (`R17==R19: [5.549668, 1.409434, 2.838553, 0.396462, 2.733661, 0.715465]`, `R18==R20: [8.212129, 1.911785, 3.214354, 0.49314, 5.625077, 0.528664]`). `Figure S3!C21:J25` (`sheet14.xml`, labeled `Figure S1 l`): exact `2×2` reciprocal ratio lock across 5 genes (`Col2, Acan, Adamts5, Sox6, Sox9`). |
| `10.1038/s41467-025-64361-7` | 2025 | *Nat Commun* | 18/18 | **LAST + CORR** | `MOESM6` (`wb_<f>=0`, `sheet_<f>=0`) | **SEED L1 RE-VERIFIED** | `Figure 5!C8:F9 == C10:F11` (`sheet5.xml`, labeled `Figure5I`): 8 verbatim duplicated 5-dp micro-CT BV cells across all 4 groups (`R8==R10: [0.1338, 0.28934, 0.16865, 0.24057]`; `R9==R11: [0.16672, 0.32466, 0.2665, 0.35299]`). `R8:R17` contains 10 rows (8 unique). |
| `10.1038/s41593-026-02422-w` | 2026 | *Nat Neurosci* | 13/17 | *MIDDLE* (non-senior) | `MOESM8` (`wb_<f>=0`, `sheet_<f>=0`) | **CO-AUTHOR L1** | *Fair attribution: non-senior co-author.* `Extended Data Fig.3!B3:D18 vs G3:I18`: **33/46** exact integer tail-lock shifts between `MAP2` and `Nissl` (`B vs G`: 13/20; `C vs H`: 14/22; `D vs I`: 6/22). |
| `10.1038/s41586-023-06519-1` | 2023 | *Nature* | 20/25 | *MIDDLE* (non-senior) | `MOESM4` (`wb_<f>=0`, `sheet_<f>=0`) | **CO-AUTHOR L1** | *Fair attribution: non-senior co-author.* `Extended Fig10!D38:G38 == D39:G39`: `wt == mfge8-/-` Tb.Sp `[0.224, 0.225, 0.2049, 0.2209]`. |

*(Seed #4, `10.1038/s41413-021-00148-y`, is a Primer/shRNA BLAST seed rather than Source Data Excel; tracked in official notices above.)*

### B. Verified Clean Controls (6/13 Harvested Papers: 3 Senior/Corr + 3 Middle)

| DOI | Year | Journal | Role | WBs | Verdict | Notes |
|---|---|---|---|---:|---|---|
| `10.1038/s41467-025-63343-z` | 2025 | *Nat Commun* | `last_and_corr` | 3 | **CLEAN_CONTROL_VERIFIED** | 0 flagged sheets |
| `10.1038/s41413-023-00269-6` | 2023 | *Bone Res* | `last_and_corr` | 1 | **CLEAN_CONTROL_VERIFIED** | 0 flagged sheets |
| `10.1038/s41392-023-01546-w` | 2023 | *STTT* | `co_corr_nonlast` | 1 | **CLEAN_CONTROL_VERIFIED** | Benign 1-dp log2 proteomics coincidence `[8.4, 8.3, 8.5, 8.1]` in 1,000+ row MitoCarta 3.0 tables |
| `10.1038/s41467-024-46095-0` | 2024 | *Nat Commun* | `middle` | 1 | **CLEAN_CONTROL_VERIFIED** | 0 flagged sheets |
| `10.1038/s41467-022-32868-y` | 2022 | *Nat Commun* | `middle` | 1 | **CLEAN_CONTROL_VERIFIED** | 0 flagged sheets |
| `10.1038/s41467-021-24376-2` | 2021 | *Nat Commun* | `middle` | 1 | **CLEAN_CONTROL_VERIFIED** | `Ext Fig.7f` fractional digits are exact multiples of `1/7` (benign arithmetic) |

---

## 4. Clean Control Rates & Fair Attribution Summary

- **Senior / Corresponding OA Excel Papers (`n = 8`)**: **5/8 (62.5%)** confirmed L1 raw OOXML; **3/8 (37.5%)** verified clean controls.
- **Middle-Author OA Excel Papers (`n = 5`)**: **2/5 (40.0%)** co-author L1 (not senior/corresponding); **3/5 (60.0%)** verified clean controls.
- **Overall Harvested OA Excel Papers (`n = 13`, 25 workbooks)**: **7/13** confirmed L1; **6/13 (46.2%)** verified clean controls.
- **Official Notice Census (`n = 121` primary)**: **1 retraction** (`10.1172/jci124590`, Feb 2026), **0 EOC**, **1 correction** (`10.1038/s41413-021-00148-y`).

## Deliverables
- [career_ledger.csv](career_ledger.csv)
- [official_notices.csv](official_notices.csv)
- [excel_verdicts.json](excel_verdicts.json)
- [summary.json](summary.json)
- [report.md](report.md)
