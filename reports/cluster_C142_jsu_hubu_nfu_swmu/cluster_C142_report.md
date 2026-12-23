# Cluster C142 Report — Jiangsu University Ring-1 Escalation + Stratified Defu Zeng + HUBU / NFU / SWMU Ring-3 Baselines

- **Generated**: `2026-12-20T11:37:06.325187+00:00`
- **Compute**: Server **R2** (max 6 threads, `~/audit_C142/`)
- **Total Screened**: `154` non-overlapping OA papers (`44` open-Excel papers, `95` OOXML workbooks, `28` JATS XMLs)
- **Raw Verification Gate**: `32` auto-flagged candidates → **`3` new unretracted `L1` hits + `1` `L2` formula typo** (`0.0%` FP; `28` benign candidates cleanly rejected)
- **Zero-Overlap Assertions**: `doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`, `us_only_leakage=0` (against `1996` prior DOIs / `1293` PMCIDs)

---

## 1. Per-Hub Clean Denominators

| Arm | Hub | Scope | Screened OA | Excel Papers | Workbooks | L1 | L2 | Clean | L1 Rate |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Ring1_JSU_Escalation | JSU_Zhongqun_Wang | Mainland_China | 43 | 2 | 2 | **0** | 0 | 2 | **0.00%** |
| Ring1_JSU_Escalation | JSU_Xiaolan_Zhu | Mainland_China | 35 | 6 | 15 | **0** | 0 | 6 | **0.00%** |
| Ring1_JSU_Escalation | JSU_Pengwei_Huo_Yan_Yan | Mainland_China | 8 | 2 | 2 | **1** | 0 | 1 | **50.00%** |
| Ring1_JSU_Subtotal | JSU_R1_SUBTOTAL | Mainland_China | 86 | 10 | 19 | **1** | 0 | 9 | **10.00%** |
| DefuZeng_Stratified | Defu_Zeng_US_ONLY | US_Only_Quarantined | 5 | 0 | 0 | **0** | 0 | 0 | **N/A (0 Excel)** |
| DefuZeng_Stratified | Defu_Zeng_CHINA_COAUTH | US_China_Coauthored | 10 | 1 | 2 | **0** | 1 | 0 | **0.00%** |
| Ring3_Baselines | HUBU_R3 | Mainland_China | 26 | 17 | 30 | **1** | 0 | 16 | **5.88%** |
| Ring3_Baselines | NFU_R3 | Mainland_China | 20 | 14 | 42 | **1** | 0 | 13 | **7.14%** |
| Ring3_Baselines | SWMU_R3 | Mainland_China | 7 | 2 | 2 | **0** | 0 | 2 | **0.00%** |
| Ring3_Subtotal | C142_R3_SUBTOTAL | Mainland_China | 53 | 33 | 74 | **2** | 0 | 31 | **6.06%** |

---

## 2. Verified New Hits (100% Unretracted, 0 Errata, Raw-XML Proven)

