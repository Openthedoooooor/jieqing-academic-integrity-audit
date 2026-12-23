# Cluster C149 — *Nature Communications* 2025–2026 Fresh 4-Domain Source Data Mega-Sweep

> **100% Global Exclusive** (`doi_overlap == 0` vs `master` 1,211 rows, `audit.science` 5,994 rows, and all prior local+R2 `cluster_C*` reports; `37,629` excluded DOIs / `27,605` PMIDs / `12,706` PMCIDs).
> **0.0% FP Raw-Evidence Verified** on R2 (`max 8 threads`, raw OOXML `<f>` tags, `xl/comments*.xml`, `docProps/core.xml`, `.zip/.rar` unpacked, live Crossref retraction/errata check).

## Executive Summary

| Metric | Value |
|---|---|
| Total fresh papers audited | **180** (`45` × 4 domains, 100% 2026 *Nature Communications*) |
| Total unpacked workbooks parsed | **344** `.xlsx`/`.xls` files |
| Raw automated triage candidates (`score > 0`) | `144 / 180` (filtered strictly via 10 FP traps) |
| **Verified `L1` (Hard Data Fabrication)** | **1 / 180 (`0.56%`)** |
| **Verified `L2` (Secondary / Carry-Forward Defect)** | **1 / 180 (`0.56%`)** |
| **100% CLEAN Papers** | **178 / 180 (`98.89%`)** |
| Global Overlap (`master` + `audit.science` + prior `C*`) | **`0` DOIs / `0` PMIDs / `0` PMCIDs** |

## Exact Per-Domain Denominators & Clean Rates

| Domain | Papers | Workbooks | Hospital | Campus | L1 | L2 | CLEAN | Clean % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Oncology / Cancer Biology | 45 | 77 | 24 | 21 | 0 | 1 | 44 | 97.78% |
| Immunology / Microbiology / Infection | 45 | 86 | 11 | 34 | 1 | 0 | 44 | 97.78% |
| Metabolism / Cardiovascular / Endocrinology | 45 | 66 | 16 | 29 | 0 | 0 | 45 | 100.00% |
| Neuroscience / Stem Cell / Aging | 45 | 115 | 13 | 32 | 0 | 0 | 45 | 100.00% |
| **Total (All 4 Domains)** | **180** | **344** | **64** | **116** | **1** | **1** | **178** | **98.89%** |

## Campus vs Hospital Comparison

| Setting | Papers | L1 Hits | L1 Rate | L2 Hits | CLEAN | Clean % |
|---|---:|---:|---:|---:|---:|---:|
| **Hospital** | 64 | 1 | **1.56%** | 0 | 63 | 98.44% |
| **Campus** | 116 | 0 | **0.00%** | 1 | 115 | 99.14% |

## Verified Findings (100% Unretracted, Zero Errata)

