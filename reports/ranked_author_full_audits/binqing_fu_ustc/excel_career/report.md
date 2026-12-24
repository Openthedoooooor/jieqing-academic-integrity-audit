# Rank 147 (`overall_rank 149`): Binqing Fu (傅斌清) — Modality 1 Career & OOXML Excel Forensics Report

## 1. Verified Identity & Shared-Lab Context
- **Canonical Name**: Binqing Fu (`傅斌清`), Special/Research Professor, Division of Life Sciences and Medicine / Institute of Immunology, University of Science and Technology of China (USTC; `ROR: 04c4dkn09`).
- **Identifiers**: ORCID `0000-0002-7713-0001` | OpenAlex `A5008578743` (`85` works, `9,382` citations, `h-index 34`, `i10-index 59`).
- **Shared-Lab Co-author Overlaps** (across `77` clean PubMed-verified papers):
  - Haiming Wei: **71/77 (92.2%)**
  - Zhigang Tian: **45/77 (58.4%)**
  - Rui Sun: **38/77 (49.4%)**
  - Xiaohu Zheng: **25/77 (32.5%)**
- **Authorship Role Distribution** (PubMed XML, `n = 77`):
  - `first`: **9** | `co_first`: **2** | `corresponding_last`: **10** | `middle`: **56**

## 2. Full-Career Harvest & Homonym Firewall
- **PubMed Esearch**: `"Binqing Fu"[Author]` = `0`; `"Fu Binqing"[Author]` = `77`; `"Fu B"[Author] AND USTC` = `138`; ORCID = `7`; union = **`138`**.
- **EuropePMC**: ORCID = `9`; `AUTH:"Binqing Fu"` = `82`; union = **`82`**.
- **ORCID Public Works**: `6` DOIs (all cross-checked).
- **Homonym Firewall**: `138` raw PubMed candidates → **`77` kept clean** + **`61` purged homonyms** (`100%` `wrong_forename_fu` matching other USTC `B. Fu` authors).

## 3. Official Journal Notices (Live PubMed XML + Crossref `updated-by`)
- Crossref API checked: **`77` DOIs** (`76` HTTP 200).
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Errata**: **`1` paper** (confirmed by both PubMed `ErratumIn` and Crossref `updated-by`):
  - `PMID 35981475` / `PMC10653097` / `10.1182/blood.2022015474` (*Blood* 2022) — Erratum published `2023-04-13` (`10.1182/blood.2023020134`, `PMID 37052937`).

## 4. Legal OA Source Data Excel OOXML Forensics (All 12 Detectors + 11 Benign FP Traps)
- **Access Path**: AWS S3 `pmc-oa-opendata` (versioned prefixes `{pmcid}.1/`) + EuropePMC/NCBI XML supplements. Zero paywall/anti-bot bypass.
- **Coverage**: `52` clean papers with PMCIDs → **`16` papers with legal OA Excel Source Data** → **`48` unique workbooks scanned**.
- **Headline Result**: **`2/2` known seeds reproduced verbatim**; **`14/14` (`100.0%`) net-new OA Excel papers are CLEAN** (`0` net-new L1 Excel anomalies; `2` automated alerts transparently rejected as benign FPs).

### 4.1 Seed 1 — `10.1016/j.xcrm.2024.101476` (`PMID 38508138` / `PMC10983113`, *Cell Rep Med* 2024)
- **Binqing Fu Authorship Role**: `middle` (note shared-lab context; do not conflate with corresponding/last authorship).
- **Workbook**: `mmc2.xlsx` (`14` sheets; **`workbook_total_formulas = 0`**, `target_range_formulas = 0`, `comments = 0`).
- **Finding S1-A (Priority Investigation — Exact 8-dp Cross-Panel Clone + Header/Caption Mismatch)**:
  - `Figure6!P3:P6` (header: `E / Ctrl`, *GPX4* mRNA in Jurkat + cystic fluid) == `Figure6!S3:S6` (header: `F (RE of GPX4 in iron treatment Jurkat  ) / 0`, whereas published Fig. 6F caption states *FTH1* mRNA normalized to *ACTB*).
  - Verbatim values (`4/4` exact match, up to `8` decimal places): `[0.05219299, 0.055169, 0.096723, 0.071794]` (plus `Figure6!U4 = 0.071794`).
- **Finding S1-B (Qualified — Cross-Figure Active IL-16 ELISA Exact Reuse)**:
  - `Figure5!X3:X8` (`M / Ctrl`, EE T cells *n*=6, DFO assay) == `Figure7!O3:O8` (`F / PBS`, Active IL-16 pg/mL, Z30702029 assay): `[208.3127, 117.59616, 117.3656, 118.2448, 91.68516, 90.22984]` (`6/6` exact match, `5` dp).
  - Also `Figure5!AE3,AE5:AE7` (`Q / Ctrl`, Z-DEVD-FMK assay) shares `4/5` values (`117.59616, 118.2448, 91.68516, 90.22984`) and `Figure4!N3,N5:N7` shares `4` values. **Fairness note**: sheets list overlapping patient IDs (`Patient 53, 106, 93, 107, 108, 109`), so raw lab notebooks are needed to verify whether these reflect undisclosed shared baseline controls.

