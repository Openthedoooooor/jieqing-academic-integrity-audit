# Cluster C191 Forensic Audit Report

**Scope:** C186 Ring-1 Escalation (`XJTU Xuegang Lu*`) + Final 4 Major 985 Engineering/Science Campuses Ring-3 (`SEU`, `HUST Campus`, `Tongji Campus`, `UESTC`)  
**Server:** R2 (`~/audit_C191_seu_hust_tongji_uestc/`, `max_workers=6`)  
**Date (UTC):** `2026-12-20`

---

## 1. Zero-Overlap Shield & Clean Denominators

Merged exclusion shield built from **62** master/prior manifests (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `C186`, `C180`, `C184`, all `C*/M*` manifests on R2, and explicit seeds including C186 L1 hit `10.1038/s41467-026-70830-4` / `PMC13150026` / `41844627`):

- **Excluded IDs:** `79,374` DOIs | `84,138` PMIDs | `43,707` PMCIDs
- **Verified Overlap:** `doi_overlap = 0` | `pmid_overlap = 0` | `pmcid_overlap = 0`
- **Affiliation Exclusion Audit:** `0` violations (strictly excluded Zhongda Hospital, Tongji Medical College, Tongji Hospital, Union Hospital, Bo Huang, Tongji affiliated hospitals, and Sichuan Provincial People's Hospital)
- **Total Unique Clean Papers Audited:** **`83`** (`3` Arm 1 non-seed OA XML + `80` Arm 2 distinct-last-PI Open-Excel)
- **Total Excel Workbooks:** **`206`** (`.xlsx`/`.xlsm`, incl. unpacked `.zip` Source Data archives)
- **Raw 12-Detector Excel Alerts:** `66,810`
- **Closed-Form XML Hits:** `0`
- **ICLAC v14 Table-1 Hits:** `0` raw / `0` verified

### Per-Hub Breakdown (`per_hub_stats.csv`)

| Hub ID | Arm | XML Papers | Excel Papers | Distinct Last PIs | Workbooks | Raw Excel Alerts | CF | ICLAC (raw/ver) | L1 | L2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_XJTU_XuegangLu` | Arm1_Ring1 | 3 | 1 | 1 | 1 | 2,446 | 0 | 0/0 | 0 | 0 |
| `R3_SEU` | Arm2_Ring3 | 20 | 20 | 20 | 55 | 6,164 | 0 | 0/0 | 0 | 0 |
| `R3_HUST_Campus` | Arm2_Ring3 | 20 | 20 | 20 | 27 | 21,462 | 0 | 0/0 | **2** | 0 |
| `R3_Tongji_Campus` | Arm2_Ring3 | 20 | 20 | 20 | 41 | 22,075 | 0 | 0/0 | **1** | 0 |
| `R3_UESTC` | Arm2_Ring3 | 20 | 20 | 20 | 82 | 14,663 | 0 | 0/0 | 0 | 0 |
| **Total** | — | **83** | **81** | **81** | **206** | **66,810** | **0** | **0/0** | **3** | **0** |

> **Arm 1 Rate:** `0/3` OA (`0/1` Excel) new non-seed L1 hits.  
> **Arm 2 Rate:** **`3/80` (3.75%)** verified L1 | **`3/80` (3.75%)** L1+L2.

---

## 2. Verified L1 Findings (All Live Crossref Unretracted)

### 2.1 [L1] `R3_HUST_Campus` — `PMC13039698` (`Xiaoyan Wang*`, Huazhong University of Science and Technology Campus)

- **Citation:** *Synthesis of covalent organic frameworks for photocatalytic hydrogen peroxide production guided by large language models*, *Nature Communications* (2026)
- **IDs:** DOI [`10.1038/s41467-026-69549-z`](https://doi.org/10.1038/s41467-026-69549-z) | PMID `41723143` | PMCID `PMC13039698`
- **Live Status:** **Unretracted** (Crossref `updated-by = 0`)
- **Workbook:** `41467_2026_69549_MOESM6_ESM.xlsx` | Sheet **`Figure S7`** | Formulas in sheet: **`0`** | `core.creator = 'AUTUMN'`, `lastModifiedBy = 'Chang SHU'`, `modified = '2026-01-13T07:57:10Z'`
- **Forensic Mechanism (Double Cross-Condition & Cross-Material 100.00% Bit-Identical FTIR Duplication):**
  1. **Cross-condition (`Figure S7a`, `Thz-COF`):** Col **`B` (`30wt% H2O2`)** vs Col **`F` (`1M NaOH`)** — **`1,866 / 1,866 (100.00%)`** bit-identical raw OOXML IEEE-754 floats (`1,442` unique values, `max|diff| = 0.0`). Adjacent control `H` (`Thz-COF` pristine, `1,535` unique) is distinct.
  2. **Cross-material (`Figure S7a` vs `Figure S7b`):** Col **`D` (`Thz-COF`, `1M HCl`)** vs Col **`N` (`Imi-COF`, pristine)** — **`1,866 / 1,866 (100.00%)`** bit-identical raw OOXML IEEE-754 floats (`1,409` unique values, `max|diff| = 0.0`).

![HUST PMC13039698 Fig S7 clone plot](evidence/HUST_PMC13039698_FigS7_clone_plot.jpg)

---

### 2.2 [L1] `R3_Tongji_Campus` — `PMC12914057` (`Honghan Fei*`, Tongji University Campus, Shanghai)

- **Citation:** *Nature Communications* **17**, 1743 (2026)
- **IDs:** DOI [`10.1038/s41467-026-68450-z`](https://doi.org/10.1038/s41467-026-68450-z) | PMID `41540018` | PMCID `PMC12914057`
- **Live Status:** **Unretracted** (Crossref `updated-by = 0`; PubMed `pubtype = ["Journal Article"]`)
- **Workbook:** `41467_2026_68450_MOESM5_ESM.xlsx` | Sheet **`Figure 3f`** | Formulas in sheet: **`0`**
- **Forensic Mechanism (Exact Constant Irrational Scalar Ratio Across 3,541/3,541 Timestamps):**
  - Across **ALL `3,541 / 3,541` rows** (`t = 7.0–361.0 s`, `2,172` unique noisy points), Col **`F` (`TJU-59(Br)-Fe(tpy)2 (NIR)`, `Current density (μA cm-2)`)** divided by Col **`B` (`TJU-60(I)-Fe(tpy)2 (UV-vis-NIR)`, `Current density (μA cm-2)`)** equals **`2.46438197`** (range `2.46437973–2.46438425`, max rounding residual `< 3e-6`).
  - Adjacent controls `D` (`TJU-60(I)-Fe(tpy)2 (NIR)`, `1,378` unique) and `H` (`TJU-50(Cl)-Fe(tpy)2 (NIR)`, `1,652` unique) are distinct.
  - Visually confirmed against published **Fig. 3f** (`PMC12914057_Fig3-05.jpg`, p. 5), which plots both curves as independent photoresponse measurements across two different MOFs and two different excitation bands (`UV-vis-NIR` vs `NIR`).

![Tongji PMC12914057 Fig 3f ratio plot](evidence/Tongji_PMC12914057_Fig3f_ratio_plot.jpg)
![Tongji PMC12914057 published Fig 3 page 5](evidence/PMC12914057_Fig3-05.jpg)

---

### 2.3 [L1] `R3_HUST_Campus` — `PMC13554244` (`Mingkui Wang*`, Huazhong University of Science and Technology Campus)

- **Citation:** *Regulating lattice evolution via an ordered two-dimensional intermediate phase for resilient perovskite solar cells*, *Nature Communications* **17**, 9624 (2026)
- **IDs:** DOI [`10.1038/s41467-026-76425-3`](https://doi.org/10.1038/s41467-026-76425-3) | PMID `42711305` | PMCID `PMC13554244`
- **Live Status:** **Unretracted** (Crossref `updated-by = 0`; PubMed `pubtype = ["Journal Article"]`)
- **Workbook:** `41467_2026_76425_MOESM4_ESM.xlsx` | Sheets **`Supplementary Figure 20`** & **`Figure1c`** | Formulas: **`0`** | `core.creator = 'XiaoTing Ma'`, `modified = '2026-07-21T13:20:21Z'`
- **Forensic Mechanism (Dual Independent Anomalies):**
  1. **`Supplementary Figure 20` (GIXRD cross-state bit-identical clone):** Col **`C` (`Control-Light`, `1.2°`)** vs Col **`I` (`Control-Dark`, `2.8°`)** — **`201 / 201 (100.00%)`** bit-identical raw OOXML IEEE-754 floats (`103` unique values). Visually confirmed in published **Supplementary Fig. 20a/b** (SI p. 24).
  2. **`Figure1c` (in-situ XRD exact rational scaling):** Col **`K` / Col `H` = `1.86666667` (`= 28/15`)** across **ALL `845 / 845` rows** (`2θ = 5.03°–16.00°`, `785` unique noisy intensity points; range `1.866553–1.866781`).

![HUST PMC13554244 Fig 1c and SFig 20 plot](evidence/HUST_PMC13554244_Fig1c_SFig20_plot.jpg)
![HUST PMC13554244 published Fig 1 page 3](evidence/PMC13554244_Fig1-03.jpg)
![HUST PMC13554244 published SFig 20 page 24](evidence/PMC13554244_SFig20-24.jpg)

---

## 3. Excluded False Positives & Conservative Exclusions (0.0% FP Gate)

- `R3_UESTC PMC11436765` (`Chunhua Cui`, `Fig. 7b`): Col `F` inside `2 min` block equals `20 min` Col `I` (`2,000/2,000`) — **conservatively excluded** after visual inspection of published `Fig. 7b` (`PMC11436765_Fig7-5.jpg`) showed a tiny `2 min` signal consistent with `F` being an unplotted staging copy rather than the published `2 min` curve.
- `R3_SEU PMC13534445` (`Tie Jun Cui`, `Fig. 2c`/`2f`): Theoretical vs Simulated DFT Fourier magnitude (`med_ratio = 1.00000000`) — benign numerical agreement in EM-wave simulation.
- `R3_SEU PMC13201628` (`Yongping Chen`, `Fig. 6e`): `5-unit` vs `10-unit` parabolic `P=I·V` curves (`I` ratio `0.834–0.849`, `P` ratio `1.660628`).
- `R3_HUST_Campus PMC13590496` (`Jie Deng`, `Fig. 4E`/`4G`): Normalized vs raw fluorescence intensity (expected constant normalization factor).
- `R3_HUST_Campus PMC13720190` (`Jiangjiang Duan`, `Fig. 4f`): Discharge capacity vs CE (%) with constant Charge capacity (`9.20236 Ah L⁻¹`) — arithmetic identity.
- `R3_Tongji_Campus PMC13598094` (`Yuping Qiu`, `SFig. 6/15/16`): Shared XPS Binding Energy x-axis grids.
- `R3_Tongji_Campus PMC13683360` (`Fan Lü`, `Dataset S2`): Total sequencing (`bp`) = `150 ×` paired reads (exact read length identity).
- `R3_UESTC PMC10541446` (`Yong Zhang`, `GUIDE-Seq`): Live percentage formulas (`100*H3/1479`, `100*H77/3541`) — benign read-fraction calculation.
- `R3_UESTC PMC11303518` (`Weizhao Cai`, `Fig. 4`): `err = 0.004 × Bandgap` — constant 0.4% error bar.
- `R3_UESTC PMC10762151` (`Qiye Wen`, `FigureS17a`): `PAM` vs `PAM Debye fitting` — plotting/fit reference copy.
- `R3_Tongji_Campus PMC12475162` (`Tongqing Yang`, `Figure S13`): Shifted reference curve (`ratio = 0.991337`).
