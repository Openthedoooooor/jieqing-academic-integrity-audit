**[简体中文](../../具体案例/郑凌_武汉大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Ling Zheng (Wuhan University): Full-Career Scientific Data Integrity Dossier

> **Subject**: Ling Zheng (郑凌), College of Life Sciences / Hubei Key Laboratory of Cell Homeostasis / TaiKang Center for Life and Medical Sciences, Wuhan University (prior postdoctoral training at Case Western Reserve University)  
> **Identifiers**: ORCID `0000-0002-6545-4180` (verified split ORCID `0000-0002-7918-6682` covering 8 Wuhan University Life Sciences papers; OpenAlex `A5100626162` is severely conflated — see Section 1)  
> **Status**: Career disambiguation, official notice census, OA Source Data Excel audit, sequence/XML forensics, and **OA image forensics all completed** (`0 / 26` confirmed unauthorized image duplications; `100.0%` clean)  
> **Access Boundary**: 100% legal open access (Springer Nature raw OOXML/`.xlsx` source workbooks, PMC JATS XML, PubMed/Crossref official registries; **zero restricted PDFs, zero owner PII**)

---

## Executive Summary

Trusting aggregated author profiles in public bibliometric databases uncritically can stitch two unrelated researchers into a distorted evidentiary record. A twenty-year full-career audit (2007–2026) of **Ling Zheng**, a metabolism and epigenetics investigator at Wuhan University's College of Life Sciences, begins with precisely that methodological warning: OpenAlex profile `A5100626162` conflates **`190` homonym records** from outside institutions—including respiratory-medicine cohorts at the Second Affiliated Hospital of Anhui Medical University that generated **all `28` raw automated clinical-table math flags**.

Once those homonyms are purged and the true **`114`-paper Wuhan University Life Sciences career** is isolated, a sharply stratified picture emerges—**concentrated verified discrepancies inside co-authored seed papers alongside clean non-seed controls and zero new systematic anomalies**:

1. **Collaboration Stratification & Official Notices**:
   - Across `114` verified career papers, Ling Zheng serves as last author on **`38`** and corresponding author on **`65`** (first author on `4`).
   - **Kun Huang (HUST) stratification**: **`90 / 114` (`78.9%`)** are co-authored with Kun Huang; **`24 / 114` (`21.1%`)** are independent (without Kun Huang). **All `4 / 4` confirmed high-priority seed papers** are last/corresponding-author papers co-authored with Kun Huang.
   - **Official publishing record**: **`0` retractions**, **`0` expressions of concern**, and **`2` author corrections/errata** (*Diabetes* 2007 and *Nat Commun* 2018; neither involves any of the confirmed anomalous workbooks or primer tables below).
2. **OA Source Data Excel Audit (`6` papers / `23` `.xlsx` + `1` legacy `.xls` workbook)**:
   - **`2 / 2` downloadable Springer Nature seed anomalies verified verbatim from raw OOXML**: *Nat Commun* 2023 (`s41467-023-39713-w`, showing a `C/EBPa == Cidec` 6/6 identical-float gene swap and a **90/90** cross-figure `Fig. 8g == Fig. S14i` clone with rounding/truncation asymmetry) and *Nat Commun* 2023 (`s41467-023-40036-z`, showing opposite genotypes `Cas9+Cis == KIM1 KO+Cis` with 6/6 bit-for-bit identical 16-digit floats plus an exact `+0.011053` shift in the adjacent row). Transparently noted: prior confirmed Wiley seed `10.1002/advs.202416401` (*Adv Sci* 2025) is not mirrored on PMC OA and was not re-fetched due to the publisher access gate.
   - **`4 / 4` non-seed legal OA Excel controls are CLEAN (`0` new high-priority anomalies)**, spanning 2 Kun Huang co-authored papers and 2 independent papers.
3. **Sequence BLAST & Full-Text XML Forensics (`31` verified WHU OA PMC JATS XMLs)**:
   - **Re-verified seed primer defects (`10.1038/s41419-026-08944-2`, *Cell Death Dis* 2026, Table S1)**: Independent RefSeq RNA `blastn-short` confirms **`2` genuine defects**—claimed mouse `M IL12` matches **`Mus musculus Cxcl12`** (`20/20 + 18/18`, 0 mismatches), while claimed mouse `M Cxcl8` carries **verbatim identical forward and reverse primers** matching **human `CXCL8`** (`20/20`, 0 mismatches; mice lack a `CXCL8` ortholog). **Crucially, `4` other automated flags in the very same table were cleanly acquitted** as regular-expression truncation artifacts on exact on-target mouse primers.
   - **Zero new defects across the broader career**: **`54` unique XML-extracted oligos** across `7` papers returned **`0` new defects**; **`0 / 31`** ICLAC v14 misidentified cell-line hits; **`0 / 31`** closed-form `OR / HR / RR` 95% confidence-interval errors.
4. **OA Image Forensics (`26` Legal OA Papers / `1,672` Panels)**:
   - Under the strict automated disambiguation branch (`108` verified research articles; **`446`** merged OpenAlex homonyms/non-articles excluded, including a 1994–2006 Melbourne/Monash lung allograft homonym and an IEEE computer science homonym), **`26` legal OA papers** yielded **`274` raw image assets** (`30` OA candidates lacking direct HTTP-200 access were legally skipped).
   - Screening **`1,672` panels** (`484` bio-like) across **`39,272` exhaustive intra-paper pairs** and **`2,000` BoVW cross-paper shortlisted pairs** produced **`18 / 18` candidate plates**, every one visually inspected and **cleared as benign**—explicitly including a border-driven Western blot frame match in `PMC5735157` where every interior band is completely distinct. Final verdict: **`0 / 26` (`100.0%` clean)** confirmed unauthorized image duplications (`0 / 10` in the first/last-author scanned subset).

> **Fair Attribution Note**: This dossier makes no administrative recommendations or moral judgments. It is a reproducible, cell-by-cell public ledger that records verified, uncorrected discrepancies in supplementary workbooks and primer tables with the same precision it gives to clean controls, acquitted regex artifacts, severe homonym pollution, and zero retractions. Primary laboratory notebooks, raw instrument exports, and author responses remain essential to resolve how each discrete anomaly arose.

![Ling Zheng (Wuhan University): Full-Career Publication & Integrity Audit Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Zero-Homonym Disambiguation & Official Notice Census

### 1.1 Purging OpenAlex Conflation

OpenAlex profile `A5100626162` conflates multiple unrelated researchers sharing the name *Ling Zheng*. Relying on OpenAlex's inferred ORCID stamps without verifying PubMed XML affiliations, institutional email (`lzheng@whu.edu.cn`), and publication lineage would have severely distorted this audit.

| Disambiguation Stage | Count | Description |
|---|---:|---|
| Raw candidates | **304** | Combined OpenAlex `A5100626162`, split profile `A5101745103`, and PubMed ORCID/WHU queries (SJTU/DUT homonym `A5051311447` excluded upfront) |
| **Homonyms / non-papers purged** | **190** | Includes **Second Affiliated Hospital of Anhui Medical University** respiratory medicine (COPD/CAP/COVID-19 cohorts — source of **all `28` false closed-form math flags**), Monash/Alfred Hospital lung transplant, HKU/Queen Mary Hospital, Fujian Agriculture & Forestry University plant miRNAs (`PMC6843310`), University of Tsukuba (`PMC8486197`), Sichuan Provincial People's Hospital, Rutgers, and Westmead/Sydney |
| **True WHU Life Sciences corpus** | **114** | Span **2007–2026**; includes 8 papers linked to verified split ORCID `0000-0002-7918-6682`; ledger at [`career_ledger_114.csv`](../../具体案例/郑凌_武汉大学/tables/career_ledger_114.csv) |
| ├ Co-authored with Kun Huang (HUST) | **90** (`78.9%`) | Contains all `4 / 4` confirmed high-priority seed papers |
| └ Independent (without Kun Huang) | **24** (`21.1%`) | `0` confirmed high-priority anomalies in audited scope |

> **Methodological note**: The sequence/XML forensic branch applied an even stricter automated PMC/PubMed institutional filter (`94` accepted records, **`31`** full-body OA PMC JATS XMLs downloaded and audited), while the primary career-ledger branch reconciled every Wuhan University College of Life Sciences / Cell Homeostasis / TaiKang Center affiliation to yield the `114`-paper denominator. Both branches concur completely on the `4 / 4` seed papers, zero retractions, and the purge of Anhui Medical University homonyms.

### 1.2 Official Notice Census (`114 / 114` Crossref + PubMed)

| Notice Status | Papers | Details | With Kun Huang | Involves Verified Anomaly |
|---|---:|---|---|---|
| **Retraction** | **0** | None detected | — | — |
| **Removal** | **0** | None detected | — | — |
| **Expression of Concern** | **0** | None detected | — | — |
| **Author Correction / Erratum** | **2 papers** (4 cross-referenced records) | (1) *Diabetes* 2007 (`10.2337/db06-0789`, PMID `17259377`)<br>(2) *Nat Commun* 2018 (`10.1038/s41467-017-02413-3` → correction `10.1038/s41467-018-03177-0`) | (1) Yes<br>(2) No | No (neither involves the flagged papers below) |

Structured table: [`official_notices_2.csv`](../../具体案例/郑凌_武汉大学/tables/official_notices_2.csv).

---

## 2. Legal OA Source Data Excel Audit (`6` Papers / `24` Workbooks)

All downloadable source files were inspected directly at the raw OOXML (`xl/worksheets/*.xml`) level, verifying cell coordinates, floating-point literals, and formula tags without visual rounding.

### 2.1 Verbatim Re-Verification of Seed Anomalies

| Journal & Year | DOI | Ling Zheng Role | Kun Huang | Workbook | Raw XML Findings |
|---|---|---|---|---|---|
| *Nat Commun* 2023 | [`10.1038/s41467-023-39713-w`](https://doi.org/10.1038/s41467-023-39713-w) | `15/15` (Last, Corr) | Yes | `41467_2023_39713_MOESM4_ESM.xlsx` (23 sheets; 0 data formulas) | **1. `Fig. 5` (`sheet5.xml`) cross-gene clone**: Distinct genes `C/EBPa` (`B19:G19`) and `Cidec` (`B27:G27`, Fig. 5d) carry 6/6 bit-for-bit identical floats (`1.065477, 0.966271, 0.972992, 1.074749, 0.967947, 0.868742`) and identical formula-computed `P = 0.67588231849521474`.<br>**2. `Fig. 8` vs `Fig. S14` 90/90 cross-figure clone with truncation asymmetry**: `Fig. 8g` (WT vs H1.2AKO, `B44:K52`) and `Fig. S14i` (WT+Il10rα vs H1.2AKO+Il10rα, `B88:K96`) match across **90/90 cells**, including `Fig.8!G47 = 0.9347297` vs `Fig. S14!G91 = 0.93472999999999995`.<br>*(Contextual note: `Fig 7j WT == Fig 9l WT`, 36/36; `Fig 7g == Fig.S13e`, 18/18 — recorded conservatively as possible shared baselines.)* |
| *Nat Commun* 2023 | [`10.1038/s41467-023-40036-z`](https://doi.org/10.1038/s41467-023-40036-z) | `18/18` (Last, Corr) | Yes | `41467_2023_40036_MOESM4_ESM.xlsx` (15 sheets; `sheet5.xml` 0 formulas) | **`Figure 5` (`sheet5.xml`, `Fig. 5f`) opposite-genotype clone & exact shift**: Opposite genotypes `Cas9+Cis` (`I446:I451`) and `KIM1 KO+Cis` (`L446:L451`) share 6/6 consecutive 16-digit bit-for-bit identical floats (`1.00551178787879` through `1.0738519220779199`). Adjacent cell `R452` shifts by an exact **`+0.011053`** (`1.1011253246753301` → `1.1121783246753301`), preserving trailing digits. |
| *Adv Sci* 2025 | [`10.1002/advs.202416401`](https://doi.org/10.1002/advs.202416401) | `22/22` (Last, Corr) | Yes | Wiley `s3_ADVS-12-2416401-s001.xlsx` (not on PMC OA) | **Transparent boundary note**: Previously confirmed in the project archive (0 formulas in flagged range). Not mirrored on PMC OA and not re-fetched here due to publisher access gate. |

### 2.2 Non-Seed Legal OA Excel Controls (`4 / 4` CLEAN, `0` New Anomalies)

| Journal & Year | DOI | Ling Zheng Role | Kun Huang | Workbook Scope | Verdict & Benign Explanation |
|---|---|---|---|---|---|
| *Nat Commun* 2022 | [`10.1038/s41467-022-31476-0`](https://doi.org/10.1038/s41467-022-31476-0) | `16/16` (Last, Corr) | Yes | 1 `.xlsx` (34 sheets) | **CLEAN**: Repeated vectors are benign same-cohort plots (`Ser` in Fig. 5 vs Fig. S6; `UtxPax2`/`UtxAdi` series in Fig. S2; 3× replicate means in Fig. S1i). |
| *Nat Commun* 2024 | [`10.1038/s41467-024-53086-8`](https://doi.org/10.1038/s41467-024-53086-8) | `17/19` (Middle) | Yes | 1 `.xlsx` (64 sheets) | **CLEAN**: Fig. S7e and Fig. S8d share the identical `E46K` condition; Fig. 3f duplicate column is the Raman Shift wavenumber x-axis. |
| *Nat Metab* 2022 | [`10.1038/s42255-022-00631-8`](https://doi.org/10.1038/s42255-022-00631-8) | `13/23` (Middle) | No | 19 `.xlsx` workbooks | **CLEAN**: ED Fig. 1d subsets 4 of 6 `Ern1fl/fl` and `Ern1AKO` mice within the same sheet for plotting. |
| *Sci Rep* 2017 | [`10.1038/srep45103`](https://doi.org/10.1038/srep45103) | `9/9` (Last) | No | 1 legacy `.xls` (5 sheets) | **CLEAN**: All 179 cross-sheet duplicate float rows share identical UniProt protein IDs (`0` duplicates across differing protein IDs). |

---

## 3. Sequence BLAST, ICLAC Cell-Line & Closed-Form Math Audit

All **`31`** verified Wuhan University OA PMC JATS XMLs (`8` containing structured XML tables) were screened for primer/oligo fidelity, ICLAC v14 misidentified cell lines, and `OR / HR / RR` 95% confidence-interval consistency.

### 3.1 Seed Table S1 Re-Verification & Acquitted Artifacts (*Cell Death Dis* 2026)

For [`10.1038/s41419-026-08944-2`](https://doi.org/10.1038/s41419-026-08944-2) (`PMC13473583`, Ling Zheng `15/15` last/corr, with Kun Huang; 0 OA Excel workbooks), independent `blastn-short` alignment against combined human+mouse RefSeq RNA yields:

| Claimed Label | Reported Forward (5'→3') | Reported Reverse (5'→3') | Independent BLAST Verdict |
|---|---|---|---|
| **`M IL12`** | `GGTTCTTCGAGAGCCACATC` (20 nt) | `TCTTCAGCCGTGCAACAA` (18 nt) | **Confirmed defect (wrong-target gene swap)**: Both primers align at **100% identity, 0 mismatches** (`20/20` plus, `18/18` minus) to **`Mus musculus Cxcl12`** (`NM_001012477.2` etc.), not `Il12`. |
| **`M Cxcl8`** | `CTCCAAACCTTTCCACCCCA` (20 nt) | `CTCCAAACCTTTCCACCCCA` (20 nt) | **Confirmed defect (identical F==R & species mismatch)**: Verbatim identical forward and reverse sequences aligning at **100% identity, 0 mismatches** (`20/20` plus) to **human `CXCL8`** (`NM_001354840.3` / `NM_000584.4`); *Mus musculus* lacks a `CXCL8` ortholog. |
| `M IL13`, `M Gdf3`, `M IL15`, `M IL10` | *(4 primer pairs)* | *(see structured ledger)* | **Acquitted (regex truncation artifacts)**: Previously flagged when automated parsing clipped trailing digits; independently verified as exact 0-mismatch on-target mouse primers. |

### 3.2 Full-Career XML Forensics Summary (`0` New Defects)

- **XML-extracted oligos (`54` unique oligos across `7` papers)**: `47` exact RefSeq RNA matches, `6` transgenic/vector controls, and `1` exact on-target `PHGDH` gRNA carrying a standard 4-nt BbsI `ACCG` cloning overhang (`PMC9253056`). **New defects: `0`**.
- **ICLAC v14 Table-1 cell-line scan (`31` XMLs)**: `560` records (`525` guarded patterns) scanned → **`0` hits**.
- **Closed-form `OR / HR / RR` 95% CI math (`31` XMLs / `8` structured tables)**: **`0` hits** inside the verified WHU corpus (all `28` raw automated flags belonged to 6 purged Anhui Medical University homonym papers).

---

## 4. Legal OA Image Forensics (`26` Papers / `1,672` Panels: `0 / 26` Clean)

Image forensics strictly respected legal open-access boundaries, harvesting only public HTTP-200 assets with zero paywall or access-gate bypass. Within the strict automated disambiguation branch—**`108` verified research articles**, excluding **`446` merged OpenAlex homonyms and non-articles** (including a 1994–2006 Melbourne/Monash bronchoalveolar lavage / lung allograft homonym and an IEEE computer science homonym; `0` duplicate PMCIDs, `0` duplicate DOIs, `0` retractions)—**`56` OA candidates** (`47` with PMCID) were evaluated. Of those, **`26` papers** yielded **`274` raw image assets**, while **`30` OA candidates** lacking direct HTTP-200 access were legally skipped.

### 4.1 Forensic Coverage & Summary Metrics

| Audit Metric | Value | Notes |
|---|---:|---|
| Strictly verified research articles (image branch) | **108** | **`446`** merged OpenAlex homonyms/non-articles excluded |
| Legal OA papers harvested with images | **26** | **`274`** raw assets harvested; **`30`** OA candidates without direct HTTP-200 access skipped legally |
| Panels indexed | **1,672** | **`484`** bio-like (`1,607` segmented sub-panels + `65` full panels) |
| Exhaustive intra-paper pairs screened | **39,272** | `57` deduplicated hits (`36` bio-like) |
| Cross-paper BoVW TF-IDF shortlist | **2,000** | `2` deduplicated hits (`2` bio-like) |
| Candidate plates rendered & visually inspected | **18 / 18** | All cleared as **BENIGN** (`1.811 MB` total; rejected benign plates intentionally omitted from `figures/`) |
| **Confirmed unauthorized image duplications** | **`0 / 26` (`100.0%` clean)** | First/last-author scanned subset: **`0 / 10` (`100.0%` clean)** |

> **Method**: RootSIFT feature extraction + BoVW TF-IDF inverted index (`K ≤ 2,000`) + RANSAC partial-affine registration (original and horizontal flip; rotation-invariant) + interior HP-NCC / NCC / Grad-NCC + self-overlap suppression (`IoA ≥ 0.35`).

### 4.2 Visual Inspection Controls & Notable Benign Clearances

All **`18 / 18` rendered candidate plates** were visually inspected at high resolution with Inferno difference maps and **ruled benign** (zero confirmed unauthorized image duplications):

- **Border-driven Western blot false positive (Plate 10, `PMC5735157`, *Nat Commun* 2017, `10.1038/s41467-017-02355-w`)**: Automated metrics spiked (`HP-NCC = 0.971`, `Grad-NCC = 0.971`, `NCC = 0.839`, horizontal-flip mode, `9/29` inliers). Visual diffmap inspection confirmed that the match was driven purely by two distinct Western blot panels sharing identical **6-row black rectangular box frames**—**every interior band is completely distinct** (bright yellow-orange across the Inferno diffmap).
- **Both cross-paper hits (Plates 1–2, `PMC10614682` [2023] vs `PMC13473583` [2026])**: Different tissues and stains (kidney DAPI/Ki67/p-H3 and DHE/DAPI vs myotube/macrophage MyHC/DAPI and F4/80/DAPI) matched solely on dark rectangular fluorescence borders, red/blue channels, and font layout.
- **Remaining intra-paper hits (Plates 3–9, 11–18)**: Spanning `PMC10283061`, `PMC9253056`, `PMID28992292`, `PMC10614682`, `PMC13473583`, and `PMC7206029`—every match was caused by repeated panel headers/labels (`ELA`, `nor-NOHA+Pari`, `HFD+Ser`, `shH2A1.1`, `Saline`, `UtxKsp KO`, `DAPI/Ki67/p-H3`) or grid templates over distinct experimental fields.

> **Scope & Limitations**: Image forensics covers all legally accessible HTTP-200 OA articles (`26 / 56` OA candidates; `26 / 108` strictly verified articles in the image branch). Subscription-only and non-200 publisher pages were strictly skipped. Both the `108`-paper image-branch denominator and the `114`-paper main career ledger fully capture the seed papers, confirm zero retractions, and document severe OpenAlex homonym conflation.

---

## 5. Reproducible Data Tables & Links

- **Disambiguated career ledger (114 papers; 190 homonyms purged)**: [`career_ledger_114.csv`](../../具体案例/郑凌_武汉大学/tables/career_ledger_114.csv)
- **Official notice census (2 corrections, 0 retractions)**: [`official_notices_2.csv`](../../具体案例/郑凌_武汉大学/tables/official_notices_2.csv)
- **Verified anomalies, clean controls & acquitted artifacts**: [`verified_anomalies_and_controls.csv`](../../具体案例/郑凌_武汉大学/tables/verified_anomalies_and_controls.csv)
- **OA image forensics summary & 18-plate inspection log**: [`summary.json`](../../reports/ranked_author_full_audits/ling_zheng/images/summary.json) · [`report.md`](../../reports/ranked_author_full_audits/ling_zheng/images/report.md)
- **Chinese companion dossier**: [`具体案例/郑凌_武汉大学/README.md`](../../具体案例/郑凌_武汉大学/README.md)
