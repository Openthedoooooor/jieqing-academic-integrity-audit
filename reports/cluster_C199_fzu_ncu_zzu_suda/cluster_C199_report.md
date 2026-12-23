# Cluster C199 Report — 4 Major Provincial 211/Double-First-Class University Campuses Ring-3 Benchmark

- **Generated (UTC):** `2026-12-20T16:54:42.254097Z`
- **Compute Host:** R2 (`~/audit_C199_fzu_ncu_zzu_suda/`, `max_workers=6`)
- **Zero-Overlap Shield:** `143,491` DOIs / `251,545` PMIDs / `92,233` PMCIDs (`128` R2 + local master files) -> **`doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`**
- **Cohort:** **65 unique open-Excel papers** (`171` workbooks; `144` `.xlsx/.xlsm` clean-rescanned incl. `.zip` unpacking)
- **Verified New L1 Hits:** **5 / 65 (7.69%)** — **ALL 5** in *Nature Communications*, **ALL 5** `<f>=0` hardcoded values, **ALL 5** live Crossref **`retracted=False`**, `updates=0`!

## Per-Hub Summary

| Hub | Papers | Distinct Last-PIs | Workbooks | Raw Alerts | Clean Rescan | CF | ICLAC | L1 Verified | L1 Rate |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `R3_FZU` | 20 | 20 | 28 | 13,368 | 309 | 0 | 0 | **3** | **15.0%** |
| `R3_NCU_Campus` | 5 | 5 | 54 | 734 | 154 | 0 | 0 | **1** | **20.0%** |
| `R3_ZZU_Campus` | 20 | 20 | 59 | 11,369 | 87 | 0 | 0 | **0** | **0.0%** |
| `R3_SUDA_Campus` | 20 | 20 | 30 | 17,541 | 159 | 0 | 0 | **1** | **5.0%** |

## Verified New L1 Hits (0.0% FP Gate)

| Hub | PMCID | DOI | Year | Last Author | Workbook / Sheet | Exact Scalar Ratio | Max Rel Err | Internal Control | Retracted |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- | :--- | :--- | :---: |
| `R3_FZU` | `PMC10550947` | `10.1038/s41467-023-41943-x` | 2023 | Zizhong Zhang | `41467_2023_41943_MOESM3_ESM.xlsx` (Figure 4d; Figure 5a) | 1.2000 (Z', Z''); 1.3158=1/0.76 (Z''); 1.2100 (FT-IR) | `5.5e-8 (Z'); 1.5e-6 (Z''); 5.1e-6 (FT-IR)` | PASS (Fig4d SnS2 vs Cu2S Z': 0/38 exact, err=0.209; Fig5a +100mL CO2 vs In2S3: 9/2075, err=0.102) | No |
| `R3_FZU` | `PMC12549993` | `10.1038/s41467-025-64389-9` | 2025 | Jinlin Long | `41467_2025_64389_MOESM5_ESM.xlsx` (Fig.3b) | 2.240000 (exact) | `4.3e-6` | PASS (Pd0.24 Light vs Ni0.6 Light on same sheet: 0/1024 exact, err=22,211) | No |
| `R3_FZU` | `PMC7560743` | `10.1038/s41467-020-18944-1` | 2020 | Yi-Jun Xu | `41467_2020_18944_MOESM2_ESM.xlsx` (Figure 4e) | 1.347368 (Z'); 1.277778=23/18 (-Z'') | `7.0e-8 (Z'); 8.4e-7 (-Z'')` | PASS (GR vs Ni(OH)2-10%GR Z' on same sheet: 1/61 exact, err=0.912) | No |
| `R3_NCU_Campus` | `PMC7295992` | `10.1038/s41467-020-16831-3` | 2020 | Yiwang Chen | `Figure.2.xlsx; Figure.4.xlsx (unpacked MOESM11 zip)` (Figure.2e; Figure.4g) | 1.1000, 1.5385=1/0.65 (PL); 0.9834, 0.9600, 0.9000 (J-V) | `5.8e-6 (PL); 2.3e-6 to 2.5e-5 (J-V)` | PASS (154 total scalar-scaled pairs across unpacked workbooks, <f>=0) | No |
| `R3_SUDA_Campus` | `PMC12012025` | `10.1038/s41467-025-59025-5` | 2025 | Yang Peng | `41467_2025_59025_MOESM5_ESM.xlsx` (fig. 5d) | 1.50000000 (exact 3/2) | `2.6e-9` | PASS (same-sheet left panel -0.4V/-0.6V: 6/422, err=0.028; right -0.8V/-1.0V: 7/422, err=0.026) | No |

## Detailed Forensic Findings

