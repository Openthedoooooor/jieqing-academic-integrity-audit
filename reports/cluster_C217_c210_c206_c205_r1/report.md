# Cluster C217 Report — Ring-1 Escalations (C210 / C206 / C205) & PKU 3rd Hospital Sister Control

- **Date**: `2026-12-21` | **Compute Node**: `R2` | **FP Gate**: `0.0%`
- **Strictly Excluded Seeds**: `10.1038/s41587-026-03054-y` (C210), `PMC12916806` (C206), `PMC13168700` (C205)

## 1. Critical Correction Audit on Seed `10.1038/s41587-026-03054-y` (*Nature Biotechnology* 2026, Xiaolong Liang, PKU 3rd Hospital)

- **Author Correction**: `10.1038/s41587-026-03247-5` (`PMID: 42410032`), published **`2026-07-06`** (`PubMed ErratumIn`, `Crossref updated-by: null`).
- **Correction Wording**: Claimed *"errors in the Figs. 4o, 5b–d, h Source Data, due to data entry errors"* and *"errors in the Fig. 1a, b Source Data, where decimal-place formatting was inconsistent"*, plus `Fig. 4n` and `Fig. 6d`. Stated: *"The Source Data and Fig. 6d have been revised in the HTML and PDF versions of the article."*
- **Live Post-Correction Verification Verdict: `HALF_PATCHED_UNPATCHED_CORRECTION` (STILL COMPLETELY UNPATCHED)**:
  - Re-downloaded the live `41587_2026_3054_MOESM3_ESM.xlsx` (`HTTP Last-Modified: Mon, 06 Jul 2026 10:19:39 GMT`, `79,627 bytes`, `<f>=0`) **AND** `41587_2026_3054_MOESM4_ESM.xlsx` (`HTTP Last-Modified: Thu, 12 Mar 2026 12:36:10 GMT`, `33,040 bytes`, `<f>=0`) directly from `static-content.springer.com`.
  - **Claimed-revised sheets STILL broken**:
    - `Figure 5h`: `195/343 (56.9%)` ascending (`p = 1.82e-119`), `243/343 (70.8%)` adjacent (`p = 1.11e-60`)
    - `Figure 5b-d`: `110/387 (28.4%)` ascending (`p = 2.46e-32`), `187/387 (48.3%)` adjacent (`p = 2.12e-17`)
    - `Figure 4o`: `47/119 (39.5%)` ascending (`p = 2.79e-21`), `76/119 (63.9%)` adjacent (`p = 4.41e-16`)
    - `Figure 6d`: `11/60 (18.3%)` ascending (`p = 7.49e-3`), `27/60 (45.0%)` adjacent (`p = 3.63e-3`)
  - **Omitted sheets NOT even mentioned in the Author Correction**:
    - `Figure 4b-c`: `63/164 (38.4%)` ascending (`p = 3.52e-27`), `95/164 (57.9%)` adjacent (`p = 1.11e-15`)
    - `Figure 3h`: `58/164 (35.4%)` ascending (`p = 5.02e-23`), `97/164 (59.1%)` adjacent (`p = 8.32e-17`)
    - `Figure 6c`: `13/63 (20.6%)` ascending (`p = 1.27e-3`), `35/63 (55.6%)` adjacent (`p = 4.04e-6`)
    - `Figure 3i` (`p_asc = 5.90e-5`) & `Figure 3j` (`p_asc = 1.06e-4`, `p_adj = 1.03e-5`)
  - **NEW finding in untouched `MOESM4_ESM.xlsx` (Extended Data Source Data)**:
    - **`Ex Figure 8`**: `38/180 (21.1%)` ascending (`p_asc = 3.10e-08`; e.g., `110.23, 79.34, 89.56, 101.23, 123.45, 187.34`).

## 2. Clean Denominators & Conversion Rates (`per_hub_stats.csv`)

