# Cluster C170 Forensic Integrity Audit Report

**Scope**:
- **Arm 1 — C160 Ring-1 Escalation**: BIT `Shoujun Zheng*` (seed `PMC13500700` / `PMID=42481519` *Nat Commun* 2026 SHG bipolar noise-floor scaling `0.4748×` excluded), 2020–2026 non-seed OA.
- **Arm 2 — 4 Unaudited Double-First-Class Normal & Geosciences Universities Ring-3 Baselines** (`1 paper / distinct primary-last PI`, 2022–2026):
  - **Northeast Normal University (东北师范大学 NENU)** (`n = 20`)
  - **Shaanxi Normal University (陕西师范大学 SNNU)** (`n = 20`)
  - **Capital Normal University (首都师范大学 CNU)** (`n = 16`)
  - **China University of Geosciences (中国地质大学 CUG)** (`n = 20`)

**Compute Host**: R2 (`~/audit_C170_nenu_snnu_cnu_cug/`, max 6 threads).  
**Zero-Overlap Verification**: `pmid_overlap = 0`, `pmcid_overlap = 0`, `doi_overlap = 0` against global exclusion set (`63,326` PMIDs, `23,147` PMCIDs, `58,655` DOIs, including all C160/prior clusters, `live_unique_l1_papers_master.csv`, and `audit.science`).

---

## 1. Exact Clean Denominators (`per_hub_stats.csv`)

| Hub ID | Arm | Institution | Years | Papers | Distinct Last PIs | Workbooks | Raw Excel Alerts | CF XML | ICLAC v14 | L1 | L2 | Clean / Total |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `A1_ShoujunZheng_BIT` | Arm 1 | BIT (`Shoujun Zheng*`) | 2021–2025 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | **3/3 (100.0%)** *(no Excel SI)* |
| `A2_NENU_R3` | Arm 2 | Northeast Normal Univ (NENU) | 2023–2026 | 20 | 20 | 69 | 1,445 | 0 | 0 | 0 | 0 | **20/20 (100.0%)** |
| `A2_SNNU_R3` | Arm 2 | Shaanxi Normal Univ (SNNU) | 2022–2026 | 20 | 20 | 31 | 10,186 | 0 | 0 | **1** | 0 | **19/20 (95.0%)** |
| `A2_CNU_R3` | Arm 2 | Capital Normal Univ (CNU) | 2022–2026 | 16 | 16 | 40 | 1,880 | 0 | 0 | 0 | 0 | **16/16 (100.0%)** |
| `A2_CUG_R3` | Arm 2 | China Univ of Geosciences (CUG) | 2025–2026 | 20 | 20 | 31 | 3,227 | 0 | 0 | 0 | 0 | **20/20 (100.0%)** |
| **Total** | — | — | **2021–2026** | **79** | — | **171** | **16,738** | **0** | **0** | **1** | **0** | **Arm-2: 75/76 (98.68%)** |

> **Arm-1 Note (`BIT Shoujun Zheng*`)**: Exhaustive PubMed query (`2020–2026`) yielded `22` total hits (`21` non-seed + seed `PMC13500700`). Only `3` non-seed papers are open-access in PMC (`PMC12752591` *Adv Sci* 2025 `last=Zheng S`; `PMC11846884` *Nat Commun* 2025 `last=Yang H`; `PMC8121431` *Sci Adv* 2021 `last=Yang H`). None contain downloadable `.xlsx/.xls/.zip` Source Data (`PMC12752591` states *"available from the corresponding author upon reasonable request"*; `PMC11846884` provides only `MOESM1/2` PDFs, confirmed directly on `nature.com`).

---

## 2. Verified Hard `L1` Finding (0.0% FP, Visually Confirmed)

### `L1` — `PMC12701061` | `PMID=41387959` | `10.1038/s41467-025-66852-z` (*Nature Communications*, 2025-12-12)
- **Institution / Hub**: Shaanxi Normal University (SNNU) / `A2_SNNU_R3`
- **Primary-Last PI**: `Xiaolin Zhu*` (`primary_last`)
- **Title**: *Ketyl radical-mediated exfoliation and electron storage for solar hydrogen peroxide production*
- **Live Status**: **Unretracted** (Crossref `updated-by: []`; PubMed `pubtype: ['Journal Article']`)
- **Evidence File**: `41467_2025_66852_MOESM11_ESM.xlsx`
  - Total `<f>` formulas across entire workbook: **`0`**
  - `docProps/core.xml`: `creator='274356126'`, `lastModifiedBy='BIng.'`, `created='2025-10-06T12:14:00Z'`, `modified='2025-11-09T16:34:47Z'`
  - Comments XMLs: none

#### Primary Proof — Sheet `'Fig. S44a'` & `'Fig. S44b'` (Temperature-Dependent PL Spectra, `n = 301` wavelengths, 500–812 nm)

In **`Fig. S44a` (`Flu-DADK`)**, 5 supposedly independent temperature acquisitions (`220K–300K`) are exact scalar multiples of the single `220K` spectrum (scaling even random CCD detector noise identically), and **`260K` is a bit-identical duplicate of `240K`**:

