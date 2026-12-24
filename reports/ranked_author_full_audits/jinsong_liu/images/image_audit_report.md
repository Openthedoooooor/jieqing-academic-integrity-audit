# Modality 3 — Legal OA Image Forensics Report: Jinsong Liu (Rank 59)

- **Subject**: Jinsong Liu (刘劲松, Guangzhou Institutes of Biomedicine and Health, CAS / USTC)
- **Anchors**: ORCID `0000-0003-2317-0558` | OpenAlex `A5100611766`
- **Homonym Guardrail**: Strictly anchored to GIBH CAS / USTC structural biology affiliations. MD Anderson, HUST, and unanchored records (`n = 94`) were purged; `0` negative-affiliation hits remained in the clean corpus.
- **Verdict**: **CLEAN** (`0` confirmed L1 image duplications, `0` confirmed L2 image anomalies across all legally accessible PMC OA figures).

## Clean Denominators

| Stage | Count |
| --- | ---: |
| ORCID works (`0000-0003-2317-0558`) | 14 |
| EuropePMC unique works fetched | 281 |
| Merged unique records (pre-purge) | 278 |
| Homonyms / unanchored records purged | 94 |
| Clean GIBH/CAS/USTC corpus | 184 |
| Clean papers with PMCID | 79 |
| Legally downloaded from `pmc-oa-opendata` S3 | 55 |
| Absent from `pmc-oa-opendata` S3 bucket | 24 |
| Native publisher high-res figures scanned | 382 |
| Sub-panels extracted | 2,506 |
| Excluded (structure/blank/low-texture) | 40 |
| Panels screened (general CV) | 2,466 |
| Intra-paper pairs checked | 80,111 |
| Cross-paper dHash pre-filter hits (general) | 858 |
| General CV verified candidates (pre-visual gate) | 579 |
| Dedicated cross-paper dense panels scanned | 2,366 |
| Cross-paper verified pairs (`dHash <= 7`, `NCC >= 0.78`) | 1 |
| Continuous-tone blot/gel/micrograph panels scanned | 910 |
| Continuous-tone verified pairs (`dHash <= 10`, `NCC >= 0.78`) | 86 |
| High-res 300-DPI evidence plates visually inspected | 17 |
| **Confirmed L1 / L2 hits after visual gate** | **0 / 0** |

## Visual Verification Gate Log (17/17 Plates Inspected at High Resolution)

All 17 representative high-scoring plates across `plates_diverse/`, `plates_cross/`, and `plates_blots/` were visually inspected via `read_file` (`MediaResolution="high"`):

| Plate | Paper(s) | Verdict | Visual Resolution |
| --- | --- | --- | --- |
| `div_01` | `PMC3735612` (2013) | BENIGN | Repeated text label `2 mM CdCl2` |
| `div_02` | `PMC9519457` (2022) | BENIGN | Header text `SourceData_Fig. 4a` vs `4b` |
| `div_03` | `PMC3735612` (2013) | BENIGN | Repeated text label `zfP2X4R` |
| `div_04` | `PMC13555463` (2026) | BENIGN | Repeated chart legend |
| `div_05` | `PMC13848473` (2026) | BENIGN | PyMOL/Chimera `LBD/PGC1a` ribbon structure comparison |
| `div_06` | `PMC9120449` (2022) | BENIGN | Shared 2,423-cell t-SNE embedding (different genes) |
| `div_07` | `PMC9057199` (2020) | BENIGN | Graphical abstract reusing Fig. 7 homology model |
| `div_08` | `PMC13083791` (2026) | BENIGN | Explicitly shared `OKS+ Ctrl` bar group plotted beside `IFN-g` and `Chir99021` |
| `div_09` | `PMC10792782` (2024) | BENIGN | Circos plots sharing chromosome ring (different internal tracks) |
| `div_10` | `PMC3735612` (2013) | BENIGN | Repeated axis label `ATP concentration (uM)` |
| `div_11` | `PMC13079937` (2026) | BENIGN | Distinct chemical analogs (`-F` vs `-OMe`) |
| `div_12` | `PMC13848473` (2026) | BENIGN | Graphical abstract schematic (unbound vs ligand-bound) |
| `cross_01` | `PMC13083791` (2026) vs `PMC9249674` (2022) | BENIGN | Distinct 5-panel fluorescence micrograph strips sharing grid layout only |
| `blot_01` | `PMC9120449` (2022) | BENIGN | Shared t-SNE embedding (different gene expression overlays) |
| `blot_02` | `PMC13079937` (2026) | BENIGN | Repeated BioRender petri-dish workflow icon |
| `blot_03` | `PMC11864139` (2025) | BENIGN | Multi-channel fluorescence split of same tissue FOV (red vs cyan) |
| `blot_08` | `PMC13083791` (2026) | BENIGN | Different ChIP/ATAC peak heatmaps (`n=2002` vs `n=321`; scale `0-8000` vs `0-4000`) |

## Operational Notes

- Data source: Official anonymous NCBI PMC Open Access AWS S3 bucket (`pmc-oa-opendata.s3.amazonaws.com`). Legacy `oa.fcgi` returned HTTP 404, and `ptpmcrender.fcgi` returned a Cloudflare challenge (not bypassed).
- OpenAlex `A5100611766` profile metadata confirmed `works_count=311`, though pagination hit the shared unauthenticated IP rate limit; corpus was anchored via ORCID + EuropePMC.
- Bulky temporary image archives on R2 were cleaned after verification (`3.3M` residual).
- Zero server home paths and zero raw email addresses appear in synced JSON/MD deliverables.
