# Task Force BH-1 Report: Bo Huang (黄波) Academic Genealogy, Errata History & Full-Career Source Data Audit

> **Generated**: 2026-12-20T13:45:22.367138+00:00  
> **Overlap Assertion**: `doi_overlap == 0`, `pmid_overlap == 0` vs C107 (`41826762`), C131 (`38263463`, `36471170`, `35292781`, `32286295`, `31844113`), and C148 (`38172124`).  
> **Homonym Disambiguation**: `1,388` PubMed candidates fetched → **`1,110` homonyms cleanly rejected** (excluding UCSF optical microscopy Bo Huang, CUHK GIS/remote-sensing Bo Huang, PUMCH/Fuwai clinical homonyms) → **`259` primary/review papers (`2002–2026`) + `19` notice records** strictly anchored to CAMS IBMS / PUMC, HUST Tongji Medical College, and Mount Sinai postdoc (`Shu-Hsia Chen` / `Huabao Xiong` / `Jay C. Unkeless`).

---

## 1. Executive Headline

| Metric | Value | Notes |
|---|---:|---|
| **Disambiguated Career Papers (2002–2026)** | **259** | `cams_ibms_and_tongji`: 80 · `hust_tongji_era`: 134 · `cams_ibms_era`: 39 · `mount_sinai_us`: 5 (quarantined) · `core_collab`: 1 |
| **Author Role Split** | **109 Last / 31 2nd-Last / 92 Middle / 27 First** | Independent vs collaborative responsibility separated |
| **Prior Verified L1s (C107 + C131, EXCLUDED)** | **6** | `41826762` (*Nat Chem Biol* 2026), `38263463` (*Nat Immunol* 2024), `36471170` (*Nat Immunol* 2023), `35292781` (*Nat Cell Biol* 2022), `32286295` (*Nat Commun* 2020), `31844113` (*Nat Commun* 2019) |
| **NEW Excel Papers / Workbooks Audited (BH-1)** | **12 papers / 99 workbooks** | 11 Nature-family (85 wbs) + 1 *Protein & Cell* (14 wbs) |
| **NEW Verified `L1` (Hard Fabrication)** | **1** | **`PMID 42919905`** (*Nature Biomedical Engineering* 2026, **Bo Huang 17/17 last & corresponding**) |
| **NEW Verified `L2` (Secondary / Conservative)** | **1** | **`PMID 35377064`** (*Protein & Cell* 2022, middle co-author; `ORF == N` copies in 5/21 incl. 3/3 Muscle) |
| **Combined Career Verified Source Data `L1`s** | **7** | **6 prior (C107+C131) + 1 brand-new (BH-1)** — spanning *Nat Immunol* (2), *Nat Cell Biol* (1), *Nat Chem Biol* (1), *Nat Biomed Eng* (1), *Nat Commun* (2) |
| **PMC Full-Text XMLs Scanned (ICLAC v14 + Math)** | **135 / 135 (100% CLEAN)** | `0/135` ICLAC v14 Table-1 · `0/135` closed-form `effect_outside_ci` |
| **Existing PubMed Retraction / EOC / Errata** | **3 Retracted · 1 EOC (2025) · 11 Errata** | 15 primary papers flagged in PubMed history (19 notice records total) |
| **Paywalled P0 Flagship Export** | **203** | Exported to `bohuang_paywalled_p0.csv` & `.ris` for campus-network inspection |

---

## 2. Newly Verified Findings (BH-1, `doi_overlap == 0`)

