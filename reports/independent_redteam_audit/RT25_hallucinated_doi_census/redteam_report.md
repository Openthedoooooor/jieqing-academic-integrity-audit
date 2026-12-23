# RT-25 Independent Red Team Audit: Hallucinated / Swapped DOI Census & Bo Huang Paper 17 Erratum Check

- **Date (UTC)**: `2026-12-21`
- **Compute Host**: R1 (`~/rt_work/rt25`, max 6 threads; EuropePMC + Crossref + NCBI E-utilities + OpenAlex; **zero** paywall/bot bypass)
- **Scope**: **1,810** unique DOIs covering **ALL 1,539 rows** of `live_unique_l1_papers_master.csv`, **ALL 100 rows** of `top100_highest_impact_unretracted_l1.csv`, and **ALL 1,721 rows** of `all_l1_impact_graded_summary.csv`.
- **API Coverage**: EuropePMC DOI hits **1,798/1,810**; Crossref HTTP 200 **1,539/1,546** (`404`: **5**, transient error: **2**).

---

## 1. Bo Huang Paper 17 & 2025 Published Erratum Deep-Check

| Item | Identifier / Status | Verified Finding |
| :--- | :--- | :--- |
| **Master CSV / ADV-5 / Graded S-tier** | `10.1016/j.immuni.2019.09.006` (`183` cites, Tier S) | **HALLUCINATED / SWAPPED DOI (`NON_MAINLAND_LEAK`)** — resolves to `PMID 31628053` (*Butyrophilin-like 3 Directly Binds a Human Vγ4+ T Cell Receptor…*, Hayday AC & Willcox BE, **King's College London / University of Birmingham, UK**). Note: it is in `all_l1_impact_graded_summary.csv` (Tier S, 183 cites), NOT in `top100_highest_impact_unretracted_l1.csv`. |
| **Real Bo Huang Paper 17** | `10.1016/j.immuni.2019.06.014` (`PMID 31471107`) | *Targeting Degradation of the Transcription Factor C/EBPβ Reduces Lung Fibrosis by Restoring Activity of the Ubiquitin-Editing Enzyme A20 in Macrophages.* (CAMS & PUMC, Beijing; Bo Huang 20/21, Zhuo-Wei Hu last). Audited claim: Table S2 `Human TGFB1` primers match `Homo sapiens BMP7` (`NM_001719.3`, 160 bp, 0/0-mm). |
| **2025 Published Erratum** | `10.1016/j.immuni.2025.06.015` (`PMID 40562039`, `PII S1074-7613(25)00284-5`) | Confirmed official `ErratumFor` `PMID 31471107` via **PubMed** + **Crossref `update-to`** (*Immunity*. 2025 Jul 8;58(7):1869, Epub 2025 Jun 24). |
| **Erratum Full-Text Availability** | OpenAlex `oa_status: "bronze"` | PubMed abstract is **empty**; EuropePMC has **no PMCID** (`isOpenAccess: "N"`); Crossref has **no abstract**; direct `urllib` GET to `https://www.cell.com/action/showPdf?pii=S1074761325002845` returned **HTTP 403** (no bypass attempted). |

### Definitive Verdict on Bo Huang Paper 17
- **Wrong DOI (`10.1016/j.immuni.2019.09.006`)**: **`NON_MAINLAND_LEAK`** (must be purged from master CSV and S-tier graded CSV).
- **Real Paper (`10.1016/j.immuni.2019.06.014`)**: **`ALREADY_CORRECTED_OR_EOC`** *(with explicit qualifier `ERRATUM_SCOPE_UNVERIFIABLE_CELL_403`)* — the ledger's `CLEAN` notice status is **provably false** because a 2025-07-08 Published Erratum exists; however, because the 1-page PDF text (`Immunity` 58(7):1869) is inaccessible without browser/subscription access, **we CANNOT verify from public APIs whether `Table S2` (`TGFB1` → `BMP7`) was corrected or whether this is a `HALF_PATCHED_ERRATUM`**. A human should open the bronze OA PDF link once in a normal browser to confirm its exact scope.

---

## 2. Full-Ledger Hallucinated / Swapped DOI & Cross-ID Census (1,810 Unique DOIs)

| Defect Class | Count | Where It Lives | Severity / Root Cause |
| :--- | ---: | :--- | :--- |
| **Swapped/Hallucinated DOI (known)** | **1** | `live_unique_l1_papers_master.csv` + `all_l1_impact_graded_summary.csv` | `10.1016/j.immuni.2019.09.006` (UK paper `PMID 31628053`). **Root cause**: all 6 metadata columns were BLANK in master CSV! |
| **DOI HTTP 404 (Check-digit Hallucinations)** | **4** | `all_l1_impact_graded_summary.csv` ONLY (not in master) | 3 single-char check-digit errors (`-0`→`-4`, `-y`→`-9`, `-8`→`-z`) + 1 completely bogus DOI (`10.3389/fimmu.2024.1476479` paired with a Brazil fishing-village geography PMID!). |
| **Corrupted `pmcid` (points to unrelated paper!)** | **38** | `live_unique_l1_papers_master.csv` (**2 in Top-100: Rank #24 & #74**) | Valid DOI, but `pmcid` column resolves to a totally unrelated paper (e.g., Weddell seal genome, widow spiders, Demodex nipple sinus, DEEPred protein prediction). |
| **Corrupted `pmid` (points to unrelated paper!)** | **34** | `all_l1_impact_graded_summary.csv` ONLY (**0** in master, **0** in Top-100!) | SYN-1 grading pipeline introduced 34 wrong `pmid` values (29 overlapping master DOIs + 5 graded-only) pointing to unrelated papers! |
| **Title Mismatch (`SeqMatcher` & `Jaccard` < 0.65)** | **10** | 9 in master + 1 in Top-100 (**Rank #64, Tier S**) | PIs match canonical authors, so NOT swapped DOIs — rather **LLM-paraphrased / semantically drifted titles** (e.g., *CRISPR-Cas9 SARS-CoV-2* instead of *mRNA vaccine* on `10.1038/s41551-024-01208-4`!). |
| **Real `pi_or_corresponding` NOT in authors** | **0** | Among 1,052 populated Latin PI rows | All 27 automated flags were benign literal placeholder strings (`"N/A (cohort-level table audit)"`). **Caveat**: 460 master rows have blank `pi_or_corresponding`! |
| **Blank-metadata Blind-Spot Rows** | **4** | `live_unique_l1_papers_master.csv` (`special_BH9`/`BH10`) | Only 4 rows have `pmid`, `pmcid`, `title`, and `pi` all blank: 3 resolve to genuine Bo Huang papers (`40782798`, `34348966`, `29764867`) and 1 is the UK hallucinated DOI (`31628053`). |

### A. The 4 Check-Digit / Hallucinated 404 DOIs (in `all_l1_impact_graded_summary.csv`)
| Bad DOI (HTTP 404) | Listed PMID | Real DOI of That PMID | Real Title |
| :--- | :--- | :--- | :--- |
| `10.1038/s41551-024-01208-0` | `38714892` | `10.1038/s41551-024-01208-4` | Dendritic-cell-targeting virus-like particles as potent mRNA vaccine carriers. |
| `10.1038/s41392-026-02577-y` | `41714596` | `10.1038/s41392-026-02577-9` | The consensus molecular subtypes of esophageal squamous cell carcinoma. |
| `10.1038/s41467-025-66078-8` | `41402284` | `10.1038/s41467-025-66078-z` | A cis-regulatory element of the PHYTOCHROME A gene confers the submergence escape cap |
| `10.3389/fimmu.2024.1476479` | `39659769` | `10.1002/geo2.159` | The conceptual potential of 'more-than-human care': A reflection with an artisanal fi |

### B. The 10 Drifted / Hallucinated Titles (`SeqMatcher < 0.65` & `Jaccard < 0.65`)
| DOI | Source | Top-100 | Ledger Title | Canonical Title | SM / Jac |
| :--- | :--- | :---: | :--- | :--- | :---: |
| `10.1038/s41419-025-07438-x` | `ADV-5` | - | CD44 drives renal fibrosis / tubular injury (PMID 39979265; previ | Tubular CD44 plays a key role in aggravating AKI through NF-κB p6 | `0.2241` / `0.0857` |
| `10.2337/db24-0701` | `ADV-6` | - | AGEs-Induced Hepatocyte-Derived Extracellular Vesicles Impede Dia | Extracellular Vesicle–Associated miR-ERIA Exerts the Antiangiogen | `0.3643` / `0.2692` |
| `10.1038/s41551-024-01208-4` | `ADV-17` | - | Transient delivery of CRISPR-Cas9 ribonucleoprotein via engineere | Dendritic-cell-targeting virus-like particles as potent mRNA vacc | `0.4921` / `0.125` |
| `10.1038/s41467-025-60677-6` | `ADV-18/Live` | - | CFAP100 couples microtubule glutamylation to spindle pole integri | CFAP100 couples microtubule glutamylation to spindle pole integri | `0.6293` / `0.4286` |
| `10.1038/s44319-024-00092-y` | `ADV-15` | - | Loss of HDAC6 protects against liver ischemia/reperfusion injury  | XIAP-mediated degradation of IFT88 disrupts HSC cilia to stimulat | `0.22` / `0.08` |
| `10.1038/s41467-023-41609-8` | `ADV-18/Live` | - | Engineered apoptotic bodies for enhanced colitis therapy (via mac | Nongenetic surface engineering of mesenchymal stromal cells with  | `0.3519` / `0.0` |
| `10.1038/s41467-021-21963-1` | `ADV-5` | - | PRMT7-mediated arginine methylation of hnRNPA1 suppresses alterna | Profiling PRMT methylome reveals roles of hnRNPA1 arginine methyl | `0.4889` / `0.2632` |
| `10.1038/s42255-020-00289-0` | `ADV-9` | - | AMPK–PAK–myosin VI axis recruits axonal mitochondria to presynapt | The cross-talk of energy sensing and mitochondrial anchoring sust | `0.383` / `0.0714` |
| `10.1038/s41467-019-12145-1` | `ADV-18/Live` | - | USP19 negatively regulates TLR3/4-mediated signaling by promoting | Regulation of TRIF-mediated innate immune response by K27-linked  | `0.18` / `0.1818` |
| `10.1038/s41586-025-08656-1` | `` | 64 | Single-cell multi-omic CoTACIT epigenome profiling in mouse early | Genome-coverage single-cell histone modifications for embryo line | `0.3882` / `0.0833` |

### C. Top-100 S-to-D Leaderboard Poisoning Findings (`top100_highest_impact_unretracted_l1.csv`)
1. **Rank #24 (`10.1038/s41467-019-10004-7`, Tier A, 908 cites)**: Carries **wrong `pmcid` `PMC6517386`** → actually `10.1038/s41598-019-43708-3` (*DEEPred: Automated Protein Function Prediction...*).
2. **Rank #74 (`10.1038/s41467-022-28611-2`, Tier A, Jie Qiao)**: Carries **wrong `pmcid` `PMC8854659`** → actually `10.1038/s42003-022-03089-2` (*The Antarctic Weddell seal genome...*).
3. **Rank #64 (`10.1038/s41586-025-08656-1`, Tier S, Aibin He)**: **Missing from `live_unique_l1_papers_master.csv`** AND carries paraphrased working-note title (`Single-cell multi-omic CoTACIT epigenome profiling... (Wave-4 BLAST-L1 Seed)`) instead of real title (*Genome-coverage single-cell histone modifications for embryo lineage tracing*).
4. **Rank #9 (`10.1038/s41556-020-0562-4`, Tier S, 402 cites) — `NON_MAINLAND_LEAK` candidate**: All 4 corresponding authors with email in EuropePMC are non-Mainland (`Miki Y` Japan, `Sicinski P` US, `Freeman GJ` US, `Wei W` US/Harvard). Only middle authors carry Xi'an Jiaotong Univ affiliations.
5. **Rank #34 (`10.1038/s41556-020-0485-0`, Tier S, 391 cites)** & **Rank #63 (`10.1038/s41586-023-06519-1`, Tier S, 98 cites)**: Last 2 authors lack Mainland China keywords (`Tel Aviv Univ`, `HSS New York`). Flagged for manual corresponding-author check (EuropePMC returned transient HTTP 503 on follow-up call). *(Rank #52 `10.1038/s41586-022-04888-7` was cleared as co-corresponding with Yulong He & Changhua Zhang.)*

### D. Sample of Master CSV Corrupted `pmcid` Rows (38 total; see `verdicts.json` for full list)
| DOI | Wrong Master `pmcid` | `pmcid`'s Actual DOI | Actual Unrelated Paper Title |
| :--- | :--- | :--- | :--- |
| `10.1038/s41418-026-01927-y` | `PMC13786416` | `10.1002/pd.70278` | Transplacental Flecainide and/or Digoxin for Fetal Tachyarrhythmias: T |
| `10.1038/s42003-026-10332-7` | `PMC13479370` | `10.1098/rsbl.2026.0211` | Crossing experiments suggest a simple genetic basis of complex male se |
| `10.1038/s41592-025-02962-2` | `PMC12904789` | `10.1038/s41592-025-02909-7` | Pertpy: an end-to-end framework for perturbation analysis. |
| `10.1038/s41556-026-01926-8` | `PMC8650955` | `10.1038/s41556-021-00796-6` | A single-cell transcriptomic landscape of the lungs of patients with C |
| `10.1038/s41467-026-71189-2` | `PMC13022878` | `10.1021/jacs.6c00565` | Beyond-Kasha Photochemistry in a Heteroleptic Platinum-Dithiolene Comp |
| `10.1038/s41467-026-73071-7` | `PMC13063400` | `10.1007/s10803-025-06960-3` | Associations Between Audiovisual Integration and Reading Comprehension |
| `10.1038/s41467-026-75772-5` | `PMC13433754` | `10.3389/fimmu.2026.1815122` | Targeting CD47-mediated cancer senescence, a novel strategy for cancer |
| `10.1038/s41467-026-76664-4` | `PMC13549659` | `10.21142/2523-2754-1403-2026-294` | Oral Health in Extreme Environments: A Global Health Challenge. |
| `10.1038/s41467-026-77785-6` | `PMC13548891` | `10.1002/smll.74550` | Upcycling Fungal Mycelium Into Hard Carbon With Zn-Engineered Graphiti |
| `10.1038/s42003-025-07997-x` | `PMC11965239` | `10.1007/s11065-024-09631-9` | Neural Correlates of Semantic Interference and Phonological Facilitati |
| `10.1038/s41467-025-64149-9` | `PMC12518414` | `10.1007/s10539-025-09998-w` | A bounded hierarchy framework for the evolution of syntax. |
| `10.1038/s41586-024-08307-x` | `PMC11711092` | `10.1038/s41586-024-08169-3` | Foundation models for fast, label-free detection of glioma infiltratio |

---

## 3. Remediation Checklist
1. **Purge `10.1016/j.immuni.2019.09.006`** from `live_unique_l1_papers_master.csv`, `ADV-5`, and `all_l1_impact_graded_summary.csv`; replace with `10.1016/j.immuni.2019.06.014` (`PMID 31471107`) tagged **`ALREADY_CORRECTED_OR_EOC`** pending human browser check of `https://www.cell.com/action/showPdf?pii=S1074761325002845` (p. 1869).
2. **Fix all 38 corrupted `pmcid` values** in `live_unique_l1_papers_master.csv` (and Top-100 Ranks #24 and #74) by canonical EuropePMC DOI lookup.
3. **Fix all 34 corrupted `pmid` values + 4 HTTP-404 DOIs** in `all_l1_impact_graded_summary.csv` (re-run SYN-1 joining strictly on canonical DOI).
4. **Overwrite the 10 drifted/paraphrased titles** with canonical Crossref/PubMed titles — especially `10.1038/s41551-024-01208-4` (mRNA vaccine, NOT CRISPR-Cas9 SARS-CoV-2) and Top-100 Rank #64.
5. **Populate metadata for the 3 remaining blank Bo Huang rows** (`40782798`, `34348966`, `29764867`) and enforce a hard pipeline CI invariant: **zero blank `(pmid, pmcid, title, pi)` rows allowed; every `(doi, pmid, pmcid)` triple must cross-resolve identically via EuropePMC/Crossref**.
6. **Verify corresponding-author Mainland affiliation** on Top-100 Ranks #9 (402 cites, confirmed non-Mainland corresponding authors), #34 (391 cites), and #63 (98 cites).
