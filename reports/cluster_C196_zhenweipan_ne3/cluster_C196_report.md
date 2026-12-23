# Cluster C196 Forensic Audit Report

**Scope**: C188 Ring-1 Escalation — Harbin Medical University `Zhenwei Pan` (潘振伟, 2018–2026 non-seed OA, excl. `PMC13473089` / `10.1038/s41467-026-75125-2`) + 3 Northeast China Flagship Teaching Hospitals Ring-3 (2022–2026, `20+` distinct primary-last PIs with open Excel Source Data per hospital: **CMU1**, **JLU1**, **HMU2**).  
**Server**: R2 (`auditor@remote-host`, `~/audit_C196_zhenweipan_ne3/`, `max_workers=6`).  
**Zero-Overlap Shield**: `204` prior sources ingested (`148,153` DOIs, `250,474` PMIDs, `91,138` PMCIDs); verified **`doi_overlap = 0`**, **`pmid_overlap = 0`**, **`pmcid_overlap = 0`**.

---

## 1. Per-Hub Audit Statistics (Clean SHA256-Deduplicated Denominators)

| Hub | Arm | Window | XML Papers | Excel Papers | Distinct Excel PIs | Unique WBs (SHA256) | Excel Triage Flagged | XML Triage Flagged | `core.xml` `'张英姿'`/`'Mie'` | Verified L1 | Verified L2 | Overlap (DOI/PMID/PMC) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **R1_HMU_ZhenweiPan** | Arm 1 (Ring-1) | 2018–2026 | 27 | 1 | 1 | 2 | 1 | 2 | 0 | 0 | **1** | 0 / 0 / 0 |
| **CMU1** | Arm 2 (Ring-3) | 2022–2026 | 161 | 20 | 20 | 42 | 10 | 16 | 0 | 0 | 0 | 0 / 0 / 0 |
| **JLU1** | Arm 2 (Ring-3) | 2022–2026 | 72 | 21 | 21 | 32 | 8 | 9 | 0 | 0 | 0 | 0 / 0 / 0 |
| **HMU2** | Arm 2 (Ring-3) | 2022–2026 | 162 | 20 | 20 | 30 | 7 | 13 | 0 | 0 | 0 | 0 / 0 / 0 |
| **TOTAL** | **C196 Combined** | **2018–2026** | **422** | **62** | **62** | **106** | **26** | **40** | **0** | **0** | **1** | **0 / 0 / 0** |

> **Note on Arm 1 Coverage**: Both initial and targeted top-up EuropePMC queries for `Zhenwei Pan` (Harbin Medical University, 2018–2026 OA, excluding `PMC13473089`) returned `27` non-seed XML papers (`0` additional candidates on top-up), of which `1` (`PMC7822959`, *Nature Communications* 2021) carried downloadable Source Data Excel workbooks (`MOESM3_ESM.xls` and `MOESM5_ESM.xlsx`). No `'张英姿'` / `'Mie'` metadata signature appeared in any of the `106` unique workbooks.

---

## 2. Verified New Hit (`0.0% FP Gate`)

### `C196-L2-001` — **`PMC7822959`** (`R1_HMU_ZhenweiPan`, Arm 1, **Tier L2**)
- **DOI**: `10.1038/s41467-020-20844-3` | **Journal**: *Nature Communications* (2021) | **Last Author**: `Pan Z` (Zhenwei Pan, HMU)
- **Title**: *The long noncoding RNA lncCIRBIL disrupts the nuclear translocation of Bclaf1 alleviating cardiac ischemia-reperfusion injury.*
- **Live Crossref Status**: `retracted=False | eoc=False | corr=False | updates=[]`
- **Workbook**: `41467_2020_20844_MOESM5_ESM.xlsx` (`<f>=0`, `creator='MM7692'`, `lastModBy='MM7692'`, created `2020-09-24T10:56:39Z`, modified `2020-11-26T08:31:11Z`)
- **Verified Cross-Figure Bit-for-Bit Control Duplications (`68` overlapping 4-cell high-dp blocks; `0` disclosure hits in PMC XML for `'same control'`, `'shared control'`, `'reused'`, `'re-used'`, `'same data'`, `'identical'`)**:
  1. **Cross-Model Control Relabeling (`WT` → `NC`) — `Fig. 4F` vs `Fig. 5F`**:
     - `fig4!Q17:Q25` (`Fig. 4F`, `WT` — transgenic mouse littermate control) == `fig5!Q17:Q25` (`Fig. 5F`, `NC` — AAV9-Cas9 partial knockout negative control): **9/9 consecutive values identical to 12–15 decimal places** (e.g., `2429.90476190476`, `1500.52380952381`, `2501.66666666667`, `2503.42857142857`).
     - `fig4!S17:S25` (`Fig. 4F`, `WT-IR`) == `fig5!S17:S25` (`Fig. 5F`, `NC-IR`): **9/9 consecutive values identical to 12–15 decimal places** (e.g., `3569.66666666667`, `3637.57142857143`, `3486.47619047619`).
  2. **Undisclosed Cross-Figure Control Reuse — `Fig. 1I` vs `Fig. 2F`**:
     - `fig1!Y27:Y35` (`Fig. 1I`, `WT`) == `fig2!N36:N44` (`Fig. 2F`, `WT`): **9/9 consecutive values identical** (`2260.90476190476`, `2254.04761904762`, `2270.28571428571`, …).
     - `fig1!AA27:AA35` (`Fig. 1I`, `WT-IR`) == `fig2!P36:P44` (`Fig. 2F`, `WT-IR`): **9/9 consecutive values identical** (`3528.71428571429`, `3453.14285714286`, `3835.14285714286`, …).
     - `fig1!AA49:AA57` == `fig2!P60:P68`: **9/9 consecutive values identical**.
  3. **Undisclosed Supplementary Control Reuse — `sfig4E` vs `sfig5A`**:
     - `sfig4!B57:B67` (`sfig4E`, `NC` vs `CIRBIL-OE`) == `sfig6!B2:B12` (`sfig5A`, `NC` vs `CIRBIL-SI`): **11/11 consecutive values identical** (`1.92887546377541`, `0.975125626549327`, `2.28986095878738`, …).
