# Full-Career Disambiguation, Official Notice Census, and Legal OA Source Data Excel OOXML Audit — Sheng-Cai Lin (林圣彩)

- **Rank / Batch**: #12 (Batch 3)
- **Institution**: School of Life Sciences, Xiamen University (厦门大学生命科学学院)
- **ORCID**: `0000-0003-1993-8376`
- **OpenAlex Author ID**: `A5030886588`
- **Audit Scope**: Full-career strict zero-homonym disambiguation (1990–2026), 100% PubMed + Crossref official notice census, and legal OA Source Data Excel OOXML forensics across **14 papers (156 `.xlsx` workbooks)**.

---

## 1. Strict Zero-Homonym Disambiguation

| Metric | Count |
| :--- | ---: |
| Raw merged candidates (OpenAlex + PubMed + 5 seeds) | **329** |
| Homonyms purged — Stage 1 (non-ORCID / non-XMU/HKUST; incl. `A5026375983` *Shenglin Cai*) | **142** |
| Homonyms purged — Stage 2 (XMU Chemistry / Mass-Spec `Lin SC`, e.g. `Ag180` nanocage *PNAS* 2017, *Anal Chem*, *Angew Chem*) | **14** |
| Total homonyms purged | **156** |
| Standalone notice records separated (Errata / Corrections) | **3** |
| **True career corpus (`n`)** | **170** |

**Author Role Breakdown (`n = 170`)**:
- `corresponding_last`: **69**
- `corresponding`: **13**
- `last`: **13**
- `first`: **5**
- `middle`: **70**

All 170 retained papers are strictly pinned by exact ORCID `0000-0003-1993-8376` (165) or confirmed seed DOI (5). See [career_ledger.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/shengcai_lin/excel_career/career_ledger.csv).

---

## 2. Official Notices Census (PubMed + Crossref, 100% Coverage)

- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Career papers with Corrections / Errata**: **6** (**7** notice records)
- **Homonym notice purged**: `10.1073/pnas.1711972114` (*PNAS* 2017 Ag180 nanocage correction — excluded as XMU Chemistry homonym).

Notable verified notice text:
- **`10.1038/s41586-024-08329-5`** (*Nature* 2025, `corresponding_last`, **Seed L1**): **Author Correction `10.1038/s41586-025-08693-w`** (2025, PMID `39875609`) corrected a **duplicated H&E staining frame** between Extended Data Fig. 3c ("LCA minus, CTX-injured muscle") and Extended Data Fig. 7j ("iso-LCA plus, CTX-injured muscle"). It does **not** address the separate `MOESM9` grip-strength source-data duplication documented below.
- **`10.1038/ncb1927`** (*Nat Cell Biol* 2009, `corresponding_last`): Erratum `10.1038/ncb1009-1272c` (minor legend typo: `Tip60` → `Pirh2` in Fig. 2b).
- Other corrections/errata: `10.1093/lifemeta/load005` (2023 → correction `10.1093/lifemeta/loaf003`, 2025), `10.1016/j.cmet.2019.05.018` (2019 → erratum `10.1016/j.cmet.2025.01.003`, 2025), `10.1126/science.1217032` (2012), `10.1172/jci33680` (2008).

See [official_notices.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/shengcai_lin/excel_career/official_notices.csv).

---

## 3. Legal OA Source Data Excel OOXML Audit (`14` papers, `156` workbooks)

### 3.1 Summary Prevalence
- **Confirmed L1 Seed papers re-verified verbatim from raw `xl/worksheets/*.xml`**: **5 / 5**
- **New unretracted priority anomalies**: **0 / 9**
- **Clean control papers**: **9 / 14 (64.3%)** (including 1 benign duplicate-labeled sub-panel note)
- **Overall L1 Excel anomaly prevalence among scanned OA papers**: **5 / 14 (35.7%)**

### 3.2 All 5/5 Seed L1s Re-Verified Verbatim (Raw `xl/worksheets/*.xml`)

