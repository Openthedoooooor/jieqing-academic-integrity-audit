# RT-32 Independent Red Team Arbitration Report: `Nature-27` Strict Corresponding-Author Rule & `C1–C11` Ring-1/2/3 Attribution Audit

- **Audit Date**: `2026-12-21`
- **Compute & Primary Verification**: Executed on **R1** (`~/rt_work/rt32/`, max 4 threads) against live **NCBI PubMed XML** (`99/101`), **OpenAlex API** (`99/101`), and **`nature.com` article HTML "Corresponding authors" sections** (`88/91` parsed directly).
- **Files Produced**:
  - [verdicts.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT32_authorship_arbitration/verdicts.json)
  - [summary.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT32_authorship_arbitration/summary.json)
  - [rt32_analysis.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT32_authorship_arbitration/rt32_analysis.json)

---

## Executive Verdict

1. **`10.1038/s41586-022-05030-3` Arbitration: `RT-29` WINS, `RT-09` WRONG.** Live `nature.com` lists **solely `Yihai Cao`** (`yihai.cao@ki.se`, Karolinska Institutet, Solna, Sweden) under *Correspondence*. `Yuguo Chen` (Qilu Hospital, Shandong University) is **pos `15/16` non-corresponding co-author**.
2. **`Nature-27` Strict Corresponding-Author Census**: Out of 27 main-journal *Nature* papers, **`17/27`** are `MAINLAND_ONLY_CORR`, **`7/27`** are `CO_CORR_MAINLAND_AND_OVERSEAS` (**`24/27` have >=1 primary Mainland China corresponding author**), and **`3/27` (`11.1%`) are `OVERSEAS_ONLY_CORR` (`NON_MAINLAND_LEAK` / FP-10)**!
3. **`C1–C11` Headline Fisher p-value Stress-Test**: Removing middle non-corresponding papers **FLIPS `C7` (`Xinyang Hu`, ZJU2) from `p=0.04385` (`<0.05`) to `p=0.143266` (NOT significant)**. `C1` (`p=0.006358 -> 0.013669`) and `C6` (`p=0.004557 -> 0.010612`) **survive** `<0.05`.

---

## 1. `Nature-27` Strict Corresponding-Author Arbitration (`nature.com` HTML Verified)

| Status | Count | Papers |
|---|---:|---|
| **`MAINLAND_ONLY_CORR`** | **17 / 27** | `N02, N03, N04, N05, N06, N07, N08, N09, N11, N12, N13, N16, N17, N19, N23, N25, N26` |
| **`CO_CORR_MAINLAND_AND_OVERSEAS`** | **7 / 27** | `N01` (4 CN / 1 OS), `N10` (1 CN / 1 OS), `N14` (1 CN / 1 OS), `N15` (3 CN / 1 OS), `N22` (4 CN / 1 OS), `N24` (3 CN / 1 OS), `N27` (1 CN / 1 OS) |
| **`OVERSEAS_ONLY_CORR` (`NON_MAINLAND_LEAK`)** | **3 / 27** | **`N18`, `N20`, `N21`** (details below) |

### The 3 Quarantined `OVERSEAS_ONLY_CORR` Main-Journal *Nature* Papers
| # | DOI | PMID | Year | Exact `nature.com` Correspondence | Email / Primary Inst | Mainland Co-Author Position | Prior Labels |
|---|---|---|---|---|---|---|---|
| **N18** | `10.1038/s41586-023-06519-1` | `37704733` | 2023 | **Matthew B. Greenblatt** (sole) | `mag3003@med.cornell.edu` (Weill Cornell Medicine / HSS, USA) | `Ren Xu` pos `23/25` (non-corr) | ADV-4 noted `External Last/Middle`; RT-09 kept |
| **N20** | `10.1038/s41586-022-04888-7` | `35768509` | 2022 | **Axel Behrens** (sole) | `Axel.Behrens@icr.ac.uk` (ICR London / Imperial, UK) | `Yulong He` `18/21`, `Changhua Zhang` `19/21` (non-corr) | **NEW CATCH**: ADV-4 mislabeled as `Last/Co-Corr` |
| **N21** | `10.1038/s41586-022-05030-3` | `35922508` | 2022 | **Yihai Cao** (sole) | `yihai.cao@ki.se` (Karolinska Institutet, Sweden) | `Yuguo Chen` pos `15/16` (non-corr) | **RT-29 CORRECT**, RT-09 wrong |

> **Note on `ADV-4` 28 vs 27**: `all28_nature_adversarial_verdicts.csv` row 11 (`10.1038/s41586-025-08656-1`, Aibin He, PKU IMM) was legitimately excluded from `nature_main_27.json` because ADV-4 caught it was an L2 Excel drag-formula column-ref bug (`Supplementary Table 4.xlsx`) mislabeled as Primer/shRNA BLAST L1.

