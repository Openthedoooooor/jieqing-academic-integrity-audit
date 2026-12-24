**[简体中文](../../具体案例/邓旭亮_北京大学口腔医学院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Xuliang Deng (School & Hospital of Stomatology, Peking University): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0003-1838-6274` · **OpenAlex:** `A5083899273` · **Verified Institution:** School & Hospital of Stomatology, Peking University (Beijing, China) · **Disambiguated Primary Corpus:** `331` retained papers (`19` homonyms purged; `4` standalone notice records separated) · **Last Updated:** 2026-12-24

> **At a Glance:** Anchored to **ORCID `0000-0003-1838-6274`** and **OpenAlex `A5083899273`** with **`19` homonyms purged**, Xuliang Deng's disambiguated career bibliography (`n = 331` papers) records **`0` Retractions**, **`0` Expressions of Concern (EOCs)**, and **`6` papers with official Errata or Author Corrections** (`10` total notice records). Cross-referencing against our finalized dossier for [R22 Lili Chen (Union Hospital, Tongji Medical College, HUST)](../Lili_Chen_Wuhan_Union_HUST/README.md) confirms **`21` shared collaborative papers**, including the joint *Nature Communications* 2023 seed (`10.1038/s41467-023-39744-3`). Across three legally open-access forensic modalities, findings diverge sharply by evidence type: **(1) Source Data Excel forensics:** **`2/8` (`25.0%`)** audited OA papers (`36` valid `.xlsx` workbooks) exhibit formula-free (`<f>=0`) machine-precision constant-ratio scaling and multi-sheet decimal shifts—both re-verifying known seeds—while **`6/8` (`75.0%`, including *Nature* 2024) are verified clean controls (`0/6` new non-seed anomalies)**; **(2) Oligo / primer & XML forensics:** across `84` full-body JATS XMLs and `11` downloaded OA supplements (`21` papers with oligos, `357` instances), this sweep uncovered **one net-new, corresponding-last-author *Advanced Science* 2021 wrong-gene primer (`PMC8132063`, `10.1002/advs.202004000`)** where a declared `BMP2` reverse primer instead matches `COL1A1` with an extra 4-nt 3' tail, alongside `1` conservatively excluded `GAPDH` discrepancy (warranting corrigendum) and `1` benign table row-label shift; transparently, the master-ledger BLAST seed `10.1038/s41392-026-02912-0` (*STTT* 2026) returned clean in the XML-only pass because the flagged `TNF-α → Bax` primers appear outside the subset of ESM files fetched in that run; **(3) Cell lines, math & legal OA images:** **`0/84`** misidentified ICLAC v14 cell lines, **`0/82`** closed-form math/statcheck errors, and **`0/85` (`100.0%` clean)** legal OA image anomalies across `47/47` visually inspected plates.

![Xuliang Deng Full-Career Three-Modality Integrity Audit](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Co-Authorship Cross-Link & Official Notice Census

### A. Disambiguation Funnel & Authorship Role Breakdown

Because OpenAlex `/works` filter queries were rate-limited or returned empty responses during this session, corpus assembly combined **ORCID Public API (`259` records)**, **EuropePMC (`164/210/175`)**, **PubMed E-utilities (`188` union / `241` XML records)**, and **Crossref pass-2 resolution (`267` resolved, `16` non-Crossref CNKI 404s, `0` errors)**:

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw unique candidate records | **`354`** | Union of ORCID + EuropePMC + PubMed |
| Homonyms / noise purged | **`19`** | Strict ORCID & PKU Stomatology affiliation filter |
| Standalone notice records separated | **`4`** | Excluded from original research paper denominator |
| **Retained primary career corpus (`N`)** | **`331`** | All `3` known seed DOIs confirmed inside corpus |
| — Corresponding last author (`corresponding_last`) | `25` | Primary lab leadership role |
| — Other corresponding (`corresponding`) | `13` | Co-corresponding role |
| — Last non-corresponding (`last_non_corr`) | `79` | Senior non-corresponding position |
| — First author (`first`) | `6` | Early or lead-author papers |
| — Middle author (`middle`) | `208` | Collaborative multi-group papers |
| **Shared papers with [R22 Lili Chen](../Lili_Chen_Wuhan_Union_HUST/README.md)** | **`21`** | Includes `10.1038/s41467-023-39744-3`, `10.1038/s41392-025-02251-6`, `10.1002/advs.78628`, etc. |

> **Per-modality denominator transparency:** Because each modality executed independently under varying remote API limits, the oligo/XML pipeline independently pinned **`211`** verified works (`2005–2026`; `92` with PMCID; **`84`** full-body JATS XMLs fetched, `8` unavailable), and the legal OA image pipeline pinned **`218`** EuropePMC/ORCID works (`2006–2026`; `13` homonyms rejected; `93` PMCIDs probed legally; **`85`** harvested OA with **`3,781`** atomic sub-panels). All denominators are reported separately without conflation.

### B. Cross-Case Link: `21` Shared Papers with R22 Lili Chen

Cross-referencing with **[Lili Chen (Union Hospital, Tongji Medical College, HUST; Rank #22)](../Lili_Chen_Wuhan_Union_HUST/README.md)** identifies **`21` overlapping publications**—including *Nature Communications* 2023 (`10.1038/s41467-023-39744-3`), *Signal Transduction and Targeted Therapy* 2025 (`10.1038/s41392-025-02251-6`), *Advanced Materials* 2023 (`10.1002/adma.202306292`), and *Bioactive Materials* 2024 (`10.1016/j.bioactmat.2024.05.016`). The shared Source Data Excel anomaly in `10.1038/s41467-023-39744-3` is independently verified in Section 2 below and bidirectionally cross-linked between both dossiers.

### C. Official Notice Census (`0` Retractions / `0` EOCs / `6` Papers with Corrections)

Across all `331` papers, Crossref and PubMed returned **`0` Retractions**, **`0` Expressions of Concern**, and **`6` papers with Errata or Author Corrections** (`10` total notice records including `4` standalone records separated from the research corpus):

| Year | Journal | Parent Paper DOI | Notice / Erratum DOI (PMID) | Type |
|---|---|---|---|---|
| 2026 | *Bioactive Materials* | `10.1016/j.bioactmat.2025.12.057` | `10.1016/j.bioactmat.2026.05.006` (`42164999`) | PubMed `ErratumIn` |
| 2022 | *J. Mater. Chem. B* | `10.1039/d2tb02054h` | `10.1039/d3tb90039h` (`36891875`) | Published Correction |
| 2021 | *Bioactive Materials* | `10.1016/j.bioactmat.2020.12.020` | `10.1016/j.bioactmat.2026.07.036` (`42620859`) | PubMed `ErratumIn` |
| 2015 | *Tissue Eng. Part A* | `10.1089/ten.tea.2014.0395` | `10.1089/ten.tea.2014.0395.correction` (`29676959`) | Published Correction |
| 2013 | *Biomaterials* | `10.1016/j.biomaterials.2013.08.024` | `10.1016/j.biomaterials.2018.04.018` (`29665502`) | Corrigendum |
| 2011 | *Biomedical Materials* | `10.1088/1748-6041/6/5/055008` | `10.1088/1748-605X/abab48` (`35067485`) | Published Erratum |

---

## 2. Modality I: Legal OA Source Data Excel & Raw OOXML Forensics (`2/8 = 25.0%`)

Probing **`231` OA publisher and PMC targets** yielded **`8` papers with `36` legally harvested valid `.xlsx` workbooks** (`11` HTML challenge stubs excluded). Direct `xl/worksheets/*.xml` inspection verified **`<f>=0` (zero formulas)** in all affected datasets: **`2/8` (`25.0%`) known seeds were re-verified, `0/6` non-seed OA papers showed new anomalies, and `6/8` (`75.0%`) are verified clean controls.**

### A. Two Re-Verified Formula-Free Source Data Anomalies

1. ***Nature Communications* 2023 (`10.1038/s41467-023-39744-3`, `PMC10333320`, shared w/ [R22 Lili Chen](../Lili_Chen_Wuhan_Union_HUST/README.md))**
   - **Workbook:** `41467_2023_39744_MOESM4_ESM.xlsx` (`total_<f>=0`, `comment_files=0`; `core.xml` `lastModifiedBy` recorded as a Chinese-character handle, `modified`: `2023-03-11T01:53:47Z`).
   - **Sheet & assay:** `Fig. S10d` (`ALRS-21d-Absorbance at 562 nm (8 groups)`, `n = 9`).
   - **Machine-precision constant-ratio scaling:**
     - `PVDF-M` (`R10:C2–C10`) `= 0.9423 × CCM-M` (`R9:C2–C10`), **max relative error $1.18 \times 10^{-16}$** (plotted in Panel D above).
     - `PVDF` (`R14:C2–C10`) `= 0.9744 × PVDF-M` (`R10:C2–C10`), **max relative error $2.28 \times 10^{-16}$**.
     - `PVDF` (`R14:C2–C10`) `= 0.91817712 × CCM-M` (`R9:C2–C10`), **max relative error $1.21 \times 10^{-16}$** ($0.9423 \times 0.9744 = 0.91817712$ stored verbatim to 12 hardcoded decimal digits).
   - **Verbatim sample values:** `CCM-M`: `[0.1943, 0.1946, 0.1949, 0.1957, 0.2030, 0.2021, 0.1853, 0.1863, 0.1854]`; `PVDF-M`: `[0.18308889, 0.18337158, 0.18365427, 0.18440811, 0.1912869, 0.19043883, 0.17460819, 0.17555049, 0.17470242]`.

2. ***Nature Communications* 2024 (`10.1038/s41467-024-54576-5`, `PMC11585591`)**
   - **Workbook:** `41467_2024_54576_MOESM4_ESM.xlsx` (`total_<f>=0`, `comment_files=0`; `core.xml` `lastModifiedBy`: `Junfeng Lu`, `modified`: `2024-10-31T07:27:00Z`).
   - **Multi-sheet constant-ratio scaling (`contact depth (nm)`, `n = 12`):** `Fig.2a` (`C2:R4–R15`) scales rigidly into three separate tip diameters in `Supplementary Fig. 12a-b`:
     - `tip-200nm` (`C7:R4–R15`): `k = 0.85207349`, max relative error $3.44 \times 10^{-8}$.
     - `tip-500nm` (`C10:R4–R15`): `k = 0.77054805`, max relative error $4.40 \times 10^{-8}$.
     - `tip-1um` (`C13:R4–R15`): `k = 0.69739481`, max relative error $3.68 \times 10^{-8}$.
   - **Exact `1.0×` reuse & hardness decimal shifts:** `contact depth (nm)` is reused identically across `Fig.2a–d`, `Supp. Fig. 9b–d`, `Supp. Fig. 11a–b`, and `Supp. Fig. 12a–b`. In addition, `hardness (GPa)` (`n = 12`) in `Supplementary Fig. 12a-b` displays exact decimal shifts and shared trailing digits across four independent nanoindenter tips (e.g., `R4`: `3.81044` vs `3.49044`, `-0.32000`; `R5`: `3.9364` vs `3.3364`, `-0.6000`; `R13`: `3.92934` vs `3.47934`, `-0.45000`; `R14`: `3.97146` vs `3.39146`, `-0.58000`; `R15`: `3.82178` vs `3.56178`, `-0.26000`; all four `R11` entries end in `...79`).

### B. Clean Controls (`6/8` Papers, `34/36` Workbooks)

- `10.1038/s41586-024-08067-8` (*Nature* 2024, `1` xlsx, `<f>=0`) — Clean
- `10.1038/s41467-025-68038-z` (*Nature Communications* 2026, `1` xlsx, `<f>=0`) — Clean
- `10.1038/s41467-025-56858-y` (*Nature Communications* 2025, `2` xlsx, `<f>=0`) — Clean (one raw hit ruled out as benign evenly spaced `Time (min)` axis `[1.31, 7.77, 14.23, 20.79, 27.25, 33.71]` shared between `Fig. 6` and `Extended Data Fig. 8`)
- `10.1038/s41413-024-00325-9` (*Bone Research* 2024, `2` xlsx, `<f>=0`) — Clean
- `10.1038/s41467-022-32132-3` (*Nature Communications* 2022, `23` xlsx, `<f>=0`) — Clean
- `10.1038/s41467-022-34885-3` (*Nature Communications* 2022, `5` xlsx, `<f>=0`) — Clean

---

## 3. Modality II: Oligo BLAST, Seed Reconciliation, ICLAC v14 & Closed-Form Math

Across **`84` full-body PMC JATS XMLs** and **`11` downloaded OA supplements** (`40` ESM candidates discovered), **`21` papers** yielded **`357` oligo instances** (`xml_table`: `168`, `xml_text`: `61`, `esm_xlsx`: `84`, `esm_docx`: `44`; `311` unique XML/XLSX sequences), checked against local human/mouse transcripts plus **NCBI `refseq_rna` QBLAST (including rat)**.

### A. Net-New Discovery: Wrong-Gene Primer (`corresponding_last`)

- **Paper:** *Advanced Science* (2021), DOI `10.1002/advs.202004000` (`PMC8132063`) — *"The Dynamic Counterbalance of RAC1-YAP/OB-Cadherin Coordinates Tissue Spreading with Stem Cell Fate Patterning"*
- **Author Role:** **Corresponding Last Author** (`9/9`, co-corresponding with Yan Wei `8/9`).
- **Location:** `Table 1` (column header mislabeled `"Reward sequence"`).
- **Declared Gene:** `BMP2`
  - Forward primer `AACAATGGCATGATTAGTGG` (`20 nt`): exact `20/20` match to `NM_001200` (*Homo sapiens* `BMP2`) on the **minus** strand ($E = 0.0384$).
  - **Reverse primer `CAGACGGGAGTTTCTCCTCGGACGT` (`25 nt`):** matches **`COL1A1`** (`NM_000088` human / `NM_007742` mouse) at **`21/25`** (**exact `21/21` contiguous prefix `q=1–21`, plus strand, $E = 0.0110$**) with an extra 4-nt 3' tail `ACGT`, and **zero significant hits to `BMP2`** in human, mouse, or rat RefSeq RNA.
- **Verdict:** Confirmed **wrong-gene primer sequence** (cannot amplify `BMP2` as published).

### B. Conservatively Classified Secondary Sequence Findings (Non-Severe)

1. **Unverified `GAPDH` housekeeping discrepancy (`PMC8655180`, warrants corrigendum)**
   - *Advanced Science* (2021), DOI `10.1002/advs.202101562`, **corresponding last author (`13/13`**, co-corresponding with Bin Xia `12/13`). `GAPDH` F (`CCTCGTCCCGTAGACAATG`, `19 nt`) hits mouse `Gapdh` (`NM_001289726`) at `17/19` (`q=1–17` plus, $E = 1.63$, consistent with a 2-nt 3' truncation/typo); `GAPDH` R (`TGAGGTCGAAGGGGTCGT`, `18 nt`) has zero significant hits to human/mouse/rat `GAPDH` (best HMR hit `16/18` rat `Speg`, $E = 5.69$). Conservatively excluded from wrong-species counts because internal transcription typo/truncation cannot be ruled out.
2. **Non-fabricated formatting / row-label shift (`PMC7255019`)**
   - *Theranostics* (2020), DOI `10.7150/thno.44113`, **middle author (`5/11`**; co-corresponding: E Xiao, Yi Zhang). In `Table 1`, label `m-TRPM4` shifted one row up onto `m-C1GalT1` Reverse (`25/26` minus mouse `C1galt1` `NM_052993`, $E = 0.00090$), while true `m-TRPM4` F (`21/21`) and R (`20/20` minus mouse `Trpm4` `NM_175130`) sit directly below with blank gene cells.

### C. Seed Reconciliation (Transparent Report of *STTT* 2026 Coverage Gap)

| Seed DOI | PMCID | Master Ledger Status | Modality II XML/ESM Result | Reconciliation Note |
|---|---|---|---|---|
| `10.1038/s41392-026-02912-0` (*STTT* 2026) | `PMC13429629` | BLAST seed: declared `TNF-α` F/R match rat/mouse `Bax` (`23/23` & `24/24`, 541 bp amplicon, 9–10 mismatches to `TNF-α`) | Clean in JATS XML (`0` hits) | Modality II discovered `40` ESM candidates but downloaded/scanned `11`; the flagged primers likely reside in an unfetched supplement. Both records are reported side by side transparently. |
| `10.1038/s41467-023-39744-3` (*Nat Commun* 2023, w/ R22 Chen) | `PMC10333320` | Source Data Excel anomaly (Section 2) | Clean (rat `Gapdh` R `21/21` `NM_017008` & `Sp7` R `22/22` via QBLAST) | Consistent across modalities |
| `10.1038/s41467-024-54576-5` (*Nat Commun* 2024) | `PMC11585591` | Source Data Excel anomaly (Section 2) | Clean | Consistent across modalities |

### D. Cell Lines, Closed-Form Math & Ruled-Out Candidates

- **ICLAC v14 Table-1 (`84` XMLs):** `14/14` raw hits ruled out → **`0` confirmed misidentified cell-line hits** (`11× YAP` Hippo-pathway protein, `1× CMP` common myeloid progenitors, `1× HEK` authentic HEK 293T, `1× HCE` in References title).
- **Closed-form math & `statcheck` (`82` XMLs, `scipy=True`):** **`0` errors** (`stats_checked=0`, `ratios_checked=6` with valid CIs, `pcts_checked=0`).
- **Notable benign oligo rulings:** `PMC13351030` (`41368_2026_451_MOESM1_ESM.docx`) `44/44` exact human/mouse matches; `PMC11003965` and `PMC11107107` shRNA 21-nt stems match `EFNB2` and `HTRA3`; `PMC4466496` `BMP-2 F` (`20/21` single-nt mismatch) and `PMC8132063` `YAP F` (`21/21` rat `Yap1`) confirmed benign.

---

## 4. Modality III: Legal OA Image Forensics (`0/85 = 100.0%` Clean)

Strictly harvested from legal Open Access sources (`AWS S3 pmc-oa-opendata` public bucket; **zero** paywall, HTTP-403, or anti-bot bypasses):

| Metric | Count |
|---|---:|
| Unique PMCID papers probed legally | **`93`** |
| Legal OA papers harvested | **`85`** (`80` via S3 native figures, `534` files; `5` via S3 PDF; `8` skipped — no OA media) |
| Atomic sub-panels extracted (continuous-tone) | **`3,781`** (`2,553` continuous-tone; `3,766` with RootSIFT) |
| Intra-paper pairs / Cross-paper BoVW top-K pairs | **`57,842`** (`1,157` high-conf.) / **`4,000`** (`54` high-conf.) |
| Publisher `_OC`/`_PB` dual-rendition pairs filtered | `31` (Taylor & Francis Online Color vs. Print B/W) |
| High-resolution Inferno diffmap plates inspected | **`47 / 47` (`4.55 MB`)** |
| **Confirmed intra-paper / cross-paper / splice / unresolved** | **`0` / `0` / `0` / `0` (`100.0%` clean)** |

Visual inspection of all `47` rendered plates confirmed zero biological duplications or splices: `1` exact SHA-256 match (`PMC12381715`) is a benign ACS TOC/graphical-abstract duplicate upload; all `14/14` cross-paper top hits are false positives driven by standard GSEA enrichment templates (`8`) or dark-background fluorescence grid borders (`6`); and the remaining `32` intra-paper and rotation/flip candidates represent graphical abstracts matching main schemes, single-channel vs. merged RGB+DAPI overlays, circular microscope eyepiece vignettes with distinct scale bars (`20/40/100 µm`), and distinct time-point or thermal imaging fields.

---

## 5. Scope, Fairness & Deliverables

All findings derive exclusively from legally accessible public records and Open Access files (ORCID, OpenAlex, Crossref, PubMed, NCBI OA / QBLAST, AWS S3 `pmc-oa-opendata`, and HTTP-200 publisher OA supplements), with zero paywall bypasses, explicit separation of corresponding/last versus middle-author roles, transparent reporting of per-modality denominators and the *STTT* 2026 ESM coverage gap, and zero personal contact information or raw PDFs.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary, pure English)
- **Chinese Dossier:** [README.md](../../具体案例/邓旭亮_北京大学口腔医学院/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/邓旭亮_北京大学口腔医学院/figures/fig1_career_and_audit_profile.png)
- **Cross-Linked Case:** [R22 Lili Chen (Union Hospital, Tongji Medical College, HUST)](../Lili_Chen_Wuhan_Union_HUST/README.md) (`21` shared papers)
