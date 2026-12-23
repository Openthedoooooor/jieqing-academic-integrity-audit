# Cluster C256 — Ring-1 Same-PI Escalation on `C253` ZZU Chem/Mat Hits (`Miao Du` & `Qun Xu`)

- **Date**: 2026-12-21
- **Compute**: R2 (`104 CPUs, 503 GiB RAM`); zero heavy CPU/network loops locally on Windows.
- **Seed Exclusion (`seed_overlap = 0`)**: Strictly excluded both `C253` seed papers from all `C256` counts:
  - `PMC9256667` (`10.1038/s41467-022-31561-4`, `PMID: 35790749`, `Miao Du`)
  - `PMC10119309` (`10.1038/s41467-023-38012-8`, `PMID: 37080974`, `Qun Xu`)
- **Hardened Guardrails (`SKILL.md` §5)**: API-only live PubMed + Crossref `(DOI ↔ PMID ↔ Title)` verification (`retracted=False, erratum=False`), separate `workbook_total_formulas` vs `target_range_formulas`, verbatim Excel headers, `.zip` ESM unpacking & inspection, benign-FP exclusion verification, visual inspection of proof JPG, and calibrated investigation-priority grading.

## 1. Per-Hub Clean Denominators (`19` Verified OA Papers, `3` Source Data Excel Papers Audited)

| Arm | Hub | PI & Strict Lock | Years | Verified OA | Excel Audited | Workbooks | New L1 | New L2 | Clean | L1 % (Excel) | Mechanism (`1X` / `SYNTH`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Arm1_R1` | `MiaoDu_R1` | Miao Du (ZZULI/ZZU chem/MOF/electrocatalysis; excl. seed & `Mengzhen Du`) | 2019–2026 | 4 | 0 | 0 | 0 | 0 | 0 | N/A | `0 / 0` |
| `Arm1_R1` | `QunXu_R1` | Qun Xu (ZZU School of Materials Sci & Eng; excl. seed & namesakes) | 2019–2026 | 15 | 3 | 3 | **1** | 0 | **2** | **33.33%** | `1 / 0` |
| **TOTAL** | **`C256_ALL`** | **All non-seed Ring-1 cohorts combined** | 2019–2026 | **19** | **3** | **3** | **1** | **0** | **2** | **33.33%** | **`1 / 0`** |

> **Denominator transparency**:
> - **`MiaoDu_R1`**: Across PubMed, EuropePMC, OpenAlex (`A5014277040`, `A5101498222`, `A5101762815`), and Crossref (`10.1038`), **zero** additional non-seed *Nature Communications / Communications / Nat Catal / Nat Chem / Nat Mater / Nat Synth / Sci Adv* papers were found for `Miao Du` (ZZU/ZZULI). `PMC13392458` (*Nat Commun* 2026) was excluded by multi-character ForeName lock (`Mengzhen Du`, not `Miao Du`). Of the 4 verified non-seed OA papers (*Adv Sci* ×3, *PNAS* ×1), `PMC10015844` (*Adv Sci* 2023) lists `ADVS-10-2205786-s001.xlsx` in XML, which returned `HTTP 403` on Wiley/EuropePMC and `HTTP 503` on EBI (no bypass attempted).
> - **`QunXu_R1`**: Of 15 verified non-seed OA papers (*Nat Commun* ×3, *Sci Adv* ×1, *Adv Sci* ×7, *Chem Sci* ×4), all 3 *Nature Communications* papers yielded Source Data Excel workbooks (`MOESM5_ESM.xlsx`, `MOESM8_ESM.xlsx`, `MOESM6_ESM.xlsx`); `PMC13542126`'s `MOESM3_ESM.zip` was unpacked and confirmed to contain VASP `CONTCAR` geometry files only.

## 2. Priority Investigation Finding (`L1`, `N = 1`)

### `L1` Hit #1 — `PMC13542126` (`QunXu_R1`, `Qun Xu`, `corresponding_author`)
- **Citation**: *Nature Communications* (2026) | `DOI: 10.1038/s41467-026-76427-1` | `PMID: 42693116` | `retracted=False`, `erratum=False`
- **Title**: *Defective indium oxide as plasmonic catalyst for efficient photo-driven methanol steam reforming*
- **File**: `41467_2026_76427_MOESM5_ESM.xlsx` (`Sheet: 'Fig4a'`, verbatim `A1='Fig1a&b'`, `B2='Absorbance (arb. Units)'`)
- **Formula Separation**: `workbook_total_formulas = 9,462` (all on `FigS4`) | `target_range_formulas = 0` (`Fig4a = 0`, `FigS25 = 0`)
- **Mechanism**: **`EXACT_1X_CLONE`**
- **Quantitative Finding**:
  - The main text explicitly reports that *"Under dark conditions, the catalyst reached adsorption equilibrium after **30 min** of exposure to a H₂O/CH₃OH/Ar stream"* (`Fig. 4a`).
  - However, in sheet `'Fig4a'`, columns **`D3='dark-20'`** (`D4:D2804`) and **`E3='dark-30'`** (`E4:E2804`) are **`2,801 / 2,801` (100.0%) bit-for-bit identical (`max_diff = 0.0`, 5-dp floats such as `0.74342, 0.73595, 0.73313, 0.73096`)** across the entire wavenumber range (`~6000 → 600 cm⁻¹`).
  - Adjacent scan `C3='dark-10'` differs substantially from `dark-20` (difference down to `−15 a.u.`), whereas real independent FT-IR/DRIFTS acquisitions cannot produce `2,801/2,801` exact zero-difference floats due to detector shot noise.
  - **Co-located duplicate in the same workbook (`Sheet: 'FigS25'`)**: `E2='30dark'` (`E3:E2803`) and unlabeled `F2=<None>` (`F3:F2803`) are likewise **`2,801 / 2,801` bit-for-bit identical (`max_diff = 0.0`, 8-dp floats)**.
- **Evidence**: [PMC13542126_Fig4a_dark20_vs_dark30_ExactClone.jpg](file:///d:/coding/论文审查/reports/cluster_C256_zzu_miaodu_qunxu_r1/evidence/PMC13542126_Fig4a_dark20_vs_dark30_ExactClone.jpg) (visually verified, 253 KB).

## 3. Verified Benign FP Exclusions (`CLEAN`, `N = 2`)

- **`PMC10587158` (`QunXu_R1`, `Qun Xu`, `corresponding_author`, *Nat Commun* 2023, `10.1038/s41467-023-42401-4`, `PMID: 37857626`)**: `retracted=False, erratum=False`. All 105 raw alerts were shared x-axis columns (`x = [3.0001, 3.04, 3.0799, ...]`, `F5/I5/L5/O5/R5/U5='x'`) across `Sup Fig 23c/23d` and `Figure 2e`. Graded **`CLEAN`**.
- **`PMC10406821` (`QunXu_R1`, `Qun Xu`, `middle_author`, *Nat Commun* 2023, `10.1038/s41467-023-40421-8`, `PMID: 37550327`)**: `retracted=False, erratum=False`. `Fig.1c` columns `C` and `D` represent raw XPS intensity vs smoothly varying background/baseline-subtracted intensity (`unique(D−C)=58` values around `−1.41999`). Graded **`CLEAN`**.
- **Inside `PMC13542126`**: `FigS23a` baseline tail at `541.1 eV` is benign (fitting components diverge normally in the `530 eV` peak region); `Fig1c!B` (`p-In2O3`) vs `FigS23b!O` (`Fresh`) is a benign same-sample re-plot with a `0.1 eV` x-axis shift.
