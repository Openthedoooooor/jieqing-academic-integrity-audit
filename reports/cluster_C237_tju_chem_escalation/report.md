# Cluster C237 — Tianjin University Chemistry & Chemical Engineering Escalation Report

**Server:** R2 (104 CPUs, 503G RAM)  
**Global Exclusion Set:** 143,995 DOIs / 252,072 PMIDs / 92,717 PMCIDs (plus explicit exclusion of all 25 prior C190/C204 TJU scanned papers, including `PMC13187258`, `PMC12644465`, `PMC13530174`, `PMC12748915`).  
**Total Audited in C237:** **13 papers**, **36 workbooks**, **397 sheets**, **10,084,766 numeric cells**, **7,119 OOXML `<f>` tags** → **1 new verified L1 (`C237-L1-01`, `PMC13100173`)**, **0 L2**, **0.0% FP**.

---

## 1. Critical Attribution Correction to C204 (`C204-L1-03`)

During Europe PMC strict author/affiliation verification for Arm 1, we discovered an author/institution misresolution in `C204`'s record for **`C204-L1-03` (`PMC12748915`, `10.1038/s41467-025-66293-8`)**:
- **Prior C204 label:** `Hao Yu (Yu H)`, Tianjin University (`TJU`)
- **Verified actual author:** **`Hongwei Yu`** (`yuhw@email.tjut.edu.cn`)
- **Verified actual institution:** **Tianjin Key Laboratory of Functional Crystal Materials, Tianjin University of Technology (`TJUT`)**, **NOT** Tianjin University (`TJU`).

As a follow-up, we audited `Hongwei Yu`'s remaining OA *Nature Communications* paper **`PMC11271512`** (2024, `10.1038/s41467-024-47209-4`, `41467_2024_47209_MOESM3_ESM.xlsx`, 22 sheets, `raw OOXML <f>=0`), which shares the **exact same `core.xml` workbook creator (`Yujie Zhang`)** as `C204-L1-03` (`PMC12748915`). It was verified **CLEAN (0/1 L1)**: only benign mirror-image `-1×` simulated XRD (`SI Fig. 1C` vs `4a:L/4b:B`) and a room-temperature 297 K XRD re-plot (`SI Fig. 1B` vs `4b:C`).

---

## 2. Per-Arm Denominators & Audit Summary

