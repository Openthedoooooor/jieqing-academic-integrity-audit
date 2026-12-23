# Cluster C214 — Top-4 Chinese Pharmacy & TCM Universities (Zero-Pre-Subtraction Audit)

**Date Range**: 2021–2026 Open Access | **Design**: Zero pre-subtraction, 1 paper / distinct last-author PI (`80/80` distinct PIs)  
**Compute Node**: R2 (`~/audit_C214_top4_tcm_pharm_univs`) | **False-Positive Gate**: 0.0% FP (10 benign FP traps ruled out + full OOXML `<f>` autopsy + ICLAC v14 context check)

## 1. Per-University Denominators & Verified Results

| Hub | University | Papers | Nature Source Data | PMC OA xlsx | Workbooks | `<f>` Formulas | Distinct PIs | C172 Overlap | `scanned_clean` | `L1` | `L2` | Errata | Retracted |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **GZUCM** | Guangzhou University of Chinese Medicine | 20 | 20 | 0 | 44 | 279 | 20 | 0 | **19** | **0** | **1** | 1 | 0 |
| **NJUCM** | Nanjing University of Chinese Medicine | 20 | 20 | 0 | 45 | 1557 | 20 | 2 | **20** | **0** | **0** | 0 | 0 |
| **BUCM** | Beijing University of Chinese Medicine | 20 | 20 | 0 | 52 | 69 | 20 | 0 | **20** | **0** | **0** | 0 | 0 |
| **SPU** | Shenyang Pharmaceutical University | 20 | 20 | 0 | 37 | 4766 | 20 | 0 | **20** | **0** | **0** | 0 | 0 |
| **TOTAL** | **4 Universities** | **80** | **80** | **0** | **178** | **6671** | **80** | **2** | **79** | **0** | **1** | **1** | **0** |

> **Denominator transparency**: All **80/80 (100.0%)** papers are Nature-portfolio OA papers with verified downloadable Source Data `.xlsx`/`.xls` workbooks (**148 downloaded files → 178 unpacked workbooks**, **6,671 OOXML `<f>` formulas**, and **80 full PMC JATS XMLs**). Post-hoc overlap with prior Cluster C172 is **2/80** (both in `NJUCM`; `GZUCM=0`, `BUCM=0`, `SPU=0`).

## 2. Verified New Hits (`L1 = 0`, `L2 = 1`)

### `L2` — `GZUCM` `PMC13680399` (*Communications Biology*, 2026, `10.1038/s42003-026-10542-z`)
- **Role**: `last_author` (Guangzhou University of Chinese Medicine) | **Status**: Live (no retraction/correction notice) | **C172 Overlap**: No
- **Title**: *CD4+CD25+ regulatory T cells circumstantially initiate transplant rejection through CXCL15/neutrophil axis*
- **Category**: `L2_EXCEL_STRAY_REF_CORRUPTION` (single non-aggregate OOXML `<f>` formula in workbook)
- **File & Cell**: `42003_2026_10542_MOESM3_ESM.xlsx` → `data!G105`
- **Formula**: `=D83-4.166467916` (cached value **`-1.921467916`**)
- **Forensic Proof**: `D83` (`2.245`) is an unrelated **Figure 1F flow-cytometry Treg LN cell count** (`Treg (1 week), No.1`) 22 rows above, whereas `G105` is **Figure 2A `ccr8` qPCR array `log10(2^-ΔCt)`** for `Allo-Tx (No.2)` (neighbors: `No.1 = -4.1452`, `No.3 = -3.9399`). The stray cell reference shifts the published Source Data value by **`+2.245 log10` (~176-fold)**. Because `-4.166467916` matches the exact magnitude of `G104` and `G106`, this is **fairly classified as `L2` (likely accidental cell-click during formula entry that materially corrupts published Source Data)** rather than overclaimed as `L1` intentional fabrication.

## 3. Retraction & Errata Status Check (PubMed + Crossref)
- **Retractions**: **0 / 80**
- **Publisher Corrections / Errata**: **1 / 80** — `GZUCM` `PMC11807149` (`10.1038/s41598-025-87317-9` → Correction `10.1038/s41598-025-93289-7`, PMID `40097601`). Workbook forensics: **clean**.

## 4. False-Positive Elimination Summary (10 Benign FP Traps)
- **ICLAC v14 Table-1** (`1` raw hit → **`0` verified**): `NJUCM` `PMC12877049` matched substring `"222"` inside numeric IQR `36 (35, 222.25)` of a TikTok/BiliBili myocardial infarction video study — ruled out as 100% FP.
- **Closed-form XML**: **`0 / 80`** hits.
- **Raw OOXML `<f>` `live_fab_formula` (22 alerts in 4 papers → 1 `L2`, 3 benign)**:
  - `GZUCM` `PMC13769766`: `×13` microscopy FOV-to-`1 mm²` area conversion (benign).
  - `NJUCM` `PMC12901055`: `×5` ELISA serum insulin dilution factor (benign).
  - `NJUCM` `PMC12480666`: `(area - b)/a` HPLC standard-curve linear calibration (benign).
- **Const-offset / Exact-block-clone / Fractional-tail / Seeded-affine / Midpoint / Keyboard-walk**:
  - `BUCM` `PMC8764113`: LC-MS chromatogram `X(Minutes)` axis shifted by `0.002 min` (benign).
  - `SPU` `PMC12378351`: DLS particle size table (benign).
  - `GZUCM` `PMC13526873`: Clinical CT HU readings `CTL1` vs `CTL2` discretization ties (benign).
  - `NJUCM` `PMC12484765`: Normalized qPCR control repeats (benign).
  - `NJUCM` `PMC12804879`: Metabolomics `Expreiment Mz` vs `Reference m/z` (benign).
  - `SPU` `PMC13469624`: TCGA scatter plots sharing X-axis gene `GLS` (benign).
  - `SPU` `PMC13582942`: ESI-MS1/MS2 spectra `Y(Counts)` (benign).
  - `SPU` `PMC8913677`: XRD & DSC curves (benign).
  - `seeded_stream_affine` (`n >= 8`, `p < 1e-6`, non-unit-scaling): **`0` papers**.
