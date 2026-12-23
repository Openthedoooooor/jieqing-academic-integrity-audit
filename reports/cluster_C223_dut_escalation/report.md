# Cluster C223 Report — Dalian University of Technology (DUT) Clustered Escalation

## Executive Summary

Following `C213` (`DUT`: `2/20 = 10.0%` *Nature Communications* 2026 L1s — `PMC13396357` `Yang Hou` and `PMC13507094` `Tian Liu`), Cluster **C223** executed a zero-overlap, 0.0%-FP escalation across **29 newly scanned Source Data Excel papers (`51` unique OOXML workbooks, `99` non-empty `<f>` tags)** on remote server **R2**:

- **Total C223 Yield**: **`3 / 29` (`10.34%`)** hard verified **`L1`** violations (**`26 / 29 = 89.66%` CLEAN**, **`0` `L2`**), confirming **both** the Ring-1 (`Yang Hou` ZJU college network) and Ring-3 (`DUT` Chemistry/ChemEng/Bioeng baseline) signals at **~10% conversion rate**.
- **Strict Exclusions Enforced**: Excluded both C213 seed papers (`PMC13396357`, `PMC13507094`), all `20` C213 DUT papers (`20` distinct last-author PIs), and `1,618` prior audited PMCs (`doi_overlap == 0`, `pmid_overlap == 0`).

| Hub / Arm | EuropePMC OA Candidates | Skipped (Seed / Prior) | Excel Papers Scanned | Workbooks Scanned | Clean | `L1` Count | `L1` Rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Arm1A `Tian Liu`** (DUT Bioeng) | 12 | 2 (`PMC13507094`, `PMC11772616` C186) | 0 | 0 | 0 | 0 | — |
| **Arm1B `Yang Hou`** (ZJU Chem/Bioeng) | 37 | 3 (`PMC13396357`, `PMC13845060` C218, `PMC12630917` C198) | **9** | **17** | **8** | **1** | **11.11%** |
| **Arm1C `Xinyue Wang`** (DUT Panjin) | 2 | 1 (`PMC13396357`) | 0 | 0 | 0 | 0 | — |
| **Arm1C `Senlin Chu`** (ZJU/DUT) | 2 | 2 (`PMC13396357`, `PMC10798983` deduped to Arm1B) | 0 | 0 | 0 | 0 | — |
| **Arm2 `DUT` Chem/ChemEng/Bioeng Baseline** (20 distinct last PIs, 2025–2026) | 144 | 0 | **20** | **34** | **18** | **2** | **10.00%** |
| **TOTAL C223** | **197** | **8** | **29** | **51** | **26** | **3** | **10.34%** |

---

## Verified `L1` Findings (0.0% FP, All Visually Verified)

### 1. `C223-L1-01` — `PMC13824453` (`Arm1B_YangHou`, *Nature Communications* 2026)
- **DOI**: `10.1038/s41467-026-79066-8`
- **Title**: *Toughening alkali-activated construction materials using nanocarbon composites from red mud-catalyzed plastic waste upcycling*
- **Fair Attribution**: First author `Mingyue Yan` (`creator/lastModifiedBy=Mingyue Yan`); corresponding authors `Chen Sun` (`sunchen1@zju.edu.cn`) and `Bin Yang` (`keyangb@zju.edu.cn`, Zhejiang University); **`Yang Hou` is middle co-author** (same ZJU College of Chemical & Biological Engineering).
- **Anomaly (`BIT_IDENTICAL_XRD_SPECTRUM`, `P < 1e-300`)**: In `41467_2026_79066_MOESM3_ESM.xlsx`, sheet **`Figure S12`** (`panel S12a` XRD, `2θ = 10.00°–80.00°`, step `0.02°`, `n = 3,501` pts), **`PE/RM` (col B) and `PE/HF` (col C) are bit-identical across `3,501 / 3,501` points** (`3,501` unique 5-dp values, `max |B − C| = 0.0000000000`), while `PE/HA` (col D) is completely distinct (`max |B − D| = 157,380.0`). Zero formulas (`<f> = 0`).
- **Evidence**: [PMC13824453_FigS12a_overlay.jpg](evidence/PMC13824453_FigS12a_overlay.jpg)