### 2.1 NEW `L1` — `PMID 42919905` (*Nature Biomedical Engineering*, 2026-10-23)
- **Title**: *Autologous erythrocyte microparticles drive antitumour T cell immunity via haem-mediated dendritic cell activation*
- **DOI**: `10.1038/s41551-026-01795-4` · **Status**: Live, **unretracted, zero errata** (Crossref verified `2026-12-20`)
- **Authors**: **Ke Tang (1st)**, **Yue Liang (梁悦, 2nd — `<dc:creator>梁悦</dc:creator>` in `MOESM8/docProps/core.xml`, modified `2026-06-05`)**, ..., Huafeng Zhang, Jingwei Ma, Jie Chen, Yabo Zhou, Jiadi Lv, **Bo Huang (17/17 Last & Corresponding, `tjhuangbo@hotmail.com`, CAMS IBMS & HUST Tongji)**
- **Raw OOXML Evidence (`41551_2026_1795_MOESM8_ESM.xlsx`, sheet `6a`, `<f>=0` zero formulas)**:
  - **`Cytosol` replicates (`B2:D7`) across ALL 6 independent timepoints (`2 h, 6 h, 12 h, 24 h, 36 h, 48 h`)**:
    - `rep2 / rep1` = **`0.91383915`** (`CV = 4.496 × 10^-7`, range `0.9138383–0.9138396`)
    - `rep3 / rep1` = **`1.04089149`** (`CV = 2.591 × 10^-7`, range `1.0408910–1.0408919`)
    - `rep3 / rep2` = **`1.13903142`** (`CV = 6.37 × 10^-7`)
  - **Same-Sheet Internal Negative Control (`Nucleus`, `E2:G7`)**:
    - `rep2 / rep1` `CV = 0.1890` (**420,374× looser** than `Cytosol`!)
    - `rep3 / rep1` `CV = 0.0935` (**361,057× looser** than `Cytosol`!)
  - Physically impossible under independent biological replicates (`p < 10^-50`).

### 2.2 NEW `L2` (Conservative) — `PMID 35377064` (*Protein & Cell*, 2022)
- **DOI**: `10.1007/s13238-022-00915-5` · **PMCID**: `PMC8978510` · **Role**: Middle co-author
- **Evidence (`13238_2022_915_MOESM2_ESM.xlsx`, `'Viral RNA copies'`)**: 5/21 tissue samples show identical `ORF copies == N copies` (incl. **3/3 Muscle samples**: `10.5`, `2.2`, `18.7`; `Cerebellum Infected.2`: `2.8`; `Medulla Infected.2`: `3.2`). Conservatively graded `L2` (possible copy-paste/template artifact across two ddPCR targets; middle-author role).

---

## 3. Complete Academic Genealogy (`bohuang_lineage_graph.json`)

### 3.1 Mentors / Teachers (早期导师与博士后导师)
| Name | Shared Papers | Era / Years | Affiliation Context |
|---|---:|---|---|
| **Zuo-Hua Feng** | 12 | 2003–2014 (hust_tongji_era) |  |
| **Gui-Mei Zhang** | 7 | 2003–2010 (hust_tongji_era) |  |
| **Huabao Xiong** | 5 | 2005–2011 (mount_sinai_postdoc_us, hust_tongji_era) |  |
| **Dong Li** | 3 | 2002–2003 (hust_tongji_era) |  |
| **Hongtao Wang** | 2 | 2002–2002 (hust_tongji_era) |  |
| **Jay C Unkeless** | 2 | 2005–2005 (mount_sinai_postdoc_us) |  |
| **Huan-Zhong Shi** | 2 | 2011–2012 (hust_tongji_era) |  |
| **Guimei Zhang** | 1 | 2002–2002 (hust_tongji_era) |  |
| **Jusheng Lin** | 1 | 2003–2003 (hust_tongji_era) |  |
| **Hong-Tao Wang** | 1 | 2003–2003 (hust_tongji_era) |  |

