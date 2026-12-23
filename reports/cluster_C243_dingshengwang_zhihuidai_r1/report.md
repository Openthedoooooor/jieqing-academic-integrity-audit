# Cluster C243 — High-Title Chemistry/Catalysis Ring-1 Escalation (from C235 `PMC11584716`)

**Execution Server:** R2 (104 CPUs, 503 GiB RAM)  
**Date:** 2026-12-21 | **Verified FP Rate:** `0.0%`  
**Zero-Overlap Shield:** Strictly excluded `PMC11584716` (`10.1038/s41467-024-54513-6`, C235 seed), `PMC11717932` (`10.1038/s41467-025-55867-1`, spelling-only erratum to seed), `PMC13486659` (`10.1038/s41467-026-75519-2`, C177 `R3_THU_Chem` seed for `Dingsheng S. Wang`), and all `181` C177 DOIs (including all `36` `R3_THU_Chem` DOIs).

---

## 1. Per-PI & Per-Authorship-Role Clean Denominators

| Arm | PI / Role | Non-Seed Manifest | Papers w/ Excel WB | Total WBs | **L1** | **L2** | Clean | Clean % | L2 % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arm 1 | **Dingsheng Wang (王定胜, Tsinghua Univ) — ALL** | 18 | **15** | **47** | **0** | **2** | **13** | 86.67% | 13.33% |
| ↳ Role | `sole_or_last_corr_Tsinghua` | 1 | 0 | 0 | 0 | 0 | 0 | N/A | N/A |
| ↳ Role | `co_corr_Tsinghua_pair` (*Nature* 2023, w/ Yadong Li) | 1 | 1 | 3 | 0 | 0 | 1 | 100.00% | 0.00% |
| ↳ Role | `co_corr_external_lead` (co-corr, non-last) | 10 | 9 | 19 | 0 | **2** | 7 | 77.78% | **22.22%** |
| ↳ Role | `middle_coauthor_not_corr` | 6 | 5 | 25 | 0 | 0 | 5 | 100.00% | 0.00% |
| Arm 2 | **Zhihui Dai (戴志晖, NNU/ECUST/NJTech)** | 8 | 0 | 0 | 0 | 0 | 0 | N/A | N/A |
| Arm 2 | **Suli Liu (刘苏莉, NJTech/NNU)** | 2 | 0 | 0 | 0 | 0 | 0 | N/A | N/A |

*Note on Arm 2:* All `8` remaining non-seed 2019–2026 OA PMC papers (`Chemical Science` ×3, `Science Advances` ×1, `National Science Review` ×1, `Chemical Engineering Journal` ×1, `CBMI` ×1, `Nanoscale Advances` ×1) lack downloadable Excel Source Data bundles.

---

## 2. Verified New Hits (`0` L1, `2` L2 — 100% Visually Verified at 300 DPI)

### L2-1: `PMC12698853` (`10.1038/s41467-025-66043-w`, *Nature Communications* 2025, `16:11047`)
- **Authorship Role (Fair Attribution):** `Dingsheng Wang` (Tsinghua) is **`co_corr_external_lead`** (pos `9/10`; co-corresponding authors: `Rongliang Qiu`, `Dingsheng Wang`, `Kai Yan`).
- **Workbook / Sheet:** `Source_Data.xlsx` (`<f>=0`, creator: `Ke Zhu`, modified `2025-09-08`), `Fig. 1`.
- **Forensic Finding:** Four distinct metal single-atom catalysts — **`Mn-N4-C/PMS` (`K4:M304`)**, **`Fe-N4-C/PMS` (`R4:T304`)**, **`Co-N4-C/PMS` (`Y4:AA304`)**, and **`Ni-N4-C/PMS` (`AF4:AH304`)** — have **100.0% bit-for-bit identical** PDOS values across **ALL `301/301` rows × `3` orbitals (`s`, `p`, `d`) × `4` metals = `3,612` cells** (`max|Δ| = 0.0`, `P < 1e-300`):
  - `s`: `uniq=241`, `std=0.021372`, `range=[0, 0.1766]`
  - `p`: `uniq=249`, `std=0.026023`, `range=[0, 0.1415]`
  - `d`: `uniq=261`, `std=0.746813`, `range=[0, 5.4220]`