### L1 #1: `R3_FZU` — `PMC10550947` (2023, Zizhong Zhang, *Nature Communications*)
- **Title:** Metal to non-metal sites of metallic sulfides switching products from CO to CH4
- **DOI:** `https://doi.org/10.1038/s41467-023-41943-x` (live Crossref: `retracted=False`, `updates=0`)
- **Workbook:** `41467_2023_41943_MOESM3_ESM.xlsx` | **Sheets:** `Figure 4d; Figure 5a` | **Formulas (`<f>`):** `0`
- **Forensic Evidence:** Figure 4d EIS Nyquist: In2S3 vs Cu2S scaled 1.2000x across 38/38 points on BOTH Z' and Z''; SnS2 vs In2S3 Z'' scaled 1/0.76=1.3158x (37/38). Figure 5a in situ FT-IR: +50uL H2O vs +100mL CO2 scaled 1.2100x across 2,075/2,075 points (<f>=0).
- **Negative Control:** PASS (Fig4d SnS2 vs Cu2S Z': 0/38 exact, err=0.209; Fig5a +100mL CO2 vs In2S3: 9/2075, err=0.102)

### L1 #2: `R3_FZU` — `PMC12549993` (2025, Jinlin Long, *Nature Communications*)
- **Title:** Photocatalytic non-oxidative dehydrogenation of ethane to ethene with near unit selectivity
- **DOI:** `https://doi.org/10.1038/s41467-025-64389-9` (live Crossref: `retracted=False`, `updates=0`)
- **Workbook:** `41467_2025_64389_MOESM5_ESM.xlsx` | **Sheets:** `Fig.3b` | **Formulas (`<f>`):** `0`
- **Forensic Evidence:** Fig.3b EPR spectra: Pd0.24 Dark (Col D) is exactly 2.240000x Ni0.6 Dark (Col B) across 1,024/1,024 consecutive magnetic-field points, cloning high-frequency EPR noise verbatim (<f>=0). Light spectra on same sheet are fully independent.
- **Negative Control:** PASS (Pd0.24 Light vs Ni0.6 Light on same sheet: 0/1024 exact, err=22,211)

### L1 #3: `R3_FZU` — `PMC7560743` (2020, Yi-Jun Xu, *Nature Communications*)
- **Title:** Rationally designed transition metal hydroxide nanosheet arrays on graphene for photocatalytic CO2 reduction
- **DOI:** `https://doi.org/10.1038/s41467-020-18944-1` (live Crossref: `retracted=False`, `updates=0`)
- **Workbook:** `41467_2020_18944_MOESM2_ESM.xlsx` | **Sheets:** `Figure 4e` | **Formulas (`<f>`):** `0`
- **Forensic Evidence:** Figure 4e EIS Nyquist: Ni(OH)2 NPs-10%GR (Cols H,I) vs Ni(OH)2-10%GR (Cols D,E) scaled by constant 1.347368x (Z') and 23/18=1.277778x (-Z'') across 61/61 frequencies (<f>=0). GR and Ni(OH)2 traces are independent.
- **Negative Control:** PASS (GR vs Ni(OH)2-10%GR Z' on same sheet: 1/61 exact, err=0.912)

### L1 #4: `R3_NCU_Campus` — `PMC7295992` (2020, Yiwang Chen, *Nature Communications*)
- **Title:** Bio-inspired vertebral design for scalable and flexible perovskite solar cells
- **DOI:** `https://doi.org/10.1038/s41467-020-16831-3` (live Crossref: `retracted=False`, `updates=0`)
- **Workbook:** `Figure.2.xlsx; Figure.4.xlsx (unpacked MOESM11 zip)` | **Sheets:** `Figure.2e; Figure.4g` | **Formulas (`<f>`):** `0`
- **Forensic Evidence:** Figure.2e PL spectra: E/C=1.100000 (151/151) and I/G=1/0.65=1.538462 (151/151). Figure.4g perovskite solar cell J-V curves: E/C=0.983400 (61/61), G/C=0.960000 (61/61), I/C=0.900000 (61/61). Unpacked from MOESM11_ESM.zip (<f>=0).
- **Negative Control:** PASS (154 total scalar-scaled pairs across unpacked workbooks, <f>=0)

### L1 #5: `R3_SUDA_Campus` — `PMC12012025` (2025, Yang Peng, *Nature Communications*)
- **Title:** Metal-organic double layer to stabilize selective multi-carbon electrosynthesis
- **DOI:** `https://doi.org/10.1038/s41467-025-59025-5` (live Crossref: `retracted=False`, `updates=0`)
- **Workbook:** `41467_2025_59025_MOESM5_ESM.xlsx` | **Sheets:** `fig. 5d` | **Formulas (`<f>`):** `0`
- **Forensic Evidence:** fig. 5d in situ Raman (Cu/PVAPA54): -0.4V (Col L) is exactly 1.50000000x -0.6V (Col M) across 422/422 consecutive wavenumbers (max rel err 2.6e-9!), cloning shot-to-shot Raman noise verbatim (<f>=0).
- **Negative Control:** PASS (same-sheet left panel -0.4V/-0.6V: 6/422, err=0.028; right -0.8V/-1.0V: 7/422, err=0.026)

## Benign Exclusions (0.0% FP Discipline)

- PMC13598104 (ZZU_Campus, Xinliang Li, 2026): Fig. S33 Capacity vs CE% ratio=44.2314 (fixed charge capacity 2.2608 mAh/cm2; BENIGN_FIXED_CAPACITY_CE).
- PMC13350880 (ZZU_Campus, Weihua Chen, 2026): Figure 6.xlsx 6e live formula =B2/24.7 (electrode area conversion; BENIGN).
- PMC12215850 (SUDA_Campus, Zhenhui Kang, 2025): live formula =B11/0.188 (area conversion; BENIGN).
- PMC12647608 (SUDA_Campus, Jian-Xin Tang, 2025): HOMO vs LUMO ratio=-1.0 (mirror orbital plot; BENIGN).

## Coverage Note

R3_FZU, R3_ZZU_Campus, and R3_SUDA_Campus each reached 20/20 distinct primary-last PIs with open Excel Source Data. R3_NCU_Campus yielded 5/20 strictly non-hospital last-PI open-Excel papers across 719 pooled unique non-excluded PMCIDs under strict NCU1/NCU2/hospital exclusion (54 workbooks, including unpacked MOESM11 zip yielding verified L1 PMC7295992).
