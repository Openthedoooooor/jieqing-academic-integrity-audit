**[简体中文](README.md) | English**

# Empirical Investigation of Data Integrity in Leading Chinese Life-Sciences and Interdisciplinary Research (2010–2026)

> **A cross-modal, double-blind controlled empirical report grounded in public primary files: Source Data workbooks, open full-text XML, high-resolution plates, nucleic-acid reagent sequences, and PDF vector streams.**

Over the past decade, global academic publishing has built an increasingly formidable perimeter against image duplication and cell-line contamination. Crude blot splices and textbook cross-contamination events are retreating quickly. Yet when scrutiny moves beneath the surface of the printed page—into the Source Data spreadsheets journals now require authors to deposit, the primer and knockdown sequences tucked inside supplementary files, and the arithmetic closure of clinical regression tables—a far more complex, and more troubling, picture emerges.

Drawing on open-access literature from mainland China across the life sciences, clinical medicine, and chemistry and materials (2010–2026), anchored by strict double-blind international controls from Europe, North America, and East Asia, and subjected to comprehensive independent cross-verification and falsification, this investigation addresses four central questions: **How pervasive are hidden data anomalies in unretracted top-tier journals? How have they evolved over 17 years? Where, precisely, do China and Western peers diverge? And how do patterns fracture across institutional tiers and disciplines?**

---

## 1. The Scale of the Problem: Hidden Anomalies Are Penetrating Peer Review

Conventional research-integrity surveillance relies heavily on retraction notices—a lagging indicator that typically trails publication by three to six years. Worse, mainstream editorial screening still concentrates on text plagiarism and static image comparison. Almost no journal audits the underlying XML formulas inside author-supplied Source Data workbooks, nor runs automated target alignment on primer and RNA-interference sequences buried in supplementary attachments.

Across **259 research cohorts and methodological sampling waves**, tens of thousands of raw workbooks, and thousands of full-text XML articles, we compiled an initial master ledger of **1,539 candidate primary priority anomalies**. Of those, **`1,533` papers (99.61%)** underwent item-by-item independent re-computation against original public files and live bibliographic verification (Crossref, PubMed, OpenAlex). The calibrated global distribution is as follows:

| Verification Category | Unique Papers | Share | Operational Definition & Disposition |
|---|---:|---:|---|
| **Confirmed priority anomalies (mainland China corr. author)** | **`1,234`** | 80.18% | Independently reproduced from primary files with 13 benign-explanation traps excluded; spans *Nature*, flagship *Nature* portfolio titles, *Nature Communications*, *JCI*, *Science Advances*, *PLOS Biology*, *eLife*, and peers, nearly all currently unretracted and uncorrected |
| **Qualified / caveat retained (alternative explanations)** | **`195`** | 12.67% | Quantitative anomaly is real, but plausible alternatives remain (e.g., undisclosed shared controls, local rounding, formatting flaws); reported separately and never conflated with deliberate manipulation |
| **Downgraded to secondary procedural defects** | **`34`** | 2.21% | Packaging overwrites, statistical notation slips, or single-nucleotide (`1-nt`) typographical errors; removed from the priority list |
| **Non-mainland corresponding author (quarantined)** | **`28`** | 1.82% | Verified via publisher corresponding-author lines as led by overseas or HK/MO/TW laboratories; excluded from mainland totals |
| **Targeted correction or Expression of Concern issued** | **`27`** | 1.75% | Journal has already published a formal notice addressing the specific figure or table; removed from unresolved counts |
| **Retracted false positives** | **`11`** | 0.71% | Independent falsification confirmed a benign origin (e.g., 5-fold cross-validation means, discrete field-area cell-count quantization); permanently removed |
| **Missing public raw file (held pending retrieval)** | **`10`** | 0.65% | Cross-archive trace-back reduced unavailable primary files to 0.65% of candidates |
| **Retracted papers remaining in active ledger** | **`0`** | 0.00% | Live bibliographic checks confirm zero retracted articles remain |

Separately, the database logs **`1,083` papers** with secondary procedural defects (including `331` featuring misidentified cell lines; full-text spot checks confirm `98.1%` were actually used in the reported experiments). A further **`198` pure omics records** with restricted database accessions are quarantined strictly as an open-science compliance metric: live API verification of `220/220` MetaboLights accessions confirmed that every `HTTP 401` status stemmed from curation-queue backlogs at the European Bioinformatics Institute (EBI), not data manipulation.

> **How should these numbers be read?** First, a necessary caveat: **even in higher-risk cohorts, 85% to 98% of open Source Data papers are clean.** This is not a story of universal fraud. What makes the finding urgent is *penetration*: the **1,234 confirmed unresolved priority anomalies** include **24 flagship *Nature* articles** and more than a hundred papers in flagship *Nature* portfolio journals with strictly mainland corresponding authors. Several workbooks retain formula-free constant multipliers, integer-shifted columns with locked trailing decimals, and even undeleted synthetic formulas or drafting comments—uncorrected years after publication.

---

## 2. Seventeen-Year Trajectory: Visible Errors Vanished; Hidden Ones Did Not

![17-year temporal trends and disciplinary split](docs/figures_en/fig2_17yr_temporal_trends.png)

Longitudinal tracking across 17 years (2010–2026) in a unified, unbiased Chinese life-sciences and clinical-medicine cohort of **1,184 full-text articles** (**512** containing alignable primer/shRNA sequences, with zero cross-wave duplication) reveals a striking two-track divergence:

