# Modality 3: Legal OA Image Forensics — Rank 94: Bin Li (Shanghai Institute of Immunology / SJTU)

- **Target PI**: **Bin Li (`李斌`)** — Shanghai Institute of Immunology (SJTU School of Medicine) / Tongji University / formerly Institut Pasteur of Shanghai CAS & UPenn (Mark I. Greene lab), Treg / FOXP3 immunology specialist.
- **ORCID**: `0000-0002-7640-8884` | **OpenAlex**: `A5108140630`
- **Verified Seeds**:
  - `10.1038/s41467-023-44391-9` (2024, `PMC10761945`, last/corresponding, *FOXP3+ regulatory T cell perturbation...*)
  - `10.15252/embr.202050308` (2020, `PMC7507386`, last/corresponding, *The deubiquitinase USP44 promotes Treg function...*)
- **Homonym Firewall**: Explicitly excluded **Rank 89 Bin Li (Soochow University, ORCID `0000-0001-8516-9953`, orthopedics/biomaterials)** and all unrelated homonyms.

---

## 1. Clean Denominators & Pipeline Summary

| Stage | Count |
|---|---:|
| EuropePMC raw unique records retrieved | 354 |
| Homonyms / non-exact author records purged | 152 |
| Accepted total verified records | 202 |
| Accepted unretracted primary research papers | 164 |
| Accepted legal OA PMC research papers | 103 (27 last/corr, 76 middle) |
| AWS S3 `pmc-oa-opendata` downloaded OK | 75 (74 native figs + 1 PDF-only; 28 unavailable on S3) |
| **OA papers screened with segmented panels** | **74** |
| **Native figures extracted** | **559** |
| **Sub-panels indexed / valid feature panels** | **2,800 / 2,699** |
| Intra-paper pairs checked (Stage 2) | 75,509 |
| Cross-paper Stage-1 shortlisted pairs | 1,483 |
| CV candidates (`hp_ncc >= 0.75` high-conf) | 220 (`38`) intra-paper, `0` cross-paper |
| Deduplicated evidence plates rendered | 52 |
| Candidate plates visually verified locally (high-res `read_file`) | 31 (all 14 cross-fig + 17 highest-priority blot/histology/microscopy/flow/UMAP same-fig plates) |
| **Confirmed unretracted `L1` image duplications** | **1 (middle co-author 10/12)** |
| **Clean rate (screened OA papers)** | **73 / 74 = 98.65% CLEAN** (27/27 accepted corr/last OA PMC papers: 0 hits) |

*Note*: 3 existing Author Corrections/Errata were detected in the corpus (`10.1038/s43587-026-01184-1`, `10.1038/s42255-026-01608-7`, `10.1007/s13402-026-01208-3`) and segregated from new findings.

---

## 2. Confirmed `L1` Finding (Middle Co-Author Attribution)

### `PMC7004550` — *Cancer Science* (2020) — **Priority Investigation (Middle Co-Author)**

- **Title**: *RNA-binding protein Musashi2 stabilizing androgen receptor drives prostate cancer progression.*
- **Citation**: *Cancer Science* 2020; 111:369–382 | **DOI**: `10.1111/cas.14280` | **PMID**: `31833612` | **PMCID**: `PMC7004550`
- **Live Status**: **UNRETRACTED**; Crossref `updated-by: None`, `update-to: None`; PubMed `recordstatus: PubMed - indexed for MEDLINE`.
- **Target Author Verification & Role**: Author **#10/12 (`Li B`)**, verified affiliation: *Unit of Molecular Immunology, Department of Immunology and Microbiology, Shanghai Institute of Immunology, Shanghai Jiao Tong University School of Medicine, Shanghai, China* (middle co-author; SII collaborators `Zhu FM` [#4] and `Xie F` [#5] are also listed).
- **Lead / Corresponding Institution**: *Department of Urology, Shanghai General Hospital, Shanghai Jiao Tong University School of Medicine* (`Zhao J` [#1], `Xia SJ` [#11], `Han BM` [#12]).
- **Duplicated Panels**: **Figure S8** (`CAS-111-369-s008.tif`, *"Transwell migration and invasion analysis of shCon and shMSI2 clones for of LNCaP, C4-2B and 22RV1 cells (200x)."*):
  - **Panel A (`s6`)**: `Migration` / `22RV1` / `shCon`
  - **Panel B (`s15`)**: `Invasion` / `22RV1` / `shCon`
- **Native-Resolution Lossless TIFF Verification (`2395 × 2418`)**:
  - SIFT good matches: **`518`** | RANSAC inliers (`2.5 px`): **`508 / 518` (98.1%)**
  - Geometric transform: rotation **`-7.40°`**, scale **`0.9978×`**, translation **`(tx=+163.8 px, ty=+106.8 px)`**
  - Overlapping area: **`48.5%`** of Panel B
  - Exact pixel Pearson correlation (overlap mask): **`raw_r = 0.83853`**, **`high-pass r = 0.75670`**
  - Exhaustive all-pairs check across all 18 sub-panels (`153` pairs) of Figure S8 confirmed `s6 ↔ s15` is the sole duplication in that figure.
- **Verified Visual Evidence Plates**:
  - Comparison plate (400% CLAHE zoom + Cyan/Red overlay + 4× Inferno diffmap): [plate_42_same_fig_subpanel_PMC7004550_PMC7004550.jpg](plates/plate_42_same_fig_subpanel_PMC7004550_PMC7004550.jpg)
  - Full annotated Figure S8 overview showing exact condition labels: [verify_PMC7004550_s008_full.jpg](plates/verify_PMC7004550_s008_full.jpg)
- **Fair Attribution Note**: This is a reproducible cross-assay Transwell microscopy duplication (`Migration` vs `Invasion`, distinct insert types). Because **Bin Li is a middle co-author (10/12)**, primary responsibility for raw Transwell image acquisition and figure assembly rests with the lead/corresponding lab (`Shanghai General Hospital, SJTU`).

---

## 3. False-Positive Filtering Summary

Every inspected cross-figure candidate (`plate_01`–`plate_14`) and all other inspected high-scoring same-figure candidates (`plate_19`, `20`, `26`, `28`, `30`, `31`, `34`, `36`, `37`, `39`, `43`, `47`, `48`, `49`, `50`, `52`) were ruled out by high-resolution local visual verification as benign false positives:
- **Vector schematics / graphical abstracts** (`plate_01`)
- **Text-only condition labels / legends** (`plate_02`, `03`, `05`, `08`, `10`, `12`, `26`, `30`, `52`)
- **Single-cell UMAP embeddings recolored by annotation** (`plate_19`, `20`, `34`, `37`)
- **GSEA / bar / violin / flow-cytometry layout templates with distinct data** (`plate_04`, `06`, `07`, `11`, `13`, `14`, `28`, `31`, `36`, `43`, `48`, `49`, `50`)
- **Distinct fluorescence fields matched on inset box** (`plate_09`)
- **Reciprocal Co-IP Western blots** (`plate_39`)
- **Multiplex IF tissue image vs its segmentation mask** (`plate_47`)

Full per-plate verdicts are recorded in [image_verdicts.json](image_verdicts.json).
