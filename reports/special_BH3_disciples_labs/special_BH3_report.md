# Task Force BH-3: Bo Huang's Disciples (`徒子徒孙`) Independent Labs Forensic Audit

- **Generated**: `2026-12-20T13:45:23Z` on **R2** (`max_workers=6`)
- **Zero-Overlap Shield**: `33,389` PMIDs / `33,542` DOIs / `14,830` PMCIDs (`pmid_overlap=0`, `doi_overlap=0`, `pmcid_overlap=0`)
- **Bo Huang Disambiguated Corpus (2008–2026)**: **218** papers (CAMS IBMS / HUST Tongji Immunology)
- **Curated Core Disciples**: **18** recurring first/second/senior trainees

## Executive Verdict (Zero Guilt-by-Association)

> **VERDICT**: **NO verified lineage transmission of Bo Huang's fabrication signatures to independent disciple labs (`0/3 = 0.0% L1`, `100.0% CLEAN` without Bo Huang).**  
> By contrast, **1 brand-new L1 *Nature Cell Biology* paper** (`PMID 39261719`, 2024, `p = 1.81 × 10^-14`, `<f> = 0`) was verified **`WITH Bo Huang`**, bringing Bo Huang's combined audited open-Excel record (incl. C107/C131) to **7 confirmed L1 *Nature*-family papers** spanning 2019–2026.

## Key Discovery — New Verified L1 (`WITH Bo Huang`, `0% FP`, Unretracted, Zero Errata)

- **PMID `39261719`** | `10.1038/s41556-024-01503-x` | **2024 *Nature Cell Biology***
  - *Title*: *Ammonia-induced lysosomal and mitochondrial damage causes cell death of effector CD8+ T cells.*
  - *Authors*: **First = `Huafeng Zhang` (张华锋, HUST Tongji Pathology)**, **14th = `Jingwei Ma`**, **15th = `Ke Tang`**, **Last/Corr = `Bo Huang` (CAMS IBMS)**
  - *`docProps/core.xml`*: **`creator = 'zhang huafeng'`, `lastModifiedBy = 'zhang huafeng'` across 12/12 workbooks** (same workbook author as `2020 Nat Cell Biol` `PMID 31871320`!)
  - *Signature*: **Bo Huang Signature (A) — Hardcoded `[M-δ, M, M+δ]` Symmetric Midpoints (`raw XML <f> = 0` across all 12/12 workbooks)**
  - **`MOESM2_ESM.xlsx :: Figure 1p` (7/7 consecutive rows, `p_Exp1 = 1.12 × 10^-9`, `p_any_pos = 2.44 × 10^-6`)**:
    - R125 (`Tn`): `[5.05, 4.84, 5.26]` — exact midpoint (`±0.21`)
    - R126 (`day2`): `[9.23, 8.78, 9.68]` — exact midpoint (`±0.45`)
    - R127 (`day4`): `[9.22, 9.11, 9.33]` — exact midpoint (`±0.11`)
    - R128 (`day6`): `[8.80, 8.95, 8.65]` — exact midpoint (`±0.15`)
    - R129 (`day8`): `[8.61, 8.46, 8.77]` — `±0.005` rounded midpoint (`8.615 -> 8.61`)
    - R130 (`day10`): `[6.08, 6.18, 5.99]` — `±0.005` rounded midpoint (`6.085 -> 6.08`)
    - R131 (`day12`): `[3.12, 2.73, 3.51]` — exact midpoint (`±0.39`)
  - **`MOESM2_ESM.xlsx :: Figure 1q` (3/4 consecutive rows, `p_Exp1 = 1.62 × 10^-5`, `p_any_pos = 4.39 × 10^-4`)**:
    - R136 (`0 mM NH4Cl`): `[7.74, 7.31, 8.16]` (`err = 0.005`)
    - R137 (`2 mM NH4Cl`): `[7.79, 7.32, 8.27]` (`err = 0.005`)
    - R138 (`5 mM NH4Cl`): `[6.97, 6.67, 7.28]` (`err = 0.005`)
  - **Combined `Figure 1p + 1q` (`10/11` rows): `p_Exp1 = 1.81 × 10^-14`!**

## Homonyms Strictly Purged (Zero Guilt-by-Association)

- **9 × USTC `Huafeng Zhang` (张华凤, Ping Gao lab)** *Nature*-family Excel papers purged — NOT Bo Huang's disciple `Hua-Feng Zhang` (张华锋, HUST Tongji Pathology).
- **3 × USTC NSRL / SYSUCC `Yuying Liu`** *Nature Commun* Excel papers purged — NOT Bo Huang's disciple `Yuying Liu` (CAMS IBMS Immunology).
- **100 × external `Tianzhen Zhang`** homonyms purged by `CORE_INST_RE`.
- **4 × benign `WITH Bo Huang` alerts rejected** as benign: `38360940` (shared correlation axes Fig 9b/c/d), `41927796` (shared `h2o2` predictor column), `29230018` (control normalized to `1.00`), plus `31871320` (`L3` borderline, file-wide `p = 0.986`) and `33432230` (`L3` isolated `54321` digit strings).

