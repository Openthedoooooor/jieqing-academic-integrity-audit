# Cluster C201 Forensic Audit Report

**Scope:** C198 Ring-1 Escalations (`SJTU Hongliang Zhong*` & `SYSU Fei Peng*`, excl. `PMC12589619` & `PMC13062084`) + CAS Physical/Materials/Catalysis Flagship Triad Ring-3 (`CAS_IMR`, `CAS_SIC`, `CAS_DICP`, 2023–2026)  
**Server:** R2 (`~/audit_C201_cas_phys3_c198r1/`, `max_workers=6`)  
**Date (UTC):** `2026-12-20`

---

## 1. Executive Summary & Clean Denominators

- **Zero-Overlap Exclusion Shield:** Built from **`129`** R2 master & prior cluster manifests (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `C198`, and all `C*/M*` manifests), plus explicit C198 seeds **`PMC12589619`** (`10.1038/s41467-025-64755-7`) and **`PMC13062084`** (`10.1038/s41467-026-70003-3`).
  - Excluded IDs: **`143,491`** DOIs | **`251,545`** PMIDs | **`92,233`** PMCIDs
  - Verified Overlap: **`doi_overlap = 0`** | **`pmid_overlap = 0`** | **`pmcid_overlap = 0`**
- **Total Unique Clean Papers Audited:** **`58`** (`37` Arm 1 non-seed OA + `21` Arm 2 CAS flagship triad Open-Excel)
- **Total Open-Excel Papers:** **`22`** (`1` Arm 1 via direct `nature.com` ESM recovery + `21` Arm 2)
- **Total Excel Workbooks Audited:** **`54`** (`.xlsx`/`.xlsm`, incl. unpacked `.zip` archives)
- **Raw 12-Detector Excel Alerts:** **`10,382`**
- **High-Precision Raw OOXML Rescan Hits (`04_clean_rescan_c201.py`):** **`592`** across `11/58` papers
- **Closed-Form XML Hits:** **`0`**
- **ICLAC v14 Table-1 Hits:** **`1`** raw (`CAS_DICP PMC10587105`, XRD Miller index `(222)/(200)`) / **`0`** verified
- **Verified New L1 / L2 Findings:** **`0` L1 / `0` L2 (0.0% FP)**
  - **Arm 1 Rate:** `0/37` non-seed OA (`0/1` Open-Excel)
  - **Arm 2 Rate:** `0/21` Open-Excel (`0.00%`)
- **Source Data Paste Omission Conservative Exclusions (400-DPI PDF Visual Gate):** **`3`** unretracted *Nature Communications* papers in `CAS_DICP` (`PMC10014850`, `PMC11711459`, `PMC9899253`) — all exhibit bit-identical duplicate columns in their Source Data `.xlsx` workbooks (`<f>=0`), **but** high-DPI inspection of the published figures proves genuinely distinct plotted curves/values in every case. Under our strict 0.0% FP gate, all 3 are conservatively excluded from L1.

### Per-Hub Breakdown (`per_hub_stats.csv`)

