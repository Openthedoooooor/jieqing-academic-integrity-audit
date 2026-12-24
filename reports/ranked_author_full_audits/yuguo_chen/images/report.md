# Full-Career Legal OA Image Forensics Audit — Yuguo Chen (陈玉国)

- **Affiliation**: Qilu Hospital of Shandong University (山东大学齐鲁医院)
- **Audit Scope**: Strictly legal OA (`pmc-oa-opendata` AWS S3 + direct HTTP-200 Crossref OA PDFs); zero paywall/403/CAPTCHA bypass.
- **Audit Date**: 2026-12-24
- **Seed DOI**: `10.2147/jir.s179814` (`PMC6239100`, PMID `30519072`, *Journal of Inflammation Research* 2018)

---

## 1. Executive Summary

| Metric | Value |
|---|---|
| Total PubMed records queried (Shandong/Qilu `Yuguo Chen`) | `329` |
| Strictly confirmed Qilu Hospital `Yuguo Chen` | **`279`** (`50` homonyms purged) |
| Confirmed papers with PMCID (`2014–2026`) | **`158`** (`80` last, `77` middle, `1` first) |
| Legal OA papers indexed (S3 native + PDF fallback) | **`137`** (`771` valid figures / `792` collected) |
| Automated RootSIFT+RANSAC comparisons | `771` self + `2,570` intra-paper + `1,500` cross-paper |
| Raw automated candidates (`IoA < 0.35` self-suppressed) | `272` (`150` intra-fig, `108` intra-paper, `14` cross-paper) |
| Non-seed Inferno diffmap plates visually inspected | **`22`** (`22/22` benign CV FPs -> `0` new L1 hits at whole-fig res) |
| **Re-verified Unretracted Seed `L1` Violation** | **`1`** (`10.2147/jir.s179814` / `PMC6239100`, **ZERO** notices) |
| Existing Journal Notices (FP-8/FP-9 segregated) | `1` Retraction, `1` EOC, `4` Errata/Corrigenda, `2` Notice Articles |

---

## 2. Directly Re-Verified `L1` Violation (Seed Paper, Unretracted & Uncorrected)

- **Paper**: *The upregulated scavenger receptor CD36 is associated with the progression of nontarget lesions after stent implantation in atherosclerotic rabbits* (*Journal of Inflammation Research*, 2018)
- **Identifiers**: DOI `10.2147/jir.s179814` | PMID `30519072` | PMCID `PMC6239100`
- **Role**: **Last / senior author** (`Yuguo Chen`)
- **Live Notice Check (FP-8/FP-9)**: **NO retraction, NO expression of concern, NO erratum/corrigendum** on PubMed or Crossref as of 2026-12-24.
- **Finding**: **Cross-figure IHC panel reuse with zoom, slight rotation, cropping, and color/white-balance adjustment**:
  - **Panel A**: `Fig 5C` (labeled `TNF-α`, B group)
  - **Panel B**: `Fig 6C` (labeled `CD36`, B group)
  - **Quantitative Registration** (lossless native PDF PNGs: `1876×1636` & `1963×1485`):
    - RootSIFT ratio matches: **`773`**
    - RANSAC geometric inliers: **`202`** (`mode = orig`)
    - Scale factor: **`1.464×`**, rotation: **`3.2°`**, overlap: **`45.0%`**
  - **Visual Verification**: Cyan/Red overlay and 4× Inferno diffmap confirm pixel-for-pixel locking of individual blue nuclei, wavy elastic lamina folds, and lumen debris across two *different* antibody stains (`TNF-α` vs `CD36`). In addition, a thin vertical sliver of the adjacent `A2 group` panel remains visible on the left border of `Fig 6C` (`B group`).
  - **Negative Control Inside Same Paper**: `Fig 5B (MMP-9, A1 group)` vs `Fig 5C (TNF-α, A1 group)` tested negative (`2` inliers across `orig`/`hflip`/`vflip`, `raw_ncc = -0.0073` to `-0.0810`), confirming **not** a duplicate.
