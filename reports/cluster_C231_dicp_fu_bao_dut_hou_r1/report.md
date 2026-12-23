# Cluster C231 Forensic Audit Report
**High-Stakes Ring-1 Escalation from C223 (CAS DICP `Qiang Fu` & `Xinhe Bao`, DUT `Jungang Hou`, ZJU `Bin Yang` / `Chen Sun`) + Ring-3 CAS DICP Independent Baseline (`N=20` Distinct PIs)**

- **Server:** R2 (`~/audit_C231_dicp_fu_bao_dut_hou_r1/`)
- **Date (UTC):** `2026-12-21`
- **Exclusion Shield:**
  - C223 seeds excluded: `PMC13527068`, `PMC12722310`, `PMC13824453`
  - C213 seed excluded: `PMC13396357`
  - C201 DICP papers excluded: `PMC9899253` (`Qiang Fu*`, 2023 — C201 SD paste omission), `PMC11751377` (`Xinhe Bao*`, 2025 — C201 clean), plus all other C201 manifest papers (`29` PMCIDs)
  - Arm 2 broad exclusion pool: `92,588` PMCIDs / `143,865` DOIs (prioritizing `5` strict non-prior-cluster PIs + `15` non-C201/non-Fu/non-Bao DICP PIs)

---

## 1. Executive Summary & Clean Denominators (`per_hub_stats.csv`)

Across **`51` non-excluded OA *Nature Communications* papers**, **`37` open-Excel papers (`377` unpacked `.xlsx/.xlsm` workbooks, `96,871` OOXML `<f>` formulas)** were exhaustively audited for live arithmetic/shared formulas, exact bit-identical clones, constant shifts, scalar ratios, and affine clones, followed by Crossref retraction/errata verification and **PDF/300-DPI visual verification (`read_file`)**.

