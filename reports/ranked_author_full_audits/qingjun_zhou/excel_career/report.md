# Rank 121 — Qingjun Zhou (周庆军) — Modality 1 Audit Report

**Target**: Qingjun Zhou (`周庆军`) — Deputy Director / Professor, Shandong Eye Institute & Qingdao Eye Hospital of Shandong First Medical University, Qingdao, China  
**ORCID**: `0000-0002-7770-9275` | **OpenAlex**: `A5037001394`  
**Modality**: M1 — Full-Career Disambiguation + Official Retraction/Correction Notices + Legal OA Source Data Excel OOXML Forensics  
**Seeds**: `10.1038/s41467-025-60476-z` (Excel — *Nat Commun* 2025, co-authored with R82 Yihai Cao) & `10.1167/iovs.67.2.16` (BLAST — *IOVS* 2026)

---

## 1. Full-Career Disambiguation & Homonym Firewall

- **Total PubMed candidates retrieved**: `217` (queries: `"Zhou, Qingjun"[Author]`, `"Zhou, Qing-Jun"[Author]`, `"0000-0002-7770-9275"[auid]`, Shandong Eye/SDFMU `Zhou QJ`, seed DOIs, and ORCID work titles)
- **Homonyms purged**: **`21`** (Zhejiang Univ hepatocyte ESC, Wuhan Univ gastric cancer, Civil Aviation Univ Tianjin cobalt phosphate, Baoshan Iron & Steel Mn steels, Washington Univ St. Louis PEDOT/microneedles, USST Shanghai nitrogen fixation, Capital Aerospace Machinery Beijing alloys)
- **Edge-case rescue**: `PMID 32298434` (*IOVS* 2020, *Extended Contact Lens Wear Promotes Corneal Norepinephrine Secretion and Pseudomonas aeruginosa Infection in Mice*) had a blank/corrupted affiliation string (`,.`) in PubMed XML and was manually rescued via co-author Xiubin Ma + corneal topic verification.
- **Verified career corpus**: **`193` unique primary articles** (`2007–2027`) + **`3` `Published Erratum` records** = **`196` total verified records** (`99` primary articles with PMCIDs).

### Authorship Role Split (Primary Articles, n = 193)

| Role | Count | Share |
|---|---:|---:|
| `corresponding_last` | 47 | 24.4% |
| `co_corresponding` | 19 | 9.8% |
| `first` | 9 | 4.7% |
| `middle` | 118 | 61.1% |

### Era / Affiliation Split (Primary Articles, n = 193)

| Era | Count |
|---|---:|
| `Shandong_First_Med_Univ_Era` | 130 |
| `Shandong_Eye_Inst_Qingdao` | 45 |
| `Unlisted_Aff_Coauthor_Verified` | 18 |

### Shared Publications with Rank 82 Yihai Cao (`n = 8`)

| Year | PMID | PMCID | DOI | Journal | Qingjun Zhou Pos | Role |
|---:|---|---|---|---|---|---|
| 2018 | 29861385 | — | `10.1016/j.cmet.2018.05.005` | Cell Metab | #13/18 | `middle` |
| 2019 | 31085638 | PMC6561204 | `10.1073/pnas.1901655116` | Proc Natl Acad Sci U S A | #12/18 | `middle` |
| 2021 | 33964410 | — | `10.1016/j.jtos.2021.04.010` | Ocul Surf | #12/13 | `co_corresponding` |
| 2022 | 34981789 | PMC8718141 | `10.1172/jci146658` | J Clin Invest | #15/16 | `middle` |
| 2022 | 35141048 | PMC8807987 | `10.1016/j.omtn.2022.01.005` | Mol Ther Nucleic Acids | #12/13 | `middle` |
| 2024 | 37480470 | — | `10.1007/s11427-023-2364-3` | Sci China Life Sci | #15/16 | `co_corresponding` |
| 2025 | 39446568 | PMC11664026 | `10.2337/db24-0393` | Diabetes | #6/9 | `middle` |
| 2025 | 40473608 | PMC12141490 | `10.1038/s41467-025-60476-z` | Nat Commun | #17/17 | `corresponding_last` |

---

## 2. Official PubMed Notices (Retractions / EOCs / Errata)

