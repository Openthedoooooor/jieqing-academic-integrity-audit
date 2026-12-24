**[简体中文](../../具体案例/陈旭_中山大学孙逸仙纪念医院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Xu Chen (Sun Yat-sen Memorial Hospital, Sun Yat-sen University): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0002-8425-036X` · **OpenAlex:** `A5100385737` (severely contaminated; raw count NOT used) · **Verified Institution:** Department of Urology, Sun Yat-sen Memorial Hospital, Sun Yat-sen University (Guangzhou) · **Disambiguated Core Primary Corpus:** `73` papers (`110` homonyms / non-articles purged; expanded OA image harvest corpus `187` primary papers) · **Last Updated:** 2026-12-24

> **At a Glance:** Xu Chen is a long-term core collaborator of **Tianxin Lin (R33)** at Sun Yat-sen Memorial Hospital (see [Tianxin Lin Full-Career Dossier](../Tianxin_Lin_SYSU_Memorial/README.md)). Because OpenAlex profile `A5100385737` erroneously merges `334` works spanning non-SYSU homonyms (USC, Nanjing Children's Hospital, Second Affiliated Hospital of Nanjing Medical University, and State Key Laboratory of Oncology in South China), this dossier strictly anchors **ORCID `0000-0002-8425-036X`** and institutional affiliation—purging **`110`** homonyms/non-articles from `184` PubMed candidates to retain **`73` core primary research articles**. Of these, **`52/73` (`71.2%`)** are shared with Tianxin Lin and **`21/73` (`28.8%`)** are independent. Official notices show **`0` Retractions**, **`1` Expression of Concern**, and **`10` distinct correction/erratum target papers** (`11` notice records). Across all three legally open-access forensic modalities, the audit reveals a stark **structural attribution split**: **`100%` of verified severe anomalies (`1` Source Data Excel anomaly, `4` oligo/BLAST anomalies, and `1` Expression of Concern) occur on papers shared with Tianxin Lin**—including a **newly discovered `30/30` decimal-tail-locked flow-cytometry matrix clone with exact integer edits (`±1.00` / `±2.00`)** between `Fig. 5` (`AAV-blank`) and `Fig. S7` (`PBS`) in the unretracted *Nature Communications* 2025 paper `10.1038/s41467-025-63377-3` (`co-corresponding`, $P \approx 10^{-60}$). By contrast, Xu Chen's **independent papers (`n = 21`) record `0` unpatched severe anomalies** across all audited modalities (`0/6` independent XML oligo checks, `0/103` unpatched OA image duplications, with only `1` already-corrected 2020 *JITC* figure duplication and `1` minor *PLOS One* 2026 public-database plot redundancy note).

![Xu Chen Full-Career Multi-Modal Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Identity Disambiguation, Shared-Group Split & Official Notice Census

### A. Purging OpenAlex `A5100385737` Contamination & Modality Denominators

Raw OpenAlex profile `A5100385737` merges `334` publications from multiple unrelated investigators named Xu Chen. Rather than relying on unvetted OpenAlex counts, every corpus denominator below is pinned to **ORCID `0000-0002-8425-036X`**, PubMed institutional affiliations, and strict JATS XML `<front>` author/affiliation parsing:

| Audit Dimension / Modality | Count | Verification Basis |
|---|---:|---|
| OpenAlex `A5100385737` raw works (**rejected**) | `334` | Conflated with non-SYSU homonyms (USC, Nanjing, etc.) |
| PubMed candidates / purged homonyms & non-articles | `184` / **`110`** | Plus `1` EoC notice item `10.3892/or.2025.9006` separated |
| **Disambiguated core primary corpus (`n = 73`)** | **`73`** | Retains `3/3` seed papers (all shared with Tianxin Lin) |
| — Shared with **Tianxin Lin (R33)** | **`52` (`71.2%`)** | `last_or_corr`: `10` · `middle`: `36` · `first`: `6` |
| — Independent of Tianxin Lin | **`21` (`28.8%`)** | `last_or_corr`: `5` · `middle`: `15` · `first`: `1` |
| — Overall authorship roles (`n = 73`) | `15 / 51 / 7` | `last_or_corr`: `15` (`13` last/corr + `2` co-corr.) · `middle`: `51` · `first`: `7` |
| **Modality I: Source Data Excel OOXML** | **`2 / 73`** | `73` probed (`29` w/ EuropePMC ZIP); `4` workbooks (`2` *Nat Commun* Source Data) |
| **Modality II: Oligo / BLAST & PMC XML** | **`26` + `1` seed** | `59/59` XMLs fetched; `26` strictly verified (`33` purged); `18` full-body XMLs |
| **Modality III: Legal OA Image Forensics** | **`103 / 187` (`55.1%`)** | ORCID + SYSU-pinned EuropePMC (`196` unified, `80` purged, `187` primary); `4,998` panels |

> **Collaboration & Fairness Note:** In the urologic oncology portfolio, Xu Chen collaborates extensively with Sun Yat-sen Memorial Hospital colleague [Tianxin Lin (R33)](../Tianxin_Lin_SYSU_Memorial/README.md). Every verified severe anomaly in this dossier occurs on shared co-authored or co-corresponding publications; authorship position is reported explicitly for each paper.

### B. Official Retractions, Expressions of Concern & Corrections (`0` Retractions · `1` EOC · `10` Target Papers)

Cross-polling PubMed XML, `esummary`, and Crossref `updated-by` records **`0` Retractions**, **`1` Expression of Concern**, and **`10` unique correction/erratum target papers** (`11` total notice records in `official_notices.csv`):

| Target Year | Journal | Target DOI / PMID | Shared w/ Tianxin Lin | Role | Notice Type & Unique Notice DOI |
|---|---|---|---|---|---|
| **2013/2014** | *Oncology Reports* | `10.3892/or.2013.2919`<br>PMID `24337040` | **Yes** | Middle | **Expression of Concern** `10.3892/or.2025.9006` (Jan 2026, PMID `41104865`) → Corrigendum `10.3892/or.2026.9177` (Oct 2026, PMID `42596854`) |
| 2026 | *Nature Communications* | `10.1038/s41467-026-71327-w` | **Yes** | Co-corresponding | Author Correction `10.1038/s41467-026-77322-5` (Source Data audited clean) |
| 2023 | *J Exp Clin Cancer Res* | `10.1186/s13046-023-02764-4` | **Yes** | Middle | Correction `10.1186/s13046-025-03373-z` (Apr 2025) |
| 2023 | *Advanced Science* | `10.1002/advs.202205613` | **Yes** | Senior / corr. | Correction `10.1002/advs.73278` (Feb 2026) |
| 2020 | *J Immunother Cancer* | `10.1136/jitc-2019-000157` | No | Middle | Correction `10.1136/jitc-2019-000157corr1` (Apr 2020; matches Modality III historical panel) |
| 2019 | *Int J Biochem Cell Biol* | `10.1016/j.biocel.2019.02.007` | **Yes** | Middle | Corrigendum `10.1016/j.biocel.2019.03.011` (Jun 2019) |
| 2019 | *Cancer Letters* | `10.1016/j.canlet.2019.01.041` | **Yes** | Middle | Corrigendum `10.1016/j.canlet.2020.12.027` (Mar 2021) |
| 2019 | *Molecular Therapy* | `10.1016/j.ymthe.2018.12.015` | **Yes** | Middle | Erratum `10.1016/j.ymthe.2026.01.035` (Mar 2026) |
| 2018 | *J Clin Investigation* | `10.1172/jci96218` | **Yes** | Middle | Erratum `10.1172/jci163716` (Aug 2022) |
| 2017 | *Am J Cancer Res* | PMID `28337374` | No | Middle | Erratum (2021, PMID `33520375`) |

---

## 2. Modality I: Legal OA Source Data Excel OOXML Forensics (New `30/30` Integer-Offset Matrix)

Of the `73` core primary papers probed (`29` with EuropePMC supplementary ZIPs), **`2` *Nature Communications* papers** provided legally accessible Excel workbooks (`4` workbooks parsed; `2` Source Data files; `0/21` independent papers had OA Excel workbooks):

- **Priority Investigation (`1/2`): `10.1038/s41467-025-63377-3` (`PMC12381121`, PMID `40858620`)** — *Nature Communications* 2025, **co-corresponding** (*"Correspondence to Tianxin Lin or Xu Chen."*). Live status: **UNRETRACTED** (no retraction, EoC, or Author Correction banner).
- **Audited Clean (`1/2`): `10.1038/s41467-026-71327-w` (`PMC13201667`)** — *Nature Communications* 2026, co-corresponding, shared with Tianxin Lin (`73` formulas in `sheet4.xml`). All `28` automated alerts in `Figure 7` are benign per-group re-plots of identical mice from the combined panel (zero same-row cross-group copies). Author Correction `10.1038/s41467-026-77322-5` published separately.

### `10.1038/s41467-025-63377-3`: Three Formula-Free Anomalies in `Source Data.xlsx`

Raw OOXML inspection of `41467_2025_63377_MOESM6_ESM.zip::Source Data.xlsx` confirms **`0` formulas workbook-wide**, `0` comments, and `0` hidden sheets:

1. **Anomaly A (Reproduced from R33 — Cross-Assay Verbatim Copy):** `Fig.5` `H36:H39` (*Fig. 5k CD69/CD8(%) | PBS*, mice 1–4) and `N36:N39` (*Fig. 5l IFN-γ/CD4(%) | PBS*, mice 1–4) are identical: **`[1.47, 2.35, 2.17, 2.82]`** (mouse 5: `2.45` vs `1.45`, exact `+1.00` difference).
2. **Anomaly B (Reproduced from R33 — Cross-Group 7-Timepoint Mouse Weight Copy):** `Fig.6` `G22:G28` (*AAV-blank* negative control) and `AB22:AB28` (*cMSC(SIPC)/CtC(S)* treatment arm) are identical across all 7 consecutive 2-decimal readings: **`[22.98, 23.21, 22.35, 22.43, 22.55, 22.52, 21.97]`**.
3. **Anomaly C (NEW Discovery in Xu Chen Audit — Cross-Sheet `AAV-blank` ↔ `PBS` `30/30` Decimal-Tail-Locked Matrix Clone):** Across **ALL `6` paired flow-cytometry panels (`30/30` cells — `100.0%`)** between `Fig. 5` (**`AAV-blank`**) and `Sfig.8` (**`Fig. S7` `PBS`**), every single value retains identical 2-decimal fractional mantissas: **`22/30` are verbatim identical**, and **ALL `8/30` differing cells differ by exact integers (`±1.00` or `±2.00`)** (coincidental probability $P \approx 10^{-60}$):

| Paired Panels | `Fig. 5` (`AAV-blank`) | `Fig. S7` (`PBS`) | Delta (`Fig. 5 − Fig. S7`) |
|---|---|---|---|
| **5j vs S7c** `CD69/CD4(%)` | `[3.62, 1.17, 2.59, 4.48, 1.36]` | `[3.62, 2.17, 2.59, 3.48, 3.36]` | **`[0, -1.00, 0, +1.00, -2.00]`** |
| **5k vs S7d** `CD69/CD8(%)` | `[2.36, 3.08, 1.17, 3.78, 3.62]` | `[2.36, 3.08, 3.17, 3.78, 3.62]` | **`[0, 0, -2.00, 0, 0]`** |
| **5l vs S7e** `IFN-γ/CD4(%)` | `[3.34, 1.23, 3.02, 2.13, 2.12]` | `[1.34, 1.23, 3.02, 2.13, 2.12]` | **`[+2.00, 0, 0, 0, 0]`** |
| **5m vs S7f** `IFN-γ/CD8(%)` | `[1.03, 3.34, 3.26, 3.59, 2.39]` | `[2.03, 3.34, 3.26, 3.59, 2.39]` | **`[-1.00, 0, 0, 0, 0]`** |
| **5n vs S7g** `TNF-α/CD4(%)` | `[3.18, 3.09, 2.18, 3.95, 3.47]` | `[3.18, 3.09, 2.18, 3.95, 3.47]` | **`[0, 0, 0, 0, 0]`** |
| **5o vs S7h** `TNF-α/CD8(%)` | `[4.52, 3.09, 3.33, 1.07, 3.16]` | `[3.52, 3.09, 3.33, 2.07, 3.16]` | **`[+1.00, 0, 0, -1.00, 0]`** |

*Ruled-out benign pattern:* `Sfig.1 B28:B77 / C18:C67` vs wide columns `C4:M13` reflects benign long-to-wide reformatting of Fig. S1d/e/f c-MYC data.

---

## 3. Modality II: Primer / siRNA / Probe BLAST & PMC JATS XML Forensics (`4` Severe Anomalies, All Shared)

All `59/59` candidate PMCID JATS XMLs were harvested. Strict `<front>` author and SYSU affiliation verification **purged `33` non-SYSU / PubMed `ArticleIdList` reference-link collisions** (including hepatoma paper `PMC5813207`), retaining **`26` strictly verified XMLs** (`18` full-body, `8` meta-only; **`20` shared with Tianxin Lin**, **`6` independent**), plus seed `PMC11558147` (tracked explicitly alongside). A total of **`351` oligo entries** (`327` unique BLAST queries) were screened against `human_transcripts` and `mouse_transcripts`.

### A. Confirmed Severe Oligo / ESM Anomalies (`4/4` Shared with Tianxin Lin, `0` Independent)

| # | DOI / PMCID | Year / Journal | Xu Chen Role | Shared w/ Tianxin Lin | Verified Defect |
|---:|---|---|---|---|---|
| 1 | `10.1002/advs.202405997`<br>`PMC11558147` | 2024 *Adv Sci* | `last_non_corr_flag` (Seed #1) | **Yes** | `siDUSP2` (core `CGAACTCGAAATAACAACA`) matches human **`DNMT3B`** at **`19/19` (0 mm, plus strand)**. |
| 2 | `10.1038/s41467-025-63377-3`<br>`PMC12381121` | 2025 *Nat Commun* | **Co-corresponding** (Seed #2) | **Yes** | In `MOESM3_ESM.xlsx`: `GFP` F/R → **`22/22` (0 mm)** human **`RB1`**; `MAX` F/R → canonical **`EGFP`** (zero `MAX` match); `siRNA(MUC1)` → zero human `MUC1` match (best human hit `OR2J4P` `19/21`). *Co-occurs with severe Source Data Excel anomaly (Section 2).* |
| 3 | `10.1186/s12943-019-1037-8`<br>`PMC6585145` | 2019 *Mol Cancer* | **Co-corresponding** (Seed #3) | **Yes** | `MOESM3` (`Table S3`) vs `MOESM14` (`Table S10`): **6 consecutive rows verbatim copy-pasted** (`Scramble`→`AR-1`, `beta-actin`→`LBCS-2`, `U6`→`AR-2`, `LBCS` FISH→`LBCS-3`, `U6` FISH→`AR-3`, `LBCS-even-1`→`LBCS-mut-1`). |
| 4 | `10.1186/s13046-021-01989-5`<br>`PMC8215817` | 2021 *J Exp Clin Cancer Res* | **Corresponding last** (R33 cross-check) | **Yes** | `MOESM1_ESM.docx` (`Table 2`, Springer CDN): **`PLK1` Forward** (`GGATGATTCAGTGCCATTTTGCC`) is a **verbatim copy-paste of `CDK1` Reverse** immediately above it, paired with genuine `PLK1` Reverse (`ACCTTGGTGGAATGGTCAGGC`). |

### B. Independent Subset, ICLAC v14 & Clinical Math (`100.0%` Clean)

- **Independent XML oligo subset:** **`6 / 6` (`100.0%`) clean** — zero sequence or supplementary table anomalies.
- **ICLAC v14 cell-line screen (`18` full-body XMLs):** `560` Table-1 entries (`681` regex patterns) produced `6` raw hits, all excluded (`5` authentic `HEK-293T`, `1` `McCoy's 5a` culture medium) → **`0 / 18` (`100.0%` clean)**.
- **Closed-form clinical / ML math (`18` full-body XMLs):** `26` `OR / HR / RR / 95% CI` effect estimates checked → **`0 / 18` (`100.0%` clean)**.

---

## 4. Modality III: Legal OA Image Forensics (`0/103` Unpatched Severe Duplications)

Within an expanded ORCID + SYSU-pinned EuropePMC corpus (`196` unified records: `187` primary + `9` notices; `80` homonyms purged), **`103 / 187` (`55.1%`)** legally open-access papers were harvested (`98` AWS S3 native-figure papers totaling `667` figures + `5` S3 PDFs; `28` shared with Tianxin Lin, `39` pre-Proofig `≤ 2021`). The pipeline extracted **`4,998` panels** (`3,466` bio-photos + `1,532` plots/diagrams), screened **`181,749` intra-paper pairs** and **`76` cross-paper shortlisted pairs**, and visually adjudicated **`40` evidence plates plus `3` full figures**:

- **Unpatched severe image duplications:** **`0 / 103` (`100.0%` clean)** — fully concordant with Tianxin Lin (R33) across the `28` shared harvested papers.
- **Historical duplication — already corrected (`1` paper, positive-control validation):** `PMC7057441` / `10.1136/jitc-2019-000157` (*JITC* 2020, middle author, independent) showed an identical right-most scatter plot in **Fig. 3C** vs **Fig. 3D**, detected blindly and verified as **already corrected on April 28, 2020** (`10.1136/jitc-2019-000157corr1` / `PMC7213908`).
- **Minor transparency / redundancy note (`1` paper, `2` plates; NOT fabrication):** `PMC13623153` / `10.1371/journal.pone.0358533` (*PLOS One* 2026, first author, independent) presents identical TCGA-KIRC TIMER V2.0 correlation scatter plots (`cor=-0.254` and `cor=-0.338`) in main **Fig. 5** and Supplementary **S3 Fig** without explicit cross-reference.
- **Rejected benign false positives:** **`37` plates** (split-channel ROI enlargements, segmentation algorithm comparisons, publisher graphical-abstract mirrors, distinct FACS/cell-cycle histograms, and UMAP recolorings).

---

## 5. Scope, Fairness & Deliverables

All conclusions derive solely from legally accessible public records and open-access files (ORCID, PubMed, Crossref, PMC OA S3, local `blastn-short`, and HTTP-200 publisher OA supplements), with zero paywall bypasses, transparent differentiation between independent and shared publications, zero rejected benign plates or original PDFs stored locally, and zero personal contact information. Findings describe reproducible quantitative anomalies pending raw laboratory files and author/editorial review.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary, including the newly discovered `Fig. 5 − Fig. S7` delta matrix)
- **Collaborator Cross-Link:** [Tianxin Lin Full-Career Dossier (R33)](../Tianxin_Lin_SYSU_Memorial/README.md)
- **Chinese Dossier:** [README.md](../../具体案例/陈旭_中山大学孙逸仙纪念医院/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/陈旭_中山大学孙逸仙纪念医院/figures/fig1_career_and_audit_profile.png)