*(Important fairness note: Quarantining `N18, N20, N21` from the Mainland-China-corresponding headline count does **NOT** retract the underlying raw Excel anomalies — it strictly enforces FP-10 attribution hygiene.)*

---

## 2. `C1–C11` Headline Ring-1/2/3 Attribution & Fisher p-Value Audit

Re-checked every L1 paper across all 9 headline clusters in `live_interim_synthesis_report.md` (lines 48–56) against live PubMed XML, OpenAlex, and `nature.com`:

| Cluster | Named Seed PI(s) | Headline Ring-1/2 vs Ring-3 | Original Two-Sided Fisher `p` | Middle-Author / Non-CN-Corr Removals | Recomputed Corr-Only Comparison | New Fisher `p` | Survives `p<0.05`? |
|---|---|---|---:|---|---|---:|---|
| **C1** | Xiaoping Miao / Jianbo Tian (WHU) | `6/20 (30.0%)` vs `0/23 (0.0%)` | `0.006358` | `10.1038/s41418-026-01838-y` (`Xiaoping Miao` mid non-corr)* | `5/19 (26.3%)` vs `0/23 (0.0%)` | **`0.013669`** | **YES** (C1 JSON already logged `corr=5`) |
| **C3** | Lei Li (FAH-XJTU) | `2/23 (8.7%)` vs `2/34 (5.9%)` | `1.000000` | `10.1038/s41467-023-38443-3` (**`NON_MAINLAND_LEAK`**, corr=Freeman & Wei, Harvard/DFCI/BIDMC) | `1/22 (4.5%)` vs `2/34 (5.9%)` | `1.000000` | N/A (already NS) |
| **C4** | Aifu Lin / Tianhua Zhou (ZJU) | `5/57 (8.8%)` vs `0/35 (0.0%)` | `0.152434` | Ring-1: `ppat.1011222` (`Aifu Lin@5/7` mid), `s41467-026-78399-8` (`Tianhua Zhou@7/9` mid) | Ring-1 corr-only: **`1/34 (2.9%)`** vs `0/35` | `0.492754` | N/A (already NS; Ring-1 drops `3/36 -> 1/34`) |
| **C6** | Peng Jiang (Tsinghua) | `7/14 (50.0%)` vs `3/32 (9.4%)` | `0.004557` | `10.1038/s41467-020-15819-3` (`Peng Jiang@16/18` mid) | `6/13 (46.2%)` vs `3/32 (9.4%)` | **`0.010612`** | **YES** |
| **C7** | Xinyang Hu (ZJU2) | `3/14 (21.4%)` vs `2/60 (3.3%)` | `0.043848` | **`10.1038/s41467-023-37291-5`** (`Xinyang Hu@18/22` mid; corr=Jian'an Wang, Da-Zhi Wang, Jinghai Chen) | **`2/13 (15.4%)`** vs `2/60 (3.3%)` | **`0.143266`** | **NO — FLIPS >= 0.05!** |

*\*Note on C1: On `10.1038/s41467-025-62826-3`, `Xiaoping Miao` is non-corresponding while `Jianbo Tian` **is** corresponding, so it remains legitimately counted in the Miao/Tian Ring-1 corr-only numerator (`5/19`).*

### Clean / Unchanged Headline Clusters
- **C2** (`Zi-Jiang Chen` `@14/16 *CORR*` on `s41467-026-70932-z`), **C5** (`Lei Zheng` `*CORR*` on `3/3` Ring-1B papers: `10/10`, `12/13`, `11/13`), **C10** (`Wen Liu` `*CORR*` on `2/2` Ring-1 papers, properly labeled `Ring2_Collaborator` on `pnas.2607452123`; `Wei Li` `*CORR*` + `Chao Liu` 1st author on `2/2` GWCMC papers), **C11** (`Mien-Chie Hung` `*CORR*` on `pnas.2322972121` & `s41467-024-45215-0`, both co-corresponding with Mainland China).

---

## 3. Required Remediation
1. **Quarantine `N18`, `N20`, and `N21`** (`10.1038/s41586-023-06519-1`, `10.1038/s41586-022-04888-7`, `10.1038/s41586-022-05030-3`) into a separate **"Overseas-Corresponding / Mainland Co-Authored *Nature*"** bucket (`24/27` Mainland-corresponding, `3/27` overseas-only corresponding).
2. **Update `C7` (`Xinyang Hu`, ZJU2) headline stat** in `live_interim_synthesis_report.md` and `v3` HTML from `3/14 (p=0.04385)` to **`2/13 corr-only (p=0.1433, NS)`** (disclosing `s41467-023-37291-5` as pos `18/22` middle co-authorship).
3. **Update `C1` headline stat** to report `5/19 corr-only (p=0.013669)` alongside `6/20 all-authorship`, **update `C6`** to note `6/13 corr-only (p=0.010612)`, and **quarantine `C3` Ring-2 `10.1038/s41467-023-38443-3`** (`NON_MAINLAND_LEAK`, Harvard/DFCI/BIDMC).
