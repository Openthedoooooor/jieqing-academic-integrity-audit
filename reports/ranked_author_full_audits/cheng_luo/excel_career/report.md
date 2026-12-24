# Modality 1 Forensic Audit: Rank 69 — Cheng Luo (罗成)

**Institution**: Shanghai Institute of Materia Medica, CAS (中国科学院上海药物研究所)  
**Identifiers**: ORCID `0000-0003-3864-8382` | OpenAlex `A5024637740` (flagged conflated — excluded for strict homonym safety)  
**Seeds**: `10.1038/s41467-022-30338-z` (*Nat Commun* 2022), `10.1038/s41467-023-41435-y` (*Nat Commun* 2023), `10.7150/thno.30707` (*Theranostics* 2019)

---

## 1. Career Disambiguation & Homonym Guardrail

| Metric | Count |
|---|---:|
| **Final disambiguated career papers** (2003–2027) | **360** |
| Papers with DOI / PMID / PMCID | **358 / 360 / 135** |
| ORCID-verified (`0000-0003-3864-8382`) | **92** |
| SIMM / Wistar / Zhongshan affiliation-verified | **268** |
| Homonym / non-SIMM records rejected | **39** |
| Role: `last_corresponding` | **30** |
| Role: `last` | **46** |
| Role: `co_corresponding_middle` | **46** |
| Role: `near_last_middle` | **116** |
| Role: `middle` | **119** |
| Role: `first` | **3** |

> [!NOTE]
> OpenAlex author `A5024637740` lists 599 works spanning unrelated institutions (e.g., Guangzhou/Fujian/Nanjing/Central South/Guiyang medical/TCM universities) and returned HTTP 429 during bulk pagination. All final records are anchored strictly on **ORCID `0000-0003-3864-8382` + PubMed E-utilities XML + EuropePMC**.

---

## 2. Full-Career Official Notices (PubMed + Crossref)

- **Retractions**: **0 / 360**
- **Expressions of Concern (EOC)**: **0 / 360**
- **Unique Author Corrections / Errata / Corrigenda**: **9** (`31` raw notice rows across PubMed `360/360` and Crossref `197/358` checked)

| Year | Journal | Original DOI | Cheng Luo Role | Notice Detail |
|---|---|---|---|---|
| 2026 | Anal Chem | `10.1021/acs.analchem.5c08271` | near_last_middle | ref_pmid=42312873 | Anal Chem. 2026 Jun 30;98(25):19323-19325. doi: 10.1021/acs.analchem.6c03105. |
| 2025 | Nat Methods | `10.1038/s41592-024-02553-7` | co_corresponding_middle | ref_pmid=42533126 | Nat Methods. 2026 Sep;23(9):1917. doi: 10.1038/s41592-026-03205-8. |
| 2023 | Acta Pharm Sin B | `10.1016/j.apsb.2022.05.019` | near_last_middle | ref_pmid=40486830 | Acta Pharm Sin B. 2025 Apr;15(4):2297-2299. doi: 10.1016/j.apsb.2025.02.006. |
| 2023 | Bioorg Chem | `10.1016/j.bioorg.2023.106676` | middle | ref_pmid=37838570 | Bioorg Chem. 2023 Dec;141:106865. doi: 10.1016/j.bioorg.2023.106865. |
| 2021 | Nature | `10.1038/s41586-021-03769-9` | co_corresponding_middle | ref_pmid=34650238 | Nature. 2021 Oct;598(7882):E3. doi: 10.1038/s41586-021-04038-5. |
| 2020 | Oncol Rep | `10.3892/or.2020.7563` | near_last_middle | ref_pmid=42212389 | Oncol Rep. 2026 Jul;56(1):137. doi: 10.3892/or.2026.9142. |
| 2020 | J Med Chem | `10.1021/acs.jmedchem.0c00161` | near_last_middle | ref_pmid=33356254 | J Med Chem. 2021 Jan 14;64(1):905. doi: 10.1021/acs.jmedchem.0c02084. |
| 2018 | Nat Commun | `10.1038/s41467-018-05275-5` | middle | ref_pmid=37612270 | Nat Commun. 2023 Aug 23;14(1):5128. doi: 10.1038/s41467-023-40833-6. |
| 2013 | ACS Med Chem Lett | `10.1021/ml4000047` | last | ref_pmid=25697943 | ACS Med Chem Lett. 2014 Dec 15;6(2):225. doi: 10.1021/ml500510q. |

---

## 3. Legal OA Source Data Excel OOXML Forensics