### 3.2 Top 15 Disciples / Frequent First & Second Authors (徒子徒孙)
| Name | Total (1st+2nd) | 1st | 2nd | Years | Sample Journals |
|---|---:|---:|---:|---|---|
| **Yuying Liu** | 14 | 11 | 3 | 2017–2025 | Nat Commun, Nat Cell Biol, Mol Cell Oncol |
| **Jingwei Ma** | 12 | 9 | 3 | 2013–2025 | Front Med, Cell Metab, Nat Immunol |
| **Jiadi Lv** | 12 | 7 | 5 | 2018–2025 | Immunity, Research (Wash D C), Sci Transl Med |
| **Huafeng Zhang** | 12 | 7 | 5 | 2015–2024 | Nat Cell Biol, Proc Natl Acad Sci U S A, Signal Transduct Target Ther |
| **Ke Tang** | 11 | 7 | 4 | 2010–2026 | Nat Biomed Eng, Nat Immunol, Cancer Res |
| **Jing Liu** | 6 | 5 | 1 | 2010–2026 | Transl Gastroenterol Hepatol, Methods Mol Biol, Nat Mater |
| **Lei Jin** | 5 | 4 | 1 | 2020–2024 | Heliyon, Reprod Biol Endocrinol, J Ovarian Res |
| **Yabo Zhou** | 5 | 3 | 2 | 2023–2026 | Cell Mol Immunol, Mol Cell, Nat Commun |
| **Zhang Lei** | 5 | 2 | 3 | 2009–2010 | Cancer Sci, Cancer Immunol Immunother, PLoS One |
| **Xiyuan Dong** | 5 | 1 | 4 | 2014–2022 | J Ovarian Res, Biomed Res Int, Arch Gynecol Obstet |
| **Bing-Xin Ma** | 4 | 4 | 0 | 2022–2025 | Biomedicines, Reprod Biol Endocrinol, Front Med (Lausanne) |
| **Jie Chen** | 4 | 3 | 1 | 2020–2026 | Nat Metab, Science, J Clin Invest |
| **Zhenfeng Wang** | 4 | 3 | 1 | 2021–2026 | Protein Cell, Signal Transduct Target Ther, Cell Mol Immunol |
| **Zhuoshun Yang** | 4 | 2 | 2 | 2010–2024 | Proc Natl Acad Sci U S A, Cell Immunol, PLoS One |
| **Yi Zhang** | 4 | 1 | 3 | 2011–2016 | Cell Res, Nat Commun, Cell Mol Immunol |

### 3.3 Top 15 Frequent Senior / Corresponding Co-Authors (经常合作的资深共同作者)
| Name | Total Shared | Senior Pos | Years | Sample Journals |
|---|---:|---:|---|---|
| **Lei Jin** | 45 | 36 | 2014–2026 | Front Endocrinol (Lausanne), Mol Ther, NPJ Digit Med |
| **Xiu Nie** | 22 | 21 | 2017–2026 | Diagnostics (Basel), Front Immunol, Cancer Rep (Hoboken) |
| **Zuo-Hua Feng** | 20 | 18 | 2003–2014 | Breast Cancer Res Treat, Nat Commun, Oncol Rep |
| **Ke Tang** | 62 | 13 | 2010–2026 | Nat Biomed Eng, Nat Metab, Nat Chem Biol |
| **Gui-Mei Zhang** | 18 | 12 | 2003–2014 | Breast Cancer Res Treat, Oncol Rep, Cancer Sci |
| **Jingwei Ma** | 58 | 11 | 2010–2026 | Nat Biomed Eng, Nat Metab, Nat Chem Biol |
| **Yuying Liu** | 33 | 11 | 2016–2025 | Nat Commun, Sci Transl Med, Nat Cell Biol |
| **Yi Zhang** | 30 | 11 | 2011–2024 | Front Immunol, Immunity, Nat Immunol |
| **Xuetao Cao** | 15 | 11 | 2013–2026 | Proc Natl Acad Sci U S A, Nat Commun, Immunity |
| **Ning Wang** | 11 | 11 | 2012–2022 | Cells Dev, Cytoskeleton (Hoboken), EMBO J |
| **Jiadi Lv** | 46 | 10 | 2017–2026 | Nat Biomed Eng, Nat Metab, Nat Chem Biol |
| **Hanwang Zhang** | 11 | 10 | 2013–2026 | Mol Ther, Sci Rep, BMC Genomics |
| **Zhuo-Wei Hu** | 13 | 9 | 2015–2025 | Nat Commun, Sci Transl Med, Autophagy |
| **Jun Fan** | 20 | 8 | 2017–2026 | Diagnostics (Basel), Front Immunol, Cancer Rep (Hoboken) |
| **Guan-Xin Shen** | 12 | 8 | 2007–2013 | J Immunol, Nat Commun, Biochem Biophys Res Commun |

