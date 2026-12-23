# Cluster C171 — 2020–2023 *Nature* Main & Flagship Sub-Journals Chinese Senior-Author Source Data Vault

- **Cohort Size**: **`173`** fresh `2020–2023` papers (`1576` harvested workbooks; **`1,564`** OOXML/BIFF8 parsed on R1)
- **Hospital vs Campus**: **`48`** hospital / **`125`** campus
- **Zero-Overlap Shield**: **`doi_overlap = 0`**, **`pmid_overlap = 0`**, **`pmcid_overlap = 0`** against `42,974` DOIs / `36,712` PMIDs / `22,516` PMCIDs (Master `1,381` + `audit.science` `5,994` + `147` prior `cluster_C*` folders)
- **Verified Hits (`0%` FP Raw-Evidence Gate)**: **`2` L1** (`1.16%`), **`0` L2**, **`171/173` CLEAN (`98.84%`)**
- **Compute Server**: R1 (`Lu-1`, max 6 threads; low-bandwidth sync `< 500 KB`)

## Verified New `L1` Hits (Unretracted)

### 1. *Nature* (Main Journal, 2022) — `PMID 35585240` | `10.1038/s41586-022-04756-4`
- **Title**: *Maternal inheritance of glucose intolerance via oocyte TET3 insufficiency.*
- **Corresponding PI / Institution**: **Hefeng Huang** — Women's Hospital, Zhejiang University School of Medicine (`hospital`)
- **Live Status**: **UNRETRACTED, NO ERRATUM / NO CORRECTION** (`nature.com` verified)
- **Evidence (`41586_2022_4756_MOESM13_ESM.xlsx`, sheet `Ext. data Fig. 2g`, `lastModifiedBy='Bin'`)**:
  - **`Y6` (`HG-male 4w`)**: live formula **`=F6+2`** -> `8.34 g` (adds `+2` to **1-week-old** mouse `F6 = 6.34 g`, while all 11 sibling 4w mice weigh `17.4–22.0 g`).
  - **`AJ24` (`15w`)**: live formula **`=AI24+5`** -> `30.8 g` (`14w AI24 = 25.8 g + 5`).
  - **`AJ26` (`15w`)**: live formula **`=AI26+5`** -> `28.9 g` (`14w AI26 = 23.9 g + 5`).
  - All sibling cells in columns `Y` and `AJ` are hardcoded raw values (`<f>=None`).

### 2. *Nature Metabolism* (2020) — `PMID 32839595` | `10.1038/s42255-020-0267-9` (**HALF-PATCHED ERRATUM, DUAL-L1**)
- **Title**: *Glis1 facilitates induction of pluripotency via an epigenome-metabolome-epigenome signalling cascade.*
- **Corresponding PI / Institution**: **Xingguo Liu** — Bioland Laboratory / CAS Key Laboratory of Regenerative Biology, Guangzhou (`campus`)
- **Live Status**: **UNRETRACTED**. Existing Author Correction (`10.1038/s42255-020-00308-0`) ONLY fixed the Fig. 3a key swap and ED Fig. 1c β-gal image duplication — **completely missed Extended Data Fig. 4a & 4d Source Data!**
- **Dual `L1` Evidence (`42255_2020_267_MOESM12_ESM.xlsx`, `Sheet1`, `<f>=None`)**:
  1. **`Extended Data Fig. 4a` (`Flag` control, `Exp.2` vs `Exp.3`)**: **12/12** consecutive timepoints differ by exact manual integer shifts (`+9, +10, +4, +10, +11, +10, +10, +10, +40, +10, +10, +8`) preserving **all 6 trailing decimal digits** identically (`p = 4.90e-36`).
  2. **`Extended Data Fig. 4d` (`Flag` control, `Exp.1/2/3`)**: **12/12** rows satisfy exact arithmetic midpoint `Exp.3 = (Exp.1 + Exp.2) / 2` to 15 decimal places, exposing **4 explicit 7th-decimal `...5` half-unit parity leaks** (`174.8272065`, `73.5710295`, `72.7322945`, `70.3556435`).
  - **Specificity Control**: Sibling treatment groups (`SKO+Glis1`, `SKO+Flag`, `SKO+shLuc`, `SKO+shGlis1`) have **`0/12`** midpoints and **`0/12`** exact integer shifts.

