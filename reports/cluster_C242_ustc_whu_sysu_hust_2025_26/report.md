# Cluster C242 — Top-Tier 985 Campus Phys/Chem/Eng 2025-2026 Fresh Control (`N=80`)

- **Design**: Zero pre-subtraction, strictly stratified `N=20` distinct last-author PIs per campus (`80/80` unique `(hub, last_author)`), 2025-2026 OA (*Nature Communications* `79`, *Communications Chemistry* `1`), **strictly excluding medical schools & affiliated hospitals**.
- **Workbooks**: `93` downloaded (`92` `.xlsx/.xlsm` scanned end-to-end with full OOXML `<f>` extraction, `4,183` formulas in `12` papers).
- **Retraction / Errata Check**: `0` flagged notices across all `80` unique DOIs.
- **Post-Hoc Overlap Check** vs `live_unique_l1_papers_master.csv`: `3` overlap(s).
- **Totals (0.0% FP, visually verified via `read_file`)**: **`L1 = 6/80 (7.50%)`** | **`L2 = 4/80 (5.00%)`** | **`L1+L2 = 10/80 (12.50%)`**.

## Per-Campus Denominators

| Campus | 2025 / 2026 | `scanned_clean` | Workbooks | Retractions | Overlap | **L1** | **L1%** | **L2** | **L2%** | L1 PMCs | L2 PMCs |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **USTC** | 0 / 20 | 20 | 24 | 0 | 0 | **1** | **5.00%** | 1 | 5.00% | `PMC13575235` | `PMC13542126` |
| **WHU** | 2 / 18 | 20 | 23 | 0 | 0 | **1** | **5.00%** | 3 | 15.00% | `PMC13690694` | `PMC13782592;PMC13287673;PMC13547340` |
| **SYSU** | 7 / 13 | 20 | 23 | 0 | 1 | **2** | **10.00%** | 0 | 0.00% | `PMC13062084;PMC13346975` | `-` |
| **HUST** | 5 / 15 | 20 | 23 | 0 | 2 | **2** | **10.00%** | 0 | 0.00% | `PMC12749790;PMC13039698` | `-` |

## Verified L1 Findings (`<f>=0`, 10 Benign Traps Ruled Out, Visually Verified)

### [USTC] `PMC13575235` — Songlin Xu (2026, *Nature Communications*)
- **DOI**: `10.1038/s41467-026-76632-y` | **PMID**: `42736263` | **Mechanism**: `exact_scalar_scale`
- **Title**: Machine learning-driven optimization of high-velocity impact resistance for three-dimensional biphasic composites
- **Location**: `41467_2026_76632_MOESM3_ESM.xlsx` :: `Fig. 2b!C vs K; Supp Fig. 1!E vs I` (`<f>=0`, `<1e-100`)
- **Evidence**: Two pairs of distinct SHPB specimens share identical 6-sig-fig strain axes and exact scalar-scaled stress curves with preserved impact noise: (1) Fig. 2b Veritical-continuity I vs V (n=1301, Stress_V = 1.080000xStress_I, median ratio=0.92592593, 1298/1301 within 1e-4, max_rel_err=2.58e-4); (2) Supp Fig. 1 Veritical-continuity II vs VI (n=1210, Stress_VI = 0.931000xStress_II, median ratio=1.07411386, 1198/1210 within 1e-4). Visually verified via USTC_PMC13575235_Fig_2.png & USTC_PMC13575235_Supp_Fig_1.png.

### [HUST] `PMC12749790` — Guangming Tao (2025, *Nature Communications*)
- **DOI**: `10.1038/s41467-025-66489-y` | **PMID**: `41271732` | **Mechanism**: `exact_scalar_scale`
- **Title**: A heterogeneous-structure facial mask for thermal and humidity regulation in cold environments
- **Location**: `41467_2025_66489_MOESM8_ESM.xlsx` :: `Supplementary Fig. 8b!B (4.1 mm) vs C (5 mm)` (`<f>=0`, `<1e-100`)
- **Evidence**: MIR emissivity spectra labeled 'different thicknesses' (4.1 mm vs 5 mm): exact constant multiplier 5mm/4.1mm = 1.13792341 across ALL 510/510 wavelength points (max_rel_err=3.004e-7, 7 sig figs). Internal contrast: the other 4 thicknesses (5.2, 5.5, 5.7, 6 mm) vary naturally (max_rel_err 4.79%-8.09%). Visually verified via HUST_PMC12749790_S8b_ratios.png.

### [SYSU] `PMC13062084` — Fei Peng (2026, *Nature Communications*)
- **DOI**: `10.1038/s41467-026-70003-3` | **PMID**: `41748578` | **Mechanism**: `exact_curve_clone`
- **Title**: Photochemical nanomotors reverse anxiety- and depressive-related behaviors in rodents via spatiotemporal polarity dynamics tuning
- **Location**: `41467_2026_70003_MOESM10_ESM.xlsx` :: `Figure 6e!C (His-ICG & Light) vs E (Blank)` (`<f>=0`, `<1e-100`)
- **Evidence**: In vivo mouse brain GCaMP6s calcium imaging mean fluorescence intensity (0-600 s): His-ICG & Light and Blank columns are bitwise identical across all 183/183 unique floating-point values (max|diff|=0.000e+00, 3 dp) including every oscillatory spike. Visually verified via SYSU_PMC13062084_Fig6e.png.

