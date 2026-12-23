# RT-16 Independent Red Team Audit: Blinded International Controls & "Global Mechanistic Bifurcation" (`M31`, `M36`–`M41`)

## Verdict: **CORE FINDING SURVIVES, WITH 3 REAL AUDIT DEFECTS EXPOSED**

The core empirical finding — `0/240` synthetic `k≠1`/offset/midpoint/formula hits across Pure US/EU *Nature* cohorts, `2/20` confirmed synthetic zero-formula hits in Singapore (`NUS`/`A*STAR`), `1/60` confirmed synthetic zero-formula hit in US *Science Advances* (Univ. of Hawai'i), and `0` quarantine leaks into the Mainland China master CSV — **survived hostile independent re-verification from raw OOXML, `.xls`, and live Crossref/OpenAlex APIs**.

However, RT-16 exposed **three real methodological/reporting defects** in the AI's v3 claims that must be fixed immediately:

### Defect 1 — Overstated Workbook Denominator in v3 (`>1,060` vs Actual `1,035`)
In [scientific_integrity_grand_trends_report_v3.html](file:///d:/coding/论文审查/reports/grand_synthesis/scientific_integrity_grand_trends_report_v3.html), the AI states:
> `纯欧美 240 篇 Nature 系列（M36–M39+M41，>1,060 工作簿）合成型为 0/240 (0.00%)`

Exact programmatic count from raw manifests on R1 (`0` cross-wave DOI overlaps, `0` empty papers, `0` missing files):

| Wave | Arm | Papers | Workbooks | `.xlsx` | `.xls` |
|---|---|---:|---:|---:|---:|
| M36 | Pure US/EU (*Nat Commun*) | 50 | 189 | 189 | 0 |
| M37 | Pure US/EU (*Nat Catal + Nat Chem*) | 40 | 180 | 180 | 0 |
| M38 | Pure US/EU (*Nat Commun* W2) | 50 | 103 | 103 | 0 |
| M39 | Pure US/EU (4 *Nature* Flagships) | 60 | 302 | 289 | **13** |
| M41 | Pure US/EU (7 Biomed *Nature* Flagships) | 40 | 261 | 261 | 0 |
| **Total** | **Pure US/EU *Nature*** | **240** | **1,035** | **1,022** | **13** |

Actual verified count is **`1,035`** (overstated by **≥25 workbooks** in v3).

### Defect 2 — Systematic Original Scanner Capability Gaps (`M36`–`M40`)
Direct inspection of the original scanner scripts on R1 showed they were **NOT** uniform:
- **`M36` & `M38`**: lacked `xlrd`/`.xls` parsing, midpoint detection, and Rule #7 partial-group `>=70%` fixed-delta detection.
- **`M37`, `M39`, `M40`**: lacked Rule #7 partial-group `>=70%` fixed-delta detection.
- Only **`M41`** had all detectors enabled.

**Independent RT-16 Re-scan Remediation**: RT-16 ran a unified, sensitive OOXML + `xlrd` `.xls` scanner (with Rule #7 `>=70%` partial delta, `k≠1` scalar scaling, decimal-tail lock, exact midpoints, and `<f>` formula audits) across **all `1,228` cached workbooks** (`1,035` US/EU + `193` M40 JP/KR/SG; `14/14` `.xls` files parsed OK via `xlrd`).
- **Result**: **`0` `RAND()`/`RANDBETWEEN()` formulas**, **`0` new confirmed synthetic false negatives** in Pure US/EU (`0/240`), JP (`0/20`), or KR (`0/20`).
- **Notable false-alarm acquitted**: `M38` `10.1038/s41467-024-46933-1` (`Fig3E_outliers`, `21/30` rows shifted by exact `+6.96493964`) was inspected row-by-row and acquitted as a benign **Tukey post-hoc multiple comparison CI table** (`6.96493964` = exact Tukey HSD half-width).

### Defect 3 — Under-Reported Scope & Minor Attribution Error in `M31-067` (US *Sci Adv*)
- **`M31-067` (`10.1126/sciadv.aec6421`, Univ. of Hawai'i at Mānoa, US, *Science Advances* 2026, `workbook_total_formulas = 0`)**:
  - Raw OOXML verification on R2 confirms the anomaly spans **all `7,882` spectral rows** (not just 999 points as summarized in the AI report): `R (1600s)` is a **`7,882/7,882` exact clone** of `P (1400s)`, while `N (1200s)` = `1.025463×`, `T (1800s)` = `0.943720×`, `V (2000s)` = `0.874070×`, AND **`X (2200s)` = `0.813769×` (omitted by AI report!)**.
  - Minor metadata discrepancy: AI report lists `Kaiser RI` as senior author, while live OpenAlex lists `Zesen Wang` as last/corresponding author (`Souvick Biswas` first author; both Univ. of Hawai'i at Mānoa, `0` CN/HK/TW/MO affiliation).
  - Crucially, `M31-067` **directly proves** that `k≠1` zero-formula scaling occurs in a pure US lab outside the *Nature* sample (`0/240` applies strictly to the *Nature* portfolio sample, NOT globally across all publishers).

---

## Verified Survivals

1. **Quarantine Audit (`0` Leaks)**: All **`360` non-CN control DOIs** (`300` R1 + `60` M31) checked against [live_unique_l1_papers_master.csv](file:///d:/coding/论文审查/ledger/macro_analysis/live_unique_l1_papers_master.csv) (`1,539` rows) → **`0` leaks**.
2. **2 Singapore Synthetic Hits Independently Confirmed (`0` CN/HK/TW/MO Paper Affiliations)**:
   - **`10.1038/s41467-025-59541-4`** (*Nat Commun* 2025, `IE;SG`, NUS + Pfizer Ireland; `0` formulas; `0` retractions/updates): `Fig. 2d!L` (`1,404` PXRD pts) scaled by exact rational constants `5/6` (`max_rel_err=3.331e-15`), `3/4` (`0.0`), `3/2` (`0.0`), and `1/2` (`0.0`) across `SFig.13/15/27/28`.
   - **`10.1038/s41467-025-66495-0`** (*Nat Commun* 2025, `SG`, NUS & A*STAR IMRE; `0` formulas; `0` retractions/updates): `Fig. S54` `1600rpm` vs `2000rpm` exact `98/98` potential X-grid and current ratio median `1.110177` (`95/98 = 96.9%` within `±0.0005`).
   - *Neutral attribution note*: both papers have strictly **`0` Mainland China/HK/TW/MO institutional affiliations** (pure SG/IE institutions), verified live on OpenAlex.
3. **8 US/EU `1.0×` Hits Formula & Purity Check**: All 8 have `0` CN/HK/TW/MO affiliations and `0` retractions/errata. Seven have `workbook_total_formulas = 0`; one (`M36` `10.1038/s41467-025-57010-6`) has `6` live `<f>` formulas in `Fig S14`, verified as benign axis-spacing steps (`D4-1.818182`) unrelated to the duplicated `Fig S8`/`6b`/`6c` curves.