## Exact Clean Denominators by Journal (100% Complete)

| Journal | N | 2020 | 2021 | 2022 | 2023 | Workbooks | Hospital | Campus | L1 | L2 | Clean | Clean % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nature | 38 | 6 | 8 | 11 | 13 | 341 | 5 | 33 | 1 | 0 | 37 | 97.4% |
| Nature Biomedical Engineering | 15 | 3 | 2 | 6 | 4 | 70 | 5 | 10 | 0 | 0 | 15 | 100.0% |
| Nature Cancer | 15 | 1 | 2 | 6 | 6 | 207 | 10 | 5 | 0 | 0 | 15 | 100.0% |
| Nature Cell Biology | 15 | 5 | 4 | 4 | 2 | 177 | 1 | 14 | 0 | 0 | 15 | 100.0% |
| Nature Chemical Biology | 15 | 4 | 3 | 6 | 2 | 102 | 3 | 12 | 0 | 0 | 15 | 100.0% |
| Nature Immunology | 15 | 1 | 5 | 6 | 3 | 165 | 4 | 11 | 0 | 0 | 15 | 100.0% |
| Nature Medicine | 15 | 4 | 6 | 3 | 2 | 73 | 6 | 9 | 0 | 0 | 15 | 100.0% |
| Nature Metabolism | 15 | 2 | 5 | 4 | 4 | 173 | 5 | 10 | 1 | 0 | 14 | 93.3% |
| Nature Microbiology | 15 | 1 | 3 | 5 | 6 | 142 | 4 | 11 | 0 | 0 | 15 | 100.0% |
| Nature Neuroscience | 15 | 1 | 1 | 8 | 5 | 126 | 5 | 10 | 0 | 0 | 15 | 100.0% |
| **TOTAL** | **173** | **28** | **39** | **59** | **47** | **1576** | **48** | **125** | **2** | **0** | **171** | **98.8%** |

## Zero-FP Rejection Audit Trail (14 High-Profile Automated Alerts Rejected)

| PMID | Journal | Reason Rejected as Benign |
|---|---|---|
| `33692559` | Nature | Solar-cell I-V sweep voltage axis offset (+1.103V); I columns distinct. |
| `38057665` | Nature | Duplicate glucose measurement 'Ave' column labeled explicitly (Glucose-1, Glucose-2, Ave). |
| `37100915` | Nature | 0.1-step quantized data with IEEE-754 binary64 XML representation noise. |
| `36894639` | Nature Cancer | 1/7 rational quantization (.143/.286/.429/.571/.714/.857) in Fig. 3d. |
| `35122027` | Nature Cancer | 1/30 rational quantization + benign typo comments ('Q114R->Q144R', 'S217F->S127F'). |
| `37322367` | Nature Cancer | Swimmer plot 'Ongoing' arrow plotting offset (+0.3 months). |
| `35122073` | Nature Cancer | Normalized 'WT vs mean' subtraction offset. |
| `36635418` | Nature Biomedical Engineering | log10(0.02)->log10(0.2) 10x dilution series (+1.0 on log10 scale). |
| `35058589` | Nature Biomedical Engineering | 1/3 rational quantization (.333/.667) and 0.2-step clinical scores. |
| `34341578` | Nature Medicine | Days divided by 7 ('OS (weeks)' vs 'End of Response (weeks)'). |
| `34903851` | Nature Chemical Biology | Comparison against all-zero Q-value column. |
| `31819270` | Nature Chemical Biology | Repeated identical gene-locus values across 4 rows. |
| `35087227` | Nature Microbiology | Comparison against all-zero control column ('CTR_corr'). |
| `34017107` | Nature Microbiology | RNA-seq FC/Log2FC summary table. |
