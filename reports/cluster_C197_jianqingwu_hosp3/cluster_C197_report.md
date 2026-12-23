# Cluster C197 Report — C187 Ring-1 Escalation (`Jianqing Wu`, JS1H) & 3 Flagship Hospitals Ring-3 (`BJ_Tiantan`, `BJ_Friendship`, `XJTU1`)

## Executive Summary
- **Server / Execution**: R2 (`~/audit_C197_jianqingwu_hosp3/`, `max_workers=6`). Compact deliverables synced locally (<500 KB).
- **Zero-Overlap Shield**: Merged `208` prior manifests/ledgers (`148,153` DOIs, `250,475` PMIDs, `91,138` PMCIDs; explicit C187 seed `PMC11729894` / `10.1038/s41467-025-56002-w` / `PMID 39805872` excluded). **Verified `0/0/0/0` overlap** (`doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`, `inter_hub_overlap=0`).
- **Scope Scanned**: **`580` unique OA papers** (**`66` distinct-PI open-Excel papers**, **`408` workbooks**):
  - **Arm 1 (`R1_JS1H_JianqingWu`, 2019–2026 non-seed OA)**: `40` papers (`1` open-Excel paper / `12` workbooks: `PMC9764587`, *Respir Res* 2022, `creator=HQQ`; **`0` `'最远心'` / `'佳华 崔'` `docProps/core.xml` signatures**).
  - **Arm 2 (3 Flagship Teaching Hospitals Ring-3, 2022–2026)**: **`65` distinct-PI open-Excel papers** (`396` workbooks) + `475` XML-only papers:
    - `BJ_Tiantan`: `204` total / **`22` distinct-PI Excel papers** (`133` workbooks)
    - `BJ_Friendship`: `246` total / **`20` distinct-PI Excel papers** (`104` workbooks)
    - `XJTU1` (excl. XJTU2 / `Guilian Zhang`): `90` total / **`23` distinct-PI Excel papers** (`159` workbooks)
- **Verified Findings (0.0% FP Gate)**:
  - **`0` Verified Excel Source Data Fabrications (`L1_EXCEL`)** across all `66` open-Excel papers (`408` workbooks).
  - **`1` Verified `L1_ICLAC_FALSE_STR` Hit**: **`PMC10177531`** (*Cancers (Basel)* 2023, `R1_JS1H_JianqingWu`, co-authors **`Wu J` & `Cui J`**) — uses **`SPCA1 (RRID:CVCL_6955)`** (ICLAC v14 HeLa derivative) while explicitly claiming *"SPCA1 (KeyGEN BioTECH, Shanghai, China) cell lines were verified via STR analysis."*
  - **`6` Verified `L2_ICLAC` Hits** (ICLAC v14 HeLa-derivative cell lines used experimentally without false STR claim): `PMC6536955` & `PMC6891874` (`R1_JS1H_JianqingWu`), `PMC13456463` (`BJ_Tiantan`), `PMC11904193`, `PMC10464468`, & `PMC9972781` (`BJ_Friendship`).

