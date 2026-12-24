# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Zhi Zhang (张智)

- **Subject**: Zhi Zhang (张智), University of Science and Technology of China (Division of Life Sciences and Medicine / Department of Anesthesiology & Pain Medicine, First Affiliated Hospital of USTC)
- **Identifiers**: ORCID `0000-0002-4205-3181`; OpenAlex `A5100410690`, `A5129784364` (note: `A5100410690` contained severe homonym contamination — 116 non-target records purged)
- **Scope**: Full-career disambiguation + official notice census (PubMed + Crossref) + legal OA Source Data Excel raw OOXML forensics (`xl/worksheets/*.xml` + legacy `.xls` via `xlrd`)
- **Seed L1 Count (from ranking CSV)**: **7** (6 Source Data Excel + 1 Primer/shRNA BLAST)

---

## 1. Full-Career Disambiguation (Zero-Homonym Protocol)

| Metric | Count | Notes |
|---|---|---|
| Raw unified candidates | **1,327** | OpenAlex `A5100410690`/`A5129784364` + ORCID API + PubMed (`0000-0002-4205-3181[auid]` & USTC name queries) |
| Homonyms purged (total) | **1,205** | 1,089 initial (wrong names/initials, non-neuro fields) + **116** homonyms erroneously merged into OpenAlex `A5100410690` (soil science, buildings, IEEE, food chem, psychology surveys, plus 3 Fudan University `z_zhang@fudan.edu.cn` papers & 1 Amsterdam UMC paper) |
| **True career corpus (total records)** | **122** | 2005–2026 (USTC/Lin Xu 2005–2008 → MD Anderson/Zhizhong Pan 2010–2014 → USTC PI 2013–2026) |
| Primary / review articles | **117** | Excludes 5 standalone published erratum records |
| Standalone erratum records | **5** | `s41593-019-0522-0`, `s42255-026-01648-z`, `10.1155/2021/9760961`, `s42255-026-01602-z`, `10.1126/science.ael2773` |

---

## 2. Official Notice Census (PubMed + Crossref)

- **Retractions**: **0 / 117**
- **Expressions of Concern (EOC)**: **0 / 117**
- **Published Corrections / Errata / Corrigenda**: **7 / 117**
  1. `10.1038/s41593-019-0468-2` (*Nat Neurosci*, 2019) → Correction `10.1038/s41593-019-0522-0`
  2. `10.1038/s42255-022-00633-6` (*Nat Metab*, 2022) → Correction `10.1038/s42255-026-01602-z` (Sep 2026)
  3. `10.1038/s42255-023-00866-z` (*Nat Metab*, 2023) → Correction `10.1038/s42255-026-01648-z` (Nov 2026)
  4. `10.1126/science.ady6455` (*Science*, 2026) → Correction `10.1126/science.ael2773` (Sep 2026)
  5. `10.1016/j.celrep.2025.116734` (*Cell Rep*, 2025) → Erratum `10.1016/j.celrep.2026.117070` (Feb 2026)
  6. `10.1016/j.immuni.2022.12.017` (*Immunity*, 2023) → Erratum `10.1016/j.immuni.2023.03.019`
  7. `10.1155/2019/1648919` (*Pain Res Manag*, 2019) → Corrigendum `10.1155/2021/9760961`

*(See [official_notices.csv](official_notices.csv) for all 27 raw PubMed/Crossref linkage entries.)*

---

## 3. Legal OA Source Data Excel Forensics (15 Papers, 79 Workbooks)

All 15 Nature Portfolio papers with legal OA Source Data Excel files (`.xlsx` / `.xls`) were audited directly from raw `xl/worksheets/*.xml` (or `xlrd` for legacy `.xls`).

### A. Re-Verification of All 7 Seed L1 DOIs (with Exact Fair Attribution)

