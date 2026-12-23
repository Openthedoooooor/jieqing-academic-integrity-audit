# RT-30 Hostile Red-Team Audit: Pillar 2 Macro / Retraction Watch Ledger & Queue Hygiene

**Date**: 2026-12-21  
**Scope**: `ledger/macro_analysis/` (7 macro CSVs, `macro_summary_metrics.json`, `macro_integrity_trends_report.md`, `need_institutional_pdf_master.csv`), `ledger/audit_statistics_master.csv`, `ledger/master_dashboard/dashboard_snapshot.json`, cross-checked against `live_interim_synthesis_metrics.json` (2026-12-21), `redteam_master_verdicts_summary.json`, and `v3.html`.

## Executive Verdict Summary (6 Systemic Checks)

| Check ID | Artifact | Verdict | Severity | Headline Issue |
|---|---|---|---|---|
| RT30-01 | `china_institution_profiles.csv` & `institution_tier_comparison.csv` | `QUALIFIED_L1_ALT_POSSIBLE` | MEDIUM | 0 spelling collisions & exact `h+m==tot`, **BUT** 9 full-count tiers sum to **23,813 vs 16,529 unique (+44.1%)** and **856 vs 502 elite (+70.5%)** |
| RT30-02 | `retraction_lag_stats.csv` | `QUALIFIED_L1_ALT_POSSIBLE` | HIGH | **No Kaplan-Meier / survival model**; 2021–2026 orig-pub lags mechanically right-censored (6.80y → 1.27y); minor window mismatch (`3.37y` vs `3.476y`) |
| RT30-03 | `china_yearly_trends.csv` | `DEMOTE_TO_L2` | HIGH | **0 publication-volume denominators** (no PubMed/OpenAlex totals); confuses raw counts & global retraction share with retraction *rates* |
| RT30-04 | `method_evolution_yearly.csv` | `QUALIFIED_L1_ALT_POSSIBLE` | LOW | Multi-label sum = 31,038 on 13,955 papers (**2.22 labels/paper**); properly includes `*_norm_share_pct` |
| RT30-05 | `audit_statistics_master.csv` & `dashboard_snapshot.json` | `DEMOTE_TO_L2` | **CRITICAL** | **5-day staleness & contradictory counts** (2026-12-16 vs 2026-12-21 live synthesis & ADV-1..18 purges) |
| RT30-06 | `need_institutional_pdf_master.csv` | `QUALIFIED_L1_ALT_POSSIBLE` | HIGH | **PII/schema/dedup CLEAN**, **BUT 10,854/29,008 (37.4%) have PMCIDs** + Gold OA journals in the "paywalled" queue |

---

## Detailed Brutal Findings

### 1. Institution Double-Counting & Cross-Tagged Engineering Journals (RT30-01)
- **What passes**: `china_institution_profiles.csv` (87 canonical institutions) has **0 normalized name collisions** and exact `biomed1526_hospital_records + biomed1526_main_campus_only_records == biomed_records_2015_2026` for all 87 rows. All 7 hospital share percentages quoted in `macro_integrity_trends_report.md` (SJTU 88.6%, Fudan 86.4%, SYSU 88.1%, JLU 93.1%, SDU 85.8%, ZZU 90.2%, CAS 18.4%) match the CSV to rounding.
- **What fails**:
  - In `institution_tier_comparison.csv`, the 9 `Full-Count (All Affiliated Papers)` tiers **overlap heavily**. Summing them yields **23,813 biomed papers** vs **16,529 unique China Biomed 2015–2026** (**+44.1% inflation**), and **856 elite papers** vs **502 unique** (**+70.5% inflation**). The prose table in `macro_integrity_trends_report.md` §2 fails to warn readers that the rows are non-additive.
  - Cross-tagged engineering journals pollute the `(BLS)/(HSC)` "biomed" bucket (e.g., `OTHER_UNIV_MAIN` top 5 includes *Journal of Healthcare Engineering* [249], *Computational and Mathematical Methods in Medicine* [149], and *Computational Intelligence and Neuroscience* [140]).