| DOI | Year / Journal | Role | Workbook (`wb_<f>`) | Sheet (`sheet_<f>`) & Coordinates | Verified Raw XML Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `10.1038/nature23275` | 2017 *Nature* | `corresponding_last` | `41586_2017_BFnature23275_MOESM12_ESM.xlsx` (`0`) | `Sheet1` (`0`), `C9:R9` == `T9:AI9` | **16/16** verbatim exact match within row 9 (`d \| siGFP Unstarved`): `0.41, 0.39, 0.22, 0.36, 0.38, 0.49, 0.36, 0.45, 0.4, 0.63, 0.56000000000000005, 0.41, 0.45, 0.49, 0.43, 0.45`. |
| `10.1007/s11427-021-2099-7` | 2022 *Sci China Life Sci* | `corresponding` | `11427_2021_2099_MOESM5_ESM.xlsx` (`0`) | `Figure.4F IL-10` vs `Figure.4F IL-17A` (`0`/`0`); `4F IL-6` vs `4D IL-6` | **50/50** exact numeric cell matches between distinct cytokines (`IL-10` vs `IL-17A`, e.g., `B11='1.52'`, `B12='3.47'`); plus **15** exact decimal overlaps between `4F IL-6` and `4D IL-6` (`1098.3699999999999`, `120.29`, `292.87`, `631.28`, etc.). |
| `10.1038/s41586-024-08329-5` | 2025 *Nature* | `corresponding_last` | `41586_2024_8329_MOESM9_ESM.xlsx` (`0`) | `3d male four limbs` (`0`) `R42:R76` vs female sheets | Tail Col A (`n=25`) contains **15** values matching female Col A + **10** matching female Col B (LCA); Col B (`n=35`) contains **31** matching female Col B (incl. consecutive run `B47:B58`: `194.8, 258.1, 232.4, 210.2, 184.7, 382.8, 236.1, 334.2, 179.3, 217.3, 170, 228.6`). |
| `10.1038/s41586-024-08348-2` | 2025 *Nature* | `corresponding_last` | `41586_2024_8348_MOESM20_ESM.xlsx` (`0`) | `ED 8a` (`0`), `R5/R8/R9` `B:E` (dmso) vs `F:I` (LCA) | **11/12** exact 9-digit floats identical: `R5` conc=100 (**4/4**), `R8` conc=1000 (**4/4**), `R9` conc=2000 (**3/4**). |
| `10.1038/s41422-025-01195-4` | 2025 *Cell Research* | `corresponding_last` | `Source Data Fig. 4.xlsx` (`0`), `Fig. S10.xlsx` (`0`), `Fig. S11.xlsx` (`0`) [via `MOESM20_ESM.zip`] | `S11a`/`S11b`, `S11g`/`S11h`, `4m`/`S10a` | Zero-variance constant `(liver − tumor)` residual offsets across **96/96 mice**: JHH-7 (`n=16` all `1.18`, `n=21` all `0.83`), Huh7 (`n=17` all `1.11`, `n=17` all `0.94`), anti-CD8 (`n=8` all `1.1`, `n=9` all `0.908`, `n=8` all `0.93`). |

### 3.3 Clean Controls & Benign Exclusions (`9` non-seed papers, `89` workbooks)

| DOI | Year / Journal | Role | WBs | `wb_<f>` | Verdict & Benign Exclusion Reason |
| :--- | :--- | :--- | ---: | ---: | :--- |
| `10.1038/s42255-025-01386-8` | 2025 *Nat Metab* | `corresponding_last` | 19 | 60 | **CLEAN** — 0 raw or filtered hits. |
| `10.1038/s41422-024-00985-6` | 2024 *Cell Res* | `corresponding_last` | 2 | 0 | **CLEAN** — MS phospho-isomers sharing identical precursor mass. |
| `10.1038/s41422-024-01021-3` | 2024 *Cell Res* | `corresponding` | 2 | 0 | **CLEAN** — 0 raw or filtered hits. |
| `10.1038/s41422-023-00874-4` | 2023 *Cell Res* | `corresponding_last` | 1 | 0 | **CLEAN** — `NOMO1/2/3` paralogs sharing identical MS peptides. |
| `10.1038/s41586-022-04431-8` | 2022 *Nature* | `corresponding_last` | 16 | 0 | **CLEAN** — GraphPad Prism Tukey / Test details `Mean Diff.` mirrors. |
| `10.1038/s42255-022-00640-7` | 2022 *Nat Metab* | `corresponding_last` | 18 | 9 | **CLEAN (benign note)** — Prism post-hoc mirrors; `Fig.2d` `R3`/`R43` both explicitly labeled `5nM aldolazin` (left/right sub-panel duplicate block, not escalated). |
| `10.1038/s41556-021-00642-9` | 2021 *Nat Cell Biol* | `corresponding_last` | 16 | 1747 | **CLEAN** — SPSS ANCOVA `df=1` (`SS == MS`). |
| `10.1038/s41467-020-19694-w` | 2020 *Nat Commun* | `corresponding_last` | 6 | 0 | **CLEAN** — `Supp Fig.10d` (lymph node metastasis `0/1/>2`) is a benign re-stratification of the exact same cohort in `Supp Fig.10c` (clinical stage `I/IIA/IIB/IIIA/C`). |
| `10.1038/nmeth.3593` | 2015 *Nat Methods* | `middle` | 9 | 0 | **CLEAN** — DIA-Umpire/Group-DIA probability ceilings & imputed baselines. |

Full structured verdicts: [excel_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/shengcai_lin/excel_career/excel_verdicts.json) and [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/shengcai_lin/excel_career/summary.json).