### 4.2 Seed 2 — `10.1038/s41467-026-69620-9` (`PMID 41702893` / `PMC13021972`, *Nat Commun* 2026)
- **Binqing Fu Authorship Role**: **`corresponding_last`** (last author).
- **Workbook**: `41467_2026_69620_MOESM4_ESM.xlsx` (`86` sheets; **`workbook_total_formulas = 2,889`** [`Fig1b: 216`, `Fig S5e: 288`, `Fig S10g: 2385`]; **`target_range_formulas = 0`** on `Fig6g`, `Fig7e`, `Fig S9g`; `comments = 0`).
- **Finding S2-A (Priority Investigation — Internal 9-Fetus Length Duplication)**:
  - `Fig7e!A3:A11` == `Fig7e!A12:A20` (header: `Length (mm) of the fetuses / DMEM`, exact `+9`-row shift inside the same column): `[8.35, 8.53, 8.76, 8.18, 8.27, 7.76, 8.26, 8.3, 8.87]`.
- **Finding S2-B (Priority Investigation — Cross-Organ Fetal Weight == Placental Weight Copy)**:
  - `Fig6g!I11:I16` (`Weight (g) of the fetuses / Il1r2-/-+H1N1`) == `Fig6g!S10:S15` (`Weight (g) of the placentas / Il1r2-/-+H1N1`): `[0.0532, 0.0623, 0.0479, 0.0804, 0.0661, 0.0582]` (`6/6` exact 4-dp values across distinct organs).
- **Finding S2-C (Qualified — Cross-Figure MHV Fetal Weight Overlap)**:
  - `Fig7e!F17:F25` (`Weight (g) of the fetuses / MHV`) == `Fig S9g!E20:E28` (`Weight (g) of the fetuses / MHV`): `[0.0526, 0.0455, 0.0567, 0.0591, 0.0563, 0.0485, 0.0464, 0.0549, 0.0597]` (`9/9` exact 4-dp values; could reflect shared/re-plotted MHV cohort).

### 4.3 Net-New Benign False Positives Explicitly Rejected (Zero-FP Gate)
- `PMC13589504` (`10.1016/j.xcrm.2026.103012`, *Cell Rep Med* 2026, `mmc6.xlsx`): `30` automated clone alerts are legitimate mirrors of `logFC`/`pvalue` between `intersection_of_changed_genes` and parent DE sheet `siLCN2_vs_siNC`. **CLEAN**.
- `PMC9060844` (`10.1186/s13073-022-01049-3`, *Genome Med* 2022, `13073_2022_1049_MOESM1_ESM.xlsx`): All `96` XML comments are 8 repeated standard Metascape GO-enrichment tooltips. **CLEAN**.

### 4.4 Per-Paper Excel Scan Table (`16` Papers / `48` Unique Workbooks)
| PMCID | Year | Journal | DOI | Role | Workbooks | Seed? | Verdict |
|---|---:|---|---|---|---:|---|---|
| PMC10983113 | 2024 | Cell Rep Med | `10.1016/j.xcrm.2024.101476` | `middle` | 1 | Yes | `PRIORITY_INVESTIGATION_SEED_REPRODUCED` |
| PMC13021972 | 2026 | Nat Commun | `10.1038/s41467-026-69620-9` | `corresponding_last` | 1 | Yes | `PRIORITY_INVESTIGATION_SEED_REPRODUCED` |
| PMC3305436 | 2012 | PLoS Pathog | `10.1371/journal.ppat.1002594` | `middle` | 1 | No | `CLEAN` |
| PMC7413381 | 2020 | Nat Commun | `10.1038/s41467-020-17834-w` | `middle` | 11 | No | `CLEAN` |
| PMC7837046 | 2021 | J Autoimmun | `10.1016/j.jaut.2021.102596` | `middle` | 3 | No | `CLEAN` |
| PMC8260612 | 2021 | Nat Commun | `10.1038/s41467-021-24412-1` | `middle` | 1 | No | `CLEAN` |
| PMC8574305 | 2021 | J Mol Cell Biol | `10.1093/jmcb/mjab067` | `middle` | 1 | No | `CLEAN` |
| PMC10653097 | 2022 | Blood | `10.1182/blood.2022015474` | `middle` | 2 | No | `CLEAN` |
| PMC9060844 | 2022 | Genome Med | `10.1186/s13073-022-01049-3` | `middle` | 1 | No | `CLEAN_BENIGN_FP_REJECTED` |
| PMC10236629 | 2023 | Cancer Sci | `10.1111/cas.15788` | `middle` | 4 | No | `CLEAN` |
| PMC10628888 | 2024 | Transl Oncol | `10.1016/j.tranon.2023.101813` | `middle` | 1 | No | `CLEAN` |
| PMC11332207 | 2024 | Biochem Biophys Rep | `10.1016/j.bbrep.2024.101802` | `middle` | 10 | No | `CLEAN` |
| PMC11556194 | 2024 | J Transl Med | `10.1186/s12967-024-05829-w` | `middle` | 1 | No | `CLEAN` |
| PMC11994419 | 2025 | Front Immunol | `10.3389/fimmu.2025.1565797` | `middle` | 1 | No | `CLEAN` |
| PMC12963607 | 2026 | Nat Commun | `10.1038/s41467-026-69000-3` | `middle` | 1 | No | `CLEAN` |
| PMC13589504 | 2026 | Cell Rep Med | `10.1016/j.xcrm.2026.103012` | `middle` | 8 | No | `CLEAN_BENIGN_FP_REJECTED` |

*Note: All findings represent reproducible quantitative anomalies and investigation priority tiers based solely on legally accessible published open-access artifacts. Without raw lab notebooks, instrument files, and author responses, this audit does not assert intent.*
