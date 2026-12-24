# Yuguo Chen (陈玉国) — Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel OOXML Audit

**Institution**: Qilu Hospital of Shandong University (Emergency Medicine / Cardiovascular / ALDH2 / Chest Pain Center)  
**Pinned Identifiers**: OpenAlex `A5042332666` | ORCID `0000-0001-9501-2546`  
**Career Span**: 2004–2026 | **Protocol**: 0% false-positive, raw `xl/worksheets/*.xml` verification, honest CLEAN denominator.

---

## 1. Full-Career Disambiguation

| Metric | Count |
|---|---:|
| Raw deduplicated candidates (OpenAlex primary + SDU secondary + PubMed query) | 580 |
| Homonyms purged (non-SDU/non-Qilu/non-biomed/insufficient evidence) | 94 |
| True career corpus (incl. standalone notice records) | 486 |
| **True career substantive papers** | **480** |
| Standalone notice records (Errata/Corrigenda) | 6 |
| Missing seed L1 DOIs | 0 |

**Author Role Breakdown (480 substantive papers)**: `last` = 215, `corresponding_non_last` = 77, `second_last` = 55, `first` = 15, `middle` = 118 (OpenAlex `is_corresponding` flag: **225**; consortium >=25 authors: **20**).

**Homonym Purge Note**: Secondary OpenAlex profile `A5101687014` (`wc=62`) was a conflated cluster mixing power-grid/civil-engineering/heat-transfer papers with 3 genuine Qilu Hospital biomedical records; per-paper disambiguation retained verified Qilu records and purged homonyms (`non_sdu_non_qilu`: 36, `insufficient_qilu_evidence`: 32, `non_sdu_non_biomed`: 26).

---

## 2. Official Notices Census (PubMed XML + OpenAlex)

Checked 100% of disambiguated career papers via PubMed `PublicationType` + `CommentsCorrectionsList` and OpenAlex `is_retracted` (Crossref returned HTTP 429 rate-limit on the compute node during probing).

- **Retractions: `1`** — `10.1155/2021/3309944` (PMID `34527170`, *Oxid Med Cell Longev*, 2021; retracted via PMID `38234523`, 2024-01-09).
- **Expressions of Concern: `1`** — `10.1371/journal.pone.0147322` (PMID `26807981`, *PLoS One*, 2016; EoC via PMID `42455805`, 2026-07-15).
- **Errata / Corrigenda: `6` distinct parent papers** — `10.1038/nrcardio.2014.177`, `10.1016/j.yjmcc.2018.07.006`, `10.3389/fcvm.2021.645867`, `10.1161/atvbaha.121.317204`, `10.1186/s12909-024-05226-3`, `10.2147/jir.s485163`.

---

## 3. Legal OA Source Data Excel OOXML Audit

Screened **189 OA/Nature/PMC candidate papers** (incl. all **25 `10.1038/*` Nature-portfolio articles**), harvesting and auditing **13 papers / 37 Excel workbooks (411 sheets, 18 XML `<f>` tags)** verbatim from `xl/worksheets/*.xml`:

- **L1_EXCEL**: **`5 / 13 (38.5%)`**
- **L2_EXCEL**: **`1 / 13 (7.7%)`**
- **L1 + L2 Excel**: **`6 / 13 (46.2%)`**
- **CLEAN_EXCEL denominator**: **`7 / 13 (53.8%)`** (includes `10.1038/s41419-026-08809-8`, whose seed L1 status is from BLAST rather than Excel).

