# Cluster C179 Forensic Audit Report: BH-5 Ring-1 (`Yi Zhang` / `Bin Zhang`) + 3 Regional Flagship Hospitals Ring-3 (`SDPH` / `TMUCIH` / `HB2H`)

- **Generated**: `2026-12-20T14:43:49Z` | **Server**: R2 (`max_workers=6`)
- **Zero-Overlap Exclusion Shield**: `62,754` DOIs / `67,471` PMIDs / `26,860` PMCIDs (`pmid_overlap = 0`, `doi_overlap = 0`, `pmcid_overlap = 0` asserted programmatically; BH-5 seed `PMID 42156983 / 10.1038/s43018-026-01174-7` **strictly excluded**)
- **Total Clean Volume Audited**: **183 papers** (**177 full PMC XMLs** + **54 open-Excel papers / 149 workbooks**)
- **`docProps/core.xml` `'Hui Tang'` Lineage Matches Outside Seed**: **0**

## Executive Verdict (0.0% FP Gate, Strict Quarantine)

1. **Arm 1 — BH-5 Ring-1 Escalation (`R1_ZZU1_YiZhang` & `R1_NWU_BinZhang`, 2018–2026, non-seed)**:
   - **`R1_ZZU1_YiZhang`** (`4` new open-Excel papers / `11` WBs + `88` PMC XMLs; `5` Bo Huang co-authored papers excluded): **0 new L1 Excel fabrications**, **0 `'Hui Tang'` `core.xml` matches**, and **1 new `L2` ICLAC v14 Table-1 hit** (`PMID 31993368`, *Front Oncol* 2019, `BEL-7402`, co-author `3/14` under ZZU1 Hepatobiliary/Orthopaedic affiliation — fair attribution noted!).
   - **`R1_NWU_BinZhang`** (`6` new open-Excel papers / `42` WBs + `50` PMC XMLs): **0 China-affiliated hits**, **0 `'Hui Tang'` `core.xml` matches**, and **1 QUARANTINED INTERNATIONAL-CONTROL L1-equivalent duplication** (`PMID 40229283`, *Nature Communications* 2025, `10.1038/s41467-025-58524-9`, **`MOESM8 :: Sup Fig.8i`** — **9/9 identical `Surface CD73+ cells (%)` values between `MDA-MB-231` and `MDA-MB-468`**, `<f>=0`, `creator='CHI Junlong'`, `lastModifiedBy='Chi, Junlong (NIH/NIAMS) [F]'`). **STRICTLY QUARANTINED** in `international_control_hits_c179.csv` (23/24 US authors; 1/24 author #21 in Taichung, Taiwan; zero mainland China affiliation).
2. **Arm 2 — 3 Unaudited Regional Flagship Hospitals Ring-3 (`SDPH` / `TMUCIH` / `HB2H`, 2022–2026)**:
   - Audited **44 distinct-PI open-Excel papers** (`92` workbooks: `SDPH=11`, `TMUCIH=20`, `HB2H=13`; note `SDPH`/`HB2H` exhausted all eligible distinct-PI open-Excel hits in PubMed+EuropePMC queries after strict shield exclusion): **0/44 L1 = 100.0% CLEAN**!
   - **`TMUCIH`** (Tianjin Medical University Cancer Institute & Hospital): **0/20 distinct-PI open-Excel L1 (100.0% CLEAN)** — oncology specialty hospital cleanliness holds outside PKU/CHCAMS!

## Per-Hub Exact Clean Denominators (`per_hub_stats.csv`)

| Hub | Arm | Fetched | BH Excl | Shield Excl | Homonyms | Audited | XMLs | Excel Papers | Target | WBs | Distinct PIs | L1 (CN) | L2 (CN) | INTL Control (Quar.) | Clean % (CN) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_ZZU1_YiZhang` | Arm1_BH5_R1 | 249 | 5 | 50 | 22 | 88 | 88 | **4** | 25 | 11 | 1 | **0** | **1** | **0** | 100.0% |
| `R1_NWU_BinZhang` | Arm1_BH5_R1_Control | 97 | 0 | 9 | 11 | 51 | 50 | **6** | 15 | 42 | 1 | **0** | **0** | **1** | 100.0% |
| `SDPH` | Arm2_Ring3_Hosp | 445 | 0 | 78 | 121 | 11 | 9 | **11** | 20 | 24 | 11 | **0** | **0** | **0** | 100.0% |
| `TMUCIH` | Arm2_Ring3_Hosp | 436 | 0 | 93 | 135 | 20 | 20 | **20** | 20 | 46 | 20 | **0** | **0** | **0** | 100.0% |
| `HB2H` | Arm2_Ring3_Hosp | 330 | 0 | 24 | 67 | 13 | 10 | **13** | 20 | 26 | 13 | **0** | **0** | **0** | 100.0% |

## Quarantined International Control Hit (`international_control_hits_c179.csv` — NOT in `verified_new_hits.csv`)

### `L1_INTL_CONTROL_QUARANTINED` — `PMID 40229283` | `10.1038/s41467-025-58524-9` | *Nature Communications* (2025)
- **Title**: *MGAT1-Guided complex N-Glycans on CD73 regulate immune evasion in triple-negative breast cancer.*
- **Live Status**: **UNRETRACTED, zero errata** (Crossref verified 2026-12-20).
- **Authors & `core.xml` Lineage**: `Junlong Jack Chi` (1st, Emory Univ; `creator='CHI Junlong'`, `lastModifiedBy='Chi, Junlong (NIH/NIAMS) [F]'`) ... `Bin Zhang` (`23/24` co-corresponding, Northwestern Univ) · `Yong Wan` (`24/24` last corresponding, Emory Univ). **Zero mainland China affiliation** (23/24 US; author #21 Mien-Chie Hung at China Medical University, Taichung, Taiwan).
- **File / Sheet**: `41467_2025_58524_MOESM8_ESM.xlsx :: Sup Fig.8i` (`<f>=0`, `modified=2025-03-21T21:09:34Z`).
- **Exact Raw OOXML Proof (`Surface CD73+ cells (%)`)**:

| Row | `231` (E) | `231 + 500ng/ml THBS2` (F) | `231 + 1μg/ml THBS2` (G) | `468` (J) | `468 + 500ng/ml THBS2` (K) | `468 + 1μg/ml THBS2` (L) | Match |
|---:|---:|---:|---:|---:|---:|---:|---|
| 5 | **16.4** | **16** | **16.7** | **16.4** | **16** | **16.7** | 3/3 IDENTICAL |
| 6 | **15.8** | **14.9** | **16** | **15.8** | **14.9** | **16** | 3/3 IDENTICAL |
| 7 | **16.2** | **14.4** | **14.8** | **16.2** | **14.4** | **14.8** | 3/3 IDENTICAL |

> **Note**: Adjacent sheet `Fig.8i` in the same workbook is **benign** GeoMx DSP library-size-normalized `log2(count)` and is explicitly **excluded** as a false positive.

## Verified New China-Affiliated Hit (`verified_new_hits.csv` — 1 `L2` ICLAC)

### `L2` — `PMID 31993368` | `10.3389/fonc.2019.01471` | *Frontiers in Oncology* (2019)
- **Title**: *Targeting BET Proteins With a PROTAC Molecule Elicits Potent Anticancer Activity in HCC Cells.*
- **Live Status**: **UNRETRACTED, zero errata** (Crossref verified 2026-12-20).
- **Finding**: **ICLAC v14 Table-1 misidentified cell line `BEL-7402` (HeLa/HCT 8)** used as a core experimental HCC line in Figures 1C & 2 (Western blot + viability assays); mycoplasma tested only, zero STR authentication reported.
- **Fair Attribution**: `Yi Zhang` is co-author `3/14` (ZZU1 Hepatobiliary & Pancreatic Surgery / Orthopaedic Surgery affiliation — possible same-hospital namesake vs Biotherapy Center senior lead). Classified strictly as **`L2`**, NOT `L1`.

## Rejected False Positives (11 Audited — 0.0% FP Verification)

| PMID | Rejection Reason |
|---|---|
| `40229283` | Fig.8i sheet (separate from quarantined Sup Fig.8i) is benign GeoMx DSP library-size-normalized log2(count) with integer-count log2(2)=1.0 offsets. |
| `32499641` | Nature 2020 (Bin Zhang): ED Fig 2h vs ED Fig 2j is a legitimate filtered subset ('only >60% KO' stated in A1); MOESM11 Fig 3c is relative body weight starting at 1.0. |
| `35121903` | Nat Cancer 2021 (Bin Zhang): cross-MOESM reuse of shared summary/reference rows across MOESM2/4/5/6. |
| `40681705` | Sci Rep 2025 (Yi Zhang): EEG microstate summary rows repeated within Sheet1. |
| `40210930` | Sci Rep 2025 (Yi Zhang): small signed correlation/residual decimals flagged by fractional_tail_null_scored. |
| `39138327` | Sci Rep 2024 (SDPH): ceftriaxone vs cefoxitin share untreated 'strain -green/-red signal' control strain wells. |
| `36270986` | Cell Death Dis 2022 (TMUCIH): oeH6-specific proteins is a legitimate proteomics subset of oeH6-top100proteins. |
| `35739223` | Sci Rep 2022 (TMUCIH): Supplementary Tables S11/S12 reuse TCGA methylation reference rows from S8. |
| `38637575` | Sci Rep 2024 (HB2H): Sheet2 references Sheet1 via live Excel formulas (<f>=True). |
| `40133380` | Sci Rep 2025 (HB2H): ST3 vs ST7 reuse identical published GWAS Mendelian randomization summary betas. |
| `42463647` | Cell Death Dis 2026 (TMUCIH): 0.0, 0.25, 0.5 are PK sampling time points in hours (IV/PO plasma). |
