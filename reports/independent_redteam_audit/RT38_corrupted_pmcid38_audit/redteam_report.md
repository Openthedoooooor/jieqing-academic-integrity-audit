# RT-38 Independent Red Team Report: Audit of All 38 Corrupted-PMCID Rows & 10 LLM-Drifted Titles

**Date (UTC):** 2026-12-21  
**Target:** `live_unique_l1_papers_master.csv` (38 corrupted-PMCID rows + 10 LLM-drifted titles flagged by RT-25)  
**Verification:** Local provenance trace across all originating `cluster_C*` JSON/CSV/MD files + live R2 sweep (NCBI `idconv`, EuropePMC REST API, Springer/Nature OA pages, live `MOESM` lists, and live full-text keyword checks).

## Executive Verdict

| Cohort | Total | `METADATA_*_ONLY — EVIDENCE MATCHES DOI` | `CRITICAL_WRONG_PAPER_ATTRIBUTION — RETRACT_CLAIM_FP` | Wrong-Paper FP Rate |
|---|---:|---:|---:|---:|
| Corrupted-PMCID rows (master CSV) | **38** | **38 (100%)** | **0 (0%)** | **0.0%** |
| LLM-drifted titles (RT-25) | **10** | **10 (100%)** | **0 (0%)** | **0.0%** |

**Bottom line:** **ZERO** papers were mis-audited against the *Weddell seal genome*, *widow spiders*, *Demodex nipple sinus*, or *DEEPred*. Every single scanner fetched and audited the **real DOI's Source Data workbook**. However, this exposes a **severe systemic metadata-integrity bug**: in **37/38** cases, the wrong `PMCID` was already written into the originating cluster report JSON/CSV (`38th`: `10.1038/s41467-024-54488-4`, wrong PMCID `PMC11584716` introduced during merge/C235 ingestion; and `[04]` `10.1038/s41556-026-01926-8` scraped `PMC8650955` from a prose comparison note citing Xiuwu Bian 2021 NCB).

## Evidence Proof Breakdown (38/38 Corrupted-PMCID Rows)

- **38 / 38** originating cluster JSONs recovered locally; **38 / 38** reference the real DOI's Source Data workbook.
- **34 / 38** cite an explicit `MOESM*_ESM.xlsx` filename **live-verified** to exist on the real DOI's `nature.com/articles/<suffix>` page.
- **4 / 38** cite an unpacked `.xlsx` inside a live `MOESM*_ESM.zip` on the real DOI's Nature page, **all 4 independently confirmed** by live full-text keyword counts:
  - `10.1038/s41467-026-75772-5` (`PMC13493974`): `gemcitabine` (143), `PDAC` (85), `senescence` (128), `CCK-8` (1), `Yinmo Yang` (8), `MOESM4_ESM.zip`
  - `10.1038/s41467-026-77785-6` (`PMC13680509`): `Araliaceae` (181), `Panax` (60), `leaf area` (12), `SLA` (19), `MOESM3_ESM.zip` / `MOESM6_ESM.zip`
  - `10.1038/s41467-024-52678-8` (`PMC11442894`): `NKX3.1` (122), `TPM1` (2), `MYH11` (11), `iMPC` (212), `mural` (196), `MOESM7_ESM.zip`
  - `10.1038/s41467-023-42341-z` (`PMC10576099`): `DDR1` (474), `YAP` (114), `F-actin` (3), `endothelial` (115), `MOESM7_ESM.zip`
- **True PMCID backfill (live NCBI `idconv` + EuropePMC):** **36/38** have a real live PMCID to backfill; **2/38** (`10.1038/s41418-026-01927-y`, `10.1038/s41556-026-01926-8`) have **no PMCID yet** and must be cleared to blank.

### Top-100 Impacted Rows
- **Rank #24** `10.1038/s41467-019-10004-7`: wrong `PMC6517386` (*DEEPred*) → true **`PMC6517429`**; workbook `41467_2019_10004_MOESM12_ESM.xlsx` live-verified on real DOI.
- **Rank #74** `10.1038/s41467-022-28611-2` (Jie Qiao): wrong `PMC8854659` (*Weddell seal genome*) → true **`PMC8854395`**; workbook `41467_2022_28611_MOESM4_ESM.xlsx` live-verified on real DOI.