## Per-Hub Denominators & Yields
| Hub | Arm | Years | Total Papers | Excel Papers | Distinct PIs | Workbooks | `core.xml` Sig | Raw Excel Alerts | Raw CF | Raw ICLAC (Base/v14) | Verified `L1_EXCEL` | Verified `L1_ICLAC_FALSE_STR` | Verified `L2_ICLAC` |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_JS1H_JianqingWu` | Arm1_C187_R1 | 2019–2026 | 40 | 1 | 1 | 12 | 0 | 0 | 17 | 3 / 0 | 0 | **1** | **2** |
| `BJ_Tiantan` | Arm2_Hosp3_R3 | 2022–2026 | 204 | 22 | 22 | 133 | 0 | 4 | 316 | 1 / 1 | 0 | 0 | **1** |
| `BJ_Friendship` | Arm2_Hosp3_R3 | 2022–2026 | 246 | 20 | 20 | 104 | 0 | 0 | 354 | 4 / 3 | 0 | 0 | **3** |
| `XJTU1` | Arm2_Hosp3_R3 | 2022–2026 | 90 | 23 | 23 | 159 | 0 | 0 | 104 | 0 / 0 | 0 | 0 | 0 |
| **Total** | | | **580** | **66** | **66** | **408** | **0** | **4** | **791** | **8 / 4** | **0** | **1** | **6** |

## Standout Verified Findings (Live Crossref & PubMed Verified)
1. **`PMC10177531`** (`PMID 37173894`, `DOI 10.3390/cancers15092427`, *Cancers (Basel)* 2023, `R1_JS1H_JianqingWu`, `L1_ICLAC_FALSE_STR`, Unretracted):
   - Authors: `Zhang M, Cui J, Chen H, ..., Wu J, Wu S.` (same Jiangsu Provincial Key Laboratory of Geriatrics group featuring `Wu J` & `Cui J` as C187 L1 hit `PMC11729894`).
   - Uses **`SPCA1 (RRID:CVCL_6955)`** (`73` mentions; ICLAC v14 **HeLa derivative** misidentified as lung adenocarcinoma) and explicitly claims *"verified via STR analysis."*
2. **`PMC13456463`** (`PMID 41888039`, `DOI 10.4103/mgr.medgasres-d-25-00353`, *Med Gas Res* 2026, `BJ_Tiantan`, `PI: Tong X`, `L2_ICLAC`, Unretracted):
   - Actively cultures **`LO2 / L-02 (RRID:CVCL_6926)`** (HeLa derivative) as normal human liver cells (`22` mentions, `4` valid body-only matches) for DDAVP IF, WB, and ELISA experiments.
3. **`PMC11904193`** (`PMID 40074769`, `DOI 10.1038/s41598-025-85491-4`, *Sci Rep* 2025, `BJ_Friendship`, `PI: Li D`, `L2_ICLAC`, Unretracted):
   - Uses **`LO2 / L-02`** as `"Normal liver cell line"` comparator against HepG2/Huh7 (`2` valid body-only matches).
4. **`PMC10464468`** (`PMID 37608338`, `DOI 10.1186/s12989-023-00544-8`, *Part Fibre Toxicol* 2023, `BJ_Friendship`, `PI: Sun Z`, `L2_ICLAC`, Unretracted):
   - Primary in vitro `"human hepatic cell line (L-02)"` mechanistic model (`30` mentions, `5` valid body-only matches).
5. **`PMC9972781`** (`PMID 36855062`, `DOI 10.1186/s12967-023-03983-1`, *J Transl Med* 2023, `BJ_Friendship`, `PI: Jiang H`, `L2_ICLAC`, Unretracted):
   - Uses **`MGC803 / MGC-803`** (HeLa derivative) as `"gastric cancer cell line MGC803"` in xenograft screen (`4` valid body-only matches).
6. **`PMC6536955`** (`PMID 30843663`, `DOI 10.1002/cam4.2073`, *Cancer Med* 2019, `R1_JS1H_JianqingWu`, `PI: Wu J`, `L2_ICLAC`, Unretracted): `SPCA1` used in Figure 2 reporter assay.
7. **`PMC6891874`** (*J Biomed Res* 2019, `R1_JS1H_JianqingWu`, `PI: Liu P`, `co-author: Wu J`, `L2_ICLAC`): `SGC7901` / `SGC7901/DDP` (HeLa derivative, `6` mentions).

## 0.0% False-Positive Gate Audit Trail (Key Rejections)
- **`PMC12886888`** (*Commun Biol* 2026, `BJ_Tiantan`, `42003_2025_9476_MOESM3_ESM.xlsx`): `fractional_tail_null_scored` (`chi2=658.1`, `p=7.11e-136`) → **Benign** proteomics differential-expression **`P.Value`** column rounded to 3 decimal places (`0.001`–`0.038`).
- **`PMC12143077`** (*Cell Biosci* 2025, `BJ_Friendship`): base ICLAC `ACC-2/ACC-M` alert → **FP** (`ACC2` = Acetyl-CoA Carboxylase 2 protein, not the cell line).
- **`PMC9366284`** & **`PMC6536955`** (`R1_JS1H_JianqingWu`): closed-form XML `fraction_pct_mismatch` alerts → **FP** (parser grabbed wrong subtotal denominator; actual `n=868` and `n=1001` match all reported percentages to `0.01%`).
- **`PMC9764587`** (*Respir Res* 2022, `R1_JS1H_JianqingWu`, `12` workbooks): standard scRNA-seq/correlation outputs (`creator=HQQ`, `lastModifiedBy=HQQ`), no `'最远心'` / `'佳华 崔'` metadata, no fabrication signatures.
