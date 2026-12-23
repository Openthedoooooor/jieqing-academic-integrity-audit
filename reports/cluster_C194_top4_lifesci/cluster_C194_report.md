# Cluster C194 — SYSU ZSSOM `Cliff Y. Yang` Ring-1 Escalation & China Top-4 Life Sciences / Basic Med Ring-3 (`2023–2026`)

**Date:** 2026-12-20 | **Compute:** R1 (`~/audit_C194_top4_lifesci/`, `max_workers=6`) | **Zero-Overlap Shield:** `doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0` (seed `PMC13039115` / `10.1038/s41467-026-69959-z` strictly excluded; merged shield: `50,110` DOIs / `43,416` PMIDs / `28,426` PMCIDs)

## Executive Summary

- **Arm 1 — `R1_SYSU_YangCY` (Cliff Y. Yang, `yangkeli6@mail.sysu.edu.cn`, `2019–2026` non-seed OA):**
  - Strictly isolated **5** genuine non-seed Cliff Y. Yang papers (**21** homonyms excluded: Cui-Yun Yang, Chen-Yu Yang, Chih-Yu Yang, Chun-Yin Yang, etc.), of which **2** had open Excel Source Data (*Nature Communications*: `PMC8253787`, `PMC10762000`; `9,542` numeric cells).
  - **Verified New `L1` Hit (`C194-L1-01`):** **`1 / 2 = 50.00%`** Open-Excel (**`1 / 5 = 20.00%`** all genuine non-seed OA) — **`PMC8253787`** (`10.1038/s41467-021-24352-w`, *Nature Communications*, `2021-07-02`, live & un-retracted, `lastModifiedBy=Cliff Yang`).
  - **WPS `'耗子'`/`'孜艳'` `core.xml` signature check:** **`0 / 2`** non-seed workbooks carry `'耗子'` or `'孜艳'` (both use `creator=Bo Liu`; `PMC8253787` `lastModifiedBy=Cliff Yang`, `PMC10762000` `lastModifiedBy=Hai Ni`), indicating the WPS `'耗子'`/`'孜艳'` signature in `C183-L1-01` (`PMC13039115`) is specific to that 2026 submission rather than an older lab-wide template.
- **Arm 2 — China's Top-4 Elite Schools of Life Sciences / Basic Med (`2023–2026`, distinct primary-last PIs):**
  - **76** harvested (**75** cleanly parsed with `>0` numeric cells; **330** Excel workbooks, **1,271** sheets, **4,727,497** numeric cells, **7,681** formula cells; PKU `20/20`, THU `20/20`, Fudan `20/20`, ZJU `15/16` parsed).
  - **Verified New `L1` Hits:** **`0 / 75 = 0.00%`** (95% Wilson CI: **`0.00%–4.87%`**).
  - **Comparison vs CAMS IBMS/IMM (`4/13 = 30.77%`):** Pooled Top-4 LifeSci/BasicMed is **significantly lower** — **Fisher two-sided `p = 3.0662e-04`** (sensitivity on all `76` harvested: `p = 2.9284e-04`).
  - **Comparison vs Grand CAS 6-Institutes (`1/118 = 0.85%`):** Statistically indistinguishable (**Fisher two-sided `p = 1.0000e+00`**).

## Per-Hub Benchmark Table