### 2. `C223-L1-02` — `PMC13527068` (`Arm2_DUT_Baseline`, *Nature Communications* 2026)
- **DOI**: `10.1038/s41467-026-76170-7`
- **Title**: *Reaction-induced surface/subsurface indium species formation on ZrO2 for enhanced CO2 hydrogenation to methanol*
- **Fair Attribution**: First author `Jianyang Wang` (`lastModifiedBy=wang jianyang`); corresponding authors `Qiang Fu` (`qfu@dicp.ac.cn`) and `Xinhe Bao` (`xhbao@dicp.ac.cn`) at **DICP CAS**; **DUT role is middle co-author `Chengxiang Liu`** (`Aff3`, School of Chemistry, DUT).
- **Anomaly (`LIVE_SHARED_OFFSET_FORMULA`, `P < 1e-300`)**: In `41467_2026_76170_MOESM3_ESM.xlsx`, sheet **`Fig. 6e`** (*"Time evolution of the integrated intensities of surface formate (HCOO\*) and methoxy (CH3O\*) species for ZrO2@InOx"*):
  - Cell `C3` contains live OOXML formula **`<f>B3-0.03</f>`**.
  - Cells `C4:C52` contain live shared formula **`<f t="shared" ref="C4:C52" si="0">B4-0.03</f>`**.
  - Across all **`25 / 25` data rows (`TOS = 1–120 min`)**, `CH3O*` equals `HCOO* − 0.0300000000` (`std = 0.0`), and trailing empty rows **`C28:C52`** literally contain stray **`-0.03`** values from dragging the formula past `B27`.
  - Both adjacent controls (`Fig. 6d` `In2O3` and `Fig. 6f` `In-ZrO2@InOx`) exhibit completely **independent** `HCOO*` and `CH3O*` curves.
  - Visually confirmed on 300-DPI PDF page 9 (`Fig. 6e`): during `t = 0–120 min` (`CO2+H2`), the published red and blue curves run strictly parallel.
- **Evidence**: [PMC13527068_Fig6e_overlay.jpg](evidence/PMC13527068_Fig6e_overlay.jpg), [PMC13527068_Fig6_crop.jpg](evidence/PMC13527068_Fig6_crop.jpg)

### 3. `C223-L1-03` — `PMC12722310` (`Arm2_DUT_Baseline`, *Nature Communications* 2025)
- **DOI**: `10.1038/s41467-025-66466-5`
- **Title**: *Region-specific defect engineering of Bi2W1-xO6-γ induces nanoscale electric fields and surface active-sites for enhanced visible-light oxidation of salt-lake flotation agents*
- **Fair Attribution**: First author `Liang Ma` (ISL CAS / UCAS); co-corresponding authors `Siyuan Zhang` (`siyuanzh@isl.ac.cn`, `lastModifiedBy=zhang siyuan`), **`Jungang Hou` (`jhou@dlut.edu.cn`, State Key Laboratory of Fine Chemicals, DUT)**, `Weidong Shi` (`swd1978@ujs.edu.cn`, JUST), and `Xiushen Ye` (`yexs@isl.ac.cn`, ISL CAS).
- **Anomaly (`EXACT_AFFINE_XPS_SCALING`, `P < 1e-300`)**: Zero-formula (`<f> = 0`) workbook `41467_2025_66466_MOESM7_ESM.xlsx` generates 3 "distinct" samples from a single spectrum via exact affine transforms reproducing identical shot noise across **`401 / 401` binding-energy points** in **both** XPS figures:
  - **`Sheet5` (`Supplementary Fig. 12`, W 4f XPS)**:
    - `Sample 2 (G) = 0.967 * Sample 1 (B) + 0.006` (`max |res| = 1.46e-11`)
    - `Sample 3 (L) = 1.038 * Sample 1 (B) − 0.005` (`max |res| = 3.64e-11`)
    - Background columns `E vs J/O` obey the **exact same** affine parameters (`max |res| <= 7.3e-12`).
  - **`Sheet6` (`Supplementary Fig. 13`, O 1s XPS)**:
    - `Sample 2 (G) = 1.240 * Sample 1 (B) + 0.052` (`max |res| = 8.73e-11`)
    - `Sample 3 (L) = 1.26604 * Sample 1 (B) + 0.03309` (**`1.240 × 1.021 = 1.26604`**, `max |res| = 4.80e-6`)
    - Background columns `E vs J/O` obey the **exact same** affine parameters.
- **Evidence**: [PMC12722310_XPS_affine_overlay.jpg](evidence/PMC12722310_XPS_affine_overlay.jpg)

---

## Methodological & Zero-FP Notes
1. **Fair Attribution**: Across all 3 `L1` hits, institutional roles are strictly distinguished (`primary/corresponding` vs `middle co-author`). Notably, `PMC13527068` is led by DICP CAS (`Qiang Fu`/`Xinhe Bao`) with a DUT middle co-author, and `PMC13824453` is led by ZJU (`Bin Yang`/`Chen Sun`) with `Yang Hou` as middle co-author.
2. **All Benign Traps Ruled Out**: Monotonic X-axes (`2θ`, `BE`, `k`, `Frequency`), XPS envelope/fitting sums, stacked waterfall plots, and calibration lines (`PMC12307728` `Fig. S34a` linear fit) were explicitly excluded.
3. **Note on `PMC13527068` `Fig. 4f`**: Ar XPS columns `B:H` (7 columns, `n=361`) are bit-identical raw exports; recorded as a secondary note without double-counting the paper.
4. **Live Status**: No retraction or corrigendum banners were detected for any of the 3 `L1` papers via EuropePMC/Crossref/Nature checks (note: R2 Crossref API intermittently rate-limited `CHECK_ERR`, so EuropePMC + live Nature HTML check were used to verify the 3 `L1` papers).