- **Fair Attribution**: Classified conservatively as **Tier L2** (undisclosed cross-figure control reuse and relabeling of `WT`/`WT-IR` transgenic controls as `NC`/`NC-IR` AAV9-Cas9 negative controls), **NOT** L1 synthetic fabrication. Underlying values exhibit realistic biological variance.

---

## 3. Notable False Positives Rejected by Raw-OOXML Autopsy (`0.0% FP Gate`)

All `25` Arm-2 triage-flagged Excel papers (`CMU1`: 10, `JLU1`: 8, `HMU2`: 7) were cleared as benign after raw-OOXML header and formula inspection:
- **`PMC11814266` (JLU1, *Sci Rep* 2025)**: `keyboard_walk_decimal` (`.67` ending) fired on 3-rater averages of integer scores (`'1.00, 1.33, 1.67...'`) → benign arithmetic.
- **`PMC12015331` (CMU1, *Sci Rep* 2025)**: `AR_SCORE` merges `AR_POLYA_SCORE`/`AR_CAPTURE_SCORE`; GO enrichment BH `pvalue`/`p.adjust`/`qvalue` tail lock.
- **`PMC11467427` (JLU1, *Sci Rep* 2024)** & **`PMC10838437` (HMU2, *Cardiovasc Diabetol* 2024)**: Two-Sample Mendelian Randomization reusing the same exposure SNP instrument columns (`beta.exposure`, `eaf.exposure`, `F`) across outcome tables.
- **`PMC10959922` (CMU1)**, **`PMC12092795` (JLU1)**, **`PMC13681949` (HMU2)**, **`PMC13782063` (HMU2)**: Standard DAVID / Monocle / clusterProfiler / KEGG Benjamini–Hochberg adjusted p-value columns (`enrichmentScore == NES` and tied `padj`/`qvalue`).
- **`PMC11312373` (HMU2, *BMC Public Health* 2024)**: Actuarial life-table scaling (`IRao = HR_Qi × qx`, exact `r = 1.0`).
- **`PMC9925750` (CMU1, *Sci Rep* 2023)**: Single 4-cell probability block duplicated across comparison tabs (`f_tags=246`).
- **`PMC12015256` (JLU1, *Sci Rep* 2025)**: MR summary `egger_intercept`/`Q_MR_Egger` repeated across 4 MR methods for the same exposure–outcome pair.

---

## 4. Deliverables

- [cluster_C196_report.md](file:///d:/coding/论文审查/reports/cluster_C196_zhenweipan_ne3/cluster_C196_report.md)
- [cluster_C196_report.html](file:///d:/coding/论文审查/reports/cluster_C196_zhenweipan_ne3/cluster_C196_report.html)
- [verified_new_hits.csv](file:///d:/coding/论文审查/reports/cluster_C196_zhenweipan_ne3/verified_new_hits.csv)
- [per_hub_stats.csv](file:///d:/coding/论文审查/reports/cluster_C196_zhenweipan_ne3/per_hub_stats.csv)
- [cluster_C196_summary.json](file:///d:/coding/论文审查/reports/cluster_C196_zhenweipan_ne3/cluster_C196_summary.json)
