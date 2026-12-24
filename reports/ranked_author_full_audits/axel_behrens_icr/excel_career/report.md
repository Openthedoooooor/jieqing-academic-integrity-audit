# Modality 1 Audit Report — Axel Behrens (Rank 143 / CSV `overall_rank 145`)

- **Author**: Axel Behrens, Professor of Stem Cell Biology, Institute of Cancer Research (ICR) London & Imperial College London (formerly The Francis Crick Institute & Cancer Research UK London Research Institute; early career at IMP Vienna)
- **ORCID**: `0000-0002-1557-1143` | **OpenAlex**: `A5047482056`
- **Audit Scope**: Full-career disambiguation + official retraction/correction notices + legal OA Source Data Excel OOXML forensics (12 detectors + 11 FP traps + Guardrails #2/#3/#5/#7/#8)
- **Compute Placement**: Strictly executed on remote server **R2**; only compact sanitized deliverables synced locally.

---

## 1. Career Disambiguation & Geographic/Collaboration Split

- **Total candidates EFetched (PubMed/EuropePMC/ORCID union)**: `142`
- **Total verified Axel Behrens papers**: **`128`** (`1999–2026`; `85` with PMCID)
- **Total rejected homonyms**: **`14`** (chemistry/inorganic, Oxford glycobiology, Erlangen gynecology, Berlin archaeology, etc.; note that 2 unsigned short PubMed correction notices — `PMID 31730645` for *PLoS Genet* 2018 and `PMID 33600552` for *JCB* 2021 — lacked author affiliations in PubMed and are properly tracked via `PubMed_CommentsCorrections` in [official_notices.csv](official_notices.csv)).

| Collaboration Bucket | Verified Papers | Notes |
| --- | ---: | --- |
| `UK_ICR_Crick_CRUK_solo` | **99** | UK/EU-only career corpus (no Mainland China co-senior lab) |
| `UK_SYSU_China_collab` | **14** | Includes all 3 *Nature* papers in `live_unique_l1_papers_master.csv` (`2022`, `2024`, `2025`) shared with `overall_rank 151` **Changhua Zhang** (SYSU 7th Affiliated Hospital) |
| `IMP_Vienna_Early_PhD` | **15** | Early IMP Vienna / Erwin F. Wagner era |

**Authorship Roles (`N = 128`)**: `last = 61`, `middle = 43`, `second_last = 14`, `first = 10`.

---

## 2. Official Retraction, Expression of Concern & Correction Notices

From [official_notices.csv](official_notices.csv) (`28` notice rows across PubMed + Crossref):

- **Official Retractions**: **`1`** (`UK_ICR_Crick_CRUK_solo` bucket)
  - **`10.1038/s41586-023-05771-9`** (*Nature* 2023, `PMID 37046094`, `PMC10115647`) — *Antibodies against endogenous retroviruses promote lung cancer immunotherapy.*
  - Retracted by **`10.1038/s41586-026-10104-7`** (*Nature* 2026 Jan, `PMID 41535475`, `PMC12851933`).
  - **Fairness Attribution**: Axel Behrens is **middle author #36 of 51** (senior authors: Charles Swanton `#49`, Julian Downward `#50`, George Kassiotis `#51`). The official Retraction Note (`PMC12851933`) explicitly states that The Francis Crick Institute's investigation found concerns in Fig. 5c (A549 cell binding), Fig. 5d/e (ADCC), and Fig. 3c / Extended Data Fig. 5c (B cell and antibody quantitation), and **explicitly concluded that co-first author Kevin Ng was responsible for these analyses**.
- **Expressions of Concern**: **`0`**
- **Published Errata / Corrections**: Multiple across both buckets, including:
  - `UK_SYSU_China_collab`: `10.3389/fcell.2025.1672461` (correcting `10.3389/fcell.2021.719192`, `PMID 34497808`, pos `13/15`) and `10.1371/journal.pgen.1008504` (correcting `10.1371/journal.pgen.1007463`, `PMID 30102701`, pos `12/16`).
  - `UK_ICR_Crick_CRUK_solo`: corrections in *Oncogene* (2026 for 2017; 2016), *Cell Stem Cell* (2023 for 2021), *Human Molecular Genetics* (2022), *JCB* (2021), *Acta Neuropathologica Communications* (2019), *Nature* (2013), *J Pathol* (2011), and *J Comp Neurol* (2010).

---

## 3. Legal OA Source Data Excel OOXML Forensics (`72` workbooks across `16` papers)

Source Data files were harvested legally via AWS S3 `pmc-oa-opendata` (reliable HTTP 200). Direct Springer/`nature.com` links returned **HTTP 503** on the 2022, 2024, and 2025 *Nature* papers (logged transparently without bypass). `PMID 36253406` (`PMC9576782`) was aborted/skipped due to a slow S3 transfer.

| Bucket | Papers w/ Excel Scanned | Workbooks Scanned | Confirmed L1 | Net-New L1/L2 |
| --- | ---: | ---: | ---: | ---: |
| `UK_ICR_Crick_CRUK_solo` | **13** | **36** | **0** | **0** |
| `UK_SYSU_China_collab` | **3** | **36** | **2 seeds reproduced** | **0** |
| `IMP_Vienna_Early_PhD` | **0** | **0** | **0** | **0** |

### 3.1 Live Seed Reproductions (`UK_SYSU_China_collab`)

1. **`10.1038/s41586-024-07620-9` (*Nature* 2024, `PMID 38961290`, `PMC11254748`)** — **REPRODUCED L1**
   - **Author Position**: `17/19` (co-senior; last 5: `15:Daning Lu`, `16:Yulong He`, `17:Axel Behrens`, `18:Dong Yin`, `19:Changhua Zhang`; first 3: `1:Hengxing Chen`, `2:Yun Li`, `3:Huafu Li`).
   - **Verbatim Author Contributions**: *"H.C., Y.L. and H.L. participated in manuscript preparation and formal analysis and performed most of the experiments. W.C. generated organoids and performed cell viability assays. X.C. and D.M. contributed to cell culture and western blot. H.F. and C.W. performed IHC assays and animal experiments. J.L. performed immunofluorescence assays. L.L., K.H., D.L. and C. Zhu analysed the data. E.C. and I.E. supervised statistical analysis. Y.H. provided intellectual feedback. C. Zhang, D.Y. and A.B. conceived and directed the project."*
   - **Downloaded & Scanned**: `18` Source Data workbooks via AWS S3 (`nature.com` HTTP 503).
   - **Reproduced Evidence**: `41586_2024_7620_MOESM12_ESM.xls::Figure 4a` — `PDO #5` (`C16:I22`) minus `PDO #4` (`C4:I10`) shows **`47/48` non-100% cells differing by exact integers** (e.g., `D4 = 102.974553740979` vs `D16 = 99.9745537409799`, `Δ = -3`; `C5 = 101.569692366122` vs `C17 = 100.5696923661223`, `Δ = -1`; `H8 = 20.6490695024687` vs `H20 = 21.6490695024687`, `Δ = +1`).
   - *(Note: `41586_2024_7620_MOESM5_ESM.xls` raw `keyboard_walk_alerts` on `dec_total = 24,645` is a benign high-volume table FP.)*

2. **`10.1038/s41586-025-09574-y` (*Nature* 2025, `PMID 40993391`, `PMC12675285`)** — **REPRODUCED L1**
   - **Author Position**: `20/20` (last author, co-senior; last 5: `16:Naomi Guppy`, `17:Anguraj Sadanandam`, `18:Shao-Zhen Lin`, `19:Changhua Zhang`, `20:Axel Behrens`; first 3: `1:Huafu Li`, `2:Linxiang Lan`, `3:Hengxing Chen`).
   - **Downloaded & Scanned**: `17` Source Data workbooks via AWS S3 (`nature.com` HTTP 503; EuropePMC `fullTextXML` HTTP 500).
   - **Reproduced Evidence**: `41586_2025_9574_MOESM12_ESM.xlsx::Extended data fig.2 b` (`C5:I11`; verbatim headers `"KPR172H/+C; Plv-con"` / `"KPR172H/+C; Plv-Spp1"`) vs `41586_2025_9574_MOESM19_ESM.xlsx::Extended data fig.11 b` (`C6:I12`; verbatim headers `"Plv-GFP&pINDUCER-con Organoids; Vehicle"` / `"Plv-Spp1-GFP&pINDUCER-Grem1 Organoids; Vehicle"`): **`42/42` numeric cells** across 7 genes (`Krt19`, `Cdh1`, `Epcam`, `Fn1`, `S100a4`, `Vim`, `Spp1` × 6 replicates; col `F` blank) are **100.0% bit-for-bit identical** to 9–10 decimal places (`workbook_total_formulas = 0`, `target_range_formulas = 0` in both workbooks).

3. **Related Ledger Paper — `10.1038/s41586-022-04888-7` (*Nature* 2022, `PMID 35768509`)** — **Not Retested (No OA Access)**
   - **Author Position**: `21/21` (last author, co-senior; shared with Changhua Zhang `#19`, Anguraj Sadanandam `#20`, Yulong He `#18`).
   - No PMCID; `nature.com` returned HTTP 503. Master CSV records an L1 `offset_tail_lock` finding in `MOESM7::Extended Data Fig. 3b` and `MOESM15::Extended Data Fig. 11b`.

### 3.2 UK-Solo Raw Alerts Adjudicated Against 11 FP Traps (`0` Real L1/L2)

Every single raw detector alert in the **`UK_ICR_Crick_CRUK_solo`** bucket (`36` workbooks across `13` papers) was inspected directly and adjudicated as **BENIGN / FALSE POSITIVE**:

1. `41467_2020_15359_MOESM21_ESM.xlsx` (`PMID 32269212`, *Nat Commun* 2020, 29 raw hits) → **BENIGN FP**: columns `B/N/Z/AL/AW/BH` carry verbatim header `"Distance from MB"` with constant step `0.093` (spatial coordinate axis grid).
2. `41467_2021_22319_MOESM4_ESM.xlsx` (`PMID 33824312`, *Nat Commun* 2021, 30 raw hits) → **BENIGN FP**: formulas `=H15-1.75` / `=J15-1.75` sit under verbatim headers `"Int. minus backgroud"` / `"Int. minus bg"` (standard Western blot densitometry background subtraction; `workbook_total_formulas = 405`).
3. `41467_2022_29684_MOESM3_ESM.xlsx` (`PMID 35440539`, *Nat Commun* 2022, 7 raw hits) → **BENIGN FP**: sheet `Figure S6` has verbatim header `"Figure 6a:"` in **both** `B3` and `M3` — a working preview copy of the first 5 rows (`ADM`, `AGL`, `AK4`, `ALDH9A1`, `ALDOA`) alongside the full table, not labeled as a distinct experimental group.
4. `elife-71596-fig4-figsupp1-data1.xlsx` (`PMID 34636321`, *eLife* 2021, 1 raw hit) → **BENIGN FP**: column `H` (`"q"`) is GraphPad Prism Tukey's multiple-comparisons `q` statistic directly proportional to Mean Diff (15 comparisons).
5. `JCB_202004211_TableS1.xlsx` (`PMID 33507233`, *JCB* 2021, 2 raw hits) → **BENIGN FP**: high-volume proteomics tables (`dec_total = 67,424` and `72,017`).
6. `emboj2011431s2.xls` (`PMID 22139358`, *EMBO J* 2012, 1 raw hit) → **BENIGN FP**: large differential-expression table (`WT_vs_Mbd3NULL_P<0.01`, `dec_total = 7,690`).

---

## 4. Key Conclusion & Privacy Hygiene

- **Sharp geographic/collaboration contrast**: **0 / 36** scanned `UK_ICR_Crick_CRUK_solo` Source Data workbooks (`13` UK-solo papers) showed any L1/L2 Excel manipulation, whereas **2 / 2** OA `UK_SYSU_China_collab` *Nature* seeds (`2024`, `2025`) reproduced **bit-for-bit L1 fabrication** directly from AWS S3 `pmc-oa-opendata` (with the 2022 *Nature* paper also flagged in the master ledger and the 2024 *Nature* Author Contributions explicitly documenting that wet-lab data generation was performed by the first-author SYSU team while Behrens co-senior directed the project).
- **Privacy & Hygiene**: Zero third-party `docProps/core.xml` creator/modifier usernames, zero absolute server-home paths, and zero raw email addresses appear in any deliverable.
