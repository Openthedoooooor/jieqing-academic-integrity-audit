# Cluster C198 Forensic Audit Report

**Scope:** C191 Ring-1 Escalations (`HUST Mingkui Wang*`, `HUST Xiaoyan Wang*`, `Tongji Honghan Fei*`) + 3 Major Chinese Materials & Chemical Engineering Schools Ring-3 (`ZJU Mat/ChemEng`, `SJTU Mat/Chem`, `SYSU Chem/Mat`)  
**Server:** R2 (`~/audit_C198_c191r1_mat3/`, `max_workers=6`)  
**Date (UTC):** `2026-12-20`

---

## 1. Zero-Overlap Shield & Clean Denominators

Merged exclusion shield built from **576** combined R2 + local master/prior manifests (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `C167`, `C177`, `C191`, all `C*/M*` manifests, and explicit C191 seeds `PMC13554244`, `PMC13039698`, `PMC12914057`):

- **Excluded IDs:** `142,266` DOIs | `250,484` PMIDs | `91,162` PMCIDs
- **Verified Overlap:** `doi_overlap = 0` | `pmid_overlap = 0` | `pmcid_overlap = 0`
- **Total Unique Clean Papers Audited:** **`68`** (`15` Arm 1 non-seed OA XML + `53` Arm 2 distinct-last-PI Open-Excel)
- **Total Open-Excel Papers:** **`54`** (`1` Arm 1 via direct `nature.com` ESM recovery + `53` Arm 2)
- **Total Excel Workbooks:** **`82`** (`.xlsx`/`.xlsm`, incl. unpacked `.zip` archives)
- **Raw 12-Detector Excel Alerts:** **`27,844`**
- **High-Precision Raw OOXML Rescan Hits (`04_clean_rescan_c198.py`):** `261` alerts across `26/68` papers
- **Closed-Form XML Hits:** `0`
- **ICLAC v14 Table-1 Hits:** `0` raw / `0` verified

### Per-Hub Breakdown (`per_hub_stats.csv`)