---

## 4. PubMed Retraction / EOC / Erratum History (15 Primary Papers)

| PMID | Year | Journal | Status | Role | Title |
|---|---:|---|---|---|---|
| `37919525` | 2023 | Nature immunology | Erratum | last | Tumor cell-released kynurenine biases MEP differentiation into megakaryocytes in individua |
| `35864538` | 2022 | Journal of hematology & oncology | Erratum | middle | hUC-EVs-ATO reduce the severity of acute GVHD by resetting inflammatory macrophages toward |
| `31740800` | 2019 | Nature immunology | Erratum | second_last_possible_corr | Inducible degradation of lncRNA Sros1 promotes IFN-γ-mediated activation of innate immune  |
| `31471107` | 2019 | Immunity | Erratum | second_last_possible_corr | Targeting Degradation of the Transcription Factor C/EBPβ Reduces Lung Fibrosis by Restorin |
| `31110292` | 2019 | Nature biomedical engineering | Erratum | second_last_possible_corr | The softness of tumour-cell-derived microparticles regulates their drug-delivery efficienc |
| `29491374` | 2018 | Nature communications | Erratum | last | Chloroquine modulates antitumor immune response by resetting tumor-associated macrophages  |
| `29048425` | 2017 | Cell death & disease | **RETRACTED** | middle | Cardamonin induces ROS-mediated G2/M phase arrest and apoptosis through inhibition of NF-κ |
| `28488695` | 2017 | Nature communications | **RETRACTED** | last | Blockade of IDO-kynurenine-AhR metabolic circuitry abrogates IFN-γ-induced immunologic dor |
| `26950165` | 2016 | Biomaterials | Erratum | last | Delivery of oncolytic adenovirus into the nucleus of tumorigenic cells by tumor microparti |
| `23970096` | 2013 | International journal of oncology | Erratum | second_last_possible_corr | Mutation of TGF-β receptor II facilitates human bladder cancer progression through altered |
| `23857586` | 2013 | The Journal of biological chemistry | **RETRACTED**, **EOC** | middle | Zinc finger protein 64 promotes Toll-like receptor-triggered proinflammatory and type I in |
| `23250412` | 2012 | Nature communications | **EOC** | last | Delivery of chemotherapeutic drugs in tumour cell-derived microparticles. |
| `22751180` | 2012 | Nature materials | Erratum | last | Soft fibrin gels promote selection and growth of tumorigenic cells. |
| `17483348` | 2007 | Cancer research | Erratum | first | Listeria monocytogenes promotes tumor growth via tumor cell toll-like receptor 2 signaling |
| `15958541` | 2005 | Cancer research | Erratum | first | Toll-like receptors on tumor cells facilitate evasion of immune surveillance. |

---

## 5. Rejected False-Positive Candidates (0% FP Discipline)
1. `PMID 42919905 (MOESM5::3d)` — LC-MS chromatographic retention-time axis (`6.010132, 6.014591, ...`).
2. `PMID 38360940 (Figure 9)` — Same declared 10-sample correlation cohort (`FLNA`, `YAP`, `KPa`) across Fig. 9b/9c/9d.
3. `PMID 32694521 (Fig.S6 Data)` — 2-fold serial drug dilution `log10` axis (`step = 0.30103 = log10(2)`).
4. `PMID 39261719 (MOESM2–12)` — 2-dp subset triples inside `n=5..6` replicate rows (chance birthday-paradox hits).