| Hub ID | Arm | Scanned Clean | Distinct PIs | Workbooks | Sheets | Numeric Cells | `<f>` Tags | L1 | L2 | L1 Rate | Wilson 95% CI |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_TJU_YifuYu` | Arm 1 — Ring-1 Same-PI Non-Seed | 2 | 2 | 2 | 89 | 6,292,831 | 0 | **1** | 0 | **50.0%** | [9.45%, 90.55%] |
| `R1_TJU_HaoYu` | Arm 1 — Ring-1 Same-PI Non-Seed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — | — |
| `R1_TJU_HongweiYu_TJUT` | Arm 1 — Attribution Correction Follow-up | 1 | 1 | 1 | 22 | 357,144 | 0 | 0 | 0 | 0.0% | [0.0%, 79.35%] |
| `R3_TJU_ChemEng_MatSci` | Arm 2 — Ring-3 Independent-PI Baseline | 10 | 10 | 33 | 286 | 3,434,791 | 7,119 | 0 | 0 | **0.0%** | [0.0%, 27.75%] |
| **Total** | | **13** | **13** | **36** | **397** | **10,084,766** | **7,119** | **1** | **0** | **7.69%** | |

*Note on `R1_TJU_YifuYu`:* Both non-seed Excel-bearing papers found for `Yifu Yu` (`PMC13100173` and `PMC11246534`) **include `Bin Zhang` as co-author/last author**. Zero Excel-bearing OA non-seed papers without `Bin Zhang` were found in 2019–2026 Europe PMC.  
*Note on `R3_TJU_ChemEng_MatSci`:* After strictly excluding 167 globally excluded papers, 5 excluded-PI papers, and all C190/C204/Arm-1 PIs, **10/10** distinct independent-PI *Nature Communications* papers (2021–2022) yielded valid Excel Source Data and were audited clean (**0/10 L1**).

---

## 3. Verified New Hit (`C237-L1-01`)

### `C237-L1-01` — `PMC13100173` / `PMID 42014396` / `10.1038/s41467-026-71694-4`
- **Journal:** *Nature Communications* (2026), **17:3614**, published `2026-04-21`
- **Title:** *Sn catalyst reconstruction and microenvironment modulation for efficient amino acid electrosynthesis via C-N coupling.*
- **Authors:** Shuhe Han, ..., **Yifu Yu (`Yu Y`)**, **Bin Zhang (`Zhang B`)**, ..., **Kian Ping Loh** (last author)
- **Source Data Workbook:** `41467_2026_71694_MOESM5_ESM.xlsx` (84.68 MB, **65 sheets**, **5,164,741 numeric cells**, **raw OOXML `<f>=0`**)
  - Retrieved directly from `static-content.springer.com` after Europe PMC XML omitted the MOESM link.
  - **`docProps/core.xml`:** `creator=APUser; lastModifiedBy=Shuhe Han; modified=2026-03-05T13:57:59Z`
- **Crossref Status:** **Live / Unretracted** (`updated-by=None`, `update-to=None`)
- **Overlap Check:** **NEW** (0 matches in `live_unique_l1_papers_master.csv` or any prior `verified_new_hits.csv`; previously only in broad manifest exclusion pool)
- **Forensic Evidence (Two independent $P < 10^{-300}$ signatures + corroborating SI scaling):**
  1. **`Fig. 4b` (in situ Raman, 0 to −1.8 V vs. SHE):** Consecutive potential columns **`W` vs `X`** share **764/764 (100.0000%) bit-identical noisy intensities** (`max|diff| = 0.0`, `std = 0`, 764 unique values, `std = 177.1160`).
  2. **`Fig. 5b` (time-resolved in situ ATR−FTIR, 1 min interval at −1.4 V vs. SHE):** Non-adjacent columns **`AH` vs `AK`** (3 minutes apart) share **777/777 (100.0000%) exact constant-offset shifted noisy absorbance intensities** (`AK − AH = +0.0003000000`, `std = 2.27 × 10⁻¹⁹`).
  3. **Corroborating `SI Fig. 20b` vs `20c` (in situ Raman):** 16/16 spectra (`1,011` rows each) in panel `20c` (`AU:BJ`) are exact scalar multiples (`0.640000×`, `0.666667×`, `0.480000×`, `0.230400×`, `0.853333×`, `0.369231×`) of panel `20b` (`AC:AR`).
- **Visual Verification:** Confirmed via [PMC13100173_evidence.jpg](file:///d:/coding/论文审查/reports/cluster_C237_tju_chem_escalation/evidence/PMC13100173_evidence.jpg) and *Nature Communications* 2026, 17:3614 PDF captions (`Fig. 4` p.7, `Fig. 5` p.9).

---

## 4. Key Scientific Synthesis

- **Every single Tianjin University L1 hit across C190 + C204 + C237 (4/4) belongs to the `Bin Zhang` + `Yifu Yu` electrocatalysis network** (`PMC13187258`, `PMC12644465`, `PMC13530174`, `PMC13100173`), all in *Nature Communications* (2025–2026), all involving raw OOXML `<f>=0` Source Data with exact curve clones or constant-offset shifts in in situ Raman / in situ ATR-FTIR / chronopotentiometry.
- Meanwhile, **independent-PI Tianjin University School of Chemical Engineering & Technology / Materials Science** in C237 returned **0/10 (0.0%) L1** (Wilson 95% CI: `[0.0%, 27.75%]`), strongly indicating a **lab-/team-specific failure mode** rather than a campus-wide baseline elevation.

---

## 5. Benign Signatures Ruled Out (0.0% FP Control)

- `PMC13100173`: `Fig. 5c` (`E vs SHE` Nernst pH x-axis shift); `Fig. 1f` vs `SI Fig. 15` (`0.2×` simulated XRD stick pattern).
- `PMC11271512` (`Hongwei Yu` @ TJUT): `SI Fig. 1C` vs `4a:L/4b:B` (`-1×` mirror-image simulated XRD); `SI Fig. 1B` vs `4b:C` (297 K XRD re-plot).
- `PMC9250524` (R3): `Fig.2b/Fig.3d` `DCOM` XRD (`-29.7114` stacked offset); `Fig.S4/Fig.S10` `DCOM` FTIR (`+0.56742` stacked offset).
- `PMC9758126` (R3): `Fig.2b` vs `SI Fig.8b` `LiFeHCF-1..5` same-sample cross-figure re-plot.
- `PMC8371096` (R3): `Fig.3b` vs `SI Fig.3` `geneM-` same-dataset cross-figure re-plot.
