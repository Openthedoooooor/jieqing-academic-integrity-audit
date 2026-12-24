# Rank 55 Full-Career Audit — Baohua Liu (刘宝华, Shenzhen University)

## 1. Identity Disambiguation
- **Canonical Name**: Baohua Liu (刘宝华), Professor, Shenzhen University Health Science Center (2014–present); earlier Peking University B.S. (1995–1999) and University of Hong Kong PhD / Zhongjun Zhou lab era (2003–2013).
- **ORCID**: `0000-0002-1599-8059`
- **OpenAlex**: `A5100700999` (profile verified HTTP 200, 277 raw works, ORCID-linked; bulk `/works` query hit shared-IP HTTP 429 daily budget).
- **Raw Records**: ORCID `101` | EuropePMC `135` | PubMed broad `532` | PubMed exact `"Baohua Liu"` `281`
- **Kept Career Records (deduplicated)**: **`143`** (`139` primary works + `4` official notice records)
- **Purged Exact-Name Homonyms**: **`152`** (removed unrelated Baohua Liu researchers in materials science, colorectal surgery, Yanshan Univ., Jiangsu Normal Univ., HK PolyU, etc.)
- **Dual-Affiliation Retention Note**: `10.1016/j.dci.2016.08.010` and its corrigendum `10.1016/j.dci.2025.105402` (*Dev Comp Immunol*, planarian lectin) were verified via raw PubMed XML as **genuine Baohua Liu** (dual affiliation with Shandong University of Technology Anti-Aging & Regenerative Medicine Research Institution + Shenzhen University Health Science Center; `[REDACTED_EMAIL]`).
- **Seed DOIs Retained**: **`3/3`** (`10.1038/s41467-026-76351-4` [middle 9/11], `10.1038/s42255-024-01184-8` [middle 15/17], `10.1093/cvr/cvae011` [corresponding_last])
- **Career Era Split (`143`)**: {'other': 5, 'HKU_Zhou_lab_era': 23, 'SZU_PI_era': 115}
- **Authorship Role Split (`143`)**: {'first': 10, 'middle': 88, 'unknown': 14, 'corresponding_last': 31}

## 2. Official Notices Sweep (Crossref + PubMed + Live Nature HTML)
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Author Corrections / Corrigenda**: **`5`**
  1. `10.1038/s42255-024-01184-8` (*Nature Metabolism* 2025, `middle` 15/17) → **`10.1038/s42255-026-01686-7`** (2026-11-26) — Corrected Fig. 4c copy-paste error (*"Interorigin distance"*). **RESIDUAL L1 persists in `ED Fig. 5b` (`MOESM16_ESM.xlsx`).**
  2. `10.1016/j.dci.2016.08.010` (*Dev Comp Immunol* 2017, `corresponding_last`) → **`10.1016/j.dci.2025.105402`** (2025-08).
  3. `10.1038/s43587-023-00512-z` (*Nature Aging* 2023, `corresponding_last` 10/10) → **`10.1038/s43587-023-00543-6`** (2024-01).
  4. `10.1038/s41467-020-16443-x` (*Nature Communications* 2020, `middle` 14/17) → **`10.1038/s41467-022-35058-y`** (2022-11-23).
  5. `10.1038/srep14080` (*Scientific Reports* 2015, `middle`) → **`10.1038/s41598-020-73528-9`** (2020-10-08).

## 3. Legal OA Source Data Excel OOXML Audit Denominators
- **Springer Nature DOIs scanned**: `33` (`19` with MOESM archives; **`79/79`** files downloaded)
- **Total papers with audited `.xlsx` Source Data**: **`17`** (**`77`** `.xlsx` workbooks inspected via raw OOXML)
- **Seed `10.1093/cvr/cvae011`**: Oxford Academic HTTP 200; 0 downloadable `.xlsx`/`.xls`/`.zip` files.

| Scope | `total_with_source_data` | `CONFIRMED_L1` | `QUALIFIED_L2` | `AUDITED_CLEAN` | L1 Rate |
|---|---:|---:|---:|---:|---:|
| **All audited `.xlsx` papers** | **17** (77 `.xlsx`) | **4** | **1** | **12** | **4/17 (23.5%)** |
| **Corresponding / Last** | **9** | **2** | **0** | **7** | **2/9** |
| **Middle** | **8** | **2** | **1** | **5** | **2/8** |

- **New Non-Seed Hard L1 Discovered**: **`2`** (`10.1038/s41467-026-71857-3` [`corresponding_last` 15/15], `10.1038/s41467-026-73710-z`)

