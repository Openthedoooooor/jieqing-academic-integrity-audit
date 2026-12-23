# RT-07 Independent Red Team Report: Un-Red-Teamed Source Data Excel Shard 7

**Total Papers Audited**: `90` (all 2026 *Nature Communications*, OA)  
**Raw Workbooks Verified on R1**: `90/90` (16 cached on R1 + 74 legally downloaded via official Nature/Springer OA links)  
**Live Notice Check**: Crossref (`84/90 OK`), PubMed (`89/90 OK`), Nature.com HTML banner (`90/90 checked`) → **`0` retracted**, **`1` Author Correction** (`10.1038/s41467-026-70966-3`)

## 1. Verdict Breakdown

| Verdict | Count | % |
|---|---:|---:|
| `CONFIRMED_PRIORITY_L1` | 81 | 90.0% |
| `QUALIFIED_L1_ALT_POSSIBLE` | 9 | 10.0% |

## 2. Critical Red Team Findings & Systemic Methodology Flaws

1. **Widespread `"0 formulas"` Metadata Understatement (FP-1 Audit)**:
   - **`27/90` (`30.0%`)** workbooks contain live `<f>` formulas somewhere inside the OOXML archive (e.g., `76427-1`: 9,462; `73187-w`: 6,030; `76756-1`: 2,711; `77923-0`: 1,189; `76975-6`: 892; `76664-4`: 722; `75012-w`: 622).
   - **`11`** cluster briefs claimed `"0 formulas"` / `"<f>=0"` / `"零公式"` even though `workbook_total_formulas > 0`.
   - On **26/27**, the formulas reside on non-target sheets or are benign `AVERAGE`/`STDEV`/`TTEST`/`SUM`/`A4+5` summary cells outside the raw data block. However, **`10.1038/s41467-026-76756-1`** (`Figure 3J`, `figure4A`, `figure6E`) contains live ratio formulas (`AG3=L3/AD3`, `X3=L3/O3`, etc.) and is downgraded to `QUALIFIED_L1_ALT_POSSIBLE` pending direct cell-level verification of `Figure 6.xlsx::figure6E` Col K vs Col L.
2. **Live Author Correction Caveat (FP-9)**:
   - **`10.1038/s41467-026-70966-3`** has a live **Author Correction** (`10.1038/s41467-026-77176-x`, PMID `42637784`, 2026-08-24) addressing other panels (`Fig 5a/5b`, `Supp Fig 4f/4g` per cluster dossier). Raw `MOESM5_ESM.xlsx::Fig. 4` (`<f>=0`) still contains the exact residual claimed values (`E16=2.54885`, `B18=2.122165`, `E23=2.12216`).
3. **Dual Mainland China / Singapore Corresponding Authorship (FP-10)**:
   - **`10.1038/s41467-026-73512-3`**: Last/co-corresponding author is **Qianqian Ni** (`qqian.ni@nus.edu.sg`, **National University of Singapore**), alongside Mainland China co-corresponding author **Mengyao Zhao** (`myzhao@fudan.edu.cn`, **Fudan University**). Downgraded to `QUALIFIED_L1_ALT_POSSIBLE` with explicit dual-affiliation flag.
4. **7 Claims Requiring Targeted Re-Verification Beyond Generic Column Scanner**:
   - `10.1038/s41467-026-70729-0`: Row-level/correlation-reordering claim (Fig4L/5D/5K); raw MOESM5 workbook present (<f>=0) on R1; requires permutation-order re-audit.
   - `10.1038/s41467-026-71198-1`: Cross-panel single-arm densitometry claim (5/6 6-dp floats); raw MOESM3 workbook present (<f>=0) on R1; single-sheet layout needs targeted range scan.
   - `10.1038/s41467-026-74048-2`: Fig 3 CSE overexpression R109:R114 vs ADAMTS4/VERSICAN R44:R49 claim; raw MOESM4 workbook present (<f>=0) on R1; sheet name mismatch prevented auto-hit.
   - `10.1038/s41467-026-74682-w`: MOESM21 downloaded on R1 (workbook_total_formulas=9, Fig.3 sheet formulas=0); sawtooth alternating +-0.1 progression claim requires dedicated pattern check.
   - `10.1038/s41467-026-74774-7`: Cross-assay affine lock claim (17 pairs, openpyxl); raw MOESM4 workbook present (<f>=0, 16 sheets) on R1; affine-pair check needed across sheets.
   - `10.1038/s41467-026-75498-4`: Legacy .xls format (MOESM3/4/5_ESM.xls); xlrd loaded with no errors; Fig 2h Col C vs Col G 7-sig-fig claim requires dedicated .xls sheet-offset check.
   - `10.1038/s41467-026-78781-6`: Fig5P mDDR2-Ecto vs hMXRA8-Ecto claim (9/15 exact); raw workbooks present (<f>=0) on R1; 3-col block layout missed by col>=5 auto-threshold.

## 3. Cleanest Verified Examples Reproduced Directly from Raw OOXML
- `10.1038/s41467-026-76079-1`: `41467_2026_76079_MOESM7_ESM.xlsx::Figure 3 ` (`<f>=0`), `E9:E13 / D9:D13` = exact `0.840969634` across 5/5 wells, plus internal duplicate `D10==D13` (`0.771777802`) and `E10==E13` (`0.649041696`).
- `10.1038/s41467-026-77826-0`: `41467_2026_77826_MOESM6_ESM.xlsx::Fig. 3l` (`<f>=0`), `F63:F67 - E3:E7` = exact `-0.231142` across 5/5 consecutive 6-dp floats.
- `10.1038/s41467-026-75772-5`: `Source Data 2-main figure.xlsx::Fig.3e` (`sheet_formulas=252` benign `AVERAGE`/`%`, `raw_triplet_cell_formulas=0`), symmetric `[M, M-d, M+d]` triplets reproduced.
- `10.1038/s41467-026-70966-3`: `41467_2026_70966_MOESM5_ESM.xlsx::Fig. 4` (`<f>=0`), residual values `E16=2.54885`, `B18=2.122165`, `E23=2.12216` still present post-Author Correction.

## 4. Deliverables
- `verdicts.json` (90 standardized per-DOI verdicts with formula counts, notice checks, and FP trap flags)
- `summary.json` (machine-readable roll-up statistics)
- `redteam_report.md` (this report)
