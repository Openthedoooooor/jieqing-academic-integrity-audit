# Modality 1 Audit Report — Rank 86: Yi Yang (杨弋, ECUST)

- **Institution**: School of Pharmacy, East China University of Science and Technology (ECUST, Shanghai)
- **Anchors**: ORCID `0000-0001-7896-1184` | OpenAlex `A5022054064` (`works_count=193`)
- **Prior Appointments (ORCID)**: Harvard Medical School / Brigham & Women's Hospital (Instructor of Medicine, Research Fellow); Boston University School of Medicine (Research Associate)

## 1. Extreme Homonym Disambiguation & Role Breakdown

- **Global Homonym Pool**: `9,512` (EuropePMC `AUTH:"Yi Yang"`) / `7,936` (PubMed `"Yang Yi"[Author]`)
- **Merged Candidate Pool**: `689` unique records (ORCID `171` + EuropePMC ORCID `137` + EuropePMC ECUST `621` + PubMed ECUST `575`)
- **Total Purged**: **`506`** (`73.4%` of candidate pool):
  - Initial stage: **`440`** (`ecust_other_yang_initial`: `234`, `non_ecust_homonym`: `206`)
  - Secondary strict Crossref/EuropePMC full-name stage: **`66`** (purged `Youjun Yang`, `Yingjun Yang`, `Yuhong Yang`, and non-pharmacy ECUST `Yang Y`s, including **`10.1021/acssensors.4c03261`** which prevented 3 false-positive errata and **`10.1038/s41467-018-08241-3`**)
- **Clean Verified Career Ledger**: **`183`** papers (`last/corresponding`: `42`, `first`: `10`, `middle` [incl. unflagged co-corresponding]: `131`)
- **Shared-Lab Collaboration Tags**:
  - Shared with **R32 Linyong Zhu (`朱麟勇`)**: **`35`** papers
  - Shared with **Xianjun Chen (`陈显军`)**: **`61`** papers
  - Shared with **Yuzheng Zhao (`赵玉政`)**: **`74`** papers

## 2. Full-Career Official Notices Audit (Clean 183-Paper Ledger)

- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Author / Publisher Corrections & Errata**: **`22`** notice records across **`12`** unique DOI entries (verified 0% false positives after purging `Yingjun Yang`'s `10.1021/acssensors.4c03261`):
  - `10.1016/j.cmet.2024.09.011`
  - `10.1016/j.devcel.2020.02.017`
  - `10.1038/nmeth.4306`
  - `10.1038/s41587-019-0335-4`
  - `10.1038/s41587-019-0389-3`
  - `10.1038/s41589-024-01629-x`
  - `10.1038/s41589-025-01892-6`
  - `10.1073/pnas.0405989102`
  - `10.1073/pnas.0501116102`
  - `10.1073/pnas.0702027104`
  - `10.1073/pnas.0908506106`
  - `10.1074/jbc.m511295200`

## 3. Legal OA Source Data Excel & Raw OOXML Forensics (0% FP Gate)

- **Clean Denominator**: **`15/17 CLEAN`** (**`91`** unique legally accessible `.xlsx` workbooks scanned across all **`17`** Nature Portfolio papers with Source Data Excel)
- **Verified `L1` Unretracted Findings**: **`2`** papers (`11.8%`)

### Verified `L1` #1 — `10.1038/s41592-026-03061-6` (*Nature Methods*, 2026; SEED)
- **Role**: `middle` (`19/21`, shared with **R32 Linyong Zhu** & **Xianjun Chen**) | **Status**: UNRETRACTED, NO ERRATUM
- **Workbook**: `41592_2026_3061_MOESM6_ESM.xlsx` (`<f> == 0`, `comments == 0`, `creator='Administrator'`, `lastModifiedBy='zhengda chen'`; note `MOESM4` `lastModifiedBy='Xianjun Chen'`)
- **Exact Defect (`Figure 2g` — Normalized fluor., Ex: 561 nm photostability)**:
  - **`NirFAP680`** (flagship protein): **`600/600` (`100.0%`)** rows have `Biological replicate #1 == (rep2 + rep3)/2` exact to `1e-6` (`mid_col_counts={'rep1': 600, 'rep2': 0, 'rep3': 0}`)
  - **`mKelly1`**: **`600/600` (`100.0%`)** rows have `Biological replicate #3 == (rep1 + rep2)/2` exact to `1e-6` (`mid_col_counts={'rep1': 0, 'rep2': 0, 'rep3': 600}`)
  - **Internal Negative Controls in same sheet**: `frFAST` = **`0/183` (`0.0%`)**, `mCardinal` = **`0/600` (`0.0%`)**
  - **Benign alerts rejected (0% FP)**: `STED-fit-peak1..4` vs `STED-fit-peak-infusion` in `MOESM13`/`MOESM7` are standard multi-peak deconvolution wings.

### Verified `L1` #2 — `10.1038/s41467-021-20913-1` (*Nature Communications*, 2021, PMID `33504786`, PMC `7840992`)
- **Role**: **`last/corresponding`** (`10/10`, shared with **R32 Linyong Zhu**, **Xianjun Chen**, & **Yuzheng Zhao**) | **Status**: UNRETRACTED, NO ERRATUM
- **Workbook**: `41467_2021_20913_MOESM4_ESM.xlsx` (`<f> == 0` on both target sheets; workbook total `<f> == 1`; `comments == 0`; `creator='liting'`, `lastModifiedBy='liting'`)
- **Exact Defect (Hardcoded Symmetric Midpoint Inflation / Undisclosed Mean-Imputation)**:
  - **`Fig. 2o`** (`Gluc increasement RLU`, reversible luminGAVPO activation): **`16/71` (`22.5%`)** non-constant `n=3` triplets are exact IEEE-754 arithmetic midpoints (`<f> == None`), including **half-unit `1/12` and `1/54` parity leaks**:
    - `R9 (15h) FZ+FZ-FZ+_B`: `[117.08333333333333, 136.66666666666666, 97.5]` (`C5 = (C6+C7)/2`, `1/12` leak)
    - `R10 (18h) FZ+FZ+FZ+_B`: `[5839.166666666667, 5475.416666666667, 5111.666666666667]` (`C18 = (C17+C19)/2`, `1/12` leak)
    - `R14 (27h) FZ-FZ+FZ-_A`: `[233.70370370370372, 205.33333333333334, 219.5185185185185]` (`C10 = (C8+C9)/2`, `1/54` leak)
    - `R16 (33h) FZ+FZ+FZ+_A`: `[5135.944444444445, 4444.7222222222235, 4790.333333333335]` (`C16 = (C14+C15)/2`)
  - **`Suppl. Fig. 10`** (`Gluc activity RLU`): **`19/77` (`24.7%`)** non-constant `n=3` triplets are exact IEEE-754 arithmetic midpoints (`<f> == None`).

### Key Clean Seeds Confirmed
- **`10.1038/s41467-023-37830-0`** (*Nat Commun* 2023, seed, shared w/ Xianjun Chen): **CLEAN** (`1` xlsx, `<f>=0`, `comments=0`, `0` math anomalies)
- **`10.1038/s41592-023-01997-7`** (*Nat Methods* 2023, Clivia, last/corresponding): **CLEAN** (`12` xlsx, `<f>=0`, `comments=0`, `1` benign 2-dp rounding alert in `Ext Data Fig.5a`)
- **`10.1038/s41589-024-01629-x`** (*Nat Chem Biol* 2024, prior 2025 Author Correction `10.1038/s41589-025-01892-6`): **CLEAN** (`13` xlsx, `<f>=113`, `comments=0`, all 7 raw alerts rejected as shared distance X-axes / quantized foci transform)
