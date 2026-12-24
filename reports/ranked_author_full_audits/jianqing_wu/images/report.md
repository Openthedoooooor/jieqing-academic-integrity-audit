# Modality 3 Legal OA Image Forensics Report — Rank 109: Jianqing Wu (`吴剑卿`)

- **Institution**: Jiangsu Province Hospital (First Affiliated Hospital of Nanjing Medical University)
- **Identifiers**: ORCID `0000-0003-0030-201X` | OpenAlex `A5101646809`
- **Seeds**: `10.1038/s41419-019-1519-z` (`PMC6433914`, image seed) | `10.1038/s41467-025-56002-w` (`PMC11729894`, Excel seed)
- **Audit Scope**: Full-career legal OA image forensics via AWS S3 `pmc-oa-opendata`, 2-stage CV (SIFT + RANSAC + Bio-HP-NCC + cross-paper dHash), native-PDF DPI extraction, and mandatory local high-resolution `read_file` visual gate.

## 1. Exact Clean Denominators
| Metric | Count |
|---|---:|
| EuropePMC / OA records checked | 520 |
| Homonyms / non-matching affiliations rejected | 241 |
| Strict disambiguated OA PMCIDs (ORCID + full name `Jianqing Wu` + seeds) | 59 |
| **Strict disambiguated OA original research papers** | **58** (31 pre-2022, 27 in 2022–2026; 56/58 last/co-senior) |
| **AWS S3 legal OA figure harvest success** | **58 / 58 (100.0%)** |
| Total S3 OA figures harvested | 324 |
| Readable figures screened | 280 |
| Sub-panels segmented & dHashed | 1,598 |

## 2. Priority Seed Re-Verification (CONFIRMED L1)
- **`PMC6433914` (`10.1038/s41419-019-1519-z`, *Cell Death & Disease*, 2019 — LAST author 12/12)**
  - **Prior record**: `WAVE5_L1_003` / `ADV-6`
  - **Native PDF re-verification**: Page 5 native JPEG (`1600×1694`) vs Page 9 native JPEG (`1800×2093`): **`inliers = 331`, `NCC = 0.9452`, `HP-NCC = 0.9266`, `scale = 0.784`**.
  - **Panels**: `Fig. 2C` (`A549 shNC` Transwell migration) vs `Fig. 6C` panel `d` (`A549 shTAZ-pEX3-AREG` Transwell migration).
  - **Visual gate**: Confirmed pixel-for-pixel crystal-violet cell and membrane-pore overlap across independent conditions, with separate upright `200 µm` scale bars stamped at bottom-right in both panels.
  - **Live status**: **UNRETRACTED** (Crossref `update-to: None`, `updated-by: None`; EuropePMC `errata: None`).
  - **Evidence plate**: `plates/SEED_NATIVE_PDF_PMC6433914_Fig2C_vs_Fig6C.jpg`.

## 3. Full-Career OA Screen Findings (Net-New: **0** L1)
- **Automated Stage 1–2 CV alerts**: `12` `INTRA_PAPER_CROSS_FIG`, `174` `INTRA_FIG_SUBPANEL` (`13` photo-like after white-fraction filtering), `282` cross-paper `dHash <= 9` candidates (**`0`** SIFT-verified cross-paper hits).
- **Net-new confirmed L1 raster duplications**: **`0 / 57` (`100.0%` CLEAN excluding the re-verified seed `PMC6433914`)**.
- **Qualified L3 Note (`PMC7185122`, `10.18632/aging.102978`, *Aging* 2020 — LAST author 10/10)**:
  - `Fig. 5D` vs `Fig. 6H` Transwell **micrographs are visually distinct fields**; however, the accompanying bar-chart quantification raster for the 3 overlapping conditions (`TGF-β/Klotho`: `-/-`, `+/-`, `+/+`) is pixel-identical (`inliers=30`, `NCC=0.8773`, `HP-NCC=0.614`). Live Crossref shows `updated-by: None`. Conservatively classified as **`L3` undisclosed shared-control note** (NOT elevated to `L1` image duplication).
  - Plates: `plates/xfig_04_PMC7185122_in30_hp61.jpg`, `plates/CHECK_PMC7185122_Fig5D_vs_Fig6H.jpg`.
- **Rejected Benign FPs** (verified visually):
  - `PMC6000372`: identical x-axis label (`"blank group"`)
  - `PMC3578855`: distinct line plots sharing x-axis ticks `0..1280`
  - `PMC3897621`: identical table footnote text
  - `PMC12240633`: identical y-axis label (`"CCSP protein level"`)
  - `PMC5928763` (4 pairs): identical bar-chart legend boxes (`Control / NC / CD40L-WT / CD40L-M`)
  - `PMC12417683` (3 pairs): plot cross marker `+` icons
  - `PMC9039064`: fluorescence single-channel (`Shank1`) vs `Merge`
  - `PMC11715544`: distinct ROC curves (`AUC 0.881` vs `0.828`) sharing axes
  - `PMC6843868`: distinct KM survival curves (`hsa-mir-375` vs `hsa-mir-584`) sharing axes

## 4. Hygiene & Cleanup
- Local visual gate executed on all shortlisted plates via `read_file` (`MediaResolution="high"`).
- `0` server home-path leaks and `0` raw email addresses across all synced JSON/MD deliverables.
- Bulky temporary files (`raw_figs/`, `pdfs/`, `xmls/`) removed from R2.
