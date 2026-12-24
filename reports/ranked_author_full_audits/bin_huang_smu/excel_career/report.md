# Modality 1 Full-Career Integrity Audit — Rank 145: Bin Huang (`黄斌`, SMU)

- **Overall CSV Rank**: `147` (Batch Rank `145`)
- **Affiliation**: Academy of Orthopedics / Department of Orthopedics, The Third Affiliated Hospital of Southern Medical University (SMU), Guangzhou, China
- **Anchors**: ORCID `0000-0001-6295-6647` | OpenAlex `A5087113049`
- **Seeds**:
  1. `10.1038/s41467-026-68399-z` (`PMID: 41530151`, `PMC12909930`, *Nat Commun* 2026 — shared w/ Xiaochun Bai & R113 Kai Li)
  2. `10.1038/s43587-022-00285-x` (`PMID: 37118283`, *Nat Aging* 2022 — Bin Huang corresponding/last author 14/14; TWO published Author Corrections)

## 1. Strict Homonym Firewall & Full-Career Denominator

Because `"Bin Huang"` is ultra-common in China, **no unfiltered name query was executed**. Candidate harvesting was strictly anchored on ORCID `0000-0001-6295-6647`, SMU Third Affiliated Hospital / Academy of Orthopedics / Bone & Joint Degeneration Diseases affiliations, and verified co-author network (Xiaochun Bai / Kai Li at SMU).

| Metric | Count |
| --- | ---: |
| Unique candidate PMIDs EFetched & inspected | 76 |
| Purged homonyms (unrelated depts/institutions, incl. SMU Nanfang Hospital urology/prostate cancer Bin Huang) | **46** |
| Published Erratum documents tracked separately | 4 |
| **Verified primary career papers (`2014–2026`)** | **26** |
| Papers with valid `PMC` ID | 16 |
| Papers directly linked to ORCID `0000-0001-6295-6647` | 9 |
| False purges observed in manual keyword audit | 0 |

### Era & Authorship Role Breakdown (`n = 26`)
- **Era**: `pre_2019` = 12 | `2019–2022` = 11 | `2023–2026` = 3
- **Role**: `middle` = 22 | `first` = 2 (`PMID: 27966526`, `26241748`) | `corresponding_last` = 2 (`PMID: 37118283`, `35256591`)

### Shared-Lab Co-Authorship Overlap (Non-Double-Counting)
- **Co-authored with Xiaochun Bai (`白晓春`)**: **18 / 26** (69.2%)
- **Co-authored with Kai Li (`李凯`, SMU)**: **9 / 26** (34.6%)
- **Co-authored with BOTH Xiaochun Bai & Kai Li (SMU)**: **9 / 26** (34.6%)

## 2. Official Retractions & Corrections (`1 Retraction`, `4 Corrections` across `3 Papers`)

| Target PMID / DOI | Journal (Year) | Bin Huang Role | Shared Bai / Kai Li | Official Notice | Status & Content Summary |
| --- | --- | --- | :---: | --- | --- |
| `31496649` / `10.2147/dddt.s208458` | *Drug Des Devel Ther* (2019) | middle (3/7) | No / No | **RETRACTION** `PMID: 37013138` (`PMC10066626`, `10.2147/DDDT.S414031`, 2023-03-28) | Retracted due to duplicated Oil Red O images: **Fig 4C (Ctrl)** duplicated as **Fig 6D (OG+ICG-001)**. Authors cooperated but could not explain duplication; authors agreed to retract. |
| `37118283` / `10.1038/s43587-022-00285-x` | *Nat Aging* (2022) | **corresponding_last (14/14)** | Yes / Yes | **Author Correction #1** `PMID: 37365344` (`10.1038/s43587-023-00458-2`, issued 2023-06-26) | *Nat Aging* 2023;3(8):1037. Notice HTML unreachable live (`www.nature.com` HTTP 503). |
| `37118283` / `10.1038/s43587-022-00285-x` | *Nat Aging* (2022) | **corresponding_last (14/14)** | Yes / Yes | **Author Correction #2** `PMID: 42521875` (`10.1038/s43587-026-01199-8`, issued 2026-07-28) | *Nat Aging* 2026;6(8):1735. Notice HTML & Source Data unreachable live (`www.nature.com` HTTP 503); **could NOT verify live whether Aug 2026 Correction replaced Fig 5o P1NP ELISA Source Data.** |
| `35256591` / `10.1038/s41413-022-00204-1` | *Bone Res* (2022) | **corresponding_last (15/15)** | Yes / Yes | **Correction** `PMID: 37474508` (`10.1038/s41413-023-00276-7`, 2023-07-20) | *Bone Res* 2023;11(1):38. Notice HTML unreachable live (`www.nature.com` HTTP 503). |
| `27966526` / `10.1038/ncomms13885` | *Nat Commun* (2016) | **first (1/17)** | Yes / No | **Author Correction** `PMID: 37857608` (`PMC10587127`, `10.1038/s41467-023-42299-y`, 2023-10-19) | Corrected shifted-field image duplications across **Fig 5b** (`ΔR` = shifted `ΔT+Ab`; `ΔR+Cxcl9` = shifted `ΔT`), **Fig 7a** (`Cxcl9+VEGF` = shifted `VEGF` from Fig 6a), and **Supp Fig 8a** (`Cxcl9+NBI` = shifted `Cxcl9`). |

