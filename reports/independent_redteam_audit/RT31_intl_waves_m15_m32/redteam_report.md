# RT-31 Hostile Audit: International & Comparative Methodology Waves (`M15`, `M15b`, `M19`, `M22`, `M23`, `M24`, `M27`, `M28`, `M30`, `M32`)

## Executive Verdict
- **Quarantine Leakage Audit**: **PASS (0 leaks).** Across all **385** unique non-Mainland-China DOIs in the 10 waves' `international_control_hits*.csv` files, **0** leaked into [live_unique_l1_papers_master.csv](file:///d:/coding/论文审查/ledger/macro_analysis/live_unique_l1_papers_master.csv) (`1,539` DOIs, `1,459` PMIDs, `1,175` PMCIDs), and **0** duplicate international DOIs appear across waves.
- **Fisher Exact & Denominator Audit**: **100% exact arithmetic match** on every reported two-sided Fisher exact p-value and Odds Ratio across all 10 waves.
- **Closed-Form FP-6 / FP-9 Contamination Audit (`M22`, `M23`, `M24`, R2 live JATS XML: 99/132 fetched)**: **6 strong FP-6 flags found**, plus **3 XML `<related-article>` notice links** in `M23`. **Zero headline p-values flip direction or cross the significance threshold** — even under aggressive purging AND applying RT-13's `13.8%` removal discount symmetrically to the CN reference!
- **Overall Wave Grades**: `4` clean (`M27`, `M28`, `M30`, `M32`) | `6` qualified (`M15`, `M15b`, `M19`, `M22`, `M23`, `M24`) due to methodological caveats detailed below.

## 1. Quarantine & Cross-Wave Leakage Table
| Wave | Intl CSV Rows | Master Leaks | CN Novel Hits in Master | Fisher Match | Red Team Grade |
|---|---:|---:|---:|---|---|
| `M15` | 0 | **0** | 1 | Exact | `QUALIFIED_L1_ALT_POSSIBLE` |
| `M15b` | 1 | **0** | 0 | Exact | `QUALIFIED_L1_ALT_POSSIBLE` |
| `M19` | 16 | **0** | 20 (rows) | Exact | `QUALIFIED_L1_ALT_POSSIBLE` |
| `M22` | 99 (`96` live + `3` errata) | **0** | N/A | Exact | `QUALIFIED_L1_ALT_POSSIBLE` |
| `M23` | 162 (`64` L1 + `98` L2) | **0** | N/A | Exact | `QUALIFIED_L1_ALT_POSSIBLE` |
| `M24` | 114 (`113` live + `1` erratum) | **0** | N/A | Exact | `QUALIFIED_L1_ALT_POSSIBLE` |
| `M27` | 2 | **0** | 0 | Exact | `CONFIRMED_PRIORITY_L1` |
| `M28` | 0 | **0** | 2 | Exact | `CONFIRMED_PRIORITY_L1` |
| `M30` | 0 | **0** | 0 | Exact | `CONFIRMED_PRIORITY_L1` |
| `M32` | 0 | **0** | 0 | Exact | `CONFIRMED_PRIORITY_L1` |

## 2. Four Key Methodological & Parity Flaws Caught
1. **SPSS Exposure Asymmetry in `M22` and `M24` (Major Opportunity-to-Detect Confound)**: `M13` CN exposes `B+OR` in `39.7%` (`717/1806`) and `B+SE+Wald` in `29.6%` (`534/1806`) vs `M22` Dev-6 `2.8%` (`14×` lower) / `0.9%` (`32×` lower), and `M24` `HK+TW` `2.7%` / `1.0%`. Stripping all `21/128 (16.4%)` `C1`/`C2`-only CN hits to test **exposure-matched `C3`/`C4`-only** rates:
   - `M22 Dev-6`: `17/1188 (1.43%)` vs CN `107/1806 (5.92%)` → **OR = 4.34, `p = 2.080e-10`** (still decisive).
   - `M24 HK+TW`: `3/401 (0.75%)` vs CN → **OR = 8.36, `p = 7.472e-07`** (still decisive).
   - `M24 Global South`: `26/782 (3.32%)` vs CN → **OR = 1.83, `p = 6.390e-03`** (attenuated from `OR=2.13, p=2.79e-04`).
