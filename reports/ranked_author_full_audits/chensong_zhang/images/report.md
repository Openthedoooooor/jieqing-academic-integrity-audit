# Modality 3: Legal OA Image Forensics — Chen-Song Zhang (张宸崧, Rank 68)

- **Author:** Chen-Song Zhang (张宸崧) — ORCID `0000-0001-5218-0101` | OpenAlex `A5071503471`
- **Institution:** School of Life Sciences, Xiamen University (厦门大学生命科学学院)
- **Career Span:** 2012–2026
- **Date (UTC):** 2026-12-24
- **Legal OA Compliance:** Strictly AWS S3 `pmc-oa-opendata` public HTTPS bucket + direct HTTP-200 OA publisher PDFs. Zero paywall/403/Cloudflare bypass.
- **Overlap Tagging:** Every scanned paper and evidence plate is tagged with `shared_with_shengcai_lin` and `author_role`.

## 1. Exact Clean Denominators & Disambiguation

| Metric | Count |
| --- | ---: |
| Total disambiguated records (ORCID + EuropePMC + PubMed) | **60** |
| Peer-reviewed PubMed articles / preprints & abstracts | 48 / 12 |
| Peer-reviewed author roles (`first` / `co_first` / `last_senior` / `middle_coauthor`) | 11 / 1 / 1 / 35 |
| `shared_with_shengcai_lin` (`True` / `False`) across all 60 records | 40 / 20 |
| `pmcid_count` | 30 |
| Legal OA papers harvested & scanned (`24` S3 figs + `1` S3 PDF + `6` OA PDFs) | **31** |
| Scanned OA papers `shared_with_shengcai_lin` (`True` / `False`) | 20 / 11 |
| OA papers with zero extractable figures | **0** |
| `unverifiable_paywalled` | **29** |
| Raw images extracted → atomic sub-panels screened | 407 → **2314** |
| Valid RootSIFT sub-panels | 2241 |
| Pairs verified geometrically (`exact_sha` / `cross top-K` / `intra`) | **10501** (7 / 2500 / 8000) |
| Geometric hits (`cross` / `intra`) | 682 (4 / 678) |
| Compact 300-DPI Inferno plates visually inspected (`read_file` high) | **32** (`2.529 MB`) |
| Full native-DPI raw figures additionally deep-verified | **2** (`ncomms10879-f6.jpg`, `cr201590f2.jpg`) |
| Retracted papers | **0** |
| Already-corrected papers (`ErratumIn`, FP-9 separate log) | **4** (all `shared_with_shengcai_lin=True`) |
| **Confirmed image duplications / splices (0% FP)** | **0** |

## 2. Final Verdict

**`NO_CONFIRMED_IMAGE_DUPLICATIONS_IN_LEGAL_OA_CORPUS`** — 0 confirmed intra-paper or cross-paper duplications, 0 confirmed splices, 0 unresolved suspects after full `read_file` (`MediaResolution="high"`) visual inspection of all 32 evidence plates plus native-DPI verification of `PMC4802042` Fig. 6 (`ncomms10879-f6.jpg`) and `PMC4559813` Fig. 2 (`cr201590f2.jpg`).

## 3. Plate-by-Plate Visual Inspection Log (32 / 32 Plates)

