# Cluster C187 Report — M25 High-Title Ring-1 Escalations & 3 Provincial Flagship Hospitals Ring-3

## Executive Summary
- **Server / Execution**: R2 (`~/audit_C187_m25r1_hosp3/`, `max_workers=6`). Compact deliverables synced to local (<500 KB).
- **Zero-Overlap Shield**: Merged `153` prior manifests/ledgers (`78,538` DOIs, `83,300` PMIDs, `42,887` PMCIDs; explicit M25 seeds `PMC13503898` and `PMC11655884` excluded). **Verified `0/0/0/0` overlap** (`doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`, `arm1_vs_arm2_overlap=0`).
- **Scope Scanned**: **`487` unique OA papers** (**`60` open-Excel papers**, **`427` workbooks**):
  - **Arm 1 (M25 Ring-1 Escalations, 2019–2026)**: `434` non-seed OA papers (`7` Excel papers / `177` workbooks; `427` XML-only papers scanned for closed-form clinical XML + ICLAC v14 Table-1).
  - **Arm 2 (3 Provincial Flagship Hospitals Ring-3, 2022–2026)**: `53` distinct primary-last PIs with open Excel Source Data (`250` workbooks): **`JS1H` `20/20`**, **`SAHZU` `20/20`**, **`GXMU1` `13/20`** (exhaustive over 2022–2026 EuropePMC Springer/Nature/BMC OA pool).
- **Verified Findings (0.0% FP Gate)**:
  - **`1` Verified Unretracted Smoking-Gun L1**: **`PMC11729894`** (*Nature Communications* 2025, `R3_JS1H`, PI: `Jianqing Wu`, `PMID 39805872`, `DOI 10.1038/s41467-025-56002-w`).
  - **`1` Minor Arithmetic/Reporting Discrepancy (`L2_MINOR`)**: **`PMC13339179`** (*Reviews in Cardiovascular Medicine* 2026, `R1_Fudan_JunboGe`, `last_author: Junbo Ge`).

