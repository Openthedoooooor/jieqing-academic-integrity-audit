**[简体中文](../../具体案例/曹义海_卡罗林斯卡医学院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Yihai Cao (Karolinska Institutet, Stockholm, Sweden): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0003-1308-0065` · **OpenAlex:** `A5073365279` · **Verified Institution:** Karolinska Institutet (Stockholm, Sweden) · **Disambiguated Primary Corpus:** `277` papers (`1997–2026`; `311` homonyms purged incl. `135` *Yang Cao*) · **Last Updated:** 2026-12-24

> **Stark Geographic Attribution Split:** Yihai Cao is an established Sweden-based angiogenesis and metabolism investigator at Karolinska Institutet (Rank 82). The defining empirical pattern of his full-career audit is a sharp divergence by collaboration geography:
> - **`Sweden_EU_only` subset:** Across `143` career papers (Modality I), `53` full-text XMLs (Modality II), and `24` OA image papers (Modality III), there are **`0` confirmed Excel anomalies, `0/53` (`0.0%`) BLAST/ICLAC/math anomalies, and `0/24` (`0.0%`) OA image anomalies**.
> - **`Sweden_China_collab` subset:** Across `108` career papers (Modality I), `91` full-text XMLs (Modality II), and `56` OA image papers (Modality III), **100% of all confirmed anomalies across BOTH Modality I and Modality II occur exclusively in `Sweden_China_collab` papers**. Throughout this dossier, `last/corresponding` and `middle` author roles are strictly separated to preserve fair attribution.

> **At a Glance:** Anchored to **ORCID `0000-0003-1308-0065`** and **OpenAlex `A5073365279`**, with **`311` homonyms and non-matches purged** from `588` raw PubMed candidates (including **`135` papers by Karolinska epidemiologist *Yang Cao***, `1` *Yuli Cao*, `7` other *Y Cao* records, and `168` initial non-matches), Yihai Cao's `277`-paper clean career corpus records **`0` Retractions**, **`0` Expressions of Concern**, and **`9` unique corrected/erratum papers**. In **Modality I (OOXML Source Data Excel forensics, `8` papers / `35` workbooks)**, **`2` priority papers** are confirmed (both `Sweden_China_collab`): *Nature Communications* 2023 (`10.1038/s41467-023-43350-8`, `last/corresponding`) expands from `Fig. 6f` with a **brand-new multi-panel finding across all three IHC panels of `Fig. 5c`**; *Nature Communications* 2025 (`10.1038/s41467-025-60476-z`, `middle 15/17`) re-verifies the `Fig. 6k` Seahorse OCR `12/12` midpoint anomaly. In **Modality II (Primer BLAST + ESM `.docx/.xlsx` + PMC XML, `153` non-errata XMLs, `28` oligo-bearing papers)**, a **brand-new wrong-target primer pair** is confirmed in *Angiogenesis* 2022 (`PMC9519648`, `middle 18/20`, ESM `.docx` `Pecam1 → Pex11a`), alongside **`1` secondary reagent notice** (*Science Advances* 2020 `PMC7141822`, `corresponding_last`, undisclosed HeLa-contaminated `SMMC-7721`); closed-form clinical/ML math and `statcheck` returned **`0/153` errors**. In **Modality III (legal OA/PMC image forensics, `82` papers, `582` figures, `3,515` sub-panels)**, the audit returned **`82/82` (`100.0%`) clean**, with `PMC11982252` (*EMBO Molecular Medicine* 2025) explained as a benign Springer Nature/PMC deposit file overwrite.

![Yihai Cao Full-Career Three-Modality Audit & Geographic Split](fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Geographic Attribution & Official Notice Census

### A. Disambiguation Funnel & Cross-Modality Denominators

Because OpenAlex's `/works` endpoint returned HTTP 429 rate limits on shared IP quota, the corpus was assembled authoritatively via **ORCID `0000-0003-1308-0065` + EuropePMC + PubMed E-utilities + Crossref**. Notably, **Karolinska epidemiologist *Yang Cao* (`135` papers)** represents a major same-institution homonym trap and was completely purged prior to scoring:

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw PubMed candidate records | **`588`** | Pre-disambiguation retrieval |
| Homonyms & non-matches purged | **`311`** | `168` initial non-matches · **`135` *Yang Cao*** (KI epidemiology) · `1` *Yuli Cao* · `7` *Y Cao* (epi/GI/psychiatry) |
| **Clean primary career corpus (`1997–2026`)** | **`277`** | **`170`** with PMCID/OA; **`53`** `10.1038/` Nature Portfolio papers (**`24`** from 2019–2026) |
| **Career collaboration geography (`n = 277`)** | — | **`Sweden_EU_only`: `143` (`51.6%`)** · **`Sweden_China_collab`: `108` (`39.0%`)** · `other_intl`: `26` (`9.4%`) |
| **Career author role (`n = 277`)** | — | `last/corresponding`: `146` (`52.7%`) · `middle`: `119` (`43.0%`) · `co-corresponding`: `12` (`4.3%`) |
| **Modality I: Source Data Excel OOXML** | **`8` papers / `35` workbooks** | `.xlsx`: `34` · `.xls`: `1` · workbooks with comments: `0`; **`2` priority** (both `Sweden_China_collab`), `28` clean, `5` benign explained |
| **Modality II: Seq / XML / Math** | **`153` non-errata XMLs** | `41` official OA ESM files (`10` papers); `28` oligo papers (`398` unique blasted); `Sweden_EU_only`: `53` · `Sweden_China_collab`: `91` |
| **Modality III: Legal OA/PMC Images** | **`82` papers / `3,515` panels** | `582` raw figures; `16` high-res plates inspected visually; **`82/82` (`100.0%`) clean**; `Sweden_EU_only`: `24` · `Sweden_China_collab`: `56` |

### B. Official Notices Census (`0` Retractions / `0` EOCs / `9` Corrected Papers)

Across **`274` Crossref DOIs** and all **`277` PubMed XML** notice fields:

- **Retractions:** **`0`**
- **Expressions of Concern (EOCs):** **`0`**
- **Published Corrections / Errata:** **`9` unique original papers** (`14` unique PMIDs / `24` notice records):
  - **`Sweden_EU_only` (`5`):** `PMID 9486976` (*JCI* 1998, `last/corresponding`), `PMID 12730369` (*PNAS* 2003, `last/corresponding`), `PMID 15192038` (*Circ Res* 2004, `last/corresponding`), `PMID 15488757` (*Cancer Cell* 2004, `last/corresponding`), `PMID 27457520` (*Cancer Res* 2016, `middle`)
  - **`Sweden_China_collab` (`3`):** `PMID 29305395` (*J Exp Med* 2018, `last/corresponding`), `PMID 28622289` (*Cell Death Differ* 2017, `middle`), `PMID 35760869` (*Nat Metab* 2022, `middle`; erratum `PMID 36076077`)
  - **`other_intl` (`1`):** `PMID 24487586` (*J Clin Invest* 2014, `middle`; Dec 2025 erratum `PMID 41321321`)

---

## 2. Modality I: OOXML Source Data Excel Forensics (`2` Priority Findings, Both `Sweden_China_collab`)

Screening `191` candidate OA and Springer Nature papers yielded **`8` papers / `35` workbooks** (`34` `.xlsx`, `1` `.xls`; `0` workbooks containing `xl/comments*.xml`). **`28/35` (`80.0%`)** are clean, **`5/35` (`14.3%`)** are verified benign/explained, and **`2/35` (`5.7%`, across `2` papers)** contain reproducible priority numeric anomalies.

> **Coverage note:** Relatively few pre-2019 `Sweden_EU_only` papers carry mandatory OA Source Data Excel attachments; this career sweep detected `0` confirmed Excel anomalies in the `Sweden_EU_only` subset.

### A. Two Priority Investigation Findings

#### 1. `10.1038/s41467-023-43350-8` (*Nature Communications*, 2023 · `PMID 37993438` / `PMC10665320`)
- **Geography / Author Role:** `Sweden_China_collab` · **`last/corresponding`** · **Live Erratum:** NO
- **Workbook & Formulas:** `41467_2023_43350_MOESM4_ESM.xlsx` (`54` sheets); **`1` workbook-total formula** (`sheet39!A1 = AVERAGE(R15:X15)`), **`0` formulas in `Fig. 5c`, `Fig. 5d`, and `Fig. 6f`**.
- **Re-verified Anomaly (`Fig. 6f`):** `Data3` CA9 hypoxic area (`G6:H13`) tracks `Data2` cleaved-caspase-3+ apoptotic cells (`D6:E13`) via exact 4-decimal fractional offsets (`.8750` in `8/8`; `.1880` in `7/8`).
- **Brand-New Multi-Panel Expansion (`Fig. 5c` — all 3 IHC panels!):**
  - `Data2` Apoptotic Vehicle (`D6:D13`) → Mirabegron (`E6:E13`): **`6/8` exact `.9975` offset** (`7/8` locked to `...975` / `...75`: R6 `-1.0025`, R7–R9 `+0.9975`, R10–R11 `+1.9975`, R12 `+2.8975`).
  - `Data2` Apoptotic Mirabegron (`E6:E13`) → `Data3` CA9 Vehicle (`G6:G13`): **`6/8` exact `.9262` offset** (**`8/8` locked to `...62`**: R7 `+64.9262`, R8 `+56.9262`, R9 `+61.9262`, R10 `+74.9262`, R11 `+64.9262`, R12 `+64.9262`, R6 `+60.7262`, R13 `+76.1562`).
  - `Data3` CA9 Vehicle (`G6:G13`) → Mirabegron (`H6:H13`): **`6/8` exact `.3825` offset** (**`8/8` locked to `...75`**: R7 `-8.6175`, R8 `-0.6175`, R9 `+4.3825`, R10 `-8.6175`, R11 `-18.6175`, R12 `-8.6175`, R6 `-1.4175`, R13 `-10.9575`).
  - `Data1` Ki67 (`A6:A13`, `B6:B13`): Mirabegron shows **`8/8` ending in exact 2-digit suffix `88`** at 6 decimal places; Vehicle shows **`7/8` ending in digit `4`** at 5 decimal places.
- **Supplemental Non-Priority Observation (`Fig. 5d`, `visWAT weight`):** `D6:D13` (Vehicle) has `8/8` ending in `...667` and `E6:E13` (Mirabegron) has `8/8` ending in `...375` (`0` formulas). Because constant mean-shift normalization cannot be excluded without raw balance logs, this observation is kept separate from priority counts.

#### 2. `10.1038/s41467-025-60476-z` (*Nature Communications*, 2025 · `PMID 40473608` / `PMC12141490`)
- **Geography / Author Role:** `Sweden_China_collab` · **`middle` (position `15/17`)** · **Live Erratum:** NO
- **Workbook & Formulas:** `41467_2025_60476_MOESM4_ESM.xlsx` (`88` sheets); **`0` workbook-total formulas**, **`0` formulas in `Fig. 6k`**.
- **Re-verified Anomaly (`Fig. 6k`):** Seahorse XF OCR `AAV-Ucp2` replicate #3 (`H4:H15`) equals the exact arithmetic midpoint `(F + G) / 2` across **`12/12` consecutive timepoints** (`n = 2` inflated to `n = 3`, leaving a characteristic 7th decimal `5` on odd-sum rows).

### B. Benign Explained & Clean Workbooks

| DOI / Journal / Year | Workbooks | Verdict | Notes |
|---|---:|---|---|
| `10.1038/s42255-022-00697-4` (*Nat Metab* 2022) | `9` | **Benign explained** | `31` raw alerts verified as co-housed cage-averaged food intake (`2b`, `EF1b`, `Extended Figure3a`, 2–3 mice/cage) and `0.025 g` discrete pellet-increment traces (`2k`, `EF4h`). |
| `10.1038/s42255-022-00593-x` (*Nat Metab* 2022) | `9` | **Benign explained** | Single `...6667` terminal-digit pattern in `Fig. 2i` reflects mean of 3/6 observations; published Oct 2022 erratum `PMID 36076077`. |
| `10.1038/s41586-022-05030-3` (*Nature* 2022) | `12` | **Clean in sweep** | Reconciled transparently against master ledger below. |
| `10.1038/s41392-026-02952-6` (*STTT* 2026) | `1` | **Clean in sweep** | `MOESM2_ESM.xlsx` (`9` sheets, `0` formulas); **shared with Rank 6 Yuguo Chen — reconciled below**. |
| `10.1038/s41467-020-17525-6` (*Nat Commun* 2020) | `1` | **Clean in sweep** | `MOESM4_ESM.xlsx` (`22` sheets, `0` formulas); reconciled below. |
| `10.1038/s41467-021-21085-8` (*Nat Commun* 2021) | `1` | **Clean** | Legacy `.xls` parsed cleanly with zero anomalies. |

### C. Transparent Reconciliation Against `live_unique_l1_papers_master.csv` & Rank 6 Yuguo Chen

To maintain full transparency across audit streams, all **`5` Yihai Cao papers** recorded in the project master ledger are reconciled below:

| DOI / Journal / Year | Collaboration Link | Automated Career Sweep | Master Ledger Entry & Reconciliation Note |
|---|---|---|---|
| `10.1038/s41467-023-43350-8`<br>*Nat Commun* 2023 | `Sweden_China_collab` (`last/corresponding`) | **Confirmed + Expanded** (`Fig. 6f` + **new `Fig. 5c` all 3 panels**) | **Confirmed by both pipelines and substantially expanded.** |
| `10.1038/s41467-025-60476-z`<br>*Nat Commun* 2025 | `Sweden_China_collab` (`middle 15/17`) | **Confirmed** (`Fig. 6k` `12/12` midpoint) | **Confirmed by both pipelines.** |
| `10.1038/s41392-026-02952-6`<br>*STTT* 2026 | **`Sweden_China_collab` (`last/corresponding`; co-listed with [Yuguo Chen, Qilu Hospital SDU](../Yuguo_Chen_SDU_Qilu/README.md))** | Clean in automated sweep (`MOESM2_ESM.xlsx`, `0` formulas) | **Discrepancy noted transparently:** Master ledger records a `16/16` cross-species copy-paste between `Fig. 1h` (murine SARS-CoV-2 lung CA9 IHC, `A76:B83`: `NI=[0.072..0.096]`, `SARS-CoV-2=[0.905..0.787]`) and `Fig. 6b` (human COVID-19 patient lung tissues CA9 IHC, `B4:C11`). Not triggered by the automated career sweep; retained for cross-link reconciliation with Rank 6 Yuguo Chen. |
| `10.1038/s41586-022-05030-3`<br>*Nature* 2022 | `Sweden_China_collab` (`last/corresponding`; Yuguo Chen Pos `15/16`) | Clean in automated sweep (`12` workbooks) | **Discrepancy noted transparently:** Master ledger records `MOESM10` `ED Fig. 1m` (CRC CD45 4°C, `B4:B12`) copied `9/10` 7-sig-fig values into `ED Fig. 1o` (Fibrosarcoma CD45 4°C), driving `P = 0.0006`. |
| `10.1038/s41467-020-17525-6`<br>*Nat Commun* 2020 | `Sweden_China_collab` (`last/corresponding`) | Clean in automated sweep (`MOESM4_ESM.xlsx`, `0` formulas) | **Discrepancy noted transparently:** Master ledger records `Fig. S1e` (`E0771-FGF-2+` proliferation, `0` formulas) where `VT` Day 2 (`D61:I61`) equals exact `3.1 ×` Day 1 (`D60:I60`, `r = 1.00000000`, residual `0`), and all `54` Day 2–4 values are exact integer multiples of `0.0031`. |

---

## 3. Modality II: Primer / siRNA / sgRNA BLAST & PMC JATS XML Forensics

Across `237` disambiguated EuropePMC works, **`154/154` (`100%`) PMC JATS XMLs** were retrieved (`153` non-errata scanned), plus **`41` official OA ESM files** across `10` papers. Twenty-eight non-errata papers carried oligonucleotides (`436` extracted; **`398` unique sequences blasted** with zebrafish-safe exclusions protecting `21` zebrafish angiogenesis papers):

- **Overall clean rate:** **`151/153` (`98.7%`)** clean in Modality II; **`0/153` closed-form clinical/ML math or `statcheck` errors**; **`0` same-row `F == R` primer pairs**.
- **Geographic split:** **`Sweden_EU_only`: `0/53` (`0.0%`) anomalies**; both confirmed Modality II findings occur exclusively in **`Sweden_China_collab` (`n = 91`)**.

### A. Brand-New Hard Finding: Wrong-Target `Pecam1 → Pex11a` Primer Pair in ESM `.docx` (`1/28` oligo papers)

- **Paper:** *Angiogenesis* (2022) · `PMC9519648` / `PMID 35859222` / `10.1007/s10456-022-09847-4` · *PDGFD switches on stem cell endothelial commitment*
- **Geography / Role:** `Sweden_China_collab` · **`middle` (`18/20`, non-corresponding)** · **Live Status:** Unretracted, no erratum
- **Artifact:** `10456_2022_9847_MOESM1_ESM.docx`, `Table 4, Row 20` (invisible to main-text XML scanners)
- **Evidence:** **Both** primers labeled **`Pecam1` (CD31)** are `0`-mismatch exact hits to mouse **`Pex11a`** (`ENSMUST00000032761`, peroxisomal biogenesis factor 11 alpha), forming a canonical **`118 bp`** amplicon with **no hit to `Pecam1`**:
  - Forward `GACGCCTTCATCCGAGTCG` → `Pex11a` `119–137` (`+`, `0 mm`)
  - Reverse `CGGCCTCTTTGTCAGCTTTAGA` → `Pex11a` `236–215` (`-`, `0 mm`)

### B. Secondary Reagent Notice (Harmonized Tier 2 / `L2`): Undisclosed `SMMC-7721` (`HeLa`)

- **Paper:** *Science Advances* (2020) · `PMC7141822` / `PMID 32284997` / `10.1126/sciadv.aay6825` · *Eradication of tumor growth by delivering novel photothermal selenium-coated tellurium nanoheterojunctions*
- **Geography / Role:** `Sweden_China_collab` · **`corresponding_last` (`22/22*`)** · **Live Status:** Unretracted, no erratum
- **Evidence:** Uses **`SMMC-7721`** (ICLAC v14 Table 1 `"no authentic stock"`, contaminated with **`HeLa`**) as a `"human HCC"` model in vitro (`Fig. 3A`, `Fig. 5A–C`) and in vivo without STR/authentication disclosure. Strictly harmonized as a secondary `L2` notice and excluded from hard data-anomaly totals.

### C. Pending External-DB Verification & False-Positive Exclusions

Eight additional papers with single-primer partial mismatches or Ensembl-subset no-hits are held conservatively pending full-gDNA RefSeq verification (not counted as confirmed findings). Key benign exclusions verified: `3` ICLAC false positives (`DAPT` small-molecule inhibitor ×2; `McCoy’s 5a` culture medium), `2` `MMP9/Mmp9` siRNAs with standard `3'-TT` overhangs (`19-nt` cores exact `0 mm`), and `21` zebrafish papers safely excluded from human/mouse RefSeq mismatch flags.

---

## 4. Modality III: Legal OA/PMC Image Forensics (`82/82 = 100.0%` Clean)

Using strictly legal NCBI PMC OA S3 access across `154` attempted PMCIDs, **`82` papers** were harvested and audited (`75` original research + `7` reviews with figures; `Sweden_China_collab`: `56`, `Sweden_EU_only`: `24`, `other_intl`: `1`, `China_no_Sweden_listed`: `1`), covering **`582` raw figures** and **`3,515` sub-panels**:

- **Cross-paper CV screening:** `925` candidate pairs checked (`dhash` + flip/rotation + cosine `>= 0.87` + ORB/RANSAC + NCC) → **`0` hits**.
- **Intra-paper CV & high-resolution visual verification:** After deduplicating publisher `_lrg`/S3 mirrors, `215` candidate alerts across `32` papers were triaged, and **`16` rendered evidence plates** across `11` unique papers were visually inspected at high resolution. Result: **`0` confirmed image duplications or manipulations (`82/82 = 100.0%` clean)**.
- **Benign Publisher Deposit Overwrite (`PMC11982252`):** *EMBO Molecular Medicine* 2025 (`10.1038/s44321-025-00210-w`, `Sweden_EU_only`, `middle`) contains byte-for-byte identical JPEGs deposited by Springer Nature/PMC under distinct XML captions (`Fig1_HTML.jpg` and `Fig2_HTML.jpg`, both `122,740 bytes`, for `Figure EV1` vs `Figure 1`; `Fig4_HTML.jpg` and `Fig7_HTML.jpg`, both `197,762 bytes`, for `Figure EV2` vs `Figure 4`). This is a publisher/repository deposit overwrite, **not** author misconduct. All other inspected plates were duplicate S3 filenames, distinct zebrafish embryos, chart/axis templates, scRNA-seq t-SNE recolorings, or single-channel vs merged fluorescence views.

---

## 5. Scope, Fairness & Deliverables

All evidence derives exclusively from legally accessible public records and Open Access files (ORCID, OpenAlex, Crossref, PubMed, EuropePMC, NCBI RefSeq, and legal OA/PMC Source Data, ESM documents, and figures). Without lab notebooks, raw instrument files, and author responses, reproducible numeric and sequence anomalies establish **investigation priority tiers**, not final conclusions of intent. No raw PDFs, rejected plates, internal paths, or personal contact details are included.

- **Chart:** [fig1_career_and_audit_profile_en.png](fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary, zero CJK characters)
- **Cross-Linked Collaborator:** [Yuguo Chen (Qilu Hospital, Shandong University — Rank 6)](../Yuguo_Chen_SDU_Qilu/README.md) (shared *STTT* 2026 `10.1038/s41392-026-02952-6`)
- **Chinese Dossier:** [README.md](../../具体案例/曹义海_卡罗林斯卡医学院/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/曹义海_卡罗林斯卡医学院/fig1_career_and_audit_profile.png)