- **Retractions**: **`1`** — `PMID 21158588` (*Curr Eye Res* 2011, **`middle`** author), retracted by `PMID 22168171` (*Curr Eye Res* 2012 Jan;37(1):85, `10.3109/02713683.2012.645404`).
- **Expressions of Concern**: **`0`**
- **Errata / Corrigenda**: **`6` unique articles** (`7` `ErratumIn` links):
  1. `PMID 28810264` (*IOVS* 2017, `corresponding_last`) — **2 errata**: `PMID 28973336` (`10.1167/iovs.17-22948a`) and `PMID 29610845` (`10.1167/iovs.17-21506a`).
  2. `PMID 30062054` (*Cell Death Discov* 2018, `corresponding_last`) — **publisher batch error** (`wrong volume`, `PMID 31312525`, `10.1038/s41420-019-0186-2`; zero author fault).
  3. `PMID 33053398` (*Metabolism* 2021, `co_corresponding`) — Corrigendum `PMID 43025283` (`10.1016/j.metabol.2026.156821`, Jan 2027). *(Also listed in ORCID works.)*
  4. `PMID 35821117` (*Cell Discov* 2022, `middle`) — Publisher Correction `PMID 35961981` (`10.1038/s41421-022-00452-9`).
  5. `PMID 38895924` (*Adv Healthc Mater* 2024, `middle`) — Correction `PMID 42210579` (`10.1002/adhm.71298`, Jun 2026).
  6. `PMID 38907352` (*BMC Ophthalmol* 2024, `middle`) — Correction `PMID 38951747` (`10.1186/s12886-024-03545-z`).

---

## 3. Source Data Excel OOXML Forensics (AWS S3 `pmc-oa-opendata`)

- **Scope**: **`13` OA papers / `41` legally accessible workbooks** (`.xlsx`, legacy `.xls`, and recursively unpacked `.zip` bundles) harvested directly from AWS S3 `pmc-oa-opendata.s3.amazonaws.com` (HTTP 200).
- **Overall clean denominator**: **`12/13` (`92.3%` CLEAN)** across all scanned Excel papers; **`12/12` (`100.0%` CLEAN)** across net-new non-seed papers.
- **Net-new Excel L1/L2 findings**: **`0` L1 / `0` L2** (3 automated alerts rigorously verified and rejected as benign bioinformatics formulas).
- **Privacy**: Zero third-party `docProps/core.xml` creator/modifier usernames reported.

### 3.1 Seed Reproduction — `🔴 L1 Priority Investigation` — `10.1038/s41467-025-60476-z` (`PMC12141490`)

- **Workbook**: `41467_2025_60476_MOESM4_ESM.xlsx` (`88` sheets, **`workbook_total_formulas = 0`**, **`target_range_formulas = 0`**, raw `xl/worksheets/sheet47.xml` `<f>` count = `0`).
- **Anomaly**: Sheet **`Fig.6k`** (header: `OCR (pmoles/min/mg protein)`, columns `F, G, H` under `AAV-Ucp2`): **12/12 (100%)** consecutive timepoints (`1.588874` to `74.427043` min, rows `4–15`) have column **`H` exactly equal to `(F + G) / 2` to machine precision (`< 1e-12`)**, pasted as hardcoded raw values with zero Excel formulas.
- **Half-unit parity leak**: All 24 source readings in `F` and `G` (and all 36 readings in `AAV-NC` `C, D, E`) have at most 6 decimal places, whereas **`5/12`** rows in column `H` expose an **impossible 7th decimal `.xxxxxx5`** (e.g., Row 4: `25.424099`, `21.563186` → **`23.4936425`**; Row 5: `23.905196`, `20.877139` → **`22.3911675`**).
- **Attribution (verified from `PMC12141490.1.xml` Author Contributions)**:
  - **Qingjun Zhou (`周庆军`, R121)**: **`#17/17` LAST / lead corresponding author** (*conceptualized, acquired funding, and supervised*).
  - **Lixin Xie**: **`#16/17` co-corresponding author** (*conceptualized, acquired funding, and supervised*).
  - **Yihai Cao (R82)**: **`#15/17` middle advisory collaborator** (Karolinska Institute; *provided advice and discussed results; reviewed manuscript* — NOT primary data acquisition).
- **SourceData-Statcheck (`Fig.6k` `AAV-NC` `C,D,E` vs `AAV-Ucp2` `F,G,H` vs `F,G`)**: Recomputing two-sided unpaired Student's *t*-test shows synthetic midpoint `H` inflates degrees of freedom from `n=2` to `n=3` per `AAV-Ucp2` timepoint and **flips 4/12 timepoints across the `p = 0.05` threshold** (including all three FCCP maximal-respiration timepoints): Row 8 (`28.06 min`: `p=0.0378` → `0.0987` NS), Row 10 (`41.33 min`: `p=0.0381` → `0.0993` NS), Row 11 (`47.93 min`: `p=0.0304` → `0.0844` NS), and Row 12 (`54.53 min`: `p=0.0447` → `0.1114` NS). See table below and `excel_verdicts.json` for exact row-level values.

