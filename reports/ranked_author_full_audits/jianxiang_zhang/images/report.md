# Modality 3 Legal OA Image Forensics Report — Rank 110: Jianxiang Zhang (张建祥)

- **PI / Institution**: Jianxiang Zhang (`张建祥`), Third Military Medical University / Army Medical University
- **Anchors**: ORCID `0000-0002-0984-2947` | OpenAlex `A5100781833`
- **Seed DOIs**: `10.1038/s41467-022-34878-2` (`PMC9684510`, 2022) · `10.1038/s41467-025-62248-1` (`PMC12297473`, 2025)
- **Conclusion**: **CLEAN (`44/44 = 100.0%` harvested OA papers, `0` confirmed L1, `0` confirmed L2)**

## Exact Denominators
| Stage | Count | Notes |
|---|---:|---|
| Disambiguated works (EuropePMC ORCID + AMU) | 117 | 4 homonyms rejected |
| OA works with PMCID | 51 | 23 corr/last, 7 first, 21 middle (2009–2026) |
| Harvested OA papers (AWS S3 `pmc-oa-opendata`) | **44** | 7 S3 entries had no valid standalone/PDF raster figures |
| Total native-DPI figures screened | **351** | `0` exact SHA-256 byte-identical duplicate groups |
| 2-stage CV raw / dedup candidates | 206 / 184 | 38 with `HP-NCC >= 0.90`, 68 with `HP-NCC >= 0.85` |
| Comparison plates rendered & visually inspected (`read_file` high-res) | **36 / 36** | All 36 confirmed benign FP traps |

## Seed Paper Live Crossref Status
- `10.1038/s41467-022-34878-2` (`PMC9684510`, PMID `36418325`, 2022, 9 figs): Crossref HTTP `200`, `updated-by: []` (**unretracted, no erratum/corrigendum**). Plate #17 visually inspected — blank gray frame/scalebar alignment only; distinct placenta fluorescence silhouettes.
- `10.1038/s41467-025-62248-1` (`PMC12297473`, PMID `40715133`, 2025, 9 figs): Crossref HTTP `200`, `updated-by: []` (**unretracted, no erratum/corrigendum**). Clean in CV screening.

## Visual Gate Breakdown (36/36 Benign FP Traps)
- Repeated chart legends / x-axis tick labels: `10` plates (`#02, #03, #05, #08, #14, #19, #22, #23, #28` + banner logo `#21`)
- Graphical abstracts / 3D nanoparticle & pathway schematics / chemical rings: `15` plates (`#01, #04, #07, #10, #11, #12, #15, #18, #24, #26, #29, #31, #32, #34, #36`)
- Confocal split-channel / Merge / grid border shifts (distinct biological fields): `10` plates (`#06, #13, #16, #17, #20, #25, #27, #30, #33, #35`)
- scRNA-seq UMAP shared cell-embedding coordinates: `1` plate (`#09`)

*(Counts sum to 36 distinct plates with zero confirmed cross-condition raster duplications.)*

## Hygiene Confirmation
- Legal OA harvest only (AWS S3 `pmc-oa-opendata`, zero Cloudflare/CAPTCHA bypass).
- Zero server home-directory path leaks and zero raw email addresses across all synced JSON/MD deliverables.
- Bulky temporary image directories cleaned on R2 after syncing compact plates and reports.
