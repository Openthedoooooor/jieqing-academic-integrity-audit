# Cluster C213 Forensic Report — 4 Uncovered 985 Universities (LZU, DUT, SCUT, BNU)

- **Compute Node**: R2 (104 CPUs, 503 GiB RAM)
- **Design**: Strictly stratified, zero-pre-subtraction Source Data Excel benchmark (`N=20` distinct last-author PIs per campus; **80 campus-paper slots**, **79 unique PMCs** because `PMC12488885` is co-affiliated with both LZU and DUT; 2023–2026 *Nature* / *Nature Communications* / *Communications Biology* / *Communications Chemistry* / *Nature Microbiology* / *Nature Nanotechnology* / *Nature Neuroscience* OA)
- **Full OOXML Audit**: `112` unique `.xlsx`/`.xlsm` workbooks, `883` non-empty `<f>` formula tags, **`0` RNG/volatile formulas** (`RAND`, `RANDBETWEEN`, `NORMINV`, `OFFSET`, `INDIRECT`)
- **Status Verification (Crossref + PubMed)**: **`0` retractions**, **`2` published Corrections/Errata** (`LZU PMC12549830`, `BNU PMC12800267`)

## Per-Campus Denominators (`100% Clean`)

| Campus | Institution | `N` (Distinct PIs) | Workbooks | `scanned_clean` | `L1` | `L1 %` | `L2` | Retractions | Corrections |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **LZU** | Lanzhou University | 20 | 33 | 20 | 0 | 0.0% | 0 | 0 | 1 |
| **DUT** | Dalian University of Technology | 20 | 25 | 18 | **2** | **10.0%** | 0 | 0 | 0 |
| **SCUT** | South China University of Technology | 20 | 30 | 20 | 0 | 0.0% | 0 | 0 | 0 |
| **BNU** | Beijing Normal University | 20 | 24 | 19 | 0 | 0.0% | 1 | 0 | 1 |
| **Total** | **4 Campus Slots (79 Unique PMCs)** | **80** | **112** | **77** | **2** | **2.5%** | **1** | **0** | **2** |

## Verified New L1 Hits (0.0% FP, Visually Verified at 300 DPI)

### 1. `C213-L1-01` — `[DUT] PMC13396357` (*Nature Communications*, 2026)
- **DOI**: `10.1038/s41467-026-73899-z` | **PMID**: `42236728`
- **Title**: *Orthogonal relay system for efficient CO-to-ethanol electrosynthesis*
- **Authors**: First author `Senlin Chu`, Last author `Yang Hou`
- **Workbook / Sheet**: `41467_2026_73899_MOESM5_ESM.xlsx` :: `Figure S19` (In situ Raman spectra, `1299.32–2206.15 cm⁻¹`, `n = 560` points per potential)
- **OOXML Metadata**: `creator=楚森林`, `lastModifiedBy=森林 楚`, `modified=2026-05-19T17:50:01Z`, `0` formulas in `Figure S19`
- **Forensic Proof ($P < 10^{-300}$)**:
  1. **Exact Scalar Fabrication (`-0.2 V` vs `-0.3 V`)**: `-0.3 V` (col D) = `(5/6) × (-0.2 V col C)` across **560/560 (100.00%)** points (`max |residual| = 3.33 × 10⁻⁶`, pure 5-decimal rounding). Col C (`-0.2 V`) contains **0/560** non-integer values (raw integer detector counts); Col D (`-0.3 V`) contains **370/560** non-integer values (`.66667` / `.33333` decimals from dividing integer counts by `1.2`).
  2. **Bit-Identical Curve Duplication (`-0.8 V` vs `-0.9 V`)**: Col J (`-0.9 V`) == Col I (`-0.8 V`) across **560/560 (100.00%)** integer detector counts (`513` unique values, residual = `0` everywhere).
- **300-DPI Visual Check**: Confirmed in SI PDF p. 20 (`Supplementary Fig. 19`) and `overlay_PMC13396357_S19.png`.

### 2. `C213-L1-02` — `[DUT] PMC13507094` (*Nature Communications*, 2026)
- **DOI**: `10.1038/s41467-026-75849-1` | **PMID**: `42642384`
- **Title**: *A natural solution from caterpillar cuticles for flexible impact-resistant materials*
- **Authors**: First author `Fenghou Yuan`, Last author `Tian Liu`
- **Workbook / Sheets**: `41467_2026_75849_MOESM7_ESM.xlsx` :: `Figure 2i-j` & `Figure 6a` (Normalized FRAP recovery curves, `n = 40` time points × 3 replicates)
- **OOXML Metadata**: `creator=FhYuan`, `lastModifiedBy=III`, `modified=2026-06-08T10:26:36Z`, `0` formulas
- **Forensic Proof ($P < 10^{-100}$)**:
  - Across **39/40** time points (`t = 0` to `~195 s`; only the final `t = 200 s` point diverges), every replicate of **`FCSP-1`** is an exact constant scalar multiple of the corresponding **`MIX`** replicate, reproducing identical micro-fluctuations:
    - **Rep 1**: `FCSP-1 / MIX = 3.800000×`
    - **Rep 2**: `FCSP-1 / MIX = 4.200000×`
    - **Rep 3**: `FCSP-1 / MIX = 4.200000×`
  - The exact same duplicated table appears in both `Figure 2i-j` and `Figure 6a`.
- **300-DPI Visual Check**: Confirmed in main PDF p. 3 (`Fig. 2i`) & p. 9 (`Fig. 6a`) and `overlay_PMC13507094_FRAP.png`.

## Key Benign False Positives Ruled Out (Strict 0.0% FP)
- **LZU `PMC13279947` (ICLAC v14 `222`)**: Ruled out — matches `(222)` XRD crystal plane of `Y2O3:Eu3+`, not cell line `222`.
- **DUT `PMC13022499` (`=AG4+54*10000000`, `0.800/0.667` ratio)**: Ruled out — stacked vertical chromatogram baseline offset (`4.0e9, 3.2e9, 9.0e8, 7.2e8, 5.4e8, 3.6e8`); once baseline-subtracted, the elution peaks are completely distinct.
- **BNU `PMC13778210` (`=B7+65`)**: Ruled out — `Sequence length = encode sequence length + 65` (adapter length).
- **DUT/LZU `PMC12488885` (`Fig.4a` vs `S28b`, `S29` vs `S30`)**: Ruled out — same `Control` and `CE-Rb` reference J-V curves replotted across SI figures.
- **SCUT `PMC12368018` (`Fig.3g` vs `Fig.3i`)**: Ruled out — same ambient control (`25 ℃` / `In air`) stress-strain curve replotted across panels.
- **BNU `PMC12375129` (`L2` note)**: `Supplementary Fig. 11` Panel A vs B contains the same 4 labeled nanomaterials (`L-DOPA NPs`, `DA NPs`, `SeMNPs-1`, `SeMNPs-2`) rescaled by constant factors (`3.5345, 2.88, 2.0, 2.592`) for plotting. Recorded conservatively as `L2` (not `L1`).

## Evidence Files
- `overlay_PMC13396357_S19.png`
- `PMC13396357_S19_p20_300dpi-20.png`
- `overlay_PMC13507094_FRAP.png`
