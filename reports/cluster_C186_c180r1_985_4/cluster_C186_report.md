# Cluster C186 Forensic Audit Report

**Scope:** C180 Ring-1 Escalation (`ECNU Zhonghai Zhang*` & `SWU Chong Li*`) + 4 Unaudited 985 Engineering/Science Flagships Ring-3 (`HIT`, `XJTU Campus`, `SCUT`, `DUT`)  
**Server:** R2 (`~/audit_C186_c180r1_985_4/`, `max_workers=6`)  
**Date (UTC):** `2026-12-20`

---

## 1. Zero-Overlap Shield & Clean Denominators

Merged exclusion shield built from **45** master/prior manifests (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `C132`, `C180`, `C184`, all `C*/M*` manifests on R2, and explicit C180 seeds `10.1038/s41467-024-53154-z` / `PMC11470939` and `10.1038/s41467-025-58746-x` / `PMC11986143`):

- **Excluded IDs:** `78,374` DOIs | `83,136` PMIDs | `42,723` PMCIDs
- **Verified Overlap:** `doi_overlap = 0` | `pmid_overlap = 0` | `pmcid_overlap = 0`
- **Total Unique Clean Papers Audited:** **`101`** (`21` Arm 1 non-seed OA XML + `80` Arm 2 distinct-last-PI Open-Excel)
- **Total Excel Workbooks:** **`322`** (`321` `.xlsx`/`.xlsm` clean-rescanned incl. unpacked `.zip` Source Data archives)
- **Raw 12-Detector Excel Alerts:** `71,670`
- **Closed-Form XML Hits:** `0`
- **ICLAC v14 Table-1 Hits:** `1` raw → **`0` verified** (`R3_DUT PMC11560955` `'222'` = lattice spacing `0.222 nm`)

### Per-Hub Breakdown (`per_hub_stats.csv`)