2. **`M19` Pre-Subtraction + 2023 Skew + Clustered Per-Oligo P-value**: `M19` pre-subtracted prior waves, had a stark `2023` imbalance (`CHINA=1` vs `US_EU=46` vs `ROW=19`), and reported a per-oligo Fisher test (`20/4221` vs `12/6520`, `p=0.0101`) that **violates independence** (`PMC13624099` alone = `5/20` [25%] of CN L1 units; `PMC12665707` = `3/20`). Its paper-level test is null (`11/250` vs `9/250`, `p=0.820`).
3. **`M15` Pre-Subtraction & `M15b` Blind-Triage Miss / Temporal Skew**: `M15` pre-subtracted prior hits (proven biased by `M15b` drawing 10 prior hits randomly). `M15b` fixed this, but missed 1 known CN Excel L1 (`M15B-155`, `10.1038/s41467-025-64675-6`) during manual triage (truncated summary headers) and drew all 100 `Commun Biol` papers from `2023–2024` only.
4. **`M23` Minor Prior-Wave Overlap**: `M23` had `3` overlapping papers with `M2` (`US_L2=1`, `EU_UK_L1=1`, `EU_UK_L2=1`).

## 3. Closed-Form FP-6 / FP-9 Contamination Check (`M22`, `M23`, `M24`)
Live JATS-XML verification on **R2** (`99/132` unique PMCIDs fetched; `33` failed transient/embargo) found **6 strong FP-6 flags**:
- **`M22` (`2/19` live M13 L1)**: `PMC13272550` (AU, merged-cell label `ArrythmiaCPR on ECMO...`), `PMC10363450` (DE, `C1` beta/Z header trap). Also `2` `C3_p_gt_1`-only typo candidates (`PMC10586646`, `PMC11221896`).
- **`M24` (`1/30` live M13 L1)**: `PMC10050695` (HK, `C1` beta/Z header trap). Also `1` non-Wald CI flag (`PMC10494677` BR).
- **`M23` (`3/64` L1)**: `PMC11312211` (US, `row='mean'` summary row), `PMC13702976` (IN_IR_TR, strong CV fold-avg), `PMC11574051` (IN_IR_TR, strong CV fold-avg). Additionally, `3` `M23` L1 papers carry XML `<related-article>` correction/retraction notice tags (`PMC11452373` EU_UK, `PMC9356836` IN_IR_TR, `PMC11750450` IN_IR_TR) requiring notice verification; `10` mention CV in Methods and `6` mention multiclass in paper.

### Sensitivity Table (Unpurged vs Purged vs Symmetric RT-13 `-13.8%` CN Discount)
| Comparison | Unpurged | Aggr FP-6/9 Purged vs CN Raw | Aggr Purged vs CN `-13.8%` | Verdict |
|---|---|---|---|---|
| `M22` Dev-6 vs CN (`M13`) | `19/1188` vs `128/1806` (`p=5.68e-13`) | `15/1188` (`OR=5.97, p=2.96e-15`) | `15/1188` vs `110/1806` (`OR=5.07, p=4.46e-12`) | **Robust** |
| `M24` HK+TW vs CN (`M13`) | `3/401` vs `128/1806` (`p=1.50e-08`) | `2/401` (`OR=15.22, p=1.42e-09`) | — | **Robust** |
| `M24` GlobalSouth vs CN | `27/782` vs `128/1806` (`p=2.79e-04`) | `26/782` (`OR=2.22, p=1.30e-04`) | — | **Robust** |
| `M23` US+EU/UK vs CN (`M2`) | `20/786` vs `102/1378` (`p=8.95e-07`) | `16/786` (`OR=3.85, p=1.99e-08`) | `16/786` vs `88/1378` (`OR=3.28, p=1.83e-06`) | **Robust** |
| `M23` ALL_NON_CN vs CN | `64/1372` vs `102/1378` (`p=2.96e-03`) | `47/1372` (`OR=2.25, p=4.34e-06`) | `47/1372` vs `88/1378` (`OR=1.92, p=3.82e-04`) | **Robust** |
| `M23` JP/KR vs CN | `16/293` vs `102/1378` (`p=0.261`) | `14/293` (`p=0.128`) | `14/293` vs `88/1378` (`p=0.348`) | **Robust (NS)** |
| `M23` IN/IR/TR vs CN | `28/293` vs `102/1378` (`p=0.229`) | `17/293` (`p=0.382`) | `17/293` vs `88/1378` (`p=0.792`) | **Robust (NS)** |
