# Modality 3: Legal OA Image Forensics Report
## Rank 116 — Lei Li (`李磊`), Department of Urology, First Affiliated Hospital of Xi'an Jiaotong University

- **ORCID**: `0000-0003-4928-8722`
- **OpenAlex ID**: `A5100754578`
- **Seeds**: `10.1002/advs.77298` (`PMC13496282`, `BLAST_SEED`, `middle(5/15)`); `10.1038/s41556-025-01610-3` (`EXCEL_SEED`, `last`, not in PMC OA / AWS S3)
- **Overall Image Forensics Verdict**: **CLEAN (`50/50 = 100.0%` legally harvestable S3 OA papers clean; `0` confirmed L1/L2 duplications)**

---

## 1. Homonym Firewall & Clean Denominators

Anchored strictly on ORCID `0000-0003-4928-8722` and verified **First Affiliated Hospital of Xi'an Jiaotong University, Department of Urology** affiliation / Dalin He / Chawnshang Chang collaboration network:

| Metric | Count |
|---|---:|
| Verified career corpus (Stage 1 ledger) | **126** |
| Notice stubs excluded (Erratum/Corrigendum/Retraction stubs) | **3** |
| Purged non-XJTU-urology homonyms | **2** |
| Ambiguous records excluded | **30** |
| Unique non-stub PMCIDs | **58** |
| Legal OA papers harvested from AWS S3 (`pmc-oa-opendata.s3.amazonaws.com`) | **50** |
| Non-stub PMCIDs without S3 / NCBI OA media | **8** |
| Full figures harvested | **339** |
| Sub-panels segmented | **2,652** (`2,639` valid feature panels) |

Year breakdown of the 50 S3-harvested OA papers: `pre_2018 = 12`, `2018_2021 = 8`, `2022_2027 = 30`.
Classification breakdown: `VERIFIED_ORCID = 11`, `VERIFIED_AFFIL_COAUTH = 37`, `VERIFIED_COLLAB_NETWORK = 2`.

---

## 2. Two-Stage CV Screening & Asset-Artifact Segregation

Executed strictly on remote server **R2** (`OMP_NUM_THREADS=4`, 4 workers):
- **Intra-paper pairs checked**: `103,125` (`3,136` Wiley `ADVS-9999` vs final asset pairs skipped)
- **Exact SHA-256 duplicate groups**: `7` — **all 7** are benign Wiley `ADVS-9999-e77298-g00*` vs `ADVS-13-e77298-g00*` publisher re-keyed assets inside `PMC13496282` (`10.1002/advs.77298`). `0` cross-paper exact SHA-256 duplicates.
- **Stage 1 candidates (`D4 dhash` + `SIFT/ORB RANSAC`)**: `7,223` (`3,757` intra-paper + `3,466` cross-paper)
- **Stage 2 kept (`Bio-HP-NCC` + geometric verification)**: `948` (`931` intra-paper + `17` cross-paper)

---

## 3. Mandatory High-Resolution Local Visual Gate (`30/30` Inspected)

All top 26 shortlisted plates (`18` intra-paper + `10` cross-paper deduplicated by figure pair, yielding 26 unique plates) **plus** 4 additional tail plates (`plate_27`–`plate_30` covering the remaining `HP-NCC >= 0.85` and `RANSAC inliers >= 120` intra-paper entries) were rendered on R2 and visually inspected locally via `read_file` (`MediaResolution="high"`).

- **Confirmed L1/L2 image duplications**: **`0`**
- **Benign false positives ruled out**: **`30/30`** (white-grid IF layout templates, bar-chart/GSEA/scatter-plot axis templates, Co-IP/WB label templates, rotated x-axis drug label strips, graphical-abstract/schematic cartoon reuse, and Wiley `ADVS-9999` asset duplicates).
- Full per-plate determinations are recorded in [`image_verdicts.json`](./image_verdicts.json).

---

## 4. Seed Papers & Official Notices Context

- **`10.1002/advs.77298` (`PMC13496282`, `BLAST_SEED`, `middle(5/15)`)**: Harvested & screened **CLEAN** (only benign Wiley `ADVS-9999` vs `ADVS-13` asset re-keying and a cross-paper 4×4 white-grid IF template FP against `PMC13304771`).
- **`10.1038/s41556-025-01610-3` (`EXCEL_SEED`, `last`)**: No PMCID / not available in AWS S3 OA; not part of the 50-paper image denominator.
- **Prior official notices (outside S3 OA)**: Stage 1 ledger documented `14` official notice links across the broader 126-paper career corpus (including 1 Retraction: `10.1002/2211-5463.13025`, *FEBS Open Bio* 2021, and Corrigenda/Corrections in *Cellular Signalling*, *Cancer Letters*, *Oncotarget*, *Cancer Research*, and *JMCB*). No unretracted image duplications were detected among the 50 legally harvestable S3 OA papers.