| Hub / Arm | Candidate PMIDs | Non-Seed OA Excels (`scanned_clean`) | `L1` (New) | `L2` (New) | L1 % (95% Wilson CI) |
|---|---:|---:|---:|---:|---:|
| **`Xiaolong Liang` (PKU 3rd Hospital)** | 123 | 2 | 0 | 0 | 0.00% (0.00–65.76%) |
| **`Xiaojun Han` (HIT Chem & Chem Eng)** | 153 | 4 | 0 | 0 | 0.00% (0.00–48.99%) |
| **`Tingyi Sun` (CCMU BMS)** | 226 | 0 | 0 | 0 | N/A |
| **Ring-1 Pooled (non-seed Excels)** | 502 | **6** | **0** | **0** | **0.00% (0.00–39.03%)** |
| **Arm 2: PKU 3rd Hospital Control** (excl. Liang) | 145 | **20** (20 distinct PIs) | **0** | **0** | **0.00% (0.00–16.11%)** |

## 3. Zero-False-Positive Rejections (0.0% FP Gate)

- **Ring-1**:
  - `10.1038/s41467-023-37225-1` & `10.1038/s41467-023-41782-w` (`Xiaolong Liang`, `pos_2`): `<f>=1050/1760` live formulas, `p_l2=0.53/0.41`, `l3` driven by `...333` repeating decimals.
  - `10.1038/s41467-019-14141-x` (`Xiaojun Han`): `l2=0/39`, `l3` driven by `8/8` `...333` repeating decimals.
  - `10.1038/s41467-022-29571-3` (`Xiaojun Han`): `Figure 6` continuous tension force transducer curve; `Figure 4` monotonic kinetic fluorescence growth curves.
  - `10.1038/s41467-023-43398-6` (`Xiaojun Han`): shared `Time (s)` / `Wavenumber` x-axes (`ratio=1.000000`); smooth monotonic pH meter decay (`7.20, 7.19, 7.18...`).
  - `10.1038/s41467-024-49412-9` (`Xiaojun Han`): `Supplementary Fig. 3` quantized to exact integer multiples of `0.159202 μM` (`ΔOD=0.001` spectrophotometer step).
- **Arm 2 (PKU 3rd Hospital Sister Control)**:
  - `10.1038/s41467-026-79749-2` (`Mengdi Han`): tactile glove sensor discrete on/off square-wave steps & resolution quantization (`0.45/0.44 mT`), shared torque x-axis.
  - `10.1038/s41467-025-65692-1` (`Dongyang Liu`): `Odoribacter` stacked panel reuse + LEfSe Kruskal-Wallis exact tied `p=0.049534613`.
  - `10.1038/s41467-026-73728-3` (`Weishi Li`): `TRAF6`/`ICAM1` multi-pathway listing + proteomics missing-value floor imputation (`10.12929, 10, 10.0386...`).
  - `10.1038/s41467-026-68441-0` (`Heng Pan`): standard Western blot `CON` group normalized to mean `1.000000`.
  - `10.1038/s41467-026-75668-4` (`Zijian Li`): `k/36 * 100` exact percentages (`38.89, 66.67, 52.78, 77.78, 41.67`).
  - `10.1038/s41467-024-48092-9` (`Liping Yang`): `<f>=15,244` live formulas, unit conversion ratio.
  - `10.1038/s41421-022-00502-2` (`Jing Hang`): repeated float constant `58.5523009300232` & `rep333=84`.

## 4. Scientific Takeaway

- **Peking University Third Hospital clean sister baseline is `0/20 (0.00%, 95% CI 0.00–16.11%)`**, matching **`PUMCH (0/20 = 0.00%)`** and demonstrating **no hospital-wide clustering**.
- The **`10.1038/s41587-026-03054-y` (*Nat Biotechnol* 2026)** Author Correction (`10.1038/s41587-026-03247-5`, `2026-07-06`) is a **textbook half-patched/unpatched correction**: live post-correction Excel workbooks on `nature.com` still carry catastrophic keyboard-walk decimal synthesis across all 6 originally flagged main figures **plus `Ex Figure 8`**.
