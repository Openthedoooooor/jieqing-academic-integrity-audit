# Rank 142 (CSV overall_rank 144) — Zhiyong Qian (`钱志勇`) — Modality 1 Audit Report

- **Subject**: Zhiyong Qian (`钱志勇`), Professor, State Key Laboratory of Biotherapy, West China Hospital, Sichuan University (四川大学华西医院生物治疗全国重点实验室)
- **ORCID**: `0000-0003-2992-6424` | **OpenAlex**: `A5025816379` (ref `works_count=514`, `cited_by_count=29,168`)
- **Seeds**: `10.1038/s41467-025-56507-4` (*Nat Commun* 2025, Excel) & `10.7150/thno.19680` (*Theranostics* 2017, Image)
- **Compute Placement**: 100% executed on remote server **R2**. No third-party Excel `docProps/core.xml` creator/modifier usernames were extracted or printed.

## 1. Full-Career Disambiguation

- **PubMed EFetch XML parsed**: **`592`** candidate records (`"Qian, Zhiyong"`, `"Qian, Zhi-Yong"`, `"Qian ZY"`, ORCID `0000-0003-2992-6424`, EuropePMC union)
- **Purged homonyms / non-matches**: **`139`** (`0` rejected with SCU/WCH/Biotherapy affiliation)
- **Verified total records (incl. standalone notice publications)**: **`453`**
- **Verified primary papers**: **`443`** (`2004–2027`, plus **`10`** standalone notice records)
- **Keep reasons (primary `n=443`)**:
  - `paper_aff_scu_exact_name`: `134`
  - `target_aff_scu_wch_biotherapy`: `119`
  - `orcid_anchored`: `101`
  - `coauthor_network_verified` (`>=3`-paper SCU lab co-author network, `216` trusted co-authors): `85`
  - `paper_aff_scu_coauthor_verified`: `4`
- **Era / Institution split (primary)**:
  - `SCU_WCH_SKLB`: `339`
  - `SCU_WCH_SKLB_coauth_inferred`: `86`
  - `SCU_Chengdu`: `18`
  - *(ORCID education record confirms PhD at Chengdu Institute of Organic Chemistry, CAS, 2000–2003; MSc at Sichuan University, 1997–2000; Professor at Sichuan University, 2005–present.)*
- **Authorship role split (primary)**:
  - `corresponding_last`: **`260`** (`58.7%`)
  - `middle`: **`168`** (`37.9%`)
  - `co_corresponding`: **`13`** (`2.9%`)
  - `first`: **`2`** (`0.5%`)
- **OA / PMC coverage (primary)**: `in_pmc=137`, `oa_epmc=123`, `has_suppl_epmc=76`

## 2. Official Notices (`PubMed` `<CommentsCorrectionsList>` + Publication Types)

- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Unique primary papers with Erratum/Corrigendum/Correction**: **`13`** (plus **`1`** standalone unlinked correction notice)

| Paper PMID | DOI | Year | Journal | Role | Notice Type |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `19220579` | `10.1111/j.1582-4934.2009.00693.x` | 2009 | J Cell Mol Med | `middle` | ErratumIn (`standalone`) |
| `26914158` | `10.1002/smll.201503320` | 2016 | Small | `middle` | ErratumIn (`32243102`) |
| `27561883` | `10.1016/j.biomaterials.2016.08.016` | 2016 | Biomaterials | `corresponding_last` | ErratumIn (`32958294`) |
| `29896308` | `10.7150/thno.21693` | 2018 | Theranostics | `middle` | ErratumIn (`31534495`) |
| `30628437` | `10.1021/acsami.8b20364` | 2019 | ACS Appl Mater Interfaces | `middle` | ErratumIn (`35029360`) |
| `31610656` | `10.1021/acs.nanolett.9b03968` | 2019 | Nano Lett | `middle` | ErratumIn (`42616403`) |
| `32123302` | `10.1038/s41401-020-0372-z` | 2020 | Acta Pharmacol Sin | `corresponding_last` | ErratumIn (`32747717`) |
| `32346657` | `10.1016/j.bioactmat.2020.04.002` | 2020 | Bioact Mater | `corresponding_last` | ErratumIn (`33005821`) |
| `32726802` | `10.1038/s41586-020-2599-8` | 2020 | Nature | `middle` | ErratumIn (`33469221`) |
| `33005821` | `10.1016/j.bioactmat.2020.05.005` | 2021 | Bioact Mater | `corresponding_last` | ErratumIn (`38973994`) |
| `39534788` | `10.1016/j.bioactmat.2024.10.021` | 2025 | Bioact Mater | `corresponding_last` | ErratumIn (`42253917`) |
| `40028237` | `10.1016/j.bioactmat.2025.02.014` | 2025 | Bioact Mater | `corresponding_last` | ErratumIn (`41737640`) |
| `40036055` | `10.1039/d4cc06730d` | 2025 | Chem Commun (Camb) | `corresponding_last` | ErratumIn (`42300345`) |
| `29219293` | `10.1021/acsami.7b17254` | 2017 | ACS Appl Mater Interfaces | `unknown` | StandaloneCorrectionNotice (`standalone`) |

