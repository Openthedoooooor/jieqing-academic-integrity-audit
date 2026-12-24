**[简体中文](../../具体案例/张玉峰_武汉大学口腔医院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Yufeng Zhang (School & Hospital of Stomatology, Wuhan University): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0001-8702-5291` · **OpenAlex:** `A5080798239`, `A5100459676` (heavily conflated), `A5121073998`, `A5130817637`, `A5137660780` · **Verified Institution:** School & Hospital of Stomatology, Wuhan University (`ROR: 033vjfk17`) · **Disambiguated Primary Corpus:** `341` papers (`2006–2026`, `266` homonyms purged; `146` last-author and `155` corresponding-author roles) · **Last Updated:** 2026-12-24

> **At a Glance:** After strictly purging `266` homonym records—including namesakes in **three separate Wuhan University departments** outside Stomatology—Yufeng Zhang's true career bibliography (`n = 341` papers, `2006–2026`) records **`0` Retractions, `0` Expressions of Concern (EOCs), `0` publisher removals**, and **`22` original papers with published Corrections/Errata** (`79` deduplicated notice rows, plus `14` standalone notice DOIs separated to prevent double-counting). Across three legally open-access forensic modalities, the standout recurring issue sits in **primer and sequence verification**: across `91` legal OA PMC JATS XML full texts (`16` genuine WHU Stomatology oligo-bearing papers, `163/163` unique sequences resolved via NCBI RefSeq RNA QBLAST), **`5` unretracted papers carry severe primer-target defects** (`3` prior seeds re-verified + **`2` net-new discoveries**; **`4` last-author and `1` first-author**), spanning **`2015–2026`**. Highlights include verbatim cross-paper reuse of an invalid `Gapdh` pair between *Int J Oral Sci* `2023` and `2024`, a bonus newly noted fourth broken pair (`Alp R → Gfap`) in the `2023` table, and a net-new `2018` *Stem Cells Int* paper whose claimed human **`IL-1α`** primers form a 109 bp valid amplicon of **mouse `Il1rn` (the IL-1 receptor antagonist—opposite biological function AND wrong species)**. Meanwhile, `86/91 (94.5%)` OA XML papers are free of severe sequence defects, **`0/91 (100.0% clean)`** show misidentified cell lines (`ICLAC v14`), and **`0/91 (100.0% clean)`** show closed-form `OR/HR/RR` clinical table math errors. In **Source Data Excel** (`3` audited papers / `76` sheets), **`1/3`** carries a severe numerical anomaly (`10.1038/s41467-020-18267-1`, *Nature Communications* `2020`, last+corresponding, legacy BIFF8 `.xls`: `ATP-Supplementary Fig. 9b`, **`36/36` cells** decimal-tail-locked per group to identical 6–7 decimal mantissas with exact `0.005`/`0.010` steps), alongside **`1/1` clean non-seed Excel control** (*Nature Communications* `2019`, `34` sheets clean) and `1` non-numeric MaxQuant proteomics ID table (*IJOS* `2026`). In **legal OA image forensics** (`64` harvested OA papers / `62` with `1,811` RootSIFT panels / `16/16` curated plates visually inspected), **`0/62 (100.0% clean)`** show unacknowledged image duplications (with `3` benign review-article reproductions in a `2025` *Periodontology 2000* review explicitly noted).

![Yufeng Zhang Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Homonym Removal & Official Notice Census

"Yufeng Zhang" is a high-frequency name. OpenAlex profile `A5100459676` (`559` raw works) heavily conflates unrelated researchers—including **three distinct homonyms inside Wuhan University alone**:
1. School of Information Management / Center of Studies of Information Resources (IEEE/LNCS information science papers);
2. Zhongnan Hospital of Wuhan University, Department of Spine Surgery & Musculoskeletal Tumor (carrying conflicting ORCID `0000-0003-3610-5229`);
3. Zhongnan Hospital Department of Infectious Diseases & College of Life Sciences / State Key Laboratory of Virology.

Cross-checking **ORCID Public API, OpenAlex, PubMed, and Crossref** under strict multi-signal affiliation and identifier gates isolates the single researcher at the School & Hospital of Stomatology, Wuhan University.

### A. Disambiguation Funnel & Authorship Breakdown

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw candidates (ORCID API + OpenAlex + PubMed) | `607` | Merged multi-database pool prior to homonym stripping |
| Purged homonyms | `266` | `223` non-WHU homonyms, `21` non-Stomatology WHU/external homonyms, `8` domain mismatches, `6` no Stomatology domain, `4` non-Stomatology affiliations, `3` conflicting ORCID (`0000-0003-3610-5229`), `1` name mismatch |
| **True career corpus (`2006–2026`)** | **`341`** | `204` WHU Stomatology affiliation, `102` PubMed exact ORCID, `25` OpenAlex exact ORCID domain, `4` retained seed papers, `4` ORCID Public API, `2` Stomatology affiliation (no competing university) |
| — First author (`first`) | **`29`** | `8.5%` of primary corpus |
| — Last author (`last`) | **`146`** | `42.8%` of primary corpus (overlaps with corresponding role) |
| — Corresponding author (`corresponding`) | **`155`** | `45.5%` of primary corpus |
| — Priority seed papers retained | **`4 / 4`** | `100%` retained and independently re-verified |

### B. Official Notice Census (Crossref + PubMed)

| Notice Category | Count | Details |
|---|---:|---|
| Crossref checked / resolved | `337` / `292` | Paired with `303` PubMed records checked |
| **Official Retractions** | **`0`** | — |
| **Expressions of Concern (EOCs)** | **`0`** | — |
| **Publisher Removals** | **`0`** | — |
| **Original papers with Corrections / Errata** | **`22`** | Plus `14` standalone correction-notice DOIs segregated to avoid double-counting (`79` total deduplicated notice rows) |

> **Cross-modal status:** All **`5` severe primer-defect papers** and the **`1` severe Source Data Excel paper** (`6` core priority papers total) remain **unretracted** with zero EOCs or errata. The only notice attached to a secondary finding is the `2026` Erratum (`10.3390/ijms27209019`, PMID `42902509`) on middle-author paralog note `PMC5343867`.

---

## 2. Modality I: Legal OA Primer / Sequence BLAST & PMC JATS XML Forensics

A total of **`91/94` valid legal OA PMC JATS XML full texts** (`2012–2026`, `0` parse errors) were harvested. After excluding `15` OpenAlex-merged non-WHU/non-Stomatology homonym XMLs, **`16` genuine WHU Stomatology oligo-bearing papers** (`197` oligo entries, **`163/163` unique sequences**) were resolved against NCBI RefSeq RNA via batched QBLAST.

### A. Confirmed Unretracted Severe Sequence-Defect Papers (`5` Papers: `3` Re-Verified + `2` Net-New)

| # | Provenance / Year | Journal & Identifiers | Role | Claimed Target → Actual RefSeq RNA Match (QBLAST) | Live Status |
|---:|---|---|---|---|---|
| 1 | Seed re-verified · `2023` | *Int J Oral Sci*<br>`PMC10192316` · `10.1038/s41368-023-00225-4` | **Last+Corr** | **4 of 7 Table 1 pairs broken:**<br>• `Runx2` F/R → mouse **`Tnf`** (`24/24` & `19/19`, divergent `-5 bp`)<br>• `Col1` F/R → **human `SP7`** (`148 bp` cross-species amplicon)<br>• `Gapdh` F/R → zero mouse/human `Gapdh` match (**reused verbatim in `2024`**)<br>• **Bonus newly noted in same table:** `Alp` R → mouse **`Gfap`** (`20/20`), `Alp` F invalid | **Unretracted**<br>No notice |
| 2 | Seed re-verified · `2024` | *Int J Oral Sci*<br>`PMC10902347` · `10.1038/s41368-023-00270-z` | **Last+Corr** | • **`Igf1` F == R** (`TAGCCACTCCTTCTGTGACTCTAAC`), verbatim copy-paste of `Gapdh` R from the same table; zero `Igf1` match<br>• `Gapdh` F/R reused verbatim from `PMC10192316` (`2023`) | **Unretracted**<br>No notice |
| 3 | Seed re-verified · `2026` | *Int J Oral Sci*<br>`PMC13187029` · `10.1038/s41368-026-00443-6` | **Last+Corr** | • `Runx2` F/R (`CACCACGAGATCACATGCTCT` / `GGATGTTGTAGCACTTGGCTT`) → mouse **`Ifitm5`** (`NM_053088`, `21/21` & `21/21`, **`168 bp` amplicon**); `Runx2` R overlaps adjacent `Ifitm5` R by `17 nt` | **Unretracted**<br>No notice |
| 4 | **Net-New #1**<br>`2018` | *Stem Cells Int*<br>`PMC6136473` · `10.1155/2018/6310560` | **Last** | • **`IL-1α` F/R** (`CTCCAGCTGGAGGAAGTTAAC` / `CTGACTCAAAGCTGGTGGTG`) → mouse **`Il1rn` (IL-1 receptor antagonist, `NM_001039701`, `109 bp` valid amplicon)** — **opposite biological function AND wrong species**<br>• Table labels every row `Homo sapiens` despite mixing `4` human (`RUNX2`, `OCN`, `CD206`, `ARG1`) and `6` mouse (`IL-10`, `IL-1α`/`Il1rn`, `TNF-α`, `IFN-γ`, `OSX`, `GAPDH`) pairs | **Unretracted**<br>No notice |
| 5 | **Net-New #2**<br>`2015` | *BMC Oral Health*<br>`PMC4696268` · `10.1186/s12903-015-0154-z` | **First** | • `RUNX2` F (`GTGTTCCCTACTCAGCCGTC`) → mouse **`Col1a1`** (`NM_007742`, `20/20`, `0 mm`)<br>• `RUNX2` R (`GAGGCCTCGGTCCACATTAG`) → zero `Runx2` match (best hit `Hivep3`, `17/20`); remaining `4` pairs are clean | **Unretracted**<br>No notice |

### B. Conservative Secondary Isoform / Paralog Notes (`2` Papers)

| Year | Journal & Identifiers | Role | Finding | Notice Status |
|---|---|---|---|---|
| `2022` | *Fundam Res*<br>`PMC11197745` · `10.1016/j.fmre.2021.08.003` | Last | `hALP` F/R amplify human placental/germ-cell isozymes **`ALPP`/`ALPG`** (`129 bp`) rather than bone-specific `ALPL` | Unretracted, no notice |
| `2017` | *Int J Mol Sci*<br>`PMC5343867` · `10.3390/ijms18020331` | Middle | `hCOL1a1` F/R amplify human **`COL1A2`** (`NM_000089`, `77 bp`) rather than `COL1A1` | **2026 Erratum** (`10.3390/ijms27209019`) |

### C. Negative Screens & Clean Denominators

- **Overall OA XML clean rate:** **`86/91` (`94.5%`)** free of severe sequence defects; **`11/16` (`68.8%`)** of genuine WHU Stomatology oligo-bearing papers free of severe defects (`9/16 = 56.3%` free of both severe and secondary notes).
- **`ICLAC v14` Table-1 body scan:** `459` entries / `363` alias patterns across `91` XMLs → all `20` raw automated hits acquitted as benign false positives (`ACN` = acetonitrile, `KB/kb/kB` = kilobase/kilobyte/NF-kB, `AO` = acridine orange, `183/222` = citation numbers). **`0/91` (`100.0%` clean).**
- **Closed-form `OR/HR/RR` table math:** **`0/91` (`100.0%` clean).**
- **Cross-modality control:** Excel-track seed `PMC7479592` (`10.1038/s41467-020-18267-1`) is **clean** on the oligo/XML modality (`Osx` → mouse `Sp7`, `Col1a` → mouse `Col1a1`).

---

## 3. Modality II: Legal OA Source Data Excel Forensics (`3` Audited Papers / `76` Sheets)

Probing `152` open-access targets yielded **`3` papers with Excel workbooks** (`2` `.xlsx` + `1` `.xls`, **`76` total sheets**), plus `1` excluded non-Excel ZIP archive containing only `3` TIFF figures (`10.1186/s12903-020-01299-w`).

### A. Confirmed Severe Anomaly (`1/3`): *Nature Communications* `2020` (`10.1038/s41467-020-18267-1`)

- **Role & File:** Last & corresponding author (`9/9`); `41467_2020_18267_MOESM3_ESM.xls` (legacy BIFF8 `.xls`, **`41` sheets**, parsed via `xlrd 2.0.2`; **unretracted, no correction**).
- **Primary Verbatim Finding — Sheet `ATP-Supplementary Fig. 9b` (`B2:M4`, `36/36` numeric cells):**
  All **four independent treatment groups** (`PBS`, `TiO2/GDY`, `PBS+UV`, `TiO2/GDY+UV`) × `3` timepoints (`0min`, `30min`, `60min`) × `3` replicates (`n = 3`) are **decimal-tail-locked per group to identical 6–7 decimal mantissas**, differing strictly by exact **`0.005` or `0.010` steps** (with one `-0.004` offset at `M2`):

| Group (Range) | Locked Mantissa Tail | `0 min` (Rep 1 / 2 / 3) | `30 min` (Rep 1 / 2 / 3) | `60 min` (Rep 1 / 2 / 3) |
|---|---|---|---|---|
| **`PBS`** (`B2:D4`) | **9/9** share **`...35404/5`** | `0.1435405` / `0.1635405` / `0.1585404` | `0.2085405` / `0.2135404` / `0.2135404` | `0.2135404` / `0.2635404` / `0.2535405` |
| **`TiO2/GDY`** (`E2:G4`) | **9/9** share **`...29764/5`** | `0.1429764` / `0.1679765` / `0.1579764` | `0.2129765` / `0.2229764` / `0.2129765` | `0.2179765` / `0.2529764` / `0.2379764` |
| **`PBS+UV`** (`H2:J4`) | **9/9** share **`...70809`** | `0.0970809` / `0.1170809` / `0.1070809` | `0.1670809` / `0.1770809` / `0.1570809` | `0.1670809` / `0.2070810` / `0.1870809` |
| **`TiO2/GDY+UV`** (`K2:M4`) | **9/9** share **`...97645`** | `0.04797645` / `0.04797645` / `0.04397645` | `0.07297645` / `0.07797645` / `0.08297645` | `0.07797645` / `0.09797645` / `0.08297645` |

  > *Additional note:* `TiO2/GDY` and `TiO2/GDY+UV` also share the identical **last 5 decimal digits `...97645`**.
- **Secondary Finding — Sheet `Dex-Figure. 4d` (`H5:J5`, `A5=10.0`, `TG1.5`):** Exact midpoint `J5 = 0.808855` matches `(H5 + I5)/2 = (0.7292956 + 0.888415)/2 = 0.8088553` to 6 decimal places.
- **Benign controls cleared in same workbook:** `d1/d3/d5-cck8-Supplementary Fig. 5` (shared untreated control across dose rows `10/20/30`) and `ESR-*-Figure. 1f` column A (shared magnetic-field x-axis coordinates).

### B. Clean Control & Non-Numeric Table (`2/3`)

- **Clean Non-Seed Excel Control (`1/1`) — `10.1038/s41467-019-10761-5` (*Nature Communications* `2019`, corr `9/10`):** `41467_2019_10761_MOESM3_ESM.xlsx` (**`34` sheets**, `0` formulas). Both automated alerts (`Figure 2f` spatial line-profile x-axis ratio `0.99676`; `Figure S6` `4/1,201` 3-decimal-rounded UV-Vis tail overlaps) cleared as **benign**. **`0` net-new Excel anomalies.**
- **Non-Numeric Proteomics Table (`1/1`) — `10.1038/s41368-026-00443-6` (*Int J Oral Sci* `2026`):** `41368_2026_443_MOESM2_ESM.xlsx` (`1` sheet, `795` rows of MaxQuant protein IDs, `0` numeric cells, `0` formulas). Clean on Excel (flagged on the primer/sequence track above).

---

## 4. Modality III: Legal OA Image Forensics (`0/62` Unacknowledged Duplications — `100.0%` Clean)

Within a strictly disambiguated subset of `245` unique DOI papers (`2006–2026`), `82` OA candidates were identified and **`64` were legally harvested** via AWS S3 `pmc-oa-opendata` (`8` HTTP `403` respected without bypass; `6` not in S3; `3` PDF errors; `1` S3 error).

- **Screening scale:** `389` informative figures → `1,814` atomic sub-panels (**`1,811` valid RootSIFT panels across `62` papers**). Matching totaled **`59,741` pairs** (`57,141` exhaustive intra-paper + `600` intra-paper BoVW rotation/flip + `2,000` cross-paper BoVW top-K), deduplicated to `276` unique figure pairs. All **`16/16` curated 300-DPI Inferno diffmap plates (`P01–P16`)** were visually inspected.
- **Visual adjudication outcome (`16/16` inspected):**
  - **Confirmed unacknowledged image duplications: `0/62` (`100.0%` clean)**; zero Western blot splices.
  - **Benign review-article reproductions (`3` pairs, `P11–P13`):** A `2025` *Periodontology 2000* review (`PMC13428090`, `10.1111/prd.12625`) reproduces two PRF figures from `PMC7648315` (`2020`) and one H-PRF clot photograph from `PMC7693325` (`2020`) from the same group; standard caption copyright attribution should be verified.
  - **Benign templates / schematics / intended inset (`13` pairs, `P01–P10`, `P14–P16`):** Shared bar-chart/forest-plot/line-plot axes, scRNA-seq UMAP embeddings, 3D nanosphere schematics, and an intended high-magnification inset zoom.
  - **All `4` priority seed DOIs harvested and cleared visually:** `PMC10192316` (`P14`), `PMC10902347` (`P15`), `PMC13187029` (`0` hits), and `PMC7479592` (`P16`).

---

## 5. Limitations, Fairness & Deliverables

1. **Legal open-access boundaries:** Image forensics covers `64/245` legally accessible OA papers (`8` HTTP `403` URLs respected and never bypassed); primer screening covers `91/94` legal OA PMC JATS XMLs (`48` off-PMC supplementary table links returned HTTP `403`/`404`); Excel forensics covers `3` legally harvested workbooks (`76` sheets).
2. **Calibrated forensic framing:** Sequence mismatches and decimal-tail-locked values documented here identify reproducible patterns warranting independent examination of original raw instrument files and laboratory records; they do not by themselves establish intent.
3. **Hygiene & privacy:** No copyrighted PDFs, no rejected benign image plates, no personal contact details, and no internal server or operational metadata are included in this dossier.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Chinese Dossier:** [README.md](../../具体案例/张玉峰_武汉大学口腔医院/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/张玉峰_武汉大学口腔医院/figures/fig1_career_and_audit_profile.png)
