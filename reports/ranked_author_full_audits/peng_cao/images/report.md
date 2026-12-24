# Full-Career Legal OA Image Forensics Audit — R46 Peng Cao (曹鹏, USTC)

- **Batch / Rank:** Batch 10 #1 — R46
- **Target Identity:** Peng Cao (曹鹏), University of Science and Technology of China (USTC) / First Affiliated Hospital of USTC / Division of Life Sciences and Medicine
- **ORCID / OpenAlex:** `0009-0001-6712-429X` / `A5101569577`
- **Audit Scope:** Strictly Legal Open Access Only (AWS S3 `pmc-oa-opendata`, direct publisher HTTP-200 OA PDFs; zero paywall/403 bypass)
- **Compute Policy:** All harvesting, extraction, SIFT/BoVW matching, and plate rendering executed on remote compute node (`OMP_NUM_THREADS=1`, max 3 threads).

## 1. Identity Disambiguation & Homonym Purge
Peng Cao is an **extreme homonym** name across Chinese biomedical and physics literature:
- **External PubMed homonym pools strictly excluded:** NIBS Beijing (`46` papers), NJUCM (`228` papers).
- **Merged PubMed/OpenAlex candidates:** `56`
- **Purged homonyms from merged pool:** `35` (including NIBS Beijing `[REDACTED_EMAIL]`, NJUCM `[REDACTED_EMAIL]`, BJUT `[REDACTED_EMAIL]`, HKU, Yangzhou, Anhui Chest Hospital, and **2 USTC nuclear-physics papers** in *The Review of Scientific Instruments* 2018 on white neutron source readout electronics).
- **Identity-pinned USTC neurobiology corpus:** **21 papers** (`10` with PMCID):
  - `shared_with_Zhi_Zhang`: **20** papers
  - `independent_of_Zhi_Zhang`: **1** paper (`PMC9734469`, *Journal of Neuroimmune Pharmacology* 2023)

## 2. Legal Open Access Harvest Coverage
| Category | Count | Shared w/ Zhi Zhang | Independent |
|---|---:|---:|---:|
| Identity-pinned USTC neurobiology papers | 21 | 20 | 1 |
| **Legal OA harvested** | **8** | **7** | **1** |
| Paywalled / 403 / no S3 keys | 13 | 13 | 0 |

Sources harvested:
- `s3_pmc_oa_native_figs`: **7** papers (`49` native high-resolution figure files from AWS S3 `pmc-oa-opendata`)
- `nature_oa_pdf`: **1** paper (`PMC13820774`, *Acta Pharmacologica Sinica* 2026)

## 3. Extraction & Scalable SIFT/BoVW Matching
- **Atomic panels extracted:** **327** across 8 OA papers (`PMC10285483`: 40, `PMC10781988`: 19, `PMC11753405`: 39, `PMC12003881`: 28, `PMC12847740`: 37, `PMC13820774`: 105, `PMC9337222`: 24, `PMC9734469`: 35).
- **Intra-paper exhaustive matching:** `9,067` pairs tested → `739` verified geometric matches (`IoA < 0.35`).
- **Cross-paper bounded BoVW + dHash shortlist:** `8,588` candidate pool, top `2,000` verified → `11` verified matches.
- **Auto-tag breakdown (`750` total verified hits):**
  - `chart_like_pair`: `359`
  - `untagged`: `301`
  - `same_fig_if_channel_split`: `57`
  - `same_fig_roi_zoom`: `15`
  - `same_fig_roi_zoom,chart_like_pair`: `14`
  - `same_fig_if_channel_split,same_fig_roi_zoom`: `4`
- **Matching wall time:** `51.1s`

## 4. Mandatory Visual Verification & Adjudication (0% FP Discipline)
- **Plates visually inspected via `read_file`:** **35** (`P01–P30` top cross-paper & intra-paper ranked plates with Inferno absdiff maps + `E01–E05` sanity-sweep intra-paper plates covering `PMC11753405`, `PMC10285483`, and `PMC10781988`).
- **Confirmed L1 (Definite Image Duplication / Fabrication):** **0**
- **Confirmed L2 (Strong Suspicious / Unresolved):** **0**
- **Stratified by Zhi Zhang overlap:**
  - `shared_with_Zhi_Zhang` (7 OA papers): `0` L1, `0` L2
  - `independent_of_Zhi_Zhang` (1 OA paper, `PMC9734469`): `0` L1, `0` L2
- **Summary of rejected false positives (`35/35`):**
  - `P01`: Shared viral vector text label + syringe schematic icon across papers.
  - `P02–P11`: Degenerate RANSAC fits (`scale=0.0, NCC=0.0`) on panel borders, text headers, or line-plot error bars.
  - `P12, P14, E01`: Mouse brain-atlas sagittal injection schematics.
  - `P13, P15–P18, P21, P23, P24, P27, P29, P30, E02, E03, E05`: Identical multi-panel microscopy grid layouts/labels with visually distinct tissue fields, microglia arbors, and cell positions.
  - `P19, E04`: Calcium-imaging / fiber-photometry heatmap templates with distinct data patterns.
  - `P20, P22, P25, P26, P28`: Same-paper S1HL viral tracing panels sharing frame/text headers or channel-split auto-tags but showing visually distinct slices/expression lobes/cells.

## 5. Limitations
- `13/21` USTC neurobiology papers (primarily *Cell Reports*, *Neuron*, *Nature Neuroscience*, *Molecular Psychiatry*, *Current Biology*, *Brain Behavior & Immunity*, and 2 PMCID records lacking public S3 keys) were paywalled, HTTP-403, or unavailable via legal OA repositories and were strictly skipped.
- No errata/retraction check was triggered because **0** L1/L2 image duplications were confirmed.
