# Wave M38: Blinded Global Chemistry / Materials / Engineering *Nature Communications* Expansion #2 (2024–2026)

- **Design**: Zero pre-subtraction, strict SHA-256 blinding (`M38-001`–`M38-100`), seed `20261238`, **0 overlap with M36** (`100` DOIs/PMCIDs strictly excluded and asserted).
- **Blind Lock SHA-256**: `f9ac82280c2d319d75d3eff3474a7e57541032cdacf34cdd77bedcc7782d8607` (written and visually verified **BEFORE** reading `manifest_region_key.json`).
- **Strict External Quarantine**: US/EU hits go exclusively to `international_control_hits.csv`; Mainland China hits go exclusively to `verified_new_hits.csv`.

## Exact Denominators & Mechanistic Split (`per_hub_stats.csv`)

| Cohort | Region | Papers | Workbooks | Clean | L1 | L2 | `EXACT_1X_CLONE` | `SYNTHETIC_SCALAR_AFFINE_FORMULA` | L1 % (95% Wilson CI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| M38 | Mainland China (M38) | 50 | 226 | 48 | 2 | 0 | 2 | 0 | 4.00% (1.10%–13.46%) |
| M38 | Pure US/EU 0 CN co-authors (M38) | 50 | 103 | 49 | 1 | 0 | 1 | 0 | 2.00% (0.35%–10.50%) |
| M36+M38 | Mainland China (Pooled M36+M38) | 100 | 420 | 98 | 2 | 0 | 2 | 0 | 2.00% (0.55%–7.00%) |
| M36+M38 | Pure US/EU 0 CN co-authors (Pooled M36+M38) | 100 | 292 | 96 | 3 | 1 | 3 | 0 | 3.00% (1.03%–8.45%) |

## Two-Sided Fisher Exact Tests

| Comparison | Test Slice | CN | Pure US/EU | OR | p-value |
|---|---|---:|---:|---:|---:|
| **M38 alone** | L1 Overall | 2/50 | 1/50 | 2.041667 | 1.0 |
| **M38 alone** | `EXACT_1X_CLONE` | 2/50 | 1/50 | 2.041667 | 1.0 |
| **M38 alone** | `SYNTHETIC_SCALAR_AFFINE_FORMULA` | 0/50 | 0/50 | None | 1.0 |
| **Pooled M36+M38** | L1 Overall | 2/100 | 3/100 | 0.659864 | 1.0 |
| **Pooled M36+M38** | L1 + L2 | 2/100 | 4/100 | 0.489796 | 0.682717 |
| **Pooled M36+M38** | `EXACT_1X_CLONE` | 2/100 | 3/100 | 0.659864 | 1.0 |
| **Pooled M36+M38** | `SYNTHETIC_SCALAR_AFFINE_FORMULA` | 0/100 | 0/100 | None | 1.0 |

## Mainland China Verified Hits (`verified_new_hits.csv`)

- **`M38-019` [L1 / EXACT_1X_CLONE]** | `10.1038/s41467-025-63665-y` (`PMC12480133`, 2025) | 1https://ror.org/00xp9wg62grid.410579.e0000 0000 9116 9901School of Safety Science and Engineering, Nanjing University of Science and Technology, Nanjing, PR China | 6https://ror.o | Workbook M38-019_WB2.xlsx, Sheet 'Supplementary Fig. 20a' (TGA weight-loss curves): Col B ('cCNFs') vs Col F ('(nPBFDO/cCNFs)ILs-1'), n=18,997 paired data points (18,996/18,996 post-row-2 exact equality; 18,997/18,997 post-row-1), max|diff|=0.000e+00, linear fit a=1.00000000, b=-1.123e-14. Control check: derivative DTG curves in 'Supplementary Fig. 20b' differ completely (exact_eq=24/18,996, nrmse=0.876).
- **`M38-029` [L1 / EXACT_1X_CLONE]** | `10.1038/s41467-025-65853-2` (`PMC12669667`, 2025) | 1https://ror.org/00a2xv884grid.13402.340000 0004 1759 700XBiosensor National Special Laboratory, Key Laboratory of Biomedical Engineering of Ministry of Education, College of Biome | Workbook M38-029_WB1.xlsx contains THREE independent bit-identical experimental curve duplications across TWO supplementary figures: (1) Sheet 'Fig. S25': Col C ('without resorcinol') vs Col D ('with resorcinol'), n=118/118 exact equality, max|diff|=0.000e+00 (panel b right beside it differs: 4.56e-4 vs 3.35e-4); (2) Sheet 'Fig. S33' (Raman): Col C ('SSCNTF') vs Col G ('nanoMIP'), n=992/992 exact equality, max|diff|=0.000e+00; (3) Sheet 'Fig. S33' (Raman): Col D ('SSCNTF after L-Dopa detection') vs Col H ('nanoMIP after L-Dopa detection'), n=992/992 exact equality, max|diff|=0.000e+00.

## Pure US/EU External Control Quarantine (`international_control_hits.csv`)

- **`M38-042` [L1 / EXACT_1X_CLONE]** | `10.1038/s41467-025-57177-y` (`PMC11950223`, 2025, `US`) | 1https://ror.org/05bnh6r87grid.5386.80000 0004 1936 877XDepartment of Chemistry and Chemical Biology, Cornell University, Ithaca, NY 14853 USA | 3https://ror.org/05bnh6r87grid.5386 | Workbook M38-042_WB1.xlsx, Sheet 'Fig. 3b' (in-situ operando XANES spectra): Col E ('0.4V') vs Col H ('0.6 V'), n=466/466 exact equality (465/465 rows>2), max|diff|=0.000e+00, linear fit a=1.00000000, b=-7.860e-18. Even the measured photon-energy X-axis jitter Col D == Col G is bit-identical, whereas 0.2 V (Col A), 0.8 V (Col J), and OCP (Col M) all exhibit distinct X-axis jitter. Control check: 0.2 V vs 0.4 V differs clearly (exact_eq=2/465, nrmse=0.02753).

## Benign Traps Excluded (0.0% FP)

- `M38-005` (`eta %` vs `Pmpp mW/cm2`): exact AM1.5G 1-sun physics (`100 mW/cm²`).
- `M38-024` (`Top layer` vs `Core layer` `Modules (kPa)`): shared histogram bin X-axis (`0, 10, 20, ...`).
- `M38-039` (`Fitting result` vs `Peak1`): single-peak fit identity.
- `M38-045` (`2θ`), `M38-053` (`XPS binding energy`), `M38-083` (`EIS frequency` / `CV potential E`): shared X-axes.
- `M38-062` (`Curr. Dens.` vs `PCE %`, `k=1.01`): fixed-MPP bias voltage `V_mpp = 1.01 V` solar cell physics.
- `M38-075` (`Rej = 1 - TAN/TAN0`), `M38-076` (`Normalized1`), `M38-082` (both labeled `P3N3` reference replot).
- `M38-021`, `M38-029 Fig. 3a`, `M38-088`: row-1 numeric header domination (`nrmse=0.3355–0.3539` after stripping header row) or monotonic strain ramp.