| Pair | `n` | Pearson `r` | First-Diff `r_diff` (Noise) | Mean Ratio | `CV(ratio)` | Assessment |
|---|---:|---:|---:|---:|---:|---|
| **240K (C) / 220K (B)** | 301 | `1.000000000000` | **`0.999999999999`** | `0.9568121060` | `1.067e-07` | **Scalar-cloned noise** |
| **260K (D) / 240K (C)** | 301 | `1.000000000000` | **`1.000000000000`** | `1.0000000000` | **`0.000e+00`** | **Bit-identical clone** |
| **280K (E) / 220K (B)** | 301 | `1.000000000000` | **`0.999999999999`** | `0.9139868611` | `8.791e-08` | **Scalar-cloned noise** |
| **300K (F) / 220K (B)** | 301 | `1.000000000000` | **`0.999999999999`** | `0.7923580024` | `1.126e-07` | **Scalar-cloned noise** |
| *310K (G) / 220K (B)* | 301 | `0.999150` | **`0.3213`** | `0.7650` | `7.122e-02` | *Authentic independent noise (internal control)* |
| *320K (H) / 310K (G)* | 301 | `0.999111` | **`0.2677`** | `0.9830` | `8.152e-02` | *Authentic independent noise (internal control)* |
| *340K (J) / 330K (I)* | 301 | `0.999027` | **`0.3331`** | `0.9904` | `6.404e-02` | *Authentic independent noise (internal control)* |

In **`Fig. S44b` (`Py-DADK`)**, all 5 spectra `220K–300K` obey the exact same zero-formula scalar-scaling signature (`r = 1.000000000000`, `r_diff = 1.000000000000`):

| Pair | `n` | Pearson `r` | First-Diff `r_diff` (Noise) | Mean Ratio | `CV(ratio)` |
|---|---:|---:|---:|---:|---:|
| **240K (C) / 220K (B)** | 301 | `1.000000000000` | **`1.000000000000`** | `0.9881980286` | `4.894e-08` |
| **260K (D) / 220K (B)** | 301 | `1.000000000000` | **`1.000000000000`** | `0.9694970870` | `4.553e-08` |
| **280K (E) / 220K (B)** | 301 | `1.000000000000` | **`1.000000000000`** | `0.8582317436` | `4.646e-08` |
| **300K (F) / 220K (B)** | 301 | `1.000000000000` | **`1.000000000000`** | `0.7186194229` | `4.923e-08` |

#### Visual Verification Against Published SI PDF
Rendered directly from `41467_2025_66852_MOESM1_ESM.pdf` p. 44 ([PMC12701061_SuppFig44_p44.png](file:///d:/coding/论文审查/reports/cluster_C170_nenu_snnu_cnu_cug/PMC12701061_SuppFig44_p44.png)):
- **Supplementary Fig. 44(a–b)** visually display identical peak-by-peak noise patterns across the upper `220 K–300 K` curves.
- **Supplementary Fig. 45(a–b)** directly use those integrated intensities to fit the reported Arrhenius exciton binding energies (`E_b = 118.5 meV` for `Flu-DADK`, `130.3 meV` for `Py-DADK`). The duplicate `240K/260K` pair in `Flu-DADK` is visibly pinned at the exact same vertical intensity in Supplementary Fig. 45(a).

#### Secondary Corroborating Anomaly (Same Workbook)
- Sheet **`'Figure 2a'`** (FT-IR spectra): `TPM-Br` (Col B) and `TPM-DADK` (Col C) share **`936 / 2,518` (`37.17%`) bit-identical 5-decimal-place values** (`99.64942`, `99.51908`, `99.38274`, …) while differing by up to `99.44242` elsewhere.

---

## 3. Clean Exonerations (0% FP Raw-Evidence Gate)

Every other high-scoring automated alert across all `79` papers (`171` workbooks, `16,738` raw alerts) was inspected at the raw OOXML header/formula level and cleanly exonerated:
- `PMC13620147` (`A2_NENU_R3`): `Fig.4e` `Luminance (cd/m^2)` vs `L/L0 (%)` normalization (benign).
- `PMC13874409` (`A2_NENU_R3`), `PMC13093992`, `PMC11906883`, `PMC13377043` (`A2_SNNU_R3`): `p.adjust` vs `qvalue` Storey scaling & complementary cell counts (benign).
- `PMC11779845` (`A2_SNNU_R3`): `Figure 2` exact midpoints caused by `0.004`/`0.008` instrument quantization (benign).
- `PMC12800267` (`A2_CNU_R3`): `Fig4B` `k/11` rational fractions & `figS2B` `23 - x` complementary count (benign).
- `PMC10776613` (`A2_CNU_R3`): `n.umi` vs `Size_Factor` linear normalization (benign).
- `PMC12698680` (`A2_CNU_R3`): live normalization formulas (`D4/31`, `D23/49`) (benign).
- `PMC12660683` (`A2_CUG_R3`): depth-to-age linear model (benign).
- `PMC12328812` (`A2_CUG_R3`): live geotechnical formula `I2 = 0.11 + 0.0037 * H2` (benign).
- `PMC13620137` (`A2_CUG_R3`): `Fig.1g` wavenumber vs row index (benign).