### `L1` — `10.1038/s41467-026-74400-6` (Immunology / Hospital / Global Exclusive)
- **PI**: Shaochong Zhang (Corresponding / Last Author)
- **Institution**: Shenzhen Eye Hospital, Shenzhen Eye Medical Center
- **Published**: 2026-06-27 (*Nature Communications*; Crossref `updated-by: None`, unretracted)
- **Artifact**: `The relevant raw data.xlsx` (`formulas = 0` across all 13 sheets; `<dc:creator>冯路迦</dc:creator>`, `<cp:lastModifiedBy>wenyw314</cp:lastModifiedBy>`)
- **Finding**: **6-Panel Systemic Zero-Formula Decimal-Tail-Locked Fabrication (`p < 10^-100`)** inside `Figure 4` comparing `RDY+water` vs `RDY+NMN`:
  - **`Figure 4a` (NAD, `ng/ml`, `R4` vs `R5`, `n=8`)**: `[+1.0, +1.0, +1.0, +2.0, +1.0, +1.0, +2.0, +2.0]` — 8/8 exact 2-dp fractional tails preserved (`.02/.62/.97/.17/.07/.17/.37/.12`).
  - **`Figure 4b` (GSH, `umol/L`, `R11` vs `R12`, `n=8`)**: `[+1.0, +0.3, +0.5, +0.4, +1.0, +0.3, -0.4, +0.6]` — 8/8 exact **8-decimal-place** tails preserved (`.x2852595`, `.x4330475`, `.x155396`, `.x1933235`, `.x5478105`, `.x0492225`, `.x701364`, `.x981957`).
  - **`Figure 4c` (ATP, `nmol/mg protein`, `R18` vs `R19`, `n=10`)**: `[-0.1, +0.1, -0.1, -0.1, -0.01, 0.0, 0.0, +0.1, -0.1, 0.0]` — 10/10 exact **9-decimal-place** tails preserved.
  - **`Figure 4d` (OCR, `pmol/min/μg protein`, `R25` vs `R26`, `n=10`)**: `[+3.0, 0.0, 0.0, +1.0, +3.0, 0.0, 0.0, +2.0, 0.0, 0.0]` — 4/10 exact integer shifts preserving 7 dp; 6/10 bit-identical.
  - **`Figure 4e` (Low MMP ratio `%`, `R32` vs `R33`, `n=10`)**: `[-1.0, -2.0, -1.0, -1.0, -1.0, -2.0, -3.0, +2.0, +1.0, -1.0]` — 10/10 exact integer shifts preserving 3 dp.
  - **`Figure 4f` (ROS MFI fold change, `R39` vs `R40`, `n=10`)**: Keystroke digit-insertion leak on Parameters 4 & 7: `1.072859745` → **`0.9872859745`** and `1.072859745` → **`0.8972859745`** (author manually typed `0.98` and `0.89` before the copied 8-digit tail `72859745`).

### `L2` — `10.1038/s41467-026-78085-9` (Oncology / Campus / Global Exclusive)
- **PI**: Xiaorui Wang (Corresponding / Last Author)
- **Institution**: Guangdong Provincial Key Laboratory of Construction and Detection in Tissue Engineering
- **Published**: 2026-09-24 (*Nature Communications*; Crossref `updated-by: None`, unretracted)
- **Artifact**: `41467_2026_78085_MOESM4_ESM.xlsx`, sheet `Supplementary Figure 10` (`Fig 10c` relative body weight `%`)
- **Finding**: **11 of 12 mice** across all 4 arms (`PBS`, `Cisplatin`, `PtD`, `PtD-Chol`) carry **bit-identical 5-decimal values** between Day 7 (`R26`) and Day 8 (`R27`); only mouse #10 changed (`98.47716 -> 102.53807`). Conservatively graded `L2`.

## Raw 12-Detector Triage Counts & Zero-FP Rejections

Raw automated triggers before manual Zero-FP filtering: `exact_clones=97`, `decimal_tail_offsets=13`, `constant_offsets=1`, `constant_ratio_affine=42`, `midpoints=36`, `keyboard_walks=90`, `patient_row_clones=23`, `drag_fill_rows=2`, `formula_hits=1`, `comment_hits=0`, `imagej_mismatches=0`, `double_upload_diffs=1`.

Major benign FP traps rejected during manual raw-XML verification:
- Shared control baselines (`10.1038/s41467-026-77380-9` `FIgure7L`, `10.1038/s41467-026-75589-2` `supp Fig. 9`) — Trap #1
- Instrument quantization / repeating fractions `k/3, k/6, k/15, k/30, k/90` & blank subtraction `k - 11/14` (`71798-x`, `77756-x`, `70536-7`, `76175-2`, `75589-2` `S13`) — Trap #4
- 2D image pixel matrix quantization (`10.1038/s41467-026-75356-3` `Figure 3H`) — Trap #4
- Algebraic CI identity `95% CI upper - Mean diff = const` (`10.1038/s41467-026-78051-5`) — Trap #5
- Uniform x-axis grid `=B4+0.025` (`10.1038/s41467-026-77707-6`) — Trap #6
- Duplicate catalog/patient IDs (`74964-3`, `73786-7`) — Non-fraudulent duplicate rows