## 4. Confirmed Hard L1 Evidence (Raw OOXML, `<f>=0`, 0% FP)
1. **`10.1038/s41467-026-71857-3` (*Nature Communications* 2026, `corresponding_last` 15/15 — NEW NON-SEED L1)**
   - Workbook: `41467_2026_71857_MOESM4_ESM.xlsx` (`core.xml` creator `谭晓晴`, lastModifiedBy `Wen Su`, modified `2026-04-11T09:52:10Z`, `<f>=0`).
   - Exact cells: Sheet `Figure 3`, panel `Figure 3.e` (weekly body weight, weeks 9–65+): **7+ full mouse columns duplicated verbatim** between `Lmnaf/f` (`F29:P84`) and `Lmnaf/f;AC` (`T29:AD84`), shifted +14 columns (`42–51` consecutive identical rows per column; e.g., `F↔T`, `G↔U`, `H↔V`, `I↔W`, `L↔Z`, `N↔AB`, `P↔AD`).
2. **`10.1038/s41467-026-73710-z` (*Nature Communications* 2026 — NEW NON-SEED L1)**
   - Workbook: `41467_2026_73710_MOESM4_ESM.xlsx` (`core.xml` creator `WANG Ziming`, lastModifiedBy `Renlei Yang`, modified `2026-05-15T09:03:02Z`, `<f>=0`).
   - Exact cells: MSC-specific conditional KO (`Fig. 4`, Female `Rras2f/f` & `RPKO` [Prx1-Cre]) vs global KO (`Fig. S3`, `Rras2+/+` & `Rras2-/-`) share identical and slightly perturbed 5-mouse datasets across **3 separate panels**:
     - `Figure 4b!F6:F10` vs `Figure S3b!D5:D9` (BMD): **5/5 exact** (`0.192, 0.174, 0.169, 0.154, 0.166`); `E` vs `C`: 2 values shifted `-0.001`.
     - `Figure 4c!F5:F9` vs `Figure S3c!D5:D9` (BV/TV): **5/5 exact** (`7.3, 6.6, 7.9, 8.5, 7.1`); `E` vs `C`: 3 values shifted `±0.1`.
     - `Figure 4d!E5:E9` vs `Figure S3d!C5:C9` (Tb.N): **5/5 exact** (`1.33, 1.41, 1.36, 1.27, 1.29`); `F` vs `D`: 2 values shifted `+0.01`.
3. **`10.1038/s42255-024-01184-8` (*Nature Metabolism* 2025, seed, `middle` 15/17 — RESIDUAL L1 POST-ERRATUM)**
   - Live erratum `10.1038/s42255-026-01686-7` (2026-11-26) only corrected `Fig. 4c`.
   - Workbook: `42255_2024_1184_MOESM16_ESM.xlsx` (`core.xml` creator/lastModifiedBy `linyuan Peng`, modified `2024-06-23T07:48:15Z`, `<f>=0`).
   - Exact cells: Sheet `ED Fig. 5b` — **`dGMP` (`A16:L19`, Left middle)** vs **`Uridine` (`N25:Y28`, Right down)**: **48/48 exact cell-value matches** across all 6 circadian timepoints (`ZT0–20`) and both genotypes (`WT` & `BKO`, `n=4/timepoint`).
4. **`10.1038/s41467-026-76351-4` (*Nature Communications* 2026, seed, `middle` 9/11)**
   - Workbook: `41467_2026_76351_MOESM4_ESM.xlsx` (`<f>=0`).
   - Exact cells: Sheet `Figure 6 b,c` — Mouse `#14` (`S25:S43`) vs `#25` (`AD25:AD43`): **19/19 consecutive identical 2-decimal body weights** (`31.62, 31.59, 30.92, 31.43, 32.88, 32.30, 33.09, ...`), plus `R5:R21` (`#13`) vs `AU5:AU21` (`#16`) (**17/17 exact**), `U54:U67` vs `X98:X111` (**14/14 exact**).

## 5. Qualified L2 (Conservative Pending Visual Confirmation)
- **`10.1038/s41594-023-01107-3`** (*Nature Structural & Molecular Biology* 2023, `middle` 12/14): `MOESM12` (`Fig. 4`, labeled `WT`) vs `MOESM23` (`ED Fig. 3`, labeled `shNC`) share 61/61 exact rows across 8+ columns (`R1..R7`). Likely a reused untreated/control baseline curve; held as `QUALIFIED_L2`.

## 6. Benign FP Traps Explicitly Excluded (0% FP)
- `10.1038/s41467-021-25274-3` (`corresponding_last` 10/10): `Fig. 7o` explicitly regroups and replots mice from `Fig. 7m` (`Scram`) and `Fig. 7n` (`KD7`).
- `10.1038/s43587-023-00512-z` (`corresponding_last` 10/10): GraphPad Prism ANOVA/Tukey/Sidak `Mean Diff.` duplicated in `Test details` tables below.
- `10.1038/s41589-023-01456-6`: Shared `A397C-mBBr+I133W` reference curve in `Supp Fig. 5c` (`Y415` vs `L412`).
- `10.1038/s41467-020-16443-x`: Formula-backed normalized survival curves (`total_f=566`).
- `10.1038/s41467-026-76351-4`: `Figure S6d,e,g` shared `Lamin A` reference line-profile (`A19:C56` vs `E19:G56`).