| Hub ID | Arm | OA (non-excl) | Open-Excel | Workbooks | Distinct PIs | Formulas | Susp. F | SD Paste Omission Excl | Verified L1 | L2 | Excel L1 Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Arm1A_DICP_Fu_and_Bao` | Arm1_Ring1 | 7 | 4 | 5 | 2 | 128 | 0 | 0 | **0** | 0 | `0/4 (0.0%)` |
| `Arm1A_DICP_Fu_only` | Arm1_Ring1 | 4 | 2 | 2 | 2 | 14 | 1 | 1 | **0** | 0 | `0/2 (0.0%)` |
| `Arm1A_DICP_Bao_only` | Arm1_Ring1 | 9 | 3 | 10 | 2 | 0 | 0 | 0 | **1** | 0 | **`1/3 (33.3%)`** |
| `Arm1B_DUT_JungangHou` | Arm1_Ring1 | 5 | 2 | 3 | 1 | 0 | 0 | 0 | **0** | 0 | `0/2 (0.0%)` |
| `Arm1C_ZJU_BinYang_ChenSun` | Arm1_Ring1 | 6 | 6 | 7 | 2 | 0 | 0 | 0 | **1** | 0 | **`1/6 (16.7%)`** |
| `Arm2_DICP_Baseline` | Arm2_Ring3 | 20 | 20 | 350 | 20 | 96,729 | 5 | 0 | **1** | 0 | **`1/20 (5.0%)`** |
| **TOTAL** | — | **51** | **37** | **377** | **29** | **96,871** | **6** | **1** | **3** | **0** | **`3/37 (8.1%)`** |

---

## 2. Verified New L1 Findings (`verified_new_hits.csv`, Crossref Unretracted)

### 2.1 `C231-L1-01` — `PMC13493855` (`Arm1A_DICP_Bao_only`: `Xinhe Bao*`, **NO `Qiang Fu`**)
- **Citation:** *Nature Communications* (2026), DOI [`10.1038/s41467-026-75580-x`](https://doi.org/10.1038/s41467-026-75580-x)
- **Title:** *"Stable high-valent iridium single atoms for high-temperature CO2 electrolysis"*
- **Authors / Attribution:** `Shaowei Zhang, ..., Yuefeng Song, Guoxiong Wang, Xinhe Bao` (`Xinhe Bao` last author; **`Qiang Fu` is NOT an author** — fair attribution!)
- **Anomaly (`BIT_IDENTICAL_XRD_SPECTRUM`):** `Supplementary_Figures.xlsx`, sheet `Supplementary Fig.36` (`formulas=0`, `creator=lenovo`, `lastModifiedBy=sw zhang`, `modified=2026-02-07T14:54:37Z`):
  - **`Co-LSF` (col `L`) == `Fe-LSF` (col `S`)**: **`1,817/1,817`** points (`uniq=1,146`, `2θ=20.02–80.00°`, **`max|diff| = 0.0000000000`**)!
  - **Visual PDF Verification (`PMC13493855_SFig36_pdf.jpg`, SI PDF p.37):** Published `Supplementary Fig. 36b` (`Co-LSF`, teal) and `36c` (`Fe-LSF`, green) are **visibly pixel-identical** (including exact baseline noise ripples at 20–30° and peak profiles). *(Note: `LSF` baseline `B==I==P` across panels a/b/c is legitimate reference reuse.)*
- **Retraction Status:** Unretracted (`updated-by=0, update-to=0`).
- **Evidence:** `evidence/PMC13493855_SFig36_pdf.jpg`, `evidence/PMC13493855_SFig36_overlay.jpg`.

### 2.2 `C231-L1-02` — `PMC12307728` (`Arm1C_ZJU_BinYang_ChenSun`: `Yang Hou*`, `Bin Yang` middle, **NO `Chen Sun`**)
- **Citation:** *Nature Communications* (2025), DOI [`10.1038/s41467-025-62290-z`](https://doi.org/10.1038/s41467-025-62290-z)
- **Title:** *"Coordinatively unsaturated bismuth sites accelerate in-situ hydrogen peroxide electrosynthesis"*
- **Authors / Attribution:** `Fan He, ..., Bin Yang, ..., Yang Hou` (`Yang Hou` last author; `Bin Yang` middle co-author; **`Chen Sun` is NOT an author**)
- **Anomaly (`EXACT_SCALAR_SCALED_LSV`):** `41467_2025_62290_MOESM5_ESM.xlsx`, sheet `Figure S11` (`formulas=0`, `creator=Fan He`, `lastModifiedBy=Xianyun Peng`, `modified=2025-06-17T01:35:30Z`):
  - Published SI caption (p.2) states: *"Polarization curves of CAU-17, UC-CAU-17-6:3, UC-CAU-17, and UC-CAU-17-8:1 catalysts on **(a) carbon paper** and **(b) FTO**."* (NOT ECSA/mass normalization!)
  - Across **ALL 4 catalysts** (`n=997/997` potential pts, `2.410–3.406 V`, `uniq=982–994`), FTO current density equals Carbon Paper × a **single exact scalar constant**:
    - `CAU-17` (`B` vs `L`): **`ratio = 1.2500000000`**, `max|res| = 5.00e-6`
    - `UC-CAU-17-6:3` (`D` vs `N`): **`ratio = 1.5555555556` (exact `14/9`)**, **`max|res| = 2.84e-14`**
    - `UC-CAU-17-7:2` (`F` vs `P`): **`ratio = 1.3226666667`**, `max|res| = 4.80e-6`
    - `UC-CAU-17-8:1` (`H` vs `R`): **`ratio = 1.1647058824`**, `max|res| = 4.00e-6`
- **Retraction Status:** Unretracted (`updated-by=0, update-to=0`).
- **Evidence:** `evidence/PMC12307728_SFig11_overlay.jpg`.

### 2.3 `C231-L1-03` — `PMC12852849` (`Arm2_DICP_Baseline`: `Xinmiao Liang*`, independent DICP PI)
- **Citation:** *Nature Communications* (2026), DOI [`10.1038/s41467-025-68270-7`](https://doi.org/10.1038/s41467-025-68270-7)
- **Title:** *"A versatile platform for sequential glyco-, phospho-, and proteomics with multi-PTMs integration"*
- **Authors / Attribution:** `Xuefang Dong, ..., Xinmiao Liang` (independent DICP PI; zero overlap with `Qiang Fu`, `Xinhe Bao`, or C223 seed)
- **Anomaly (`BIT_IDENTICAL_PROTEOMICS_REPLICATES`):** `Table-S24-Figure_5f.xlsx`, sheet `Protein` (`creator=FF X`, `modified=2025-12-03T10:54:26Z`, `6,770` proteins, range up to `8.30e8`):
  - Groups `A`, `B`, `C` represent distinct mouse age cohorts (`2, 12, and 24 M`).
  - While `C_1..C_3` vs `B_1..B_3` are completely distinct (`0/6,770` exact matches), **`C_4 == B_4` (`6,770/6,770`), `C_5 == B_5` (`6,770/6,770`), and `C_6 == B_6` (`6,770/6,770`)** — **`20,310/20,310` bit-identical measurements (`max|diff| = 0.00`)** across two distinct biological age groups!
- **Retraction Status:** Unretracted (`updated-by=0, update-to=0`).

---

## 3. Strict 0.0% FP Conservative Exclusions & Cleared Benign Alerts

1. **`PMC11001857` (`Qiang Fu*`, *Nat Commun* 2024, `Arm1A_DICP_Fu_only`) — EXCLUDED as Source Data Paste Omission:**
   - Excel sheet `Fig 1a` has `col H ('air exposure') == col P ('Ar-H2O')` (`551/551`, `uniq=540`, `max|diff|=0.00`).
   - **Visual PDF Verification (`PMC11001857_Fig1_pdf.jpg`, p.2)** proves the published `Fig. 1a` curves for `Air exposure` and `in Ar-H2O` are **clearly distinct**. Excluded from L1 under strict 0.0% FP policy.
2. **`PMC11828911` (`Zhong-Shuai Wu*`, `Xinhe Bao` middle, *Nat Commun* 2025) — CLEARED:** `Fig. 3a` (`50 mV/s` unstretched CV) legitimately reused as `εA=0%` baseline in `Fig. 3d inset`.
3. **`PMC13402329` (`Jungang Hou*`, DUT, *Nat Commun* 2026) — CLEARED:** Matched column in `Fig2c` (`KOH-K2SO4` vs `KOH-KCl-K2SO4`) is the x-axis time grid (`0.1, 0.2, 0.3... s`).
4. **`PMC13486476` (`Dong Yang*`, DICP, *Nat Commun* 2026) — CLEARED:** `PCE (%) = 1.01 × J` is benign MPPT physics (`V_MPP = 1.01 V`).
5. **`PMC13575240` (`Guowang Xu*`, DICP, *Nat Commun* 2026) — CLEARED:** Live formula `+F8+1.00782503` is exact proton mass `[M+H]+`; `Fig. 6` `z-score` slope `-1` is a 2-group z-score identity.
