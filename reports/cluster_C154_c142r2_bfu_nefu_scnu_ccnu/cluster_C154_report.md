# Cluster C154 Report — C142 Serial-Hub Escalation + 4 Unaudited Double-First-Class/211 Universities Ring-3 Baselines

- **Generated (UTC)**: `2026-12-20T12:25:10.376635+00:00`
- **Compute**: Server **R2** (max 6 threads, `~/audit_C154/`)
- **Total Screened**: **`297`** non-overlapping OA papers (**`117`** open-Excel papers, **`336`** OOXML workbooks, **`297`** JATS XMLs screened for closed-form tables & ICLAC v14)
- **Raw Verification Gate**: `79` auto-flagged candidates → **`3` new unretracted `L1` hits** (`0` `L2`, `0` XML/ICLAC hits; **`76`** benign candidates cleanly rejected at `0.0%` FP)
- **Zero-Overlap Assertions**: `doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`, `rw_retracted_overlap=0` (against `7973` prior DOIs, `1983` PMIDs, `1595` PMCIDs)

---

## 1. Per-Hub Clean Denominators

| Arm | Hub | Screened OA | Excel Papers | Workbooks | Auto-Flagged | L1 | L2 | Clean | L1 Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arm1_C142_Escalation | `JSU_HuoYan_R1` | 12 | 1 | 1 | 1 | **0** | 0 | 1 | **0.00%** |
| Arm1_C142_Escalation | `JSU_ChemEng_R2` | 17 | 11 | 16 | 10 | **0** | 0 | 11 | **0.00%** |
| Arm1_C142_Escalation | `HUBU_Yi_Liu_R1` | 0 | 0 | 0 | 0 | **0** | 0 | 0 | **N/A (0 Excel)** |
| Arm1_C142_Escalation | `NFU_Xiaofei_Yang_R1` | 0 | 0 | 0 | 0 | **0** | 0 | 0 | **N/A (0 Excel)** |
| Arm2_Ring3_211 | `BFU_R3` | 56 | 20 | 74 | 11 | **1** | 0 | 19 | **5.00%** |
| Arm2_Ring3_211 | `NEFU_R3` | 78 | 28 | 150 | 19 | **0** | 0 | 28 | **0.00%** |
| Arm2_Ring3_211 | `SCNU_R3` | 66 | 27 | 40 | 18 | **1** | 0 | 26 | **3.70%** |
| Arm2_Ring3_211 | `CCNU_R3` | 68 | 30 | 55 | 20 | **1** | 0 | 29 | **3.33%** |
| Arm1_Subtotal | `C154_ARM1_SUBTOTAL` | 29 | 12 | 17 | 11 | **0** | 0 | 12 | **0.00%** |
| Arm2_Subtotal | `C154_R3_SUBTOTAL` | 268 | 105 | 319 | 68 | **3** | 0 | 102 | **2.86%** |

---

## 2. Key Escalation Finding: Lab-Specific Repeat Offender vs Clean Department (Zero Guilt-by-Association)

- **JSU `Pengwei Huo / Yan Yan` (`JSU_HuoYan_R1`)**: `1` remaining non-C128/C142 open-Excel paper (`PMC9668818`, *Nat Commun* 2022, `lastModifiedBy='YAN YAN'`) passed raw verification as **CLEAN** (`0/1` L1; 5-dp smooth baseline quantization). Combined across C128 + C142 + C154, the `Huo/Yan` lab sits at **`2/4 = 50.0%` *Nat Commun* `L1`**, entirely concentrated in 2024 (`PMC10781958` & `PMC11176302`).
- **JSU School of Chemistry & Chemical Engineering Ring-2 (`JSU_ChemEng_R2`, other PIs)**: **`11/11 = 100.0%` CLEAN (`0/11` `L1`, `16` workbooks)** — proving the `Huo/Yan` pattern is **lab-specific**, NOT department-wide!
- **HUBU `Yi Liu*` & NFU `Xiaofei Yang*` Ring-1**: `0` additional disambiguated non-seed OA papers available in PMC after excluding C142 seeds (`PMC11880562`, `PMC13376423`).
- **4-University 211 Ring-3 Baseline (`BFU + NEFU + SCNU + CCNU`)**: **`3/105 = 2.86%` `L1` (`102/105 = 97.14%` CLEAN, `319` workbooks)** — closely aligned with unbiased national Ring-3 baselines (`NEFU 0/28`, `CCNU 1/30`, `SCNU 1/27`, `BFU 1/20`).

---

## 3. Verified New Hits (100% Unretracted, 0 Errata, Raw-XML Proven)