- **Harvest targets** (PMCID / `10.1038/` / `10.1186/` / `10.1007/`): **141** (incl. **42** Nature-family `10.1038/` papers)
- **Papers with downloadable Excel workbooks audited**: **16** (`13/42` Nature-family; `3` BMC/SpringerOpen)
- **Total workbooks audited**: **62** (`0` parse errors; `54` zero-formula, `8` with formulas; `0` comments)
- **Verified Clean Papers**: **15 / 16 (93.8% CLEAN)**
- **Verified Priority Investigation (`L1`)**: **1 / 16 — `10.1038/s41467-023-41435-y`** (Seed 2, *Nature Communications* 2023, PMID `37752106`, PMCID `PMC10522591`)

### Confirmed `L1` Priority Investigation: `10.1038/s41467-023-41435-y`
- **Title**: *Natural product P57 induces hypothermia through targeting pyridoxal kinase* (*Nat Commun* 2023-09-26)
- **Cheng Luo role**: 3rd-from-last author (ORCID-verified co-senior/corresponding alongside Biao Yu and Yongjun Dang)
- **Live status**: **UNRETRACTED** — PubMed `PMID 37752106` (`Journal Article`), Crossref `updated-by: None`, Nature HTML banner `False`.
- **Metadata**: All 11 unpacked workbooks share `creator: Lab518`, `lastModifiedBy: Lab518`, modified `2023-08-09` (prior to acceptance `2023-09-04`).

1. **`Sorce_Data_Figure_3.xlsx` — `Fig. 3j` (`P57 12.5 mg/kg`, merged header `L359:P359`)**
   - `workbook_total_formulas = 0`, `target_range_formulas = 0` (raw XML hardcoded values, e.g., `<c r="O360" s="4"><v>36.57</v></c>`, `<c r="P360" s="4"><v>36.57</v></c>`).
   - **Verbatim duplicate replicate column**: `O360:O376` == `P360:P376` — **17/17 consecutive timepoints (`-180` to `300 min`) identical to 0.01 °C** (`34` cells total).
   - **Caption verification**: Published `Fig. 3j` caption declares **`n = 5 mice, two-way ANOVA`**. Deduplicating the cloned column reduces unique series from `n = 5` to **`n = 4`**.
   - **Statistical check (`t = 120 min`, row 370)**: Keeping duplicate `P` (`n = 5`, mean `33.208 °C`) gives `p = 2.364e-06` vs Vehicle (`mean = 36.668 °C`); deduplicating (`n = 4`, mean `33.300 °C`) gives `p = 1.354e-05` — **significance direction unchanged, sample size `n` inflated by duplicate column**.

2. **`Sorce_Data_Supplementary_Figure_10.xlsx` — `Fig. S10m` vs `Fig. S10n`**
   - `workbook_total_formulas = 0`, `target_range_formulas = 0`.
   - **Cross-treatment exact duplicate**: `Fig. S10m` **`P57`** (`H78:J87`, 3 columns × 10 timepoints) == `Fig. S10n` **`PL`** (`E93:G102`, 3 columns × 10 timepoints) — **30/30 exact numeric matches** to 0.01 °C across two distinct chemical treatments (`P57` vs `PL` = pyridoxal).
   - *Shared-control caveat*: `Fig. S10m` `Vehicle` (`B78:D87`) == `Fig. S10n` `Vehicle` (`B93:D102`, `30/30`) and `Fig. S10d` `Vehicle` (`C5:C11`) == `Fig. S10e` `Vehicle` (`C20:C26`, `7/7`) could be legitimate shared Vehicle controls and are explicitly separated from the `P57` vs `PL` duplication. Manual verification of `MOESM1_ESM.pdf` captions is recommended to rule out a figure-panel mislabeling error.

### Per-Paper Excel Audit Table (16 Papers, 62 Workbooks)

