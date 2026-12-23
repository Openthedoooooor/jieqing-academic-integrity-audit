# RT-15 Independent Red Team Audit: Full-Ledger (1,539 Rows) API Hygiene, Affiliation, Empty-Brief & `155 QUALIFIED` Governance

> **Scope & API Coverage (executed on R1, max 6 threads, 0% paywall bypass)**
> - **Master Ledger**: `live_unique_l1_papers_master.csv` (**1,539** rows)
> - **OpenAlex**: **1539/1,539** (100.0%)
> - **Crossref**: **1536/1,539** (99.8%; 2 transient timeouts + 1 404)
> - **EuropePMC**: **1531/1,539** (99.5%)
> - **PubMed E-utilities XML**: **1531/1,531** (100.0% of resolved PMIDs)

## 1. Executive Scorecard
| Check | Result | Severity |
|---|---:|---|
| (a) Retractions missed as `CLEAN` | **0 / 1,539** | ✅ PASS |
| (a) Notice DOIs left in master CSV | **0 / 1,539** | ✅ PASS |
| (a) EOCs missed as `CLEAN` | **0 / 3** (all 3 flagged) | ✅ PASS |
| (b) **Corrections/Errata missed as `CLEAN`** | **31 / 88** total notices | 🔴 HIGH |
| (c) **Pure non-Mainland-China leaks (`NO_MAINLAND_CN_ANYWHERE`)** | **4** (`US`/`DK`/`GB` only) | 🔴 HIGH |
| (c) Mainland China **middle-coauthor-only** (no last/corr CN) | **18** | 🟠 MEDIUM-HIGH |
| (c/f) **Self-downgraded `L2` rows still inside L1 master CSV** | **4** (incl. Macau `thno.122009`) | 🔴 HIGH |
| (d) **Empty PMIDs resolvable live via EuropePMC** | **72 / 80** (90.0%) | 🟠 MEDIUM |
| (e) Empty `evidence_brief`s (backfill gap vs orphans) | **464** (**0** zero-ref orphans!) | 🟠 MEDIUM |
| (f) **`QUALIFIED_ALTERNATIVE_POSSIBLE` bundled in "1,539 Hard-Core L1"** | **155** (+11.2% inflation) | 🔴 HIGH |
| (g) Fragmented canonical journal names | **42** journals | 🟠 MEDIUM |
| (g) Cross-DOI duplicates (PMID / PMCID / live title) | **0 / 0 / 0** | ✅ PASS |