| Hub ID | Arm | XML/OA Papers | Excel Papers | Distinct Last PIs | Workbooks | Raw Excel Alerts | Rescan Hits | CF | ICLAC (raw/ver) | SD Omission Excl | L1 | L2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_SJTU_HongliangZhong` | Arm1_Ring1 | 9 | 0 | 3 | 0 | 0 | 0 | 0 | 0/0 | 0 | 0 | 0 |
| `R1_SYSU_FeiPeng` | Arm1_Ring1 | 28 | 1 | 5 | 1 | 0 | 0 | 0 | 0/0 | 0 | 0 | 0 |
| `CAS_IMR` | Arm2_Ring3 | 8 | 8 | 7 | 11 | 6,786 | 539 | 0 | 0/0 | 0 | 0 | 0 |
| `CAS_SIC` | Arm2_Ring3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 | 0 | 0 | 0 |
| `CAS_DICP` | Arm2_Ring3 | 13 | 13 | 13 | 42 | 3,596 | 53 | 0 | 1/0 | 3 | 0 | 0 |
| **Total** | — | **58** | **22** | **28** | **54** | **10,382** | **592** | **0** | **1/0** | **3** | **0** | **0** |

> **Note on Arm 1 Coverage:**
> - `R1_SJTU_HongliangZhong`: Deep PubMed sweep (`2019–2026`, `14` PMIDs) excluded C198 seed `PMC12589619` (`10.1038/s41467-025-64755-7`) and already-audited `PMC13223195` (`10.1038/s41467-026-71721-4`); remaining `9` clean papers (`PMC7642440` *Nat Commun* 2020, `PMC7770720` *Nano-Micro Lett* 2020, plus 7 ACS/Wiley/RSC papers) had `0` open Excel Source Data files.
> - `R1_SYSU_FeiPeng`: Deep PubMed sweep (`2019–2026`, `33` PMIDs, strictly filtered to SYSU School of Materials Science & Engineering / Chemistry / nanomotors, homonyms purged) excluded C198 seed `PMC13062084` (`10.1038/s41467-026-70003-3`), `PMID39028802`, and `PMC10520684`. Recovered **`PMC11890746`** (*Nat Commun* 2025, `10.1038/s41467-025-56100-9`, `41467_2025_56100_MOESM6_ESM.xlsx`, **`40` sheets, `30 MB`, `<f>=0`**) directly from `nature.com` — **clean (`0` raw Excel alerts, `0` rescan hits)**.
>
> **Note on Arm 2 Coverage:**
> - `CAS_IMR` (`中科院金属研究所`): `8` clean Open-Excel papers (`11` workbooks; `7` distinct primary-last PIs — `PMC13017535` & `PMC13789899` both share `Hui-Ming Cheng*`). Remaining `11` EuropePMC *Nature Portfolio* candidates had PDF/MP4-only ESM.
> - `CAS_SIC` (`中科院上海硅酸盐研究所`): EuropePMC returned `90` *Nature Portfolio* OA papers (`2023–2026`): `25` were already audited in prior clusters (e.g., `PMC13752274` was cleanly caught & skipped by the zero-overlap shield), and all `15` remaining distinct last-PI candidates had PDF-only ESM.
> - `CAS_DICP` (`中科院大连化学物理研究所`): `13` clean distinct primary-last-PI Open-Excel papers (`42` workbooks, incl. `26` unpacked sheets/workbooks for `Dehui Deng* PMC11711459`). Remaining `12` EuropePMC distinct last-PI candidates had PDF/non-Excel ESM.

---

## 2. Verified New L1 Findings (`verified_new_hits.csv`)

**None (`0` verified L1 / `0` verified L2).** All high-precision OOXML raw alerts and the single raw ICLAC alert were cleared via mathematical audit and **300–400 DPI visual PDF verification**.

---

## 3. Source Data Paste Omission Conservative Exclusions (400-DPI Visual Gate)

All three papers below are **live Crossref unretracted** (`updated-by = 0`, `update-to = 0`) *Nature Communications* articles from `CAS_DICP`. Each contains an exact, bit-identical duplicate column pair/triplet (`<f>=0`, `max|diff| = 0.0`) inside its published Source Data `.xlsx` workbook — **but** visual inspection of the published figures proves genuinely distinct plotted curves or values. Under our strict **0.0% FP** standard, they are documented as **data-deposition / copy-paste discrepancies** and **excluded from L1**.

### 3.1 `CAS_DICP PMC11711459` — `Dehui Deng*`, *Nature Communications* **16**, 487 (2025)
- **DOI:** [`10.1038/s41467-024-54061-z`](https://doi.org/10.1038/s41467-024-54061-z) | **Crossref:** Unretracted (`updated-by = 0`)
- **Workbook / Sheet:** `SourceData_Fig. 4.xlsx` / **`Fig.4h`** (`formulas = 0`, `creator = 'liyanan'`, `lastModifiedBy = '心绿·希望'`, `modified = '2024-10-22T10:26:19Z'`)
- **Source Data Discrepancy:** `In-situ Mo K-edge XANES` — Col `C` (`Light off`) == Col `D` (`Light on`): **`396/396` (100.00%)** bit-identical (`393` unique values, `max|diff| = 0.0`).
- **400-DPI Visual Gate Result (`DICP_PMC11711459_Fig4h_zoom.jpg`):** Published **Fig. 4h** clearly shows **distinct** orange (`Light on`) and dark-gray (`Light off`) curves (different white-line peak heights at ~20,030 eV and clear edge shift in the `20,010–20,015 eV` inset). **Excluded from L1** as Source Data paste omission.

![PMC11711459 Fig 4h Excel clone plot](evidence/DICP_PMC11711459_Fig4h_clone_plot.jpg)
![PMC11711459 Fig 4h 400-DPI zoomed published figure](evidence/DICP_PMC11711459_Fig4h_zoom.jpg)

### 3.2 `CAS_DICP PMC10014850` — `Fuxiang Zhang*`, *Nature Communications* **14**, 1426 (2023)
- **DOI:** [`10.1038/s41467-023-37066-y`](https://doi.org/10.1038/s41467-023-37066-y) | **Crossref:** Unretracted (`updated-by = 0`)
- **Workbook / Sheet:** `41467_2023_37066_MOESM2_ESM.xlsx` / **`Figure 2d`** (`formulas = 0`, `creator = 'wenjun fan'`, `modified = '2023-02-22T07:48:33Z'`)
- **Source Data Discrepancy:** Col `H` (`Co HSACs | disk`) == Col `P` (`Co HASCs-F | disk`) == Col `T` (`Co HASCs-CH3 | disk`): **`893/893` (100.00%)** bit-identical (`816` unique values, `max|diff| = 0.0`).
- **350-DPI Visual Gate Result (`DICP_PMC10014850_Fig2d_zoom.jpg`):** Published **Fig. 2d** clearly shows **three distinct** RRDE disk-current curves (`Co HSACs` blue, `Co HSACs-F` pink, `Co HSACs-CH3` yellow). **Excluded from L1** as Source Data paste omission.

![PMC10014850 Fig 2d Excel clone plot](evidence/DICP_PMC10014850_Fig2d_clone_plot.jpg)
![PMC10014850 Fig 2d 350-DPI zoomed published figure](evidence/DICP_PMC10014850_Fig2d_zoom.jpg)

### 3.3 `CAS_DICP PMC9899253` — `Qiang Fu*`, *Nature Communications* **14**, 358 (2023)
- **DOI:** [`10.1038/s41467-023-36044-8`](https://doi.org/10.1038/s41467-023-36044-8) | **Crossref:** Unretracted (`updated-by = 0`)
- **Workbook / Sheet:** `41467_2023_36044_MOESM6_ESM.xlsx` / **`Supplementary Fig. 4a `** (`formulas = 0`, `creator = 'YJ Liu'`, `modified = '2023-01-04T03:35:55Z'`)
- **Source Data Discrepancy:** Raw `O 1s` XPS — Col `F` (`10 L H2`) == Col `P` (`95 L H2`): **`241/241` (100.00%)** bit-identical (`59` unique values, `max|diff| = 0.0`), while Col `B` (`as prepared`) is distinct.
- **Visual Gate Result (`DICP_PMC9899253_SFig4_p4.jpg`):** Published **Supplementary Fig. 4a** plots *derived* `OH`/`OD` hydroxyl contents (not raw XPS spectra), showing visibly distinct values at `10 L` vs. `95 L` exposure. **Excluded from L1** as Source Data paste omission.

![PMC9899253 SFig 4a Excel clone plot](evidence/DICP_PMC9899253_SFig4a_clone_plot.jpg)
![PMC9899253 SFig 4 published SI page 4](evidence/DICP_PMC9899253_SFig4_p4.jpg)

---

## 4. Other Cleared Benign Physical/Mathematical Alerts

- **`CAS_DICP PMC10587105` (`Weishen Yang*`, *Nat Commun* 2023):**
  - Raw **ICLAC v14** hit `'222'` is a **false positive** caused by XRD crystallographic plane notation `(222)/(200)`.
  - `11` cross-sheet `EXACT_CURVE_CLONE` hits (`2,251` unique points) are intentional XRD reference pattern reuse across `SFig. 9/12/13/17` and `Fig. 3e`.
- **`CAS_IMR PMC13149807` (`Wencai Ren*`, *Nat Commun* 2026):** `3` `EXACT_SCALAR_SCALE` hits (`ratios 2.0, 3.0, 1.5`) on `VGS(V)` gate-voltage sweep x-axis grids; `528` clones all have `uniq <= 25`.
- **`CAS_DICP PMC10313818` (`Yukui Zhang*`, *Nat Commun* 2023):** `4` `EXACT_SCALAR_SCALE` hits (`ratio = ±0.30103 = log10(2)`) are the exact mathematical identity `log10(x)/log2(x)`; `11` clones are MaxQuant proteomics column identities (`Peptides == Razor + unique peptides`).
- **`CAS_IMR PMC13789899` (`Hui-Ming Cheng*`, *Nat Commun* 2026):** `3` `EXACT_SCALAR_SCALE` hits (`ratio = -1.0`) are DFT spin-up vs. spin-down PDOS mirrored about `y=0`; `1` cross-sheet clone (`SFig 6!D == Fig 4!AR`) is a reference spectrum.
- **`CAS_IMR PMC11161621` (`Hongyang Liu*`, *Nat Commun* 2024):** `3` cross-panel EXAFS fitting/reference curves (`ND@G`, `Pt1/ND@G`, `Ptn/ND@G`).
- **`CAS_DICP PMC10050315` (`Guangyan Qing*`, *Nat Commun* 2023):** `16` cross-panel nanopore single-molecule reference dataset comparisons (`Ib/I0`, `Dwell time (ms)` across `Fig 1g/2a/2d/2l/4d` and `SFig 5/7/35/36`).
- **`CAS_IMR PMC13402627` (`Gang Liu*`, *Nat Commun* 2026):** `1` XPS peak-deconvolution/linear-baseline column match (`Figure1!BD == BF`, `91` rows adjacent to constant-slope baseline `BE`).