## 3. Legal OA Source Data Excel OOXML Forensics (AWS S3 `pmc-oa-opendata`)

- **PMCIDs probed on AWS S3 `pmc-oa-opendata`**: **`137`** (`128/137` found, `0` S3 errors)
- **Access transparency**: All `18` non-seed `10.1038/` Nature portfolio article pages returned `HTTP 503: Backend is unhealthy` on `nature.com` during this run (transparently skipped; no CAPTCHA/Cloudflare bypass attempted). Their `16/18` PMCIDs were still probed directly via AWS S3 `pmc-oa-opendata`.
- **Papers with S3 Excel/ZIP keys**: **`4`** (`PMC10574179` *Nutrients* ZIP contained no Excel)
- **Unique papers with audited legal OA Excel workbooks**: **`3`** (**`4`** total workbooks)
  - **Seed `10.1038/s41467-025-56507-4` (`PMC11790874`, `PMID: 39900898`, *Nat Commun* 2025, `corresponding_last`)**: **`L1_CONFIRMED_PRIORITY_INVESTIGATION`** (`41467_2025_56507_MOESM8_ESM.xlsx`, `58` sheets, `workbook_total_formulas = 0`, `target_range_formulas = 0`)
    1. **Exact `1.1000000000×` Cross-Panel Tumor Volume Scaling (`Figure 5c` vs `Figure 5h`, `Vesicles` group)**: Across all `5/5` mice (`Cols M–Q`), `39/45` mouse-timepoints exhibit exact `1.1000000000×` scaling (`M3`: `91.603809 / 83.27619`, `O3`: `111.00221 / 100.9111`, `P3`: `131.71158 / 119.7378`, `Q3`: `92.62176 / 84.2016`). Note `Figure 5h` header also carries the typo `"Tumor vollume (mm3)"`.
    2. **Hardcoded Exact Geometric Progressions (`f = 0`)**:
       - `Figure 4g!E3:E13` (**11 consecutive timepoints**, exact `k = 1.10000000`): `1.093, 1.2023, 1.32253, 1.454783, 1.600261, 1.760287, 1.936316, 2.129948, 2.342943, 2.577237, 2.834961`
       - `Figure 4g!D3:D6` (**4 consecutive timepoints**, exact `k = 1.10000000`): `3.732, 4.1052, 4.51572, 4.967292`
       - `Figure 5h` & `Figure 5i`, `Dox@vesicles` mice `R6:R10`, `S6:S10`, `T6:T10`, `U6:U10` (**4/5 mice, 5 consecutive timepoints each**, exact `k = 1.200000`)
    3. **Byte-Identical Cross-Sheet Blocks**: `Figure 5c` vs `Figure 5d` (e.g., `R3:R16 == Q3:Q16`, `M3:M12 == L3:L12`) and `Figure 5h` vs `Figure 5i` (`R3:R14 == R3:R14`) — flagged for editorial verification whether intentionally re-plotted.
    4. **Benign Instrument Axes Excluded**: `Supplementary Figure 3b`/`4` DLS size/intensity axes, `Supplementary Figure 5a`/`5b` HPLC retention-time axes, `Supplementary Figure 6b` log-spaced axis, `Supplementary Figure 8i`/`8j` 2-fold serial dilutions (`25, 50, 100, 200`).
  - **Net-new `10.1016/j.bioactmat.2023.12.024` (`PMC10809006`, `PMID: 38274294`, *Bioactive Materials* 2024, `middle`)**: **`CLEAN`** (`mmc2.xlsx`, `1` sheet, `0` alerts).
  - **Net-new `10.1016/j.jbc.2026.111343` (`PMC13053745`, `PMID: 41791704`, *J Biol Chem* 2026, `co_corresponding`)**: **`CLEAN_FP_TRAPS_RULED_OUT`** (`mmc2.xlsx` + `mmc3.xlsx`, `4` sheets). Raw alerts in `mmc2.xlsx` were all benign FP traps: Seurat Bonferroni correction (`p_val_adj = p_val * 19738`, `r = 1.0`, `n = 9674`), discrete integer-ratio collisions between `mitoRatio` and `rpRatio`, and `5/9674` coincidental `pct.1`/`pct.2` midpoints.
- **Net-new Excel L1 hits**: **`0/2 (0.0%)`** (`100.0%` clean net-new Excel denominator).

## 4. Hygiene Verification

- Programmatically verified **zero server-path leaks** and **zero raw email leaks** across all 5 deliverable files.
- Bulky temporary downloads (`s3_downloads/`, `tmp_downloads/`) cleaned on R2.
