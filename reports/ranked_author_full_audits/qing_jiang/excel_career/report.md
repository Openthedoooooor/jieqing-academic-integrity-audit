# Rank 72 (R72) Modality 1 Full-Career Audit — Qing Jiang (蒋青)

## 1. Identity & Name Verification (CRITICAL CHECK)
- **Canonical English Name**: **Qing Jiang** (verified from ORCID `0000-0002-2552-9686` `given-names: "Qing"`, `family-name: "Jiang"`, `other-names: []`, and live Nature HTML of all 3 seeds: `Qing Jiang`).
- **Canonical Chinese Name**: **蒋青** (Director, Department/Division of Sports Medicine and Adult Reconstructive Surgery, Department of Orthopedic Surgery, Nanjing Drum Tower Hospital, Affiliated Hospital of Medical School, Nanjing University; Vice Dean, Medical School, Nanjing University).
- **Why OpenAlex showed `Qing Yan Jiang`**: OpenAlex profile `A5049981926` displays `Qing Yan Jiang` and reports `901` works because it is **over-merged with unrelated homonyms** (its `display_name_alternatives` explicitly include `Qiangqiang Li` and `Qingbing Jiang`). It was **not** trusted raw; strict affiliation + ORCID + labmate disambiguation was applied.
- **Seed Roles Verified via Live Nature HTML**:
  - `10.1038/s41467-025-59861-5` (*Nature Communications*, 2025): Qing Jiang = **`co_corresponding` (25/26)**; Baosheng Guo = `corresponding_last` (26/26).
  - `10.1038/s42255-024-00989-x` (*Nature Metabolism*, 2024): Qing Jiang = **`co_corresponding` (23/24)**; Baosheng Guo = `corresponding_last` (24/24).
  - `10.1038/s43587-026-01075-5` (*Nature Aging*, 2026): Qing Jiang = **`co_corresponding` (23/24, co-senior `na2`)**; Baosheng Guo = `corresponding_last` (24/24, `na2`).

## 2. Career Disambiguation Denominators
- **Sources**: ORCID Public API (`78` work groups) + PubMed E-utilities enriched Drum Tower / Sports Medicine / ORCID / Baosheng Guo corpus (`584` records) + Crossref (`19` ORCID-only DOIs + official-notice sweep on `388` DOIs). *(Note: EuropePMC timed out with HTTP 000 from R2 during the audit window.)*
- **Total Candidates Screened**: **`603`**
- **Kept Career Papers**: **`407`** (`seed_retained = 3/3`)
- **Purged Homonyms / Non-Target**: **`196`** (`no_qing_jiang_author`: 172, `purged_non_ortho_dept`: 18, `purged_non_drum_tower`: 6)
- **Split: Shared with R35 Baosheng Guo vs Independent**:
  - **Shared with R35 Baosheng Guo (`郭保生`)**: **`26`** (`corresponding_last`: 9, `co_corresponding`: 4, `middle`: 13)
  - **Independent of Baosheng Guo**: **`381`** (`corresponding_last`: 202, `co_corresponding`: 7, `first`: 5, `middle`: 166, `unknown`: 1)

## 3. Official Notices Sweep (Crossref + PubMed, Affiliation-Verified)
- **1 Retraction** (100% affiliation-verified as Nanjing Drum Tower Hospital Sports Medicine):
  - **`10.1111/iwj.14369`** (*International Wound Journal*, 2024; **`corresponding_last`**, **INDEPENDENT of Baosheng Guo**) — Retracted Apr 2025 (`10.1111/iwj.70672`).
- **11 Unique Corrected Articles** (all 100% affiliation-verified):
  - **Shared with Baosheng Guo (2)**:
    - `10.1038/s43587-026-01075-5` (*Nature Aging*, 2026; `co_corresponding` 23/24) → `10.1038/s43587-026-01156-5` (Jun 2026; **residual L1 persists**).
    - `10.1126/sciadv.adk6084` (*Science Advances*, 2024; `corresponding_last`) → `10.1126/sciadv.adr4798` (Jul 2024).
  - **Independent of Baosheng Guo (9)**:
    - `10.1016/j.bioactmat.2022.02.017` (*Bioactive Materials*, 2022; `corresponding_last`) → `10.1016/j.bioactmat.2022.04.018`.
    - `10.1002/psp4.12977` (*CPT Pharmacometrics Syst Pharmacol*, 2023; `corresponding_last`) → `10.1002/psp4.13187`.
    - `10.1002/cbic.201700068` (*ChemBioChem*, 2017; `middle`) → `10.1002/cbic.201700307`.
    - `10.18632/oncotarget.9034` (*Oncotarget*, 2016; `middle`) → `10.18632/oncotarget.27035`.
    - `10.21037/atm-20-4673` (*Ann Transl Med*, 2020; `middle`) → `10.21037/atm-2020-29`.
    - `10.1038/s41401-021-00646-z` (*Acta Pharmacol Sin*, 2022; `middle`) → `10.1038/s41401-022-01012-3`.
    - `10.1016/j.biomaterials.2014.06.055` (*Biomaterials*, 2014; `middle`) → `10.1016/j.biomaterials.2021.121304`.
    - `10.1021/acs.nanolett.1c04454` (*Nano Letters*, 2022; `middle`) → `10.1021/acs.nanolett.3c04196`.
    - `10.1021/acs.nanolett.4c03314` (*Nano Letters*, 2024; `middle`) → `10.1021/acs.nanolett.5c00421`.

