# Modality 1 Audit Report — Rank 77: Xiangliang Yang (杨祥良)

- **Institution**: College of Life Science and Technology, Huazhong University of Science and Technology (HUST / 华中科技大学生命科学与技术学院)
- **ORCID**: `0000-0003-0683-8763` | **OpenAlex**: `A5029849389` (reported `590` works; anonymous IP rate-limited during fetch, so full career disambiguation used **ORCID Public API + EuropePMC + PubMed E-utilities + Crossref**)
- **Known Seeds**: `10.1038/s41467-019-11718-4`, `10.1038/s41467-025-61675-4`

## 1. Career Disambiguation & Clean Denominators
- **Candidate records**: ORCID `471` works, EuropePMC ORCID `315`, EuropePMC HUST name `346`, PubMed `1,403` unique candidate PMIDs (`1,203` XML parsed, **`880` namesakes excluded**).
- **Disambiguated career ledger**: **`500`** unique entries (`177` ORCID-only non-PubMed entries included; `112` OA/PMCID; **`26`** Nature/Springer `10.1038/*` DOIs).
- **Role distribution (refined with live Nature HTML corresponding-author tags for all 12 SD papers)**: `{"last_or_corresponding": 139, "middle_or_other": 348, "co_corresponding": 8, "middle": 4, "first": 1}`

## 2. Full-Career Official Notices (`Crossref` + `PubMed` + `EuropePMC`)
- **`496`** DOIs checked live via Crossref + targeted PubMed/EuropePMC/Crossref notice searches.
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Official Author Corrections / Errata / Corrigenda**: **`8`** (incl. **2** Author Corrections on `10.1038/s41551-019-0405-4`: `10.1038/s41551-021-00694-0` [2021-02-08] and `10.1038/s41551-026-01752-1` [2026-07-10]; plus *Advanced Materials* `10.1002/adma.202502404`, *Adv. Funct. Mater.* `10.1002/adfm.202417678`, *Small* `10.1002/smll.202404265`, *ACS Appl. Mater. Interfaces* `10.1021/acsami.4c08187`, *Theranostics* `10.7150/thno.70279`, *Curr. Pharm. Biotechnol.* `10.2174/1389201027999260805093208`).

## 3. Legal OA Source Data Excel OOXML Forensics (`0% FP`)
- **Scanned**: **`12` Nature/Springer papers (`31` `.xlsx` workbooks, incl. `10` zip-extracted)** out of `24` non-notice `10.1038/*` articles checked (`101` non-Nature PMC OA articles checked via HTML yielded `0` direct `.xlsx/.xls` links).
- **Verified L1 papers**: **`3 / 12`** (`9 / 12` **CLEAN** after strict FP filtering: rejected `.3333/.6667` ÷3 means, RGB-204 normalization, DLS log-spaced size bins, symmetric baseline sign flips, uniform blank subtraction `-0.1263`, and formula rows `R9:R15` in `Figure S8`).

### A. Co-Corresponding Seed Papers — 100% Reproduced + 1 New Sheet
1. **`10.1038/s41467-019-11718-4`** (*Nature Communications*, 2019; **co-corresponding**: Lu Gan, Hélder A. Santos, or Xiangliang Yang; `<f>=0`, `comments=0`, `CLEAN` errata)
   - **`Figure S33`** (`target_formulas=0`): `480` cells across 5 treatment arms collapse to **2 pasted blocks**: `PBS (C48:H63) == DOX@E-PSiNPs (C67:H82) == High DOX@E-PSiNPs (C86:H101)` (`288` cells) and `ATRA (K48:P63) == DOX@E-PSiNPs+ATRA (K67:P82)` (`192` cells).
   - **`Figure 4d`** (`#1/#2/#3` headers): `12/12` time points show exact symmetric `mean ± SD` construction (`#1 = (#2+#3)/2` to `0.00`).
2. **`10.1038/s41467-025-61675-4`** (*Nature Communications*, 2025; **co-corresponding**: Xiangliang Yang or Qin Wang; `10` workbooks, workbook `<f>=511`, `comments=0`, `CLEAN` errata)
   - **`Figure S3`** (`D26:U28`, `target_sheet_formulas=0`): Seed reproduced — Day 4/5 values copied from Day 3 (`R26`) with manual prefix/digit-insert edits preserving 14–15 IEEE-754 mantissa digits.
   - **NEW HIT — `Figure S8`** (cumulative Fe release, **pH 7.4 raw rows `R5:R8` have `formulas=0`**; `84` formulas reside strictly in normalization rows `R9:R15`):
     - `R5`: `D5=3.39421316920287` → `E5=5.39421316920287` (**exact `+2.0`**) → `G5=6.6920287` (**copied tail `6920287`**)
     - `R6`: `D6=3.416239` → `E6=5.4162391333374` (**exact `+2.0` prefix**) → `G6=6.1333374` (**copied tail `1333374`**)
     - `R7`: `D7=3.095625` → `E7=6.09562522203281` (**exact `+3.0` prefix**) → `F7=6.2203281` → `G7=7.03281`
     - `R8`: `D8=3.22382076818981` → `E8=6.22382` (**exact `+3.0`**) → `F8=6.818981` → `G8=7.18981`

### B. Brand-New Discovery (Fair Attribution: Middle Author)
3. **`10.1038/s41467-022-34462-8`** (*Nature Communications*, 2022; **middle author `5/8`**, **NOT** corresponding — corresponding: **Yan Zou, Bingyang Shi, or Liang Luo**; `<f>=0`, `1` benign Tecan instrument comment XML, `CLEAN` errata)
   - **`Figure 5g`** (`target_formulas=0`): 4 replicate pairs (`F`/`G`) sum to exact rounded decimals (`5.70`, `13.40`, `9.67`, `10.11`) AND `E` vs `F` preserve 7–10 digit IEEE-754 tails (e.g., `E15=4.0177483947992` vs `F15=3.2407483947992`, Δ=`-0.777`).
   - **`Figure 5h`** (`target_formulas=0`): 6 rows show digit-shifted or constant-delta 10–13 digit mantissa edits (e.g., `R10 liver`: `10.1839910666258` vs `13.5139910666258`, Δ=`+3.33`; `R11 spleen`: `6.19612501598232` vs `5.7612501598232`; `R14 brain`: `5.62342897680282` vs `5.32042897680282`, Δ=`-0.303`).
   - **`Supplementary Fig. 8`** (`target_formulas=0`): `PBS+L R20` (`G20=22.8933702028247` vs `H20=24.6903702028247` vs `J20=19.6903702028247`, Δ=`-5.0`, 10-digit tail `3702028247`); `ARNGs@TMZ R26`; `PBS R30` (Δ=`-0.1795`).

## 4. Clean Source Data Papers (9 / 12)
`10.1038/s41551-019-0405-4` (co-corr, 2 Author Corrections), `10.1038/s41467-019-12771-9` (middle), `10.1038/s41467-019-13784-0` (middle), `10.1038/s41467-020-20723-x` (co-corr), `10.1038/s41467-022-32160-z` (middle), `10.1038/s41467-023-41438-9` (co-corr), `10.1038/s41467-026-72847-1` (co-corr), `10.1038/s41467-026-79002-w` (co-corr), `10.1038/s41565-024-01803-1` (co-corr).