| CID | Scope | Mode | Paper A (Role / SCL) vs Paper B (Role / SCL) | Inliers | NCC | HP_NCC | Verdict | Visual Inspection Note |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
| `C01` | `intra` | `orig` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 999 | 1.0 | 1.0 | `ACQUITTED_FP8` | PDF alpha-mask text/symbol overlay layer (two horizontal minus bars) from Research Square preprint PDF. |
| `C02` | `intra` | `orig` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 115 | 1.0 | 1.0 | `ACQUITTED_FP8` | PDF alpha-mask text overlay layer ('Flag-CAD / 5-FU') from Research Square preprint PDF. |
| `C03` | `intra` | `orig` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 60 | 1.0 | 1.0 | `ACQUITTED_FP8` | PDF alpha-mask text overlay layer ('Mr (kDa)') from Research Square preprint PDF. |
| `C04` | `intra` | `orig` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 38 | 1.0 | 1.0 | `ACQUITTED_FP8` | PDF alpha-mask symbol overlay layer ('+ + +' and dose triangle) from Research Square preprint PDF. |
| `C05` | `intra` | `orig` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 19 | 1.0 | 1.0 | `ACQUITTED_FP8` | PDF alpha-mask symbol overlay layer ('+ / -') from Research Square preprint PDF. |
| `C06` | `intra` | `orig` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 19 | 1.0 | 1.0 | `ACQUITTED_FP8` | PDF alpha-mask text overlay layer ('37') from Research Square preprint PDF. |
| `C07` | `intra` | `orig` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 13 | 1.0 | 1.0 | `ACQUITTED_FP8` | PDF alpha-mask symbol overlay layer ('- - -' and dose triangle) from Research Square preprint PDF. |
| `C08` | `cross` | `orig` | `PMC12690099` (middle_coauthor/SCL=Y) vs `10_1101_2024_12_16_628539` (unknown/SCL=N) | 281 | 0.9939 | 0.9675 | `ACQUITTED_FP8` | Same-study preprint/published pair: PMC12690099 (Cell Res 2025 Fig 3) vs its own 2024 bioRxiv preprint (10.1101/2024.12.16.628539). |
| `C09` | `cross` | `orig` | `PMC12690099` (middle_coauthor/SCL=Y) vs `10_1101_2024_12_16_628539` (unknown/SCL=N) | 252 | 0.982 | 0.9624 | `ACQUITTED_FP8` | Same-study preprint/published pair: PMC12690099 (Cell Res 2025 Fig 4) vs its own 2024 bioRxiv preprint (10.1101/2024.12.16.628539). |
| `C10` | `cross` | `orig` | `PMC12690099` (middle_coauthor/SCL=Y) vs `10_1101_2024_12_16_628539` (unknown/SCL=N) | 193 | 0.9594 | 0.9368 | `ACQUITTED_FP8` | Same-study preprint/published pair: PMC12690099 (Cell Res 2025 Fig 2) vs its own 2024 bioRxiv preprint (10.1101/2024.12.16.628539). |
| `C11` | `cross` | `orig` | `PMC4559813` (first/SCL=Y) vs `PMC5544942` (first/SCL=Y) | 42 | 0.9503 | 0.8448 | `ACQUITTED_FP8` | Cross-paper match strictly on the cell-line text label 'HEK293T'; zero blot/data overlap. |
| `C12` | `intra` | `rot270` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 108 | 0.9644 | 0.9258 | `ACQUITTED_FP8` | Repeated PDF alpha-mask text overlay layer ('cleaved PARP') from Research Square preprint PDF. |
| `C13` | `intra` | `rot270` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 97 | 0.9684 | 0.9356 | `ACQUITTED_FP8` | Repeated PDF alpha-mask text overlay layer ('cleaved PARP') from Research Square preprint PDF. |
| `C14` | `intra` | `rot270` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 99 | 0.9571 | 0.9102 | `ACQUITTED_FP8` | Repeated PDF alpha-mask text overlay layer ('cleaved PARP') from Research Square preprint PDF. |
| `C15` | `intra` | `rot270` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 96 | 0.9641 | 0.9252 | `ACQUITTED_FP8` | Repeated PDF alpha-mask text overlay layer ('cleaved PARP') from Research Square preprint PDF. |
| `C16` | `intra` | `rot270` | `PMC9068507` (first/SCL=Y) vs `PMC9068507` (first/SCL=Y) | 100 | 0.9469 | 0.8946 | `ACQUITTED_FP8` | Repeated Western-blot row text label ('IB: p-p105 [S932] / p105') within PMC9068507 Fig. |
| `C17` | `intra` | `rot270` | `PMC4802042` (middle_coauthor/SCL=Y) vs `PMC4802042` (middle_coauthor/SCL=Y) | 126 | 0.8631 | 0.5987 | `ACQUITTED_FP8` | Full native-DPI inspection of ncomms10879-f6.jpg confirms panels a and b are distinct biological Western blots sharing identical 10-lane construct header template (distinct HA breakdown bands at 35-50 kDa and distinct p-JNK/MKP7-CD lane intensities). |
| `C18` | `intra` | `rot270` | `PMC5544942` (first/SCL=Y) vs `PMC5544942` (first/SCL=Y) | 115 | 0.8163 | 0.684 | `ACQUITTED_FP8` | Distinct Glc (mM) 25/0 vs 25/3 p-AMPKalpha Western blots sharing header template; Inferno diffmap shows completely different band intensities across all 4 lanes. |
| `C19` | `intra` | `rot90` | `PMC4559813` (first/SCL=Y) vs `PMC4559813` (first/SCL=Y) | 123 | 0.7173 | 0.6215 | `ACQUITTED_FP8` | Distinct RHOBTB3-/- MEFs blots (HIF2alpha/RHOBTB3/ACTIN vs LIMD1/ACTIN) sharing label template; bright Inferno diffmap confirms distinct bands. |
| `C20` | `intra` | `rot270` | `PMC4802042` (middle_coauthor/SCL=Y) vs `PMC4802042` (middle_coauthor/SCL=Y) | 96 | 0.8762 | 0.6043 | `ACQUITTED_FP8` | Full native-DPI inspection of ncomms10879-f6.jpg confirms panels b and c are distinct biological Western blots sharing identical 10-lane construct header template (distinct HA 35-50 kDa breakdown pattern and distinct p-JNK lane intensities). |
| `C21` | `intra` | `rot270` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 56 | 0.9638 | 0.9238 | `ACQUITTED_FP8` | Repeated PDF alpha-mask text overlay layer ('beta-acti') from Research Square preprint PDF. |
| `C22` | `intra` | `rot270` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 54 | 0.9714 | 0.9423 | `ACQUITTED_FP8` | Repeated PDF alpha-mask text overlay layer ('beta-acti') from Research Square preprint PDF. |
| `C23` | `intra` | `rot270` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 53 | 0.9746 | 0.9489 | `ACQUITTED_FP8` | Repeated PDF alpha-mask text overlay layer ('beta-acti') from Research Square preprint PDF. |
| `C24` | `intra` | `orig` | `PMC9068507` (first/SCL=Y) vs `PMC9068507` (first/SCL=Y) | 139 | 0.9944 | 0.9822 | `ACQUITTED_FP8` | Repeated Western-blot text label ('TNFalpha / IB: p-p105 [S932]') within PMC9068507 Fig. |
| `C25` | `intra` | `orig` | `PMC9068507` (first/SCL=Y) vs `PMC9068507` (first/SCL=Y) | 143 | 0.9688 | 0.9471 | `ACQUITTED_FP8` | Repeated Western-blot text label ('TNFalpha / IB: p-p105 [S932]') within PMC9068507 Fig. |
| `C26` | `intra` | `orig` | `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) vs `10_21203_rs_3_rs_4826976_v1` (unknown/SCL=N) | 131 | 0.9957 | 0.9918 | `ACQUITTED_FP8` | Repeated PDF alpha-mask text label ('Vector / Uridine / dT/dC') from Research Square preprint PDF. |
| `C27` | `intra` | `orig` | `PMC6720459` (middle_coauthor/SCL=Y) vs `PMC6720459` (middle_coauthor/SCL=Y) | 183 | 0.8728 | 0.7886 | `ACQUITTED_FP8` | Mechanistic schematic diagram (+Glc +Ca2+ vs -Glc +Ca2+ TRPV/Aldolase/V-ATPase/AMPK cartoon) in PMC6720459 Fig 7. |
| `C28` | `intra` | `orig` | `PMC9068507` (first/SCL=Y) vs `PMC9068507` (first/SCL=Y) | 124 | 0.9939 | 0.9794 | `ACQUITTED_FP8` | Repeated Western-blot text label ('p105 / P-p65 [S536]') within PMC9068507 Fig. |
| `C29` | `intra` | `orig` | `PMC4559813` (first/SCL=Y) vs `PMC4559813` (first/SCL=Y) | 204 | 0.891 | 0.6621 | `ACQUITTED_FP8` | Full native-DPI inspection of cr201590f2.jpg confirms panels D (siGFP/siRHOBTB3/siPHD2) and H (siGFP/siRHOBTB3/siVHL) are genuinely distinct blots sharing 4-lane layout template (distinct band shapes/tilts in RHOBTB3, PHD2 vs VHL, and ACTIN plus distinct background specks). |
| `C30` | `intra` | `orig` | `PMC9068507` (first/SCL=Y) vs `PMC9068507` (first/SCL=Y) | 120 | 0.9944 | 0.9898 | `ACQUITTED_FP8` | Repeated Western-blot text label ('p105 / P-p65 [S536]') within PMC9068507 Fig. |
| `C31` | `intra` | `orig` | `PMC9068507` (first/SCL=Y) vs `PMC9068507` (first/SCL=Y) | 117 | 0.9989 | 0.9979 | `ACQUITTED_FP8` | Repeated Western-blot text label ('p65 / p-TBK1 [S172]') within PMC9068507 Fig. |
| `C32` | `intra` | `orig` | `PMC9068507` (first/SCL=Y) vs `PMC9068507` (first/SCL=Y) | 131 | 0.9681 | 0.9156 | `ACQUITTED_FP8` | Repeated Western-blot text label ('TNFalpha / IB: p-p105 [S932]') within PMC9068507 Fig. |

## 4. Existing Journal Errata / Corrections (FP-9 Separate Log)

0 retracted papers were found. **4** peer-reviewed papers carry existing `ErratumIn` notices (all 4 co-authored with Sheng-Cai Lin):

| PMID | PMCID | Year | Journal | Author Role | Shared SCL | Title |
| --- | --- | ---: | --- | --- | --- | --- |
| `22539723` | `—` | 2012 | *Science* | `middle_coauthor` | `True` | GSK3-TIP60-ULK1 signaling pathway links growth factor deprivation to autophagy. |
| `31204282` | `PMC6720459` | 2019 | *Cell Metab* | `middle_coauthor` | `True` | Transient Receptor Potential V Channels Are Essential for Glucose Sensing by Ald |
| `39872013` | `PMC11749110` | 2023 | *Life Metab* | `middle_coauthor` | `True` | Hierarchical inhibition of mTORC1 by glucose starvation-triggered AXIN lysosomal |
| `39695227` | `PMC12222012` | 2025 | *Nature* | `middle_coauthor` | `True` | Lithocholic acid phenocopies anti-ageing effects of calorie restriction. |

## 5. Scanned Legal OA Corpus (31 Papers)

| Paper ID | Year | Journal | Author Role | Shared SCL | Source | Raw Figs | Sub-Panels |
| --- | ---: | --- | --- | --- | --- | ---: | ---: |
| `PMC4559813` | 2015 | Cell Res | `first` | `True` | `s3_direct_figs` | 7 | 97 |
| `PMC4802042` | 2016 | Nat Commun | `middle_coauthor` | `True` | `s3_direct_figs` | 9 | 51 |
| `PMC5544942` | 2017 | Nature | `first` | `True` | `s3_direct_figs` | 14 | 141 |
| `PMC5953937` | 2018 | Nat Commun | `middle_coauthor` | `True` | `s3_direct_figs` | 7 | 60 |
| `PMC6720459` | 2019 | Cell Metab | `middle_coauthor` | `True` | `s3_direct_figs` | 8 | 36 |
| `PMID32023445` | 2020 | Cell Metab | `first` | `True` | `publisher_oa_pdf` | 2 | 5 |
| `PMC8115481` | 2021 | Cell Res | `middle_coauthor` | `True` | `s3_direct_figs` | 1 | 7 |
| `PMC8528873` | 2021 | Cell Death Dis | `middle_coauthor` | `False` | `s3_direct_figs` | 7 | 82 |
| `PMC8891018` | 2022 | Nature | `middle_coauthor` | `True` | `s3_direct_figs` | 18 | 56 |
| `PMC9054788` | 2022 | Cell Death Dis | `middle_coauthor` | `True` | `s3_direct_figs` | 14 | 180 |
| `PMC9068507` | 2022 | Sci China Life Sci | `first` | `True` | `s3_pdf` | 4 | 180 |
| `PMC9584815` | 2022 | Nat Metab | `first` | `True` | `s3_direct_figs` | 18 | 146 |
| `10_1101_2023_07_20_548338` | 2023 | preprint | `unknown` | `False` | `publisher_oa_pdf` | 5 | 33 |
| `10_1101_2023_12_07_570559` | 2023 | preprint | `unknown` | `False` | `publisher_oa_pdf` | 50 | 58 |
| `PMC10435237` | 2023 | Elife | `middle_coauthor` | `False` | `s3_direct_figs` | 13 | 122 |
| `PMC10577635` | 2023 | EMBO J | `middle_coauthor` | `False` | `s3_direct_figs` | 12 | 123 |
| `PMC10624847` | 2023 | Cell Res | `co_first` | `True` | `s3_direct_figs` | 7 | 18 |
| `PMC11749110` | 2023 | Life Metab | `middle_coauthor` | `True` | `s3_direct_figs` | 4 | 20 |
| `10_1101_2024_12_16_628539` | 2024 | preprint | `unknown` | `False` | `publisher_oa_pdf` | 4 | 4 |
| `10_21203_rs_3_rs_4826976_v1` | 2024 | preprint | `unknown` | `False` | `publisher_oa_pdf` | 111 | 180 |
| `PMC11442470` | 2024 | Cell Res | `middle_coauthor` | `True` | `s3_direct_figs` | 5 | 25 |
| `PMC11464762` | 2024 | Signal Transduct Target Ther | `middle_coauthor` | `False` | `s3_direct_figs` | 7 | 80 |
| `PMC11528062` | 2024 | Cell Res | `last_senior` | `True` | `s3_direct_figs` | 1 | 1 |
| `10_1101_2025_07_21_665892` | 2025 | preprint | `unknown` | `False` | `publisher_oa_pdf` | 5 | 58 |
| `PMC12123037` | 2025 | Nat Commun | `middle_coauthor` | `False` | `s3_direct_figs` | 7 | 83 |
| `PMC12222012` | 2025 | Nature | `middle_coauthor` | `True` | `s3_direct_figs` | 14 | 91 |
| `PMC12222023` | 2025 | Nature | `middle_coauthor` | `True` | `s3_direct_figs` | 19 | 91 |
| `PMC12638257` | 2025 | Nat Metab | `middle_coauthor` | `True` | `s3_direct_figs` | 18 | 180 |
| `PMC12690099` | 2025 | Cell Res | `middle_coauthor` | `True` | `s3_direct_figs` | 4 | 5 |
| `PMC12752606` | 2025 | Adv Sci (Weinh) | `middle_coauthor` | `False` | `s3_direct_figs` | 8 | 76 |
| `PMC13591641` | 2026 | Life Metab | `middle_coauthor` | `True` | `s3_direct_figs` | 4 | 25 |

## 6. Limitations & Hygiene

- **29** records lacked legally accessible OA PDFs/figures (paywalled or non-OA) and are recorded strictly as `unverifiable_paywalled`.
- Zero server home-directory paths, raw emails, SSH details, or bulky raw PDFs/images are stored in this deliverable directory.
- All relative plate references point to `plates/C01_...jpg` through `plates/C32_...jpg`.