## Lineage-Transmission Statistical Test (Exact Fisher)

| Comparison | `WITH Bo Huang` | `INDEPENDENT (No Bo Huang)` | Two-Sided Fisher `p` | One-Sided Fisher `p` |
|---|---:|---:|---:|---:|
| BH-3 New-Only vs C148 Indep | `1/7 (14.3%)` | `0/3 (0.0%)` | `1.0000` | `0.7000` |
| Combined Career Context (C107/C131+BH-3) vs C148 Indep | `7/19 (36.8%)` | `0/3 (0.0%)` | `0.5227` | `0.2955` |

> **Power Caveat**: Only `n = 3` true-disciple independent open-Excel papers exist across our combined C148 + BH-3 screen (`Ke Tang 1/1`, `Yuying Liu 2/2`). Thus the current data show **0% observed independent transmission**, but remain statistically underpowered to definitively rule out low-rate transmission.

## Per-Disciple Scorecard (All 18 Core Trainees)

| Disciple | Institution | BH 1st/2nd/Sr | BH-3 `WITH BH` Excel | `WITH BH` L1 | Indep Excel (BH-3+C148) | Indep L1 | Indep Clean% | Notes |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Jingwei Ma | HUST Tongji Immunology | 11/3/57 | 7 | 1 | 0 (0+0) | 0 | N/A | Co-author on 39261719 (middle 14/16); 0 indep L1 |
| Huafeng Zhang | HUST Tongji Pathology/Biochem (NOT USTC 张华凤) | 10/3/61 | 2 | 1 | 0 (0+0) | 0 | N/A | 1st author & core.xml creator on 39261719 (L1) & 31871320 (L3); 9 USTC homonyms purged |
| Ke Tang | HUST Tongji Cell Arch/Biochem | 10/2/61 | 1 | 1 | 1 (0+1) | 0 | 100.0% | Co-author on 39261719 (15/16); 1/1 C148 indep Excel = 100% CLEAN |
| Jiadi Lv | CAMS IBMS Immunology | 10/2/45 | 1 | 0 | 0 (0+0) | 0 | N/A | 41927796 (2026 Nat Metab) CLEAN; lmb='LJD' on 33432230 MOESM |
| Yuying Liu | CAMS IBMS Immunology (NOT USTC/SYSUCC) | 10/1/32 | 1 | 0 | 2 (0+2) | 0 | 100.0% | 33432230 CLEAN (L3 kb6 note); 2/2 C148 indep Excel = 100% CLEAN; 3 homonyms purged |
| Yabo Zhou | CAMS IBMS Immunology | 6/1/31 | 1 | 0 | 0 (0+0) | 0 | N/A | 38360940 (2024 Nat Commun) CLEAN (Fig 9 shared axes benign) |
| Zhenfeng Wang | CAMS IBMS Immunology | 6/0/20 | 0 | 0 | 0 (0+0) | 0 | N/A | No open-Excel papers outside excluded shield |
| Jing Liu | HUST Tongji Biochem | 5/0/12 | 0 | 0 | 0 (0+0) | 0 | N/A | Common name; no verified open-Excel indep papers |
| Jie Chen | CAMS IBMS Immunology | 3/0/26 | 1 | 0 | 0 (0+0) | 0 | N/A | 41927796 (2026 Nat Metab, creator='Jane Chen') CLEAN |
| Keke Wei | HUST Tongji Biochem/Immunology | 3/0/12 | 0 | 0 | 0 (0+0) | 0 | N/A | No Nature-DOI Source Data Excel found |
| Zhuoshun Yang | HUST Tongji Biochem | 3/0/12 | 0 | 0 | 0 (0+0) | 0 | N/A | No open-Excel papers |
| Ruihua Ma | HUST Tongji Biochem | 3/0/8 | 1 | 0 | 0 (0+0) | 0 | N/A | 29230018 (2018 NCB) CLEAN (norm ratio=1.00) |
| Xiaoyu Liang | CAMS IBMS Immunology | 2/1/20 | 0 | 0 | 0 (0+0) | 0 | N/A | No open-Excel papers |
| Jincheng Liu | HUST Tongji Biochem | 2/1/8 | 0 | 0 | 0 (0+0) | 0 | N/A | No open-Excel papers |
| Nannan Zhou | CAMS IBMS Immunology | 2/0/22 | 0 | 0 | 0 (0+0) | 0 | N/A | No open-Excel papers |
| Dianheng Wang | CAMS IBMS Immunology | 2/0/19 | 0 | 0 | 0 (0+0) | 0 | N/A | lmb='dh w' on 38360940 (CLEAN) |
| Tianzhen Zhang | CAMS IBMS Immunology | 1/1/13 | 0 | 0 | 0 (0+0) | 0 | N/A | 100 external homonyms purged by CORE_INST_RE |
| Liang Tang | HUST Tongji Immunology | 2/0/7 | 0 | 0 | 0 (0+0) | 0 | N/A | 3 Nature-DOI indep papers had no downloadable Excel MOESM |
