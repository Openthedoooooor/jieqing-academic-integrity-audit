# Full-Career Legal OA Image Forensics Audit — Tianxin Lin (林天歆, R33)

- **Rank / Batch**: Batch 7 #3 (`R33`)
- **ORCID**: `0000-0003-3180-8697`
- **OpenAlex**: `A5003905939`
- **Institution**: Department of Urology, Sun Yat-sen Memorial Hospital, Sun Yat-sen University
- **Year Span**: `2003–2026`
- **Verdict Summary**: **`0` confirmed L1 image duplications** | **`1` L2 transparency note** | **`43` rejected benign FPs** (strict 0% FP visual adjudication)

## 1. Identity-Pinned Corpus & Legal OA Coverage Denominator

| Metric | Count |
|---|---:|
| Total unified records (ORCID + OpenAlex + EuropePMC) | `245` |
| Primary research papers | `226` |
| Published errata / correction / retraction notices separated | `19` |
| Homonyms strictly purged (no ORCID & no SYSU affiliation) | `15` |
| **Legal OA papers harvested** | **`138 / 226` (`61.1%`)** |
| — via AWS S3 `pmc-oa-opendata` native figures | `126` (`788` native figures) |
| — via direct publisher HTTP-200 OA PDFs | `11` |
| — via AWS S3 `pmc-oa-opendata` PDF | `1` |
| Paywalled / HTTP 403 (`11` HTTP 403/401 + `59` no OA link) | `70` |
| OA unavailable / 404 | `18` |

**Authorship roles (`N = 226`)**: `last_corresponding`: `76`, `co_corresponding`: `54`, `last_author`: `18`, `first`: `5`, `middle`: `73`.

**Baseline DOIs verified & harvested**:
- `10.1002/advs.202405997` → `PMC11558147` (`pmc_oa_s3`, `8` native figures)
- `10.1038/s41467-025-63377-3` → `PMC12381121` (`pmc_oa_s3`, `6` native figures + PDF)
- `10.1186/s12943-019-1037-8` → `PMC6585145` (`pmc_oa_s3`, `8` native figures)

## 2. Bounded Scalable Image Matching Pipeline

- Executed entirely on remote Linux server (`OMP_NUM_THREADS=1`, max 2 threads, HTTP timeout `<= 15s`).
- **Total panels extracted**: `4,203` (`1,771` `bio_photo` + `2,432` `plot_or_diagram`)
- **Intra-paper exhaustive matching**: `114,750` pairs checked (`IoA < 0.35`, boilerplate filtered) → `2,167` raw verified hits
- **Cross-paper BoVW + pHash shortlist**: `1,603` pairs verified (capped at `K <= 2,000`) → `56` raw verified hits
- **Benign auto-tagging**: `1,218` hits auto-tagged (`1,167` `likely_plot_or_diagram`, `53` `same_fig_zoom_inset`, `1` `same_fig_channel_split`)
- **Priority untagged pool**: `1,005` hits (`56` cross-paper, `491` intra-diff-figure, `458` intra-same-figure)
- **Elapsed matching time**: `391.7s`

## 3. Mandatory Visual Verification (`44` Plates Inspected via `read_file`)

Rendered `32` stratified main plates (`plate_01..32.jpg`: `10` cross-paper, `12` intra-diff-fig, `10` intra-same-fig) plus `12` bio-only rescreened extra plates (`extra_01..12.jpg`, excluding Taylor & Francis `_OC`/`_PB` color-vs-B&W copies and extreme aspect text strips) and `verify_PMC8978967_fig3_vs_fig4.jpg`.

### L2 Transparency Note (`1`)
- **`PMC8978967` / `10.3389/fimmu.2022.827457`** (*Frontiers in Immunology*, 2022; `plate_19.jpg`): The representative `CD66b` Low/High IHC panels appear identically in main **Figure 3G** (paired with Cleaved Caspase-3) and **Supplementary Figure S4A** (`Image_4.tif`, paired with PD1). XML caption verification confirms S4A explicitly describes *consecutive sections from the same `n = 57` UCB cohort*. Classified as **legitimate reference reuse / minor L2 transparency note** (S4A caption does not explicitly cross-reference Fig 3G), **NOT L1**.

### Rejected Benign False Positives (`43`)
- World map / bibliometric templates (`plate_01`, `plate_20`, `plate_25`)
- 2×2 & 3×3 AI confusion matrices (`plate_02`, `plate_03`, `plate_08`, `plate_10`, `extra_05`)
- Bar / stacked percentage charts (`plate_05`, `plate_07`, `plate_31`, `extra_01`, `extra_02`, `extra_03`, `extra_06`, `extra_09`, `extra_11`)
- Taylor & Francis `_OC` vs `_PB` color/B&W archive copies (`plate_11..16`, `plate_18`)
- Repeated text labels (`plate_17`, `plate_21`, `plate_22`, `plate_30`, `plate_32`, `extra_12`)
- Raw-vs-segmented MRI/CT AI workflow diagrams & dual-phase CT (`plate_23`, `plate_24`, `plate_26`, `plate_27`, `plate_29`)
- Plot sub-panel / network diagram / schematic cartoon / same-fig fluorescence merge (`plate_28`, `extra_04`, `extra_07`, `extra_08`)
- Unrelated assay grid borders & distinct cell-line wound-healing guides (`plate_04`, `plate_06`, `extra_10`)
- Decorative journal graphic (`plate_09`)

## 4. Live Crossref / EuropePMC Errata & Retractions Check

Among the `22` unique candidate DOIs in the main plates, **4** already have published corrections/errata:
- `10.1016/j.cell.2020.04.045` → Erratum `10.1016/j.cell.2020.08.029`
- `10.1038/s41551-021-00704-1` → Correction `10.1038/s41551-021-00787-w`
- `10.1186/s13046-023-02757-3` → Correction `10.1186/s13046-025-03615-0`
- `10.1186/s13046-023-02764-4` → Correction `10.1186/s13046-025-03373-z`

## 5. Hygiene & Deliverables
- Zero original PDFs synced locally.
- Zero PII/hostnames/ports/home paths in deliverables.
- All outputs stored in `tianxin_lin/images/` (`summary.json`, `image_verdicts.json`, `report.md`, `plates/`).
