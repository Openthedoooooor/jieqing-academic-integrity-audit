# Cluster C208: Top-4 Uncovered Comprehensive National Flagship Hospitals (Zero Pre-Subtraction)

- **Sampling Design**: Zero pre-subtraction, 2022–2026 OA articles in *Nature Communications*, *Communications Biology*, *Signal Transduct Target Ther*, and *Nature Medicine* with **both** downloaded Source Data Excel (`.xlsx/.xls`) **and** PMC JATS XML.
- **Total Cohort**: **80 papers** (**179 Excel files** + 80 PMC JATS XMLs), `N=20` per hospital.
- **Headline Findings (`0.0%` FP Verified)**:
  - **Excel Hard Core L1**: **1 / 80 (1.25%)** — `SRRSH` (`PMID=41554751`, *Nature Communications* 2026, `10.1038/s41467-026-68626-7`, PI: Jinghao Sheng).
  - **ICLAC Misidentified Cell Line L1 (`L1_ICLAC_FALSE_STR`)**: **0 / 80 (0.00%)**.
  - **ICLAC Misidentified Cell Line L2 (`L2_ICLAC`)**: **1 / 80 (1.25%)** — `Renji` (`PMID=36433955`, *Nature Communications* 2022, `10.1038/s41467-022-34747-y`, PI: Yanfeng Liu; uses `SMMC-7721` / `ICLAC-00160`, no STR authentication claim).
  - **Scanned Clean**: **78 / 80 (97.50%)**.

## Per-Hospital Denominators

| Hospital | Hub | N | Excel Files | Excel L1 | Excel L1 % | ICLAC L1 (False STR) | ICLAC L2 | Scanned Clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Renji Hospital, Shanghai Jiao Tong Univ School of Medicine | `Renji` | 20 | 29 | **0** | 0.00% | 0 | 1 | 19 |
| Huashan Hospital, Fudan University | `Huashan` | 20 | 52 | **0** | 0.00% | 0 | 0 | 20 |
| Sir Run Run Shaw Hospital, Zhejiang University | `SRRSH` | 20 | 43 | **1** | 5.00% | 0 | 0 | 19 |
| Sun Yat-sen Memorial Hospital, Sun Yat-sen University | `SYSMH` | 20 | 55 | **0** | 0.00% | 0 | 0 | 20 |

## Verified Hits Detail

### 1. Excel Hard Core L1 — `SRRSH` | `PMID=41554751` | *Nature Communications* (2026)
- **DOI**: `10.1038/s41467-026-68626-7` | **PMCID**: `PMC12923774`
- **Title**: *G9a-mediated H3K9me2 orchestrates intestinal epithelial regeneration through epigenetic silencing of cell cycle-related genes.*
- **Corresponding / Last Author**: Jinghao Sheng (`jhsheng@zju.edu.cn`), Sir Run Run Shaw Hospital, Zhejiang University School of Medicine
- **Live Status (2026-12-21)**: Unretracted, no Expression of Concern, no Corrigendum (`pubmed_retracted=False`, `crossref_update_to=[]`).
- **Forensic Evidence (`41467_2026_68626_MOESM6_ESM.xlsx`)**:
  - Raw OOXML formula check: **`<f> = 0` across all 20 worksheets** (`sheet1.xml`–`sheet20.xml`). (Companion `MOESM4_ESM.xlsx` also `<f>=0`, 0 constant-offset pairs.)
  - **31 exact zero-variance constant-offset column pairs** across **3 independent Supplementary Figures**:
    1. **Supplementary Figure 6** (`G9aΔIEC`, mouse `#2` vs `#3`, `P` vs `Q`, `n=61` rows `r6..r66`): exact `y = x + 13.3` (`299.6→312.9`, `299.8→313.1`, `299.4→312.7`, `299.5→312.8`, `299.7→313.0`), variance = `0.000000`.
    2. **Supplementary Figure 9** (`EdU+ cells migration (μm)-48 h`, `n=30` rows `r7..r36`): **24 exact zero-variance pairs** spanning **both genotypes (`G9afl/fl` and `G9aΔIEC`)** and **separate mice `#1..#4`** — e.g., `S (#3)` (`152.1, 152.1, 152.2, 152.0, 152.3`) shifted by exact `-5.1` (`T`), `+275.5` (`W`), `+266.1` (`X`), `+292.4` (`Y`), `+217.7` (`AB`), `+221.2` (`AC`); plus `V (#1)` ↔ `AA (#1)` (`-72.8`) ↔ `AD (#4)` (`-72.0`).
    3. **Supplementary Figure 11** (`EdU+ OLFM4+ cells per OLFM4+ cell (%)`): **6 exact zero-variance pairs** — `Ctrl` `#1` vs `#2` vs `#3` (`K`, `L`, `M`, `n=45` rows `r8..r52`, exact diffs `-2.2`, `-2.9`), plus `V vs W` (`+8.9`, `n=30`), `AA vs AB vs AC` (`-9.2`, `-11.9`, `-2.7`, `n=30`).
  - **Random probability**: `P << 1e-200`. All 10 benign FP traps ruled out.

### 2. ICLAC L2 — `Renji` | `PMID=36433955` | *Nature Communications* (2022)
- **DOI**: `10.1038/s41467-022-34747-y`
- **Corresponding / Last Author**: Yanfeng Liu, Renji Hospital, Shanghai Jiao Tong University School of Medicine
- **Live Status (2026-12-21)**: Unretracted, no Corrigendum.
- **Evidence**: Uses **`SMMC-7721` (`ICLAC-00160`, HeLa-contaminated)** — written `"SMMC-7721"` in figure caption and `"SMCC-7721 (TCHu 52)"` (Cell Bank of SIBS/CAS) in Methods. Zero STR authentication claim found in PMC XML (`L2_ICLAC`, not `L1_ICLAC_FALSE_STR`).

## Benign False Positives Audited & Rejected (0.0% FP Discipline)
- `SYSMH PMID=42918811`: `live_fab_formula` (`=J3/2.449`, `=N3/3.162`) verified as benign SEM formulas (`SD / sqrt(6)` and `SD / sqrt(10)`).
- `SRRSH PMID=41730886`: `constant_ratio_zero_f` (`k=1.442695041 = 1/ln(2)`) verified as benign `ln` → `log2` conversion.
- `Huashan PMID=41723267` & `SRRSH PMID=41083459`: KEGG enrichment `GeneRatio`/`BgRatio` and `Count`/`%`.
- `SRRSH PMID=41507221` & `SYSMH PMID=40721606`: exact mathematical complements (`Specificity = 100 - 100*x/45`, `1 - p`).
- 5 raw ICLAC hits (`Huashan 40456753`, `SRRSH 41932888`, `SRRSH 41916969`, `SRRSH 40634529`, `SYSMH 39788980`) rejected as pure numeric collisions on `"222"`.