## Per-Hub Denominators & Yields
| Hub | Arm | Years | Total Papers | Excel Papers | Workbooks | Raw Excel Alerts | Raw CF | Raw ICLAC | Verified L1 | Verified L2 Minor | L1 Rate (Excel) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_ZJU_FudiWang_JunxiaMin` | Arm1_M25_R1 | 2019-2026 | 82 | 4 | 172 | 103 | 0 | 6 | 0 | 0 | 0.0% |
| `R1_Fudan_JunboGe` | Arm1_M25_R1 | 2019-2026 | 352 | 3 | 5 | 20 | 4 | 10 | 0 | 1 | 0.0% |
| `R3_JS1H` | Arm2_Hosp3_R3 | 2022-2026 | 20 | 20 | 123 | 278 | 0 | 0 | **1** | 0 | **5.0%** |
| `R3_SAHZU` | Arm2_Hosp3_R3 | 2022-2026 | 20 | 20 | 102 | 6325 | 0 | 0 | 0 | 0 | 0.0% |
| `R3_GXMU1` | Arm2_Hosp3_R3 | 2022-2026 | 13 | 13 | 25 | 54 | 0 | 0 | 0 | 0 | 0.0% |
| **Total** | | | **487** | **60** | **427** | **6780** | **4** | **16** | **1** | **1** | **1.67%** |

## Standout Verified L1 Hit
### `PMC11729894` (`PMID 39805872`, `DOI 10.1038/s41467-025-56002-w`) — *Nature Communications* 2025 (Unretracted, 0 Errata)
- **Institution / Hub**: First Affiliated Hospital of Nanjing Medical University / Jiangsu Province Hospital (`R3_JS1H`)
- **Title**: *Increased SOAT2 expression in aged regulatory T cells is associated with altered cholesterol metabolism and reduced anti-tumor immunity*
- **Last Author**: `Jianqing Wu` (`Wu J`) | **Metadata**: `creator=最远心`, `lastModifiedBy=佳华 崔`, `<f> = 0` across all `120` sheets
- **File / Sheet**: `41467_2025_56002_MOESM4_ESM.xlsx` → **`S-Fig8D`**
- **4-Mode Manipulation Signature**:
  1. **100% Verbatim Copy (`E == G`)**: `Mice-Spleen (The Young)` equals `Mice-PBMC (The Young)` in **`75/75` rows** (15 genes × 5 mice) to 15 decimal places.
  2. **42.7% Verbatim Copy (`F == H`)**: `Mice-Spleen (The Old)` equals `Mice-PBMC (The Old)` in **`32/75` rows** to 15 decimal places.
  3. **Exact Hardcoded Multiplier (`H = 1.12 × F`)**: **`7` rows** (`ATF3` R05–R08, `FADS2` R09–R10, R12) exact to 14 decimal places.
  4. **Exact Integer/Fixed-Decimal Offsets (`H - F`) preserving all 12 trailing decimal digits**:
     - **`SOAT2` (Title Gene)**: R74 `3.930032633989 → 1.930032633989` (`-2.0`), R75 `4.248400121583 → 2.248400121583` (`-2.0`), R76 (`0.0`), R77 `6.772320361014 → 3.772320361014` (`-3.0`), R78 (`0.0`).
     - **`CD36`**: R59 (`-1.0`), R60 (`-2.0`), R61 (`-2.0`), R62 (`-2.0`), R63 (`-1.0`).
     - **`ABCG5`**: R55 (`+0.4`), R58 (`+0.4`); **`ApoE`**: R70 (`-0.25`), R73 (`+0.2`); **`S100A11`**: R41 (`-0.1`), R43 (`+0.4`); **`ABCG1`**: R44 (`+0.02`), R45 (`+0.3`), R48 (`-0.09`); **`LDLR`**: R51 (`-0.2`); **`ABCG8`**: R67 (`+0.2`); **`LXRβ`**: R25 (`-0.14`), R26 (`+0.12`).
- **Live Retraction Check**: `PubMed pubtype = [Journal Article, Research Support, Non-U.S. Gov't]`, `references = []`; `Crossref updated-by = None, update-to = None`.

## Minor Finding (`L2_MINOR`)
- **`PMC13339179`** (*Reviews in Cardiovascular Medicine* 2026, `R1_Fudan_JunboGe`, `last_author: Junbo Ge`): Clinical table reports `Moderate or greater TR, n (%)` as `11/59 (22%)` vs `2/52 (5%)`, `p=0.014` (exact arithmetic: `18.64%` and `3.85%`; possible missing-echo denominator or rounding discrepancy, **not** fabrication).

## 0.0% False-Positive Gate Audit Trail (Notable Rejections)
- **`PMC11192718`** (*Cell Death Discovery* 2024, `last_author: Junbo Ge`): 10 `exact_block_clone` alerts in `Figure 2B` (`H==K==N==Q==T`) → **Benign** shared `18S` rRNA housekeeping Ct reference column across parallel target genes.
- **`PMC11021483`** (*The EMBO Journal* 2024, `middle_coauthor: Fudi Wang/Junxia Min`): `any_position_midpoint` (`Appendix_S1/S2.xlsx`) → **Benign** `Mean` column of `(CT1, CT2)`; `seeded_stream_affine` (`5E.xlsx`) → **Benign** metabolomics intensities.
- **`PMC13554779`** (*JACC Asia* 2026, `last_author: Junbo Ge`): 3 closed-form hits → **FP** (actual XML is `18/113 (15.9%)`, exact).
- **All `16` ICLAC `222` hits**: **FP** (bare 3-digit ID matching citation `[222]`, `n=222`, `222%`).
- **`PMC11375128`** (*Nat Commun* 2024, `R3_SAHZU`): `any_position_midpoint` → **Benign** symmetric `95% confidence interval` around `Average (ΔF/F,%)`.
- **`PMC11739467`** (`R3_SAHZU`, slope `17959.0`) & **`PMC13022072`** (`R3_JS1H`, slope `31084.0`): **Benign** Bonferroni `p_val_adj = p_val * N_genes`.
- **`PMC12081856`** (`R3_JS1H`): **Benign** 3-pathologist average IHC score (`k/3`).
- **`PMC13212769`** (`R3_GXMU1`): `live_fab_formula` (`M6*N6*N6*0.5`) → **Benign** standard tumor volume formula `V = 0.5 × L × W²`.
- **`PMC12006325`** (`R3_GXMU1`): `any_position_midpoint` (`Supplementary Data7`) → **Benign** projected adolescent BMI prevalence model (2022–2030).
