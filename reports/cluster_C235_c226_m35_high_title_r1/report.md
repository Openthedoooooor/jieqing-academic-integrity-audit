# Cluster C235 — High-Title PI Ring-1 Escalations (from C226 & M35)

**Execution Server:** R2 (104 CPUs, 503 GiB RAM)  
**Period:** 2019–2026 non-seed OA Source Data Excels (`Nature Communications`, *Nature* portfolio, Springer Nature, EMBO)  
**Seeds Strictly Excluded (4/4):** `PMC12284097` (Bin Ding), `PMC11082236` (Shichun Mu), `PMC11316771` (Tao Wang), `10.1038/s41590-023-01687-8` / PMID `38012418` (Jin Zhang, `M35-055`).

---

## 1. Per-PI Clean Denominators & Summary

| PI | Institution | Non-Seed Papers | Workbooks | Corr. Papers | **L1** | L2 | Clean | Errata (Unrelated) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **Bin Ding (丁彬)** | Donghua University | 8 | 8 | 6 | **0** | 0 | 8 | 0 |
| **Shichun Mu (木士春)** | Wuhan University of Technology | 1 | 2 | 0 | **1** | 0 | 0 | 1 |
| **Tao Wang (王涛)** | Wuhan University of Technology (Materials/Solar) | 1 | 1 | 1 | **1** | 0 | 0 | 0 |
| **Jin Zhang (张进)** | Zhejiang University School of Medicine (Stem Cell/Liangzhu) | 11 | 46 | 8 | **1** | 0 | 10 | 1 |
| **Total** | **DHU / WHUT / ZJU** | **21** | **57** | **15** | **3** | **0** | **18** | **2** |

---

## 2. Verified New L1 Hits (100% Visually Verified, 0.0% FP)

### L1-1: `PMC11584716` (`10.1038/s41467-024-54513-6`, *Nature Communications* 2024)
- **Target PI:** **Shichun Mu (木士春)**, WHUT — **Co-author (NOT corresponding author)**
- **Fair Attribution:** Corresponding authors are `Suli Liu`, `Dingsheng Wang`, and `Zhihui Dai` (Nanjing Tech / Tsinghua). WHUT co-authors include Xueqin Mu (co-first), Hongyu Zhao, and Shichun Mu.
- **Workbook / Sheet:** `41467_2024_54513_MOESM5_ESM.xlsx` (`<f>=0`), `Fig.3h`
- **Forensic Finding:** Published **Fig. 3h** (p. 5, visually verified) plots HER polarization curves (`E` vs `j`) of PtRuNi-Oₓ in distinct alkaline electrolytes. Across **ALL 1,000/1,000 consecutive rows (2,000/2,000 cells; 810 unique noisy current values spanning `-881.28571` to `+0.43957`, `std = 278.8490`)**, **`wastewater` (`C5:D1004`)** and **`MeOH` (`I5:J1004`)** are **100.0% bit-for-bit identical** (`max |Δj| = 0.0`, `P < 1e-300`).
- **Erratum Status:** Author Correction `10.1038/s41467-025-55867-1` (2025-01-09) corrected only the spelling of author `Zhihui Dai` (from `Zhuhui Dai`), leaving `Fig.3h` unmentioned.
- **Evidence:** [PMC11584716_Fig3h_pub.jpg](evidence/PMC11584716_Fig3h_pub.jpg), [PMC11584716_Fig3h_overlay.jpg](evidence/PMC11584716_Fig3h_overlay.jpg)

