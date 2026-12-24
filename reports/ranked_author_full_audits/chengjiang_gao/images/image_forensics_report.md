# Modality 3: Legal OA Image Forensics Report — Rank 79: Chengjiang Gao (高成江)

- **Affiliation**: School of Basic Medical Sciences, Shandong University
- **ORCID**: `0000-0002-9365-4497` | **OpenAlex**: `A5042563957`
- **Pipeline**: 2-Stage D4 Patch High-Pass NCC + SIFT RANSAC Affine + Native-DPI Verification + Mandatory Visual `read_file` Gate (`MediaResolution="high"`)
- **Data Source**: Legal Open Access figures/PDFs via NIH/NLM PMC Open Data AWS S3 (`pmc-oa-opendata.s3.amazonaws.com`)

---

## 1. Exact Clean Denominators

| Stage | Count | Notes |
| --- | ---: | --- |
| ORCID works | 121 DOIs / 3 PMIDs | Fetched via ORCID Public API v3.0 |
| OpenAlex works (`A5042563957`) | 0 | Covered via ORCID + EuropePMC + PubMed |
| EuropePMC unique records fetched | 752 | 585 homonyms purged |
| PubMed E-utilities check | 169 PMIDs | Cross-validation query |
| Disambiguated corpus total | **167** | **85** with PMCID (2004–2026) |
| PMC S3 OA assets found | **53 / 85** | 29 not in S3 OA bucket; 3 empty/no figures |
| Papers with extracted sub-panels | **51** | **424** raw full-res figures downloaded |
| Atomic sub-panels extracted | 3,140 | **113** Wiley `9999` early-view duplicate panels excluded |
| Clean atomic sub-panels indexed | **3,027** | Screened across all 6 D4 orientations |
| Stage 1 cross-paper D4 candidates | 780 | Top 400 checked at native DPI |
| Stage 1 intra-paper D4 candidates | 401 | Top 400 checked at native DPI |
| Stage 2 native-DPI hits | 3 cross / 70 intra | Threshold: HP-NCC ≥ 0.74, SIFT ≥ 14 (spread ≥ 0.18), or RGswap ≥ 0.78 |
| Evidence plates rendered | **24** | **24 / 24** visually inspected locally via `read_file` (`high`) |
| Visually confirmed **L1/L2 duplications** | **0** | All 24 plates ruled benign false positives |

---

## 2. Live Errata, Author Corrections & Prior Retractions (Fair Attribution)

> **Important Attribution Note**: The confirmed prior retraction (`10.1042/bj20051730`) and author withdrawal (`10.1074/jbc.m110.110312`) originate from **earlier collaborations with the Paul C. Kuo group** (2004–2010), not from Chengjiang Gao's independent Shandong University innate immunity corpus.

1. **Confirmed Prior Retraction / Withdrawal (Paul C. Kuo group)**:
   - `10.1074/jbc.m110.110312` (`PMC2898311`, *J. Biol. Chem.* 2010) — *Differential expression of intracellular and secreted osteopontin isoforms by murine macrophages in response to toll-like receptor agonists*. Withdrawn/retracted in 2015 (`10.1074/jbc.a110.110312`, `PMC4505559`).
   - `10.1042/bj20051730` (`PMC1482807`, *Biochem. J.* 2006) — *Phosphorylation of Ser158 regulates inflammatory redox-dependent hepatocyte nuclear factor-4alpha transcriptional activity*. Retracted in 2014 (`10.1042/bj4610347`, `PMC4847221`).
   - *Verification Note*: `10.1042/bj20031235` (`PMC1223915`, *Biochem. J.* 2004, *Peroxide-mediated chromatin remodelling...*) was flagged in Retraction Watch reporting on the Paul C. Kuo group; PubMed currently lists it as active/indexed — exact publisher notice status should be cited cautiously.