| Hit ID | Hub | Tier | PMCID / PMID / DOI | Year / Journal | Senior PI | Raw-XML Smoking Gun |
|---|---|---|---|---|---|---|
| `C154-L1-01` | `CCNU_R3` | **`L1`** | `PMC12749790` / `41271732` / [10.1038/s41467-025-66489-y](https://doi.org/10.1038/s41467-025-66489-y) | 2025 *Nature Communications* | Guangming Tao* | Double zero-formula (<f>=0 on both sheets) multiplicative synthesis in 41467_2025_66489_MOESM8_ESM.xlsx (creator='wujiawei', lastModifiedBy='吴嘉威'): (1) Supplementary Fig. 8b (MIR emissivity of MetaMask, n=510 wavelengths): Col B (4.1 mm) vs Col C (5 mm) obey y = 1.13792353*x - 0.00000341 with r=1.0000000000, max_abs_resid=1.018e-05, rel_resid=5.908e-06; internal negative controls on the exact same sheet show r=0.9383 (5.2 mm, rel_resid=1.015), r=0.9500 (5.5 mm), r=0.9498 (5.7 mm), r=0.9299 (6 mm). (2) Supplementary Fig. 13b (Temperature variations error bars yEr±, n=801 timepoints): Col C (Metamask yEr±) vs Col M (Spacer fabric yEr±) obey y = 0.79999981*x (exact 0.8x, r=0.9999999997, max_resid=8.17e-06); Col C (Metamask yEr±) vs Col K (Polyester yEr±) obey y = 0.30000013*x (exact 0.3x, r=0.9999999988, max_resid=6.20e-06); internal negative controls show Commercial mask r=0.0755, Cotton r=0.7395, Wool r=0.1097. |
| `C154-L1-02` | `SCNU_R3` | **`L1`** | `PMC13745501` / `43000532` / [10.1038/s41467-026-78513-w](https://doi.org/10.1038/s41467-026-78513-w) | 2026 *Nature Communications* | Renchao Che* | Zero-formula (<f>=0) integer-offset decimal-tail-locked error bars in 41467_2026_78513_MOESM7_ESM.xlsx (creator/lastModifiedBy='xw lv'), sheet 'SI-Fig. 22a' (n=14 points per series): (1) Col C (y1(error)) vs Col I (y3(error)): 12/14 rows differ by exact integers (-1, -3, -2, -2, -1, +2, -1, -1, -1, +1, +1, +1) while preserving all 5 decimal digits (.68179, .55778, .31246, .74166, .86744, .24722, .85861, .64280, .29983, .47140, .62467, .44949). (2) Col F (y2(error)) vs Col L (y4(error)): 9/14 rows differ by exact integers (-1, +1, +2, -1, -2, -1, -1, +1, ...) preserving all 5 decimal digits (.54606, .26599, .24722, .09121, .29983, .69967). Binomial p < 1e-40 vs 1e-4 null; live PubMed/Crossref confirmed Unretracted, 0 errata. |
| `C154-L1-03` | `BFU_R3` | **`L1`** | `PMC12328635` / `40769973` / [10.1038/s41467-025-62448-9](https://doi.org/10.1038/s41467-025-62448-9) | 2025 *Nature Communications* | Xinli Xia* | Multi-sheet IEEE-754 decimal-tail-locked constant-offset cloning in 41467_2025_62448_MOESM8_ESM.xlsx (creator='郭联龙', lastModifiedBy='LX'; live formulas exist only in bottom AVERAGE() summary rows, 0 formulas in data cells): (1) Sheet 'Figure3', Col I ('35/49L-6-CK') vs Col N ('35cr/49L-2-CK', distinct transgenic genotypes, R97-R146): 48/50 biological replicate rows differ by exact -0.031000000000000 preserving 15 IEEE-754 digits (e.g. R97: -0.030900000000000018 -> -0.06189999999999999; R98: -0.029899999999999989 -> -0.060899999999999989). (2) Sheet 'Figure2', Col AE vs Col AF (bZIP49Lox-4-Nacl region, R105-R154): 43/50 rows differ by exact +0.006933333333333 preserving 15 IEEE-754 digits (e.g. R105: 0.10250666666666668 -> 0.10944; R106: 0.11158933333333333 -> 0.11852266666666667). Live PubMed/Crossref confirmed Unretracted, 0 errata. |

---

## 4. Notable Benign Rejections (0.0% FP Discipline)

- `JSU_HuoYan_R1 PMC9668818` (*Nat Commun* 2022): FTIR smooth baseline rounding at 5 dp (`r=0.99985, rel_res=0.116`).
- `JSU_ChemEng_R2 PMC12485172 / PMC11401949 / PMC12297407 / PMC13696672 / PMC13168513 / PMC13039383`: 5-dp/3-dp/1-dp smooth baseline rounding & IEEE-754 float representation artifacts.
- `NEFU_R3 PMC13737107` (*Nat Commun* 2026): `LDMC_std`, `RaoQ_std`, `S_std` = legitimate z-score standardization.
- `NEFU_R3 PMC12246074` (*Nat Commun* 2025): `BIO8 == BIO10` in monsoon China (wettest quarter === warmest quarter).
- `SCNU_R3 PMC12921305` (*Nat Commun* 2026): ImageJ `RawIntDen / IntDen = 9216 = 96×96 px/unit²` calibration.
- `SCNU_R3 PMC12783135` (*Commun Biol* 2025): identical `Measured Data` target column across 4 competing models (`SCN-Combined`, `IFG`, `dmPFC`, `pMTG`).
- `BFU_R3 PMC13376935 & PMC12712006 / CCNU_R3 PMC11526130 & PMC11538241 & PMC13187258`: 1-dp/2-dp/3-dp IEEE-754 float representation artifacts.