### L1-2: `PMC10562425` (`10.1038/s41467-023-42071-2`, *Nature Communications* 2023)
- **Target PI:** **Tao Wang (王涛)**, WHUT — **SOLE Corresponding Author (`Correspondence to Tao Wang`)**
- **Workbook / Sheet:** `41467_2023_42071_MOESM4_ESM.xlsx` (`<f>=0`), `Supplementary Fig. 15` (electron mobility SCLC curves)
- **Forensic Finding:** Two distinct acceptor material systems — **`PM6/C5-16` & `PM6+INMB-F/C5-16` (`M3:O33`)** vs **`PM6/L8-BO` & `PM6+INMB-F/L8-BO` (`P3:R33`)** — are **100.0% bit-for-bit identical across ALL 31/31 rows × 3 columns (93/93 cells, 31 unique values to 5 dp, BOTH X-axis and BOTH J¹/² curves; `max |Δ| = 0.0`, `P < 1e-200`)**.
- **Pattern Match:** Exact same modality & figure type (SCLC electron mobility curve duplication/scaling) as Tao Wang's C226 seed paper `PMC11316771` (`1.400000×` scaling in `Supplementary Fig. 10b`).
- **Erratum Status:** None.
- **Evidence:** [PMC10562425_SuppFig15_pub.jpg](evidence/PMC10562425_SuppFig15_pub.jpg), [PMC10562425_SuppFig15_overlay.jpg](evidence/PMC10562425_SuppFig15_overlay.jpg)

### L1-3: `PMC11087505` (`10.1038/s41467-024-48282-5`, *Nature Communications* 2024)
- **Target PI:** **Jin Zhang (张进)**, Zhejiang University School of Medicine — **Last / Co-corresponding Author** (`Zhihong Liu`, `Yuanhua Huang`, `Jin Zhang`)
- **Workbook / Sheet:** `41467_2024_48282_MOESM3_ESM.xlsx` (0 formulas in `fig2i`; 40 formulas elsewhere), `fig2i`
- **Forensic Finding:** Published **Fig. 2i** (p. 4, visually verified) plots `-log10(JSD)` across doublet rates (`0.05` vs `0.10`, etc.) with SD of 3 technical subsampling reruns. Two distinct doublet-rate conditions — **`c4d0.05_2` (`E2:E12`)** and **`c4d0.10_2` (`H2:H12`)** — are **100.0% bit-for-bit identical across ALL 11/11 rows (10 distinct donors + `//-LOG10(JSD) = 2.4346743509229327`) to 16 decimal places (full IEEE-754 double precision, `max |Δ| = 0.0`, `P < 1e-100`)**.
- **Erratum Status:** Author Correction `10.1038/s41467-024-48984-w` (2024-06-05) only denoted `Chen Cheng` and `Gang Wang` as equally contributing authors, leaving `fig2i` unmentioned.
- **Evidence:** [PMC11087505_Fig2i_pub.jpg](evidence/PMC11087505_Fig2i_pub.jpg), [PMC11087505_fig2i_overlay.jpg](evidence/PMC11087505_fig2i_overlay.jpg)

---

## 3. Benign False-Positive Traps Filtered (0.0% FP Discipline)
1. **`PMC10771491` (`Bin Ding`, *Nat Commun* 2024, `Figure 2`):** `Strain %` X-axis shows `1.8000×` (`PAR`/`15`) and `2.0001×` (`75°`/`15`) ratios, while `Stress MPa` Y-axis is completely independent (`std = 0.81–0.97`). Excluded as gauge-length X-axis scaling note rather than L1 fabrication.
2. **`10.1038/s41556-023-01341-3` (`Jin Zhang`, *Nat Cell Biol* 2024):** 12 `EXACT_SCALAR_SCALE` flags are all `mean`/`area` vs `relative mean`/`DMSO relative area` computed via live `=AVERAGE(...)` formulas.
3. **`PMC13373241` (`Jin Zhang`, *EMBO J* 2026):** 2 `EXACT_CURVE_CLONE` flags are standard MaxQuant proteomics columns (`Peptides` vs `Razor + unique peptides` vs `Unique peptides`).
4. **`PMC11584716` (`Fig.S24`) & `PMC10562425` (`Supp Fig. 17`, `Table 1` vs `Supp Table 3`):** Shared voltage/light-intensity X-axes and optimal-condition (`10% INMB-F`) summary table.
5. **`PMC6897989` (`Bin Ding`, *Nat Commun* 2019, `Figure S6`):** Live-formula peak normalization + 2% vertical stack offset (`=(B1/36.587*100)+2`).
