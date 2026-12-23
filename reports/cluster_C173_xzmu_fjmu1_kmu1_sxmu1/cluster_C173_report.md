# Cluster C173 Integrity Audit Report
**Serial-Hub Escalation: Xuzhou Medical University (`Cheng Xiao*` Ring-2 Collaborators & Key Lab of Anesthesiology/Neuroscience Ring-3) + 3 Unaudited Provincial Flagship Teaching Hospitals Ring-3 (FJMU1, KMU1, SXMU1)**

- **Date (UTC)**: 2026-12-20
- **Compute Server**: R2 (`104 CPUs`, `503 GiB RAM`, capped at `max 6 threads`, `~/audit_C173_xzmu_fjmu1_kmu1_sxmu1/`)
- **Harvesting**: Batched NCBI E-utilities (`esearch`/`efetch db=pmc`, polite `0.40s` backoff) + direct Springer-Nature / BMC / PLOS / eLife OA Source Data links (zero EuropePMC 503s).
- **Zero-Overlap Assertion**: `doi_overlap == 0`, `pmid_overlap == 0`, `pmcid_overlap == 0`, `internal_dups == 0` verified programmatically against **37,900 DOIs, 29,017 PMIDs, 18,838 PMCIDs** (C105, C113, C121, C128, C146, C156, C165, `live_unique_l1_papers_master.csv`, `audit.science` `findings_all_dedup.csv`, and R2 `C163`/`C165` manifests).
- **Detectors Applied**: Full 12-detector OOXML/BIFF8 Excel suite (`<f>` inspection, `.zip` unpacked, `docProps/core.xml`, `xl/comments*.xml`, `D1–D12` incl. `seeded_stream_affine`, `fractional_tail_null_scored`, `any_position_midpoint`, `adj.P.Val == P.Value` check) + closed-form clinical XML rules + body-only ICLAC v14 Table-1/2 (references stripped) + live PubMed `esummary` status check.

---

## Executive Summary

**Total Audited**: **126 unique OA papers** (**86 open-Excel papers**, **86 distinct PIs**, **170 parsed OOXML workbooks**) + **126 PMC XMLs**.  
**Verified New Hits**: **`0` L1 / `0` L2 (`0.0%` FP rate)** — **all 47 automated Excel alerts (`score >= 65`), 1 raw XML `HEp-2` regex hit, 1 `comments*.xml` hit, and 1 naive `1e-12` `adj.P.Val == P.Value` alert were inspected in raw OOXML/XML and cleanly rejected as benign.**

1. **Zero Guilt-by-Association Confirmed at XZMU**: Triggered by `Cheng Xiao*`'s `2/5 = 40.0%` serial L1 across C156 (*PLOS Biol* 2026, `PMC13432146`) and C165 (*Nat Commun* 2025, `PMC12084612`), we extracted all recurring co-authors/co-PIs (`Chunyi Zhou`, `Jun-Li Cao`, `Xiang-Ying Xu`, `Ya-Wei Ji`, `Su Liu`, `Chun Yang`, `Yong Niu`, `Jian-Jun Yang`) and audited:
   - **Arm 1a (`arm1a_xzmu_ring2`)**: **8 independent non-`Cheng-Xiao` OA Excel papers** (2023–2026 *Nat Commun* / *Commun Biol* / *Transl Psychiatry*, all involving `Jun-Li Cao`, strictly excluding `Cheng Xiao`): **`8/8 = 100.0% CLEAN`**. Zero `core.xml` provenance links to `Cheng Xiao` or `Xiangying Xu`.
   - **Arm 1b (`arm1b_xzmu_anes_r3`)**: **18 distinct primary-last PIs** (open-Excel; **21 XMLs**) in XZMU Key Lab of Anesthesiology / Neuroscience Ring-3: **`18/18 = 100.0% CLEAN`** (Excel) and **`21/21 = 100.0% CLEAN`** (XML).
