# Wave M36: Blinded Global Chemistry / Materials / Catalysis *Nature Communications* Source Data Excel Benchmark (2024–2026)

- **Design**: Zero pre-subtraction, strict SHA-256 blinding (`M36-001`–`M36-100`), seed `20261236`.
- **Sampling**: `50` Mainland China-corresponding vs `50` pure US/EU-corresponding (**0 Chinese co-authors**), total `N = 100`.
- **Source**: PubMed Central *Nature Communications* (2024–2026), chemistry / materials / catalysis / energy / electrochemistry / nanomaterials keywords, downloadable `MOESM*.xlsx/.xls` Source Data.
- **Scanner**: Full OOXML `<f>` live-formula audit + bit-identical duplicate curve + exact scalar scaling + exact affine clone + constant-step linear extrapolation + sub-window clone detectors.
- **Blinded Lock**: `blind_grades_locked.json` and 300 DPI evidence plates were verified and locked **BEFORE** reading `manifest_region_key.json`.
- **Strict External Quarantine**: Any US/EU finding is written exclusively to `international_control_hits.csv`.

## Exact Denominators & Prevalence (`per_hub_stats.csv`)

| Region | Papers (N) | Workbooks | Clean | L1 | L2 | L1 % (95% Wilson CI) | L1+L2 % (95% Wilson CI) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mainland China | 50 | 194 | 50 | 0 | 0 | 0.00% (0.00%–7.13%) | 0.00% (0.00%–7.13%) |
| Pure US/EU (0 CN co-authors) | 50 | 189 | 47 | 2 | 1 | 4.00% (1.10%–13.46%) | 6.00% (2.06%–16.22%) |

## Statistical Comparison (Two-Sided Fisher Exact Test)

- **L1 only (`CN 0/50` vs `US/EU 2/50`)**: `p = 0.494949` (OR = `0.0`)
- **L1 + L2 (`CN 0/50` vs `US/EU 3/50`)**: `p = 0.242424` (OR = `0.0`)
- **Cross-domain benchmark (`M15+M15b` Biomedical *Nat Commun*)**: CN `4.47%` vs Non-CN `0.18%`.

## Mainland China Verified Hits (`verified_new_hits.csv`)

- None (`0/50`).

## Pure US/EU External Control Quarantine (`international_control_hits.csv`)

- **`M36-016` [L1]** | `10.1038/s41467-025-57010-6` (`PMC11861982`, 2025, `EU;US`) | Two independent bit-identical experimental curve duplications inside M36-016_WB1.xlsx: (1) Sheet 'Fig S8' Col G ('50% Br, 75% MA') vs Col I ('60% Br, 50% MA'), n=486 high-precision floats (14 sig figs, 6 sharp scattering peaks), max|G-I|=0.000e+00; (2) Cross-sheet 'Fig 6b' Col D ('75% MA, 40% Br') vs 'Fig 6c' Col B ('25% MA, 40% Br'), n=107 EQE points, max|diff|=0.000e+00.
- **`M36-069` [L1]** | `10.1038/s41467-025-65459-8` (`PMC12647796`, 2025, `EU`) | Sheet 'Fig. 3c' in M36-069_WB1.xlsx: Col J ('2x10 | helical | Amplitude (dB)') vs Col N ('2x15 | helical | Amplitude (dB)'), n=801 noisy high-entropy RF spectrum points (different microrobot dimensions 2x10 mm vs 2x15 mm), max|J-N|=0.000e+00.
- **`M36-074` [L2]** | `10.1038/s41467-024-52085-z` (`PMC11392934`, 2024, `EU`) | Workbook M36-074_WB8.xlsx, Sheet 'pH 7', biological replicate 4: Col K ('tech. rep. 4') vs Col L ('tech. rep. 5'), n=511 delta-pH data points (plus header index 20), max|K-L|=0.000e+00. Row 4 measurement dates are blank for both K and L (unlike tech rep 1-3). Conservatively graded L2 (technical-replicate copy-paste / spreadsheet hygiene error).

## Technical Notes & Benign Traps Excluded (0.0% FP)

- 1 legacy `.xls` workbook could not be parsed by OOXML zip reader and is noted transparently.
- All formula alerts (`M36-002` `/10` Gauss→mT, `M36-018` DFT energy offsets, `M36-055` `*0.01`, `M36-074` `/1000`), theoretical exponential curves (`M36-003` Arrhenius `e^{0.2k}`), EIS fits (`M36-071`), stoichiometry (`M36-097`), and isotope scaling (`M36-081` `H218O*k`) were audited and excluded.