## 3. Seed Verification & Live Legal OA Source Data Excel Forensics

### Seed #1 — `10.1038/s41467-026-68399-z` (*Nat Commun* 2026, `PMC12909930`)
- **Source**: Downloaded live from AWS S3 `pmc-oa-opendata` (`41467_2026_68399_MOESM4_ESM.xlsx`, 6.7 MB, 19 sheets).
- **Verdict**: **CONFIRMED LIVE & UNCORRECTED (L1)**.
- **Formulas**: `workbook_total_formulas = 0`, `target_range_formulas = 0`.
- **Sheet**: `Supplementary Figure 10` — Header: `Supplementary Figure 10g | von Fery assay Paw withdrawal threshold (0-4)`.
- **Exact mechanism**: Across **both** `OA-8 week IL-36Ra fl/fl` (`Q8:Q13` → `R6:R11`) and `OA-8 week IL-36Ra cKO` (`T8:T13` → `U6:U11`), **6/8 mice** in `sh IL-36R (i.a)` are shifted-up (`row_shift = -2`) copies of `mIL-36Ra (i.a)`. Crucially, **9/12 copied cells show 9-decimal precision truncation** between full 16-digit float source cells (e.g., `Q8 = 2.2266666666666666`) and truncated destination cells (e.g., `R6 = 2.2266666669999999`), ruling out accidental formula linking or whole-column paste (rows `R12:R13` & `U12:U13` carry distinct values: `2.68`, `1.296666667`, `1.1966666669999999`, `2.1233333330000002`).
- **Attribution note**: Shared with Xiaochun Bai and R113 Kai Li (`cluster_C18_smu_sdu_thu`); **do not double-count**.

### Seed #2 — `10.1038/s43587-022-00285-x` (*Nat Aging* 2022, `PMID: 37118283`)
- **Master CSV status**: `PRIORITY_INVESTIGATION` (ADV-17) — all 18/18 P1NP ELISA (`Fig 5o E6:G11`) derived from Bone marrow Csta ELISA (`Fig 5j E6:G11`) by prepending integer/tenths digits while preserving 3–4 decimal tails.
- **Live re-download status**: No PMC OA copy exists; `www.nature.com` returned **HTTP 503 Backend is unhealthy**. Therefore, we could **not** verify live whether the **2026-07-28 Author Correction (`10.1038/s43587-026-01199-8`)** replaced the affected Fig 5o Source Data workbook. Flagged explicitly for re-check once Springer CDN recovers.

### Net-New Legal OA Source Data Workbooks Scanned (`2 Papers`, `7 Workbooks`)
1. **`PMID: 39389988` (`PMC11466963`, *Nat Commun* 2024, `10.1038/s41467-024-53119-2`)** — 4 workbooks (`MOESM6_ESM.xlsx` + `Supplementary Data 1–3.xlsx`, 18 sheets total, `workbook_total_formulas = 0`): **CLEAN** (0 hits).
2. **`PMID: 39231936` (`PMC11374990`, *Bone Res* 2024, `10.1038/s41413-024-00357-1`)** — 3 workbooks (`MOESM4/5/6_ESM.xlsx`, 7 sheets total):
   - `MOESM5_ESM.xlsx` & `MOESM6_ESM.xlsx`: **CLEAN** (0 hits).
   - `MOESM4_ESM.xlsx` (`workbook_total_formulas = 2118`, all in `All proteins`; `target_range_formulas = 0` in `1.5-fold changed proteins`): **CLEAN after FP Rejection**. Five raw detector hits were investigated and **100% rejected as false positives**:
     - 3 `offset_tail_locks` hits on `All proteins` (`%Cov`, `%Cov(50)`, `%Cov(95)`) — IEEE-754 float32 peptide coverage rounding collisions across 2,084–2,092 rows.
     - 2 shifted-block hits on `1.5-fold changed proteins` (`Q→R` shift 0 `%Cov(50)` vs `%Cov(95)`; `I→J` shift +1 `EF OA ： Control` vs `LowerCI OA ： Control`) — **ProteinPilot iTRAQ/TMT `0.004`-log10 quantization grid** (e.g., $10^{0.096} = 1.247383$, $10^{0.116} = 1.306171$, $10^{0.140} = 1.380384$).

### Unavailable Nature Portfolio Papers (Transparently Documented)
- Five older/subscription Nature Portfolio DOIs (`10.1038/s43587-022-00285-x`, `10.1038/s41413-022-00204-1`, `10.1038/ncomms13885`, `10.1038/ncomms11151`, `10.1038/srep19587`) had 0 Excel/ZIP files on AWS S3 `pmc-oa-opendata` and returned **HTTP 503** on `www.nature.com`. No anti-bot or paywall bypass was attempted.

## 4. Privacy & Hygiene
- Raw third-party Excel `docProps/core.xml` creator/modifier usernames were **redacted** prior to reporting.
- Deliverable files verified programmatically for **zero server-path leaks** and **zero raw email leaks**.