| DOI | Year | Journal | Pos / N | Role (Exact HTML) | WBs | `<f>` | Raw OOXML Verdict | Key Verbatim Evidence |
|---|---|---|---|---|---:|---:|---|---|
| `10.1038/s42255-022-00688-5` | 2022 | *Nat Metab* | 11/11 | **LAST + CO-CORR** (`Ji Liu, Jun-Ma Yu, Xia Zhu, Zhi Zhang`) | 15 | 3 | **CONFIRMED_L1_RAW_OOXML** | `MOESM7` sheet `Fig. 2b`: **`E4:E17 == Q4:Q17`** (14 consecutive 5-decimal floats: `7.613333, 9.283333, 16.86333, 4.21, 3.703333, ...`, separated by 12 columns in same panel). `MOESM6` `Fig. 1m` has 3 benign `=SUM()` formulas. |
| `10.1038/s41467-025-67765-7` | 2025 | *Nat Commun* | 8/10 | **CO-CORR (non-last)** (`Xiaoqing Chai, Zhi Zhang, Sheng Wang, Peng Cao`) | 1 | 0 | **CONFIRMED_L1_RAW_OOXML** | `MOESM8` sheet `Fig1`: adjacent columns **`K4:K8 == L4:L8`** (`46.51, 20.69, 66.37, 77.33, 63.235`) while row 3 differs (`171.52` vs `182.85`). (`Fig S10` transpose dismissed as benign.) |
| `10.1038/s41467-025-68057-w` | 2026 | *Nat Commun* | 11/14 | **CO-CORR (non-last)** (`Zhi Zhang, Wei Wang, Qi-Xin Zhou, Xia Zhu`) | 1 | 0 | **CONFIRMED_L1_RAW_OOXML** | `MOESM7` sheet `ED Fig. 13`: mathematically impossible identity — **`Post/Pre` ratio** (`C11:C15`, `D11:D15`) equals **`Post-Pre (s)` difference** (`C18:C22`, `D18:D22`) verbatim to 6 decimals for all 10 mice (`0.773331, 0.786771, 0.735212, ...`; `0.841829, 0.744789, 0.836679, ...`). |
| `10.1038/s41467-025-57050-y` | 2025 | *Nat Commun* | 10/12 | **CO-CORR (non-last)** (`Zhi Zhang, Wenjuan Tao, Xia Zhu`) | 1 | 0 | **CONFIRMED_L1_RAW_OOXML** | `MOESM14` sheet `Fig.1`: **`AH17:AH24 (Saline BL) == AI17:AI24 (Saline CFA)`** for all 8 mice (`0, 0.333333, 0.666667, 0, 1, 0.333333, 0.333333, 0.333333`). Also `Fig. 4 P21:P26 == Fig. 6 Q21:Q26` (`hM4Di`: `25.41, 22.98, 18.88, 16.87, 25.28, 15.96`). |
| `10.1038/s41467-025-58851-x` | 2025 | *Nat Commun* | 8/10 | **CO-CORR (non-last)** (`Zhi Zhang, Juan Li, Peng Cao`) | 1 | 0 | **QUALIFIED_SHARED_COHORT_REVIEW** | `MOESM4`: `Figure 6 C27:C34/E27:E34/G27:G34 == Supp Fig 9 C13:C20/D13:D20/E13:E20` (both `mCherry`) and `Figure 2 C6:G6 == Supp Fig 7 C8:G8` (`2.12439, 2.42439, 2.40244, 3.07317, 4.26585`). Likely shared cohort plotted across main & supp; requires figure-legend confirmation. |
| `10.1038/s41467-024-44704-6` | 2024 | *Nat Commun* | 10/12 | **CO-CORR (non-last)** (`Zhi Zhang, Peng Cao, Yan Jin`) | 4 | 0 | **NO_EXACT_DUP_IN_OOXML_REAUDIT** | 0 formulas, 0 exact duplicate 5-cell vectors found in raw XML scan (prior seed L1 not reproduced by exact-dup scan alone; needs check of original seed trigger). |
| `10.3389/fncel.2022.898346` | 2022 | *Front Cell Neurosci* | 5/6 | **CO-CORR (non-last)** (`Zhi Zhang, Yan Jin`) | 0 | — | **OUT_OF_SCOPE_PRIMER_SEED** | Seed L1 from Primer/shRNA BLAST (R1) modality; no Source Data Excel. |

### B. 9 Additional Career OA Excel Papers Audited (1 New Flag + Clean Controls)

