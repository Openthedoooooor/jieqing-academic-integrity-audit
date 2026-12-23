# Full-Career Bibliography, Official Notice Census & OA Source Data Excel Audit — Zhuo-Wei Hu (胡卓伟, CAMS IMM)

- **Generated (UTC)**: `2026-12-23T17:21:32Z`
- **Primary Affiliation**: Institute of Materia Medica, Chinese Academy of Medical Sciences & Peking Union Medical College (CAMS IMM / PUMC), Beijing
- **Identifiers**: ORCID `0000-0001-8559-9371` | OpenAlex `A5064402983`
- **Protocol**: Legal OA APIs only; 13 benign FP traps actively tested; ZERO paywall/CAPTCHA bypass.

## 1. Full-Career Bibliography & Homonym Disambiguation

| Metric | Count |
|---|---:|
| Raw merged PubMed + OpenAlex candidate records | **182** |
| Homonyms purged from merged pool (`Capital Normal Univ`, `Jiaxing Univ`, `Hubei Minzu Univ`, `Guangzhou No. 8`, etc.) | **10** |
| Separate Notice records (Errata/Corrigenda/Retraction Notes linked to parent) | **7** |
| **Disambiguated True Career Corpus (`true_career_corpus_n`)** | **165** (`1983–2026`) |
| External major homonym cluster excluded (not merged into pool) | **Capital Normal University** (`A5103111526`, 62 works, ORCID `0000-0001-9569-1016`, + split profiles) |
| Papers with `PMCID` / `is_oa=True` / `10.1038/*` | **55** / **72** / **17** |
| Author Role Breakdown (true career corpus) | `last_author`: **101** \| `first_author`: **15** \| `middle_coauthor`: **45** \| `corresponding_other_pos`: **4** \| `unknown_pos`: **0** |

## 2. Official Retractions, EOCs & Corrections Census (100% Career Sweep)

Live **PubMed `CommentsCorrectionsList`** + **Crossref `updated-by` / `relation`** sweep (`131/134` DOIs HTTP 200; **100% agreement** between PubMed and Crossref):

- **Retractions**: **2** (`1` last_author, `1` middle_coauthor)
- **Expressions of Concern (EOCs)**: **0**
- **Editor's Notes**: **0**
- **Corrections / Errata / Corrigenda**: **8 notices across 7 distinct papers**

| Type | Year | Parent PMID | Parent DOI | Journal | Hu Role | Notice Date | Notice DOI / PMID | Verified Reason / Note |
|---|---:|---|---|---|---|---|---|---|
| **Retraction** | 2009 | `19654875` | `10.1371/journal.pone.0006520` | *PLoS One* | `last_author` | 2025-06-18 | `10.1371/journal.pone.0326513` (`PMID 40531849`) | Official PLOS One retraction (verified on PubMed & Crossref). |
| **Retraction** | 2017 | `28488695` | `10.1038/ncomms15207` | *Nat Commun* | `middle_coauthor (18/21)` | 2025-10-07 | `10.1038/s41467-025-64654-x` (`PMID 41057331`) | Editors retracted article due to image duplications/overlaps across Fig. 1b, Fig. 3d, Fig. S2b/c/e, Fig. S5, and western blots. |
| Erratum | 2011 | `21841134` | `10.4049/jimmunol.1004081` | *J Immunol* | `last_author` | 2014-11-15 | `J Immunol 2014;193(10):5345-6` | Published Erratum (no DOI indexed). |
| Correction | 2012 | `22808256` | `10.1371/journal.pone.0040763` | *PLoS One* | `last_author` | 2012-10-11 | `10.1371/annotation/e82f77a8-3d29-44be-a9ef-7abc6c7e584a` | Author name spelling correction (`Fan, Guochang` → `Fan, Guo-Chang`). |
| Erratum | 2016 | `26799652` | `10.1080/15548627.2015.1100356` | *Autophagy* | `middle_coauthor` | 2016-02-22 | `10.1080/15548627.2016.1147886` (`PMID 26902590`) | Author name correction in consortium guidelines (`Selliez` → `Seiliez`). |
| Corrigendum | 2016 | `26950165` | `10.1016/j.biomaterials.2016.02.025` | *Biomaterials* | `middle_coauthor` | 2020-12-01 | `10.1016/j.biomaterials.2020.120372` (`PMID 32949834`) | Corrigendum #1 (paywalled body). |
| Corrigendum | 2016 | `26950165` | `10.1016/j.biomaterials.2016.02.025` | *Biomaterials* | `middle_coauthor` | 2021-02-01 | `10.1016/j.biomaterials.2020.120619` (`PMID 33388154`) | Corrigendum #2 (paywalled body). |
| Erratum | 2019 | `31471107` | `10.1016/j.immuni.2019.06.014` | *Immunity* | `last_author` | 2025-07-08 | `10.1016/j.immuni.2025.06.015` (`PMID 40562039`) | Erratum in *Immunity* 58(7):1869 (paywalled body). |
| Corrigendum | 2020 | `31931029` | `10.1016/j.canlet.2020.01.004` | *Cancer Lett* | `last_author` | 2025-02-28 | `10.1016/j.canlet.2024.217434` (`PMID 39742989`) | Corrigendum in *Cancer Lett* 611:217434 (paywalled body). |
| Erratum | 2021 | `34407391` | `10.1016/j.immuni.2021.06.008` | *Immunity* | `last_author` | 2021-10-12 | `10.1016/j.immuni.2021.09.009` (`PMID 34644559`) | Erratum in *Immunity* 54(10):2433–2435 (paywalled body). |