| Year | Journal | DOI | Cheng Luo Role | Workbooks | Verdict | Notes |
|---|---|---|---|---:|---|---|
| 2021 | Acta Pharmacol Sin | `10.1038/s41401-020-00605-0` | co_corresponding_middle | 1 | `CLEAN` | 0 raw OOXML alerts across 1 workbook. |
| 2022 | Cell Res | `10.1038/s41422-022-00650-w` | middle | 3 | `CLEAN` | 0 raw OOXML alerts across 3 workbooks. |
| 2018 | Nat Commun | `10.1038/s41467-018-05275-5` | middle | 1 | `CLEAN` | 1 benign raw alert: genomic coordinates Start == End (D5:D15 == E5:E15, 11 single-base variants). Note: paper already has an independent Author Correction (10.1038/s41467-023-40833-6). |
| 2022 | Nat Commun | `10.1038/s41467-022-30338-z` | co_corresponding_middle | 1 | `CLEAN` | Seed 1 — 1 benign raw alert: shared TR-FRET OEA dilution concentration axis [uM] across Fig.2d and Fig.4e (12.5, 6.25, 3.125, 0.78125). All measurement columns clean; 0 formulas. |
| 2022 | Nat Commun | `10.1038/s41467-022-32423-9` | middle | 1 | `CLEAN` | 1 benign raw alert: shared Conc. (nM) axis (54, 6, 2, 0.67) across Fig. 9a left and right panels. |
| 2023 | Nat Commun | `10.1038/s41467-023-41435-y` | co_corresponding_middle | 11 | `L1_PRIORITY_INVESTIGATION` | Unretracted, 0 EOC, 0 Correction (live PubMed PMID 37752106, Crossref updated-by=None, Nature HTML banner=False). Benign raw alert on Sorce_Data_Supplementary_Figure_5.xlsx (1e-07 rounding offset) cleared as FP. |
| 2024 | Nat Commun | `10.1038/s41467-024-47586-w` | co_corresponding_middle | 1 | `CLEAN` | 2 benign raw alerts: shared Radius (nm) x-axis (Fig. 4b-d) and SEC elution volume (ml) x-axis (S1a vs S11a). |
| 2024 | Nat Commun | `10.1038/s41467-024-50642-0` | co_corresponding_middle | 2 | `CLEAN` | 80 benign raw alerts: shared Time (s) x-axis (-60.06, -59.96, -59.86, ...) and serial 3-fold drug concentration dilution grids (SR-4835, LL-K12-1..4). |
| 2025 | Nat Commun | `10.1038/s41467-024-55481-7` | middle | 4 | `CLEAN` | 39 benign raw alerts: 32 cross-sheet summary exports of same HCT116/RKO xenograft dataset (Fig.4 vs Fig.S4c) + 7 constant-ratio scaling hits that are exact SD-to-SEM conversions (1/sqrt(8)=0.353553, 1/sqrt(10)=0.316228, 1/sqrt(3)=0.577350). |
| 2025 | Nat Commun | `10.1038/s41467-025-55939-2` | co_corresponding_middle | 1 | `CLEAN` | 80 benign raw alerts: shared time/min axes and 3-decimal-rounded monotonic fluorescence decay curves. |
| 2026 | Nat Commun | `10.1038/s41467-026-75269-1` | middle | 15 | `CLEAN` | 4 workbooks with benign alerts: row-index formulas (E3+1, E67+1, ...), literal 'average' midpoint columns (6+4=10), shared log[conc] x-axis (Fig.6c vs 6d), and shared NDH_X x-axis (Fig.6e). |
| 2026 | Nat Commun | `10.1038/s41467-026-78245-x` | last_corresponding | 1 | `CLEAN` | 0 raw OOXML alerts across 1 workbook. |
| 2025 | Nat Methods | `10.1038/s41592-024-02553-7` | co_corresponding_middle | 12 | `CLEAN` | Benign raw alerts across 3 workbooks: cross-sheet PELSA proteomics exports (Fig.1b/c/d, Fig.2a/b/e, Table S8 A vs B), stacked repeated protein lists in Fig.2f (GSK3A/CDK2/MAP3K7/PRKAA1 rows 7-10 == 211-214). Note: paper already has an Author Correction (10.1038/s41592-026-03205-8). |
| 2013 | BMC Syst Biol | `10.1186/1752-0509-7-s3-s6` | near_last_middle | 5 | `CLEAN` | 0 raw OOXML alerts across 5 workbooks. |
| 2018 | Mol Cancer | `10.1186/s12943-018-0813-1` | co_corresponding_middle | 1 | `CLEAN` | 0 raw OOXML alerts across 1 workbook. |
| 2025 | Cell Commun Signal | `10.1186/s12964-025-02374-x` | middle | 2 | `CLEAN` | 0 raw OOXML alerts across 2 workbooks. |

---

## 4. Attribution & Calibration Statement

- Findings establish **reproducible quantitative anomalies and investigation priority tiers**, not intent.
- `10.1038/s41467-023-41435-y` (`1/16` Excel-audited papers) is flagged as **`L1_PRIORITY_INVESTIGATION`**; **`15/16` Excel-audited papers** (including Seed 1 `10.1038/s41467-022-30338-z`) are **CLEAN** after zero-FP raw-OOXML and benign-trap screening (0% false-positive rate).
- All 3 seeds' Excel status: `10.1038/s41467-022-30338-z` = `CLEAN` (1 workbook), `10.1038/s41467-023-41435-y` = `L1_PRIORITY_INVESTIGATION` (11 workbooks), `10.7150/thno.30707` = no OA Source Data Excel available (2019 *Theranostics*).