- **300-DPI Visual Verdict:** Published **Fig. 1c** (p. 3) displays four genuinely **distinct** DFT-computed PDOS spectra (`Mn d = -0.46 eV`, `Fe d = -1.12 eV`, `Co d = -1.50 eV`, `Ni d = -1.78 eV`), while `Source_Data.xlsx` duplicates `Mn-N4-C/PMS` across all four catalysts. Graded conservatively and fairly as **`L2` (confirmed Source Data copy-paste / deposition error)**.
- **Erratum / Retraction Status:** Unretracted, no correction on `nature.com`.
- **Evidence:** [PMC12698853_Fig1_pub.jpg](evidence/PMC12698853_Fig1_pub.jpg), [PMC12698853_Fig1_PDOS_overlay.jpg](evidence/PMC12698853_Fig1_PDOS_overlay.jpg)

### L2-2: `PMC11937296` (`10.1038/s41467-025-58273-9`, *Nature Communications* 2025, `16:2885`)
- **Authorship Role (Fair Attribution):** `Dingsheng Wang` (Tsinghua) is **`co_corr_external_lead`** (pos `10/11`; co-corresponding authors: `Ge Meng`, `Ke Chu`, `Dingsheng Wang`, `Xijun Liu`).
- **Workbook / Sheet:** `41467_2025_58273_MOESM5_ESM.xlsx` (`<f>=0`, creator: `16082`, lastModifiedBy: `。(王之贵)`, modified `2025-02-18`), `Fig.2b` (and `Fig.S29d` `Before the`).
- **Forensic Finding:** Two distinct catalyst systems — **`CoSA-VS/MoS2` (`B3:I304`)** and **`MoS2` (`K3:T304`)** — are **100.0% bit-for-bit identical across `302/302` consecutive rows** (`max|Δ| = 0.0`, `P < 1e-300`):
  - `Raw` (`B` vs `K`): `uniq=301`, `std=5,726.8607`
  - `Col C (2H)` vs `Col L (Curve fitting)`: `uniq=302`, `std=5,504.9660`
  - `Col D (1T)` vs `Col M (Backgnd.)`: `uniq=302`, `std=1,017.8981`
  - `Col E (1T)` vs `Col N (Mo6+)`: `uniq=302`, `std=2,019.8833`
- **300-DPI Visual Verdict:** Published **Fig. 2b** (p. 3) displays genuinely **distinct** Mo 3d XPS spectra for `CoSA-VS/MoS2` vs pristine `MoS2`. Graded conservatively and fairly as **`L2` (confirmed Source Data copy-paste / deposition error)**.
- **Erratum / Retraction Status:** Unretracted, no correction on `nature.com`.
- **Evidence:** [PMC11937296_Fig2_pub.jpg](evidence/PMC11937296_Fig2_pub.jpg), [PMC11937296_Fig2b_XPS_overlay.jpg](evidence/PMC11937296_Fig2b_XPS_overlay.jpg)

---

## 3. Benign False-Positive Traps Filtered (`0.0%` FP Discipline)
1. **`PMC11685441` (`Fig.5e`):** `EXACT_SCALAR_SCALE` (`slope=0.373115`) is benign Faraday-law stoichiometric unit conversion between `FE(H2O2)/%` and `k H2O2/mol gcat⁻¹ h⁻¹`.
2. **`PMC12255669` (`Fig 4h` vs `SI fig 39`):** `EXACT_SCALAR_SCALE` (`slope=0.0196`) is benign mass-loading conversion between current density (`mA cm⁻²`) and mass activity (`A mg⁻¹`).
3. **`10.1038/s41586-023-05886-z` (*Nature* 2023, `Figure3c`):** `D` and `G` are identical `-0.5` to `+5.3` V voltage X-axes.
4. **Shared XANES/EXAFS foils, reference curves, and monotonic energy/2θ/wavenumber axes** across remaining workbooks.
