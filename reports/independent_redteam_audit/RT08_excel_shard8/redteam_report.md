# RT-08 Independent Hostile Red Team Report — Source Data Excel Shard 8 (84 Papers)

**Compute**: R1 (`~/rt_work/rt08`, max 6 workers) | **Live Crossref/EuropePMC/PubMed**: 84/84 checked | **Raw OOXML workbooks on R1**: 50/84 | **PMC JATS XMLs on R1**: 83/84

## 1. Standardized Verdict Distribution (N = 84)

| Verdict | Count | % of 84 | % of 54 Raw-Artifact-Audited |
|---|---:|---:|---:|
| `CONFIRMED_PRIORITY_L1` | **41** | 48.8% | 75.9% |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | **30** | 35.7% | — |
| `QUALIFIED_L1_ALT_POSSIBLE` | **9** | 10.7% | 16.7% |
| `DEMOTE_TO_L2` | **2** | 2.4% | 3.7% |
| `NON_MAINLAND_LEAK` | **2** | 2.4% | 3.7% |

## 2. Critical Red Team Catches (Errors in AI Pipeline / Manifest)

### A. Brand-New Non-Mainland Authorship Leaks (`FP-10`, 2 Papers)
1. **`10.1371/journal.pbio.3003973`** (*PLoS Biology*, 2026) — **NEW CATCH!** Live EuropePMC metadata proves the first author is **University of Amsterdam (Netherlands)** and the last 3 authors are **UC Merced (USA)**, **MGH / Harvard Medical School (USA)**, and **MGH / Univ of Würzburg (Germany)**. Changzheng Hospital (Shanghai) is only a middle co-author. **MUST be removed from Mainland China L1 table.**
2. **`10.7150/thno.122009`** (*Theranostics*, 2026) — **Triple error in manifest**: (i) **University of Macau (Macau, China)** — non-Mainland; (ii) originating report `cluster_C215_nonnature_flagship_blast_w9` already downgraded it to **`L2`** (minor `Hox1` typo for `Hmox1`); (iii) misclassified into Source Data Excel shard as `exact_block_copy`!

### B. Manifest Modality Misclassifications (5 Papers Wrongly Labeled `Source Data Excel` / `exact_block_copy`)
- `10.1038/s41590-023-01662-3` (*Nat Immunol* 2023) — Actually **Primer BLAST** in `MOESM2::supp table9` (chimeric Fli1 F / Runx1 R). Demoted to `DEMOTE_TO_L2`.
- `10.1093/procel/pwaf100` (*Protein & Cell* 2026) — Actually **Primer/siRNA BLAST** in Supplementary PDF. Demoted to `DEMOTE_TO_L2`.
- `10.1155/prm/3949302` (*Pain Res Manag* 2025) — Actually **PMC JATS XML `<table-wrap>`** (verified directly in `PMC12767416.xml`: Left vs Right lateral flexion identical Mean(SD) `26.61 (6.35) vs 25.92 (6.87)` with contradictory p-values `0.148` vs `0.502`).
- `10.1016/j.phymed.2021.153612` (*Phytomedicine* 2021) — Actually **PMC JATS XML `<table-wrap>`** (verified directly in `PMC8161732.xml`: `Nausea == Vomiting` verbatim row clone).
- `10.7150/thno.122009` (*Theranostics* 2026) — Actually inline Methods **Primer typo (`L2`)** from Macau.

### C. Cross-Cluster Audit Contradictions Requiring Side-by-Side Caption Check
- `10.1371/journal.pbio.3003797` (*PLoS Biol* 2026) — Flagged by `method_M4` for `1.05x` scaling, **but cleared as CLEAN (`dsGFP` shared control)** in `cluster_C41_w3_report.md`! Downgraded to `QUALIFIED_L1_ALT_POSSIBLE`.
- `10.1371/journal.pbio.3003923` (*PLoS Biol* 2026) — `cluster_C41` cleared `Fig 7` longitudinal baseline, while `cluster_C156` flagged `S7 Fig` (`AE2:AE17` CNO === `AH2:AH17` SNI-CNO, **16/16 verified exact** on R1, `target_f=0`). Retained as `CONFIRMED_PRIORITY_L1` on `S7 Fig`.