| Verdict | Year | Journal | DOI | Role | Files | `<f>` | Key Raw-XML Evidence |
|---|---:|---|---|---|---:|---:|---|
| **L1_EXCEL** | 2026 | Signal Transduction and Targeted Therapy | `10.1038/s41392-026-02952-6` | corresponding_non_last (corr=True) | 1 | 0 | Cross-species clone: Figure 1!A76:B83 (murine SARS-CoV-2 lung CA9 IHC) == Figure 6!B4:C11 (human COVID-19 lung CA9 IHC) 16/16 exact cells (0 <f> formulas). |
| **L1_EXCEL** | 2026 | Communications Biology | `10.1038/s42003-026-10815-7` | last (corr=True) | 1 | 0 | Fig.3i vs Fig.3j: 320/320 fabricated Seahorse OCR measurements (224/224 exact -37.50000 max_err=1.25e-5; 96/96 exact -25.00000 max_err=1.25e-5; 0 <f> formulas). Also Fig.4i 4/4 duplicated 6-float columns (A-D==E-H) and Fig.S1d exact ratio 0.58631922 (max_dev=2.44e-15). |
| **L1_EXCEL** | 2024 | Nature Communications | `10.1038/s41467-024-49315-9` | corresponding_non_last (corr=True) | 1 | 0 | Workbook-wide keyboard-mashing digit fabrication: {3,4,5}=60.51% (4,622/7,638 decimal digits across 3,144 non-int floats, 16 sheets, 0 <f> formulas, chi2=3887.84, p≈0). |
| **L1_EXCEL** | 2024 | Nature Communications | `10.1038/s41467-024-51030-4` | corresponding_non_last (corr=True) | 3 | 0 | supplementary Fig2!Z44:Z49 vs AA44:AA49: 6/6 5-decimal replicates differ only in tenths digit (-0.1, 0.0, -0.1, -0.1, +0.1, -0.1; 0 <f> formulas). NEW corroborating signal: MOESM7_ESM.xlsx decimal digits show {3,4,5}=41.7% (5972/14321). |
| **L1_EXCEL** | 2022 | Nature | `10.1038/s41586-022-05030-3` | second_last (corr=False) | 13 | 18 | MOESM10::ED Fig.1m!B4:B13 (CRC) == ED Fig.1o!N4:N13 (fibrosarcoma) 9/10 exact 7-sig-fig clones (0 <f>); MOESM16::ED Fig.7a 57/60 exact pairwise midpoint cells (0 <f>). (MOESM6 has 18 benign AVERAGE() formulas.) |
| **L2_EXCEL** | 2022 | Nature Metabolism | `10.1038/s42255-022-00697-4` | middle (corr=False) | 10 | 0 | Systemic 2x2 Cartesian RT-qPCR ratio-locks (0 <f> formulas across 10 workbooks; conservatively tiered L2 per prior C49 zero-FP protocol). Food-intake duplicate columns & 0.025 g quantization rejected as benign. |
| **CLEAN_EXCEL_SEED_NON_EXCEL** | 2026 | Cell Death and Disease | `10.1038/s41419-026-08809-8` | corresponding_non_last (corr=True) | 1 | 0 | Excel Source Data MOESM9_ESM.xlsx verified CLEAN (0 <f>, 0 dup, 0 diff/ratio, {3,4,5}=26.69%). Seed L1 status is from BLAST sequence audit, not Excel. |
| **CLEAN_EXCEL** | 2026 | JCI Insight | `10.1172/jci.insight.197555` | second_last (corr=False) | 1 | 0 | Verified CLEAN (1 file, 0 <f>, 0 anomalies). |
| **CLEAN_EXCEL** | 2025 | Resuscitation Plus | `10.1016/j.resplu.2025.101170` | corresponding_non_last (corr=True) | 1 | 0 | Verified CLEAN (1 file, 0 <f>, 0 anomalies). |
| **CLEAN_EXCEL** | 2024 | Nature Communications | `10.1038/s41467-024-50125-2` | last (corr=True) | 2 | 0 | Verified CLEAN (2 files, 0 <f>, 0 diff/ratio; repeated values in Fig s6/s14a are metabolomics/KEGG topology scores replicated across panels, benign). |
| **CLEAN_EXCEL** | 2022 | Resuscitation Plus | `10.1016/j.resplu.2022.100259` | corresponding_non_last (corr=True) | 1 | 0 | Verified CLEAN (1 file, 0 <f>, 0 anomalies). |
| **CLEAN_EXCEL** | 2021 | Nature Communications | `10.1038/s41467-021-21085-8` | corresponding_non_last (corr=True) | 1 | 0 | Verified CLEAN (1 file, 0 <f>, 0 anomalies). |
| **CLEAN_EXCEL** | 2020 | Nature Communications | `10.1038/s41467-020-17525-6` | second_last (corr=False) | 1 | 0 | Verified CLEAN (1 file, 0 <f>, 0 anomalies). |

### New Corroborating Finding
- **`10.1038/s41467-024-51030-4` (`MOESM7_ESM.xlsx`)**: In addition to the re-verified `6/6` tenths-digit-only edits (`Z44:Z49` vs `AA44:AA49`), workbook-wide decimal-digit analysis (shortest round-trip `repr()`) revealed severe middle-row keyboard-digit bias: **`{3,4,5} = 41.7%`** across `14321` decimal digits (`{'0': 918, '1': 1096, '2': 1534, '3': 2637, '4': 1729, '5': 1606, '6': 1565, '7': 999, '8': 1089, '9': 1148}`), mirroring the same senior trio’s `10.1038/s41467-024-49315-9` (`{3,4,5} = 60.51%`, `chi2 = 3,887.84`).

### Note on Prior C49 Cross-Link
- `10.1038/s41467-023-36409-z` (*Nat Commun* 2023) was audited in C49 via coauthor Feng Xu and is NOT authored by Yuguo Chen, so it is properly excluded from Yuguo Chen’s denominator here.

---

## 4. Deliverables
- `career_ledger.csv` — full disambiguated career ledger (486 records: 480 substantive + 6 notice records)
- `official_notices.csv` — full official notice census (19 linked notice entries)
- `excel_verdicts.json` — per-paper OOXML audit verdicts for all 13 papers / 37 workbooks
- `summary.json` — compact structured summary metrics
- `report.md` — this report