## 4. Legal OA Source Data Excel OOXML Forensics Denominators
- **Nature Portfolio (`10.1038/*`) Articles Checked**: `26` (`24/26` live HTML HTTP 200; 2 older pre-2017 articles `jhg.2010.86`, `hgv.2016.41` unreachable).
- **Papers with Downloadable Source Data Excel/ZIP**: **`10`** (`65` `.xlsx` files audited + `4` legacy `.xls` files noted + `1` `.zip` archive extracted; **65/65 downloads succeeded**).

| Scope | `total_with_source_data` | `confirmed_l1` | `qualified_l2` | `audited_clean` | Notes |
|---|---:|---:|---:|---:|---|
| **All audited papers** | **10** (65 `.xlsx`, 4 `.xls`) | **3** | **1** | **6** | Incl. 1 legacy `.xls`-only (`srep46276`) |
| **Shared w/ Baosheng Guo** | **3** | **3** | **0** | **0** | All 3 known seeds (`co_corresponding`) |
| **Independent of Guo** | **7** | **0** | **1** | **6** | New L2: `s41467-026-74063-3` |
| **Role: `co_corresponding`** | **6** | **3** | **1** | **2** | 3/6 L1 + 1/6 L2 |
| **Role: `middle`** | **4** | **0** | **0** | **4** | 0/4 L1/L2 (100% clean/legacy) |

## 5. Confirmed L1 & Qualified L2 Findings (Raw OOXML, 0% FP Enforced)
### Shared with R35 Baosheng Guo (`co_corresponding`, 3 Confirmed L1)
1. **`10.1038/s43587-026-01075-5`** (*Nature Aging*, 2026; `co_corresponding` 23/24) — **RESIDUAL L1 post-correction** (`10.1038/s43587-026-01156-5`). `43587_2026_1075_MOESM16_ESM.xlsx` (`<f>=0`, `core.xml` modified `2026-05-29T18:16:47Z`): `Sheet1!AJ182:AJ187` vs `AK182:AK187` = **6/6 exact float match**.
2. **`10.1038/s42255-024-00989-x`** (*Nature Metabolism*, 2024; `co_corresponding` 23/24) — **Confirmed L1**. `42255_2024_989_MOESM6_ESM.xlsx` (`<f>=0`, `core.xml` modified `2023-12-23T06:00:38Z`): `Figure 3 S!G5:G74` vs `H5:H74` = **70/70 exact 6-digit decimal identical**.
3. **`10.1038/s41467-025-59861-5`** (*Nature Communications*, 2025; `co_corresponding` 25/26) — **Confirmed L1**. `41467_2025_59861_MOESM4_ESM.xlsx` (`<f>=0`): `Supplementary Figure 10`, `Sox9 C26:F30` vs `Acan H25:K29` = **19/20 exact match shifted up 1 row** (`C29=62.3` vs `H28=92.5`); plus `Sox9 D31:F31` vs `D25:F25` = **3/3 verbatim copy**.

### Independent of R35 Baosheng Guo (`co_corresponding`, 1 NEW Qualified L2 Source Data Duplication)
4. **`10.1038/s41467-026-74063-3`** (*Nature Communications*, 2026; **`co_corresponding` 17/18**, `guo=False`) — **Qualified L2 (raw replicate block duplication with fair-attribution note)**.
   - Workbook: `41467_2026_74063_MOESM4_ESM.xlsx` (`core.xml`: `creator = "shujie liu"`, `modified = "2026-04-03T09:58:40Z"`, workbook `<f>=899`, `Fig.S12` `<f>=6` in `EM7:EO8` only, **`<f>=0` inside target blocks**).
   - Exact cells: `Fig.S12`, `BO1` (`Fig. S12c, CeO2+H2O2-day 0 #2`, `BO3:CB533`) vs `DH1` (`Fig. S12c, CeO2+H2O2-day 0 #3`, `DH3:DU533`) = **`7,434 / 7,434` (100.0%) exact raw XML string match** across all 14 XPS columns × 531 rows (929.0 eV to 876.0 eV). All other replicate pairs match `0/531`.
   - **Fairness note**: Summary ratios in `Fig. S12d` (`EN4:EN6 = 0.297975, 0.308461, 0.282815`) are all distinct, consistent with an accidental duplicate-paste of replicate `#2` into the `#3` Source Data slot rather than necessarily distorting the summary statistic.

### Benign FP Traps Explicitly Excluded
- `s43587-024-00624-0` (*Nature Aging*, 2024; `middle`): GraphPad Prism Tukey's `Mean Diff.` repetition across `MOESM11 Supp Fig 20a/20b`, `MOESM7 Supp Fig 15b`, `MOESM23 ED7b`.
- `s41467-021-27529-5` (*Nature Communications*, 2021; `co_corresponding`): `Supp. Fig. 13b` main vs inset `Force (N)` replot; `Time (min)` sampling axes; shared `Electro-Ox` reference curve across `Fig. 2d/2f/Supp. Fig. 7a`.
- `s41467-025-59016-6` (*Nature Communications*, 2025; `co_corresponding`): Uniform `Fit.x`/`Hist.x` histogram bin axes; `Figure 3e` vs `3f` shared reference formulation curve.
- `s42255-024-00989-x` `MOESM9`: `Figure 6 C/D/F/G` 24-patient AD cohort split.
- `s41467-025-59861-5` `Figure 2!B3:B308` vs `M3:M308`: Arithmetic X-axis.
- `s43587-026-01075-5` `MOESM16` `B191:B230` vs `Z191:Z230`: Integer indices.