### D. Live Correction Notices Verified Verbatim (Unaddressed Flaws)
- **`10.1038/s41388-024-03213-y`** (*Oncogene* 2025) — Correction `10.1038/s41388-025-03422-z` (2025-04-22) ONLY corrected "the fifth panel of Figure 3G" image labeling; clinical cohort Excel duplication remains **unaddressed**.
- **`10.1038/s41590-023-01662-3`** (*Nat Immunol* 2023) — Correction `10.1038/s41590-023-01699-4` (2023-11-07) ONLY fixed `"LSK"` vs `"LK"` typos in Fig. 1c & 2d; `MOESM2::supp table9` remains **unaddressed**.
- **Retractions**: **0 / 84** retracted on live Crossref + PubMed.

## 3. Highlights of Independently Reproduced Ironclad L1 Findings (Raw OOXML on R1, `target_f = 0`)
- **`10.1038/s41467-026-80057-y`** (`MOESM12_ESM.xlsx::Fig. 2i`, `wb_f=0`): **2,501/2,501** XRD points have `F - E === +23,429.41176` (1 unique diff).
- **`10.1038/s41467-026-80250-z`** (`MOESM5_ESM.xlsx::S4`, `wb_f=0`): **5,007/5,007** IR emission points identical between `2 V` and `4 V`.
- **`10.1038/s41467-026-79914-7`** (`Figures_1-5.xlsx::Figure 5c`, `wb_f=0`): **301/301** points obey exact `N/Q === 1.155`.
- **`10.1371/journal.pbio.3003609`** (`s022.xlsx::Panel I`, `wb_f=0`): **1,172** rows exact `C/B=1.5625` + **502** rows exact `C/B=1.6276` in SPR curves.
- **`10.1371/journal.pbio.3003581`** (`s009.xlsx`, `wb_f=0`): **50/50** rows exact `0.48042` ratio (`Fig. 5B!A -> S3B Fig!B`).
- **`10.1371/journal.pbio.3004016`** (`s027.xlsx::Fig 7C`, `wb_f=1473, target_f=0`): **0/99** keyboard runs in rows 3–101 vs **47/51 (92.2%)** in rows 102–152.
- **`10.1371/journal.pbio.3003649`** (`s013.xlsx::6C`, `wb_f=1, target_f=0`): **16/16** doses exact `WT3 = (WT1+WT2)/2`.
- **`10.1371/journal.pbio.3003700`** (`s007.xlsx::S3 Fig`, `wb_f=0`): **19/19** weeks identical across 3 mice (`57/57` cells).
- **`10.1371/journal.pbio.3003975`** (`s010.xlsx::Fig 1`, `wb_f=0`): **40/40** exact `+0.1/+0.2` arithmetic triplets.
- **`10.1371/journal.ppat.1014590`** (`s011.xlsx::Figure2G`, `wb_f=0`): **35/36** verbatim clone + `O5=57.0692 -> O17=33.0692` (exact `-24.0000`).
- **`10.1038/s42255-020-00324-0`** (`MOESM3_ESM.xlsx::1b`, `wb_f=0`): **11/11** exact integer diffs `[0,0,2,-8,0,-3,-2,0,0,0,1]`.
- **`10.1371/journal.pgen.1007336` & `1008883`**: Mod-3 zero-sum reproduced at **61.96%** (342/552) and **50.00%** (43/86).
- **`10.1371/journal.pgen.1011622`** (`s005.xlsx`, `wb_f=1742, target_f=0`): **32/117 (27.35%)** `r1=1.00` triplets hit exact `r2+r3=2.00`.

## 4. Methodology Note on `is_keyboard_run` False Positives
During hostile self-check, our naive 4-digit ascending/descending fractional run detector triggered false hits on random 16-digit IEEE-754 floats (e.g., `9.45677799E-6`). For all RT-08 verdicts, **isolated 4-digit runs in long floats were REJECTED**; only extreme density discontinuities (e.g. `47/51` in `pbio.3004016` Fig 7C) were credited.

## 5. Deliverables
- `verdicts.json` (84 per-paper standardized verdicts)
- `summary.json` (machine-readable counts & findings)
- `redteam_report.md` (this report)