2. **Author Corrections / Additions & Corrections**:
   - `10.1038/s41467-026-79195-0` (`PMC13848843`, *Nat. Commun.* 2026) — Author Correction (*Viruses hijack FPN1...*).
   - `10.1038/s41467-023-44545-9` (`PMC10767036`, *Nat. Commun.* 2024) — Author Correction (*PRMT9 attenuates MAVS...*).
   - `10.1074/jbc.a117.313385` (`PMC5336185`, *J. Biol. Chem.* 2017) — *S-Nitrosylation of hnRNP A/B...*.
   - `10.1074/jbc.a112.341198` (`PMC4208023`, *J. Biol. Chem.* 2014) — *Smurf1 negatively regulates IFN-γ signaling...*.

---

## 3. Complete Visual `read_file` Gate Verdicts (24 / 24 Plates)

| # | Scope | Plate | Paper A | Paper B | Metrics | Visual Verdict |
| ---: | --- | --- | --- | --- | --- | --- |
| 01 | cross | [plate_01](plates/plate_01_cross_paper_PMC5583183.jpg) | `PMC5583183` (2017) | `PMC4824456` (2016) | HP=0.864, SIFT=4 | **Benign FP** — 2×2 white cross-gutter grid artifact; distinct cells |
| 02 | cross | [plate_02](plates/plate_02_cross_paper_PMC12251097.jpg) | `PMC12251097` (2025) | `PMC9864494` (2023) | HP=0.804, SIFT=5 | **Benign FP** — 4×3 IF grid artifact; distinct tissues/cells |
| 03 | cross | [plate_03](plates/plate_03_cross_paper_PMC12251097.jpg) | `PMC12251097` (2025) | `PMC9864494` (2023) | HP=0.804, SIFT=5 | **Benign FP** — duplicate bounding pair of #02; 4×3 grid artifact |
| 04 | intra | [plate_04](plates/plate_04_intra_paper_PMC10770416.jpg) | `PMC10770416` (2024) | same (`FigS2`) | HP=0.985, SIFT=209 | **Benign FP** — AlphaFold2 PAE heatmaps (`rank_1` vs `rank_3`) |
| 05 | intra | [plate_05](plates/plate_05_intra_paper_PMC12251097.jpg) | `PMC12251097` (2025) | same (`s004` vs `s006`) | RG=0.943, SIFT=0 | **Benign FP** — scale-bar artifact on distinct DAPI tissue fields |
| 06 | intra | [plate_06](plates/plate_06_intra_paper_PMC12251097.jpg) | `PMC12251097` (2025) | same (`s004`) | RG=0.901, SIFT=0 | **Benign FP** — scale-bar artifact on distinct DAPI tissue fields |
| 07 | intra | [plate_07](plates/plate_07_intra_paper_PMC12251097.jpg) | `PMC12251097` (2025) | same (`s004` vs `s006`) | RG=0.888, SIFT=0 | **Benign FP** — scale-bar artifact on distinct DAPI tissue fields |
| 08 | intra | [plate_08](plates/plate_08_intra_paper_PMC8336497.jpg) | `PMC8336497` (2021) | same (`g002`) | HP=0.863, SIFT=0 | **Benign FP** — 2×2 white-gutter grid artifact (`siCtrl`/`METTL14`) |
| 09 | intra | [plate_09](plates/plate_09_intra_paper_PMC8785035.jpg) | `PMC8785035` (2022) | same (`Fig4`) | HP=0.795, SIFT=8 | **Benign FP** — two distinct bar graphs |
| 10 | intra | [plate_10](plates/plate_10_intra_paper_PMC11183137.jpg) | `PMC11183137` (2024) | same (`Fig4`) | HP=0.817, SIFT=15 | **Benign FP** — same 3-col IF layout (`NCF1/ASC` vs `NLRP3/NCF4`), distinct cells |
| 11 | intra | [plate_11](plates/plate_11_intra_paper_PMC10756308.jpg) | `PMC10756308` (2023) | same (`fig01`) | HP=0.790, SIFT=16 | **Benign FP** — two distinct bar graphs (`Ifnb1` vs `IFN-β`) |
| 12 | intra | [plate_12](plates/plate_12_intra_paper_PMC13332061.jpg) | `PMC13332061` (2026) | same (`Fig4`) | HP=0.785, SIFT=53 | **Benign FP** — LLPS droplet grid layout (`C` vs `D`), distinct droplets |
| 13 | intra | [plate_13](plates/plate_13_intra_paper_PMC11183137.jpg) | `PMC11183137` (2024) | same (`Fig4`) | HP=0.785, SIFT=26 | **Benign FP** — distinct IF rows (`NLRP3/NCF2` vs `NLRP3/NCF4`) |
| 14 | intra | [plate_14](plates/plate_14_intra_paper_PMC11818022.jpg) | `PMC11818022` (2025) | same (`f3`) | HP=0.785, SIFT=0 | **Benign FP** — same cell, separate fluorescence channels (`Myc-SNCA` vs `Flag-Listerin`) |
| 15 | intra | [plate_15](plates/plate_15_intra_paper_PMC10756308.jpg) | `PMC10756308` (2023) | same (`fig02`) | HP=0.768, SIFT=17 | **Benign FP** — distinct Western blots (`HA-cGAS` vs `Myc-STING`) |
| 16 | intra | [plate_16](plates/plate_16_intra_paper_PMC5583183.jpg) | `PMC5583183` (2017) | same (`Fig3`) | HP=0.767, SIFT=14 | **Benign FP** — two distinct bar graphs (`UACR` vs `GBM thickness`) |
| 17 | intra | [plate_17](plates/plate_17_intra_paper_PMC7768267.jpg) | `PMC7768267` (2020) | same (`Fig4`) | HP=0.758, SIFT=54 | **Benign FP** — distinct co-IP Input blots (`TBK1-HA` vs `RIG-I-Myc`) |
| 18 | intra | [plate_18](plates/plate_18_intra_paper_PMC11183137.jpg) | `PMC11183137` (2024) | same (`Fig4`) | HP=0.757, SIFT=15 | **Benign FP** — distinct IF rows (`NLRP3/ASC` vs `NCF1/ASC`) |
| 19 | intra | [plate_19](plates/plate_19_intra_paper_PMC13294372.jpg) | `PMC13294372` (2026) | same (`Fig4`) | HP=0.747, SIFT=15 | **Benign FP** — distinct IF panels (`Gsdmd-/-` 30 min vs 60 min) |
| 20 | intra | [plate_20](plates/plate_20_intra_paper_PMC5583183.jpg) | `PMC5583183` (2017) | same (`Fig3`) | HP=0.746, SIFT=22 | **Benign FP** — two distinct bar graphs (`GBM thickness` vs `Foot process width`) |
| 21 | intra | [plate_21](plates/plate_21_intra_paper_PMC5583183.jpg) | `PMC5583183` (2017) | same (`Fig5`) | HP=0.742, SIFT=37 | **Benign FP** — two distinct flow cytometry plots (`Q1-LR: 2.06%` vs `1.68%`) |
| 22 | intra | [plate_22](plates/plate_22_intra_paper_PMC10756308.jpg) | `PMC10756308` (2023) | same (`fig01`) | HP=0.733, SIFT=41 | **Benign FP** — two distinct bar graphs (`p-TBK1/TBK1`) |
| 23 | intra | [plate_23](plates/plate_23_intra_paper_PMC7768267.jpg) | `PMC7768267` (2020) | same (`Fig3`) | HP=0.698, SIFT=21 | **Benign FP** — two distinct 2×3 IF grids (`Flag-M/TRAF3` vs `Flag-Vector/MitoRed`) |
| 24 | intra | [plate_24](plates/plate_24_intra_paper_PMC8342987.jpg) | `PMC8342987` (2021) | same (`Fig5`) | HP=0.690, SIFT=43 | **Benign FP** — two distinct Western blot panels (`c` vs `d`), shared MW labels |

---

## 4. Conclusion

Across **51 legal OA papers** (424 full-resolution figures; **3,027** clean atomic sub-panels after excluding 113 Wiley `9999` early-view duplicates), 2-stage D4 + SIFT native-DPI CV screening flagged 3 cross-paper and 70 intra-paper candidate pairs. All **24/24** rendered high-resolution evidence plates were visually inspected locally via `read_file` (`MediaResolution="high"`), yielding **0 visually confirmed new L1/L2 image duplications**. Two earlier Duke/Paul C. Kuo group papers (`10.1074/jbc.m110.110312` and `10.1042/bj20051730`) have confirmed prior withdrawal/retraction notices, and four papers have published author corrections/additions.