2. **3 Unaudited Provincial Flagship Teaching Hospitals Ring-3 (2021–2026)**:
   - **First Affiliated Hospital of Fujian Medical University (福医大一附院)**: **`20/20 = 100.0% CLEAN`** (open-Excel, 20 distinct PIs; `35/35` XML).
   - **First Affiliated Hospital of Kunming Medical University (昆医大一附院)**: **`20/20 = 100.0% CLEAN`** (open-Excel, 20 distinct PIs; `32/32` XML).
   - **First Hospital of Shanxi Medical University (山医大一院)**: **`20/20 = 100.0% CLEAN`** (open-Excel, 20 distinct PIs; `30/30` XML).

> **Key Scientific Takeaway**: The high-severity serial duplication observed in `Cheng Xiao*` (`C156` + `C165`) appears **localized to that specific author pair / workflow** rather than reflecting systemic fabrication across `Jun-Li Cao`'s independent Ring-2 publications or the broader XZMU Anesthesiology/Neuroscience Ring-3 cohort.

---

## Exact Clean Denominators by Hub (`per_hub_stats.csv`)

| Hub ID | Institution | Era | XML Scanned | Open-Excel Papers | Distinct PIs (Excel) | Workbooks Parsed | Auto Flags (≥65) | L1 New | L2 New | Clean Rate (Excel) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `arm1a_xzmu_ring2` | Xuzhou Medical University (Ring-2 Non-`Cheng-Xiao`) | 2023–2026 | 8 | 8 | 8 | 12 | 3 | 0 | 0 | **8/8 (100.0%)** |
| `arm1b_xzmu_anes_r3` | Xuzhou Medical University (Anesthesiology/Neurosci Ring-3) | 2024–2026 | 21 | 18 | 18 | 23 | 11 | 0 | 0 | **18/18 (100.0%)** |
| `arm2_fjmu1` | First Affiliated Hospital of Fujian Med Univ (福医大一附院) | 2024–2026 | 35 | 20 | 20 | 35 | 12 | 0 | 0 | **20/20 (100.0%)** |
| `arm2_kmu1` | First Affiliated Hospital of Kunming Med Univ (昆医大一附院) | 2021–2026 | 32 | 20 | 20 | 54 | 9 | 0 | 0 | **20/20 (100.0%)** |
| `arm2_sxmu1` | First Hospital of Shanxi Med Univ (山医大一院) | 2021–2026 | 30 | 20 | 20 | 46 | 12 | 0 | 0 | **20/20 (100.0%)** |
| **TOTAL C173** | **5 Hubs** | **2021–2026** | **126** | **86** | **86** | **170** | **47** | **0** | **0** | **86/86 (100.0%)** |

---

## Arm 1a Roster — Independent Non-`Cheng-Xiao` Ring-2 Collaborator Papers

