# Modality 1 Audit Report — Rank 51: Xu Chen (陈旭)

- **ORCID**: `0000-0002-8425-036X` (verified: *Dr Xu Chen*, Department of Urology, Sun Yat-sen Memorial Hospital, 2016–present; Ph.D., Sun Yat-sen University, 2011–2016)
- **OpenAlex**: `A5100385737` (**contaminated**: merges 334 works across USC, Nanjing Children's Hospital, Second Affiliated Hospital of Nanjing Medical University, etc. — **NOT used unvetted**)
- **Audit Date (UTC)**: 2026-12-24T09:05:22Z
- **Seeds**: `10.1002/advs.202405997`, `10.1038/s41467-025-63377-3`, `10.1186/s12943-019-1037-8` (3/3 retained; all 3 shared with R33 Tianxin Lin / `林天歆`)

## 1. Career Disambiguation & Exact Clean Denominators

- **PubMed candidates parsed**: `184`
- **Purged homonyms / non-articles**: `110` (plus `1` Expression of Concern notice item `10.3892/or.2025.9006` excluded from primary article count)
- **Retained primary research articles**: **`73`**
  - **Shared with Tianxin Lin (`林天歆`)**: **`52`** (71.2%) — roles: `{'last_or_corr': 10, 'middle': 36, 'first': 6}`
  - **Independent of Tianxin Lin**: **`21`** (28.8%) — roles: `{'last_or_corr': 5, 'middle': 15, 'first': 1}`
- **Author role buckets (overall)**: `{'last_or_corr': 15, 'middle': 51, 'first': 7}` (`10.1038/s41467-025-63377-3` verified directly on `nature.com` as `co_corresponding`: *"Correspondence to Tianxin Lin or Xu Chen."*)

## 2. Official Notices Across Full Career (PubMed XML + `esummary` + Crossref `updated-by`)

- **Retractions**: **`0`**
- **Expressions of Concern**: **`1`**
  - `10.3892/or.2013.2919` (PMID `24337040`, *Oncology Reports* 2014, shared w/ Tianxin Lin): Expression of Concern `10.3892/or.2025.9006` (PMID `41104865`, Jan 2026), followed by Corrigendum `10.3892/or.2026.9177` (PMID `42596854`, Oct 2026).
- **Author Corrections / Errata / Corrigenda**: **`10`** unique target papers (`11` total notice records in `official_notices.csv`), including `10.1038/s41467-026-71327-w` (`10.1038/s41467-026-77322-5`), `10.1186/s13046-023-02764-4`, `10.1002/advs.202205613`, `10.1172/jci96218`, `10.1136/jitc-2019-000157`, `10.1016/j.ymthe.2018.12.015`, `10.1016/j.canlet.2019.01.041`, and `10.1016/j.biocel.2019.02.007`.

## 3. Legal OA Source Data Excel OOXML Forensics

- **Papers probed**: `73` (29 had EuropePMC supplementary ZIPs; most contained figures/PDF/DOCX only)
- **Papers with legally accessible Excel workbooks**: **`2 / 73`** (`4` workbooks parsed; `2` *Nature Communications* Source Data workbooks)
- **Clean denominator (Excel-bearing papers)**: **`1 / 2 CLEAN`** (`1` Priority Investigation `L1`, `0` `L2`)
  - **Shared with Tianxin Lin**: `1 / 2` `L1` (`10.1038/s41467-025-63377-3`, `co_corresponding`), `1 / 2` `CLEAN` (`10.1038/s41467-026-71327-w`, `co_corresponding`)
  - **Independent of Tianxin Lin**: `0` papers with OA Excel workbooks

### 🔴 Priority Investigation (`L1`): `10.1038/s41467-025-63377-3` (`PMC12381121`, PMID `40858620`)
- *Nature Communications* (2025) — **Seed paper, shared with Tianxin Lin (`co_corresponding`: "Correspondence to Tianxin Lin or Xu Chen.")**
- **Live status**: **UNRETRACTED** (no retraction, EoC, or Author Correction banner on `nature.com`)
- **Workbook**: `41467_2025_63377_MOESM6_ESM.zip::Source Data.xlsx` (`workbook_total_formulas = 0`, `comments = 0`, `hidden_sheets = []`, `lastModifiedBy = 'admin'`)
- **Anomaly L1-A (Reproduced — Cross-assay exact block copy)**: `Fig.5` `H36:H39` (*Fig. 5k CD69/CD8(%) | PBS*) vs `N36:N39` (*Fig. 5l IFN-γ/CD4(%) | PBS*): **`[1.47, 2.35, 2.17, 2.82]`** (4/5 verbatim identical across distinct assays; 5th row `2.45` vs `1.45` — exact `+1.00` difference).
- **Anomaly L1-B (Reproduced — Cross-group mouse weight trajectory copy)**: `Fig.6` `G22:G28` (*Fig. 6f mouse weiht (g) | AAV-blank*) vs `AB22:AB28` (*cMSC(SIPC)/CtC(S)*): **`[22.98, 23.21, 22.35, 22.43, 22.55, 22.52, 21.97]`** (7/7 consecutive 2-decimal weights verbatim identical between negative control and therapeutic arm).
- **Anomaly L1-C (NEW — Cross-sheet `AAV-blank` → `PBS` decimal-tail-locked cloning with exact integer edits)**: Across **ALL 6 paired flow-cytometry panels (`30 / 30` values — 100.0%)** between `Fig.5` (**`AAV-blank`**) and `Sfig.8` (**`Fig. S7` `PBS`**), **`22 / 30` values are verbatim identical** and **ALL `8 / 30` differing cells differ by exact integers (`±1.00` or `±2.00`)**, preserving both decimal digits (`p ~ 10^-60`):
  - `Fig. 5j CD69/CD4(%) AAV-blank` `[3.62, 1.17, 2.59, 4.48, 1.36]` vs `Fig. S7c PBS` `[3.62, 2.17, 2.59, 3.48, 3.36]` → diff **`[0, -1.0, 0, +1.0, -2.0]`**
  - `Fig. 5k CD69/CD8(%) AAV-blank` `[2.36, 3.08, 1.17, 3.78, 3.62]` vs `Fig. S7d PBS` `[2.36, 3.08, 3.17, 3.78, 3.62]` → diff **`[0, 0, -2.0, 0, 0]`**
  - `Fig. 5l IFN-γ/CD4(%) AAV-blank` `[3.34, 1.23, 3.02, 2.13, 2.12]` vs `Fig. S7e PBS` `[1.34, 1.23, 3.02, 2.13, 2.12]` → diff **`[+2.0, 0, 0, 0, 0]`**
  - `Fig. 5m IFN-γ/CD8(%) AAV-blank` `[1.03, 3.34, 3.26, 3.59, 2.39]` vs `Fig. S7f PBS` `[2.03, 3.34, 3.26, 3.59, 2.39]` → diff **`[-1.0, 0, 0, 0, 0]`**
  - `Fig. 5n TNF-α/CD4(%) AAV-blank` `[3.18, 3.09, 2.18, 3.95, 3.47]` vs `Fig. S7g PBS` `[3.18, 3.09, 2.18, 3.95, 3.47]` → diff **`[0, 0, 0, 0, 0]`**
  - `Fig. 5o TNF-α/CD8(%) AAV-blank` `[4.52, 3.09, 3.33, 1.07, 3.16]` vs `Fig. S7h PBS` `[3.52, 3.09, 3.33, 2.07, 3.16]` → diff **`[+1.0, 0, 0, -1.0, 0]`**
- **Benign ruled out**: `Sfig.1` long-to-wide reformatting of Fig. S1d/e/f c-MYC data is benign.

### ✅ Audited Clean: `10.1038/s41467-026-71327-w` (`PMC13201667`)
- *Nature Communications* (2026) — Shared with Tianxin Lin (`co_corresponding`: *"Correspondence to Xu Chen ( 陈旭 ) or Tianxin Lin ( 林天歆 )."*)
- `workbook_total_formulas = 73` (`sheet4.xml`), `comments = 0`. All 28 automated alerts in `Figure 7` are benign same-sheet re-plots of identical mice from combined panel into per-group subpanels (zero same-row cross-group copies). Already has Author Correction `10.1038/s41467-026-77322-5`.

## 4. Attribution & Guardrail Note
- All career-wide **Excel `L1` findings** (`1/1`) and the single **Expression of Concern** (`1/1`) occur on papers **shared with R33 Tianxin Lin (`林天歆`)**. Zero Excel `L1`/`L2` anomalies or retractions/EoCs were identified in Xu Chen's **21 independent papers** (note: `0/21` independent papers had legally accessible OA Source Data Excel workbooks; image/sequence checks are handled in separate modalities).
- Forensic wording reflects reproducible quantitative anomalies and priority-investigation tier pending raw instrument files and author response.
