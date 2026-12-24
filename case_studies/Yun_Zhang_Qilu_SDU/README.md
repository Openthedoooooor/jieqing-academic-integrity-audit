**[简体中文](../../具体案例/张运_山东大学齐鲁医院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Yun Zhang (Qilu Hospital of Shandong University): Full-Career Tri-Modal Integrity Audit Dossier

**Rank 74 | ORCID:** `0000-0003-4432-6144` | **OpenAlex:** `A5100356854` (heavily polluted with `787` cross-institution homonyms; **never used unfiltered**) | **Verified Primary Affiliation:** Department of Cardiology & Key Laboratory of Cardiovascular Remodeling and Function Research (and State Key Laboratory for Innovation and Transformation of Luobing Theory), **Qilu Hospital of Shandong University**, Jinan, China | **Disambiguated Primary Corpus:** `575` papers (`21` official notice records segregated; `2,260` homonyms purged; **`52`** shared with [Yuguo Chen (R6)](../Yuguo_Chen_SDU_Qilu/README.md), **`523`** independent) | **Last Updated:** 2026-12-24

> **At a Glance:** Yun Zhang represents a rare **tri-modal convergence** across legally accessible open-access forensics. First, an important affiliation correction: the CAMS/PUMC label appearing in legacy summary tables came from the joint laboratory name *"Key Laboratory of Cardiovascular Remodeling and Function Research of MOE, NHC, CAMS and SDU"*; Yun Zhang's verified primary affiliation is **Qilu Hospital of Shandong University**. After purging `2,260` homonyms via strict ORCID and cardiology-department anchoring, the disambiguated primary corpus (`n = 575` articles, plus `21` segregated notice records) shows **`6` retractions/withdrawals** (**all `6` independent of R6 Yuguo Chen**, including `2` last-author retractions and a **July 13, 2026 *PLoS One* retraction**, `10.1371/journal.pone.0353531`), **`0` Expressions of Concern (EOCs)**, and **`32` corrected original papers** (`30` independent / `2` shared with Yuguo Chen). Across three independent forensic modalities, hard anomalies are confirmed: (1) **Source Data Excel OOXML:** among `6` legally downloadable Nature-family `.xlsx` papers (`9` workbooks), **`1` net-new uncorrected duplication** is confirmed in *Nature Communications* 2023 (`10.1038/s41467-023-41567-1`, middle author `15/16`, sole corresponding author **[Wencheng Zhang (R30)](../Wencheng_Zhang_SDU_Qilu/README.md)**), where `Fig 7B` and `Fig 7G` share **`48/48` bit-identical 6-decimal floats** reassigning `captopril` arms to `Ang II` arms alongside `supFig5`/`supFig6` cross-sheet clones; `1` paper carries a **November 2026 official correction** (`10.1038/s41467-019-10348-0` → `10.1038/s41467-026-79109-0`); and `4/6` triggered no alerts in this exact-block pass (with transparent reconciliation below for the `2` shared-with-Yuguo-Chen baseline seeds); (2) **Primer / BLAST & Clinical Math (`168` legal OA XMLs):** re-verified seed `PMC10409771` (*STTT* 2023, `14/15`, independent of Yuguo Chen; network cross-link [Xiao Yu (R34)](../Xiao_Yu_SDU/README.md): declared `mouse vcam1` amplifies `Col1a1`, `163 bp`); **net-new `PMC4814049`** (*PLoS One* 2016, `16/18`: reciprocal `GAPDH ↔ Galectin-9` row swap); **net-new `PMC5843928`** (*JRAAS* 2016, `7/8`: `OR = 4.93 [95% CI: 5.93–64.28]`, point estimate strictly below its lower CI bound); expanded shared-with-R6 **`PMC5085110`** (*Oncotarget* 2016, Yun Zhang last author **`25/25`**: `9` severe log-scale CI asymmetries up to `12.90×`); **net-new minor typo `PMC12846773`** (*Theranostics* 2026, last author `17/17`: `1.121 → 1.212` digit transposition); and **`0/168` `ICLAC v14` misidentified cell lines (`100.0%` clean)**; and (3) **Legal OA Image Forensics (`135` S3 figure packages, `4,573` sub-panels, `28/28` plates visually inspected):** **`134/135` (`99.3%`)** show no new duplication, alongside **`1` net-new unretracted `second_last`-author hard image duplication**—`PMC2274987` (*J Clin Biochem Nutr* 2007, `10.3164/jcbn.2007008`, `Fig. 2G Grp78` ≡ `Fig. 2J Caspase12`, `1,042` RANSAC inliers, `r = 0.9894`; notably, its nearly identically titled 2008 *J Endocrinol* sibling paper was retracted in 2010 while this 2007 paper remains unretracted), plus `1` segregated low-severity undisclosed shared control (`PMC4177720`).

![Yun Zhang Full-Career Tri-Modal Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Affiliation Clarification, Disambiguation & Official Notice Census

### A. Institutional Clarification & Homonym Purge Funnel

"Yun Zhang" / "Y. Zhang" carries extreme homonym density across biomedical indexing databases. This dossier resolves two major upstream data-hygiene hazards:

1. **Affiliation noise correction:** Earlier summary tables attached a CAMS/PUMC label because the joint laboratory at Qilu Hospital is formally titled *"Key Laboratory of Cardiovascular Remodeling and Function Research of MOE, NHC, CAMS and SDU"*. Yun Zhang's verified primary institution is **Qilu Hospital of Shandong University** (Jinan, China).
2. **Polluted OpenAlex profile:** `OpenAlex A5100356854` aggregates **`787` noisy works** across unrelated institutions (Qingdao University, Jiangsu University, Tongji University, Oslo University Hospital, MD Anderson, Fox Chase, UBC, etc.) and was therefore **not** used unfiltered. Instead, disambiguation rebuilt the corpus from PubMed `efetch` XML anchored on **ORCID `0000-0003-4432-6144`** and cardiology / cardiovascular-remodeling affiliations.

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw unique candidate PMIDs parsed | `2,856` | Targeted PubMed full-name + initial queries merged with Europe PMC |
| **Purged homonyms / non-matching records** | **`2,260`** | Non-matching forename `Y. Zhang` (`1,884`), other Shandong institutes (`168`), other institutions (`113`), SDU non-cardiology (`39`), Qilu non-cardiology possible homonyms (`16`), CAMS/PUMC (`11`), other Shandong hospitals (`11`), Peking Univ (`9`), no Yun Zhang author (`8`), **excluded Qilu internal esophageal-cancer retraction (`1`, `10.26355/eurrev_201807_15508`)** |
| Segregated official notice records | `21` | Separated by PubMed publication type; excluded from primary denominator |
| **True primary career corpus (deduplicated)** | **`575`** | **`52`** shared with [Yuguo Chen (R6)](../Yuguo_Chen_SDU_Qilu/README.md) / **`523`** independent; `3/3` baseline reference papers retained |
| — Authorship roles (`n = 575`) | — | `middle`: `377` · `last`: `181` · `co_corresponding`: `8` · `first`: `8` · `corresponding_last`: `1` |

### B. Official Notices (`450/521` DOIs Resolved; **All `6` Retractions Independent of R6 Yuguo Chen**)

| Notice Type | Total | Shared w/ R6 Yuguo Chen | Independent of Yuguo Chen |
|---|---:|---:|---:|
| **Retractions / Withdrawals** | **`6`** | `0` | **`6`** |
| **Expressions of Concern (EOC)** | **`0`** | `0` | `0` |
| **Corrections / Corrigenda / Errata** | **`32`** | `2` | `30` |

**Verified Retractions & Withdrawals (all 6 independent of R6 Yuguo Chen):**

| Year | Journal | Primary DOI (PMID) | Yun Zhang Role | Notice Date / Retraction DOI |
|---:|---|---|---|---|
| 2008 | *J Endocrinol* | `10.1677/joe-07-0230` (`18310452`) | `middle` (`7/8`) | 2010-10 · `10.1677/joe-07-0230r` (nearly identical title to unretracted `PMC2274987`) |
| 2010 | *Biomed Pharmacother* | `10.1016/j.biopha.2010.10.012` (`21111566`) | **`last` (`6/6`)** | 2010-11-05 · Withdrawn |
| 2011 | *J Mol Med (Berl)* | `10.1007/s00109-011-0723-9` (`21327539`) | **`last` (`11/11`)** | 2013-05 · `10.1007/s00109-013-1018-0` |
| 2012 | *Circ Res* | `10.1161/circresaha.112.272567` (`23048071`) | `middle` (`12/14`) | 2013-04-12 · `10.1161/res.0b013e318292b85b` |
| 2013 | *PLoS One* | `10.1371/journal.pone.0073035` (`24019890`) | `middle` (`9/10`) | **2026-07-13** · `10.1371/journal.pone.0353531` |
| 2016 | *BBRC* | `10.1016/j.bbrc.2016.08.167` (`27620491`) | `middle` (`9/11`) | Withdrawn (`10.1016/j.bbrc.2016.08.167`) |

*(Note: Qilu radiation-oncology esophageal-cancer paper `10.26355/eurrev_201807_15508` was verified as an internal same-name homonym and excluded.)*

---

## 2. Modality I: Nature-Family Source Data Excel OOXML Forensics (`1` Net-New Uncorrected Hit; `2` Seeds Reconciled)

Scanning **`46` Nature-family DOIs** (`29` HTTP 200) yielded **`6` papers** with legally downloadable `.xlsx`/`.zip` Source Data archives (**`9` workbooks** inspected directly at the raw OOXML XML layer): **`1` net-new uncorrected hard duplication**, **`1` already-corrected secondary record**, and **`4/6` clean under this pass's automated exact-block scanner**.

### A. Net-New Uncorrected Discovery — `10.1038/s41467-023-41567-1` (*Nature Communications*, 2023)

- **Fair Attribution:** *Endothelial Sp1/Sp3 are essential to the effect of captopril on blood pressure in male mice* (PMID `37735515`). Yun Zhang is a **middle co-author (`15/16`)**, independent of R6 Yuguo Chen; the sole corresponding author is **[Wencheng Zhang (R30)](../Wencheng_Zhang_SDU_Qilu/README.md)** (Qilu Hospital of Shandong University).
- **Live Status:** **`0` corrections or retractions** on PubMed, Crossref, or Nature HTML.
- **Confirmed OOXML Evidence (`41467_2023_41567_MOESM3_ESM.xlsx`; `<f> = 0`, `0` comments):**
  - **`Fig 7B` vs `Fig 7G` — `48/48` bit-identical 6-decimal floats:** Distinct treatment blocks `L5:S10` (`vehicle` / `captopril` / `captopril+B1 blocker` / `captopril+B2 blocker`) and `BJ5:BQ10` (`vehicle` / `Ang II` / `vehicle+captopril` / `Ang II+captopril`) match cell-for-cell:
    - `captopril` (Fig 7B) ≡ `Ang II` (Fig 7G): `0.754364, 0.743979, 0.884745, 1.175548, 1.52979, 1.639588`
    - `captopril+B1` (Fig 7B) ≡ `vehicle+captopril` (Fig 7G): `0.802923, 0.743979, 0.797377, 1.200249, 1.32256, 1.35035`
    - `captopril+B2` (Fig 7B) ≡ `Ang II+captopril` (Fig 7G): `0.928731, 0.897095, 0.948246, 0.99539, 0.974905, 1.030492`
  - **Additional cloned blocks:** cross-sheet `supFig5!M33:Q39` (`Ang II+CTR`) ≡ `supFig6!U4:Z10` (`lisinopril`/`ARB`); within-sheet `Fig 6` (`T5:W11` vs `Z5:AB11`), `supFig5` (`L33:L39` vs `O33:O39`), `supFig6` (`W4:W10` vs `AI4:AI10`); and cross-sheet `Fig 4!CG4:CG10` vs `Fig 5!R5:R11`.

### B. Full `.xlsx` Ledger (`n = 6`) & Transparent Reconciliation of 2 Shared-w/-Yuguo-Chen Seeds

| DOI (Year) | Yun Zhang Role | Shared w/ R6 | WBs | Exact-Block Pass Verdict | Master Ledger / Reconciliation Note |
|---|---|---|---:|---|---|
| `10.1038/s41467-023-41567-1` (2023) | `middle` (`15/16`, sole corr [Wencheng Zhang R30](../Wencheng_Zhang_SDU_Qilu/README.md)) | No | 1 | **Confirmed hard duplication (NEW, uncorrected)** | `48/48` exact 6-dp floats between `Fig 7B` & `Fig 7G` + additional cross-/within-sheet clones |
| `10.1038/s41467-019-10348-0` (2019) | `middle` (`13/16`) | No | 2 | **Secondary (officially corrected)** | Author Correction `10.1038/s41467-026-79109-0` (**2026-11-04**) documents copy-paste in Fig. 3g & Sup. Fig. 2d Source Data; serial time-axis values (`0.3125 = 07:30`) are benign |
| `10.1038/s41467-024-49315-9` (2024) | `co_corresponding` (`10/12`, 3 corr) | **Yes** | 1 | Clean in exact-block pass (`<f> = 0`) | **Reconciliation:** Master ledger documents `PMC11166998` (shared w/ R6 Yuguo Chen) for `20/20` bit-exact `HG` vs `AGE-BSA` duplication plus exact `-2.000` / `-0.78` constant-offset protein cloning. Because constant-offset transforms and block-shape thresholds fall outside the generic exact-block pass, both records are reported transparently side by side. |
| `10.1038/s41467-024-51030-4` (2024) | `co_corresponding` (`11/14`, 4 corr) | **Yes** | 3 | Clean in exact-block pass (`<f> = 0`) | **Reconciliation:** Master ledger documents `PMC11344041` (shared w/ R6 Yuguo Chen) for `12/12` 5-decimal `TNF-α == IL-6` cross-cytokine duplication and `8/8` cross-figure mouse reuse. No block alerts fired under this pass's generic scanner across `MOESM4/5/7`. |
| `10.1038/s41467-025-57404-6` (2025) | `middle` (`15/18`) | No | 1 | **Audited clean** | `37` `<f>` formulas individually verified as benign row-wise `AVERAGE()` |
| `10.1038/s41467-023-36409-z` (2023) | `middle` (`12/13`) | No | 1 | **Audited clean** | Prior correction `10.1038/s41467-023-38092-6` covers grant-number omission only |

*(Note: Baseline seed `10.1038/s41392-023-01560-y` [*STTT* 2023, `co_corresponding` 3, independent of Yuguo Chen] exposed no downloadable `.xlsx`/`.xls`/`.zip` Source Data on Nature HTML; its September 2023 erratum `10.1038/s41392-023-01599-x` corrected Fig. 2b only, leaving the primer mismatch confirmed in Modality II below.)*

---

## 3. Modality II: Legal OA Primer BLAST, ICLAC v14 & Clinical Math (`168` XMLs)

In this stream, `391` homonyms were purged from `697` candidate PMIDs to retain `306` verified papers (`19` shared / `287` independent), yielding **`168/168` legal PMC JATS XMLs** (`10` shared / `158` independent) and **`26` valid ESM files** (`13 .docx` + `13 .xlsx`, with `35` HTML stubs purged via magic-byte validation).

### A. Stream Summary & Clean Denominators

| Audit Dimension | Screened / Checked | Confirmed Flagged | Clean Denominator | Split vs R6 Yuguo Chen |
|---|---:|---:|---:|---|
| **Primer / Oligo Table BLAST** | `11` papers (`232` rows, `231` unique oligos) | **`2` hard-flagged papers (`3` units)** | **`9/11` clean** | **`2/2` independent** |
| **`ICLAC v14` Cell Lines** | `168` XMLs (`560` entries / `588` terms) | **`0`** | **`168/168` (`100.0%` clean)** | `4/4` raw alerts acquitted |
| **Clinical `OR/HR/RR` vs 95% CI** | `168` XMLs (`232` tables, `489` ratios) | **`3` papers (`2` hard + `1` typo, `11` violations)** | **`165/168` (`98.2%` clean)** | `2` independent + `1` shared |
| **Clinical `n/N (%)` & `statcheck`** | `6` fractions / `0` inline test stats | **`0`** | **`6/6` (`100.0%` clean)** | — |

### B. Confirmed Findings (`5` Unique Flagged Papers; `163/168 = 97.0%` Clean)

| PMCID / DOI (Year & Journal) | Role / Shared w/ R6 | Finding (New / Prior) | Key Evidence |
|---|---|---|---|
| `PMC10409771` · `10.1038/s41392-023-01560-y` (2023 *STTT*) | `14/15` (ORCID exact; cross-link [Xiao Yu R34](../Xiao_Yu_SDU/README.md)) / **Independent** | **Wrong-gene primer (seed re-verified)** | `MOESM1_ESM.docx` Table 2 (R15–R16): declared **`mouse vcam1`** (`F: GTGGCGGTTATGACTTCA` / `R: CTGCGGATGTTCTCAATCT`) has `0` hits on `Vcam1` and binds mouse **`Col1a1`** (`ENSMUST00000001547`, `0/0` mm, exact **`163 bp`** amplicon). Unretracted (2023 erratum addressed Fig. 2b only). |
| **`PMC4814049`** · `10.1371/journal.pone.0152599` (2016 *PLoS One*) | `middle` (`16/18`) / **Independent** | **Reciprocal primer swap (NEW)** | Main-text Table 2: Row 1 declared **`GAPDH`** hits human **`LGALS9` (Galectin-9, `0/0` mm, `439 bp`)**; Row 10 declared **`Galectin-9`** hits human **`GAPDH` (`0/0` mm, `127 bp`)**. Unretracted. |
| **`PMC5843928`** · `10.1177/1470320316655037` (2016 *JRAAS*) | `middle` (`7/8`) / **Independent** | **Point estimate outside CI (NEW)** | Body text & Table 4 (`ACE DD&KLK1 GG`): reports **`OR = 4.93 (95% CI: 5.93–64.28)`** — point estimate **`4.93`** lies strictly below the lower 95% CI bound **`5.93`** (gap `1.00`). Unretracted. |
| **`PMC5085110`** · `10.18632/oncotarget.9358` (2016 *Oncotarget*) | **`last` (`25/25`)** / **Shared w/ R6 Yuguo Chen** | **Severe log-CI asymmetry (expanded)** | Table 2: **`9` severe log-scale `OR (95% CI)` asymmetries** (plus adjacent missing decimal `1.23 [1.10–152]`), up to **`12.90×`**: `rs6450922` `1.18 (0.95–1.20)` (`12.90×`), `rs10941022` `1.01 (0.98–1.28)` (`7.86×`), `rs1833529` `1.38 (1.01–1.45)` (`6.31×`), plus `rs700926`, `rs976576`, `rs7715279`, `rs3792758`, `rs2270915`. Unretracted. |
| **`PMC12846773`** · `10.7150/thno.125363` (2026 *Theranostics*) | **`last` (`17/17`)** / **Independent** | **Digit transposition typo (NEW, minor)** | Table 3 (`LDL-C`): reports `β = 0.114, SE = 0.077, OR = 1.212 (0.964~1.304)`. Closed-form check `exp(0.114) = 1.121`, `95% CI = [0.964, 1.303]` confirms a benign **`1.121 → 1.212` digit transposition**. |

### C. Verified Acquittals (0% False Positives)

- **BLAST acquittals (`3`):** `PMC9729135` `Homo-CCND2-176F/R` (exact 0-mm hit on `CCND2` at `-max_target_seqs 200`), `PMC4695004` `GAPDH (mus)` (pseudogene truncation artifact), and `PMC11880400` `Lyz2-iCre-tF1/tF2` (standard 3-primer Cre genotyping sharing one common forward primer).
- **`ICLAC v14` acquittals (`4/4`):** `HEK 293` matching alias `HEK` (`PMC4351969`), 1000 Genomes code `CHB` (`PMC5432350`), acute kidney injury `AKI` (`PMC5503635`), and gene symbol `YAP` (`PMC8040467`).
- **Clinical CI acquittals (`3/3`):** `PMC10126338` and `PMC12932843` report `median (IQR)`, and `PMC11013112` reports linear regression `β (95% CI)`.

---

## 4. Modality III: Legal OA Image Forensics (`134/135` Clean; **`1` Net-New Unretracted Hard Image Duplication**)

Strictly using official AWS `pmc-oa-opendata` S3 open-access archives, **`135` of `184`** verified PMCIDs (`2007–2026`) yielded native-DPI figure packages (`893` parent figures, `4,573` segmented sub-panels: `histology_color=415`, `fluorescence=373`, `echo_dark=71`, `western_blot=728`, `chart_or_other=2,986`). After screening `123,677` intra-panel pairs, `3,157` intra-whole-figure pairs, and `978` cross-paper pairs (`HP-NCC ≥ 0.65`), all **`28/28` rendered evidence plates** (`18` intra-paper + `10` cross-paper) were visually inspected at high resolution.

- **Overall clean share:** **`134/135` (`99.3%`)** free of new hard image duplication; `25/28` inspected plates were verified as benign false positives (`15` intra-paper + `10` cross-paper: bar/scatter plots, echo contrasts, generic frame borders).

### A. Net-New Unretracted Hard Image Duplication — `PMC2274987` (*J Clin Biochem Nutr*, 2007, `second_last`)

![PMC2274987 Fig. 2G (Grp78) vs Fig. 2J (Caspase12) IHC duplication plate](figures/fig2_pmc2274987_ihc_plate.jpg)

| Field | Verified Detail |
|---|---|
| Title | *Involvement of Endoplasmic Reticulum Stress in Myocardial Apoptosis of Streptozocin-Induced Diabetic Rats* |
| Identifiers | `10.3164/jcbn.2007008` / `PMC2274987` / PMID `18392099` (*Journal of Clinical Biochemistry and Nutrition*, **2007**) |
| Fair Attribution | Yun Zhang role: **`second_last` author** (last author: Zhiming Ge); **independent of R6 Yuguo Chen** |
| Duplicated Pair | **`Fig. 2G`** (normal heart: **`Grp78` IHC**) vs **`Fig. 2J`** (normal heart: **`Caspase12` IHC**) |
| Alignment Metrics | Identical `370×494` resolution · **`1,042` RANSAC inliers** · scale `1.000` · interior Pearson **`r = 0.9894`** · MAE `3.91 / 255` · median `3.00 / 255` · `75.27%` of pixels within `±5` gray levels |
| Live Status | **UNRETRACTED; zero errata/corrections** on PubMed or Crossref |
| **Sibling Retraction Context** | A **nearly identically titled** 2008 paper by the same group in *Journal of Endocrinology* (`10.1677/JOE-07-0230`, PMID `18310452`) was **retracted in 2010** (`10.1677/JOE-07-0230r`), while this 2007 *J Clin Biochem Nutr* paper remains unretracted. |

- **Visual reading:** In the top-right **4× amplified Inferno difference map**, the entire myocardial tissue field is **solid black**, proving that micrographs labeled as two distinct antibodies (`Grp78` vs `Caspase12`) derive from the same JPEG-recompressed source image; the sole bright signal marks the replaced corner labels **`"G"`** and **`"J"`**.

### B. Segregated Low-Severity Disclosure Note (Non-Hard Duplication)

- **`PMC4177720` (`10.1186/1556-276X-9-461`, *Nanoscale Res Lett* 2014, `middle`, independent of Yuguo Chen):** Untreated `Normal` control columns look visually shared between `Fig. 5` vs `Fig. 6` (BMSCs; `r = 0.9210`) and `Fig. 7` vs `Fig. 8` (macrophages; `r = 0.9229`) without explicit caption disclosure. Because the study tests two different nanoparticles (`MNPs@Gly` vs `MNPs@Lys`), it is fairly segregated as a low-severity undisclosed shared control rather than hard duplication.

---

## 5. Cross-Links, Scope & Fairness Boundaries

- **Institutional & Network Cross-Links:**
  - [Yuguo Chen (R6, Qilu Hospital of Shandong University)](../Yuguo_Chen_SDU_Qilu/README.md) — `52` shared primary papers (including `PMC5085110` and the 2 reconciled Excel seeds); **all `6` retractions and 4 net-new hard anomalies are independent of Yuguo Chen**.
  - [Wencheng Zhang (R30, Qilu Hospital of Shandong University)](../Wencheng_Zhang_SDU_Qilu/README.md) — sole corresponding author of `10.1038/s41467-023-41567-1` (*Nat Commun* 2023, `48/48` exact 6-dp floats in `Fig 7B/7G`).
  - [Xiao Yu (R34, Shandong University)](../Xiao_Yu_SDU/README.md) — collaborating network cross-link referenced alongside `PMC10409771` (`10.1038/s41392-023-01560-y`, *STTT* 2023).
- **Scope Caveats:** All findings derive strictly from legally accessible public metadata and open-access files (PubMed, Crossref, Europe PMC, Nature/Springer open Source Data, and AWS S3 `pmc-oa-opendata` figures) with zero paywall or anti-bot bypasses. Because `49` verified PMCIDs did not expose loose native images on S3 and `287` subscription articles lacked PMCIDs, image results strictly govern the **`135` legally harvested OA packages**.

- **Summary Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel profile)
- **IHC Evidence Plate:** [fig2_pmc2274987_ihc_plate.jpg](figures/fig2_pmc2274987_ihc_plate.jpg) (`PMC2274987` Fig. 2G `Grp78` vs Fig. 2J `Caspase12`)
- **Chinese Dossier:** [README.md](../../具体案例/张运_山东大学齐鲁医院/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/张运_山东大学齐鲁医院/figures/fig1_career_and_audit_profile.png)
