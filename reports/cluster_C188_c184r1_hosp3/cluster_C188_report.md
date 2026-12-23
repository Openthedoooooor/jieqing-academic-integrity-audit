# Cluster C188 Forensic Audit Report

**Scope:** C184 Ring-1 Escalations (`Fanglin Zhang` / FMMU, `Chun-Lei Jiang` / SMMU, `Amir Arastehfar` — excl. `PMC9981703`, `PMC12065854`, `PMC13133349`) + 3 Unaudited Regional Flagship Teaching Hospitals Ring-3 (`HMU1`, `XJMU1`, `NXMU1`, 2021–2026).
**Compute:** R2 (`104` CPUs, `max_workers=6`, `~/audit_C188_c184r1_hosp3/`).
**Zero-Overlap Shield:** `174` sources (`83,457` PMIDs, `43,040` PMCIDs, `78,997` DOIs) — asserted **`doi_overlap == 0`, `pmid_overlap == 0`, `pmcid_overlap == 0`**.

## Executive Summary

- **Grand Total Audited (Clean Denominators):** **`51` Excel Source Data papers** (`113` valid workbooks) + **`423` XML-only papers** = **`474` unretracted papers**.
- **Confirmed New Hard-Core L1 (Mainland China):** **`1` unretracted *Nature Communications* 2026 paper (`C188-H01`, `PMC13473089`, `10.1038/s41467-026-75125-2`, HMU1, PI: `Zhenwei Pan`)** — Arm 2 Ring-3 Excel L1 rate: **`1/48` = `2.08%` (Wilson 95% CI `[0.37%, 10.90%]`)**.
- **Confirmed New L2 (ICLAC v14 Table-1 Undisclosed Experimental Use):** **`7` unretracted papers** (`1` HMU1, `3` XJMU1, `3` NXMU1).
- **Arm 1 Ring-1 Escalations (Non-Seed, Non-C184):** **`0` new L1 / `0` new L2** across `3` Excel papers (`10` valid workbooks) + `45` XML-only papers (`R1_AmirArastehfar` had `51/59` papers already covered and excluded by C184).
- **International Control Quarantine (`international_control_hits_c188.csv`):** **`0` hits** (header-only).

## Per-Hub Denominators & Rates

| Hub | Arm | esearch | Aff Verified | Skipped Excl | Excel Papers (Distinct PIs) | Valid WBs | L1 | L1 Rate (Wilson 95% CI) | XML-Only | L2 (ICLAC) | Overlap (DOI/PMID/PMC) |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---|
| `R1_FMMU_FanglinZhang` | Arm1_Ring1 | 40 | 40 | 2 | 3 (3) | 10 | **0** | 0.00% [0.00%, 56.15%] | 29 | **0** | 0/0/0 |
| `R1_SMMU_ChunLeiJiang` | Arm1_Ring1 | 23 | 22 | 1 | 0 (0) | 0 | **0** | 0.00% N/A | 14 | **0** | 0/0/0 |
| `R1_AmirArastehfar` | Arm1_Ring1 | 59 | 59 | 51 | 0 (0) | 0 | **0** | 0.00% N/A | 2 | **0** | 0/0/0 |
| `HMU1` | Arm2_Ring3 | 186 | 91 | 4 | 19 (19) | 43 | **1** | 5.26% [0.94%, 24.64%] | 42 | **1** | 0/0/0 |
| `XJMU1` | Arm2_Ring3 | 172 | 95 | 18 | 19 (18) | 51 | **0** | 0.00% [0.00%, 16.82%] | 157 | **3** | 0/0/0 |
| `NXMU1` | Arm2_Ring3 | 198 | 103 | 11 | 10 (10) | 9 | **0** | 0.00% [0.00%, 27.75%] | 179 | **3** | 0/0/0 |

## Verified New Hits (Live Crossref Unretracted)

### L1 — Source Data Excel Fabrication/Manipulation (`1` hit)

- **`C188-H01` (HMU1)** — `PMC13473089` / PMID `42409820` / `10.1038/s41467-026-75125-2` (*Nat Commun*, 2026, **UNRETRACTED_CLEAN**)
  - **Authors:** Yang Zhang ... **Zhenwei Pan** (PI)
  - **File / Cells:** `41467_2026_75125_MOESM4_ESM.xlsx :: [Fig4G] (B2:E7 HW/BW vs G2:J7 HW/TL) & [Fig3H] (D2:G7 HW/TL)`
  - **OOXML Metadata:** `creator='张英姿', lastModifiedBy='Mie', created='2023-05-13T19:15:00Z', modified='2026-06-03T05:56:40Z', total_formulas=0 across all 91 sheets`
  - **Evidence:** 3-way 24/24 exact 5-decimal-place constant-offset translation across two distinct mouse cohorts (Bclaf1-cKO vs AAV9-Bclaf1-KD) and two physically distinct ratios (HW/BW vs HW/TL) in unretracted Nature Communications 2026 (published 2026-07-06): Fig4G HW/TL (G2:J7) == Fig4G HW/BW (B2:E7) - 0.01080 on 24/24 cells (e.g., B2=5.72628 -> G2=5.71548; D4=10.86738 -> I4=10.85658) AND Fig3H HW/TL (Bclaf1-cKO, D2:G7) == Fig4G HW/BW (AAV9-Bclaf1-KD, B2:E7) + 1.11254 on 24/24 cells (e.g., B2=5.72628 -> D2=6.83882; E3=3.57621 -> C3=4.68875; ratio BW/TL impossible). Internal negative control: 89/91 sheets (including FigS7E HW/BW vs HW/TL, where diffs naturally span +0.791 to +1.453) have zero non-index float constant-offset pairs.

