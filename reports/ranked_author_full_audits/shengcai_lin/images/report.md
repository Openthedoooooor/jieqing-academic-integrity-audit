# Full-Career Legal OA Image Forensics Audit — Sheng-Cai Lin (林圣彩)

- **Author:** Sheng-Cai Lin (林圣彩) — ORCID `0000-0003-1993-8376`
- **Institution:** State Key Laboratory of Cellular Stress Biology, School of Life Sciences, Xiamen University (厦门大学生命科学学院) / HKUST / early UCSD & UT Southwestern
- **Career Span Audited:** 1990-2026
- **Date (UTC):** 2026-12-24
- **Legal OA Compliance:** Strictly AWS S3 `pmc-oa-opendata` public HTTPS bucket + direct HTTP-200 OA publisher PDFs. Zero paywall/403/Cloudflare bypass.

## 1. Coverage & Disambiguation Summary

| Metric | Count |
| --- | ---: |
| `career_total` (strictly disambiguated Sheng-Cai Lin) | **131** |
| Author roles (`last/senior` / `first` / `middle`) | 66 / 7 / 58 |
| Rejected homonyms (incl. 14 XMU Chemistry `Shui-Chao Lin`) | **167** |
| `pmcid_count` | **50** |
| Legal OA papers harvested (`10` native S3 figure sets + `20` PDFs) | **30** |
| `oa_image_papers_scanned` | **30** |
| Raw images extracted -> atomic sub-panels screened | 522 -> **1722** |
| Valid RootSIFT sub-panels | 1689 |
| Geometric pairs verified (`exact_sha` / `cross top-K` / `intra`) | 8001 (1 / 2000 / 6000) |
| Total geometric hits (`cross` / `intra`) | 323 (2 / 321) |
| `unverifiable_paywalled` | **101** |
| Retracted papers | **0** |
| Already-corrected papers (`ErratumIn`, logged under FP-9) | **6** |
| **Confirmed visual duplications / splices (0% FP)** | **0** |
| Cross-paper genuine duplications | **0** |
| Compact 300-DPI Inferno plates visually inspected | **28** (`1.57 MB` total) |

> **Disambiguation note:** Initial PubMed query for `"Lin SC"[au] AND Xiamen[ad]` returned unrelated Xiamen University Chemistry/Physical Chemistry papers by **Shui-Chao Lin** (e.g., `PMC5699068` Ag180 nanocluster, `PMC8618344` fullerenes). Strict exact-name / ORCID / biology-OpenAlex verification purged **167** homonyms and non-matches (including all 14 `Shui-Chao Lin` papers and 2 `Shu-Yong Lin`-only papers).

## 2. Screening Pipeline & False-Positive Enforcement

1. **Legal OA Harvest:** Retrieved `10` native high-resolution figure sets directly from the public AWS S3 `pmc-oa-opendata` bucket (including *Nature* 2017 `PMC5544942`, *Cell Metab* 2019 `PMC6720459`, *Nature* 2025 `PMC12222023`, *Nat Metab* 2025 `PMC12638257`, and *Life Metab* 2026 `PMC13591641`) plus `20` direct HTTP-200 OA PDFs.
2. **Atomic Sub-Panel Extraction:** Lossless embedded raster extraction (`pymupdf`) + native S3 figures with recursive white/black gutter compound sub-panel splitting yielded **1722** atomic sub-panels across **30** OA papers.
3. **Geometric Verification:** Exact pixel SHA-256 + mean-RootSIFT BoVW/cosine top-K cross-paper retrieval (`K = 2,000`) + intra-paper matching with self-overlap suppression (`IoA >= 0.35`). Verified **8001** pairs using `RootSIFT + RANSAC` (`orig`, `hflip`, `rot90`, `rot180`, `rot270`) + Pearson NCC + high-pass residual NCC.
4. **Mandatory Visual Inspection:** Rendered **28** compact 300-DPI side-by-side plates with Inferno `|A-warp(B)| × 3` diffmaps (`1.57 MB` total) covering both cross-paper hits, non-`orig` orientations, and highest-scoring intra-paper hits. Every single plate was visually inspected directly.

## 3. Final Verdict & Plate-by-Plate Visual Verdicts

**Verdict: `NO_CONFIRMED_IMAGE_DUPLICATIONS_IN_LEGAL_OA_CORPUS` (0 confirmed duplications, 0% FP).**