## 3. Complete OA Source Data Excel Audit (75 OA/PMC/Springer Papers Probed → 4 Papers / 5 Workbooks)

Other `10.1038/*` papers verified to contain NO Excel Source Data: `10.1038/s42255-022-00634-5` (*Nat Metab* 2022, 18 PDF-only MOESMs), `10.1038/s41388-018-0172-9` (*Oncogene* 2018, DOCX-only), `10.1038/s41392-020-00255-y` (*STTT* 2020, DOCX-only), `10.1038/ncomms8951` (2015, PDF/AVI-only), `10.1038/ncomms15207` (2017 retracted, PDF-only).

### Clean Denominator & Yield Summary
- **Total OA Source Data Excel Papers**: **4** (`5` workbooks, `20,622` numeric cells)
  - **`CONFIRMED_PRIORITY_L1`**: **2 / 4** (`1` last_author, `1` middle_coauthor)
  - **`QUALIFIED_L1_ALT_POSSIBLE`**: **1 / 4** (`1` last_author)
  - **`CLEAN`**: **1 / 4 (`25.0%`)** — `PMID 32694521` (*Nat Commun* 2020, `last_author 17/17`)

### Per-Paper Raw OOXML Verdicts

| PMID | DOI | Year | Role | WBs (`<f>`) | Verdict | Exact Primary Evidence & FP-Trap Adjudication |
|---|---|---|---|---|---|---|
| `31844113` | `10.1038/s41467-019-13700-6` | 2019 | `last_author (20/20)` | 1 (`0`) | **`CONFIRMED_PRIORITY_L1`** *(NEW)* | `MOESM3` (`<f>=0`, 33 sheets, 3,422 nums): **Exact 6/6-cell 7-significant-digit cross-sheet replicate clone** across two distinct experimental modalities: `Fig.3 Data` (`Fig.3f` MCF7 SOX2 Luc RLA) `CTRL-shRNA` (`B52:B54`: `1.06003, 1.009687, 0.9302831`) & `TRIB3-shRNA1` (`C52:C54`: `0.6620616, 0.6409814, 0.581623`) == `Fig.S10 Data` (`Data2` stapled peptide) `Pep2-con` (`C35:C37`) & `Pep2-Ae` (`D35:D37`). FP-4 midpoint hits in `Fig.2/3/6` verified benign (`Mean ± SD`) and excluded. |
| `32694521` | `10.1038/s41467-020-17385-0` | 2020 | `last_author (17/17)` | 1 (`0`) | **`CLEAN`** | `MOESM4` (`<f>=0`, 29 sheets, 9,746 nums): 0 cross-sheet replicate clones, 0 row/col clones, 0 midpoints, 0 offsets/ratios. 5+-digit keyboard runs: `obs=1` vs `exp=0.482` (`Poisson p=0.3826`, smooth spectral curve). `Fig.8 Data` repeating decimals = legitimate `log10(2)` dose grid (FP-2); `Fig.1/S1` = same dataset shifted 1 row (FP-2). |
| `33298911` | `10.1038/s41467-020-20107-1` | 2020 | `last_author (17/17)` | 1 (`29`, target `0`) | **`QUALIFIED_L1_ALT_POSSIBLE`** *(NEW)* | `MOESM4` (`29` formulas elsewhere, `0` in target range, 26 sheets, 3,912 nums): `Fig 1.data` (`Fig 1h MycEm` LN weight `R4:R6`: `0.1005, 0.1179, 0.1493`) == `Fig 7 and 8.data` (`Fig. 7c PCON` `F4:F6`: `0.1005, 0.1179, 0.1493`); immediately below in **same column**, `F7:F9` = `[0.2005, 0.1179, 0.1493]` (single-digit edit `0.1005→0.2005` + exact 4-dp clone of `0.1179, 0.1493`). Keyboard runs clean (`p=0.7008`). |
| `38172124` | `10.1038/s41467-023-44270-3` | 2024 | `middle_coauthor (17/20)` | 2 (`0`) | **`CONFIRMED_PRIORITY_L1`** *(re-verified)* | `MOESM4` is CLEAN (110 nums). `MOESM6` (`<f>=0`, 13 sheets, 3,432 nums): hardcoded keyboard walks — `Supplementary Fig. 5 graphs!B20=94.567891` & `C22=34.567891` share **identical 6-dp ascending tail `.567891`** across distinct groups (`B18=128.145675`, `B19=108.76589`); `Fig. 5 graphs!J6=6.543216468` (`54321`). `5+-digit runs`: `obs=3` vs `exp=0.502` (`Poisson p=0.01452`). `Fig. 5` `CON` clones = legitimate FP-2 shared control (excluded). **Role separated**: middle co-author (`17/20`). |