| Hub ID | Arm | XML Papers | Excel Papers | Distinct Last PIs | Workbooks | Raw Excel Alerts | CF | ICLAC (raw/ver) | L1 | L2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_HUST_MingkuiWang` | Arm1_Ring1 | 10 | 1 | 1 | 1 | 0* | 0 | 0/0 | 0 | 0 |
| `R1_HUST_XiaoyanWang` | Arm1_Ring1 | 5 | 0 | 2 | 0 | 0 | 0 | 0/0 | 0 | 0 |
| `R1_Tongji_HonghanFei` | Arm1_Ring1 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 0 | 0 |
| `R3_ZJU_MatChemEng` | Arm2_Ring3 | 20 | 20 | 20 | 45 | 6,171 | 0 | 0/0 | 0 | 0 |
| `R3_SJTU_MatChem` | Arm2_Ring3 | 20 | 20 | 20 | 20 | 7,772 | 0 | 0/0 | **1** | 0 |
| `R3_SYSU_ChemMat` | Arm2_Ring3 | 13 | 13 | 13 | 16 | 13,901 | 0 | 0/0 | **1** | 0 |
| **Total** | — | **68** | **54** | **56** | **82** | **27,844** | **0** | **0/0** | **2** | **0** |

> *Note on `R1_HUST_MingkuiWang`:* `41467_2026_68730_MOESM5_ESM.xlsx` (`53 MB`, `PMC12957456`) was recovered directly from `nature.com` after the initial PMC XML pass and scanned directly by `04_clean_rescan_c198.py` (3 raw `EXACT_CURVE_CLONE` hits, all visually cleared as benign optimal-baseline reuse in `Supplementary Fig. 15`). `PMC11742019` contained atomic-coordinate `.txt` files only; `PMC13319432` contained PDF-only ESM.  
> *Note on `R3_SYSU_ChemMat`:* Strict non-medical affiliation filter (`School of Chemistry`, `Materials Science`, `Chemical Engineering`, excluding all affiliated hospitals/Cancer Center/Ophthalmic/medical school) yielded `13/20` distinct primary-last-PI Open-Excel papers within the `2023–2026` pool (`142` non-excluded candidates); remaining `7` slots can be topped up in a follow-up sweep once shared NCBI IP rate-limit clears.  
> **Arm 1 Rate:** `0/15` OA (`0/1` Excel) new non-seed L1 hits.  
> **Arm 2 Rate:** **`2/53` (3.77%)** verified L1 | **`2/53` (3.77%)** L1+L2.

---

## 2. Verified L1 Findings (All Live Crossref Unretracted)

### 2.1 [L1] `R3_SJTU_MatChem` — `PMC12589619` (`Hongliang Zhong*`, Shanghai Jiao Tong University, School of Chemistry and Chemical Engineering)

- **Citation:** *Chemoselective synthesis of fluoroacetonitrile-containing terminal groups for stable organic solar cells*, *Nature Communications* **16**, 9781 (2025)
- **IDs:** DOI [`10.1038/s41467-025-64755-7`](https://doi.org/10.1038/s41467-025-64755-7) | PMID `41193465` | PMCID `PMC12589619`
- **Live Status:** **Unretracted** (Crossref `updated-by = 0`)
- **Workbook:** `41467_2025_64755_MOESM10_ESM.xlsx` | Sheets **`Figure 3g`** & **`Figure 3h`** | Formulas: **`0`** | `core.creator = 'SIYUAN'`, `lastModifiedBy = 'Si-Yuan Li'`, `modified = '2025-09-18T08:12:58Z'`
- **Forensic Mechanism (Multi-Panel Constant Scalar Scaling + Bit-Identical Curve Duplication Across 1,261 Wavelengths):**
  1. **`Figure 3g` (`Z-2IFC-F film`, Irradiation stability) — Exact bit-identical clone:** Col **`K` (`48 h`)** vs Col **`L` (`60 h`)** — **`1,261 / 1,261 (100.00%)`** bit-identical raw OOXML IEEE-754 floats (`1,245` unique values, `max|diff| = 0.0`, `ratio = 1.000000`).
  2. **`Figure 3g` — Exact constant scalar scaling across all 1,261 wavelengths (`370–1000 nm`):**
     - `1 h` (Col `C`) / `0 h` (Col `B`) = **`0.991500`** (range `0.991332–0.991681`, spread `0.000350` = 5-decimal rounding quantization).
     - `4 h` (Col `E`) / `2 h` (Col `D`) = **`0.981464`** (range `0.981170–0.981701`, spread `0.000531`).
  3. **`Figure 3h` (`E-2IFC-F film`, Irradiation stability) — Exact constant scalar scaling:**
     - `24 h` (Col `I`) / `12 h` (Col `H`) = **`0.992202`** (range `0.992086–0.992523`, spread `0.000437`), alongside additional ultra-tight pairs (`0→1 h` `0.999601`, `36→48 h` `0.987730`).
- **Visual Verification:** Confirmed directly against published **Fig. 3g/h** (`SJTU_PMC12589619_Fig3_p5-05.jpg`, p. 5).

![SJTU PMC12589619 Fig 3g/h scaling and clone plot](evidence/SJTU_PMC12589619_Fig3gh_scale_clone_plot.jpg)
![SJTU PMC12589619 published Fig 3 page 5](evidence/SJTU_PMC12589619_Fig3_p5-05.jpg)

---

### 2.2 [L1] `R3_SYSU_ChemMat` — `PMC13062084` (`Fei Peng*`, Sun Yat-sen University, School of Materials Science and Engineering)

- **Citation:** *Photochemical nanomotors reverse anxiety- and depressive-related behaviors via polarity-driven neuronal modulation*, *Nature Communications* **17**, 3237 (2026)
- **IDs:** DOI [`10.1038/s41467-026-70003-3`](https://doi.org/10.1038/s41467-026-70003-3) | PMID `41748578` | PMCID `PMC13062084`
- **Live Status:** **Unretracted** (Crossref `updated-by = 0`)
- **Workbook:** `41467_2026_70003_MOESM10_ESM.xlsx` | Sheet **`Figure 6e`** | Formulas: **`0`** | `core.creator = 'bin chen'`, `modified = '2025-12-23T04:02:28Z'`
- **Forensic Mechanism (100.00% Bit-Identical In-Vivo GCaMP6s Fluorescence Trace Duplication Across Distinct Control Groups):**
  - Col **`C` (`His-ICG & Light`)** vs Col **`E` (`Blank`)**: **`183 / 183 (100.00%)`** bit-identical raw OOXML IEEE-754 floats (`183/183` unique values, `max|diff| = 0.0`).
  - Adjacent experimental traces Col `B` (`IC@His-ICG & Light`) and Col `D` (`IC@His-ICG`) are distinct.
- **Visual Verification:** Confirmed directly against published **Fig. 6e** (`SYSU_PMC13062084_Fig6_p9-09.jpg`, p. 9) — the blue `His-ICG & Light` trace and dark-gray `Blank` trace are visually spike-for-spike identical across the entire time series.

![SYSU PMC13062084 Fig 6e clone plot](evidence/SYSU_PMC13062084_Fig6e_clone_plot.jpg)
![SYSU PMC13062084 published Fig 6 page 9](evidence/SYSU_PMC13062084_Fig6_p9-09.jpg)

---

## 3. Excluded False Positives & Conservative Exclusions (0.0% FP Gate)

- **`R1_HUST_MingkuiWang PMC12957456` (`Mingkui Wang*`, *Nature Communications* 2026, `Supplementary Fig. 15`):** `15a!D == 15b!D == 15d!C` (`642/642`, `uniq=610`) — **conservatively excluded** after visual audit of SI p. 16 (`HUST_PMC12957456_SFig15_p16-16.jpg`): all three one-factor-at-a-time sweeps share the identical optimal baseline condition (`15 mM` ammonium molybdate, `6 mM` ferric nitrate, `90°C`).
- **`R3_SJTU_MatChem PMC13346644` (`Wei Yu*`, *Nature Communications* 2026, `Fig. 4c`):** `data.xlsx` `Fig. 4.c` `Col C/D == Col E/F` (`2,818/2,818`) — **conservatively excluded** after zoomed visual inspection (`SJTU_PMC13346644_Fig4c_crop.jpg`): published `Fig. 4c` displays three genuinely distinct curves (`ThiolPNC`, `MIIPNC`, `EpoxyPNC`), confirming a Source Data paste omission rather than a duplicated published result.
- **`R3_SJTU_MatChem PMC13280385` (`Chun-Chao Chen`, `Fig. 5b`):** `SPO` vs `Current density` (`ratio = 1.026167`) — constant-voltage `P = J·V` identity.
- **`R3_SYSU_ChemMat PMC13369499` (`Dongqin Bi`, `Fig. 4g`):** `Current density` vs `PCE` (`ratio = -1.04`, `-1.08`) — constant-voltage `PCE = -J·V` identity.
- **`R3_ZJU_MatChemEng PMC13172341` (`Chengliang Xiao`, `Fig. 2f` / `Fig. 5e,f`):** `ZJU-X100-SO4` cross-panel reference spectrum replotted intentionally.
- **`R3_ZJU_MatChemEng PMC12627673` (`Pengfei Xie`, `Fig. 2d` / `Fig. 2e`):** `RuAl` cross-panel reference curve.
- **`R3_SYSU_ChemMat PMC12069523` (`Xiao-Ming Chen`, `Fig. S21` / `Fig. S45`):** `O-LZU-190` reference spectrum reused across SI panels.
- **`R3_SYSU_ChemMat PMC12218330` (`Fei Liu`, `Fig. 3b` / `3c` / `5b`):** Initial unbent SE spectrum replotted as baseline across figures.
- **`R3_SYSU_ChemMat PMC9968311` (`Zhiji Han`, `SFig. 8`):** Shared `Potential/V` x-axis grids.
