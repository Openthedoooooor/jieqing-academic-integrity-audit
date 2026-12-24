# Modality 3: Legal OA Image Forensics — Rank 114: Kang Ning (`宁康`)

- **Author**: Kang Ning (`宁康`, HUST College of Life Science and Technology; earlier QIBEBT CAS)
- **ORCID**: `0000-0003-3325-5387` | **OpenAlex**: `A5076346443`
- **Seeds**: `10.1038/s41564-026-02351-1`, `10.1186/s12915-021-01070-9`
- **Compute / Source**: AWS S3 `pmc-oa-opendata.s3.amazonaws.com` (legal OA only; zero paywall/CAPTCHA bypass) + 2-stage SIFT/RANSAC + Bio-HP-NCC + full-corpus SHA256 sweep + mandatory local high-res `read_file` visual gate.

## 1. Exact Clean Denominators

| Metric | Count |
|---|---:|
| EuropePMC ORCID records (`0000-0003-3325-5387`) | 204 |
| Additional EuropePMC full-name + HUST/QIBEBT OA PMCIDs | 12 |
| Target non-preprint, non-correction OA PMCIDs | 143 |
| Papers downloaded from AWS S3 (`pmc-oa-opendata`) | **128** |
| Total legal OA figures downloaded & SHA256-hashed | **777** |
| Valid figures scanned by 2-stage CV (`>=120px`) | **762** (618 raster-rich) |
| Intra-paper cross-figure pairs checked | **2,517** |
| Cross-paper global pairs shortlisted & SIFT-verified | **22** (0 hits) |
| Plates rendered & visually inspected locally at high resolution | **26** (`25` benign, **`1` confirmed duplicate figure**) |
| **Clean papers** | **127 / 128 (99.22% CLEAN)** |
| **Raster microscopy / histology / blot / gel duplications** | **0 / 128** |
| **Byte-for-byte duplicate statistical boxplot figures** | **1 / 128** (`PMC4512773`, last author) |

## 2. Verified Finding (`1` Unretracted Duplicate Figure)

### 🔴 `PMC4512773` — *PeerJ* (2015) — Byte-for-Byte Identical Figure 7 vs Figure 9
- **Title**: *MetaBoot: a machine learning framework of taxonomical biomarker discovery for different microbial communities based on metagenomic data.*
- **Identifiers**: `DOI: 10.7717/peerj.993` | `PMID: 26213658` | `PMCID: PMC4512773`
- **Authors**: Xiaojun Wang, Xiaoquan Su, Xinping Cui, **Kang Ning** (**last / senior author**, 4/4; QIBEBT CAS)
- **Live Crossref Status**: **UNRETRACTED** (`updated-by: None`, `update-to: None`, no erratum/corrigendum)
- **Raw File Forensics**:
  - `peerj-03-993-g007.jpg`: `24,349` bytes, `SHA256: 00889e78a8fe7ede3260c4e0b483bf7b41761d9469fcd1ca65b331fa2d339bfe`
  - `peerj-03-993-g009.jpg`: `24,349` bytes, `SHA256: 00889e78a8fe7ede3260c4e0b483bf7b41761d9469fcd1ca65b331fa2d339bfe`
  - CV verification: `275` RANSAC inliers, **`HP-NCC = 1.0000`**, 4× Inferno diffmap = solid pitch black (`0` pixel difference).
- **Caption & Text Discrepancy (JATS XML)**:
  - **Figure 7 (`fig-7`)**: *"Comparison of accuracies when using 10 features selected by 4 methods based on **synthetic dataset S3**."*
  - **Figure 9 (`fig-9`)**: *"Comparison of accuracies when using 10 features selected by 4 methods based on **oral dataset1**."*
  - Both are referenced separately in the Results text as independent classification evaluations.
- **Comparison Plate**: [plate_17_intra_paper_cross_fig_PMC4512773.jpg](./plates/plate_17_intra_paper_cross_fig_PMC4512773.jpg)
- **Calibrated Forensic Assessment**: `L1 (Priority Investigation — Accidental Upload vs Reuse Pending Author Response)`. The files are demonstrably byte-for-byte identical despite captions claiming two distinct datasets (*synthetic S3* vs *real oral dataset1*). Whether this resulted from an accidental mis-upload during submission/production or intentional reuse cannot be determined from public records alone without author/editorial clarification and original scripts/data.

## 3. False-Positive Rejection Summary (`25/26` Visually Rejected as Benign)
All other shortlisted CV plates (`01–16`, `18–26`) were visually confirmed benign:
- Same-field single-channel/brightfield vs Merge immunofluorescence (`PMC7649230 Fig S5`, `PMC4577084 Fig S6` — middle author)
- Publisher online color (`_OC`) vs print grayscale (`_PB`) duplicate pairs (`PMC7734118 Fig 4 & Fig 5`)
- Graphical abstract summary reuse (`PMC11602134`)
- Bioinformatics workflow text/icon/legend templates (`PMC3403166`, `PMC6520916`, `PMC9124410`, `PMC10025686`, `PMC10457426`, `PMC10470055`, `PMC10788220`, `PMC11995264`, `PMC12806279`)
- Axis/title/table/gel-lane text labels (`PMC3474725`, `PMC3922703`, `PMC4512773 Tables 1 & 2`, `PMC6458136`, `PMC7649230`, `PMC9769594`, `PMC9973366`).

## 4. Hygiene & Cleanup
- `0` absolute server home-directory path leaks across all synced JSON/MD deliverables.
- `0` raw emails across all synced JSON/MD deliverables.
- Bulky temporary image directories on R2 deleted after verification.