## All 38 Corrupted-PMCID Rows (Correction Table)

| # | DOI | Top-100 | Wrong PMCID (Unrelated Paper) | True Live PMCID | Origin Workbook | Live Check |
|---:|---|---:|---|---|---|---|
| 1 | `10.1038/s41418-026-01927-y` | - | `PMC13786416` (`10.1002/pd.70278`) | `NONE` | `41418_2026_1927_MOESM4_ESM.xlsx` | MOESM_LIVE |
| 2 | `10.1038/s42003-026-10332-7` | - | `PMC13479370` (`10.1098/rsbl.2026.0211`) | `PMC13554194` | `42003_2026_10332_MOESM2_ESM.xlsx :: Sheet1 (miR-` | MOESM_LIVE |
| 3 | `10.1038/s41592-025-02962-2` | - | `PMC12904789` (`10.1038/s41592-025-02909-7`) | `PMC12791016` | `41592_2025_2962_MOESM15_ESM.xlsx; 41592_2025_296` | MOESM_LIVE |
| 4 | `10.1038/s41556-026-01926-8` | - | `PMC8650955` (`10.1038/s41556-021-00796-6`) | `NONE` | `41556_2026_1926_MOESM25_ESM.xlsx` | MOESM_LIVE |
| 5 | `10.1038/s41467-026-71189-2` | - | `PMC13022878` (`10.1021/jacs.6c00565`) | `PMC13219654` | `41467_2026_71189_MOESM4_ESM.xlsx :: Figure 3 (Fi` | MOESM_LIVE |
| 6 | `10.1038/s41467-026-73071-7` | - | `PMC13063400` (`10.1007/s10803-025-06960-3`) | `PMC13389195` | `41467_2026_73071_MOESM4_ESM.xlsx` | MOESM_LIVE |
| 7 | `10.1038/s41467-026-75772-5` | - | `PMC13433754` (`10.3389/fimmu.2026.1815122`) | `PMC13493974` | `Source_Data_2-main_figure.xlsx & Source_Data_3-s` | ZIP+KW_LIVE |
| 8 | `10.1038/s41467-026-76664-4` | - | `PMC13549659` (`10.21142/2523-2754-1403-2026-294`) | `PMC13598132` | `41467_2026_76664_MOESM4_ESM.xlsx` | MOESM_LIVE |
| 9 | `10.1038/s41467-026-77785-6` | - | `PMC13548891` (`10.1002/smll.74550`) | `PMC13680509` | `Supplementary_Data.xlsx :: S11 (Specific leaf ar` | ZIP+KW_LIVE |
| 10 | `10.1038/s42003-025-07997-x` | - | `PMC11965239` (`10.1007/s11065-024-09631-9`) | `PMC11965370` | `nat_42003_2025_7997_MOESM3_ESM.xlsx` | MOESM_LIVE |
| 11 | `10.1038/s41467-025-64149-9` | - | `PMC12518414` (`10.1007/s10539-025-09998-w`) | `PMC12518824` | `41467_2025_64149_MOESM4_ESM.xlsx` | MOESM_LIVE |
| 12 | `10.1038/s41586-024-08307-x` | - | `PMC11711092` (`10.1038/s41586-024-08169-3`) | `PMC11711094` | `41586_2024_8307_MOESM11_ESM.xlsx` | MOESM_LIVE |
| 13 | `10.1038/s41586-024-08540-4` | - | `PMC12158756` (`10.1038/s41586-025-08866-7`) | `PMC11946885` | `41586_2024_8540_MOESM12_ESM.xlsx` | MOESM_LIVE |
| 14 | `10.1038/s41556-025-01760-4` | - | `PMC12527942` (`10.1038/s41586-025-09376-2`) | `PMC12527916` | `41556_2025_1760_MOESM31_ESM.xlsx` | MOESM_LIVE |
| 15 | `10.1038/s41467-025-56147-8` | - | `PMC11742856` (`10.1007/s10911-025-09574-8`) | `PMC11742876` | `41467_2025_56147_MOESM20_ESM.xlsx` | MOESM_LIVE |
| 16 | `10.1038/s41467-025-61199-x` | - | `PMC12255873` (`10.7759/cureus.85889`) | `PMC12267439` | `41467_2025_61199_MOESM4_ESM.xlsx :: Figure 8F & ` | MOESM_LIVE |
| 17 | `10.1038/s41467-025-65692-1` | - | `PMC12657682` (`10.1007/s12672-025-04023-8`) | `PMC12660754` | `41467_2025_65692_MOESM7_ESM.xlsx :: Fig 4 (formu` | MOESM_LIVE |
| 18 | `10.1038/s41467-024-44714-4` | - | `PMC10796953` (`10.1016/j.jacig.2023.100199`) | `PMC10805922` | `41467_2024_44714_MOESM4_ESM.xlsx :: Figure S13 (` | MOESM_LIVE |
| 19 | `10.1038/s41467-024-45222-1` | - | `PMC10828070` (`10.1016/j.heliyon.2024.e24557`) | `PMC10827748` | `41467_2024_45222_MOESM5_ESM.xlsx` | MOESM_LIVE |
| 20 | `10.1038/s41467-024-48418-7` | - | `PMC11111777` (`10.1038/s41598-024-62338-y`) | `PMC11109203` | `41467_2024_48418_MOESM6_ESM.xlsx (FigureS10)` | MOESM_LIVE |
| 21 | `10.1038/s41467-024-49549-7` | - | `PMC11164935` (`10.1038/s41398-024-02958-0`) | `PMC11183137` | `41467_2024_49549_MOESM9_ESM.xlsx` | MOESM_LIVE |
| 22 | `10.1038/s41467-024-50464-0` | - | `PMC11258283` (`10.1038/s41467-024-50385-y`) | `PMC11271479` | `41467_2024_50464_MOESM8_ESM.xlsx (Fig. 1, 3, 4, ` | MOESM_LIVE |
| 23 | `10.1038/s41467-024-52678-8` | - | `PMC11443052` (`10.1038/s41531-024-00793-0`) | `PMC11442894` | `Lee_Source_Data_Figures.xlsx :: Figure 4F (formu` | ZIP+KW_LIVE |
| 24 | `10.1038/s41467-024-54488-4` | - | `PMC11584716` (`10.1038/s41467-024-54513-6`) | `PMC11584794` | `41467_2024_54488_MOESM4_ESM.xlsx (Source Data)` | MOESM_LIVE |
| 25 | `10.1038/s41467-024-55033-z` | - | `PMC11655644` (`10.1038/s41420-024-02265-z`) | `PMC11652630` | `41467_2024_55033_MOESM7_ESM.xlsx (uL4m-FLAG Rep2` | MOESM_LIVE |
| 26 | `10.1038/s42003-023-04735-z` | - | `PMC10066202` (`10.1038/s41598-023-32347-4`) | `PMC10070494` | `nat_42003_2023_4735_MOESM3_ESM.xlsx` | MOESM_LIVE |
| 27 | `10.1038/s42003-023-04830-1` | - | `PMC10121599` (`10.1038/s42003-023-04769-3`) | `PMC10124930` | `nat_42003_2023_4830_MOESM4_ESM.xlsx` | MOESM_LIVE |
| 28 | `10.1038/s41467-023-39009-z` | - | `PMC10287708` (`10.1038/s41392-023-01446-z`) | `PMC10290143` | `41467_2023_39009_MOESM4_ESM.xlsx :: Fig. 4f vs F` | MOESM_LIVE |
| 29 | `10.1038/s41467-023-39958-5` | - | `PMC10359471` (`10.3389/fphys.2023.1239219`) | `PMC10359415` | `41467_2023_39958_MOESM6_ESM.xlsx` | MOESM_LIVE |
| 30 | `10.1038/s41467-023-42341-z` | - | `PMC10575948` (`10.1038/s41467-023-41948-6`) | `PMC10576099` | `432141_2_supp_8119989_s1443x.xlsx :: Figure S1C ` | ZIP+KW_LIVE |
| 31 | `10.1038/s41467-022-28611-2` | 74 | `PMC8854659` (`10.1038/s42003-022-03089-2`) | `PMC8854395` | `41467_2022_28611_MOESM4_ESM.xlsx` | MOESM_LIVE |
| 32 | `10.1038/s41467-021-23823-4` | - | `PMC8211709` (`10.1038/s41467-021-24087-8`) | `PMC8213717` | `41467_2021_23823_MOESM6_ESM.xlsx` | MOESM_LIVE |
| 33 | `10.1038/s41467-021-21964-0` | - | `PMC7955079` (`10.1038/s41598-021-85297-0`) | `PMC7960722` | `41467_2021_21964_MOESM3_ESM.xlsx` | MOESM_LIVE |
| 34 | `10.1038/s41467-019-14027-y` | - | `PMC6954241` (`10.1038/s41419-019-2212-y`) | `PMC6954252` | `41467_2019_14027_MOESM9_ESM.xlsx / Fig 6e + 4146` | MOESM_LIVE |
| 35 | `10.1038/s41467-019-14186-y` | - | `PMC6981140` (`10.1038/s41598-020-58055-x`) | `PMC6981167` | `41467_2019_14186_MOESM3_ESM.xlsx` | MOESM_LIVE |
| 36 | `10.1038/s41467-020-17525-6` | - | `PMC7381629` (`10.1038/s41467-020-17544-3`) | `PMC7382445` | `41467_2020_17525_MOESM4_ESM.xlsx` | MOESM_LIVE |
| 37 | `10.1038/s41467-020-19691-z` | - | `PMC7680119` (`10.2147/ijn.s281976`) | `PMC7679402` | `083020_NCOMMS-19-1158189B_Source_Data.xlsx (from` | MOESM_LIVE |
| 38 | `10.1038/s41467-019-10004-7` | 24 | `PMC6517386` (`10.1038/s41598-019-43708-3`) | `PMC6517429` | `41467_2019_10004_MOESM12_ESM.xlsx` | MOESM_LIVE |

