# Modality 3: Legal OA Image Forensics — Lei Zheng (郑磊, Rank 60)

- **Institution**: Nanfang Hospital, Southern Medical University
- **ORCID**: `0000-0003-2576-8780` | **OpenAlex**: `A5087284408`
- **Method**: 2-stage D4-invariant RootSIFT + Partial Affine + Bio-HP-NCC (intra-figure, intra-paper, and FLANN cross-paper) + High-Resolution Visual `read_file` Gate
- **Status**: **0/86 L1**, **0/86 L2** — **`86/86 = 100.0% CLEAN`**

## Clean Denominators & Homonym Purge

| Metric | Count |
|---|---:|
| EuropePMC ORCID OA raw | 36 |
| EuropePMC Nanfang/SMU OA raw | 163 |
| Step 1 purged homonyms / non-SMU | 7 |
| Unique non-review PMCID candidates | 134 |
| Step 2 purged pre/JATS-XML homonyms | 3 |
| No PMC CDN image blobs available | 45 |
| **Papers legally scanned (clean)** | **86** |
| **Figures indexed** | **476** |
| Era: 2010–2021 (Pre-Proofig/mid) | 46 |
| Era: 2022–2027 (Post-Proofig) | 40 |
| Author role: `corresponding` | 16 |
| Author role: `last` | 19 |
| Author role: `first` | 0 |
| Author role: `middle` | 51 |

## CV Screening & Mandatory Visual Verification

- **Raw deduped CV candidates**: `91` (`66` intra-figure, `25` intra-paper, **`0` cross-paper**)
- **Evidence plates visually inspected (`MediaResolution="high"`)**: **`39`** (`28` top-ranked + `11` notable tail `INTRA_PAPER`/pre-2021 candidates)
- **Classification of all 39 visually inspected plates (100% benign)**:
  - Graphical abstract / schematic / cartoon icon reuse (`12`): plates `01, 02, 05, 08, 09, 10, 12, 16, 19, 23, 68, 90`
  - Same-row fluorescence single-channel vs Merge / adjacent co-staining (`6`): plates `03, 04, 07, 13, 21, 22`
  - Distinct bar/ROC/stacked/spectral charts sharing axes/labels (`13`): plates `06, 11, 15, 20, 25, 26, 27, 31, 37, 41, 49, 89, 91`
  - Horizontal-flip self-matches of symmetric plots/legends (`7`): plates `14, 17, 18, 24, 28, 40, 48`
  - Distinct Western blot bands sharing protein text labels (`1`): `extra_75` (`PMC10387578`, clearly distinct band morphologies across `AHR`, `Caspase-1`, `NLRP3`, `IL-1β`, `GAPDH`)

## Compliance & Hygiene Notes
- Strict author-level NCBI efetch JATS XML affiliation gating enforced exclusively on Nanfang Hospital / Southern Medical University (`0000-0003-2576-8780`).
- Zero paywall or Cloudflare bypasses (EuropePMC PDF returned 403 and was skipped; figures retrieved legally from `cdn.ncbi.nlm.nih.gov/pmc/blobs/`).
- Zero `/home/` paths or raw emails in synced JSON/MD deliverables.