### L2 — Undisclosed Experimental Use of ICLAC v14 Table-1 Cell Lines (`7` hits)

| Hit ID | Hub | PMCID | DOI | Journal (Year) | PI | Status | Cell Line / File |
|---|---|---|---|---|---|---|---|
| `C188-H02` | `HMU1` | `PMC12117116` | `10.1038/s41598-025-01609-8` | *Sci Rep* (2025) | Yong Ma | `UNRETRACTED_CLEAN` | PMC12117116.xml :: Methods ('The WRL68 human normal cell line was obtained from the Chinese Academy of Sciences Type Culture Collection') |
| `C188-H03` | `XJMU1` | `PMC12223120` | `10.1038/s41598-025-05649-y` | *Sci Rep* (2025) | Xiaomei Lu | `UNRETRACTED_CLEAN` | PMC12223120.xml :: Methods ('ESCC cell lines, such as Eca-109, EC9706, KYSE-150, KYSE-30 and TE-1, were obtained from Saiao Biomedical Technology') |
| `C188-H04` | `XJMU1` | `PMC11536948` | `10.1186/s40001-024-02110-0` | *Eur J Med Res* (2024) | Wei Ji | `UNRETRACTED_CLEAN` | PMC11536948.xml :: Body/Methods ('we employed the GC cell line SGC-7901 and nude mice') |
| `C188-H05` | `XJMU1` | `PMC11297608` | `10.1186/s12879-024-09662-w` | *BMC Infect Dis* (2024) | Jianhua Wang | `UNRETRACTED_CLEAN` | PMC11297608.xml :: Methods ('Human normal liver cells (LO2 cells) were donated by the Collaborative Central Laboratory of Xinjiang Medical University') |
| `C188-H06` | `NXMU1` | `PMC13439438` | `10.1038/s41598-026-55204-6` | *Sci Rep* (2026) | Zhen Zhang | `UNRETRACTED_CLEAN` | PMC13439438.xml :: Methods ('Human gastric cancer (GC) cell lines AGS, BGC-823, and SGC-7901... obtained from Ningxia Medical University') |
| `C188-H07` | `NXMU1` | `PMC12402061` | `10.1038/s41598-025-17987-y` | *Sci Rep* (2025) | Tao Li | `UNRETRACTED_CLEAN` | PMC12402061.xml :: Results/Methods ('gastric cancer cell lines (AGC, MGC-803, and MKN-45)... RT-PCR and Western blot') |
| `C188-H08` | `NXMU1` | `PMC10762019` | `10.1038/s41598-023-48760-8` | *Sci Rep* (2024) | Xiang-Chun Ding | `UNRETRACTED_CLEAN` | PMC10762019.xml :: Results/Methods ('normal human hepatocytes (LO2 cells)... RT-qPCR experiments') |

## 0.0% FP Gate Dismissals & Auxiliary Notes

- `XJMU1` `PMC11531194` (`10.1186/s12967-024-05810-7`): `.00/.33/.67` decimals reflect benign means of 3 integer proteomics intensities — **DISMISSED**.
- `NXMU1` `PMC11863871` (`10.1186/s12876-025-03710-8`): Column Z contains live formula `=AB2+5*O2` (PNI index) — **DISMISSED**.
- `HMU1` `PMC7904779` (`10.1038/s41419-021-03495-0`): `SMMC-7721` mentioned in review/discussion only (`Methods_use=False`) — **DISMISSED**.
- `R1_FMMU_FanglinZhang` `PMC13839534` (`10.1016/j.jare.2026.03.035`): `frac_tail_null` on `1e-6` scientific-notation p-values/abundances — **DISMISSED**.
- `HMU1` `PMC12210587` (`10.1186/s12915-025-02259-y`): `Fig.4A` `8cell` vs `ICM` shared normalized TAD scores — **DISMISSED (ambiguous bioinformatics)**.
- **Aux XML Note (`NXMU1` `PMC8199817`, `10.1186/s12891-021-04411-5`)**: Table-1 sex typo `48/60 (60%)` / `12/60 (40%)` (exact `80%/20%`). Not L1.
- **Aux XML Note (`NXMU1` `PMC9724311`, `10.1186/s12967-022-03787-9`)**: Omnibus ANOVA `F`-stat reported alongside pairwise post-hoc `p`-value (6 occurrences). Not L1.
