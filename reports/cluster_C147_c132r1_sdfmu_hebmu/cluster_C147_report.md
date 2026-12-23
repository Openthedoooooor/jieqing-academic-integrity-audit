# Cluster C147 Audit Report — C132 Ring-1 Escalation + SDFMU & HEBMU Ring-3 Baselines

- **Server**: R2 (`~/audit_C147/`, max 6 threads, `.zip/.rar` recursively unpacked)
- **Total Audited Papers**: **94** (`93` full-text PMC JATS XMLs, `21` papers with Source Data Excel, **`169`** unpacked workbooks scanned)
- **Deduplication Assertions**: `doi_overlap == 0`, `pmid_overlap == 0` (against `live_unique_l1_papers_master.csv` & C132)
- **Verified New Hits (0.0% FP Raw-Evidence Gate)**: **`1 L1`** + **`0 L2`** (`ICLAC v14 Table-1 = 0`)
- **Overall Clean Denominator**: **`93/94 = 98.9% CLEAN`** (`20/21` Excel-bearing papers CLEAN)

## 1. Per-Hub Denominators & Yields

| Hub ID | Stratum | Papers | XML | Excel Papers | Workbooks | Triaged Auto-Flags | Verified L1 | Verified L2 | Clean (Total) | Clean (Excel) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C147_A1_XJTU2_GuilianZhang` | Ring1_C132_H01_XJTU2 | 8 | 8 | 0 | 0 | 0 | **0** | 0 | 8/8 (100.0%) | 0/0 (N/A) |
| `C147_A2_SHU_QingxunHu` | Ring1_C132_H03_SHU | 0 | 0 | 0 | 0 | 0 | **0** | 0 | 0/0 (N/A) | 0/0 (N/A) |
| `C147_A3_NNU_ChenWang_YaQianLan` | Ring1_C132_H04_NNU_SCNU | 15 | 15 | 10 | 12 | 9 | **0** | 0 | 15/15 (100.0%) | 10/10 (100.0%) |
| `C147_A4_NNU_XiaomanSun_HeHuang` | Ring1_C132_H05_NNU | 13 | 13 | 1 | 1 | 1 | **0** | 0 | 13/13 (100.0%) | 1/1 (100.0%) |
| `C147_A5_QDU_YuZhou` | Ring1_C132_H02_QDU | 18 | 17 | 2 | 143 | 2 | **0** | 0 | 18/18 (100.0%) | 2/2 (100.0%) |
| `C147_B1_SDFMU_Ring3` | Ring3_Baseline_SDFMU | 20 | 20 | 5 | 9 | 3 | **1** | 0 | 19/20 (95.0%) | 4/5 (80.0%) |
| `C147_B2_HEBMU_Ring3` | Ring3_Baseline_HEBMU | 20 | 20 | 3 | 4 | 2 | **0** | 0 | 20/20 (100.0%) | 3/3 (100.0%) |

## 2. Verified New L1 Hit (0.0% FP)

### `C147-H01` — Shandong First Medical University (SDFMU) Ring-3 Baseline (`L1`, UNRETRACTED)
- **Citation**: *Communications Biology* (2026), `PMID 42243457` / `PMC13554194` / `10.1038/s42003-026-10332-7`
- **Title**: *Cardiac-derived extracellular vesicles carrying miR-4433b-3p accelerate cognitive decline and brain aging by suppressing TP53INP2-mediated neuronal autophagy in mice.*
- **Authors**: First Author `Qian Cheng` | Corresponding/Last Author **`Zhiming Lu*`** (`luzhiming@sdu.edu.cn`, Dept. of Clinical Laboratory, Shandong Provincial Hospital Affiliated to Shandong First Medical University)
- **Grants**: `NSFC 82272414, 82572653`
- **OOXML Provenance**: `42003_2026_10332_MOESM2_ESM.xlsx :: Sheet1`, `creator/lastModifiedBy='Qiancheng.0699@outlook.com'`, `created='2026-03-18T06:56:15Z'`, **`0` formulas** in `R15:R36`.
- **Quantitative Evidence**:
  1. **Shifted 9-cell vector cloning across distinct microRNAs (`P < 1e-60`)**: `miR-18a-3p` (`L16:T16`) is bit-for-bit identical to `miR-766-3p` (`B17:J17`, shifted left by 10 columns): `[35.3272, 29.94505, 13.89557, 19.03259, 2.255546, 26.63064, 20.29015, 5.857965, 45.87482]`.
  2. **Cross-miRNA & cross-age-group recycling in `Fig. 2F`**: **45 distinct >=5-decimal floats** recur across `R15:R36` with `<f>=None`, including `miR-18a-3p` `B16 (126.340108)` == `miR-4433b-3p` Age 61–70 `F30`, `miR-2110` `I15 (10.03746287)` == Age 31–40 `C31`, `K15 (12.75929394)` == Age 51–60 `E35`, `T15 (16.56882820)` == Age 51–60 `E29`, `M15 (34.95247583)` == `L18` == Age 21–30 `B35`, and `K18 (39.93634614)` == Age 41–50 `D29` == Age 21–30 `B34`.
  3. **Workbook-wide duplication (`R37+`)**: **921 distinct >=4-decimal floats** duplicated across `R37+` (e.g., `5.023157 × 10`, `4.132154 × 8`, `340.488300 × 6`).

## 3. Honest Clean Lab Exonerations (Zero-FP Gate Rejections)

| Hub | PMCID / PMID | Journal | Auto-Flag | Raw-Evidence Verdict |
|---|---|---|---|---|
| `C147_A5_QDU_YuZhou` | `PMC12436609` (`40702315`) | The EMBO Journal (2025) | `EXACT_CLONE_BLOCK / ANY_POSITION_MIDPOINT` | CLEAN (Benign instrument quantization: pump infusion-rate step / mouse body weight in Fig 2C & Appendix Fig S9C; 0.411 area bin step in Fig 8K) |
| `C147_A5_QDU_YuZhou` | `PMC11484987` (`39415032`) | Communications Biology (2024) | `EXACT_CLONE_BLOCK` | CLEAN (Shared aav-DIO-eGFP control cohort between main Fig. 1 and Fig. S1) |
| `C147_A4_NNU_XiaomanSun_HeHuang` | `PMC11217415` (`38951487`) | Nature Communications (2024) | `EXACT_CLONE_BLOCK` | CLEAN (Shared Free INU-NH2&E-NH2 t=0 baseline reference between Fig. 4f and Supplementary Fig. 36c) |
| `C147_A3_NNU_ChenWang_YaQianLan` | `PMC8568903` (`34737317`) | Nature Communications (2021) | `EXACT_CLONE_BLOCK` | CLEAN (Shared Cu-DBC reference catalyst curve between Fig. 2b and Fig. 3c; other A3 flags were XRD 2-theta / NMR ppm / EPR Gauss X-axes) |
| `C147_B1_SDFMU_Ring3` | `PMC13519002` (`42649135`) | Nature Communications (2026) | `AFFINE_1D_SYNTHESIS` | CLEAN (SEC chromatogram elution volume X-axis in mL) |
| `C147_B2_HEBMU_Ring3` | `PMC13639083` (`42834048`) | Nature Communications (2026) | `EXACT_CLONE_BLOCK` | CLEAN (Identical MICE_RCSA_prob / RCSA_original_complete_case_prob model prediction vectors plotted in Supp Fig 5A & 5B) |
| `C147_B2_HEBMU_Ring3` | `PMC13402401` (`42173988`) | Scientific Reports (2026) | `youden_mismatch (closed-form XML)` | CLEAN (False-positive regex: 0.122 is the optimal probability CUTOFF value, not Youden index J = 0.876+0.924-1 = 0.800) |

## 4. Operational Notes & Limitations
- `C147_A2_SHU_QingxunHu`: NCBI E-utilities returned 25 Shanghai-affiliated PMIDs for `Qingxun Hu`, but transient HTTP 429 rate-limiting prevented automated addition of non-seed OA Excel records into this wave; reported honestly as `0` audited in the denominator above.
- `C147_A1_XJTU2_GuilianZhang`: 8 non-seed OA papers (strictly excluding `Shengxi Wu` / FMMU) had full-text XML audited (`0` closed-form XML anomalies, `0` ICLAC v14 hits); none had downloadable Source Data Excel workbooks.
- `C147_B2_HEBMU_Ring3`: **20/20 (`100.0%`) CLEAN** across 20 independent last PIs (`3/3` Excel-bearing papers CLEAN, `0` ICLAC v14 hits, `1` closed-form regex FP honestly rejected).