| ID | Hub | Tier | PMCID / DOI | Year / Journal | Senior PI | Raw-XML Smoking Gun |
|---|---|---|---|---|---|---|
| `C142-L1-01` | `HUBU_R3` | **`L1`** | `PMC11880562` / [10.1038/s42003-025-07806-5](https://doi.org/10.1038/s42003-025-07806-5) | 2025 *Communications Biology* | Yi Liu* | Decimal-tail-locked -20.0000 integer offset cloning in 42003_2025_7806_MOESM4_ESM.xlsx (0 live formulas, lastModifiedBy='yi liu'): in Figure S2 (SARS-CoV-2 Cas13a fluorescence assay, 90 timepoints), Cas13a-F12 (Col U) has 52/90 rows == Cas13a-F1 (Col O) - 20.0000 EXACTLY and negative control Cas13a-NTC (Col X) has 53/90 rows == Cas13a-F1 (Col O) - 20.0000 EXACTLY, preserving all 4 decimal digits (.6005, .5270, .7523, .445); plus Figure S2 Cas13a-F10 has 4 exact 4-dp tail matches (-20/-29/-26/-34) and Figure 3b vs 3c overlap 84/84 numeric cells identically. |
| `C142-L1-02` | `NFU_R3` | **`L1`** | `PMC13376423` / [10.1038/s41467-026-73187-w](https://doi.org/10.1038/s41467-026-73187-w) | 2026 *Nature Communications* | Xiaofei Yang* | Zero-formula 1D affine synthesis across two independent optical experiments in 41467_2026_73187_MOESM7_ESM.xlsx (0 formulas on both sheets; creator='myding', lastModifiedBy='丁明烨'): Supplementary Fig. 27 Col D (UV irradiation for 9 s) vs Supplementary Fig. 30 Col D (1532 nm excitation for 10 min) across all n=601 wavelengths (800-200 nm) satisfy y = 1.05285734*x - 0.28446923 with r=0.9999999999 and max_abs_resid=1.01e-5 (rel_resid=2.61e-5), scaling even point-to-point random spectrophotometer noise linearly. |
| `C142-L1-03` | `JSU_Pengwei_Huo_Yan_Yan` | **`L1`** | `PMC11176302` / [10.1038/s41467-024-49511-7](https://doi.org/10.1038/s41467-024-49511-7) | 2024 *Nature Communications* | Pengwei Huo* / Yan Yan* | Same-lab repeat offender (same JSU lab & year as C128 seed PMC10781958 / s41467-024-44753-x): in 41467_2024_49511_MOESM3_ESM.xlsx (0 live formulas, lastModifiedBy='研 闫'), sheet Fig 2e Col F vs Col H (n=2,601) exhibits 82/2,601 exact 5-decimal-place fractional mantissa locks shifted exclusively by even integers (82/82 even: +8x10, +10x8, +4x8, 0x7, +6x6, +22x5, +12x5, -6x4, +2x4, -2x4; binomial p=4.97e-172 vs 1e-4 null). Internal negative controls on the exact same sheet show 0/2,500 (F vs J), 0/2,500 (H vs J), and 0/1,790 (B vs D), ruling out instrument quantization. |
| `C142-L2-01` | `Defu_Zeng_CHINA_COAUTH` | **`L2`** | `PMC13043700` / [10.1038/s41467-026-69975-z](https://doi.org/10.1038/s41467-026-69975-z) | 2026 *Nature Communications* | Defu Zeng* (City of Hope) w/ China co-authors | Live complement-formula error (L2, non-fabrication) in 41467_2026_69975_MOESM6_ESM.xlsx (creator/lastModifiedBy='Xiaohui Kong PhD'): Fig.4!N95 contains live formula '=N65*100/22' referencing lost-count N65=3.0 and outputs 13.6364% right inside a survival-percentage sequence (N94=100%, N95=13.6364%, N96=81.8182%, N97=81.8182%, N98=86.3636%), instead of the surviving 86.3636% (19/22). Classified strictly as L2 (formula typo / table error, zero fabrication intent). |

---

## 3. Zero-Bias Stratified Audit of `Defu Zeng*` (City of Hope, US)

- **US-only stratum (`international_control_hits_c142.csv`)**: `5` non-seed OA papers identified; **`0` had open-Excel Source Data** (`0` hits quarantined). No comparative rate claim is made on `n=0`.
- **China-coauthored stratum (excl. C128 seed `PMC7865028`)**: `10` non-seed OA papers; `1` open-Excel paper (`PMC13043700`, *Nat Commun* 2026, `2` workbooks) contained **`1` `L2` live complement-formula typo** (`Fig.4!N95 = N65*100/22 = 13.6364%` instead of `86.3636%`), with **`0` `L1` fabrication**.

## 4. Notable Benign Rejections (0% FP Discipline)

- `HUBU_R3 PMC12855180` (*Nat Commun* 2025, Qiong Xing*): `0.007692..0.011765` repeats = benign `1/N` small-integer count floor (`1/130, 1/120, 1/105, 1/115, 1/85, 1/90, 1/110`).
- `SWMU_R3 PMC11747271` (*Commun Biol* 2025, Ligang Chen*): TCGA/CCGA public gene-expression cohort re-sorting.
- `SWMU_R3 PMC12909843` (*Nat Commun* 2026, Bingqing Xie*): `qvalue = 0.885 * p.adjust` (Storey/BH scaling).
- `NFU_R3 PMC12361393` (*Commun Biol* 2025, Suyun Wei*): `Reads × 150 bp / 1e9 = Clean G bases`.
- `NFU_R3 PMC12579004` (*Nat Commun* 2025, Yahui Cai*): `Evap rate = Mass change / Area` (`×0.4`).
- `HUBU_R3 PMC12313997` (*Nat Commun* 2025, Jinming Guo*): `T_phase + O_phase = 100%` compositional identity.
- `JSU_Xiaolan_Zhu PMC12574285` (*BMC Med Genomics* 2025): `Start/Stop` genomic coordinates (`r=1.0`).