| Plate | Scope | Mode | Comparison | Inliers | NCC | HP_NCC | Verdict | Visual Inspection Note |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
| `C01` | `cross` | `hflip` | `PMC3498349` vs `PMC4559813` | 10 | 0.8308 | 0.6842 | `ACQUITTED_FP8` | Cross-paper match on panel letter 'A' only (hflip orientation); no biological image overlap. |
| `C02` | `cross` | `orig` | `PMC4559813` vs `PMC8115481` | 10 | 0.7248 | 0.4099 | `ACQUITTED_FP8` | Cross-paper match on white background and text label fragments ('Input' vs 'cient'). |
| `C03` | `intra` | `rot270` | `PMC4559813` vs `PMC4559813` | 118 | 0.8614 | 0.7962 | `ACQUITTED_FP8` | Repeated Western-blot row text label column (1% O2 / IB: HIF1alpha / HIF2alpha / RHOBTB3). |
| `C04` | `intra` | `rot90` | `PMC5544942` vs `PMC5544942` | 165 | 0.8655 | 0.7311 | `ACQUITTED_FP8` | Repeated Western-blot row text label column (HA-ALDOA / Glc (mM) / p-AMPKalpha / AMPKalpha / p-ACC / ACC). |
| `C05` | `intra` | `rot90` | `PMC3411167` vs `PMC3411167` | 145 | 0.9053 | 0.6682 | `ACQUITTED_FP8` | Distinct immunofluorescence cells (Axin/KIF3A/TNKS vs Axin/KIF3A/TGN38) sharing column layout and arrows. |
| `C06` | `intra` | `rot270` | `PMC4559813` vs `PMC4559813` | 72 | 0.8368 | 0.7409 | `ACQUITTED_FP8` | Matched 'HEK293T' label and box borders; blot backgrounds and band shapes are clearly distinct. |
| `C07` | `intra` | `rot90` | `PMC4559813` vs `PMC4559813` | 40 | 0.8440 | 0.8320 | `ACQUITTED_FP8` | Matched 'HEK293T' label and white border; 8-lane bright blot vs 4-lane alternating blot. |
| `C08` | `intra` | `rot270` | `PMC3411167` vs `PMC3411167` | 51 | 0.8779 | 0.7428 | `ACQUITTED_FP8` | Distinct GLUT4 fluorescence cells (Basal vs Insulin) sharing 6-row grid template and scale bars. |
| `C09` | `intra` | `rot270` | `PMC5544942` vs `PMC5544942` | 31 | 0.8496 | 0.8692 | `ACQUITTED_FP8` | Distinct WT/LAMTOR1-/- MEF Western-blot panels sharing grid template and lane labels (25 3 0); Inferno diffmap confirms independent bands across all rows. |
| `C10` | `intra` | `rot270` | `PMC5544942` vs `PMC5544942` | 71 | 0.8215 | 0.7240 | `ACQUITTED_FP8` | Distinct HEK293T Western blots (ACC+PHGDH vs ACC+HA(FBP1)) sharing frame and text labels. |
| `C11` | `intra` | `rot270` | `PMC9054788` vs `PMC9054788` | 17 | 0.9945 | 0.8744 | `ACQUITTED_FP8` | Matched text label 'MDK' only. |
| `C12` | `intra` | `rot90` | `PMC9054788` vs `PMC9054788` | 56 | 0.8405 | 0.7136 | `ACQUITTED_FP8` | Matched text labels 'MDK' and 'beta-actin' only. |
| `C13` | `intra` | `rot270` | `PMC5544942` vs `PMC5544942` | 62 | 0.8134 | 0.7010 | `ACQUITTED_FP8` | Distinct experiments (PFK1-KD-MEFs vs TPI-KD-MEFs) sharing identical 11-metabolite header template; Inferno diffmap confirms completely different band patterns across all 4 rows. |
| `C14` | `intra` | `rot90` | `PMC4559813` vs `PMC4559813` | 65 | 0.7314 | 0.7418 | `ACQUITTED_FP8` | Matched 'HEK293T' label and box border; distinct 6-lane vs 4-lane inverted blots. |
| `C15` | `intra` | `rot90` | `PMC9054788` vs `PMC9054788` | 40 | 0.8372 | 0.7254 | `ACQUITTED_FP8` | Matched text label 'p-AMPK' only. |
| `C16` | `intra` | `rot270` | `PMC5544942` vs `PMC5544942` | 79 | 0.7837 | 0.6436 | `ACQUITTED_FP8` | Distinct FBP1 (25/0) vs PFKP (25/3) p-AMPKalpha blots sharing header template. |
| `C17` | `intra` | `orig` | `PMC7849727` vs `PMC7849727` | 248 | 0.9854 | 0.9770 | `ACQUITTED_FP8` | Color online (OC) vs grayscale print (PB) publisher copies of the same graphical abstract cartoon (SRC->LPIN1). |
| `C18` | `intra` | `orig` | `PMC8891018` vs `PMC8891018` | 53 | 0.9981 | 0.9866 | `ACQUITTED_FP8` | Publisher red sidebar banner ('nature portfolio | reporting summary') repeated across reporting-summary pages. |
| `C19` | `intra` | `orig` | `PMC13591641` vs `PMC13591641` | 130 | 0.9198 | 0.8614 | `ACQUITTED_FP8` | Repeated chart legend (WT+Vehicle / WT+1 g/L LCA / a-LKO+Vehicle / a-LKO+1 g/L LCA) across panels l and m. |
| `C20` | `intra` | `orig` | `PMC8891018` vs `PMC8891018` | 51 | 0.9981 | 0.9746 | `ACQUITTED_FP8` | Publisher red sidebar banner ('nature portfolio | reporting summary') repeated across reporting-summary pages. |
| `C21` | `intra` | `orig` | `PMC3411167` vs `PMC3411167` | 52 | 0.9950 | 0.9495 | `ACQUITTED_FP8` | Matched text labels 'Basal / Insulin' only. |
| `C22` | `intra` | `orig` | `PMC3411167` vs `PMC3411167` | 106 | 0.9555 | 0.8269 | `ACQUITTED_FP8` | Matched text labels 'IB: anti-GST / anti-His' only. |
| `C23` | `intra` | `orig` | `PMC6720459` vs `PMC6720459` | 172 | 0.8755 | 0.7994 | `ACQUITTED_FP8` | Mechanistic schematic cartoon (+Glc +Ca2+ vs -Glc +Ca2+ TRPV/Aldolase/V-ATPase/AMPK model diagram). |
| `C24` | `intra` | `orig` | `PMC4559813` vs `PMC4559813` | 52 | 0.9653 | 0.9078 | `ACQUITTED_FP8` | Matched text label 'MYC (VHL)' only. |
| `C25` | `intra` | `orig` | `PMC4559813` vs `PMC4559813` | 44 | 0.9703 | 0.9213 | `ACQUITTED_FP8` | Matched text label 'MYC (HIF1alpha)' only. |
| `C26` | `intra` | `orig` | `PMC8891018` vs `PMC8891018` | 50 | 0.9974 | 0.8673 | `ACQUITTED_FP8` | Publisher red sidebar banner ('nature portfolio | reporting summary') repeated across reporting-summary pages. |
| `C27` | `intra` | `orig` | `PMC4559813` vs `PMC4559813` | 50 | 0.9786 | 0.8695 | `ACQUITTED_FP8` | Matched text label 'MYC (VHL)' only. |
| `C28` | `intra` | `orig` | `PMC3498349` vs `PMC3498349` | 79 | 0.9314 | 0.8096 | `ACQUITTED_FP8` | Matched text labels 'Myc-PLK1 / IB: anti-HA / anti-Myc' only. |