| PMCID | PMID | Year | Journal | Primary PI | Ring-2 Collaborator | Verdict |
|---|---|---:|---|---|---|---|
| `PMC12932675` | 41577990 | 2026 | *Communications Biology* | Zhou Wu | Jun-Li Cao | CLEAN |
| `PMC12534517` | 41107226 | 2025 | *Translational Psychiatry* | Yuan Han | Jun-Li Cao | CLEAN |
| `PMC11785782` | 39890921 | 2025 | *Communications Biology* | Mengqiao Cui | Jun-Li Cao | CLEAN |
| `PMC12134334` | 40461577 | 2025 | *Communications Biology* | Xiaodong Shi | Jun-Li Cao | CLEAN |
| `PMC11164890` | 38858350 | 2024 | *Nature Communications* | Hongxing Zhang | Jun-Li Cao | CLEAN |
| `PMC10404280` | 37543693 | 2023 | *Nature Communications* | Jun-Li Cao | Jun-Li Cao | CLEAN (adjudicated Trap #1/#4) |
| `PMC12326004` | 40764612 | 2025 | *Nature Communications* | Zhi-Qiang Pan | Jun-Li Cao | CLEAN |
| `PMC11760952` | 39856099 | 2025 | *Nature Communications* | Wuyang Wang | Jun-Li Cao | CLEAN (`HEp-2` in ref #44 only) |

---

## Key Zero-FP Adjudications (Top Automated Signals Rejected After Raw-OOXML Inspection)

| PMCID | Hub | Signal | Raw Evidence & Benign Rejection Reason |
|---|---|---|---|
| `PMC10404280` | `arm1a_xzmu_ring2` | D1 cross-sheet clone (`Fig 1k` vs `S Fig 12d`) + D4/D5 `Fig 3` | `Fig 1k` `CCI-Ided` (`n=28` units) is replotted as the reference `NAc-ensemble` group in `S Fig 12d` vs `NAc-ensemble-D2` (Trap #1); `Fig 3` PWT values are standard von Frey filament step sizes (Trap #4). |
| `PMC13315944` | `arm1b_xzmu_anes_r3` | D2 decimal-tail lock (19 flags) | `k/3` integer-score means (`.333333` / `.666667`) in AWR visceral pain scoring (Trap #4). |
| `PMC11297946` | `arm1b_xzmu_anes_r3` | D2 decimal-tail lock (122 flags) | `k/30` avoidance rate percentages (`83.33333333 = 25/30`, `66.66666667 = 20/30`; Trap #4). |
| `PMC12996399` | `arm1b_xzmu_anes_r3` | D1 exact clone `Fig S3 F vs J` | Shared x-axis covariate `La (μg/g)` plotted against `TG`, `LDL-C`, and `AST` for identical samples `C1..` (Trap #1). |
| `PMC13809624` | `arm1b_xzmu_anes_r3` | D1 exact clone `Fig 7/8` | Identical `Time(s)` axis columns (`0, 0.1, 0.2...` and `k/299`; Trap #1). |
| `PMC11587673` | `arm1b_xzmu_anes_r3` | D3 constant ratio | KEGG `GeneRatio = Count/73` and `BgRatio = Bg/9070` (Trap #3). |
| `PMC12381201` | `arm1b_xzmu_anes_r3` | D4 midpoint | Cross-column ELISA `OD450` random 4dp coincidences across distinct antigens (not within-triplicate synthesis). |
| `PMC11001948` | `arm2_sxmu1` | D1 exact clone `Animal datas` / `Intestinal mucosa` | Taxonomic hierarchy identity: `c_Bacteroidia == o_Bacteroidales` and `f_Bacteroidaceae == g_Bacteroides`. |
| `PMC12817541` | `arm2_sxmu1` | D4 midpoint `Table S3` + D5 `Table S9` | `Mean difference = avg(Lower CI, Upper CI)` identity; `Table S9` sensitivity/specificity quantized on `n=30`. |
| `PMC10105544` | `arm2_kmu1` | D1 cross-sheet clone `MATH/MSI/TMB` | Shared gene `Expression` column aligned to identical TCGA sample IDs. |
| `PMC11876361` | `arm2_fjmu1` | `adj.P.Val == P.Value` (naive `1e-12` tol) | Distinct tiny p-values (`1.76e-158` vs `3.31e-154`, `4.96e-142` vs `2.77e-138`) genuinely BH-adjusted; caught by raw inspection. |
| `PMC12827458` | `arm2_fjmu1` | `xl/comments1.xml` | Benign Chinese vendor oligo/plasmid order template tooltip (`基因名称不要超过35个字符...`). |
| `PMC11760952` | `arm1a_xzmu_ring2` | ICLAC v14 `HEp-2` regex | Appears solely inside Reference #44 (*Tabuchi et al., JBC 2000*); **0** body-text ICLAC v14 Table-1 hits across all 126 XMLs. |
| `PMC13843204` | `arm2_fjmu1` | D4 midpoint `Supplementary File 1g` | `Effect size = avg(LCI, UCI)` symmetric 95% confidence interval identity. |
| `PMC12696055` | `arm2_fjmu1` | D2 decimal-tail lock | 1-decimal-place TMT proteomics intensities (chance `.x` tail match ~5%). |
| `PMC11251194` | `arm2_fjmu1` | D5 keyboard walk + D4 midpoint | Base-editing near-zero `0.00–0.10%` background values and random 2dp coincidences. |

---

## Deliverables
- `verified_new_hits.csv` (schema header only — 0 verified L1/L2, 0% FP)
- `per_hub_stats.csv` (exact clean denominators)
- `cluster_C173_summary.json` (full structured metadata + zero-overlap assertions + adjudication log)
- `cluster_C173_report.md` (this file)
- `cluster_C173_report.html` (standalone zero-CDN report)