1. **Visible errors governed by enforceable rules fell sharply.** Usage of ICLAC Table-1 misidentified or cross-contaminated cell lines plunged from **`8.14%` (`21/258`)** in 2010–2019 to **`1.62%` (`15/926`)** in 2020–2026—a **5.0-fold decline** (Fisher's exact `p = 1.42×10⁻⁶`), reaching **`0.63%`** in 2026 alone. Where journals enforce STR authentication as a hard gate, the research community corrects rapidly.
2. **Unchecked, hidden errors showed zero improvement over 17 years.** Over the same window, primary sequence anomalies—primers or shRNAs mapping to the wrong gene or even the wrong species—remained flat: **`8.88%` (`15/169`)** in 2010–2019 versus **`9.33%` (`32/343`)** in 2020–2026 (17-year mean **`9.18%`, `47/512`**; trend `p = 0.79`). Crucially, **67%–79% of off-target sequences sit inside supplementary attachments** (`.docx`, `.xlsx`, `.pdf`) rather than the main text, leaving standard peer review virtually blind.
3. **A 4.7-fold gap separates clinical medicine from basic life sciences.** Within the same longitudinal sample, off-target primer/shRNA rates hit **`13.42%` (`40/298`)** in clinical medicine—**4.7 times** the **`2.88%` (`6/208`)** observed in basic life sciences (`p = 2.79×10⁻⁵`).
4. **"Partial-repair" corrections suggest post-publication triage is often superficial.** Retrieving the full text of all 60 journal notices linked to ledger papers showed that **`37`** published corrections amended only an affiliation number, an author spelling, or an unrelated panel—leaving co-occurring Source Data or sequence anomalies untouched.

---

## 3. Double-Blind International Controls: A Global Mechanistic Bifurcation

![Global double-blind comparison: exact copy-paste vs. mathematical synthesis](docs/figures_en/fig1_global_mechanistic_bifurcation.png)

To test a long-debated question—whether anomaly rates in top-tier journals are systematically higher in China than in Western institutions—this study employed a **SHA-256 blinded cross-regional control design** and re-scanned all **`1,228` international control workbooks** under a unified high-sensitivity detector covering legacy `.xls` files and partial-group shifts (all international controls remain strictly isolated from the mainland ledger). The data dismantle simplistic narratives:

- **In `1.0×` exact copy-paste duplication (assembly and spreadsheet hygiene errors), China, Europe, and North America are indistinguishable.** Across double-blind controls in *Nature Communications* (mainland `2/100` vs. West `3/100`, `p = 1.00`), seven flagship biomedical *Nature* portfolio titles (`1/40` vs. `1/40`, `p = 1.00`), and *Science Advances / PNAS* (`1/60` vs. `1/60`, `p = 1.00`), elite Western laboratories exhibit roughly **2%–3.5%** confirmed exact-block duplication (pooled Western *Nature*-family baseline: `8/240 = 3.33%`).
- **In non-trivial mathematical synthesis and clinical regression arithmetic closure, a sharp asymmetry emerges.** Among 240 purely Western *Nature*-family papers (`1,035` workbooks), formula-free constant scaling (`k ≠ 1`), decimal-locked integer shifts, exact symmetric midpoints, and residual synthetic formulas stood at **`0/240` (`0.00%`**, 95% CI upper bound `1.57%`). Only a single Western case emerged in *Science Advances*—a 7,882-row Raman spectrum scaled by a constant (`1/300 = 0.33%`). In the locked 10-year clinical regression XML control, mainland China posted **`15/700` (`2.14%`)** versus **`0/350` (`0.00%`, `p = 0.00385**`)** in Western controls. Even after matching for SPSS column-exposure differences in the broader open-regression control (`M22`) and stripping benign-trap artifacts, mainland rates remained significantly above six developed-economy peers (`5.92%` vs. `1.43%`, `OR = 4.34`, `p = 2.08×10⁻¹⁰`). By contrast, medical-AI classification metrics showed no significant regional gap (`1.00%` vs. `2.67%`, `p = 0.229`).
- **East Asian controls point beyond nationality to disciplinary ecology.** In East Asian chemistry and materials controls (`M40`) explicitly purged of mainland China and HK/MO/TW co-authorship, Japan (`0/20`) and South Korea (`0/20`) recorded zero hits, yet **Singapore (`2/20 = 10.0%`) produced two cases—both formula-free `k ≠ 1` synthetic scalings.** The finding undercuts crude geographic stereotyping: synthetic manipulation appears tightly coupled to competitive incentive structures and characterization norms in specific electrocatalysis, COF, and nanomaterials niches.

---

## 4. Institutional Tiers & Disciplinary Structure

![Institution tier and discipline clean-denominator baselines](docs/figures_en/fig3_institution_discipline_comparison.png)

Institutional comparisons are easily distorted by two statistical traps: pre-excluding previously flagged papers from the denominator (creating artificially low "zero rates") or leaving discovery-seed papers inside the denominator (inflating local rates). **Every benchmark below uses independently cross-verified, clean denominators and strict same-institution corresponding-author attribution:**

1. **Elite university core schools and national flagship hospitals maintain low baselines (`0.0%–1.7%`).** Independent baselines for elite university basic-science schools stand at **`0/58` (`0.00%`)**. National top-10 general flagship hospitals (deduplicated **`4/240 = 1.67%`**; supplementary zero-exclusion **`1/80 = 1.25%`**), four national top cancer centers (**`1/78 = 1.28%`**), and four national top specialty hospitals (**`1/58 = 1.72%`**) all cluster cleanly in the 1.3%–1.7% range—meaning **more than 98% of their open clinical Source Data papers passed inspection**.
2. **Selected provincial mega-hospitals show elevated baselines (`7%–10%`).** In contrast to national flagships, independent departmental baselines at several large provincial affiliated hospitals remain at **`7/96` (`7.29%`)** under strict same-institution corresponding-author rules (vs. core university schools `0/58`, `p = 0.0454`; deduplicated union with sister hospitals `10/102 = 9.80%`, `p = 0.0142`), with one leading provincial hospital at **`3/30` (`10.00%`)**. Where top universities tend to exhibit isolated single-lab outbreaks, several large provincial hospitals display broader cross-departmental elevation.
3. **Chemistry, materials, and engineering erase university prestige tiers (`6%–10%` convergence).** In chemistry and materials characterization data, institutional prestige confers no measurable moat: **C9 League STEM departments (deduplicated `10/158 = 6.33%`) and Project 211 STEM universities (`10/156 = 6.41%`) are statistically identical (`p = 1.00`)**. Provincial university chemistry/materials samples (deduplicated `3/29 = 10.34%`) and the flagship journal *Nature Chemistry* (omission-adjusted `3/39 = 7.69%`) sit in the same elevated band.

---

## 5. Anatomy of Contemporary Data Anomalies

![Eight Source Data anomaly mechanisms and verification funnel](docs/figures_en/fig4_mechanisms_and_verification_funnel.png)

Dissecting **1,037 unretracted top-tier Source Data Excel anomaly papers** (a single paper may exhibit multiple mechanisms) shows how scientific data irregularities have evolved far beyond visible image doctoring into structured spreadsheet manipulation:

| Mechanism | Share (Papers) | Signature Mathematical & File-Level Features |
|---|---:|---|
| **1. Exact block / cross-group / cross-gene cloning** | 86.0% (892) | High-precision floating-point values identical digit-for-digit across distinct treatments, organs, genes, or species, after excluding caption-disclosed shared controls |
| **2. Constant shift + locked high-precision decimals** | 22.2% (230) | Exact integer addition or subtraction across timepoints or groups (e.g., tumor volumes shifted by `+90` or `+300 mm³`, or 7 of 8 mice shifted by `+60`) while preserving 4–9 random trailing decimals |
| **3. Formula-free constant scaling (`B = k × A`) / 1D affine** | 10.9% (113) | Target cells contain zero Excel formulas, yet entire columns or spectra exhibit exact constant scaling (e.g., `1.138×`, `1.155×`, `5/6`) |
| **4. Sequential keyboard runs / stepped decimals** | 8.4% (87) | Patterns such as `.1234/.5678/.54321` or constant arithmetic progressions entered manually (`p < 10⁻¹⁰` by chance) |
| **5. Clinical patient-row / multi-metric cloning** | 7.0% (73) | Distinct clinical subjects sharing identical values across multiple continuous lab or imaging variables |
| **6. Hard-coded symmetric midpoints `[M − δ, M, M + δ]`** | 6.4% (66) | Triplicates labeled as independent measurements where one value equals the exact mean of the other two without a formula; checked for discrete-grid quantization to prevent false positives |
| **7. Residual live synthetic formulas / leaked comments** | 2.0% (21) | Underlying XML retains `=AH81+6`, `=3*MEAN-rep1-rep2`, or `=(B84+C84)/2`, or `xl/comments*.xml` retains notes marking values as synthetic placeholders |
| **8. Sort breaks / PRNG streams / conservation failures** | 1.5% (16) | Includes 151 values matching a fixed-seed pseudo-random stream (e.g., `NumPy RandomState(42)`) and `ImageJ` integrated-density conservation contradictions |

Outside spreadsheets, cross-modal checks also uncovered **cross-gene and cross-species off-target primers** (including identical forward/reverse sequences incapable of amplification, primers targeting neighboring or antagonistic genes, and universal negative controls mislabeled as target siRNAs), **high-resolution rotated/translated/scaled image reuse**, **clinical regression contradictions** (`exp(β) ≠ OR` or point estimates lying outside their 95% confidence intervals), and rare **PDF vector curves translated by `0.0014 pt`** to impersonate a distinct physiological trace.

---

## 6. Methodology & Falsification Controls

```mermaid
flowchart LR
    A["1. Lawful Open Collection<br/>EuropePMC / PMC XML / Publisher OA<br/>Cross-ID union-find deduplication<br/>Recursive .zip / .rar / .xls unpacking"] --> B["2. Six-Modal Deterministic Checks<br/>(1) OOXML underlying XML parsing<br/>(2) RefSeq + gDNA + chrMT alignment<br/>(3) High-res image registration & diff<br/>(4) Full-text XML arithmetic closure<br/>(5) Stat recomputation · (6) PDF vectors"]
    B --> C["3. 13 Benign-Explanation Traps<br/>Workbook vs. target-zone &lt;f&gt; tags<br/>Shared controls / isotope base / 5-fold CV<br/>Discrete field-area midpoint illusion<br/>Quarantine MetaboLights 401 backlog"]
    C --> D["4. Independent Cross-Verification<br/>99.6% ledger re-checked on raw files<br/>Live API bibliographic & author audit<br/>Source-code audit + control re-scan"]
    D --> E["5. Calibrated Disclosure<br/>1,234 priority · 195 qualified<br/>100 removed/reclassified (0.71% FP)<br/>Clean denominators & full patch log"]
```

Automated screening easily generates high false-positive noise and confirmation bias. Four methodological rules govern this repository:

1. **Primary underlying files first, never abstracts alone.** Spreadsheet inspection parses `xl/worksheets/sheet*.xml`, `xl/comments*.xml`, and `docProps/core.xml` directly, separating **workbook-level formula counts** from **target-region formula counts** and fixing legacy parsers that misread dragged shared formulas (`<f t="shared"/>`) as zero-formula values. Sequence verification checks RefSeq RNA, flanking genomic DNA (±10 kb), and mitochondrial genomes. Visual screening executes lossless native-resolution rendering, keypoint registration, and human review—necessary because raw automated visual screening yields >99% false positives prior to high-resolution confirmation.
2. **Defense before prosecution: 13 mandatory benign-explanation traps.** Every candidate anomaly must clear 13 falsification tests: benign normalization or TPM/FPKM formulas; caption-disclosed shared controls; shared baseline peaks in stable-isotope tracing; low-precision rounding collisions; cell-coordinate misreads; Z-values printed as Wald statistics or asymmetric profile-likelihood intervals; 5-fold cross-validation means; 1-nt typographical slips; serial sections or fluorescence-channel overlays; existing journal corrections; non-mainland corresponding authorship; repository curation queues; and the **13th trap identified during independent verification—discrete-grid midpoint illusions created by dividing integer cell counts by fixed microscopic field area.**
3. **Clean denominators and strict corresponding-author attribution.** Results never display positive counts without matched, unbiased denominators. Corresponding and senior authors are strictly separated from middle co-authors to avoid guilt by association, and ORCID/OpenAlex IDs resolve Chinese-name homonyms.
4. **Full publication of every falsification adjustment.** The repository preserves side-by-side comparisons between initial screening entries and final independent cross-verification rulings, openly listing all retracted false positives (11), quarantined non-mainland papers (28), downgrades (34), pre-existing corrections (27), and code fixes for independent replication.

---

## 7. Repository Structure & Core Data Navigation

```text
.
├── README.en.md                                     # Main English report & key figures
├── docs/
│   ├── figures_en/                                  # Four publication-grade English figures
│   ├── generate_readme_figures_en.py                # One-command reproduction script
│   └── fraud_taxonomy_and_detection_methodology_en.md # Anomaly taxonomy & detection methodology
├── reports/
│   ├── INDEPENDENT_VERIFICATION_FINAL_REPORT_EN.md  # Full independent cross-verification report (English)
│   ├── independent_redteam_audit/                   # Full independent verification data & rulings
│   │   ├── master_redteam_reconciled_1539.csv       # Item-by-item calibrated dispositions (N = 1,539)
│   │   └── redteam_actionable_patch_manifest.json   # Machine-readable log of 100 removed/reclassified items
│   ├── ranked_author_full_audits/                   # ORCID-disambiguated queue of 237 multi-hit authors
│   │   ├── author_ranking_batches_of_5.md           # Global descending 5-author batch queue (Markdown)
│   │   └── author_ranking_batches_of_5.csv          # Global descending 5-author batch queue (CSV)
│   ├── grand_synthesis/                             # Comprehensive synthesis & high-impact checks
│   ├── cluster_C1..C259/                            # 259 institutional and regional cohort reports
│   └── method_M1..M41/                              # 41 blinded control, trend & methodology reports
├── ledger/macro_analysis/                           # Global deduplicated ledger, 17-yr series & compliance table
├── case_studies/                                    # 128 bilingual full-career dossiers (Top-120 + 8 CAMS/PUMC)
│   ├── Wen_Liu_XMU/                                 # [Batch 1] Xiamen Univ. · 115 papers · Excel 1/13 · Primers 2/8
│   ├── Yuguo_Chen_SDU_Qilu/                         # [Batch 1] SDU Qilu Hosp. · 480 papers · Excel 5/13
│   ├── Peng_Jiang_Tsinghua/                         # [Batch 1] Tsinghua Univ. · 54 papers · Excel 6/12 · 0/21 Images
│   ├── Zusen_Fan_IBP_CAS/                           # [Batch 1] IBP, CAS · 125 papers · Excel 5/10 · 0/53 Images
│   ├── Xiaoping_Miao_WHU/                           # [Batch 1] Wuhan Univ. · 417 papers · Excel 7/11 · 0/95 Images
│   ├── Xiaochun_Bai_SMU/                            # [Batch 2] Southern Med. Univ. · 264 papers · Excel 13/22 · Primers 3/115
│   ├── Zhi_Zhang_USTC/                              # [Batch 2] USTC · 117 papers · Excel 4/11 · 0/46 Images
│   ├── Jianbo_Tian_WHU/                             # [Batch 2] Wuhan Univ. · 128 papers · Excel 6/10
│   ├── Haiming_Wei_USTC/                            # [Batch 2] USTC · 305 papers · 0/115 Images · Primers 0/30
│   ├── Ping_Gao_GAMS_SCUT/                          # [Batch 2] GAMS / SCUT · 91 papers · Excel 3/15
│   ├── Jie_Zhang_XMU/                               # [Batch 3] Xiamen Univ. · 58 papers · Excel 2/7 · 2 seq
│   ├── Sheng-Cai_Lin_XMU/                           # [Batch 3] Xiamen Univ. · 170 papers · Excel 5/14 · 96/96 offsets
│   ├── Bo_Zhong_WHU/                                # [Batch 3] Wuhan Univ. · 103 papers · Excel 5/7 corr · 0/47 Images
│   ├── Jun_Zhou_Nankai/                             # [Batch 3] Nankai / SDNU · 207 papers · 0/108 Images · 0/159 XMLs
│   ├── Jin-Peng_Sun_SDU/                            # [Batch 3] SDU / PKU · 244 papers · Excel 7/21 · 1/18 seq
│   ├── Weiguo_Zou_CEMCS_CAS/                        # [Batch 4] CEMCS, CAS · 121 papers · 1 retr. · 4-paper 2×2 qPCR
│   ├── Jihui_Hao_TMUCIH/                            # [Batch 4] TMUCIH · 290 papers · 3 retr. · 1/88 ultrasound
│   ├── Ling_Zheng_WHU/                              # [Batch 4] Wuhan Univ. · 114 papers · Excel 2/6 · 0/26 Images
│   ├── Quan_Yuan_SCU_WestChina/                     # [Batch 4] SCU West China · 291 papers · 3/30 seq · 0/94 unres. img
│   ├── Yong_Xu_NJMU/                                # [Batch 4] NJMU / LCU / CPU · 198 papers · 14/64 seq · EMM 2023 Ct
│   ├── Yufeng_Zhang_WHU_Stomatology/                # [Batch 5] WHU Stomatology · 341 papers · 5 seq · Excel 1/3
│   ├── Lili_Chen_Wuhan_Union_HUST/                  # [Batch 5] HUST Union / SYSU · 211 papers · Excel 3/4 · 3 seq
│   ├── Quentin_Liu_SYSUCC/                          # [Batch 5] SYSUCC / DMU · 246 papers · Excel 4/28 · 1r 1 EOC
│   ├── Dongxin_Lin_SYSUCC/                          # [Batch 5] SYSUCC / CHCAMS · 459 papers · Excel 3/9 · 2 seq
│   ├── Fanjiang_Kong_GZHU/                          # [Batch 5] GZHU · 221 papers · Excel 4/23 non-last · 0/110 img
│   ├── Ying_Zhu_WHU/                                # [Batch 6] WHU SPH · 109 papers · shared group · 11 indep. clean
│   ├── Yong_Tian_IBP_CAS/                           # [Batch 6] IBP, CAS · 69 papers · net-new 1st NC19 · 0/26 img
│   ├── Bin_Qi_Yunnan_Univ/                          # [Batch 6] Yunnan Univ. · 34 ORCID · PB26 walk · 0/18 img
│   ├── Jun_Cui_SYSU/                                # [Batch 6] SYSU · 230 papers · active JCI EOC · net-new PNAS22
│   ├── Wencheng_Zhang_SDU_Qilu/                     # [Batch 6] SDU Qilu · 96 papers · 4/5 last Excel · 2 last seq
│   ├── Huafeng_Zhang_USTC/                          # [Batch 7] USTC · 102 papers · 3/3 shared w/ Gao · 0/3 indep.
│   ├── Linyong_Zhu_ECUST/                           # [Batch 7] ECUST / SJTU · 168 papers · net-new NM23 48/48 + NC25
│   ├── Tianxin_Lin_SYSU_Memorial/                   # [Batch 7] SYSU Memorial · 296 papers · 5 seq · NC25 dual-modal
│   ├── Xiao_Yu_SDU/                                 # [Batch 7] SDU · 149 papers · 4/4 shared w/ Sun · 0 indep.
│   ├── Baosheng_Guo_Nanjing_Drum_Tower/             # [Batch 7] Drum Tower · 124 papers · 3/3 last Excel · 0 sr. img
│   ├── Biao_Yan_Fudan_Eye_ENT/                      # [Batch 8] Fudan Eye & ENT · 270 papers · tri-modal · NBE23
│   ├── Guozhi_Xiao_SUSTech/                         # [Batch 8] SUSTech · 256 papers · indep. NC22 · 2 seq · 0 sr. r
│   ├── Ji_Li_CSU_Xiangya/                           # [Batch 8] CSU Xiangya · 248 papers · 3/3 NC24–26 · NGF→ADM2
│   ├── Le_Kang_IOZ_CAS/                             # [Batch 8] IOZ, CAS · 457 papers · net-new Nat20 + eL22
│   ├── Sibao_Wang_CEMPS_CAS/                        # [Batch 8] CEMPS, CAS · 88 papers · 413 lip. · 7/7 non-seed clean
│   ├── Yong_Liu_WHU/                                # [Batch 9] WHU · 145 papers · 3/3 last Excel · 1 ctrl reuse
│   ├── Guangxun_Meng_SIII_CAS/                      # [Batch 9] SIII, CAS · 106 papers · tri-modal · NI25 + 2 img + seq
│   ├── H_Eric_Xu_SIMM_CAS/                          # [Batch 9] SIMM, CAS · 387 papers · 5 net-new Excel · 0/74 img
│   ├── Huisheng_Liu_Guangzhou_Lab/                  # [Batch 9] Guangzhou Lab · 64 papers · NC24 3-fig · 5-pair seq
│   ├── Jian_Zheng_SYSUCC/                           # [Batch 9] SYSUCC · 88 papers · 3/3 sh. Lin · 0/4 indep.
│   ├── Peng_Cao_USTC/                               # [Batch 10] USTC · 21 papers · 2/2 sh. Zhang · 0 indep.
│   ├── Xia_Zhu_USTC/                                # [Batch 10] USTC · 18 papers · 3/3 sh. Zhang (3/3 corr)
│   ├── Xiaodong_Zhang_Tianjin_Univ/                 # [Batch 10] Tianjin Univ. · 284 papers · 3/6 Excel · 0/25 img
│   ├── Xiaofeng_Fang_Tsinghua/                      # [Batch 10] Tsinghua · 72 papers · net-new Nat19 FRAP triplets
│   ├── Xiaoying_Bian_SDU/                           # [Batch 10] SDU · 142 papers · net-new NCB26 · 3/3 last
│   ├── Xu_Chen_SYSU_Memorial/                       # [Batch 11] SYSU Memorial · 73 core · sh. Lin · new 30/30
│   ├── Xuliang_Deng_PKU_Stomatology/                # [Batch 11] PKU Stomatology · 331 papers · new BMP2→COL1A1
│   ├── Yongjin_J_Zhou_DICP_CAS/                     # [Batch 11] DICP, CAS · 155 papers · NM22 9/9 + 109/110
│   ├── Zhiqiang_Liu_Shandong_Cancer_Hosp/           # [Batch 11] Shandong Cancer · 75 papers · 479 purged
│   ├── Baohua_Liu_Shenzhen_Univ/                    # [Batch 11] Shenzhen Univ. · 139 papers · 2 new NC26 + P21 F==R
│   ├── Changtao_Jiang_PKU_HSC/                      # [Batch 12] PKU HSC · 196 papers · new ACSL4→GPX4 + NC20
│   ├── Chaojun_Li_NJMU/                             # [Batch 12] NJMU · 177 papers · new NC23 + CB22
│   ├── Chengqi_Yi_Peking_Univ/                      # [Batch 12] Peking Univ. · 143 papers · 3/32 L1 + new L2 NC21
│   ├── Jinsong_Liu_GIBH_CAS/                        # [Batch 12] GIBH, CAS · 80 papers · CB25 + CB24 formulas
│   ├── Lei_Zheng_SMU_Nanfang/                       # [Batch 12] SMU Nanfang · 422 papers · 3 last retr. · 0/86 img
│   ├── Lige_Leng_Xiamen_Univ/                       # [Batch 13] Xiamen Univ. · 26 papers · sh. J. Zhang · +1 seq
│   ├── Pengfei_Tu_PKU_Pharm/                        # [Batch 13] PKU Pharm · 859 papers · 2 last retr. · 0/33 new wk
│   ├── Shengxi_Wu_AFMU/                             # [Batch 13] AFMU · 257 papers · 2 last/corr img pairs + 2 seq
│   ├── Wenyi_Wei_BIDMC_Harvard/                     # [Batch 13] BIDMC/Harvard · 288 papers · US-CN split · 2 new Excel
│   ├── Xiang_Hong_Ou_GDPH/                          # [Batch 13] GDPH · 110 papers · mid 40/40 · 3 seeds rec.
│   ├── Yan_Lu_SJTU_Sixth_Hosp/                      # [Batch 14] SJTU Sixth · 87 papers · new Nfkb1→Rela · 0/63 img
│   ├── Yuxia_Zhang_GWCMC/                           # [Batch 14] GWCMC · 62 papers · NC24 Sanger dup. + qPCR midpoints
│   ├── Chen_Song_Zhang_Xiamen_Univ/                 # [Batch 14] Xiamen Univ. · 61 papers · 4/4 sh. Lin · indep. 0/1
│   ├── Cheng_Luo_SIMM_CAS/                          # [Batch 14] SIMM, CAS · 360 papers · NC23 17+30 · 0/102 img
│   ├── Hui_Xie_CSU_Xiangya/                         # [Batch 14] CSU Xiangya · 182 papers · 1 last retr. · 3 new seq
│   ├── Kun_Huang_HUST/                              # [Batch 15] HUST · 146 papers · 87 sh. L. Zheng · new mid NC25
│   ├── Qing_Jiang_Nanjing_Drum_Tower/               # [Batch 15] Drum Tower · 407 papers · 1 indep. retr. · 3 new seq
│   ├── Tao_Xu_Guangzhou_Lab/                        # [Batch 15] Guangzhou Lab · 233 papers · 13/13 indep. Excel clean
│   ├── Yun_Zhang_Qilu_SDU/                          # [Batch 15] SDU Qilu · 575 papers · 6 retr. · tri-modal + IHC
│   ├── Wei_Li_GWCMC_IOZ/                            # [Batch 15] GWCMC · 119 papers · 李伟 firewall · 5/11 Excel
│   ├── Jinfang_Zhang_WHU/                           # [Batch 16] WHU · 65 papers · 1 postdoc retr. · PI era 0 retr.
│   ├── Xiangliang_Yang_HUST/                        # [Batch 16] HUST · 500 papers · tri-modal + DOX plate
│   ├── Baoxue_Ge_Tongji_Univ/                       # [Batch 16] Tongji Univ. · 94 papers · 3/11 Excel (pI=17.18)
│   ├── Chengjiang_Gao_SDU/                          # [Batch 16] SDU · 173 papers · 3 retr. · 4/15 Excel
│   ├── Lingqiang_Zhang_SKL_Proteomics/              # [Batch 16] SKL Proteomics · 204 papers · 1,054 purged · 259 wk
│   ├── Xiangdong_Fu_IGDB_CAS/                       # [Batch 17] IGDB, CAS · 123 papers · 226 Westlake purged · 2 rec.
│   ├── Yihai_Cao_Karolinska_Institutet/             # [Batch 17] Karolinska · 277 papers · 0 EU vs 100% CN · +NC23
│   ├── Rong_Rong_He_Jinan_Univ/                     # [Batch 17] Jinan Univ. · 247 papers · tri-modal + H&E plate
│   ├── Shuai_Chen_NJU_MARC/                         # [Batch 17] NJU MARC · 66 papers · SQRT13 typo · 2 seeds rec.
│   ├── Wei_Xiong_USTC/                              # [Batch 17] USTC · 59 papers · 1 mid retr. · 157 wk NCB26+NM22
│   ├── Yi_Yang_ECUST/                               # [Batch 18] ECUST · 183 papers · NM26 + new NC21 parity leaks
│   ├── Yulin_Li_CMU_Anzhen/                         # [Batch 18] CMU Anzhen · 105 papers · NC25 shift · NC21 rec.
│   ├── Zhao_Shan_Yunnan_Univ/                       # [Batch 18] Yunnan Univ. · 16 peer-rev. · eLife26 EXONERATED!
│   ├── Bin_Li_Soochow_Univ/                         # [Batch 18] Soochow Univ. · 236 papers · 3-way firewall · 2 Spp1
│   ├── Gang_Chen_WHU_Stomatology/                   # [Batch 18] WHU Stomat. · 122 papers · 2012 retr. = sole ICLAC
│   ├── Xianjun_Chen_ECUST/                          # [Batch 19] ECUST · 60 papers · 58/60 sh. R86/R32 · 0 new
│   ├── Zi_Jiang_Chen_Shandong_Univ/                 # [Batch 19] SDU Reprod. · 670 papers · 247 XML/130 img clean
│   ├── Aifu_Lin_Zhejiang_Univ/                      # [Batch 19] ZJU · 103 papers · TFR1==DMT1 32/32 · M2 all mid
│   ├── Bin_Li_SJTU_SII/                             # [Batch 19] SJTU SII · 214 papers · 2-way wall + PMC7004550
│   ├── Bin_Zhang_Tianjin_Univ/                      # [Batch 19] TJU · 209 papers · 36,010V + iR shift · 635 FPs
│   ├── Bo_Tang_Shandong_Normal_Univ/                # [Batch 20] SDNU · 856 papers · 121 img clean vs 16/121 ICLAC
│   ├── Cheng_Xiao_Xuzhou_Med_Univ/                  # [Batch 20] XZMU · 72 papers · tri-modal + 3 plates · 0 US
│   ├── Cheng_Chao_Ruan_Fudan_Univ/                  # [Batch 20] Fudan · 65 papers · 3/65 sh. R66 · new NC26 clean
│   ├── Cliff_Y_Yang_SYSU/                           # [Batch 20] SYSU · 12 papers · 0 US vs 3/3 SYSU NC 84/84
│   ├── Feifan_Guo_Fudan_Univ/                       # [Batch 20] Fudan · 90 papers · 16/16 corr oligo & 34/34 img
│   ├── Feng_Rao_SUSTech/                            # [Batch 21] SUSTech · 41 papers · 2 seeds · 21/21 img clean
│   ├── Guangshuo_Ou_Tsinghua_CLS/                   # [Batch 21] Tsinghua · 124 papers · 6/6 new wk, 48 XML clean
│   ├── Guilian_Zhang_XJTU_2nd_Hosp/                 # [Batch 21] XJTU 2nd · 62 papers · new MS==PD L2
│   ├── Guoliang_Cui_USTC_DKFZ/                      # [Batch 21] USTC/DKFZ · 32 papers · 0 US/DE vs CN-DE split
│   ├── Guoliang_Qing_WHU/                           # [Batch 21] WHU · 55 papers · 2 seeds · 22 XML/17 img clean
│   ├── Hao_Wang_NCNST_CAS/                          # [Batch 22] NCNST CAS · 254 rec. · new NC22 3,601/3,601 HPLC
│   ├── Hongjie_Yao_GMU_1st_Hosp/                    # [Batch 22] GMU 1st · 48 papers · 25/25 img & 22 sr. XML clean
│   ├── Jiang_Wei_Wu_NWAFU/                          # [Batch 22] NWAFU · 46 rec. · tri-modal (5/9+MuRF-1+4C/5C)
│   ├── Jianqing_Wu_Jiangsu_Prov_Hosp/               # [Batch 22] JSPH · 97 papers · CDD19 2C≡6C + NC25 S-Fig8D
│   ├── Jianxiang_Zhang_AMU/                         # [Batch 22] AMU · 141 rec. · 5-sheet walk + '9283' tail
│   ├── Jing_Yuan_XMU/                               # [Batch 23] XMU · 34 rec. · legacy .xls eL22 dual-modal
│   ├── Jingdun_Xie_SYSUCC/                          # [Batch 23] SYSUCC · 76 rec. · JCI24 94/95 sheets clean
│   ├── Kai_Li_SMU_3rd_Hosp/                         # [Batch 23] SMU 3rd · 36 pap. · 2 new seq + PII note
│   ├── Kang_Ning_HUST/                              # [Batch 23] HUST · 172 wks · 32/32 new wk/97 XML clean
│   ├── Keqiang_Ye_SIAT_CAS_Emory/                   # [Batch 23] SIAT/Emory · 263 pap. · +JCI25 & 78 img clean
│   ├── Lei_Li_XJTU_1st_Hosp/                        # [Batch 24] XJTU 1st · 126 pap. · last retr. + 2 new seq
│   ├── Li_Bai_USTC/                                 # [Batch 24] USTC/UChicago · 56 pap. · new NC26/24 img clean
│   ├── Min_Liu_SDNU_Nankai/                         # [Batch 24] SDNU/Nankai · 145 pap. · new EMBO25 340+CDD24
│   ├── Qian_Li_SJTU_Med/                            # [Batch 24] SJTU Med. · 42 pap. · new eL21 71-frame Ca2+
│   ├── Qinghua_Zhou_Jinan_Univ/                     # [Batch 24] Jinan Univ. · 64 rec. · 4/4 last + 4 live <f>
│   ├── Qingjun_Zhou_SDFMU_EyeInst/                  # [Batch 25] SDFMU Eye · 193 pap. · NC25 midpoints + 2 new seq
│   ├── Qionghai_Dai_Tsinghua/                       # [Batch 25] Tsinghua · 260 pap. · affil. fix + new NC26 21/21
│   ├── Shuanghu_Yuan_USTC_1st_Hosp/                 # [Batch 25] USTC 1st · 169 pap. · 7/7 wk clean · 3 new math
│   ├── Shujuan_Liu_Xijing_Hosp_AFMU/                # [Batch 25] Xijing AFMU · 47 pap. · new CTM24 + 2 CDD seeds
│   ├── Tao_Wang_WHUT/                               # [Batch 25] WHUT · 201 pap. · NC23 93/93 + NC24 1.40x
│   ├── Wei_Jiang_WHU/                               # [Batch 26] WHU · 73 pap. · 11/11 new wk, 396 oligos clean
│   ├── Wei_Kong_PKU_HSC/                            # [Batch 26] PKU HSC · 168 pap. · 11/11 sr. img, 50 XML clean
│   ├── Wei_Xing_Soochow_Univ_3rd_Hosp/              # [Batch 26] Soochow 3rd · 148 pap. · 2/2 wk/45 img · 4 new math
│   ├── Wei_Cai_Yang_IGDB_CAS/                       # [Batch 26] IGDB CAS · 125 pap. · 31/31 non-seed wk clean
│   ├── Weidong_Han_PLA_301_Hospital/                # [Batch 26] PLA 301 · 281 pap. · 6/6 new wk, 108 img clean
│   ├── Bo_Huang_IBMS_CAMS/                          # [CAMS 01] IBMS · 259 papers · multi-modal dossier
│   ├── Zhuo-Wei_Hu_IMM_CAMS/                        # [CAMS 02] IMM · 165 papers · Source Data & retraction audit
│   ├── Yanni_Ma_IBMS_CAMS/                          # [CAMS 03] IBMS · 70 papers · stratified roles & clean controls
│   ├── Fang_Hua_IMM_CAMS/                           # [CAMS 04] IMM · 69 papers · split career & partial-patch correction
│   ├── Sen_Zhang_IMM_CAMS/                          # [CAMS 05] IMM · 93 papers · MOESM4 triple-defect workbook
│   ├── Pingping_Li_IMM_CAMS/                        # [CAMS 06] IMM · 68 papers · sole-last vs. middle-author split
│   ├── CAMS_IMM_IBMS_Source_Data_Cluster/           # [CAMS 07] Yao Ma / Ye Zhang / Yiqun Geng Source Data cluster
│   └── Yan_Wang_CHCAMS_CAMS_Control/                # [CAMS 08] SKLMO Cancer Hospital · 116 papers · 0/11 Excel · 0/29 Images
├── src/ · cohorts/ · benchmarks/ · configs/         # Analysis pipelines, cohort definitions & configs
└── .gitignore                                       # Excludes copyrighted PDFs, raw media, caches & private files
```

> **138-Folder Bilingual Case Studies Library (`case_studies/` / `具体案例/`)**: To avoid viewing any single paper outside its career context, this repository archives two series totaling **138 full-career dossiers**:
> - **National Top-Ranked Authors — Batches 1–26 (Top-130 Complete, 5 per batch)**: Selected strictly in descending order from the ORCID-disambiguated global queue of **`237` multi-hit investigators** (`≥ 2` confirmed priority L1 papers). Across Batches 25–26 (`2` middle-author retractions, `1` middle-author EoC, `36` routine corrected papers, `544` audited legal OA image papers), highlights include **Qionghai Dai** (primary affiliation verified as **Tsinghua University**; net-new *Nat Commun* 2026 `21/21` clone; `89/89` XMLs & `84/84` images clean), **Qingjun Zhou** (SDFMU Eye Inst.; *NC25* `12/12` hardcoded midpoints flipping `4/12` *t*-tests + `2` net-new primer-defect papers), **Shuanghu Yuan** & **Wei Xing** (`3` net-new L1 `2023–2025` closed-form regression/ROC table-math papers each, with clean Excel/image baselines), **Shujuan Liu** (Xijing Hosp.; net-new *CTM* 2024 `7/7` period-9 clone + both *CDD* primer seeds), **Tao Wang** (WHUT; *NC23* `93/93` & *NC24* `61/61` `1.40×`), **Weidong Han** (PLA 301; `143` ZJU homonyms purged; `6/6` net-new Excel & `108/108` images clean), **Wei Kong** (PKU HSC; `11/11` senior images & `50/50` XMLs clean), **Wei Jiang** (`11/11` net-new Excel & `396/396` oligos clean), and **Wei-Cai Yang** (`31/31` non-seed workbooks & `33/33` plant-safe XMLs clean).
>
> ![Overview of Ranked Investigators across Batches 25 and 26 (Top-130 Complete)](case_studies/figures/batches25_26_overview_en.png)
>
> - **CAMS/PUMC Cross-Institute Series (8 dossiers)**: Spanning the Institute of Basic Medical Sciences (IBMS), the Institute of Materia Medica (IMM), and the Cancer Hospital (CHCAMS/SKLMO), covering **Bo Huang, Zhuo-Wei Hu, Yanni Ma, Fang Hua, Sen Zhang, Pingping Li**, the **IMM/IBMS Three-Lab Source-Data Cluster (Yao Ma / Ye Zhang / Yiqun Geng)**, and a full-career **same-institution clean-control contrast — Yan Wang (SKLMO, Cancer Hospital: `0/11` OA Excel, `0/29` OA Images, `0` retractions)** — empirically validating the pipeline's zero-false-positive discipline inside the same parent institution.

### Key Entry Points (English Documentation & Datasets)

| Resource | Link | Scope |
|---|---|---|
| **138-Folder Full-Career Case Studies Library** | [`case_studies/README.md`](case_studies/README.md) · [`具体案例/README.md`](具体案例/README.md) | National Top-130 Complete (Batches 1–26) + 8 CAMS/PUMC dossiers incl. Yan Wang clean control (`0/11` Excel, `0/29` Images) |
| **Global 5-Author Batch Ranking Queue (`237` PIs)** | [`Markdown`](reports/ranked_author_full_audits/author_ranking_batches_of_5.md) · [`CSV`](reports/ranked_author_full_audits/author_ranking_batches_of_5.csv) | ORCID-disambiguated descending queue across 46+ batches of 5 investigators |
| **Independent Cross-Verification Report** | [`reports/INDEPENDENT_VERIFICATION_FINAL_REPORT_EN.md`](reports/INDEPENDENT_VERIFICATION_FINAL_REPORT_EN.md) | Full calibrated disposition of 1,539 candidate anomalies & survival of core findings |
| **Fraud Taxonomy & Detection Methodology** | [`docs/fraud_taxonomy_and_detection_methodology_en.md`](docs/fraud_taxonomy_and_detection_methodology_en.md) | Six-modal forensic framework, Source Data XML checks & 13 benign-trap controls |
| **NSFC Life Sciences Triage Strategy** | [`docs/02_target1_nsfc_lifesci_jieqing_strategy_en.md`](docs/02_target1_nsfc_lifesci_jieqing_strategy_en.md) | Sampling design & stratification strategy for the longitudinal elite-researcher cohort |
| **Macro Integrity Trends Report** | [`ledger/macro_analysis/macro_integrity_trends_report_en.md`](ledger/macro_analysis/macro_integrity_trends_report_en.md) | 17-year trends (2010–2026), ICLAC decline & persistent primer off-target rates |
| **Elite-Researcher Cohort Triage Report** | [`cohorts/jieqing_triage/jieqing_triage_report_en.md`](cohorts/jieqing_triage/jieqing_triage_report_en.md) | Cohort-level screening summary & cross-modal triage outcomes |
| **GEO / SRA Accession Audit Report** | [`cohorts/geo_sra_hunt/geo_sra_hunt_report_en.md`](cohorts/geo_sra_hunt/geo_sra_hunt_report_en.md) | Public omics repository availability checks & curation-backlog separation |
| **Phase 3 Validation & Reproduction Progress** | [`benchmarks/phase3_validation/phase3_repro_progress_en.md`](benchmarks/phase3_validation/phase3_repro_progress_en.md) | Benchmark reproduction log & cross-verification milestones |
| **Item-by-Item Calibrated Ledger (`N = 1,539`, CSV)** | [`reports/independent_redteam_audit/master_redteam_reconciled_1539.csv`](reports/independent_redteam_audit/master_redteam_reconciled_1539.csv) | Machine-readable final verification status for every candidate paper |
| **17-Year Longitudinal Dataset (CSV)** | [`ledger/macro_analysis/jieqing_17yr_primer_iclac_timeseries_v2.csv`](ledger/macro_analysis/jieqing_17yr_primer_iclac_timeseries_v2.csv) | Underlying annual series for the 1,184-article longitudinal analysis |
| **Open-Science Compliance Quarantine (CSV)** | [`ledger/macro_analysis/pure_omics_open_science_compliance.csv`](ledger/macro_analysis/pure_omics_open_science_compliance.csv) | 198 pure omics accession records isolated from data-manipulation counts |

---

## 8. Disclaimers & Compliance

1. **Restrained attribution.** Absent laboratory notebooks, raw instrument files, and formal author responses, every quantitative, imaging, and sequence finding in this repository strictly represents an **independently reproducible data anomaly and investigative-priority classification**—not a final administrative, ethical, or legal finding against any individual or institution.
2. **Copyright & lawful access.** All analyzed materials derive from lawful open-access channels (PMC, EuropePMC, publisher open Source Data deposits, and official public APIs). This repository contains zero copyrighted article PDFs.
3. **Privacy.** Documentation, scripts, and commit history have been scrubbed of all personal identifying information and private computing-environment details belonging to the project maintainers.
