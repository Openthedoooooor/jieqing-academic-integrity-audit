# Cluster C156 Report — Uncurated Mandatory-Source-Data Wave-6 (*JCI Insight* + *JCI* + *PLOS Biology* + *eLife*, 2024–2026)

## Executive Summary
- **Cohort**: `170` fresh 2024–2026 Chinese senior-author papers downloaded via AWS S3 `pmc-oa-opendata` + publisher CDN (`162` valid `≥1` workbook scanned; **`491` workbooks, `4,673` sheets, `33` unpacked archives, `26` legacy `.xls` converted**).
- **Zero-Overlap Shield**: Programmatically excluded `38,375` DOIs, `32,484` PMIDs, and `14,135` PMCIDs (`live_unique_l1_papers_master.csv` + `findings_all_dedup.csv` + all prior cluster CSVs). `doi_overlap = 0`, `pmid_overlap = 0`.
- **Note on Prior Benign Check**: `PMC13193390` (*PLOS Biology*, 2026) was flagged at raw triage (`ratio = 1.05`) and segregated because it was already reviewed and rejected as a benign shared `dsGFP` control in `C41` (`cluster_C41_w3_summary.json`).
- **Raw Triage → 0% FP Gate**: `73` raw-flagged candidates inspected directly against raw OOXML (`<f>`, headers, `docProps/core.xml`, `xl/comments*.xml`), figure context, and live PubMed `esummary`.
- **Verified New Unretracted Findings**: **`2` `L1` (`1.23%`) + `1` `L2` (`0.62%`) | `159/162` (`98.15%`) EXACT CLEAN** (0.0% FP).

## Exact Per-Journal & Setting Denominators

| Group | Valid Papers | Workbooks | Sheets | Raw Flagged | Verified L1 | Verified L2 | Exact Clean | L1 Rate | L2 Rate | Clean Rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **JCI Insight** (journal) | 48 | 65 | 1866 | 17 | 1 | 0 | 47 | 2.08% | 0.00% | 97.92% |
| **JCI** (journal) | 42 | 95 | 1744 | 20 | 0 | 0 | 42 | 0.00% | 0.00% | 100.00% |
| **PLOS Biology** (journal) | 42 | 167 | 654 | 21 | 1 | 0 | 41 | 2.38% | 0.00% | 97.62% |
| **eLife** (journal) | 30 | 164 | 409 | 15 | 0 | 1 | 29 | 0.00% | 3.33% | 96.67% |
| **hospital** (setting) | 72 | 149 | 2459 | 28 | 0 | 0 | 72 | 0.00% | 0.00% | 100.00% |
| **campus** (setting) | 90 | 342 | 2214 | 45 | 2 | 1 | 87 | 2.22% | 1.11% | 96.67% |

## Verified New Findings (0.0% FP, Live PubMed Confirmed UNRETRACTED)

### 1. [L1] `PMC12513489` — *JCI Insight* (2025) | `PMID 41059571` | `10.1172/jci.insight.188904`
- **Senior Author**: Xiangdong Yang (`campus`, Shanghai Institute of Cardiovascular Diseases, Fudan University)
- **Workbook / Sheet**: `jciinsight-10-188904-s011.xlsx` (`66` sheets) | `Fig.S2K` | **Formulas (`<f>`) = `0`**
- **Metadata**: `creator = "dingsl"`, `lastModifiedBy = "suling ding"`, `created = 2025-03-14`, `modified = 2025-08-11`
- **Evidence**: Classic human keyboard-walk decimal fabrication across `n = 301` 2–3 dp cells (rows 61–131):
  - Adjacent digits `|d1 − d2| ≤ 1`: **`283/301` (`94.0%` vs `28.0%` null, `p = 3.73 × 10⁻¹³¹`)**
  - Ascending `.12/.23/.34/.45/.56/.67/.78/.89`: **`184/301` (`p = 9.42 × 10⁻¹²¹`)**
  - Descending `.98/.87/.76/.65/.54/.43/.32/.21`: **`97/301` (`p = 1.44 × 10⁻³³`)**
  - Representative raw row values: `110.23, 171.54, 199.09, 190.56, 116.78, 142.34, 176.09, 209.67, 197.23, 124.56, 187.87, 156.09, 199.87, 115.43, 213.98, 221.45, 148.56`.
- **PubMed Status**: UNRETRACTED, `0` errata (`esearch` verified).

### 2. [L1] `PMC13432146` — *PLOS Biology* (2026) | `PMID 42545964` | `10.1371/journal.pbio.3003923`
- **Senior Author**: Cheng Xiao (`campus`, Key Laboratory of Chemical Safety and Health / Xuzhou Medical University)
- **Workbook / Sheet**: `pbio.3003923.s021.xlsx` | `S7 Fig` | **Formulas (`<f>`) = `0`**
- **Metadata**: `creator = "yawei ji"`, `lastModifiedBy = "Cheng Xiao"`, `created = 2023-05-12`, `modified = 2026-06-28`
- **Evidence**: Exact zero-formula cross-condition block clone — **`16/16` consecutive 6-decimal floats** in control `CNO` (`AE2:AE17`) are bit-identically duplicated into neuropathic-pain `SNI-CNO` (`AH2:AH17`): `492.944855, 223.669991, 69.701369, 253.728031, 513.955805, 237.523750, 243.435103, 166.200022, 504.739061, 421.616117, 430.056895, 114.711297, 425.214846, 240.816868, 428.265459, 887.356052`. Paired `Saline`/`SNI-Saline` (`AD`/`AG`) and `eYFP` (`AF`/`AI`) columns differ completely.
- **PubMed Status**: UNRETRACTED, `0` errata (`esearch` verified).

### 3. [L2] `PMC13211875` — *eLife* (2026) | `PMID 42187013` | `10.7554/elife.109206`
- **Senior Author**: Zhao Shan (`campus`, Yunnan Key Laboratory of Cell Metabolism and Diseases)
- **Workbook / Sheet**: `elife-109206-fig1-figsupp1-data1.xlsx` | `Figure S1C`
- **Evidence**: Conservative `L2` — `K2` reports `P = 0.049` (`WT NCD vs WT HFD`) labeled `***` (`L2`), and `Serum AST` header specifies `2933.5X2-5.3221X+2.0576` while live formula `F14` computes `=2922.5*E14-5.3221*D14+2.0576`. Blank subtraction (`=B25-0.04585`) is benign.
- **PubMed Status**: UNRETRACTED, `0` errata (`esearch` verified).

## Representative Benign False-Positive Traps Cleanly Rejected (70/73 Raw-Flagged)
- **Live normalization / blank subtraction**: `PMC13411879` (`G17=E17-$F$14`), `PMC13232715` (`L3=J3/K3`), `PMC13668629` (`F2=AVERAGE(C2:D2)`).
- **Shared controls / correlation X-axes**: `PMC12890513` (Sepsis n=60 `14-3-3ε` vs SOFA/IL-1β/LDH), `PMC13574165` (`ITGBL1` vs `COL1A1/2/3`), `PMC13528938` (shared `HC`), `PMC13132368` (`cagA` stratification), `PMC13041691` (`final` summary copy), `PMC13557500` (stacked `Fig 6E -> 6F`).
- **Quantization / Seurat / unit conversions**: `PMC12890522` (`k/6` NAS scores), `PMC12558652` (`0.215` step bins), `PMC13461161`/`PMC13767634`/`PMC13211877` (Seurat `pct.1/pct.2`), `PMC13784587` (`% O2 -> kPa`), `PMC13170872` (DLS size bin axis).
