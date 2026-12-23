# Cluster C241 Audit Report (`C233` & `C230` Ring-1 Escalations + `Fei Peng` Identity Resolution)

- **Compute**: R2 (`<REMOTE_SRV>`, 104 CPUs, 503 GiB RAM)
- **Date**: 2026-12-21
- **Seeds strictly excluded**: `PMID 40038255` (`Fei Peng`, DMU), `41748578` (`Fei Peng`, SYSU C198), `42800805` (`Yang Chen`, DMU), `41462021` (`Jiajun Fu`, NJUST), `42463659` (`Defeng Xing`, HIT).

## 1. Cross-Campus Identity Resolution: `Fei Peng` (DMU) vs `Fei Peng` (SYSU)

**Verdict: Two completely distinct homonyms.**

| Attribute | `Fei Peng` (DMU, C233 seed) | `Fei Peng` (SYSU, C198 seed) |
|---|---|---|
| Seed Paper | `PMID 40038255` (*STTT* 2025, `10.1038/s41392-025-02159-1`) | `PMID 41748578` (*Nat Commun* 2026, `10.1038/s41467-026-70003-3`) |
| Email | `pengfei@dmu.edu.cn` | `pengf26@mail.sysu.edu.cn` |
| ORCID | `0000-0003-0772-0273` | `0000-0001-8817-3472` |
| OpenAlex ID | `A5056379313` | `A5034827616` |
| Department | Institute of Cancer Stem Cell, Dalian Medical University | School of Materials Science and Engineering, Sun Yat-sen University |
| Field | Cancer stem cell biology / oncology / microbiology | Photochemical nanomotors / biomaterials / chemistry |
| Key Co-corresponding | Quentin Liu (`liuq9@mail.sysu.edu.cn`) | Yingfeng Tu (SMU), Yecheng Zhou (SYSU) |

**Explanation of raw query overlap**: 13 DMU `Fei Peng` PMIDs (including seed `40038255`) appeared in raw EuropePMC `AFF:"Sun Yat-sen University"` queries solely because co-corresponding author **Quentin Liu** holds dual **SYSU Cancer Center + DMU** affiliations.

## 2. Per-PI Clean Denominators (2019–2026 Non-Seed OA)

