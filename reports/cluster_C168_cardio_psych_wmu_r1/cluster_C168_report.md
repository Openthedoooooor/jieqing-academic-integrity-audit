# Cluster C168 Audit Report — WMU Eye Ring-1 Escalation + National Top-2 Cardiovascular & Psychiatry Flagship Benchmarks

- **Date**: `2026-12-20`
- **Compute Host**: **R2** (`104` CPUs, `503 GiB` RAM; capped at `max 6 threads`, `~/audit_C168_cardio_psych/`)
- **Exclusion Hygiene**: `38,056` DOIs, `28,660` PMIDs, `13,250` PMCIDs (merged from C161 `global_exclusions.json`, C161 manifest, `live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, explicit C161 seed `PMID 41402528 / PMC12823404`, and C78 Anzhen hits `PMID 42236713` & `PMID 40670375`).
- **Programmatic Overlap Assertion**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0`.
- **Verification Gate**: `0.0%` false-positive rate (every candidate verified against raw OOXML cells, full-text XML, and live PubMed `esummary` + Crossref `updated-by`).

---

## 1. Executive Summary

Across **154 non-overlapping open-access PMC papers** (**43 valid Excel Source Data papers**, **167 parsed workbooks**, **154 full-text OA XMLs**):

- **0 new `L1` Excel fabrications** (`43/43 = 100.0%` Excel CLEAN across all 6 C168 hubs!).
- **2 new verified unretracted `L2` findings** (zero errata/retractions live verified):
  1. **`ICLAC v14 Table-1 (L2, middle co-author)` — `Jianzhong Su` Ring-1**: `PMC11842415` / `PMID 38980592` (`10.1007/s11010-024-05067-0`, *Molecular and Cellular Biochemistry* 2024; corr/last author: `Xiaoyin Ma`). Uses undisclosed **`MUM-2C` (`ICLAC-00504`, actually `OCM-1 / M14` skin melanoma)** across in vitro proliferation/colony/EdU/CHX/MG132/IP assays and **in vivo subretinal nude-mouse xenograft tumorigenesis** (`Fig. 4`, `Fig. 8`).
  2. **`Closed-Form Clinical XML (L2, corresponding_last)` — `SMHC_SJTU` Ring-3**: `PMC13151348` / `PMID 41904527` (`10.1186/s12888-026-07972-8`, *BMC Psychiatry* 2026; corr/last author: `Enzhao Cong`, co-corr: `Jianhua Chen`). Table 3 (`Gender` row) reports `b = 0.10, SE = 0.12, exp(B) = 1.01, p = 0.93`. Exact `exp(0.10) = 1.105` (`p = 0.405`), whereas `b = 0.01` gives **`exp(0.01) = 1.010`** and **`p = 0.9336`** — an unambiguous digit-transposition reporting typo (`0.01 -> 0.10`).

---

## 2. Exact Per-Hub Denominators (`per_hub_stats.csv`)

| Arm | Hub / Center | PMC Cand. | Excl. | XMLs Audited | Valid Excel Papers | Parsed Workbooks | Source-Data Rate | Excel `L1` | Excel `L2` | XML `L2` | ICLAC `L2` | Excel Clean % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Arm 1 (Ring-1) | **Jianzhong Su (苏建忠, WMU Eye)** | 70 | 1 | 67 | 10 | 122 | 14.9% | 0 | 0 | 0 | **1** *(mid)* | **100.0%** |
| Arm 1 (Ring-1) | **Yunlong Ma (马云龙, WMU Eye)** | 9 | 0 | 7 | 1 | 1 | 14.3% | 0 | 0 | 0 | 0 | **100.0%** |
| Arm 2 (Cardio R3) | **Fuwai Hospital, CAMS & PUMC** | 211 | 3 | 20 | 11 | 35 | 55.0% | 0 | 0 | 0 | 0 | **100.0%** |
| Arm 2 (Cardio R3) | **Beijing Anzhen Hospital, CCMU** *(excl. C78)* | 177 | 4 | 20 | 12 | 43 | 60.0% | 0 | 0 | 0 | 0 | **100.0%** |
| Arm 3 (Psych R3) | **Peking Univ Sixth Hospital** | 162 | 3 | 20 | 5 | 6 | 25.0% | 0 | 0 | 0 | 0 | **100.0%** |
| Arm 3 (Psych R3) | **Shanghai Mental Health Center, SJTU** | 175 | 1 | 20 | 4 | 15 | 20.0% | 0 | 0 | **1** | 0 | **100.0%** |
| **TOTAL** | **Cluster C168** | **804** | **12** | **154** | **43** | **167** | **27.9%** | **0** | **0** | **1** | **1** | **100.0%** |

---

## 3. Ring-1 Escalation Assessment: `Jianzhong Su*` & `Yunlong Ma*`

- **Triggering Seed (Excluded)**: *Nature Aging* 2025 (`PMID 41402528` / `PMC12823404` / `10.1038/s43587-025-01027-5`), `38/38` exact `-1.000000000` decimal-tail-locked XGBoost offset (`p ≈ 10^-152`).
- **Broader Non-Seed OA Audit (2020–2026)**:
  - `Jianzhong Su`: **67 XMLs**, **10 Excel papers**, **122 parsed workbooks** → **0 `L1`, 0 `L2` Excel** (`100.0%` Excel clean). `1` middle-author ICLAC Table-1 `L2` (`MUM-2C`, `PMID 38980592`).
  - `Yunlong Ma`: **7 XMLs**, **1 Excel paper**, **1 parsed workbook** → **0 `L1`, 0 `L2`** (`100.0%` clean).
- **Conclusion**: Zero evidence of systemic Source Data Excel fabrication across their non-seed OA corpus. The *Nature Aging* 2025 XGBoost `-1.000000000` offset currently stands as an **isolated `L1` anomaly** within their audited open-access record.

---

## 4. National Flagship Specialty Comparison (Cross-Cluster Reference)

- **Cardiovascular Top-2 (C168 Ring-3, excl. C78)**: `23/40` (`57.5%`) Source-Data availability, **`23/23` (`100.0%`) Excel CLEAN**, `0` closed-form XML `L2`, `0` ICLAC `L2`.
  - Contextualizing C78: Beijing Anzhen had `1 L1 + 1 L2` in C78 (`PMID 42236713`, `PMID 40670375`); adding `12` fresh distinct-PI Excel papers in C168 yielded **0 additional L1/L2**, confirming strong underlying cohort integrity.
- **Psychiatry Top-2 (C168 Ring-3)**: Only **`9/40` (`22.5%`)** Source-Data availability (much lower mandatory-Excel share than Cardiology/Ophthalmology), **`9/9` (`100.0%`) Excel CLEAN**, **`1` closed-form XML `L2`** (`PMC13151348`, `SMHC_SJTU`).
- **Ophthalmology Top-3 (C161 Ref)**: `ZOC` (`95.0%` clean, `0 L1 / 1 L2 Excel / 1 L2 XML`), `WMU Eye` (`93.8%` clean, `1 L1`), `Beijing Tongren` (`100.0%` clean, `0/6`).

---

## 5. False Positives Explicitly Rejected (0% FP Gate)

All `27` raw `score > 0` Excel alerts were inspected directly in raw OOXML and **100% of Excel alerts were rejected as benign**:
- **Tiny-magnitude 16S/metagenomic abundances (`top_2dp = '00'`)**: `PMC10623719` (`Yunlong Ma`, `190–227/259` rows), `PMC13772513` (`Fuwai`, `57–64/105` rows).
- **Constant ChIP-seq background floor**: `PMC8298514` (`Jianzhong Su`, `0.127590660714286` zero-read floor).
- **Mathematical / unit-conversion identities**: `PMC11033280` (`Fuwai`, `k = ln(2) = 0.69314718` log2FC→lnFC), `PMC10616295` (`SMHC`, `vGlu1+ + GAD67+ = 100%`), `PMC8873499` (`Jianzhong Su`, `n_wt + n_altered = 91`), `PMC13462604` (`Jianzhong Su`, raw vs normalized PCC).
- **Shared reference/sensitivity/MR-IV columns**: `PMC10293239` (`Jianzhong Su`), `PMC13755407` (`SMHC`), `PMC12824221` (`Fuwai`), `PMC11921240` (`Anzhen`), `PMC11322650` (`Anzhen`, monotypic `Verrucomicrobiae`/`Verrucomicrobiales`), `PMC13642958` (`PKU Sixth`).
- **Integer coordinates**: `PMC12963401` (`PKU Sixth`, MNI `X/Y/Z` coordinates).