| Hub | Harvested | Clean Parsed Excel | Workbooks | Sheets | Numeric Cells | Formula Cells | L1 Hits | L1 Rate (95% Wilson CI) | Fisher *p* vs CAMS (`4/13`) | Fisher *p* vs CAS (`1/118`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SYSU ZSSOM: Cliff Y. Yang (Ring-1, 2019-2026, excl. seed PMC13039115) | 5 | 2 | 2 | 29 | 9,542 | 0 | 1 | 50.00% (9.45%–90.55%) | `1.0000e+00` | `3.3193e-02` |
| Peking Univ. School of Life Sciences (campus, excl. HSC/hospitals) | 20 | 20 | 93 | 367 | 738,318 | 2,686 | 0 | 0.00% (0.00%–16.11%) | `1.7473e-02` | `1.0000e+00` |
| Tsinghua Univ. School of Life Sciences (excl. School of Med/Min Peng/Chen Dong) | 20 | 20 | 78 | 368 | 947,151 | 2,608 | 0 | 0.00% (0.00%–16.11%) | `1.7473e-02` | `1.0000e+00` |
| Fudan Univ. School of Life Sciences (excl. SHMC/hospitals) | 20 | 20 | 104 | 297 | 2,535,563 | 41 | 0 | 0.00% (0.00%–16.11%) | `1.7473e-02` | `1.0000e+00` |
| Zhejiang Univ. School of Basic Med / LSI (excl. hospitals) | 16 | 15 | 55 | 239 | 506,465 | 2,346 | 0 | 0.00% (0.00%–20.39%) | `3.4921e-02` | `1.0000e+00` |
| **Pooled China Top-4 LifeSci / Basic Med Ring-3 (PKU+THU+Fudan+ZJU)** | 76 | 75 | 330 | 1271 | 4,727,497 | 7,681 | **0** | **0.00% (0.00%–4.87%)** | `3.0662e-04` | `1.0000e+00` |

## Verified New `L1` Hit — Forensic Dossier

### `C194-L1-01` — `10.1038/s41467-021-24352-w` (`PMID: 34210975`, `PMCID: PMC8253787`)

- **Title:** *The RNase MCPIP3 promotes skin inflammation by orchestrating myeloid cytokine response*
- **Journal / Date:** *Nature Communications* (`2021-07-02`)
- **Institution / PI:** Zhongshan School of Medicine, Sun Yat-sen University — Last author: **Cliff Y. Yang (Yang CY)** (`Department of Immunology, Sun Yat-sen University, Zhongshan School of Medicine, Guangzhou, Guangdong, China (yangkeli6@mail.sysu.edu.cn)`)
- **Source Data File:** `41467_2021_24352_MOESM3_ESM.xlsx (sheet: Figure 8, panel Fig8.d; <f>=0; Microsoft Excel 16.0300; creator=Bo Liu, lastModifiedBy=Cliff Yang; modified=2021-04-26T11:43:28Z; NO '耗子'/'孜艳' signature)`
- **Live Crossref Status:** `status=200, update-to=[], relation={} (live, un-retracted, no correction as of 2026-12-20)`
- **Zero-Overlap Verification:** `NEW (0 overlap with master L1 / findings_all_dedup / C100-C193)`

#### Evidence Summary (`Figure 8`, panel `Fig8.d`, hardcoded `<f>=0`)

**`18 / 18` exact bit-for-bit identical 7-significant-digit luciferase RLU values (`diffs = 0`)** across two **distinct `3'UTR` reporter fragments** (`Zc3h12c-3UTR (1272~2541bp)` [Cols `C9–C11`] vs `Zc3h12c-3UTR (2542~3794bp)` [Cols `C12–C14`], `R68–R73`):

| Row | `Vehicle` (`1272~2541` vs `2542~3794`) | `Regnase-1-WT` (`1272~2541` vs `2542~3794`) | `Regnase-1-D141N` (`1272~2541` vs `2542~3794`) |
|---:|---:|---:|---:|
| R68 | `1.494477` == `1.494477` | `1.378121` == `1.378121` | `0.7781723` == `0.7781723` |
| R69 | `1.114902` == `1.114902` | `1.277383` == `1.277383` | `0.7619025` == `0.7619025` |
| R70 | `0.798737` == `0.798737` | `0.8815835` == `0.8815835` | `0.725751` == `0.725751` |
| R71 | `0.6836132` == `0.6836132` | `0.6603376` == `0.6603376` | `0.7870265` == `0.7870265` |
| R72 | `1.280133` == `1.280133` | `1.747163` == `1.747163` | `0.7771165` == `0.7771165` |
| R73 | `0.628138` == `0.628138` | `0.7137775` == `0.7137775` | `0.7867627` == `0.7867627` |

> **Fair Attribution Note:** Verbatim duplication in a Source Data workbook alone cannot prove whether it arose from an inadvertent copy-paste during compilation or intentional duplication. However, given the **same PI's** 2026 *Nature Communications* paper (`PMC13039115`, `C183-L1-01`) independently contains multi-panel fabricated Source Data (`Cd200` ÷ 4.2 exact ratio, `Ccr7` 4.65, `Cd274` 5.12, and dual-luciferase cross-gene cloned arrays), this represents a recurring, live, un-retracted **Ring-1 Source Data anomaly** in the same laboratory warranting editorial/raw-data review.

## 0.0% FP Gate — Verified Benign Negative Controls

- PMC10762000 (10.1038/s41467-023-43650-z, SYSU Yang CY / Zhao J 2024): D4 single hit in Figure1; core.xml creator=Bo Liu, lastModifiedBy=Hai Ni; live Crossref clean.
- PMC8253787 (Supplementary Fig. 2 Figs2.e vs Figs2.g & Supplementary Fig. 6): Cross-panel reference of same Bone Marrow pDC% data and standard qPCR 2^(-ddCt) baseline=1 values.
- PMC10504243 (10.1038/s41467-023-41489-y, ZJU Zhou R): D2/D3 = LDH assay blank subtraction (-0.19) & cytotoxicity % formula; Supp Fig 14 = % of Day 1 body weight.
- PMC12489096 (10.1038/s41467-025-63841-0, ZJU Mao C): D1 = re-layout of Supp Fig 1a/1b with appended P value column.
- PMC12658066 (10.1038/s41467-025-65578-2, Fudan Ma J): D3_seeded_stream_affine = genuine LDH release assay (WT ~25.7%, ASC-/- ~0.9%, rescue ~17.4%, mutants ~0-2%).
- PMC11743212 (10.1038/s41467-025-56129-w, PKU Li Y): D2/D3 = time axes (k=1.0035, +10s), fast+slow=1, and calibration curve.
- PMC10698201 (10.1038/s41467-023-43272-5, ZJU Tian B): D3 = Raman shift & Magnetic field (G) spectrometer x-axes.
- PMC13736671 (10.1038/s41592-026-03244-1, THU Wang HW): D3 = cryo-EM / microscopy x (µm) and resolution (Å^-1) axes.
- PMC9636173 (10.1038/s41467-022-34427-x, ZJU Fan HY): D3 = microscopy line-scan Distance (µm) x-axes.
- PMC12929792 (10.1038/s42003-025-09471-0, Fudan Wang K): D3 = qpAdm 2-way ancestry proportions (Proportion 1 + Proportion 2 = 1).
- PMC13439532 (10.1038/s41467-026-74582-z, Fudan Jia H): D3 = SE = SD/sqrt(100) and Mean = Total/10.
- PMC12905319 (10.1038/s41467-026-68305-7, Fudan Hu W): D3 = clusterProfiler p.adjust vs qvalue.
- PMC12514245 (10.1038/s44321-025-00297-1, PKU Ibáñez CF): D2 = live-formula background subtraction (without background).
- PMC11880454 (PKU Ji X), PMC13284366 (Fudan Li L), PMC11538519 (ZJU Tao L), PMC12909830 (Fudan Wang J): RNA-seq read counts/TPM/DGE and proteomics RT/MZ tables.
