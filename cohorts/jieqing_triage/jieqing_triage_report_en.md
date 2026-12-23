**[简体中文](jieqing_triage_report.md) | English** · [Main Report](../../README.en.md)

# NSFC Distinguished Young Scholars (Life Sciences & Medicine) Historical Integrity Signal Scan and Phase 4 Top-32 Target Lab Triage Report

> **Generated (UTC)**: 2026-12-15  
> **Execution Node**: R2 Server (`/home/auditor/10T3/paper_audit/cohort_triage/`)  
> **Local Sync Directory**: `d:\coding\论文审查\cohorts\jieqing_triage\`  
> **Data Policy**: 100% empirically verified results sourced from NCBI PubMed XML, PMC full-text XML, OpenAlex API (`/awards`, `/works`, `/authors`), ORCID Public API, and the local Crossref Retraction Watch SQLite database (`74,615` live records), with zero fabrication and zero estimation.

---

## 1. Full-Scale Historical Integrity Signal Scan Overview (Deduplicated Empirical Statistics)

### 1.1 Scan Scope and Coverage
We conducted a multi-source, full-scale scan targeting **NSFC Distinguished Young Scholars (Jieqing)** projects in the **Department of Life Sciences (`30825*`–`32525*`, 2008–2025)** and the **Department of Health Sciences / Medicine (`81025*`–`82525*`, 2010–2025)**:
- **Full OpenAlex `/awards` Enumeration**: Precisely identified **1,094** 8-digit Jieqing grants (**569** in Life Sciences, **525** in Medicine), and retrieved/hydrated metadata for **21,022** associated papers (including **17,819** PMIDs and **9,769** PMCIDs).
- **NCBI PubMed `[gr]` Grant Number Full XML Parsing**: Raw queries returned `4,457` articles. After strict filtering using the 8-digit NSFC Jieqing regex and funding-agency verification, **3,824** articles were retained (covering **811** Jieqing grants). `<CommentsCorrectionsList>` was parsed directly to address the blind spot where PubMed erratum/retraction notices themselves lack grant numbers, increasing captured `ErratumIn` notices by more than 11-fold compared with `[pt]`-only queries.
- **Deduplicated Union Coverage**: Covered **1,124** verified 8-digit NSFC Jieqing grants (**583** in Life Sciences and **541** in Medicine).
- **Live Retraction Watch SQLite Join**: Exact-matched DOIs/PMIDs of all Jieqing papers from PubMed + OpenAlex against the `74,615` Retraction Watch records on R2, and fetched **PMC full-text XML** for **112** direct Jieqing notices and **108** candidate-lab extended notices. Strict semantic keyword classification was applied to image/figure/data errata (requiring substantive experimental data hits such as `figure/panel`, `image/micrograph`, `western_blot/gel`, `duplication/reuse`, `flow_cytometry`, or `data/table/stats`, while excluding purely administrative errata involving author names, affiliations, grant numbers, or typesetting).

### 1.2 Verified Integrity Signals Directly Linked to Jieqing Grants (`jieqing_errata_retractions.csv`)

A total of **173** unique historical integrity signal events were confirmed across **130** distinct Jieqing grants (of which **26** grants had at least one retraction or Expression of Concern):

| Signal Type | Life Sciences (`30825*`–`32525*`) | Medicine (`81025*`–`82525*`) | Total | Substantive Image/Figure/Data Reason Confirmed |
| :--- | :---: | :---: | :---: | :---: |
| **Retraction** | **9** | **21** | **30** | **19** (including RW image/data reasons or retraction notice text) |
| **Expression of Concern (EoC)** | **1** | **2** | **3** | **3** (100% involving data/source-data issues) |
| **Erratum / Corrigendum** | **60** | **80** | **140** | **59** (**16** Life Sciences + **43** Medicine; 55 confirmed via PMC/PubMed full text + 4 via RW annotation) |
| **Total (deduplicated unique events)** | **70** | **103** | **173** | **81** |

> **Full-Text Breakdown of Errata (140 total)**:
> - Substantive image/figure/data errata (`image_data_confirmed=True`): **59** (`55` matched via PMC/PubMed full text for Western blot/micrograph duplication, misplacement, flow cytometry, or Source Data errors + `4` annotated by Retraction Watch)
> - Purely administrative/author/funding/affiliation/typesetting errata (`admin_author_funding_only`): **13** (strictly excluded from high-risk signal counts)
> - Other text/reference corrections (`other_text`): **13**
> - No public abstract / paywalled notices (`no_text`): **55** (retained in full in the CSV for subsequent manual or institutional-access review)

> **10-Year Lab-Level Extended Validation Supplement**: Scanning PubMed XML across `2,750` PMC/Nature open-access papers published over the past 10 years (2016–2026) by the Top-50 candidate Jieqing labs retrieved an additional **108** erratum notices on papers not explicitly tagged with a Jieqing grant. Extracting PMC full-text XML for `100` of these notices **newly confirmed 70 substantive image/figure/data errata** (plus `14` administrative, `11` other, and `13` without full text), substantially improving Tier A risk-ranking sensitivity.

### 1.3 Selected High-Priority Retractions, EoCs, and Duplicate-Image Errata
1. **3 Verified Expressions of Concern (EoCs)**:
   - **`82125032` | *Nature* (2026)** `10.1038/s41586-026-10113-6` (`PMID:41708849`): *In vivo base editing of Chd3 rescues behavioural abnormalities in mice* — corresponding/senior authors include Life Sciences Jieqing grantee **Zilong Qiu (`31625013`)** and Fei Li. Retraction Watch flags `Concerns/Issues about Data; Investigation by Journal/Publisher`, with linked PubPeer discussion.
   - **`82125030` | *Nature Microbiology* (2025→2026)** `10.1038/s41564-025-01985-x` (`PMID:40251448`, **Peng Jiang**): Due to duplicated values in Fig. 1d/e Source Data, the paper underwent a correction (Nov 2025), an Expression of Concern (Dec 2025), and was ultimately **retracted (Apr 2026)**.
   - **`30825010` | *Int J Hyperthermia* (2015)** `10.3109/02656736.2015.1091953` (`PMID:26608701`, **Ping Liang**): Retraction Watch flags `Concerns/Issues about Data; Concerns/Issues about Third Party Involvement`.
2. **Recent High-Profile and Multi-Retraction Cases**:
   - **`82225010` | *Nature Communications* (2026)** `10.1038/s41467-026-71553-2` (`PMID:41963348`, Lili Zhou): Retracted over serum creatinine/BUN data errors and image issues in Supplementary Fig. S10.
   - **`81925032` | *Nature Cancer* (2025)** `10.1038/s43018-025-01031-z` (**Xiaoping Miao**): Retracted in 2025.
   - **`81525015` | *Mol Genet Genomic Med* (2019 ×3)** (`10.1002/mgg3.934`, `mgg3.1074`, `mgg3.1097`, **Bofeng Zhu**): Three papers under the same Jieqing grant retracted for data and informed-consent issues (plus 1 additional RW retraction record in the 10-year lab corpus).
   - **`31225027` | *BioMed Res Int* (2013) & *ISRN Virology* (2014)** (**Shaobo Xiao**, Life Sciences): Two retractions under the same grant (including image issues).
   - **`81525021` | *Cancer Letters* (2019) & *STTT* (2023)** (**Jihui Hao**): Two retractions (including `Duplication of/in Image` + PubPeer).
   - **`81125004` | *Molecular Therapy* (2017) & *Mol Ther Nucleic Acids* (2018)** (**Yi Lin**): Two retractions (including `Duplication of/in Image; Manipulation of Images`).
3. **High-Frequency Image / Western Blot Erratum Clusters**:
   - **Tianxin Lin (`81825016`)**: 2 direct Jieqing image errata + 12 PMC full-text confirmed image/data errata across the 10-year lab corpus (**14 total**), with **104** PMC OA papers from 2018–2026.
   - **Xiaochun Bai (`81625015`)**: 1 retraction (*Molecular Therapy*) + 6 confirmed image/data errata (including *Cell Prolif*, etc.), with 42 PMC OA papers from 2018–2026 (23 Nature-family).
   - **Lili Chen (`31725011`, Life Sciences)**: A single *Cell Proliferation* paper received a first erratum in 2024 for Western blot band errors in Figure 4A/4B (`PMID:39301697`), followed by a second erratum in 2026 for duplicated micrographs in Figure 5A (`PMID:41587943`); **4** confirmed image/data errata total.

---

## 2. Phase 4 32-Slot Parallel Audit Target Cohort (`top32_target_labs.json` / `.csv`)

### 2.1 Stratification Rules and Data Integrity Checks
To support Phase 4 **32-slot parallel multimodal deep audits** (cross-paper/cross-year image deduplication + Excel/Source Data statistical verification + primer/sequencing consistency checks), all 32 target laboratories passed 5 mandatory quality-control checks:
1. **100% Verified Identifiers**: All 32/32 entries possess a unique `OpenAlex Author ID`, unique `ORCID`, standardized `ROR` institution code, and exact 8-digit `NSFC Jieqing grant number`.
2. **Strict Homonym Disambiguation**: Combined `ORCID [auid]` + `ORCID Public API` + `OpenAlex institution ROR intersection` filtering prevents contamination from common Chinese-name homonyms. Grant attribution was manually audited for multi-grant PIs (excluding co-authored external grants such as `82325027`, while retaining verified 2024–2025 Jieqing renewal pairs such as `31925017/32525003`, `31925013/32525002`, and `31825006/32425004`).
3. **Clear Two-Tier Stratification**:
   - **Priority Tier A (22 labs, `Agent_01`–`Agent_22`)**: Each has **≥ 1 verified retraction/EoC (17 labs)** or **≥ 4 PMC full-text confirmed image/data errata (5 labs)**, and **19–104** PMC OA papers from 2018–2026 (well above the ≥ 8 baseline).
   - **Priority Tier B (10 labs, `Agent_23`–`Agent_32`)**: All are high-output **Life Sciences (`3YY25*`)** wet-lab/multi-omics laboratories, each with **31–90** PMC OA papers from 2018–2026, **10–46** Nature-family papers, and substantial GEO/SRA repository accessions (`DataBankList`).
4. **Cohort Aggregate Scale**:
   - Domain split: **17 Life Sciences (`3YY25*`)** + **15 wet-lab Medicine/Interdisciplinary (`8YY25*`)**.
   - Open-access corpus queued for audit: **2,182** 10-year (2016–2026) OA papers (`2,181` with DOI, **1,860 with PMCID**, **1,690 PMC OA papers from 2018–2026**, and **81 with explicit GEO/SRA/BioProject or other DataBank accessions**).
   - Total historical high-risk signals captured in the cohort: **25 retractions/EoCs** + **79 confirmed image/figure/data errata**.

### 2.2 Complete Top-32 Target Lab Deployment Table (`Agent_01` – `Agent_32`)

| Rank / Slot | Tier | Division | PI Name | OpenAlex ID | ORCID | Host Institution (ROR) | Jieqing Grant(s) | Retr./EoC | Confirmed Img/Data Errata | 10y OA Total | 18–26 PMC OA | Wet-Lab PMC | Nature-Family | GEO/DB | Priority Score |
| :---: | :---: | :---: | :--- | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| #01 (`Agent_01`) | **Tier_A** | Medicine | **Bofeng Zhu** | `A5016021980` | `0000-0002-9038-2342` | Xi'an Jiaotong University (`017zhmm22`) | `81525015` | **4** | 0 | 106 | 68 | 29 | 0 | 1 | 255.05 |
| #02 (`Agent_02`) | **Tier_A** | Medicine | **Xiaochun Bai** | `A5100636559` | `0000-0001-9631-4781` | Southern Medical University (`01vjw4z39`) | `81625015` | **1** | **6** | 48 | 42 | 38 | 23 | 5 | 232.90 |
| #03 (`Agent_03`) | **Tier_A** | Medicine | **Tianxin Lin** | `A5003905939` | `0000-0003-3180-8697` | Sun Yat-sen Memorial Hospital (`01px77p81`) | `81825016` | 0 | **14** | 117 | 104 | 80 | 13 | 1 | 209.80 |
| #04 (`Agent_04`) | **Tier_A** | Medicine | **Peng Jiang** | `A5038161005` | `0000-0002-4218-0092` | Center for Life Sciences / Tsinghua (`05kje8j93`) | `82125030` | **2** | **3** | 30 | 19 | 15 | 10 | 0 | 204.75 |
| #05 (`Agent_05`) | **Tier_A** | Life Sciences | **Tao Cheng** | `A5060867127` | `0000-0002-5925-2769` | CAMS & PUMC (`02drdmm93`) | `30825017` | **1** | **3** | 53 | 52 | 40 | 10 | 5 | 169.00 |
| #06 (`Agent_06`) | **Tier_A** | Life Sciences | **Ping Liang** | `A5006460108` | `0000-0001-8933-6392` | Chinese PLA General Hospital (`04gw3ra78`) | `30825010` | **2** | 0 | 138 | 59 | 39 | 2 | 7 | 167.75 |
| #07 (`Agent_07`) | **Tier_A** | Medicine | **Jianfeng Zhou** | `A5028465455` | `0000-0002-1332-9230` | Tongji Hospital (`04xy45965`) | `81025011` | **1** | **3** | 54 | 51 | 34 | 7 | 7 | 165.50 |
| #08 (`Agent_08`) | **Tier_A** | Medicine | **Yanan Du** | `A5063887888` | `0000-0003-2627-9727` | Center for Life Sciences / Tsinghua (`05kje8j93`) | `82125018` | 0 | **6** | 48 | 40 | 25 | 8 | 2 | 164.05 |
| #09 (`Agent_09`) | **Tier_A** | Life Sciences | **Shaobo Xiao** | `A5066099820` | `0000-0003-0023-9188` | Huazhong Agricultural University (`023b72294`) | `31225027` | **2** | 0 | 48 | 44 | 24 | 1 | 1 | 148.40 |
| #10 (`Agent_10`) | **Tier_A** | Medicine | **Yang Yu** | `A5051894963` | `0000-0002-4310-1966` | Peking University Third Hospital (`04wwqze12`) | `82225019` | 0 | **5** | 46 | 38 | 29 | 14 | 1 | 147.45 |
| #11 (`Agent_11`) | **Tier_A** | Life Sciences | **Lili Chen** | `A5100349900` | `0000-0002-9965-8990` | Huazhong Univ of Sci & Tech (`00p991c53`) | `31725011` | 0 | **4** | 39 | 37 | 22 | 7 | 1 | 147.10 |
| #12 (`Agent_12`) | **Tier_A** | Life Sciences | **Ning Gao** | `A5013434529` | `0000-0003-3067-9993` | Peking University (`02v51f717`) | `31725007` | 0 | **4** | 77 | 46 | 43 | 34 | 4 | 142.75 |
| #13 (`Agent_13`) | **Tier_A** | Medicine | **Jihui Hao** | `A5079537374` | `0000-0002-1607-1730` | Tianjin Med Univ Cancer Inst (`0152hn881`) | `81525021` | **2** | 0 | 39 | 34 | 32 | 13 | 0 | 142.20 |
| #14 (`Agent_14`) | **Tier_A** | Medicine | **Xiaoping Miao** | `A5005035346` | `0000-0002-6818-9722` | Wuhan University (`033vjfk17`) | `81925032` | **1** | **3** | 90 | 56 | 25 | 7 | 3 | 141.45 |
| #15 (`Agent_15`) | **Tier_A** | Medicine | **Yi Lin** | `A5090942414` | `0000-0001-8956-5734` | Shanghai Jiao Tong University (`0220qvk04`) | `81125004` | **2** | 0 | 53 | 45 | 17 | 5 | 3 | 136.65 |
| #16 (`Agent_16`) | **Tier_A** | Medicine | **Junling Liu** | `A5100701947` | `0000-0002-2510-790X` | Shanghai Jiao Tong University (`0220qvk04`) | `81525001` | **1** | **3** | 45 | 40 | 27 | 7 | 0 | 136.35 |
| #17 (`Agent_17`) | **Tier_A** | Life Sciences | **Dezhi Mu** | `A5056073315` | `0000-0002-2599-7041` | Sichuan University (`011ashp19`) | `30825039` | **1** | **2** | 72 | 72 | 23 | 4 | 3 | 133.75 |
| #18 (`Agent_18`) | **Tier_A** | Medicine | **Rui Chen** | `A5100403656` | `0000-0002-7003-6602` | Capital Medical University (`013xs5b60`) | `82025031` | **1** | **3** | 60 | 57 | 19 | 4 | 1 | 132.95 |
| #19 (`Agent_19`) | **Tier_A** | Life Sciences | **Zilong Qiu** | `A5029546120` | `0000-0003-4286-3288` | CAS / Xinhua Hosp SJTU (`034t30j35`) | `31625013` | **1** | **2** | 47 | 31 | 25 | 10 | 0 | 132.25 |
| #20 (`Agent_20`) | **Tier_A** | Medicine | **Weiguo Zou** | `A5022404028` | `0000-0003-2516-0302` | Chinese Academy of Sciences / CEMCS (`034t30j35`) | `81725010` | **1** | **1** | 65 | 50 | 44 | 23 | 3 | 131.60 |
| #21 (`Agent_21`) | **Tier_A** | Medicine | **Hai-Qiang Mai** | `A5037467201` | `0000-0002-9035-6814` | Sun Yat-sen Univ Cancer Center (`0400g8r85`) | `81425018` | **1** | **1** | 69 | 50 | 41 | 9 | 4 | 111.85 |
| #22 (`Agent_22`) | **Tier_A** | Medicine | **Dan Xie** | `A5075846774` | `0000-0003-2242-3138` | Sun Yat-sen Univ Cancer Center (`0400g8r85`) | `81225018` | **1** | **1** | 36 | 30 | 29 | 20 | 2 | 109.05 |
| #23 (`Agent_23`) | **Tier_B** | Life Sciences | **Fuchou Tang** | `A5003323474` | `0000-0002-8625-7717` | Peking University (`02v51f717`) | `31625018` | 0 | 1 | 135 | 90 | 81 | 31 | 4 | 258.20 |
| #24 (`Agent_24`) | **Tier_B** | Life Sciences | **Yulong Li** | `A5100428710` | `0000-0002-9166-9919` | Peking University (`02v51f717`) | `31925017, 32525003` | 0 | 2 | 96 | 86 | 74 | 46 | 2 | 244.80 |
| #25 (`Agent_25`) | **Tier_B** | Life Sciences | **Long Zhang** | `A5100363498` | `0000-0001-8139-0474` | Zhejiang University (`00a2xv884`) | `31925013, 32525002` | 0 | 2 | 89 | 77 | 75 | 25 | 2 | 222.20 |
| #26 (`Agent_26`) | **Tier_B** | Life Sciences | **Bin Zhou** | `A5100673837` | `0000-0001-5278-5522` | Chinese Academy of Sciences / CEMCS (`034t30j35`) | `31625019` | 0 | 2 | 91 | 71 | 65 | 33 | 2 | 212.60 |
| #27 (`Agent_27`) | **Tier_B** | Life Sciences | **Wei Li** | `A5100318024` | `0000-0001-7864-404X` | Chinese Academy of Sciences / IOZ (`034t30j35`) | `32225030` | 0 | 2 | 72 | 62 | 58 | 20 | 2 | 166.80 |
| #28 (`Agent_28`) | **Tier_B** | Life Sciences | **Shuhua Xu** | `A5032774298` | `0000-0002-1975-1002` | CAS / Fudan University (`034t30j35`) | `31525014` | 0 | 1 | 93 | 68 | 49 | 10 | 3 | 154.60 |
| #29 (`Agent_29`) | **Tier_B** | Life Sciences | **Yuanhe Yang** | `A5014814366` | `0000-0002-5399-4606` | CAS / Institute of Botany (`034t30j35`) | `31825006, 32425004` | 0 | 0 | 73 | 38 | 31 | 26 | 4 | 136.40 |
| #30 (`Agent_30`) | **Tier_B** | Life Sciences | **Fangqing Zhao** | `A5087698339` | `0000-0002-6216-1235` | CAS / Beijing Inst of Life Sci (`034t30j35`) | `32025009` | 0 | 1 | 62 | 55 | 36 | 15 | 2 | 131.40 |
| #31 (`Agent_31`) | **Tier_B** | Life Sciences | **Fangfang Zhou** | `A5100736734` | `0000-0003-1870-7584` | Soochow University (`05t8y2r12`) | `32125016` | 0 | 1 | 53 | 47 | 45 | 12 | 0 | 130.40 |
| #32 (`Agent_32`) | **Tier_B** | Life Sciences | **Hui Yang** | `A5080035671` | `0000-0003-3590-722X` | CAS / Institute of Neuroscience (`034t30j35`) | `31925016` | 0 | **3** | 38 | 31 | 29 | 17 | 4 | 117.00 |

---

## 3. Deliverables and Phase 4 Dispatch Guide

All deliverables have been synced to both the **R2 remote directory** and the **local summary directory**:

| Filename | R2 Path (`/home/auditor/10T3/paper_audit/cohort_triage/`) | Local Path (`d:\coding\论文审查\cohorts\jieqing_triage\`) | Description |
| :--- | :--- | :--- | :--- |
| `top32_target_labs.json` | `/home/auditor/10T3/paper_audit/cohort_triage/top32_target_labs.json` | [top32_target_labs.json](file:///d:/coding/论文审查/cohorts/jieqing_triage/top32_target_labs.json) | Master 32-slot dispatch manifest (1.59 MB; complete identifiers, prior signal evidence, and **2,182** 10-year OA DOI/PMID/PMCID/GEO-SRA records) |
| `top32_target_labs.csv` | `/home/auditor/10T3/paper_audit/cohort_triage/top32_target_labs.csv` | [top32_target_labs.csv](file:///d:/coding/论文审查/cohorts/jieqing_triage/top32_target_labs.csv) | Flat summary table for the Top-32 target laboratories |
| `jieqing_errata_retractions.csv` | `/home/auditor/10T3/paper_audit/cohort_triage/jieqing_errata_retractions.csv` | [jieqing_errata_retractions.csv](file:///d:/coding/论文审查/cohorts/jieqing_triage/jieqing_errata_retractions.csv) | Full deduplicated table of **173** Jieqing retractions, EoCs, and errata (including substantive image/data classification labels and evidence snippets) |
| `jieqing_triage_report_en.md` | `/home/auditor/10T3/paper_audit/cohort_triage/jieqing_triage_report_en.md` | [jieqing_triage_report_en.md](file:///d:/coding/论文审查/cohorts/jieqing_triage/jieqing_triage_report_en.md) | This English triage summary report ([Chinese version](jieqing_triage_report.md)) |

### Phase 4 Parallel Execution Recommendations
- **Slot Mapping**: Each audit worker reads `top32_target_labs.json["labs"][i]["oa_papers_last_10y"]` according to its `agent_slot` (`Agent_01`–`Agent_32`), prioritizing PMC original figures, Source Data Excel supplements, and methodological primers/sequences for papers with `is_pmc_oa == true` (**1,860 PMCIDs**) and `is_nature_family == true`.
- **Cross-Paper Deduplication Priorities**: Prioritize **within-lab, cross-year, cross-paper sub-image feature FAISS retrieval** for the top Tier A laboratories—especially those with repeated image-duplication/Western blot errata or image-related retractions (`Xiaochun Bai`, `Tianxin Lin`, `Peng Jiang`, `Lili Chen`, `Yanan Du`, `Yang Yu`, `Shaobo Xiao`, `Jihui Hao`, `Yi Lin`, `Weiguo Zou`, `Zilong Qiu`)—while running Source Data statistical anomaly checks, primer/vector consistency verification, and GEO/SRA sequencing duplication checks across the high Nature/GEO-SRA density **Tier B Life Sciences** cohort.
