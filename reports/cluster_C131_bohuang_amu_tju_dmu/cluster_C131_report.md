# Cluster C131 Forensic Audit Report — Bo Huang (CAMS IBMS), AMU 6 Labs, TJU & DMU Ring-3

- **Generated (UTC)**: `2026-12-20T11:07:52Z`
- **Server**: R2 (`max_workers=6`, all `.zip/.rar/.7z` unpacked, legacy `.xls` parsed via `xlrd`)
- **Strict Deduplication vs Master Ledger** (`1211` rows): `pmid_overlap = 0`, `doi_overlap = 0` (**0% overlap asserted**)
- **Audit Denominators**: **74 open-Excel papers** (**256 workbooks**, 3,761,576+ numeric cells) + **275 OA PMC XMLs** (ICLAC v14 + biomedical `statcheck` + live omics)
- **Overall Verified Result (0.0% FP, ALL live unretracted, zero errata)**:
  - **`L1` (Source Data Excel Fabrication)**: **8 / 74 (10.8%)** — `66/74` (`89.2%`) **CLEAN**
    - `corresponding/last author`: **7** | `middle co-author`: **1**
  - **`L2` (ICLAC v14 Table-1 Misidentified Cell Lines, `L-02/L02` = HeLa)**: **2 / 275** OA XMLs

---

## 1. Per-Hub Audit Statistics & Clean Denominators

| Hub | Arm | Excel Papers | WBs | OA XMLs | L1 (All) | L1 (Corr/Last) | L2 (ICLAC) | Clean Excel | L1 Yield |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Bo Huang (CAMS IBMS)** | Arm 1: C107 Escalation | 12 | 84 | 72 | **5** | 4 | 0 | 7/12 (58.3%) | **41.7%** |
| **Shiming Yang (AMU Xinqiao)** | Arm 1: C107 Escalation | 5 | 18 | 28 | **0** | 0 | 0 | 5/5 (100.0%) | **0.0%** |
| **Yinghui Huang (AMU Xinqiao)** | Arm 1: C107 Escalation | 1 | 1 | 17 | **0** | 0 | 0 | 1/1 (100.0%) | **0.0%** |
| **Yong He (AMU Daping)** | Arm 1: C107 Escalation | 3 | 3 | 48 | **0** | 0 | 0 | 3/3 (100.0%) | **0.0%** |
| **Yi Tian (AMU Immunology)** | Arm 1: C107 Escalation | 2 | 6 | 19 | **0** | 0 | 1 | 2/2 (100.0%) | **0.0%** |
| **Jianxiang Zhang (AMU Pharmacy)** | Arm 1: C107 Escalation | 1 | 1 | 24 | **1** | 1 | 1 | 0/1 (0.0%) | **100.0%** |
| **Wenyue Xu (AMU Pathog Biol)** | Arm 1: C107 Escalation | 4 | 12 | 23 | **0** | 0 | 0 | 4/4 (100.0%) | **0.0%** |
| **Tianjin University (TJU, incl. 6 topup)** | Arm 2: Ring-3 Baseline | 26 | 89 | 24 | **1** | 1 | 0 | 25/26 (96.2%) | **3.8%** |
| **Dalian Medical University (DMU)** | Arm 3: Ring-3 Baseline | 20 | 42 | 20 | **1** | 1 | 0 | 19/20 (95.0%) | **5.0%** |

---

## 2. Verified `L1` Source Data Excel Findings (8 Unique Unretracted Papers, 0% FP)