### 2. Right-Censoring Bias & Lag-Window Mismatch (RT30-02)
- There is **no Kaplan-Meier estimator, hazard ratio, or censoring-adjusted survival curve** anywhere in Pillar 2.
- By Original Publication Era, Elite Flagship median lag mechanically collapses from **6.799 yr** (`64.63% ≥ 5 yr`) in 2010–2015 to **1.273 yr** (`1.27% ≥ 5 yr`) in 2021–2026 purely due to right-censoring as of `2026-11-27`.
- **Fair credit**: `retraction_lag_stats.csv` explicitly appends `(Note: 2021-2026 right-censored)` and the MD report does **not** falsely claim retractions got faster in mainstream journals — by Retraction Era, `China Biomed (Excl. Hindawi/IEEE)` median lag *rose* from **0.868 yr** (2010–2015) → **1.385 yr** (2016–2020) → **2.947 yr** (2021–2026).
- **Mismatch flagged**: `macro_integrity_trends_report.md` / `macro_summary_metrics.json` quote Elite Flagship median lag = **3.37 yr** (`n=502`, 2015–2026; P75 `5.87`, P90 `9.70`), whereas `retraction_lag_stats.csv` (`By Retraction Era, 2021-2026`) reports **3.476 yr** (`n=374`; P75 `5.604`, P90 `8.434`).

### 3. Missing Publication-Volume Denominators (RT30-03)
- `china_yearly_trends.csv` has **0 denominator columns** for total PubMed/OpenAlex/global papers published per year. All percentage columns report **China's share of global retractions**, *not* retraction rate per 10,000 papers.
- The 2005–2026 sums exclude **987 global / 31 China / 16 China-biomed** pre-2005 or undated records relative to `macro_summary_metrics.json` `global_totals` (`74,615` / `39,421` / `18,272`).
- Shock figures verify cleanly: 2010–2011 China = **8,331** (IEEE+Hindawi diff = 8,057, **96.71%**); 2023 China = **10,780** (Hindawi+IEEE diff = 8,629, **80.05%**).

### 4. Critical Staleness & Ledger Drift (RT30-05)
| Source | Timestamp | Key Counts |
|---|---|---|
| `audit_statistics_master.csv` | `2026-12-15` to `2026-12-16` | 170 rows; naive sum `L1=1,462`, `L2=650`, `FP=1,330,604` |
| `master_dashboard/dashboard_snapshot.json` | `2026-12-16T02:42:07Z` | `live_findings_total=1,925` (`L1=1,327`, `L2=521`, `L3=77`) |
| `live_interim_synthesis_metrics.json` | `2026-12-21T04:46:22Z` | 179 clusters; `raw=3,220`; unique unretracted **`L1=1,539`**, **`L2-only=1,083`**, pure omics separated=`198`, purged=`72` |
| `redteam_master_verdicts_summary.json` | `2026-12-21` | **927** red-teamed DOIs (`657` PRIORITY, `187` QUALIFIED, `23` EOC/Corr, `60` FP) |

Leaving stale `2026-12-16` dashboard/CSV snapshots unlabeled inside `ledger/` invites accidental citation of pre-purge, outdated numbers.

### 5. `need_institutional_pdf_master.csv` (7.88 MB) Hygiene & OA Pollution (RT30-06)
- **PASS (Clean)**: 29,008 rows, **0 corrupt rows**, **0 duplicate DOIs**, **0 duplicate PMIDs**, **0 emails**, **0 Chinese mobile numbers**, **0 Chinese ID-card numbers** (only 2 rows have both DOI and PMID blank). Priority split: `P0=1,759`, `P1=6,345`, `P2=20,904`.
- **FAIL (37.4% OA Pollution)**: **10,854 / 29,008 rows (37.42%)** carry a non-empty `pmcid`, and the top 12 journals in the "institutional paywalled PDF queue" include Gold OA titles *Nature Communications* (**419**), *Advanced Science* (**327**), *Cell Reports* (**287**), and *Scientific Reports* (**169**).

## Required Fixes
1. Archive/deprecate stale `2026-12-16` `audit_statistics_master.csv` and `master_dashboard/index.html` (or add a banner linking to `2026-12-21` `live_interim_synthesis_metrics.json`).
2. Add OpenAlex/PubMed annual publication-volume denominators to `china_yearly_trends.csv` before making any retraction-*rate* trend claims.
3. Add a Kaplan-Meier survival curve (or explicitly restrict lag comparisons to mature `<=2018` cohorts) and add a non-additivity warning to `institution_tier_comparison.csv` full-count rows.
4. Filter the **10,854 PMCID/Gold-OA** rows out of `need_institutional_pdf_master.csv` into an OA retry queue before requesting institutional PDFs.