- **Evidence Plates**:
  - [seed_verified_5C_B_vs_6C_B.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yuguo_chen/images/plates/seed_verified_5C_B_vs_6C_B.jpg)
  - [seed_fig5_ihc_wb_hires.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yuguo_chen/images/plates/seed_fig5_ihc_wb_hires.jpg)
  - [seed_fig6_wb_ihc_hires.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yuguo_chen/images/plates/seed_fig6_wb_ihc_hires.jpg)
  - [seed_PMC6239100_all6_figs.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yuguo_chen/images/plates/seed_PMC6239100_all6_figs.jpg)

---

## 3. Live PubMed / Crossref Notice Sweep (FP-8 & FP-9, All 158 PMCIDs)

| PMCID | DOI | Year | Journal | Notice Type | Notice DOI / Date |
|---|---|---|---|---|---|
| `PMC8437590` | `10.1155/2021/3309944` | 2021 | *Oxid Med Cell Longev* | **Retraction** | `10.1155/2024/9869057` (`2024-01-09`) |
| `PMC4726758` | `10.1371/journal.pone.0147322` | 2016 | *PLoS One* | **Expression of Concern** | `10.1371/journal.pone.0353814` (`2026-07-15`) |
| `PMC11808051` | `10.2147/jir.s485163` | 2025 | *J Inflamm Res* | Erratum | `10.2147/JIR.S545659` (`2025-07-18`) |
| `PMC9126264` | `10.1161/atvbaha.121.317204` | 2022 | *Arterioscler Thromb Vasc Biol* | Correction | `10.1161/atv.0000000000000156` (`2022-07-27`) |
| `PMC8349981` | `10.3389/fcvm.2021.645867` | 2021 | *Front Cardiovasc Med* | Corrigendum | `10.3389/fcvm.2021.784904` (`2021-10-29`) |
| `PMC10913662` | `10.1186/s12909-024-05226-3` | 2024 | *BMC Med Educ* | Erratum | `10.1186/s12909-024-05387-1` (`2024-04-17`) |

*(Note: `PMC8589771` and `PMC11025168` are the published Erratum notice articles themselves.)*

---

## 4. Visual Inspection of Full-Career Top Candidates (`22/22` Benign CV FPs)

All `22` compact Inferno diffmap plates (`plate_01..22`) spanning the top cross-paper hits (excluding publisher page-1 logos), priority notice papers (`PMC4726758`, `PMC11808051`), `self_hflip` hits (`PMC4726758`, `PMC4838626`), and top intra-paper hits (excluding `_OC`/`_PB` color/BW duplicate renders) were inspected directly via `read_file`:
- **Cross-paper (`plate_01–03`)**: CONSORT flowchart box templates and RevMan meta-analysis forest-plot summary text (`BENIGN_FP`).
- **Immunofluorescence (`plate_04`, `PMC11808051`)**: Visually distinct cells (`MR-1 siRNA` vs `ROCK1 siRNA`); automated match triggered by panel grid/frame (`BENIGN_FP`).
- **Bar-chart / Axis / Text / Schematic Templates (`plate_05–18`, `plate_22`)**: Repeated axis titles, immune-cell tick labels, contrast-agent headers, meta-analysis shared study rows, and graphical summary icons (`BENIGN_FP`).
- **Checkerboard `self_hflip` (`plate_19–21`)**: Symmetric bar-fill hatch patterns (`PMC4726758` g004, `PMC4838626` g001 & g008) (`BENIGN_FP`).

---

## 5. Honest Methodological Caveat

Whole-figure `RootSIFT` (`MAX_KPS=2500`, similarity RANSAC) **missed** the zoomed (`1.464×`), re-white-balanced sub-panel IHC duplication inside `PMC6239100` (`Fig 5C B` vs `Fig 6C B`), which was only confirmed after **lossless PDF sub-panel extraction and dedicated panel-to-panel RootSIFT registration**. Therefore:
1. The `136` non-seed OA papers are **strictly reported as `0` confirmed new `L1` hits at whole-figure screening resolution**, **not** as proof of zero sub-panel duplication career-wide.
2. Any follow-up deep audit should prioritize **atomic sub-panel extraction** on Yuguo Chen's **pre-Proofig (`2014–2020`) wet-lab papers** (especially `PMC4726758` [2026 EOC] and last-author *Oncotarget* / *JCMM* / *Front Pharmacol* papers).
