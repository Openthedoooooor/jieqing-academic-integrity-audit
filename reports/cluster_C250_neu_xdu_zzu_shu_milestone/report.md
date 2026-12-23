# Milestone Cluster C250 — 4-Campus Stratified Source Data Excel Benchmark

- **Date**: 2026-12-21
- **Compute**: R2 (`104 CPUs, 503 GiB RAM`), zero heavy CPU locally
- **Design**: Zero-pre-subtraction stratified benchmark across 4 regional tech/comprehensive campuses (*Nature Communications* / *Communications* OA family with direct `.xlsx` Source Data)
- **Hardened Adversarial Guardrails (`SKILL.md` §5)**:
  - API-only `(DOI ↔ PMID ↔ Title)` verification via PubMed `esummary` & Crossref (zero memory typing; all hits verified `retracted=False`, `erratum=False`).
  - Dual formula reporting: **`workbook_total_formulas`** AND **`target_range_formulas`** separately.
  - Verbatim sheet row/column header text quoted alongside exact cell coordinates.
  - All 11 Benign FP Traps ruled out (including Trap #11 & precision-aware rounding checks).
  - Visual verification of physical curve/spectra hits rendered at high resolution and inspected via `read_file`.
  - Calibrated investigation priority tiers (`PRIORITY_INVESTIGATION [L1]` vs `QUALIFIED_PASTE_OR_MINOR [L2]`).

## 1. Per-Campus Clean Denominators (`N=71` Papers, `70` Unique Normalized PIs, `111` `.xlsx` Workbooks)

| Hub | Institution (Scope & Exclusions) | Years | Scanned | Unique PIs | `.xlsx` | New L1 | New L2 | Clean | Post-Hoc Overlap | New L1 % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `NEU_Shenyang` | Northeastern University (**Shenyang, China** — strictly excl. Boston/USA) | 2021–2026 | 17 | 16 | 32 | 0 | 1 | 15 | 1 (`PMC13728218`) | 0.00% |
| `XDU_Xian` | Xidian University (Xi'an) | 2022–2026 | 14 | 14 | 16 | 0 | 1 | 13 | 0 | 0.00% |
| `ZZU_Campus` | Zhengzhou University (Campus Chem/Mat/Eng — strictly excl. Yi Zhang & ZZU1 Hosp) | 2025–2026 | 20 | 20 | 36 | **2** | 0 | 18 | 0 | **10.00%** |
| `SHU_2025_26` | Shanghai University (**2025–2026 fresh cohort**) | 2025–2026 | 20 | 20 | 27 | 0 | 0 | 20 | 0 | 0.00% |
| **TOTAL** | **4-Campus Milestone Cohort (Zero Pre-Sub)** | 2021–2026 | **71** | **70** | **111** | **2** | **2** | **66** | **1** | **2.82%** |

> **Denominator transparency**: `NEU_Shenyang` (17/20) and `XDU_Xian` (14/20) exhausted all matching open-access *Nature Communications / Communications* articles with direct `.xlsx` Source Data available in EuropePMC (2019–2026) under strict ROR/affiliation filtering. `Hong-bin Sun` (`PMC13522509`) and `Hongbin Sun` (`PMC8548558`) in NEU normalize to the same PI (`16` unique PIs / `17` papers). Zero NEU Boston/USA papers, zero ZZU Yi Zhang papers, and zero ZZU1 Hospital papers entered the cohort. `PMC13728218` (`Ye Tian`, NEU, `PMID=42971974`) is tagged post-hoc as overlapping `live_unique_l1_papers_master.csv` while preserving the zero-pre-sub denominator.

## 2. Verified New Hits (`PRIORITY_INVESTIGATION [L1]`)

### Hit 1 — `PMC12254247` (`ZZU_Campus`, `Weihua Chen`, `last_author`)
- **Citation**: *Nature Communications* (2025) | `DOI: 10.1038/s41467-025-61603-6` | `PMID: 40645968` | `retracted=False`, `erratum=False`
- **Title**: *Locking-chain electrolyte additive enabling moisture-tolerant electrolytes for sodium-ion batteries*
- **File**: `41467_2025_61603_MOESM4_ESM.xlsx` (`n_sheets=77`)
- **Formula Separation**: `workbook_total_formulas = 3` (`Fig.1e`: 2, `Fig.2c`: 1) | **`target_range_formulas (Figure S48 K,L,O,P,AF,AG,AN,AO) = 0`**
- **Quantitative Findings (`Sheet: 'Figure S48'`)**:
  1. **`SYNTHETIC_SCALAR_AFFINE_SHIFT_OR_FORMULA` (exact `1.200000×` scaling)**:
     - Verbatim headers: `K3='Z’ (Ω)'`, `L3='–Z ’’ (Ω)'`, `L4='20-1'` vs `AN3='Z’ (Ω)'`, `AO3='–Z ’’ (Ω)'`, `AO4='D30-1'`.
     - Across all `n = 57` paired complex impedance points (`114` numbers): `Z'` ratio = `[1.1999997, 1.2000002]`, `–Z’’` ratio = `[1.1999956, 1.2000020]` (exact `1.200000×` within 5-dp rounding precision; `exact_eq = 0/57`).
  2. **`EXACT_1X_CLONE`**:
     - Verbatim headers: `O3='Z’ (Ω)'`, `P3='–Z ’’ (Ω)'`, `P4='30-1'` vs `AF3='Z’ (Ω)'`, `AG3='–Z ’’ (Ω)'`, `AG4='D40-1'`.
     - `57/57` exact match on `Z'` AND `57/57` exact match on `–Z’’` (`diff = 0.0`, `ratio = 1.0`).
- **Evidence**: [PMC12254247_FigS48_Nyquist_EIS_1p2x_and_1x.jpg](file:///d:/coding/论文审查/reports/cluster_C250_neu_xdu_zzu_shu_milestone/evidence/PMC12254247_FigS48_Nyquist_EIS_1p2x_and_1x.jpg) (visually verified).

### Hit 2 — `PMC11850603` (`ZZU_Campus`, `Chongxin Shan`, `last_author`)
- **Citation**: *Nature Communications* (2025) | `DOI: 10.1038/s41467-025-57026-y` | `PMID: 39994188` | `retracted=False`, `erratum=False`
- **Title**: *Deviatoric stress-induced transition of self-trapped exciton emissions*
- **File**: `41467_2025_57026_MOESM3_ESM.xlsx` (`n_sheets=46`)
- **Formula Separation**: **`workbook_total_formulas = 0` | `target_range_formulas = 0`**
- **Quantitative Findings (4 distinct multi-pressure spectrum anomalies)**:
  1. **`Fig. S18` (`SYNTHETIC_SCALAR_AFFINE_SHIFT_OR_FORMULA`, Raman)**: `4.5 GPa` (`E`) vs `5.5 GPa` (`F`) shift = `-8306.32668` (`n=732/732`); `6.5 GPa` (`G`) vs `8.0 GPa` (`H`) shift = `-6855.22142` (`n=732/732`); `12.5 GPa` (`K`) vs `13.5 GPa` (`L`) shift = `-8644.91365` (`n=732/732`).
  2. **`Fig.3o` (`EXACT_1X_CLONE`, Normalized PL)**: `BF4='5st_1.49 GPa'` vs `BG4='5st_2.19 GPa'` — `2,343/2,343` exact match (`diff = 0.0`).
  3. **`Fig. 4a` vs `Fig. 5a` (`EXACT_1X_CLONE`, PL)**: `Fig. 4a!I` (`I2='PL'`, `I3='arb.units.'`, `I4='8.0 GPa'`) vs `Fig. 5a!B` (`B2='PL Intensity'`, `B3='counts'`, `B4='0.5 GPa × 10'`) — `2,386/2,386` exact match (`diff = 0.0`).
  4. **`Fig.S7` (`EXACT_1X_CLONE`, Absorbance)**: `Q4='13.6 GPa'` vs `R4='14.5 GPa'` — `15,525/15,525` exact match (`diff = 0.0`).
- **Evidence**: [PMC11850603_MultiPressure_Spectrum_Clones_and_Shift.jpg](file:///d:/coding/论文审查/reports/cluster_C250_neu_xdu_zzu_shu_milestone/evidence/PMC11850603_MultiPressure_Spectrum_Clones_and_Shift.jpg) (visually verified).

## 3. Qualified / Secondary Findings (`QUALIFIED_PASTE_OR_MINOR [L2]`)

- **`PMC10682047` (`XDU_Xian`, `Weidong Wang`, `co_corresponding`)** — *Nat Commun* 2023, `DOI: 10.1038/s41467-023-43664-7`, `PMID: 38012169`, `wb_formulas=0`, `target_range_formulas=0`. Sheet `Fig.6g` has unlabeled `(Time, Y)` pairs where `A,B == E,F` across `48,877/48,877` rows (`diff=0.0`). Because column headers are blank, accidental duplicate paste of the same trace cannot be ruled out; strictly graded `L2`.
- **`PMC13714256` (`NEU_Shenyang`, `Peng Zhang`, `co_corresponding`)** — *Nat Commun* 2026, `DOI: 10.1038/s41467-026-77648-0`, `PMID: 42946724`, `wb_formulas=0`, `target_range_formulas=0`. Sheets `FigureS6` and `FigureS7` contain identical `HNA`/`LiHNA` NMR columns (`65,536` rows, `diff=0.0`). Likely duplicate reference export; strictly graded `L2`.

## 4. Notable Benign FP Exclusions (Verified `CLEAN`)

- `PMC12783728` (`NEU_Shenyang`, Li Li): `Figure 2b` explicitly labeled `"Magnified XRD data of the selected region in Figure 2a"` (zoom-in).
- `PMC11985951` (`NEU_Shenyang`, Zhangrun Xu): `Fig. 2c` (`PS` UV-Vis DRS) re-plotted in `Suppl. Fig. 7a`.
- `PMC12929599` (`SHU_2025_26`, Jing Zhao): `Fig. 5b` (`HDs` Mean) reused across summary panels `Fig. 5c`, `Fig. S42`, `Fig. S44`.
- `PMC13493775` (`ZZU_Campus`, Xinliang Li): `Fig. 5` (`Charging`/`Discharging`) re-plotted in `Fig. S34`.
- `PMC12660734` (`SHU_2025_26`, Gang Wang): `Fig. 5h` (`As-deposited`/`After deformation`) re-plotted from `Fig. S18a4/b4`.
- `PMC13389051` (`XDU_Xian`, Chunfu Zhang): `Fig. 5a` (`MTFA`) == `Fig. S16` (`MTFA-20μL/mL`) same sample re-plot.
- `PMC13454133` (`SHU_2025_26`, Yanfeng Gao): `Figure S4` shifts (`10200`, `11200`) are standard Rietveld residual display offsets.
- `PMC13558628` (`NEU_Shenyang`, Teng Fei): `EXACT_MIDPOINT` hits are explicitly labeled `avg = (R1 + R2) / 2`.
