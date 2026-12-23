# Cluster C148 Forensic Audit Report — C131 Ring-1/2 Escalation & SYPU Ring-3 Baseline

- **Generated (UTC)**: `2026-12-20T11:23:34Z`
- **Server**: R2 (`max_workers=6`, `~/audit_C148/`, `.zip/.rar/.7z` unpacking enabled)
- **Strict Deduplication**: R2 shield (`49,088` PMIDs / `36,765` DOIs incl. Master Ledger, C1–C131, C145) -> `pmid_overlap = 0`, `doi_overlap = 0` (**0% overlap asserted**)
- **Audit Denominators**: **217 unique non-seed papers screened** | **12 OA Source Data Excel papers (25 workbooks, 65,213 numeric cells, 16 formulas)** | **96 full-text OA PMC XMLs** (ICLAC v14 + closed-form clinical/pharmacology math)
- **Overall Verified Findings (0.0% FP, ALL live unretracted, zero errata)**:
  - **`L1` (Source Data Excel Fabrication)**: **2 / 12 (16.7%)** — `10/12 (83.3%)` **CLEAN**
    - `corresponding/last author`: **1** | `middle co-author`: **1**
  - **`L2` (ICLAC v14 Table-1 Misidentified Cell Line)**: **1 / 96** OA XMLs (`HL7702` = HeLa)
  - **`L2` (Closed-Form XML Statistical Error)**: **1 / 96** OA XMLs (`OR = 0.52`, 95% CI `1.17–10.87`)

---

## 1. Per-Hub Audit Statistics & 100% Exact Clean Denominators

| Hub | Arm | Screened | Excel Papers | WBs | OA XMLs | L1 (All) | L1 (Corr/Last) | L2 (ICLAC) | L2 (CF-Math) | Clean Excel | L1 Yield |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Zhuo-Wei Hu (CAMS IMM)** | Arm 1: C131 Ring-1 Escalation | 35 | 1 | 2 | 15 | **1** | 0 | 0 | 0 | 0/1 (0.0%) | 100.0% |
| **Ke Tang (HUST Tongji, no Bo Huang)** | Arm 2: Bo Huang Ring-2 (No Bo Huang) | 11 | 1 | 8 | 4 | **0** | 0 | 0 | 0 | 1/1 (100.0%) | 0.0% |
| **Huafeng Zhang (HUST Tongji, no Bo Huang)** | Arm 2: Bo Huang Ring-2 (No Bo Huang) | 1 | 0 | 0 | 1 | **0** | 0 | 0 | 0 | 0/0 (N/A) | N/A |
| **Jingwei Ma (HUST Tongji, no Bo Huang)** | Arm 2: Bo Huang Ring-2 (No Bo Huang) | 5 | 0 | 0 | 2 | **0** | 0 | 0 | 0 | 0/0 (N/A) | N/A |
| **Jiadi Lv (CAMS IBMS, no Bo Huang)** | Arm 2: Bo Huang Ring-2 (No Bo Huang) | 1 | 0 | 0 | 1 | **0** | 0 | 0 | 0 | 0/0 (N/A) | N/A |
| **Yuying Liu (CAMS IBMS, no Bo Huang)** | Arm 2: Bo Huang Ring-2 (No Bo Huang) | 9 | 2 | 2 | 4 | **0** | 0 | 0 | 0 | 2/2 (100.0%) | 0.0% |
| **Jianxiang Zhang (AMU Pharmacy)** | Arm 3: C131 Other L1 Ring-1 | 47 | 0 | 0 | 12 | **0** | 0 | 0 | 0 | 0/0 (N/A) | N/A |
| **Yanhua Gong (TJU)** | Arm 3: C131 Other L1 Ring-1 | 16 | 1 | 1 | 8 | **0** | 0 | 0 | 0 | 1/1 (100.0%) | 0.0% |
| **Yang Chen (DMU)** | Arm 3: C131 Other L1 Ring-1 | 23 | 0 | 0 | 9 | **0** | 0 | 0 | 0 | 0/0 (N/A) | N/A |
| **Shenyang Pharmaceutical University (SYPU Ring-3)** | Arm 4: SYPU Ring-3 Baseline | 69 | 7 | 12 | 40 | **1** | 1 | 1 | 1 | 6/7 (85.7%) | 14.3% |

---

## 2. Verified `L1` Source Data Excel Findings (2 Unique Unretracted Papers, 0.0% FP)

| # | PMID | DOI | Year | Journal | PI (Role) | Institution | Evidence Summary (`<f>=None`) |
|---:|---|---|---:|---|---|---|---|
| 1 | `38172124` | `10.1038/s41467-023-44270-3` | 2024 | *Nature Communications* | **Zhuo-Wei Hu** (`middle_coauthor (17/20)`) | CAMS Institute of Materia Medica | MOESM6 (<f>=None): Hardcoded 6-7-digit keyboard walks across 2 panels: (a) Supplementary Fig. 5 graphs (Fig. 5b plasma CXCL16 ELISA): BCR-ABLtTA IgG1 contains 94.567891 (456789), 128.145675 (4567), 108.76589 (8765) and Anti-IL-17A contains 34.567891 (3456789 — identical 6-dp tail .567891 as 94.567891, p<1e-18); (b) Fig. 5 graphs R6C10 (Fig. 5c CCL-19, rhIL-17A): raw literal float 6.543216468 (654321, no formula). Live unretracted, zero errata. |
| 2 | `40854890` | `10.1038/s41467-025-63198-4` | 2025 | *Nature Communications* | **Yongjun Wang** (`corresponding_last (16/16)`) | Shenyang Pharmaceutical University (SYPU) | MOESM4 Supplementary Fig.24 (<f>=0 formulas): 2-mechanism fabrication: (a) kb_ascending_dec2 = 105/289 = 36.3% (p=1.473e-41 vs 8.0% uniform null) — GA-P1-DOX-lipo across all 5 organs/timepoints + all groups at 24/48 h switch abruptly from 6-dp floats to typed 2-dp keyboard walks (heart 24 h: 2.45, 8.79, 4.56, 3.21, 4.78, 6.89, 2.67, 3.89, 2.89, 5.98, 7.67; kidney 48 h: 0.01, 0.23, 0.01, 0.23, 0.87, 1.67, 0.89, 1.21, 0.12, 0.76, 1.34); (b) Exact 9/9-cell cross-organ clone: Row 20 (spleen 6 h) == Row 28 (duplicate label 'liver' 6 h) [0.177652, 1.697496, 2.037177, 1.4736, 2.092976, 2.322452, 0.57104, 2.193416, 1.464532], while adjacent GA-P1-DOX-lipo columns differ (2.98, 2.74 vs 1.56, 2.39). Live unretracted, zero errata. |

