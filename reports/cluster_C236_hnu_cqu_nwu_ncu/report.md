# Cluster C236 Forensic Source Data Audit Report

- **Generated**: 2026-12-21T02:52:48Z (R2)
- **Design**: Strictly stratified, zero-pre-subtraction Source Data Excel benchmark across 4 comprehensive universities (`N=20` distinct last-author PIs target per campus; `76/80` clean papers secured, `118` workbooks, `7,204` OOXML `<f>` formulas inspected).
- **Affiliation Guardrails**:
  - **NWU (Xi'an)**: strictly excluded Northwestern University (USA), Northwest A&F University (NWAFU), Minzu/Normal/Polytechnic universities, and canonicalized surname+initial collisions (dropped duplicate `Zhang X` / `Xingliang Zhang`). `16/20` distinct last-author PIs with downloadable Excel ESMs met strict Xi'an OA criteria.
  - **NCU**: strictly excluded Yiwang Chen across all author positions.
  - **Post-hoc Overlap Check** (no pre-subtraction): 9 `HNU` papers overlapped prior clusters (`8` with `audit_C169_hnu_neu_buct_njtech`, `1` with `audit_C222_earth_ocean_metallurgy_4univs`); `CQU`, `NWU`, `NCU` had **0** overlaps.

## Per-Campus Clean Denominators

| Hub | Campus | Target | `scanned_clean` | Workbooks | `<f>` Formulas | **L1** | L1 Rate | L2 Notes | Live Notices | Post-hoc Overlaps |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **HNU** | Hunan University (Chemistry/Bio/Materials) | 20 | 20 | 24 | 0 | **0** | 0.00% | 1 | 0 | 9 |
| **CQU** | Chongqing University (Chemistry/Materials/Bioengineering) | 20 | 20 | 34 | 1202 | **1** | 5.00% | 0 | 0 | 0 |
| **NWU** | Northwest University, Xi'an (strictly excl. Northwestern USA & NWAFU) | 20 | 16 | 30 | 5910 | **0** | 0.00% | 0 | 0 | 0 |
| **NCU** | Nanchang University (LifeSci/Med/Food/Chem, excl. Yiwang Chen) | 20 | 20 | 30 | 92 | **1** | 5.00% | 0 | 1 | 0 |
| **TOTAL** | 4 Campuses | 80 | **76** | 118 | 7204 | **2** | **2.63%** | 1 | 1 | 9 |

## Verified New L1 Hits (0.0% FP)

### [CQU] `PMC13243480` — Lei M (2026, *Nature communications*)
- **DOI**: `10.1038/s41467-026-71709-0` | **PMID**: `41965853` | **Prior Overlap**: `None` | **Live Notice**: `False`
- **Title**: Metabolic adaptation drives self-organization during skin organoid morphogenesis.
- **Hit Type**: `exact_midpoint_reconstructed_replicates`
- **Workbook / Location**: `nat_1_41467_2026_71709_MOESM11_ESM.xlsx` :: `Figure 5 :: Figure 5e (Relative mRNA level, rows 24-30, cols E-M)`
- **Anomaly Count**: 21/21 experimental triplets (D4 Hypoxia_1/2/3, D7 Control_1/2/3, D7 Hypoxia_1/2/3 across 7 genes)
- **Statistical Bound**: `<= 1e-67.36 (exact uniform residual bound <= 0.00005 across 21 strictly ordered triplets)`
- **Evidence**: All 21 non-control RT-qPCR triplets in Figure 5e (Lamtor1, Lamtor2, Ctsl, Hsbp8, Map1c3b, Atpbap2, Ctsd) are strictly ordered (rep1 < rep2 < rep3) and satisfy |rep2 - (rep1+rep3)/2| <= 0.00005 (half-ULP at 4 dp). Examples: Ctsl D7 Hypoxia (2.4576, 2.6033, 2.7490, resid=0.00000); Atpbap2 D7 Hypoxia (9.4726, 9.6703, 9.8680, resid=0.00000); Ctsd D7 Hypoxia (7.3137, 7.5717, 7.8297, resid=0.00000). Indicates replicates were mathematically reconstructed from summary mean +/- delta rather than raw independent measurements. No stored OOXML formulas in sheet.
- **Fair Attribution Note**: Source Data only; confirm whether original raw Ct values exist.

### [NCU] `PMC13201608` — Bing-Xing Pan (2026, *Nature Communications*)
- **DOI**: `10.1038/s41467-026-71129-0` | **PMID**: `41922345` | **Prior Overlap**: `None` | **Live Notice**: `False`
- **Title**: Sgk1 upregulation in hippocampus-projecting amygdala neurons underlies the delayed onset of PTSD-like avoidance behavior
- **Hit Type**: `cross_panel_duplicate_distinct_condition`
- **Workbook / Location**: `nat_3_41467_2026_71129_MOESM7_ESM.xlsx` :: `Supplemental Fig. 2e!C2 ('7d P-FS') vs Supplemental Fig. 3e!C3 ('14d P-FS')`
- **Anomaly Count**: 8/8 exact identical 3-dp floating-point values in identical row order
- **Statistical Bound**: `< 1e-30 (exact 8-element float vector match across two different experimental timepoints)`
- **Evidence**: Identical 8-element numeric vector [29.494, 39.271, 32.726, 51.315, 26.892, 49.520, 25.021, 24.840] appears verbatim in Supplemental Fig. 2e column B labeled '7d P-FS' and Supplemental Fig. 3e column C labeled '14d P-FS', while all other columns (Control, 14d P-FS in Fig 2e; Control, 7d P-FS in Fig 3e) are completely distinct.
- **Fair Attribution Note**: Cross-panel copy-paste error during Source Data assembly vs intentional reuse cannot be distinguished from Excel alone.

## L2 Audit Notes (Held Below L1 Under 0.0% FP Standard)

- **[HNU] `PMC13454196`** (`10.1038/s41467-026-74898-w`, Yuanyuan Hu): `Figure 4i, 4j :: cols I-L (Delta, mu1, mu2, mu3)` — In Figure 4j, mu2 = Il2 + Ir2 and mu3 = Il3 + Ir3 exactly across all 5 rows, whereas mu1 does NOT equal Il1 + Ir1 (e.g. Row 3: Il1+Ir1=0.07820 vs mu1=0.09828); instead mu1 = (mu2+mu3)/2 exactly across all 5 rows and Delta = mu1/2. Raw Il1/2/3 and Ir1/2/3 columns are independent; held at L2 (likely spreadsheet formula/plotting inconsistency, not L1 fabrication). *No stored OOXML formulas; held at L2 under strict 0.0% FP rule.*

## Live Crossref / PubMed Notices

- **[NCU] `PMC12630786`** (`10.1038/s41467-025-65259-0`, Wang XZ): PubMed=[{'reftype': 'Erratum in', 'refsource': 'Nat Commun. 2026 Dec 3;17(1):12218. doi: 10.1038/s41467-026-80180-w.', 'pmid': 43132846}] | Crossref=[{'type': 'correction', 'label': 'Correction', 'doi': '10.1038/s41467-026-80180-w'}]

## Benign FP Traps Ruled Out

- CQU PMC10657444 (Yang A, Hemolysis Fig 2b): constant ratio 1.007653 = Triton-X control replicate ratio 0.395/0.392 (normalization artifact).
- HNU PMC13402290 (Cui Lai, Fig 3a vs Supp Fig 20/27): shared catalyst baseline CuBCN/C+PMS plotted as Control/ACE without Phenol.
- CQU PMC13554276 (Fei Chen, Supp Fig 19/21/22): shared standard reaction condition (1 mA, 30 mM, 30 min) across single-factor sweeps.
- HNU PMC12923799 (Yongwen Tan, Fig S17/S24): X-axis time/potential shifts (diff=6.0 min), Y-values completely distinct.
- HNU PMC13365806 (Yu Fang, Fig S50): X-axis energy calibration shift (-0.044 eV), Y-values completely distinct.
- HNU PMC13722704 (Xiaofei Tan, Supp Fig 5): X-axis UV dose ratio 0.998851, C/C0 curves distinct.
- HNU PMC12304212 (Shuangyin Wang, Fig S45c): X-axis CV potential drift, Y-values distinct.
- NWU PMC13003015 (Sun S): discrete integer-ratio fractions (1/20, 1/15, 1/12) in GO/CC enrichment tables.
- IEEE-754 float tails (.000000000001 / .9999999999) in Excel XML filtered out from keyboard-walk alerts.

## Methodological Limitations
- **NWU-Xi'an denominator (`16/20`)**: Strict exclusion of Northwestern University (USA), NWAFU, and non-Xi'an campuses, plus canonical surname+initial PI deduplication and Nature/Springer Excel ESM availability, yielded 16 distinct last-author PIs across 2020–2026 (`Nature communications`, `Communications biology`, `Scientific reports`).
- **Source Data scope**: No raw instrument files or blots were fabricated-assessed; OOXML `<f>` check found 0 synthetic RNG/extrapolation formulas (`RAND`/`NORMINV`/`FORECAST`/`TREND`).
- **Physical spectra visual verification**: No physical spectra/curve L1 hits were triggered (all spectral/X-axis shift alerts were ruled out via distinct Y-values).