## 4. Existing Journal Errata / Corrections (FP-9 Separate Log)

**0** retracted papers were found in the disambiguated 131-paper corpus. **6** papers carry existing `ErratumIn` notices:

| PMID | PMCID | Year | Journal | Author Role | Title |
| --- | --- | ---: | --- | --- | --- |
| `18398510` | `PMC2289794` | 2008 | *J Clin Invest* | middle/co-author | Impaired microRNA processing causes corpus luteum insufficiency and inferti |
| `19731416` | `—` | 2009 | *Nat Cell Biol* | last/senior | Axin determines cell fate by controlling the p53 activation threshold after |
| `22539723` | `—` | 2012 | *Science* | last/senior | GSK3-TIP60-ULK1 signaling pathway links growth factor deprivation to autoph |
| `31204282` | `PMC6720459` | 2019 | *Cell Metab* | last/senior | Transient Receptor Potential V Channels Are Essential for Glucose Sensing b |
| `39872013` | `PMC11749110` | 2023 | *Life Metab* | last/senior | Hierarchical inhibition of mTORC1 by glucose starvation-triggered AXIN lyso |
| `39695227` | `PMC12222012` | 2025 | *Nature* | last/senior | Lithocholic acid phenocopies anti-ageing effects of calorie restriction. |

## 5. Limitations

- **101** papers (`77.1%` of the 131-paper disambiguated career corpus) were paywalled or lacked legally downloadable OA PDFs/figures (including 21 older/embargoed PMCIDs returning HTTP 403) and are recorded as `unverifiable_paywalled`.
- Zero owner PII, SSH details, local server paths, or raw PDFs are stored in this deliverable directory.