## Audit of 10 LLM-Drifted Titles (RT-25)

All 10 ledger titles show paraphrasing or hallucinated phrases from LLM summarization, **NOT** wrong-paper auditing. Notable live checks:
- **`10.1038/s41467-023-41609-8` (T06, Peng Shi):** Looked suspicious (*"Engineered apoptotic bodies for enhanced colitis therapy"* vs canon *"Nongenetic surface engineering of mesenchymal stromal cells..."*), but live Nature full text confirms `colitis` (18), `MAV` (46), `mesenchymal` (123), `Peng Shi` (11), `Tenghui Ye` (7), `Fig. 5` (2), `body weight` (5), `PBS` (26), and `MOESM4_ESM.xlsx`. Only the word `apoptotic` (0 hits) was hallucinated in the title.
- **`10.1038/s41467-025-60677-6` (T04):** *"tumor suppressor in breast cancer"* hallucinated (`breast cancer`=0); real paper is keratinocytes (`90`), `CFAP100` (`258`), `Flag-CFAP100` (`2`).
- **`10.1038/s44319-024-00092-y` (T05):** *EMBO Reports* (404 on nature.com); verified via EuropePMC `PMC10933415` / `PMID 38351372`. Ledger title drifted to *"Loss of HDAC6..."* and master CSV `evidence_brief` is blank (should be repaired from `cluster_C24_sdu_nankai` / `sweep_seq_jieqing_wave5`).
- **Remaining 7** (`s41419-025-07438-x`, `db24-0701`, `s41551-024-01208-4`, `s41467-021-21963-1`, `s42255-020-00289-0`, `s41467-019-12145-1`, `s41586-025-08656-1`): All confirmed live on their real DOIs.

## Mandatory Remediation
1. Replace all 38 wrong `pmcid` values in `live_unique_l1_papers_master.csv` and in all originating cluster JSON/CSV files using `verdicts.json` (`36` true PMCIDs + `2` blanks).
2. Replace all 10 paraphrased/drifted `title` fields with canonical live Crossref/EuropePMC titles (and forbid LLM-generated titles/PMCIDs in all future cluster scripts; enforce automated `idconv` cross-field assertion on merge).
3. Fix the `PMC\d+` regex scraper bug that captured comparison-note PMCIDs (like `PMC8650955` in `[04]`).
