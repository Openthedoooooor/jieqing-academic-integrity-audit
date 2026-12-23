# RT-21 Independent Red Team Stress-Test: Bo Huang (`黄波`) 21-Paper Dossier

**Closure Verdict: `FAIL — NOT CLOSED` (Evidence holds 11/11; Master CSV sync, NCBI script reliability, and Rule #6 hygiene FAIL)**

## 1. Scientific Evidence Verdict (All 11 Priority Papers Survive Hostile Re-Verification)
- **`CONFIRMED_PRIORITY_L1`: 11/11** (`02, 03, 04, 05, 07, 08, 09, 10, 17, 19, 20`)
- **`ALREADY_CORRECTED_OR_EOC`: 1/1** (`21`, 2025-08-15 EOC `10.1038/s41467-025-62941-1`)
- **`QUALIFIED_L1_ALT_POSSIBLE`: 9/9** (`01, 06, 11, 12, 13, 14, 15, 16, 18`)
- **`RETRACT_CLAIM_FP`: 0**

### A. 5 BLAST Priority Papers (Re-verified on R1 against RefSeq RNA + Ensembl gDNA ±10 kb)
- **03** (*Protein & Cell* 2026): `hTPC1 #2` -> `TPCN2` (`NM_139075.4`, 0-mm); `h-β-actin` -> `ACTN1` (`NM_001102.4`, 211 bp, 0/0-mm); `h-Siglec-15` -> mouse `Siglec15` (`NM_001101038.2`, 80 bp, 0/0-mm).
- **05** (*Immunity* 2025): `hNANOG` -> `NANOGNB` (`NM_001145465.1`, 76 bp, 0/0-mm; `NANOG` gDNA ±10kb `NO_HIT`); `hGapdh` -> mouse `Gapdhs` (`NM_001290631.1`, 213 bp, 0/0-mm; `GAPDH` gDNA ±10kb `NO_HIT`).
- **10** (*Nat Immunol* 2023): `Fli1` `F` matches mouse `Fli1` (`NM_008026.6`, 190–211+, 0-mm; gDNA `False` due to splice junction); `R` matches mouse `Runx1` (`NM_001111021.2`, 720–700-, 0-mm). True cross-chromosome chimeric pair.
- **17** (*Immunity* 2019): `hTGFB1` -> `BMP7` (`NM_001719.3`, 160 bp, 0/0-mm; `TGFB1` gDNA ±10kb `NO_HIT`). (Fair attribution: Zhuo-Wei Hu last author; Bo Huang 20/21.)
- **19** (*Cancer Cell* 2016): `mCxcl1` -> `Cxcl15` (`NM_011339.2`, 183 bp, 0/0-mm; `Cxcl1` gDNA ±10kb `NO_HIT`). (Fair attribution: co-corresponding w/ Xuetao Cao; Bo Huang 7/10.)
- **13** (*Cancer Res* 2021, Qualified control check): All 5 human primers (`ALDH1A1, SOX2, NANOG, POU5F1, KLF4`) + mouse `Actb` (`154 bp`) confirmed 0/0-mm.

### B. 5 Excel Priority Papers (Re-verified directly from raw `.xlsx`/`.xls` files)
- **02** (*Nat Chem Biol* 2026): `MOESM11`/`MOESM27` `<f>=0`; `6b` KO vs WT **`132/132` integer diffs**; WT R5–R7 `+45.003` and R8–R13 `+55.003` AP; `6a Y:AD − 6b C:H` = `+300/+100/+300`; Ext Fig 9g `H/F` mean `1.15400001` (**minor caveat**: `max|H-1.154F|=0.000810`, not exact equality).
- **04** (*Sci Transl Med* 2025): `Data File S1` `Fig5` `<f>=0` (2 formulas in `Fig4 `); midpoints (tol `5e-5`): `Ctrl 30/30, MP 29/30, Succ 30/30, SMP 11/30` = **`100/120`**; ECAR `M−F` R3..17 all `~+10.0` (max dev `4e-5`).
- **07** (*Nat Immunol* 2024): `MOESM8 Fig. 4f` `<f>=0`: Vehicle D7→9 **`8/8` exact `+90.0000000000`**; LC D15→17 **`5/8` exact `+300.0000000000` + `2/8` `+300.0000005000`** (1 at `-37.271744` — minor rounding caveat vs CSV "7/8 exact"); `CD8+ T + LC` D9→11 **`7/8` exact `+60.0000000000`** (1 at `-1.689307`).
- **08** (*JCI* 2023): `sdval.xlsx` `45` formulas all in `Fig2`/`SuppFig2`, `0` in `Fig5`/`S5`/`S7`; **`28/28` midpoints** (tol `5.01e-10`); `scipy.stats` reproduces `BH_review` to **`0.00e+00`** on all 14 comparisons with **`7/14` Student's *t*-test star mismatches** (`5B: A,C,F,G`; `S5B: B,D,G`); `S7M` vs `S7L` has **`75` exact matches** (`55+20`) and **`5` exact `±100` matches**.
- **09** (*Nat Immunol* 2023): `MOESM21` `<f>=0`; `5b G3:G8−D3:D8 = 6/6 exact +3.000000000`; `MOESM12 6d R14−R10 = [-7,10,2,-13,-14,-25]`; `MOESM3 1-j D3:D17 − 1-i G3:G17 = 15/15 exact multiples of 0.1`. `5c` peak-area clone claim properly withdrawn.

### C. 1 Image Priority Paper (Visually Inspected via `read_file`)
- **20** (*Nat Commun* 2013 `PMID 24149070`): Visual inspection of `证据图_plate_01_PMID24149070_4way_IHC.jpg` and `BH_review/{2012,2013,2023,2024}.png` confirms unmistakable shifted-crop reuse of identical tissue clefts, stromal streaks, and dark cellular clusters across `PEPCK Fasting (-)`, `PEPCK Fasting (+)`, `G6Pase Fasting (-)`, and `11β-HSD1 Hepatoma` (`r=0.852–0.906`, overlap up to `84%`).

## 2. CRITICAL Defects That BREAK the "CLOSED" Claim
1. **Severe Sync Failure in `live_unique_l1_papers_master.csv`**:
   - **4 downgraded `🟠 Qualified` papers STILL labeled `PRIORITY_INVESTIGATION`**: `12` (`33432230`), `13` (`34348966`), `16` (`31844113`), `18` (`29764867`).
   - **1 `🔴 Priority` paper COMPLETELY MISSING**: `17` (`10.1016/j.immuni.2019.06.014`, `PMID 31471107`).
   - **5 `🔴 Priority` papers still `API_LOCKED_UNFLAGGED`**: `02, 03, 08, 09, 10`.
   - **Missing metadata**: `PMID` blank for `05, 13, 18`; `journal` blank for `19`.
2. **NCBI Verification Script Rate-Limit Bug (`verify_6_sequences_via_ncbi_api.py`)**:
   - Sleeping `0.25s` without retry caused **`HTTP Error 429: Too Many Requests`** on **5/14 entries** (`13_m_Sox2`, `13_m_Oct34`, `13_m_Klf4`, `13_m_Actb_CTRL`, `17_h_TGFB1`) when run on R1. Must patch to `>=1.2s` sleep + exponential backoff.
3. **Rule #6 Overstated Language & Unrevised Legacy Text Inside Dossier**:
   - `00_黄波21篇L1汇总总表.csv` kept the **unrevised old `核心摘要` column** alongside the revised `独立复核修订分级_v2` column, leaving withdrawn/erroneous claims verbatim (`09` `5c` clone, `12` `患者 P14/P18`, `14` `<f>=0` & `39` groups, `16` `119` count & `100×` error, `21` `Fig. 1e`) plus overstated Rule #6 words (`造假`, `物理上不可能`, `铁证`, `绝对`, `团伙`, `吸烟枪`, `克隆`, `实锤`, `100%`).
   - `00_总说明_独立AI复核指南.md` lines 24 & 37 still list the **old wrong XML filenames** (`PubMed_40106635.xml` for `04`, `PubMed_31315035.xml` for `17`).
   - `21`'s evidence plate filename still says `Fig1e_vs_Fig5a.jpg` instead of `Fig1f_vs_Fig5a`.