| DOI | Year | Journal | Pos / N | Role (Fair Attribution) | WBs | `<f>` | Verdict | Key Notes |
|---|---|---|---|---|---:|---:|---|---|
| `10.1038/s42003-026-11086-y` | 2026 | *Commun Biol* | 16/19 | **CO-CORR (non-last)** (`Zhi Zhang, Yan Jin, Yu Mao, Guanghong Xu`) | 2 | 0 | **NEW_FLAG_CROSS_PANEL_DUP_REVIEW** | `MOESM5`: **`Figure 4K E2:G301 == Figure 4P E2:G301`** (all **900 cells** of `SINE+EXE-1/2/3` identical: `-6.73, -6.07, -5.44; ...`) while `SINE-1/2/3` (`B2:D301`) differ completely (`1.83` vs `0.55`). `Supp Fig 4C/6C/11G` share `Total running distance` covariate (benign cohort reuse). |
| `10.1038/s42255-023-00866-z` | 2023 | *Nat Metab* | 14/14 | **LAST + CO-CORR** (`Wen-Juan Tao, Zhi Zhang`) | 15 | 0 | **CLEAN_CONTROL_VERIFIED** | `E Fig. 8d` rows 8–9 match = plateaued cumulative counts divided by 3 (benign). Has Nov 2026 Correction. |
| `10.1038/s41467-026-72214-0` | 2026 | *Nat Commun* | 14/14 | **LAST + CO-CORR** (`Yuanyin Wang, Fang Kang, Haitao Wang, Zhi Zhang`) | 1 | 0 | **CLEAN_CONTROL_VERIFIED** | Legacy `.xls` (14 sheets, `xlrd`): repeated vectors are discrete quantized von Frey filament force thresholds (benign). |
| `10.1038/s41401-026-01907-5` | 2026 | *Acta Pharmacol Sin* | 9/9 | **LAST + CO-CORR** (`Yuan-zhong Kai, Peng Cao, Zhi Zhang`) | 1 | 0 | **CLEAN_CONTROL_VERIFIED** | 0 formulas, 0 duplicate 5-cell vectors. |
| `10.1038/s41467-023-40860-3` | 2023 | *Nat Commun* | 12/14 | **CO-CORR (non-last)** (`Zhi Zhang, Xin-Feng Liu, Yan Zhang`) | 2 | 0 | **CLEAN_CONTROL_VERIFIED** | 0 formulas, 0 high-precision duplicates. |
| `10.1038/s42255-022-00633-6` | 2022 | *Nat Metab* | 9/14 | **MIDDLE (non-corr)** — *Wei Xiong lab* | 17 | 0 | **CLEAN_CONTROL_VERIFIED** | 0 formulas, 0 high-precision duplicates. Has Sep 2026 Correction. |
| `10.1038/s41467-024-52815-3` | 2024 | *Nat Commun* | 8/14 | **MIDDLE (non-corr)** — *Ji Liu lab* | 1 | 28 | **CLEAN_CONTROL_VERIFIED** | 28 benign `=D5-C5` / `=AVERAGE()` formulas; 0 fabrication anomalies. |
| `10.1038/s41467-026-79778-x` | 2026 | *Nat Commun* | 13/16 | **MIDDLE (non-corr)** — *Li Bai lab* | 1 | 16 | **CLEAN_CONTROL_VERIFIED** | 16 benign `=AVERAGE()` formulas; `Fig.3e` rows 20–21 match = plateaued cumulative food intake (benign). |
| `10.1038/s41590-025-02081-2` | 2025 | *Nat Immunol* | 15/18 | **MIDDLE (non-corr)** — *Zusen Fan lab* | 16 | 0 | **NON_CORR_LAB_CROSS_CHECK** | Cross-check 5-float match (`1.021, 1.086, 1.036, 0.912, 0.984`); **NOT attributed to Zhi Zhang lab** (already in Zusen Fan cohort). |

---

## 4. Clean Control Rates & Fair Attribution Summary

- **Zhi Zhang co-corresponding OA Excel papers (`n = 11`, 6 seed + 5 new)**:
  - **4/11** verbatim raw-OOXML confirmed L1 (`s42255-022-00688-5`, `s41467-025-67765-7`, `s41467-025-68057-w`, `s41467-025-57050-y`)
  - **1/11** qualified shared-cohort review (`s41467-025-58851-x`)
  - **1/11** **NEW** 900-cell cross-panel duplicate review flag (`s42003-026-11086-y`, *Commun Biol* 2026)
  - **1/11** seed not re-triggered by `len >= 5` exact-duplicate scan (`s41467-024-44704-6`)
  - **4/11** **verified clean controls** (`s42255-023-00866-z`, `s41467-026-72214-0`, `s41401-026-01907-5`, `s41467-023-40860-3`)
- **Non-corresponding / other-lab OA Excel papers (`n = 4`)**:
  - **3/4** verified clean controls; **1/4** attributed to Zusen Fan lab (`s41590-025-02081-2`).
- **Key fair-attribution takeaway**: Zhi Zhang is **last + co-corresponding** on only **1 of his 6 Excel seed L1s** (`s42255-022-00688-5`); on the other 5 Excel seeds (and 1 primer seed), he is **co-corresponding but non-last**, sharing senior authorship with collaborators (`Peng Cao`, `Xia Zhu`, `Yan Jin`, `Wenjuan Tao`, `Juan Li`, `Sheng Wang`, `Xiaoqing Chai`, `Qi-Xin Zhou`, `Wei Wang`). Meanwhile, **3 of his 4 newly audited last+co-corresponding OA papers are clean controls** (`s42255-023-00866-z`, `s41467-026-72214-0`, `s41401-026-01907-5`).

## 5. Deliverable Files

- [career_ledger.csv](career_ledger.csv)
- [official_notices.csv](official_notices.csv)
- [excel_verdicts.json](excel_verdicts.json)
- [summary.json](summary.json)
- [report.md](report.md)