| Row | Time (min) | `F` (`AAV-Ucp2`) | `G` (`AAV-Ucp2`) | `H` (`AAV-Ucp2`) | `H-(F+G)/2` | 7th-dp `.xxxxxx5` | `p(n=3)` | `p(n=2 excl.H)` |
|---:|---:|---:|---:|---:|---:|:---:|---:|---:|
| 4 | 1.59 | 25.424099 | 21.563186 | **23.4936425** | `0.0e+00` | YES | 0.8535 | 0.8884 |
| 5 | 8.19 | 23.905196 | 20.877139 | **22.3911675** | `0.0e+00` | YES | 0.6736 | 0.7485 |
| 6 | 14.78 | 23.335071 | 21.011835 | **22.173453** | `3.6e-15` | no | 0.5288 | 0.6306 |
| 7 | 21.46 | 14.499555 | 12.768835 | **13.634195** | `0.0e+00` | no | 0.1171 | 0.2204 |
| 8 | 28.06 | 12.764794 | 12.011858 | **12.388326** | `0.0e+00` | no | 0.0378 | 0.0987 |
| 9 | 34.65 | 12.010224 | 11.563566 | **11.786895** | `0.0e+00` | no | 0.0799 | 0.1683 |
| 10 | 41.33 | 27.277889 | 29.717257 | **28.497573** | `0.0e+00` | no | 0.0381 | 0.0993 |
| 11 | 47.93 | 24.129763 | 27.011054 | **25.5704085** | `0.0e+00` | YES | 0.0304 | 0.0844 |
| 12 | 54.53 | 22.958811 | 24.94364 | **23.9512255** | `0.0e+00` | YES | 0.0447 | 0.1114 |
| 13 | 61.21 | 5.419941 | 6.854431 | **6.137186** | `0.0e+00` | no | 0.3427 | 0.4659 |
| 14 | 67.82 | 5.672568 | 6.921798 | **6.297183** | `0.0e+00` | no | 0.2624 | 0.3871 |
| 15 | 74.43 | 5.151778 | 6.407045 | **5.7794115** | `0.0e+00` | YES | 0.2378 | 0.3615 |

### 3.2 Benign Automated Alerts Rejected (0% FP Verification Gate)

| PMCID | DOI | Alert | Benign Mathematical Reason |
|---|---|---|---|
| `PMC11227725` | `10.1186/s13287-024-03816-y` | D3 affine (`slope=20198.0`, 4 DEG sheets) | Seurat Bonferroni correction: `p_val_adj = p_val × 20,198` expressed genes |
| `PMC8807987` | `10.1016/j.omtn.2022.01.005` | D3 affine (`slope=25357.0`, `mmc3.xls`) | Seurat Bonferroni correction: `P_val_adj = P_val × 25,357` genes |
| `PMC12831137` | `10.1167/iovs.67.1.45` | D4 midpoint (`300/304`, `V_N`) | DESeq2 definition: `BaseMean_DESeq2 = (BaseMean_control + BaseMean_case)/2` for equal group sizes |

### 3.3 Full Per-Paper Excel Audit Table (`n = 13` papers, `41` workbooks)

| PMCID | Year | Journal | Pos / Role | WBs | Tier | Verdict |
|---|---:|---|---|---:|---|---|
| `PMC11227725` | 2024 | Stem Cell Res Ther | #8/9 (`co_corresponding`) | 4 | `CLEAN` | CLEAN_BENIGN_FP_REJECTED |
| `PMC11423950` | 2024 | Invest Ophthalmol Vis Sci | #9/10 (`middle`) | 1 | `CLEAN` | CLEAN |
| `PMC11929770` | 2025 | Commun Biol | #11/11 (`corresponding_last`) | 1 | `CLEAN` | CLEAN |
| `PMC12141490` | 2025 | Nat Commun | #17/17 (`corresponding_last`) | 1 | `L1` | L1_SEED_REPRODUCED |
| `PMC12517360` | 2025 | Invest Ophthalmol Vis Sci | #4/6 (`middle`) | 9 | `CLEAN` | CLEAN |
| `PMC12798754` | 2026 | Invest Ophthalmol Vis Sci | #12/13 (`middle`) | 1 | `CLEAN` | CLEAN |
| `PMC12831137` | 2026 | Invest Ophthalmol Vis Sci | #9/9 (`corresponding_last`) | 1 | `CLEAN` | CLEAN_BENIGN_FP_REJECTED |
| `PMC13335468` | 2026 | Adv Sci (Weinh) | #9/11 (`middle`) | 6 | `CLEAN` | CLEAN |
| `PMC13576987` | 2026 | Invest Ophthalmol Vis Sci | #3/5 (`middle`) | 2 | `CLEAN` | CLEAN |
| `PMC5929555` | 2018 | PLoS One | #2/7 (`middle`) | 1 | `CLEAN` | CLEAN |
| `PMC8438424` | 2021 | Front Physiol | #4/10 (`middle`) | 4 | `CLEAN` | CLEAN |
| `PMC8807987` | 2022 | Mol Ther Nucleic Acids | #12/13 (`middle`) | 4 | `CLEAN` | CLEAN_BENIGN_FP_REJECTED |
| `PMC9276680` | 2022 | Cell Discov | #11/14 (`middle`) | 6 | `CLEAN` | CLEAN |