| PI / Hub | ORCID | Non-Seed OA Discovered | `10.1038/` Non-Seed | Scanned Papers (`.xlsx`) | Scanned Workbooks | **L1 (new)** | **L2 (new)** | Benign Traps Ruled Out | Retracted |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Fei Peng` (DMU)** | `0000-0003-0772-0273` | 18 | 8 | 3 | 14 | **0** | **0** | 3 | 0 |
| `Fei Peng` (SYSU, homonym control) | `0000-0001-8817-3472` | 61 | 6 | 4 | 4 | **0** | **0** | 3 | 0 |
| **`Yang Chen` (DMU)** | `0000-0001-9023-1010` | 11 | 1 | 0 | 0 | **0** | **0** | 0 | 0 |
| **`Jiajun Fu` (NJUST)** | `0000-0002-8542-9556` | 5 | 2 | 1 | 1 | **0** | **1** | 0 | 0 |
| **`Defeng Xing` (HIT)** | `0000-0002-4777-0390` | 55 | 2 | 1 | 1 | **0** | **0** | 1 | 0 |
| **Total** | — | **150** | **19** | **9** | **20** *(+2 dup)* | **0** | **1** | **7** | **0** |

> Note: `Yang Chen` (DMU) had no non-seed 2019–2026 OA Nature/Springer Source Data Excel workbooks (`10.1038/s41429-021-00413-6` only had PDF supplements). `Jiajun Fu` (NJUST) `10.1038/s41467-025-64611-8` (`PMID 41162417`) was recovered from `MOESM8_ESM.zip` (`Source Data.xlsx`, 50 sheets).

## 3. Verified Non-Seed Finding (`L1 = 0`, `L2 = 1`)

### `L2` — `Jiajun Fu` (NJUST), `PMID 41162417` (`10.1038/s41467-025-64611-8`, *Nature Communications* 2025)
- **Title**: *Multiscale interlinked structures limit fatigue crack propagation in a MXene-polyurethane composite*
- **Role**: Last / corresponding author (`fujiajun668@gmail.com`); co-corresponding `JianHua Xu` (`jianhuaxu@njust.edu.cn`); Excel `lastModifiedBy='LT'` (first author Tong Liu).
- **Retraction/Erratum**: Unretracted (`Crossref updated-by = []`).
- **Source Data**: `41467_2025_64611_MOESM8_ESM.zip/Source Data.xlsx` (50 sheets, `<f>=0`), sheet **`Supplementary Figure 21a`**.
- **Exact Numeric Match**:
  - `200th` cycle (`Cols D:E`, `n=129`) vs `1000th` cycle (`Cols M:N`, `n=129`): **129/129 bit-identical IEEE-754 floats** on both `Strain/%` (`max|dx| = 0.0`) and `Stress/MPa` (`max|dy| = 0.0`, 128 unique values, `r = 1.00000000`, peak stress `0.14308 MPa`).
  - Adjacent cycles (`1st`, `500th`, `800th`) are completely distinct (`max stress = 0.27992, 0.07460, 0.05144 MPa`).
- **Visual Verification at 300 DPI (CRITICAL 0.0% FP SAVE)**:
  - Published PDF (`MOESM1_ESM.pdf`, page 12, **Supplementary Figure 21a**) clearly plots a **distinct `1000th` cycle curve** lower than `800th` (~0.045 MPa, consistent with steady-state stress softening).
  - Therefore, this is **NOT** L1 published-figure fabrication; it is strictly classified as **`L2` (`L2_SOURCE_DATA_COPY_PASTE_ERROR`)** — accidental copy-paste of `200th` into `1000th` during Source Data Excel assembly.
- **Evidence**:
  - Forensic plot: [c241_njust_41162417_sfig21a.jpg](file:///d:/coding/论文审查/reports/cluster_C241_c233_c230_r1/evidence/c241_njust_41162417_sfig21a.jpg)
  - Published PDF p. 12: [c241_njust_41162417_sfig21a_pdf.jpg](file:///d:/coding/论文审查/reports/cluster_C241_c233_c230_r1/evidence/c241_njust_41162417_sfig21a_pdf.jpg)

## 4. Benign FP Traps Ruled Out (7/7)
1. **`PMID 35361747` (`Fei Peng` DMU, *STTT* 2022)**: genomic exon coordinates (`riExonStart_0base == upstreamES`) and TCGA raw expression tables (`.0000` zeros).
2. **`PMID 42624838` (`Fei Peng` DMU, *STTT* 2026)**: GSEA pathway enrichment tables (`S10`, `S13`).
3. **`PMID 37463926` (`Fei Peng` DMU, *STTT* 2023)**: GEO transcription factor z-score matrix (`Table S1b`).
4. **`PMID 37567901` (`Fei Peng` SYSU, *Nat Commun* 2023)**: `Supp Fig 16b` tails `.1111/.2777/.3888/.1666/.6111` are exact `k/18` fractions (temperature averages).
5. **`PMID 41545375` (`Fei Peng` SYSU, *Nat Commun* 2026)**: `Fig 4a` integer `PID == PID` column clones; `Fig 2c/2f` instrument curves.
6. **`PMID 40057522` (`Fei Peng` SYSU, *Nat Commun* 2025)**: UV-vis absorbance spectra (`Fig 2e`).
7. **`PMID 39885140` (`Defeng Xing` HIT, *Nat Commun* 2025)**: 140 `EXACT_CLONE` pairs in `Figure 2` & `supplementary Figure S3` are shared CsCl buoyant density x-axis fractions (`1.69137..1.76268`) reused across SIP panels while `Copies_`/`Abundance_` y-values differ.
