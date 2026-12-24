**[简体中文](../../具体案例/于晓_山东大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Xiao Yu (Shandong University): Disambiguated Full-Career Stratified Integrity Audit Dossier

**ORCID:** `0000-0003-1119-8334` · **OpenAlex:** `A5045686444` · **Verified Institution:** Key Laboratory of Experimental Teratology (MOE), Department of Physiology, School of Basic Medical Sciences, Cheeloo College of Medicine, Shandong University (Jinan) · **Core Disambiguated Ledger:** `149` papers (`2002–2026`; `8` homonyms purged, incl. `2` critical master-ledger homonyms; `57` senior/corresponding roles) · **Long-Term Collaborator Cross-Reference:** [Jin-Peng Sun (SDU / PKU)](../Jin-Peng_Sun_SDU/README.md) · **Last Updated:** 2026-12-24

> **At a Glance:** A fair integrity assessment of Xiao Yu rests on **two strict guardrails**. First, **rigorous homonym hygiene**: this dossier purges **`2` master-ledger homonyms** (`10.7554/elife.87935`, *eLife* 2024; and `10.1371/journal.pbio.3002961`, *PLoS Biology* 2025) that OpenAlex/ORCID verification confirmed belong to **Xiao Hong Yu (`0000-0003-2491-9110`)** at Southern Medical University / GAMS (with Xiaochun Bai), **NOT** Shandong University Xiao Yu; and confirms that *STTT* 2025 **`PMC12206920` (`Wnt3a→Wnt5a`)** in [Jin-Peng Sun's dossier](../Jin-Peng_Sun_SDU/README.md) lists **Peng Xiao (`0000-0002-9809-3481`)**, **NOT** Xiao Yu. Second, **stratified shared-lab attribution without double-counting**: of `149` career papers, **`110` (`73.8%`)** are shared with Jin-Peng Sun and **`39` (`26.2%`)** are independent. Across **`10` audited Source Data Excel papers (`42` `.xlsx` workbooks)**, **100% of Excel findings (`4` severe + `1` qualified + `1` minor) are shared with Jin-Peng Sun**, with **`0` new independent Excel anomalies** (`1/1` independent Source Data paper `s41467-022-30929-w` clean; `4/10` clean overall). Across **`38` verified full-body JATS XMLs (`91` oligos)**, there are **`0` senior/corresponding BLAST anomalies** (`9/10` oligo-bearing papers clean); the **sole** BLAST finding is on a **middle-author (`11/15`) independent collaboration** (`PMC10409771`, *STTT* 2023, already corrected: `mouse vcam1 → Col1a1`, `mouse PPARγ → Ppara`), alongside **`1` shared middle-author (`5/8`) misidentified cell-line note** (`PMC7701510`, *JCMM* 2020, `HL7702`) and **`38/38` (`100.0%`) clean closed-form statistical/math checks**. Legal Open Access image forensics (**`45` papers / `702` valid panels; `30/30` plates visually inspected**) returned **`0/45` (`100.0%` CLEAN)**.

![Xiao Yu Disambiguated Career and Stratified Integrity Audit Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. First Line of Defense: Strict Homonym Hygiene & Zero-Misattribution Safeguard

Because "Xiao Yu" is frequently conflated with similarly named biomedical authors, disambiguation anchored **ORCID `0000-0003-1119-8334`**, **OpenAlex `A5045686444`**, institutional affiliation (Department of Physiology, School of Basic Medical Sciences, Cheeloo College of Medicine, Shandong University), and verified co-authorship links.

### A. Disambiguation Funnel & Authorship Breakdown (Core Ledger `n = 149`)

| Metric | Count | Share / Verification Basis |
|---|---:|---|
| Verified true career corpus (`2002–2026`) | **`149`** | `4` standalone editorial notice records separated |
| Purged homonyms / non-XY records (core ledger) | **`8`** | `6` unanchored OpenAlex records + **`2` critical master-ledger homonyms** |
| — Shared w/ Jin-Peng Sun | **`110`** | **`73.8%`** (cross-ref: [Jin-Peng Sun dossier](../Jin-Peng_Sun_SDU/README.md)) |
| — Independent of Jin-Peng Sun | **`39`** | **`26.2%`** |
| — `co_corresponding` | `49` | `32.9%` |
| — `corresponding_last` | `4` | `2.7%` |
| — `corresponding` (only) | `1` | `0.7%` |
| — `last_non_corr` | `3` | `2.0%` (total senior/corresponding: **`57` = `38.3%`**) |
| — `first` | `5` | `3.4%` |
| — `middle` | `84` | `56.4%` |
| — `unknown` | `3` | `2.0%` |

### B. Critical Homonym Purges & Shared-Group Boundary Check

- **Two master-ledger homonyms purged (Xiao Hong Yu):** Master-ledger entries **`10.7554/elife.87935` (*eLife* 2024)** and **`10.1371/journal.pbio.3002961` (*PLoS Biology* 2025)** listed `Xiao Yu` as corresponding author. OpenAlex/ORCID verification confirmed both belong to **Xiao Hong Yu (`ORCID 0000-0003-2491-9110`, `A5022636146`)** at Southern Medical University / Guangdong Academy of Medical Sciences (collaborating with Xiaochun Bai), **NOT** Shandong University Xiao Yu (`0000-0003-1119-8334`). Both were strictly purged.
- **Shared-group verification (`PMC12206920`, *STTT* 2025):** Inspecting the full 20-author list of `10.1038/s41392-025-02291-y` (`Wnt3a→Wnt5a` primer finding in Jin-Peng Sun's dossier) confirmed it lists **Peng Xiao (`Xiao P`, ORCID `0000-0002-9809-3481`)** and **Jin-Peng Sun (`Sun JP`)**, and does **NOT** include Xiao Yu.
- **Pipeline-level homonym purging:** The sequence/XML pipeline applied an exact author-and-affiliation gate across `115` downloaded OA JATS XMLs, purging **`77`** non-`Xiao Yu` homonyms (*Xiaoqian Yu*, *Xiaoshuai Yu*, *Xiaoyun Yu*, *Xiaofang Yu*, etc.) to retain **`38`** verified XMLs. The image pipeline purged **`1,365`** unanchored/homonym records from broad discovery results to retain **`45`** legal OA papers.

---

## 2. Official Editorial Notices Census (Crossref + PubMed)

Checking all `149` core papers (`144` DOIs via Crossref, `133` PMIDs via PubMed `efetch`) yielded:

- **Retractions:** **`0`**
- **Expressions of Concern (EoCs):** **`0`**
- **Corrections / Errata:** **`6`** unique target papers (`10` notice rows in total)

| Primary DOI / PMID | Journal | Notice DOI / PMID | Notice Year |
|---|---|---|---:|
| `10.1016/j.cmet.2024.09.007` (`39389061`) | *Cell Metabolism* | `10.1016/j.cmet.2026.04.008` (`42013855`) | 2026 |
| `10.1016/j.cmet.2020.10.019` (`33186558`) | *Cell Metabolism* | `10.1016/j.cmet.2026.07.011` (`42476142`) | 2026 |
| `10.7554/elife.33432` (`29393851`) | *eLife* | `10.7554/eLife.110882` (`41641812`) | 2026 |
| `10.1038/s41392-023-01560-y` (`37553374`) | *Signal Transduct Target Ther* | `10.1038/s41392-023-01599-x` (`37666826`) | 2023 |
| `10.1074/jbc.ra118.004175` (`30154244`) | *J Biol Chem* | `10.1074/jbc.aac119.007803` (`30796175`) | 2019 |
| `10.1111/jnc.12463` (`24117863`) | *J Neurochem* | `10.1111/jnc.13211` (`26258392`) | 2015 |

*(One separated notice record, `10.3389/fevo.2022.900818` concerning Lepidopteran insect pheromone receptors, was flagged as residual ORCID/OpenAlex homonym noise.)*

---

## 3. Modality I: Source Data Excel OOXML Audit (`100%` Shared w/ Jin-Peng Sun)

Probing `109` Open Access candidates yielded **`10` audited Source Data Excel papers** (**`42` `.xlsx` workbooks, `278` sheets**). All prior seeds reproduced verbatim from raw OOXML; **`0` new independent Excel anomalies** were discovered.

### A. Stratified Denominators (Zero Double-Counting)

| Stratum | Audited Papers | Severe | Qualified (Alt Possible) | Minor / Conservative | Clean |
|---|---:|---:|---:|---:|---:|
| **All Audited** | `10` | `4` | `1` | `1` | `4` |
| **Shared w/ Jin-Peng Sun** | `9` | **`4`** | **`1`** | **`1`** | `3` |
| **Independent of Jin-Peng Sun** | `1` | **`0`** | **`0`** | **`0`** | **`1` (`100.0%`)** |
| Corresp. / Co-corresp. | `7` | `3` | `1` | `1` | `2` |
| Middle Author | `3` | `1` | `0` | `0` | `2` |

### B. Exact Cell-Level OOXML Evidence (All `6` Flagged/Watch Papers Shared w/ [Jin-Peng Sun](../Jin-Peng_Sun_SDU/README.md))

1. **`10.1038/s41589-023-01456-6` (*Nature Chemical Biology* 2023, `co_corresponding`, shared w/ Jin-Peng Sun) — Severe**
   - `41589_2023_1456_MOESM13_ESM.xlsx` :: `ED_Fig. 9b` (`sheet2.xml`, `<f>=0`)
   - Exact affine transformation **`y = 0.4 * x - 1.078`** with column permutation across 24 mice serum GH values (`C→J` 6/6 exact; `D→H` 5/6 exact + `H10:+1.0`; `E→G` 5/6 exact + `G10:+1.0`; `F→I` 5/6 exact + `I11:+0.9`). Verbatim examples: `C6=7.969672 → J6=2.109869`, `C7=6.834780 → J7=1.655912`, `C8=7.000110 → J8=1.722044`.
2. **`10.1038/s41589-022-01084-6` (*Nature Chemical Biology* 2022, `co_corresponding`, shared w/ Jin-Peng Sun) — Severe**
   - `41589_2022_1084_MOESM8_ESM.xlsx` :: `Extended Fig. 6a` (`sheet1.xml`, `<f>=0`)
   - `Dihydrotestosterone` (`R20`) vs `DHEA` (`R22`): 5/6 bit-exact (`0.019427, 0.024187, 0.001, -0.01038, -0.00919`), only `J` altered (`0.0013 → 0.0015`). `Aldosterone` (`R6`) vs `5α-Androstan-17b-ol-3one` (`R8`): 4/6 exact, `E` decimal-shifted (`-0.00076 → -0.0076`), `I` prepended digit `1` (`0.0043124 → 0.00143124`).
3. **`10.1038/s41467-022-33851-3` (*Nature Communications* 2022, `co_corresponding` w/ H. Eric Xu & Yan Zhang; Jin-Peng Sun middle) — Severe**
   - `41467_2022_33851_MOESM6_ESM.xlsx` :: `figure4f` (`sheet1.xml`, `<f>=0`)
   - Full 24-cell WT replicate block `C6:E13` (2 dp) matches rounded `H6:J13` (3–4 dp) across all 24/24 cells (e.g., `C6=100.03 == H6=100.03`, `E6=99.72 ≈ J6=99.716`, `C7=93.88 ≈ H7=93.884`, `E7=79.41 ≈ J7=79.412`).
4. **`10.1038/s41467-024-54305-y` (*Nature Communications* 2024, `middle`; Jin-Peng Sun last & corr.) — Severe**
   - `41467_2024_54305_MOESM6_ESM.xlsx` :: `Figure 9` (`sheet7.xml`, `<f>=0`)
   - `I5:I11` vs `K5:K11` (`C285W`): 6/7 5-dp doses bit-exact (`9.73626, 9.56701, 9.30671, 9.68885, 9.77193, 11.71101`) plus single inserted digit **`'3'`** on row 10 (`I10=10.5865 → K10=10.53865`).
5. **`10.1038/s42255-023-00899-4` (*Nature Metabolism* 2023, `co_corresponding`, shared w/ Jin-Peng Sun) — Qualified (Alt Possible)**
   - Cross-workbook `MOESM11` (`figure8`, `<f>=88` solely `T.TEST`) `D2:M10` vs `MOESM7` (`figure2`, `<f>=32` solely `T.TEST`) `N20:W28`: exact **`-2.00 g`** offset across 9 weeks (`25.1→23.1, 24.1→22.1, 25.06→23.06, 24.84→22.84`).
6. **`10.1038/s41467-026-71834-w` (*Nature Communications* 2026, `co_corresponding`, shared w/ Jin-Peng Sun) — Minor / Conservative**
   - `41467_2026_71834_MOESM4_ESM.xlsx` :: `Supplementary Fig1` (`sheet7.xml`, `<f>=0`): `D40:F44` (`SI1g J093-0968`) shows 5/6 exact `-0.0005` offset (`D vs F`) and 4/6 exact `-0.0004` offset (`D vs E`), held conservative on the `0.0001` OD lattice.

### C. Clean Source Data Controls (`4/10`, incl. Sole Independent Paper)

- **Sole independent Excel paper (CLEAN):** `10.1038/s41467-022-30929-w` (*Nat Commun* 2022, `middle`, 4 sheets, `0` alerts).
- **Shared clean controls (`3` papers):** `10.1038/s41467-021-22731-x` (*Nat Commun* 2021, 11 sheets), `10.1038/s41467-023-40705-z` (*Nat Commun* 2023, 12 sheets; `figure S9` shared `mol/L` x-axis cleared as benign), and `10.1038/s41589-025-01896-2` (*Nat Chem Biol* 2025, 10 workbooks / 47 sheets).

---

## 4. Modality II: Primer / BLAST, ICLAC Cell Lines & PMC JATS XML (`38` Verified XMLs)

After purging `77` non-`Xiao Yu` homonym XMLs, **`38` verified full-body JATS XMLs** (`23` shared w/ Jin-Peng Sun, `15` independent; **`10` oligo-bearing papers / `91` unique sequences**) were audited:

| Sub-Modality | Denominator | Severe | Minor / Note | Clean Rate |
|---|---:|---:|---:|---:|
| **Primer / Oligo BLAST** | `10` papers (`91` oligos) | **`1` paper / `2` pairs** (indep. middle `11/15`) | `0` | **`9/10` (`90.0%`)** |
| **ICLAC v14 Table-1 (560 entries, body-only)** | `38` XML papers | `0` | **`1` paper** (shared middle `5/8`) | **`37/38` (`97.4%`)** |
| **Closed-Form `OR/HR/RR` & Statcheck Math** | `38` XML papers | `0` | `0` | **`38/38` (`100.0%`)** |
| **Overall Verified OA XML Cohort** | **`38` XML papers** | **`1` paper** | **`1` paper** | **`36/38` (`94.7%`)** |

- **Sole wrong-target primer finding (`0` senior/corresponding BLAST anomalies):**
  - **Paper:** `PMC10409771` (`10.1038/s41392-023-01560-y`, PMID `37553374`, *Signal Transduction and Targeted Therapy* 2023, *NPRC deletion mitigated atherosclerosis...*), **middle author (`11/15`), independent of Jin-Peng Sun**. Carries publisher Correction `10.1038/s41392-023-01599-x` (`2023-09-04`).
  - **Source table `41392_2023_1560_MOESM1_ESM.docx`:**
    - **`mouse vcam1` → `Mus musculus Col1a1` (`NM_007742.4`):** Forward `GTGGCGGTTATGACTTCA` (`18/18`, 0 mm, pos `3690–3707`) and reverse `CTGCGGATGTTCTCAATCT` (`19/19`, 0 mm, pos `3852–3834`) amplify **`163 bp`** of `Col1a1`, with **`0` hits (`≥ 13 nt`)** to `Vcam1`.
    - **`mouse PPARγ` → `Mus musculus Ppara` (`NM_011144.6` / `NM_001113418.1`):** Forward `TGGCGTGTCTTCATAACTC` (`19/19`, 0 mm, pos `6867–6885`) and reverse `CTGGTATCGGCTCAATAATTC` (`21/21`, 0 mm, pos `7099–7079`) amplify **`233 bp`** of `Ppara`, with **`0` hits (`≥ 13 nt`)** to `Pparg`.
  - **Assessment:** Irrefutable supplementary-table mislabeling / wrong-target primer entries (consistent with table-assembly or copy-paste error; intent cannot be inferred without raw notebooks and melt curves).
- **Sole misidentified cell-line note (shared w/ Jin-Peng Sun, middle author `5/8`):**
  - `PMC7701510` (`10.1111/jcmm.15975`, *JCMM* 2020): undisclosed hyphenless **`HL7702`** (`HL-7702 / L-02`, HeLa-contaminated, `ICLAC-00575`), matching [Jin-Peng Sun's dossier](../Jin-Peng_Sun_SDU/README.md).
- **Benign exclusions:** `9/10` automated BLAST mismatch candidates excluded as regex label captures or gene aliases (`Adgrv1`, `i cam1`, `Cbl-b`, ChIP/promoter primers); `0` cross-row primer duplicates.

---

## 5. Modality III: Legal OA Image Forensics (`0/45` — `100.0%` CLEAN)

Strictly respecting legal open-access boundaries (`41` AWS S3 `pmc-oa-opendata` PDFs + `4` direct HTTP-200 publisher OA PDFs; `0` paywall/403 bypasses), **`45` harvested OA papers** (**`30` shared w/ Jin-Peng Sun + `15` independent**) yielded **`702` valid indexed panels**:

- **Screening scale:** `18,657` exhaustive intra-paper pairs, `2,000` bounded cross-paper pairs, and **`30/30` rendered diffmap plates visually inspected** (`1.85 MB` total).
- **Verdict:**
  - **Confirmed image fabrication/duplication:** **`0/45`** (`0/30` shared, `0/15` independent).
  - **Conservative image reuse notes:** **`0/45`**.
  - **All `30/30` inspected plates rejected as benign:** `2` publisher logos, `3` bar-chart / cryo-EM workflow & FSC templates, `3` common semi-transparent structural ribbon scaffold layers (`10.1038/s41586-020-03083-w` p26), and `22` distinct Western blot stacks matched on Arial font labels, black box borders, or experimental cohort headers.

---

## 6. Scope, Fairness & Deliverables

All findings rely exclusively on legally accessible public metadata and open-access files (PubMed, Crossref, OpenAlex, PMC JATS XML, and HTTP-200 publisher supplements), enforcing strict homonym purging, fair collaboration stratification, zero PDF/rejected-plate storage in this dossier, and zero personal contact information.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Chinese Dossier:** [README.md](../../具体案例/于晓_山东大学/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/于晓_山东大学/figures/fig1_career_and_audit_profile.png)
- **Collaborator Cross-Reference:** [Jin-Peng Sun (SDU / PKU)](../Jin-Peng_Sun_SDU/README.md)