## 2. Retractions, EOCs & 31 Missed Corrections (FP-9)
- **Retractions**: **0** retracted papers and **0** notice DOIs remain in the 1,539-row ledger (confirming ADV-18 purged `10.1038/s41467-026-77322-5`).
- **EOCs (3/3 already flagged)**: `10.1172/jci196094` (PMID `41805887`), `10.1172/jci177924` (PMID `39621307`), `10.1038/ncomms2282` (PMID `23250412`).
- **31 Missed Corrections/Errata labeled `CLEAN` in master CSV**: concentrated in ``ADV-17` (13), `ADV-6` (8), `ADV-9` (6), `ADV-18/Live` (1), `ADV-13` (1), `ADV-3` (1), `ADV-5` (1)`.
  - Breakdown by verdict: `{"API_LOCKED_UNFLAGGED": 1, "PRIORITY_INVESTIGATION": 27, "QUALIFIED_ALTERNATIVE_POSSIBLE": 3}`.
  - Root cause: ADV-18 only audited the 766 remaining rows and did not re-propagate Crossref `updated-by` / PubMed `ErratumIn` notices to ADV-17/ADV-6/ADV-9 rows.
  - Full list (first 15; complete 31 in `verdicts.json`):
    1. `10.1038/s41556-025-01829-0` (PMID `41398051`, `ADV-18/Live`, `API_LOCKED_UNFLAGGED`) — Crossref:updated-by:correction|Correction|10.1038/s41556-026-02017-4
    2. `10.1038/s43587-026-01075-5` (PMID `41772068`, `ADV-9`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s43587-026-01156-5
    3. `10.1038/s41551-025-01522-5` (PMID `41057651`, `ADV-17`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s41551-025-01591-6
    4. `10.1038/s41589-025-02100-1` (PMID `41571914`, `ADV-17`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s41589-026-02174-5
    5. `10.1038/s41588-026-02532-y` (PMID `41826777`, `ADV-17`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s41588-026-02575-1
    6. `10.3389/fonc.2025.1603672` (PMID `40438697`, `ADV-13`, `QUALIFIED_ALTERNATIVE_POSSIBLE`) — Crossref:updated-by:corrigendum|Corrigendum|10.3389/fonc.2025.1632503
    7. `10.1167/iovs.66.4.26` (PMID `40214644`, `ADV-6`, `PRIORITY_INVESTIGATION`) — PubMed:CC:ErratumIn|pmid=40478564
    8. `10.1038/s43587-025-00956-5` (PMID `40931113`, `ADV-17`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s43587-025-00994-z
    9. `10.1038/s42255-024-01184-8` (PMID `39775529`, `ADV-17`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s42255-026-01686-7
    10. `10.1038/s41564-025-02140-2` (PMID `41073667`, `ADV-17`, `QUALIFIED_ALTERNATIVE_POSSIBLE`) — Crossref:updated-by:correction|Correction|10.1038/s41564-025-02232-z
    11. `10.1038/s41589-023-01528-7` (PMID `38287154`, `ADV-17`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s41589-024-01566-9
    12. `10.1038/s41589-024-01597-2` (PMID `38538923`, `ADV-17`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s41589-024-01623-3
    13. `10.1038/s41590-024-01945-3` (PMID `39223350`, `ADV-17`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s41590-026-02602-7
    14. `10.1038/s41593-024-01754-9` (PMID `39266660`, `ADV-9`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1038/s41593-024-01785-2
    15. `10.1111/cpr.13474` (PMID `37051760`, `ADV-6`, `PRIORITY_INVESTIGATION`) — Crossref:updated-by:correction|Correction|10.1111/cpr.70084

## 3. Non-Mainland-China Authorship Leaks (FP-10)
### 3.1 Confirmed Pure Non-Mainland Leaks (`NO_MAINLAND_CN_ANYWHERE`: 4 papers)
Zero Mainland China affiliation in BOTH OpenAlex (`100%` of authors) AND PubMed XML (`100%` of authors):
- **`10.1172/jci.insight.186504`** (PMID `39846251`, `JCI Insight`, `ADV-16`, `QUALIFIED_ALTERNATIVE_POSSIBLE`) — OpenAlex countries: `['US']` | Last author: `Vascular Biology Program, Boston Children's Hospital, Boston, Massachusetts, USA. ; Department of Surgery and.`
- **`10.1038/s41590-020-0730-5`** (PMID `32690950`, `Nature Immunology`, `ADV-9`, `PRIORITY_INVESTIGATION`) — OpenAlex countries: `['DK', 'FR', 'JP', 'NO', 'US']` | Last author: `Department of Biomedicine, Aarhus University, Aarhus, Denmark. srp@biomed.au.dk.`
- **`10.1038/s42255-020-00289-0`** (PMID `33020662`, `Nature Metabolism`, `ADV-9`, `PRIORITY_INVESTIGATION`) — OpenAlex countries: `['US']` | Last author: `Synaptic Function Section, The Porter Neuroscience Research Center, National Institute of Neurological Disorders and Str`
- **`10.1016/j.immuni.2019.09.006`** (PMID `31628053`, `Immunity`, `ADV-5`, `PRIORITY_INVESTIGATION`) — OpenAlex countries: `['FR', 'GB']` | Last author: `Institute of Immunology and Immunotherapy, University of Birmingham, Birmingham, UK; Cancer Immunology and Immunotherapy`

### 3.2 Mainland China Middle-Coauthor-Only (`18` papers — quarantine review required)
OpenAlex reports NO `CN` in either `last_countries` OR `corr_countries`, and PubMed last-author affiliation is non-Mainland (US/GB/SE/JP/DK). Representative examples (all 18 in `verdicts.json`):
- `10.1172/jci198270` (PMID `42228402`, `Journal of Clinical Investigation`, all=`['CN', 'US']`, last=`['US']`, corr=`['US']`) — Department of Pathology, Northwestern University Feinberg School of Medicine, Chicago, Illinois, USA
- `10.1038/s41467-025-67816-z` (PMID `41547848`, `Nature Communications`, all=`['CN', 'US']`, last=`['US']`, corr=`['US']`) — Department of Pharmacology and Physiology, University of Maryland School of Medicine, Baltimore, MD,
- `10.1038/s43018-025-01093-z` (PMID `41507538`, `Nature Cancer`, all=`['CN', 'DE', 'JP', 'NO', 'US']`, last=`['US']`, corr=`['US']`) — Center of Molecular and Cellular Oncology, Yale University, New Haven, CT, USA. markus.muschen@yale.
- `10.1038/s43018-026-01174-7` (PMID `42156983`, `Nature Cancer`, all=`['CN', 'US']`, last=`['US']`, corr=`['US']`) — Department of Medicine, Hematology/Oncology Division, Robert H. Lurie Comprehensive Cancer Center, N
- `10.1038/s41593-025-02117-8` (PMID `41286452`, `Nature Neuroscience`, all=`['CN', 'US']`, last=`['US']`, corr=`['US']`) — Department of Cell Biology and Neuroscience, Rutgers University-New Brunswick, Piscataway, NJ, USA. 
- `10.1073/pnas.2504976123` (PMID `41984833`, `Proceedings of the National Academy of Sciences`, all=`['CN', 'US']`, last=`['US']`, corr=`['US']`) — Department of Materials Science and Engineering, University of Illinois at Urbana-Champaign, Urbana,
- `10.1172/jci184069` (PMID `39786963`, `Journal of Clinical Investigation`, all=`['CN', 'US']`, last=`['US']`, corr=`['US']`) — Department of Cell Systems and Anatomy, UT Health San Antonio, Joe R. and Teresa Lozano Long School 
- `10.1038/s41586-023-06519-1` (PMID `37704733`, `Nature`, all=`['CN', 'US']`, last=`['US']`, corr=`['US']`) — Department of Pathology and Laboratory Medicine, Weill Cornell Medicine, New York, NY, USA. mag3003@

### 3.3 Self-Downgraded `L2` Rows Still Sitting in L1 Master CSV
- **`10.7150/thno.122009`** (PMID `41356799`, `API_LOCKED_UNFLAGGED`): *"Strictly downgraded from L1 to L2 under 0.0% FP policy: both primers form a valid mouse Hmox1 amplicon and context (next to Acsl4) indicates typo for Hmox1."*
- **`10.1038/s41467-024-46025-0`** (PMID `38396052`, `API_LOCKED_UNFLAGGED`): *"未披露的小鼠日体重分段线性插值/等差填充异常（严格定级L2，不计入L1率）：Fig. 4B Colitis组4只小鼠出现长达10–15天零生物噪声的恒定每日等差降幅——Col J连续15天(Day 13–28)精确每日-1.42%（95.64→74.33）；Col K连续11天精确-0.74%/天随后6天精确-2.22"*
- **`10.1038/s41467-024-48282-5`** (PMID `38729950`, `API_LOCKED_UNFLAGGED`): *"fig2i(Vireo-bulk不同合成doublet rate下3次随机抽样重复的10供体比例与-log10(JSD)评估)中, doublet=0.05第2次重复(c4d0.05_2, E2:E12)与doublet=0.10第2次重复(c4d0.10_2, H2:H12)全部11/11个连续浮点值(含10个供体后"*
- **`10.1038/s41467-024-54488-4`** (PMID `39578459`, `API_LOCKED_UNFLAGGED`): *"Fig. 5G小鼠体重增量(BW gain)中，PFKO+ICV OX组8号鼠与9号鼠在第6-12天连续7天出现完全一致的非单调日增减波动(+0.3, +0.4, -0.2, +0.2, +0.3, -0.1 g)，恒定相差+1.5 g，且XML原始值S12保留浮点计算残差2.2000000000000002。因原数据"*

## 4. 80 Empty PMIDs & 464 Empty `evidence_brief`s
- **80 Empty PMIDs**: Live EuropePMC resolved **`72 / 80` (90.0%)**! Only **8** remain genuinely unresolved (5 new 2025–2026 Nature Portfolio articles + 3 catalysis/synthesis papers not indexed in PubMed).
  - Why ADV-18 missed them: **46** in `ADV-15`, **14** in `ADV-5`, **5** in `ADV-6`, **1** in `ADV-9`, **1** in `ADV-10`, **1** in `ADV-17` — ADV-18 only ran its PMID fill on the 766 remaining rows.
- **464 Empty `evidence_brief`s**: `341` in `PRIORITY_INVESTIGATION`, `94` in `QUALIFIED_ALTERNATIVE_POSSIBLE`, `21` in `API_LOCKED_UNFLAGGED`, `8` in `ALREADY_CORRECTED_OR_EOC`. Includes **100% (254/254)** of `Closed-Form Clinical / ML Table Math`.
  - **Good news — ZERO orphan rows**: Scanning **1,923** report files in `reports/` confirmed **`464 / 464` (100.0%)** have ≥1 non-ADV primary report reference (**`0` zero-ref orphans**). This is strictly a **master-CSV backfill failure**, because ADV-18 claimed "100.0% coverage / 0 empty" only over its 766-row subset.

## 5. `155 QUALIFIED_ALTERNATIVE_POSSIBLE` Governance Audit (Skill Rule #6 & Step 5)
- Matched **141 / 155** rows directly to ADV verdict/adjudicated CSVs.
- **Modality breakdown**: `Closed-Form Clinical / ML Table Math` **64**, `Source Data Excel` **54**, `Primer/shRNA BLAST (R1)` **28**, `Image Forensics (CV / GPU)` **6**, multi-modal **3**.
- **Reason categories (155 total)**:
  - `sequence_isoform_typo_or_blast_ambiguity`: **45**
  - `ml_metric_aggregation_or_cv`: **27**
  - `statistical_model_or_ci_variant`: **17**
  - `formula_normalization_or_denominator`: **16**
  - `other_specific_reason`: **15**
  - `table_or_excel_assembly_ambiguity`: **12**
  - `unverified_or_missing_raw_artifact`: **9**
  - `discrete_small_sample_or_tie`: **6**
  - `rounding_precision_or_truncation`: **5**
  - `shared_control_or_baseline`: **3**
- **Verdict — POLICY VIOLATION**: Bundling these 155 rows into a headline **"1,539 Hard-Core L1"** count **directly violates Skill Rule #6 & Step 5** (which restrict L1 to *"irrefutable"* verified violations and mandate segregating `Qualified — Alternative Explanations Possible`). It inflates the headline L1 count by **+11.2%** (`155 / 1,384`). Even worse, the 155 bucket contains:
  - Unfetchable paywall/403/HTML-stub artifacts (e.g., `ADV-10` PLOS Biology `bad_magic`, `ADV-16` JCI Insight `CloudFront 403`).
  - Single-digit typos & formatting mix-ups explicitly labeled *非造假* (e.g., `P=1.184` typo for `0.184`; `OR` paired with `log-odds CI`).
  - Plausible undisclosed shared controls, CV fold-averaging, and 1–2 nt primer/species ambiguities.

## 6. Journal Name Fragmentation & Cross-DOI Duplicates
- **Cross-DOI Duplicates**: **`0` duplicate PMIDs, `0` duplicate PMCIDs, `0` duplicate live normalized titles** across all 1,539 rows. Deduplication is genuinely clean.
- **Journal Name Fragmentation (`42` canonical journals split across variants)**:
  - `Nature Communications` -> `{'Nature Communications': 520, 'Nat Commun': 58}`
  - `Communications Biology` -> `{'Communications Biology': 63, 'Commun Biol': 9}`
  - `Cell Death &amp; Disease` -> `{'Cell Death & Disease': 19, 'Cell Death Dis': 17}`
  - `Frontiers in Oncology` -> `{'Frontiers in Oncology': 30, 'Front Oncol': 1}`
  - `Nature Metabolism` -> `{'Nature Metabolism': 28, 'Nat Metab': 3}`
  - `Nature Cell Biology` -> `{'Nature Cell Biology': 26, 'Nat Cell Biol': 3}`
  - `PLOS Biology` -> `{'PLoS Biology': 17, 'PLoS Biol': 10}`
  - `Journal of Clinical Investigation` -> `{'Journal of Clinical Investigation': 15, 'J Clin Invest': 8, 'JCI': 1}`
  - `Medicine` -> `{'Medicine (Baltimore)': 16, 'Medicine': 5}`
  - `Signal Transduction and Targeted Therapy` -> `{'Signal Transduction and Targeted Therapy': 18, 'STTT': 2, 'Signal Transduct Target Ther': 1}`

## 7. Required Remediation Actions
1. **Quarantine** the **4** pure non-Mainland leaks immediately (`NON_MAINLAND_LEAK`) and review the **18** Mainland-middle-only collaborations.
2. **Purge/demote** self-downgraded `L2` rows (e.g., `10.7150/thno.122009`, `10.1038/s41467-024-48282-5`) out of the L1 master CSV.
3. **Backfill** the **31** missed Correction/Erratum notices, **72** resolved PMIDs, and **464** missing `evidence_brief` summaries into `live_unique_l1_papers_master.csv`.
4. **Unbundle** the **155** `QUALIFIED_ALTERNATIVE_POSSIBLE` rows from the headline Hard-Core L1 count (report `1,384` vs `155` separately — and remove unfetchable/typo-only rows from L1 entirely).
5. **Canonicalize** journal names using Crossref/OpenAlex `container-title` to eliminate the **42**-journal fragmentation before any journal-level plotting.