| Hub ID | Arm | XML Papers | Excel Papers | Distinct Last PIs | Workbooks | Raw Excel Alerts | CF | ICLAC (raw/ver) | L1 | L2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_ECNU_ZhonghaiZhang` | Arm1_Ring1 | 9 | 3 | 3 | 4 | 1,335 | 0 | 0/0 | 0 | 0 |
| `R1_SWU_ChongLi` | Arm1_Ring1 | 12 | 2 | 2 | 5 | 7 | 0 | 0/0 | 0 | 0 |
| `R3_HIT` | Arm2_Ring3 | 20 | 20 | 20 | 85 | 20,125 | 0 | 0/0 | 0 | 0 |
| `R3_XJTU_Campus` | Arm2_Ring3 | 20 | 20 | 20 | 51 | 16,895 | 0 | 0/0 | **1** | 0 |
| `R3_SCUT` | Arm2_Ring3 | 20 | 20 | 20 | 112 | 19,640 | 0 | 0/0 | 0 | 0 |
| `R3_DUT` | Arm2_Ring3 | 20 | 20 | 20 | 65 | 13,668 | 0 | 1/0 | 0 | **1** |
| **Total** | — | **101** | **85** | **85** | **322** | **71,670** | **0** | **1/0** | **1** | **1** |

> **Arm 1 Rate:** `0/21` OA (`0/5` Excel) new non-seed L1 hits.  
> **Arm 2 Rate:** **`1/80` (1.25%)** verified L1 | **`2/80` (2.50%)** L1+L2.

---

## 2. Verified Findings (Live Crossref Unretracted)

### 2.1 [L1] `R3_XJTU_Campus` — `PMC13150026` (`Xuegang Lu*`, Xi'an Jiaotong University School of Physics)

- **Citation:** *Tough asymmetric thermochromic ionogels via dynamic in situ phase separation for dual-modal smart optical...*, *Nature Communications* **17**, 4124 (2026-03-18)
- **IDs:** DOI [`10.1038/s41467-026-70830-4`](https://doi.org/10.1038/s41467-026-70830-4) | PMID `41844627` | PMCID `PMC13150026`
- **Live Status:** **Unretracted** (Crossref `updated-by = 0`; PubMed `pubtype = ["Journal Article"]`)
- **Workbook:** `41467_2026_70830_MOESM12_ESM.xlsx` | Sheet **`Fig 3e`** | Formulas in sheet: **`0`** | `core.creator = 'Guoli Du'`, `modified = '2025-10-29T02:07:47Z'`
- **Forensic Mechanism (4-way + 2-way 100.00% Bit-Identical FTIR Duplication):**
  - Across all **`3,476 / 3,476`** rows (`649.904–4000 cm⁻¹`):
    - Columns **`D` (`29 ℃`), `E` (`31 ℃`), `F` (`33 ℃`), and `G` (`35 ℃`)** are **100.00% bit-identical IEEE-754 floats** (`1,995` unique numeric values) — spanning right across the reported phase-transition temperature (`LCST ≈ 34 °C`).
    - Columns **`N` (`49 ℃`) and `O` (`50 ℃`)** are **100.00% bit-identical IEEE-754 floats** (`2,032` unique numeric values), while adjacent `47 ℃` (col `M`) is visibly distinct.
- **Visual Verification:** Confirmed against published **Fig. 3e** (`p7-07.jpg`), which plots the continuous temperature-dependent FTIR series (`25 °C` blue → `50 °C` red) to support the claim of peak redshifts in `ν_s(-S=O)` (1348→1346 cm⁻¹) and `ν_as(-N-S)` (1052→1050 cm⁻¹).

![XJTU PMC13150026 Fig 3e clone plot](evidence/XJTU_PMC13150026_Fig3e_clone_plot.jpg)
![XJTU PMC13150026 published Fig 3 page 7](evidence/XJTU_PMC13150026_Fig3_p7-07.jpg)

---

### 2.2 [L2 — Conservative] `R3_DUT` — `PMC13538356` (`Yanbiao Liu*`, Dalian University of Technology)

- **Citation:** *Dynamic chloride coordination enables selective pulsed electrocatalytic upcycling of 4-chlorophenol...*, *Nature Communications* (2026-08-05)
- **IDs:** DOI [`10.1038/s41467-026-76319-4`](https://doi.org/10.1038/s41467-026-76319-4) | PMID `42686783` | PMCID `PMC13538356`
- **Live Status:** **Unretracted** (Crossref `updated-by = 0`; PubMed `pubtype = ["Journal Article"]`)
- **Workbook:** `41467_2026_76319_MOESM5_ESM.xlsx` | Sheet **`Supplementary Fig. 59`** | Formulas in sheet: **`0`** | `core.creator = '王嘉琛'`, `modified = '2026-08-04T07:09:05Z'`
- **Forensic Mechanism (Exact Constant Scalar Ratio Across 18 ReCiPe Impact Categories):**
  - Across **all 18/18** independent ReCiPe LCA impact categories (Global warming, Stratospheric ozone depletion, Ionizing radiation, Ozone formation, PM, Acidification, Eutrophication, Ecotoxicity, Toxicity, Land use, Mineral/Fossil scarcity, Water consumption), **`Ethanol (%) / Methanol (%) = 0.322037`** (range `0.32193–0.32205`, matching exact 5-decimal rounding of a single constant scalar).
  - **Fair-Attribution Classification (L2, not L1):** Real separate Ecoinvent datasets for methanol vs. ethanol cannot yield an identical ratio across 18 distinct impact categories. However, because LCA practitioners occasionally substitute an undisclosed solvent proxy (e.g., scaling a methanol process by relative mass), this is conservatively classified as **L2** pending manual inspection of Supplementary Tables 3–4 (LCI inventory).

![DUT PMC13538356 SFig 59 ratio plot](evidence/DUT_PMC13538356_SFig59_ratio_plot.jpg)

---

## 3. Excluded False Positives (0.0% FP Gate)

- `R3_DUT PMC11560955` ICLAC `'222'` → lattice spacing `0.222 nm` of `Pd3ZnCx` NPs (not cell line `222`).
- `R1_ECNU_ZhonghaiZhang PMC11836052` `SFig. 4` vs `SFig. 13` → same `TiO2 Tube` UV-Vis absorption curve replotted for comparison.
- `R1_ECNU_ZhonghaiZhang PMC12217171` `SFig. 27` vs `SFig. 7` → same `Cu2O` `Before` Cu 2p XPS spectra replotted for before/after comparison.
- `R3_DUT PMC12374972` `Fig. 3a` vs `Fig. S21` → same `0.2 C` curves (`GSCC`/`CC`/`CTS`/`PVDF`) replotted in `Fig. S21`.
- `R3_XJTU_Campus PMC12749129` `SFig. 11` C vs E → shared `Displacement (µm)` x-axis grid.
- `R3_XJTU_Campus PMC13287700` `Fig. S18` → applied electric-field `E (kV/mm)` triangular drive waveforms scaled by nominal peak field (e.g., `60/52 = 1.154`).
- `R3_HIT PMC13601573` `SFig. 2` vs `Fig. 3c` → same `Initial` sample FTIR spectrum replotted.
- `R3_HIT PMC12855290` `SFig. 16` vs `SFig. 50` → same original `PIM` membrane FTIR spectrum replotted.