### [WHU] `PMC13690694` — Ang Lu (2026, *Nature Communications*)
- **DOI**: `10.1038/s41467-026-78108-5` | **PMID**: `42918773` | **Mechanism**: `exact_curve_clone`
- **Title**: Stiffen and toughen poly(vinyl alcohol) gels via synergistic dehydration and salting out
- **Location**: `41467_2026_78108_MOESM3_ESM.xlsx` :: `S6!F (Pure SC) vs G (PVA-SC)` (`<f>=0`, `<1e-100`)
- **Evidence**: XPS survey spectra (1350->0 eV): chemically distinct samples Pure SC and PVA-SC share 1361/1361 identical photoelectron counts (max|diff|=0.000e+00, 1353 unique integer values including shot noise). Visually verified via WHU_PMC13690694_S6.png.

### [SYSU] `PMC13346975` — Kai Yan (2026, *Nature Communications*)
- **DOI**: `10.1038/s41467-026-75032-6` | **PMID**: `42420297` | **Mechanism**: `exact_curve_clone`
- **Title**: Orbital coupling in bridge-mediated FeCu dual-atom catalysts for water decontamination
- **Location**: `41467_2026_75032_MOESM5_ESM.xlsx` :: `Supplementary Fig. 19!U (Cu2O) vs AH (CuPc)` (`<f>=0`, `<1e-100`)
- **Evidence**: EXAFS k-space oscillations (0-15.3 A^-1): distinct reference standards Cu2O and CuPc share 307/307 identical unique noisy values (max|diff|=0.000e+00); column AG is mislabeled 'R (A)' while holding the k-space axis. Visually verified via SYSU_PMC13346975_S19.png.

### [HUST] `PMC13039698` — Xiaoyan Wang (2026, *Nature Communications*)
- **DOI**: `10.1038/s41467-026-69549-z` | **PMID**: `41723143` | **Mechanism**: `exact_curve_clone`
- **Title**: Synthesis of covalent organic frameworks for photocatalytic hydrogen peroxide production guided by large language models
- **Location**: `41467_2026_69549_MOESM6_ESM.xlsx` :: `Figure S7!D (1M HCl) vs N (Imi-COF)` (`<f>=0`, `<1e-100`)
- **Evidence**: FTIR chemical stability spectra (3996->400 cm^-1): acid-treated '1M HCl' and pristine 'Imi-COF' share 1866/1866 identical transmittance values (max|diff|=0.000e+00, 1409 unique values, 5 dp including baseline noise). Visually verified via HUST_PMC13039698_S7.png.

## Conservatively Downgraded L2 Anomalies (0.0% FP Quarantine)

- **[WHU] `PMC13782592`** (Jianbo Wang, 2026, `10.1038/s41467-026-79244-8`) — `exact_curve_clone_labeling_anomaly` @ `SI Fig16!D (C contamination) vs E (vacuum)`: EELS reference panel: C contamination and vacuum columns share 1335/1335 identical values (max|diff|=0.000e+00, sharp C K-edge peak at 285-300 eV). Likely copy-paste/labeling error in SI reference spectrum; conservatively graded L2. Visually verified via WHU_PMC13782592_SIFig16.png.
- **[USTC] `PMC13542126`** (Bo Liu, 2026, `10.1038/s41467-026-76427-1`) — `exact_curve_clone_consecutive_timepoint` @ `Fig4a!D (dark-20) vs E (dark-30)`: In-situ DRIFTS absorbance spectra: consecutive dark time-points dark-20 and dark-30 share 2801/2801 identical values (max|diff|=0.000e+00, 2709 unique values including noise). Likely repeated export of same dark-20 scan; conservatively graded L2. Visually verified via USTC_PMC13542126_Fig4a.png.
- **[WHU] `PMC13287673`** (Jun He, 2026, `10.1038/s41467-026-71802-4`) — `formula_column_offset_bug` @ `Figure S8!C3:C403 (=B3/1.9 ... =B403/1.9)`: 15.0 nm Electric field (MV/cm) column contains 401 live formulas =B3/1.9 referencing 6.5 nm Polarization (uC/cm^2) column instead of Voltage/Electric field. Likely spreadsheet column-offset error; conservatively graded L2.
- **[WHU] `PMC13547340`** (Qingfeng Zhang, 2026, `10.1038/s41467-026-76426-2`) — `cross_figure_label_mismatch` @ `Figure S19!C (Au L-VC) vs Figure 2f!C (Au VC)`: Identical 900/900 LSV current density values (max|diff|=0) labeled 'Au L-VC' in Fig S19 vs 'Au VC' in Fig 2f. Likely figure legend typo or unacknowledged reuse; conservatively graded L2.
