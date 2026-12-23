# Cluster C229 Report — High-Title PI Ring-1 Escalations (from C222, C225 & C219)

**Compute Node**: R2 (`104 CPUs, 503G RAM`)  
**Strictly Excluded Seed Papers**: `PMC12460672`, `PMC11696549`, `PMC12534559`, `PMC11929921`, `PMC11101624`  
**Methodology**: Europe PMC OA harvesting (with `fullTextXML` fallback & NCBI backoff) + strict institutional homonym filtering + deep OOXML `<f>` formula audit (all 15 `.xlsx`) + `xlrd` binary scan (1 `.xls`) + exact/shifted/scaled curve forensic battery + Crossref/PubMed live notice check + 200–300 DPI SI PDF visual verification via `read_file`.

---

## 1. Per-PI Denominators & Summary

| PI (Target) | Institution | Seed Excluded | Candidates Checked | XML Failed | Excel Papers Scanned | Workbooks Scanned | Clean | L1 | L1 (PI Last/Corr) | L2 | Benign Ruled Out |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Fan Xia (夏帆)** | CUG (Wuhan) / HUST | `PMC12460672` | 77 | 2 | 4 | 4 (3 `.xlsx`, 1 `.xls`) | 3 | **1** | 0 (`co` only) | 0 | 1 (`PMC11982331`) |
| **Youjun Yang (杨有军)** | ECUST | `PMC11696549` | 37 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Ya-Qian Lan (兰亚乾)** | SCNU / NNU | `PMC11101624` | 40 | 3 | 8 | 8 (`.xlsx`) | 7 | **1** | **1** (`last/corr`) | 0 | 1 (`PMC9898260`) |
| **Yaoguang Chang (常耀光)** | OUC | `PMC12534559` | 13 | 0 | 2 | 4 (`.xlsx`) | 2 | 0 | 0 | 0 | 0 |
| **Jun Pan (潘军)** | CSU (Materials/Metallurgy) | `PMC11929921` | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **5 High-Title PIs** | **5 seeds** | **176** | **6** | **14** | **16** | **12** | **2** | **1** | **0** | **2** |

- **OOXML Formula Audit**: `15/15` `.xlsx` workbooks inspected directly on raw `xl/worksheets/sheet*.xml`; **`0` workbooks contained live `<f>` formulas**.
- **Live Retraction / Errata Notices**: `0/14` flagged notices across Crossref/PubMed.

---

## 2. Verified New L1 Hits (0.0% FP, Visually Verified)

### Hit 1 — `PMC13534456` (Ya-Qian Lan, **Last & Corresponding Author**, 2026 *Nature Communications*)
- **DOI**: `10.1038/s41467-026-76275-z` | **PMID**: `42680750` | **Status**: No notice
- **Title**: *Multifunctional metal-organic frameworks for direct photosynthesis of cyclic carbonates from gaseous olefins*
- **File / Location**: `41467_2026_76275_MOESM6_ESM.xlsx` — `S6!C:D` (`La-BTTD-AC`) vs `S22!E:F` (`After 48-hour reaction`)
- **Finding (`CROSS_CONDITION_PXRD_BIT_CLONE`)**:
  - **2,351 / 2,351** bit-identical `(2θ, intensity)` PXRD pairs (`max|dx| = 0.000000000000`, `max|dy| = 0.000000000000`, `2,148` unique intensities, `2θ = 3.00–50.00°`, step **`0.0200°`**).
  - **Smoking-gun step-size mismatch**: Inside `S22`, both `Before test` (`G:H`) and `After 720-hour reaction` (`C:D`) contain **4,701 points (step `0.0100°`)**, whereas `After 48-hour reaction` (`E:F`) contains **2,351 points (step `0.0200°`)** — verbatim copied from as-synthesized `La-BTTD-AC` in Supplementary Fig. 6!
  - **Visual Verification**: [PMC13534456_SI_p10.jpg](evidence/PMC13534456_SI_p10.jpg) (Supp. Fig. 6, blue `La-BTTD-AC`) and [PMC13534456_SI_p29.jpg](evidence/PMC13534456_SI_p29.jpg) (Supp. Fig. 22, red `After 48-hour reaction`).

### Hit 2 — `PMC12660733` (Fan Xia **Non-Corresponding Co-Author**, Last Author: `Xianjin Xiao`, 2025 *Nature Communications*)
- **DOI**: `10.1038/s41467-025-65618-x` | **PMID**: `41309564` | **Status**: No notice
- **Title**: *Deep convolutional and fully-connected DNA neural networks*
- **File / Location**: `41467_2025_65618_MOESM4_ESM.xls` — `Supplementary Fig.39C!C2 (Y2)` vs `C12 (Y12)`
- **Finding (`CROSS_CANDIDATE_EXACT_KINETIC_CLONE`)**:
  - **61 / 61** bit-identical integer fluorescence kinetic time points (`max|diff| = 0.000000`, `61` unique values, e.g., `13302, 13314, 13338...`) across two nominally distinct DNA strand-group screening candidates (`C2` vs `C12`). Only exact pair among `C1–C20`.
  - **Fair Attribution**: Fan Xia is a **non-corresponding co-author** (`role=co`, `corr=False`); the last/corresponding author is **`Xianjin Xiao`**.
  - **Note**: Caught specifically because we manually scanned the legacy binary `.xls` workbook with `xlrd` (automated `.xlsx`-only pass skipped it).
  - **Visual Verification**: [PMC12660733_SI_p67.jpg](evidence/PMC12660733_SI_p67.jpg) (Supp. Fig. 39C).

---

## 3. Benign Candidates Explicitly Ruled Out (0.0% FP Guard)

1. **`PMC9898260` (Ya-Qian Lan, 2023 *Nature Communications*, `10.1038/s41467-023-36338-x`)**: `Figure5a!C:D` (`TpBpy-NS Experiment`) explicitly re-plots the same experimental UV-Vis DRS spectrum from `Figure2d!A:B` (`TpBpy-NS`) for direct comparison against TD-DFT calculation.
2. **`PMC11982331` (Fan Xia co-corr / Fujian Huang, 2025 *Nature Communications*, `10.1038/s41467-025-58650-4`)**: `Figure S12A!B:C` (`S22-60h`) vs `Figure S12B!H:I` (`S22-60h`) and `S18` vs `S19C` (`Cal. of 18.04 μm,S5`) are identically labeled reference re-plots; `S17A/C/E` (66 pairs) are ODE kinetic parameter-sweep simulations.

---

## 4. Harvest Gaps / Open Follow-Up

- `PMC11169673` (Ya-Qian Lan, 2024 *Nature Communications*, `10.1038/s41467-024-49503-7`): `41467_2024_49503_MOESM13_ESM.xlsx` is **148.5 MB** on Springer `static-content` (`HTTP/2 200`), exceeding the 60 MB download cap — recommend targeted high-limit scan in a follow-up pass.
- `PMC10318466` (Youjun Yang, 2023 *Bioactive Materials*, Elsevier `mmc2.xlsx`) and `PMC7401878` (Yaoguang Chang, 2020 *Frontiers in Microbiology*, `Data_Sheet_2.xlsx`) returned HTTP 404 on PMC `/bin/`.
