# Modality 1 Audit Report — Rank 65: Xiang-Hong Ou (欧湘红)

- **Canonical Name**: Xiang-Hong Ou (欧湘红, Guangdong Provincial People's Hospital / Guangdong Second Provincial General Hospital)
- **ORCID**: `0000-0001-9047-1612` | **OpenAlex**: `A5057799757` (`works_count=112`, `cited_by_count=3160`)
- **Known Seeds Retained**: `10.1038/s41467-020-18680-6` ✅ | `10.1038/s41467-024-50731-0` ✅ | `10.1038/s41467-026-70492-2` ✅

## 1. Career Disambiguation Summary
- **Candidate Pool**: 145 unique PubMed XML records (ORCID API=6, EuropePMC ORCID=16/name=155, PubMed ORCID=12/broad=123).
- **Disambiguated Career Ledger**: **112** verified records (110 primary works + 2 official notices); **33** homonyms purged (exact match to OpenAlex `works_count=112`).
- **Qing-Yuan Sun Collaboration**: **55/112** papers co-authored with Qing-Yuan Sun (**33** tagged `co_senior_with_qys`).
- **Role Breakdown**: `{"middle": 58, "corresponding_last": 29, "co_senior_with_qys": 12, "co_corresponding": 8, "first": 5}`
- **Era Breakdown**: `{"GD2H_PI_era": 93, "GD2H_Jinan_SMU_era": 3, "IOZ_CAS_Sun_lab_era": 9, "other": 7}`

## 2. Official Notices Audit (PubMed + Crossref)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Author Corrections / Corrigenda**: **2**
  1. `10.1038/s41591-025-03984-1` → `10.1038/s41591-025-04113-8` (2025-12, *Nature Medicine*, middle `27/30`) — routine consortium erratum.
  2. `10.1371/journal.pone.0259518` → `10.1371/journal.pone.0263099` (2022-01-21, *PLOS One*, middle `8/9`).

## 3. Legal OA Source Data Excel OOXML Forensics
- **Papers Scanned**: 14 primary `10.1038/*` articles + 49 non-Nature OA PMC articles.
- **Workbooks Audited**: **37** `.xlsx` files across **11** papers (all 3 seed papers included).
- **Split by Authorship Role (0% FP Enforced)**:
  - **Corresponding / Last Author (incl. verified co-corresponding)**: **`0/8`** confirmed L1 (**all 3 seed papers CLEAN!**)
  - **Middle Author (non-corresponding)**: **`1/2`** confirmed L1 (**1 new non-seed L1 discovered**)
- **Raw Screening**: 28 candidate anomalies flagged → **27 benign cleared** (0% FP) → **1 confirmed Hard-Core L1**.

### Confirmed Hard-Core L1 (New Non-Seed Discovery — Middle Author Only)
- **DOI**: `10.1038/s41467-022-34990-3` (*Nature Communications*, 2022) — *"Targeting APLN/APJ restores blood-testis barrier and improves spermatogenesis..."*
- **Role / Fair Attribution**: Xiang-Hong Ou is **middle author (16/19)**; **NOT** corresponding author (corresponding authors: Shuan Rao, Zhaoting Liu, Xiao-Yang Zhao). No guilt-by-association attributed to the Ou lab.
- **Workbook / Sheet**: `41467_2022_34990_MOESM6_ESM.xlsx` → sheet `Fig6.f` (`53` sheets; `docProps/core.xml` `lastModifiedBy`: `宋可哈哈`).
- **OOXML `<f>` Audit**: **`0` formulas** in `Fig6.f`; only `2` `<f>` cells exist in the entire workbook (`sheet53.xml [S15.a,b]`: `TTEST(A81:A141,B81:B141,2,2)` and `TTEST(B81:B141,C81:C141,2,2)`). `0` comments.
- **Forensic Finding**: Quantitative immunofluorescence (`n=40` cells/group) — **Column B (`TJP1`, `ML221`-treated, `R8:R47`)** and **Column G (`GJA1`, `Control`, `R8:R47`)** are **40/40 (100.0%) EXACT value-for-value duplicates** in identical row order (`15.8, 23.4, 16.7, 5, 16.9, 24.2, 28, ... 8.3, 9.7, 27.8`; random impossibility $P \ll 10^{-40}$).
- **Independent Statistical Verification**:
  - `TJP1` (`Ctrl` vs `ML221`): `t = -2.9505, df = 78, p = 0.004187` (matches embedded Prism output `t=2.950, df=78, P=0.0042`).
  - `GJA1` (`Ctrl` vs `ML221`): `t = 3.4083, df = 78, p = 0.001037` (matches embedded Prism output `t=3.408, df=78, P=0.001`).
- **Live Errata Check**: `HTTP 200` on `nature.com/articles/s41467-022-34990-3` — **0** Corrections, **0** Retractions, **0** Expressions of Concern.

### Notable Benign Clearances (0% FP Verification)
- `10.1038/s41467-026-70492-2` (SEED, last/co-corresponding `19/19`): `MOESM5_ESM.xlsx` lipidomics values (~`1e-9` `umol_per_cell`) triggered an initial `1e-8` absolute tolerance flag; **cleared** via relative-tolerance (`1e-6`) check (**0** non-zero exact duplicate pairs >= 10 values).
- `10.1038/s42003-026-11336-z` (middle `8/11`): `MOESM3_ESM.xlsx` (`1,762` live formulas) — ImageJ Western blot ROI `Area` equality and standard formulas (`=B*C`, `=(C1+C2)/2`).
- `10.1038/s41551-022-00881-7` (co-corresponding `21/22`): `MOESM6_ESM.xlsx` live formulas `=100*H53/I53` (`mtDNA heteroplasmy %`); `MOESM7_ESM.xlsx` `Velocity = Distance / 600 s`.
- `10.1038/s42003-025-08277-4` (co-corresponding `6/7`): `MOESM4_ESM.xlsx` `p_val == p_val_adj` strictly at float64 underflow `0.0` (`3,497/8,092`).
- `10.1038/s41467-020-18680-6` (SEED, co-corresponding `8/9`) & `10.1038/s41467-024-50731-0` (SEED, co-corresponding `14/16`): **0** candidate anomalies across all sheets.

- `10.1038/s44318-026-00728-w` (*EMBO J* 2026, last/co-corresponding `17/17`): resolved via `link.springer.com`, **10/10 `.xlsx` workbooks CLEAN** (`MOESM9` `Dataset EV4` raw flags = genomic BED `start`/`end` coordinates of B2 repeats).
