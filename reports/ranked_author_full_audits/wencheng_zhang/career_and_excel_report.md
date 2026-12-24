# Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel Audit: R30 Wencheng Zhang (张文成)

- **ORCID**: `0000-0002-9416-6540`
- **OpenAlex ID**: `A5101841324`
- **Primary Affiliation**: Key Laboratory of Cardiovascular Remodeling and Function Research, Qilu Hospital of Shandong University
- **Earlier Verified Affiliation**: University of Oklahoma Health Sciences Center (Ming-Hui Zou lab, ~2013–2015)

## 1. Identity Disambiguation
- **Total merged candidate records** (ORCID + OpenAlex + EuropePMC + PubMed): **590**
- **Verified career papers**: **96** (`2009–2027`)
- **Purged homonyms**: **494**
  - `pubmed_initial_homonym_not_wencheng`: `444` (broad `"Zhang W"` query returning Wei Zhang, Wen Zhang, etc.)
  - `homonym_affiliation_capf_tianjin_other`: `49` (Logistics University of CAPF biomaterials/nanocarriers Wencheng Zhang + Tianjin Medical University Cancer Institute radiation oncology Wencheng Zhang)
  - `homonym_biomaterials_journal_no_qilu_aff`: `1`
- **All 4 master-ledger DOIs retained (all last-corresponding author)**:
  - `10.1038/s41419-021-03671-2` (*Cell Death Dis* 2021, `9/9` last corr — prior Q/sequence record; no Source Data Excel posted)
  - `10.1038/s41467-023-36409-z` (*Nat Commun* 2023, `13/13` last corr — L1 Excel)
  - `10.1038/s41467-023-41567-1` (*Nat Commun* 2023, `16/16` last corr — L1 Excel)
  - `10.1038/s41467-026-71198-1` (*Nat Commun* 2026, `11/11` last corr — L1 Excel)

## 2. Official Notices Sweep
- **Crossref DOIs checked**: `91`
- **Retractions**: **0**
- **Expressions of Concern (EOCs)**: **0**
- **Distinct papers with Corrigenda / Author Corrections / Errata**: **9** (`36` linked PubMed/Crossref records)
  - `10.1038/s41467-019-10348-0` → Author Correction `10.1038/s41467-026-79109-0` (Nov 4, 2026 — **explicitly admits copy-paste duplication in Fig. 3g and Supp. Fig. 2d Source Data!**)
  - `10.1074/jbc.M114.616441` → Correction `10.1074/jbc.aac119.009646` (2019, Retraction Watch + publisher)
  - `10.1089/hum.2018.059` → Correction `10.1089/hum.2018.059.correx` (Jul 2023)
  - `10.1186/s13287-018-1111-y` → Correction `10.1186/s13287-024-03662-y` (Feb 2024)
  - `10.1016/j.yjmcc.2020.03.017` → Corrigendum `10.1016/j.yjmcc.2021.11.012` (Feb 2022)
  - `10.1111/jcmm.16199` → Correction `10.1111/jcmm.17194` (Mar 2022)
  - `10.1002/ctm2.854` → Erratum `10.1002/ctm2.1306` (Jun 2023)
  - `10.1038/s41467-023-36409-z` → Author Correction `10.1038/s41467-023-38092-6` (Apr 2023 — **grant number only**)
  - `10.1007/s00109-026-02660-2` → Correction `10.1007/s00109-026-02673-x` (Apr 2026)

## 3. Legal OA Source Data Excel OOXML Audit (100% Clean Denominators)
- **Original research articles with Source Data `.xlsx` harvested & audited**: **5** (`9` `.xlsx` total incl. 1 Author Correction workbook; `0` `.xls`; `27,108` numeric cells; **`0` `<f>` formulas**)
- **Confirmed HARD L1 (Last/Corresponding Author)**: **4 / 5 (`80.0%`)**
  - **NEW (not in prior master ledger)**: **1** (`10.1038/s41467-019-10348-0`)
  - **Previously logged seed/ledger L1**: **3** (`10.1038/s41467-023-36409-z`, `10.1038/s41467-023-41567-1`, `10.1038/s41467-026-71198-1`)
- **Confirmed HARD L1 (Middle Author)**: **0 / 5**
- **Audited CLEAN (Original Article)**: **1 / 5** (`10.1186/s11658-026-00924-w`, `11/14` middle author, `1,105` numeric cells, `0` formulas)
- **Author Correction revised workbook**: **1** (`10.1038/s41467-026-79109-0`, **RESIDUAL_L1_IN_CORRECTION** — fixed 3 admitted copy-paste cells in Fig 3g/S2d, left both Fig 2a longitudinal mouse weight clones untouched)
- **Qualified L2 (Excel)**: **0**

## 4. Exact Cell-Level Proof Summary (All Hard L1s Have `<f>=0`)

| DOI | Year | Role | Verdict | Exact Verbatim Proof |
|---|---|---|---|---|
| `10.1038/s41467-019-10348-0` | 2019 | 16/16 last corr | **CONFIRMED_L1_NEW** | `Figure 2a` (`f=0`): `O7:O11` (HuRAKO N2) == `T7:T11` (HuRAKO N7) `[23.4, 25.8, 28.3, 31.4, 32.6]` (`log10P=-8.5`, weeks 0/2/14/16 differ); `F5:F8` (CTR N5) == `U5:U8` (HuRAKO N8) `[15.8, 19.8, 23.2, 24.8]` (`log10P=-6.8`, across genotypes); PLUS Nov 2026 Author Correction `10.1038/s41467-026-79109-0` admitted copy-paste in `Fig 3!G331` (`0.779165→0.742262`), `Fig 3!O331` (`0.063548→0.138954`), `Sup Fig 2!E10` (`0.589259→0.564326`). |
| `10.1038/s41467-023-36409-z` | 2023 | 13/13 last corr | **CONFIRMED_L1_SEED** | `Figure 8` (`f=0`): 4 complete 4-replicate columns (16 6-sig-fig values) cloned verbatim: `AG5:AG8==AZ5:AZ8`, `AJ5:AJ8==AS5:AS8`, `AM5:AM8==AV5:AV8`, `AP5:AP8==AY5:AY8` (`log10P=-19.05` to `-22.0`). Uncorrected by grant-only Correction `s41467-023-38092-6`. |
| `10.1038/s41467-023-41567-1` | 2023 | 16/16 last corr | **CONFIRMED_L1_SEED** | `Figure 7` (`f=0`): 8 complete 6-value columns (48/48 qPCR values) bit-exact cloned across two different drug experiments (`L5:S10 == BJ5:BQ10`, `log10P=-29.7` to `-32.6`); plus `Figure 3` `BH6:BH9==BP6:BP9` `[24.975, 25.827, 25.142, 24.772]`. |
| `10.1038/s41467-026-71198-1` | 2026 | 11/11 last corr | **CONFIRMED_L1_LEDGER** | `Figure 3b` P65 (`f=0`): Replicate 2 `D12:D14` == Replicate 3 `E12:E14` bit-exact 3×6-decimal clone `[1.032039, 1.013510, 0.912890]` (`log10P=-16.5`) while 20/40/60 min differ. |
| `10.1186/s11658-026-00924-w` | 2026 | 11/14 middle | **CLEAN** | 2 `.xlsx`, 1,105 numeric cells, 0 formulas, 0 anomalies. |