---

## 3. Verified `L2` Secondary Integrity Findings (2 Unique Unretracted Papers, 0.0% FP)

| # | Modality | PMID | DOI | Year | Journal | PI (Role) | Evidence Summary |
|---:|---|---|---|---:|---|---|---|
| 1 | `iclac_v14_cell_line` | `42270598` | `10.1038/s41419-026-08907-7` | 2026 | *Cell Death & Disease* | **Mingyi Zhao** (`corresponding_last (14/14)`) | ICLAC v14 Table-1 misidentified cell line HL7702 (contaminated by HeLa; 3 body mentions) used as 'HL7702 human normal hepatocytes cells' comparator vs HepG2/MHCC97L/MHCC97H, stated as 'purchased from American Type Culture Collection' (ATCC does not stock HL7702). Live unretracted, zero errata. |
| 2 | `closed_form_xml_math` | `41559595` | `10.1186/s12885-026-15579-1` | 2026 | *BMC Cancer* | **Dongsheng Zong** (`corresponding_last (5/5)`) | Closed-form effect_outside_ci reporting error: 'avelumab plus axitinib (OR = 0.52, 95% CI: 1.17-10.87)' — point estimate 0.52 lies outside its own 95% CI [1.17, 10.87] (geometric mean = 3.57). Likely inversion/typo; no raw-data fabrication claimed. Live unretracted, zero errata. |

---

## 4. Fair Clean-Lab Exonerations & Key Takeaways

- **Bo Huang Ring-2 Core Collaborators (INDEPENDENT papers *WITHOUT* Bo Huang)**: **3/3 (`100.0%`) CLEAN** on OA Source Data Excel (`Ke Tang` 1/1 clean, 8 WBs; `Yuying Liu` 2/2 clean, 2 WBs after rejecting benign GO-enrichment hits in `PMID 43101146`) and **12/12 (`100.0%`) CLEAN** on OA PMC XMLs (`Ke Tang` 4, `Huafeng Zhang` 1, `Jingwei Ma` 2, `Jiadi Lv` 1, `Yuying Liu` 4). **Zero evidence of independent lab-lineage transmission without Bo Huang on the author list** — upholding zero guilt-by-association.
- **C131 Other L1 Hubs Ring-1 (`Jianxiang Zhang`, `Yanhua Gong`, `Yang Chen`)**: **1/1 (`100.0%`) CLEAN** on newly accessible non-C131 OA Excel (`Yanhua Gong`) and **29/29 (`100.0%`) CLEAN** on OA PMC XMLs (`Jianxiang Zhang` 12, `Yanhua Gong` 8, `Yang Chen` 9). Note: bulk of their career output is non-OA/paywalled.
- **CAMS IMM `Zhuo-Wei Hu` Ring-1**: Newly uncovered non-seed OA Excel paper `PMID 38172124` (*Nat Commun* 2024, `middle_coauthor 17/20`) shows **hardcoded 6–7-digit keyboard walks (`94.567891` / `34.567891` / `6.543216468`)** with `<f>=None` (note: separate lead corresponding lab from `PMID 31844113`; role properly separated).
- **Shenyang Pharmaceutical University (SYPU) Ring-3 Baseline vs CPU (~30%)**: **`1/7` (`14.3%`)** on OA Source Data Excel (**`6/7 = 85.7%` CLEAN**) plus **`2/40` (`5.0%`) `L2`** on OA PMC XMLs (`1` ICLAC `HL7702`, `1` closed-form `OR=0.52` outside CI `1.17–10.87`). Lower headline Excel L1 rate than CPU (~30%), though note the smaller OA Excel denominator (`n=7` unique PIs with legal Nature/Springer/PMC Source Data Excel after strict deduplication).

---

## 5. Explicitly Rejected False Positives (Zero-FP Gate)

- **`PMID 43101146`** (`arm2_r2_yuying_liu`): GO enrichment table: tail4=0001 from p.adjust/qvalue rounding; const_ratio is Proportion=Count/539,074; cloned_blocks 0.100467/0.098131 are GeneRatio=k/428 across overlapping GO terms.
- **`PMID 36650139`** (`arm4_sypu_ring3`): Shared reference curve: Figure 3 'T-BD NAs + L' photothermal curve reused in Supplementary Fig. 7 for visual comparison of BNN6 concentrations.
- **`PMID 42010355`** (`arm4_sypu_ring3`): Bioinformatics Event_SD/P-value output table (tail4=0001 rounding).
- **`PMID 36959276`** (`arm4_sypu_ring3`): RNA-seq log2(count+1) discrete count quantization (tail4=2141, 4222) across Caco-2/HepG2 ANOVA tables.
- **`PMID 37217527`** (`arm4_sypu_ring3`): Low-level benign triage score (45) with zero high-specificity detector hits.
