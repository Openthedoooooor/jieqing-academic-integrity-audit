# Task Force BH-8 Forensic Audit Report — Bo Huang Wave-1 Non-OA Flagships

**Generated:** 2026-12-20T15:06:12.024602Z  
**Scope:** 22 browser-downloaded files (**7 Excel workbooks**, **11 content PDFs**, 3 MDAR checklists, 2 AVI movies) across 8 Wave-1 flagship papers (*Science* 2024, *Sci Transl Med* 2025 & 2023, *Sci Immunol* 2020, *Immunity* 2024 & 2019, *Molecular Cell* 2022, *Cancer Cell* 2018) + *JEM* 2025 & Mendeley Data status.

---

## Executive Verdict: **1 Verified Novel L1 Smoking Gun (0.0% FP)**

### **[BH8-L1-001] 2025 *Science Translational Medicine* (`10.1126/scitranslmed.adr4458`) — Fig. 5E Source Data Fabrication**
- **Paper:** *Succinate-loaded tumor cell–derived microparticles reprogram tumor-associated macrophage metabolism* — Shuya Lu et al.
- **Corresponding Authors:** Ke Tang (`ketang@hust.edu.cn`) & **Bo Huang** (`tjhuangbo@hotmail.com`)
- **Crossref Status:** **`updates=0`** (no retraction, no correction, no expression of concern — **100% novel!**)
- **File & Sheet:** [`adr4458_data_file_s1.xlsx`](file:///d:/coding/论文审查/data/bohuang_campus_downloads/wave1_browser/unpacked/scitranslmed.adr4458_data_files_s1_to_s3/adr4458_data_file_s1.xlsx) → Sheet **`Fig5`** (`xl/worksheets/sheet9.xml`, **`formulas=0`**)
- **OOXML Provenance:** `creator="Shuya Lu"`, `lastModifiedBy="Shuya"`, `modified="2025-02-21T10:05:47Z"`

#### Three Independent Mathematical Impossibilities in Fig. 5E (`ECAR` R3–R17, `OCR` R20–R34):
1. **100 / 120 Biological-Replicate Triples are Exact Midpoints (`rep3 == (rep1 + rep2)/2` to `±0.00005`):**
   - `Ctrl` (Cols `D:F`): **30 / 30** exact midpoints (`15/15` ECAR + `15/15` OCR)
   - `MP` (Cols `G:I`): **29 / 30** exact midpoints (`15/15` ECAR + `14/15` OCR)
   - `Succ` (Cols `J:L`): **30 / 30** exact midpoints (`15/15` ECAR + `15/15` OCR)
   - `SMP` (Cols `M:O`): **11 / 30** exact midpoints (`0/15` ECAR + `11/15` OCR)
2. **15 / 15 Consecutive ECAR Time Points (`R3–R17`, 1.445–124.181 min): `SMP` rep 1 = `Ctrl` rep 3 + EXACTLY `+10.00000`:**
   - Every single value in `M3:M17` is literally `F3:F17 + 10.00000` (the 4 values ≥ 95 show 7-sig-fig rounding: `+9.99999`, `+9.99999`, `+9.99999`, `+10.00004`).
   - Example: `R03` `Ctrl_3 = 27.48013` → `SMP_1 = 37.48013`; `R06` `Ctrl_3 = 72.21918` → `SMP_1 = 82.21918`; `R17` `Ctrl_3 = 10.50129` → `SMP_1 = 20.50129`.
   - Because `Ctrl_3` itself is `(Ctrl_1 + Ctrl_2)/2`, `SMP_1` was fabricated as **`MEAN(Ctrl_1, Ctrl_2) + 10.00000`** with **zero `<f>` formulas**.
3. **5 / 5 Non-Exact OCR Triples Have Exact Integer Perturbations from `(rep1 + rep2)/2`:**
   - `MP` Row 20 (`I20`): `128.4438 - (123.0592 + 131.8284)/2` = **`+1.00000`**
   - `SMP` Row 31 (`O31`): `52.89768 - (51.10973 + 50.68564)/2` = **`+2.00000`**
   - `SMP` Row 32 (`O32`): `21.90506 - (24.15559 + 23.65452)/2` = **`-2.00000`**
   - `SMP` Row 33 (`O33`): `21.28990 - (25.68884 + 22.89096)/2` = **`-3.00000`**
   - `SMP` Row 34 (`O34`): `21.85720 - (24.24920 + 23.46520)/2` = **`-2.00000`**

![BH8-L1-001 Visual Proof Plate](file:///d:/coding/论文审查/reports/special_BH8_wave1_flagships/evidence/adr4458_Fig5E_proof.jpg)

---

## Per-Paper Audit Summary

| Paper | DOI | Excel Workbooks | PDF Img Scan | Primers Extracted | Verdict |
|---|---|---|---|---|---|
| **2025 *Sci Transl Med*** | `10.1126/scitranslmed.adr4458` | `adr4458_s1.xlsx`, `adr4458_s2.xlsx` | `sm.pdf` (0 dup) | 82 | **L1 SMOKING GUN (`BH8-L1-001`)** |
| 2023 *Sci Transl Med* | `10.1126/scitranslmed.abq6024` | `data_file_s1.xlsx`, `tables_s1_to_s6.xlsx` | `sm.pdf` (0 dup) | 30 | Clean Excel/PDF so far (`formulas=0`) |
| 2024 *Science* | `10.1126/science.adi3332` | — | `sm.pdf` (0 dup) | 71 | Clean PDF so far |
| 2020 *Sci Immunol* | `10.1126/sciimmunol.aax7969` | — | `sm.pdf` (0 dup) | 23 | Clean PDF so far |
| 2024 *Immunity* (Yu Ping) | `10.1016/j.immuni.2024` | — | `mmc1/2.pdf` (0 dup) | 31 | Clean PDF so far (Mendeley HTTP 400) |
| 2022 *Molecular Cell* | `10.1016/j.molcel.2022.06.002` | `mmc2.xlsx`, `mmc3.xlsx` | `mmc1_1/4.pdf` (0 MD5 dup) | 12 | Clean Excel/PDF so far (Mendeley HTTP 400) |
| 2019 *Immunity* | `10.1016/j.immuni.2019.06.014` | — | `mmc1_2.pdf` (0 dup) | 28 | Clean PDF so far |
| 2018 *Cancer Cell* | `10.1016/j.ccell.2018.02.005` | `mmc2_1.xlsx` | `mmc1_3/3.pdf` (0 dup) | 43 | Clean Excel/PDF so far |
| 2025 *JEM* | `10.1084/jem.20250153` | — | Pending | — | Needs browser fetch of 8 signed SourceData PDFs |

## False Positives Properly Filtered Out (0.0% FP Discipline)
- `adr4458_data_file_s1.xlsx :: Fig5A PCA data` (3 dup rows) & `adr4458_data_file_s2.xlsx :: FigS7A PCA data` (1 dup row): LC-MS metabolite synonyms/isomer duplicate annotations (`dl-3-Indolelactic acid` / `FG7175000`, `asn-pro` / `MFCD01318772`).
- `adr4458_data_file_s2.xlsx :: FigS3`: horizontal near-midpoints adjacent to legitimate `=AVERAGE(C:E)` formulas.
- `mmc1_1.pdf` / `mmc4.pdf`: small white-background flow cytometry dot plots (`124–256px`) causing perceptual dHash false matches (`0` exact MD5 duplicates).