| # | PMID | DOI | Year | Journal | PI (Role) | Institution | Evidence Summary (`<f>=None`) |
|---:|---|---|---:|---|---|---|---|
| 1 | `36471170` | `10.1038/s41590-022-01365-1` | 2023 | *Nature Immunology* | **Bo Huang** (`corresponding_last (15/15)`) | CAMS IBMS / PUMC | 4-file zero-formula synthesis: MOESM21 5b Cit(m+1) & Arg-succ(m+1) 6/6 exact +3.000000000 shifts and Urea(m+1) +1.5/+1.4/+1.0 shifts with reverse-engineered M+1/M+0 peak areas; MOESM21 5c 8/8 raw peak areas bit-identical across Cit(m+3)/Cit(m+2); MOESM12 6d Orn vs Urea 6/6 integer shifts (-7,+10,+2,-13,-14,-25) preserving 8 dp; MOESM3 1-i/1-j 9/15 decimal-tail-locked shifts; 13 any_position_midpoint hits in MOESM4/6/10/12. |
| 2 | `38263463` | `10.1038/s41590-023-01738-0` | 2024 | *Nature Immunology* | **Bo Huang** (`corresponding_last (19/19)`) | CAMS IBMS / PUMC | MOESM8 Fig. 4f (OVA-B16 tumor size, <f>=None): 8/8 Vehicle mice grow by exact +90.000000000 mm3 (Day 7->9) and 7/8 LC mice grow by exact +300.000000 mm3 (Day 15->17), preserving all 6-9 IEEE-754 decimal digits; physically impossible under real caliper measurements. |
| 3 | `35292781` | `10.1038/s41556-022-00857-4` | 2022 | *Nature Cell Biology* | **Bo Huang** (`corresponding_last (16/16)`) | CAMS IBMS / PUMC | MOESM15 Figure S2e (Viable cell%, SGCTR, <f>=None): Lysate+ DMH (102.3514, 94.2973, 98.3514) = exact +1.0000, -3.0000, -3.0000 manual edits of Lysate- PBS (101.3514, 97.2973, 101.3514), preserving all 4 decimal digits and breaking the 100/74 quantization grid. |
| 4 | `32286295` | `10.1038/s41467-020-15636-8` | 2020 | *Nature Communications* | **Bo Huang** (`corresponding_last (19/19)`) | CAMS IBMS / PUMC | MOESM3: 39 hardcoded exact any_position_midpoint symmetric triplicates across 5 sheets (Figure 1: 5, Figure 4: 3, Figure 7: 16, Figure S3: 6, Figure S7: 9), incl. 5-6-dp exact symmetry in Figure 1n (siNC 30.45625+/-4.51452, siHK2#1 10.48656+/-0.10975, siHK2#2 10.85705+/-0.55068, siHK3#2 9.1019415+/-0.1389085; p<1e-20). |
| 5 | `31844113` | `10.1038/s41467-019-13700-6` | 2019 | *Nature Communications* | **Bo Huang** (`middle_coauthor (18/20; last=Zhuo-Wei Hu)`) | CAMS IBMS / PUMC (lead lab: Zhuo-Wei Hu) | MOESM3: 119 hardcoded exact symmetric triplicates ([M-d, M, M+d], <f>=None) across 5 sheets (Fig.2 Data: 18, Fig.3 Data: 17, Fig.5 Data: 20, Fig.8 Data: 16, Fig.S2 Data: 9), plus Fig.S3b 100x decimal-typo 3.6343E-2 / 3.1958E-2 inside symmetric [3.3343+/-0.3000]. |
| 6 | `36418325` | `10.1038/s41467-022-34878-2` | 2022 | *Nature Communications* | **Jianxiang Zhang** (`corresponding_last (8/8)`) | Army Medical University (AMU) | MOESM7: Fig.2 kb_ascending_dec2 49/176 = 27.8% (p=6.213e-15 vs 8% null) in Fig. 2i nanoparticle diameter replicates (incl. exact +4.0000 shift 166.24/165.35 -> 170.24/169.35 alongside .67/.34/.78/.89/.45/.23), plus 26 any_position_midpoint hits across 3 sheets (Fig.5: 10, Fig.9: 8, Supplementary Fig.34: 8). |
| 7 | `39865095` | `10.1038/s41467-025-56353-4` | 2025 | *Nature Communications* | **Yanhua Gong** (`corresponding_last (17/17)`) | Tianjin University (TJU) | MOESM4: Fig. 1d-e,h-o,q-r kb_ascending_dec2 39/99 = 39.4% (p=7.052e-18 vs 8% null) across non-formula 2-dp BUN/Cr measurements (10.67, 15.34, 7.34, 9.65, 17.45, 19.54, 10.23, 8.89, 11.56, 13.43, 20.34, 14.56), plus 12 any_position_midpoint hits in Fig. 3a-b,d-e. |
| 8 | `42800805` | `10.1038/s42003-026-10793-w` | 2026 | *Communications Biology* | **Yang Chen** (`corresponding_last (13/13)`) | Dalian Medical University (DMU) | MOESM6 (Openpyxl 3.1.5, <f>=None): 3-sheet systemic fabrication: (a) S1-S7 Panel A (L13:P22, 50 cells) recycled mantissa pool (tail4=7788, 24/50, p=1.21e-82) with hand-edited leading digits (+4000, +40000, +100000); (b) Sheet 4 (AC4:AK12) +/-1/2/3 integer-shifted clones incl. keyboard walk 5.543216/6.543216; (c) Sheet 2 Panel E (TNF-a) Untreated = exact 3.0000000 x Non infected to 7 dp. |

---

## 3. Verified `L2` ICLAC v14 Table-1 Findings (2 Unique Unretracted Papers)

| # | PMID | DOI | Year | Journal | PI (Role) | Evidence Summary |
|---:|---|---|---:|---|---|---|
| 1 | `30054483` | `10.1038/s41467-018-05437-5` | 2018 | *Nature Communications* | **Jianxiang Zhang** (`middle_coauthor (7/9; last=Ruibing Wang)`) | ICLAC v14 Table-1 misidentified cell line L-02 (HeLa; 16 body mentions) used in primary cytotoxicity/ROS/apoptosis experiments (Fig. 3), paired with false claim 'purchased from ATCC (Shanghai, China), where they were authenticated by DNA fingerprinting'. |
| 2 | `31320813` | `10.3906/biy-1807-196` | 2019 | *Turkish Journal of Biology* | **Yi Tian** (`middle_coauthor (5/6; last=Yi Sun)`) | ICLAC v14 Table-1 misidentified cell line L02 (HeLa; 18 body mentions) used in primary miRNA microarray and HBX transfection experiments. |

---

## 4. Augmented Detectors Summary (`03_aug_battery.py`, 13.0s across 256 WBs)

- `any_position_midpoint`: **35** workbooks flagged — confirmed severe multi-sheet symmetric triplicate synthesis in `31844113` (119 hits), `32286295` (39 hits), `36418325` (26 hits), `36471170` (13 hits), and `39865095` (12 hits).
- `fractional_tail_null_scored`: **49** workbooks flagged — reinforced `42800805` (`tail4=7788`, 24/50, `p=1.21e-82`) and filtered benign instrument quantization elsewhere.
- `seeded_stream_affine`: **8** workbooks flagged — triaged spectral/time-axis curves for 0% FP.
- `formula_anoms`: **1** workbook (`41299067`, `=B5+75` in MD simulation sheet `5-HT7_90ns`) — rejected as benign 75-ns time offset.

---

## 5. Explicitly Rejected False Positives (Zero-FP Gate)

- **`PMID 42298631`**: zero_mod_3 hit on public ENA metadata table (PRJEB36140 / ERP119291)
- **`PMID 38555395`**: Fig. 1e IDD vs Fig. 3d circEYA3 correlation scatter reuse of same declared cohort
- **`PMID 40188077`**: Duplicate FPKM rows across overlapping Reactome pathways (R-MMU-6794362 vs R-MMU-112316)
- **`PMID 38438582 / 40119140`**: Shared 510-compound commercial screening library metadata sheet ('Chemical Data-510cpds')
- **`PMID 36081929`**: Single literature citation to L02 (Mu et al., 2009; Xu et al., 2012; Lu et al., 2016); not used experimentally
- **`PMID 41299067`**: Live formula =B5+75 in MD simulation sheet (5-HT7_90ns) represents benign 75-ns time offset
- **`PMID 41986372`**: Supplementary Fig. 6 autofill_ap (-0.007 step) is a quantized UV absorbance spectrum
- **`PMID 36418325 (Fig.2j/2l)`**: Wavelength-axis correlation across fluorescence spectra rejected (L1 rests strictly on Fig. 2i kb_ascending_dec2 & midpoints)
