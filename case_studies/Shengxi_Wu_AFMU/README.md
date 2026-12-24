**[简体中文](../../具体案例/武胜昔_空军军医大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Shengxi Wu (Department of Neurobiology, Air Force Medical University / Fourth Military Medical University): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0002-3210-9567` · **OpenAlex:** `A5100770373` · **Verified Affiliation:** Department of Neurobiology, School of Basic Medicine, Air Force Medical University / Fourth Military Medical University, Xi'an, China · **Disambiguated Primary Corpus:** `257` works (`0` purged homonyms; `64` last/corresponding roles) · **Last Updated:** 2026-12-24

> **At a Glance:** Cross-anchoring **ORCID `0000-0002-3210-9567`** with **Europe PMC and PubMed** yields **`257` disambiguated publications** for Shengxi Wu, carrying **`0` retractions**, **`0` Expressions of Concern (EOCs)**, and **`4` routine corrected original papers** (`1` last/corresponding, `3` middle co-author). Across three legally accessible open-access forensic modalities, findings separate cleanly by severity, methodology, and authorship role: (1) **Modality I (Source Data Excel OOXML) & Seed Reconciliation:** automated **exact-column duplicate** screening across **`15` papers (`31` `.xlsx` workbooks, `<f> = 0`)** returned **`0` verified exact-duplicate hits** once raw XML sheet-index mismatches and benign re-plots were purged; transparently reconciled alongside the master ledger (`live_unique_l1_papers_master.csv`), all **`3` prior *Nature Communications* seed papers** (`s41467-021-25353-5`, `s41467-022-28429-y`, `s41467-025-59473-z`) remain independently flagged for **near-duplicate (`±0.0001–0.01 Hz`), tail-preserving integer-offset, or cross-assay block-copy** anomalies outside the exact-equality column detector; (2) **Modality II (Primer / BLAST & JATS XML):** across **`100` legally fetched OA XMLs** (`269` unique oligos BLASTed against human, mouse, and rat RefSeq RNA), **`1` corresponding-author (`12/13`) paper** shows **`2` mislabeled RT-qPCR primer pairs** — *Fundamental Research* 2025 (`10.1016/j.fmre.2025.09.011`, `PMC13644509`: second `Sytl4` pair maps to mouse `Pde1a`, second `Gria1` pair maps to mouse `Homer1`; first pairs in the same sentence match correctly, consistent with copy-paste/editorial mislabeling); **`0/100` misidentified cell lines (`ICLAC v14` Table 1 & Table 2, `100%` clean)**; and **`2` gross `statcheck` F-test inconsistencies** in a single middle-author 2009 *PLoS ONE* paper (`PMC2763217`); (3) **Modality III (Legal OA Image Forensics):** across **`99` S3 OA papers** (`804` figures, `5,556` sub-panels, `244,313` intra-paper pairs, `16,762` cross-paper candidates), **`96/99` (`97.0%`) are CLEAN**, while **`3` unretracted last-and-corresponding-author papers form `2` visually verified anomaly pairs** — `SW-IMG-01` (*Brain Sciences* 2026, `10.3390/brainsci16111194`, `11/11` last & corr: Figure 2B `WT` and `Shank3 KO` 3D confocal z-stacks are pixel-identical, `HP-NCC = 0.974`, `Raw-NCC = 0.996`) and `SW-IMG-02` (*Frontiers in Psychiatry* 2019 `13/13` vs *Frontiers in Cellular Neuroscience* 2019 `11/11`: cross-paper reuse of the same three-chamber mouse tracking trajectory map with the `"Milddle Chamber"` label removed).

![Shengxi Wu Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation & Official Notice Census

### A. Disambiguation Funnel & Authorship Breakdown

| Metric | Count | Verification Basis |
|---|---:|---|
| ORCID public API DOIs | `13` | `0000-0002-3210-9567` |
| OpenAlex API DOIs | `0` | Empty / rate-limited on this run; covered by Europe PMC + PubMed |
| Europe PMC unique works | `256` | ORCID + AFMU/FMMU affiliation |
| PubMed matched works | `251` | Role verification & `CommentsCorrectionsList` check |
| **Disambiguated primary corpus** | **`257`** | `0` homonyms excluded; `247` with DOI, `142` with PMCID, `115` OA |
| — `last_or_corresponding` | **`64`** | `24.9%` of primary corpus |
| — `first_only` | **`5`** | `1.9%` of primary corpus |
| — `middle` | **`187`** | `72.8%` of primary corpus |
| — `unknown` | **`1`** | `0.4%` of primary corpus |

### B. Official Notice Census (`0` Retractions, `0` EOCs, `4` Routine Corrections)

Cross-querying `142/247` Crossref DOIs (HTTP 200) and all `251` PubMed PMIDs yields **`0` retractions**, **`0` Expressions of Concern (EOCs)**, and **`4` unique corrected original papers** (`1` last/corresponding, `3` middle co-author):

| Year | Journal | Original DOI | Notice PMID / DOI | Author Role |
|---|---|---|---|---|
| 2018 | *Cerebral Cortex* | `10.1093/cercor/bhx117` | PMID `29982541` (`10.1093/cercor/bhy147`, 2019) | `last_or_corresponding` |
| 2020 | *Cell Mol Life Sci* | `10.1007/s00018-019-03385-x` | PMID `34156491` (`10.1007/s00018-021-03870-2`, 2021) | `middle` |
| 2023 | *Neuroscience Bulletin* | `10.1007/s12264-023-01083-0` | PMID `37639184` (`10.1007/s12264-023-01105-x`, 2023) | `middle` |
| 2024 | *Neuron* | `10.1016/j.neuron.2024.08.003` | PMID `40992370` (`10.1016/j.neuron.2025.09.015`, 2025) | `middle` |

---

## 2. Modality I: Source Data Excel OOXML Forensics & Seed Reconciliation

### A. Automated Exact-Duplicate Scan (`15` Papers / `31` `.xlsx` Workbooks)

Scanning `64` Springer/Nature DOIs and `109` Europe PMC OA PMCIDs recovered **`15` papers containing `31` `.xlsx` Source Data workbooks** (all workbooks contain **`0` `<f>` formulas**, **`0` comment XML parts**, and **`0` hardcoded adjustment or asymmetric-range formula anomalies**).

After strict false-positive elimination, automated **exact-column duplicate** screening recorded **`0` verified hits**. All `3` raw candidate flags were cleared:

1. **`10.1038/s41467-025-59473-z` (`MOESM4_ESM.xlsx`, `48` `#N/A` cells):** Benign missing-value placeholders below row 44 (`Pvalb`, `Tac1`) of the marker-gene table — cleared.
2. **`10.1038/s41467-025-59473-z` (`MOESM13_ESM.xlsx`, `244` sheets, `56` exact duplicate column groups):** An initial raw XML scan mapped sheet indices without resolving `xl/_rels/workbook.xml.rels`; pure `openpyxl` re-verification confirmed all `56` groups (`37` cross-figure, `19` same-figure) are legitimately re-plotted cohorts or derived metrics (e.g., `Fig. 1n (left) SST-Cre` vs `Supplementary Fig. 1h Social`).
3. **`10.1038/s41467-026-79022-6` (`MOESM8_ESM.xlsx`, `202` sheets, `46` exact duplicate column groups):** Pure `openpyxl` re-verification confirmed all `4` cross-figure and `42` same-figure groups are identically labeled re-plots or panel decompositions (e.g., `Fig2x` vs `FigS6c`, `Fig5n` vs `Fig5n_Left/Mid/Right`).

### B. Transparent Reconciliation of the 3 *Nature Communications* Seeds (Master Ledger)

> **Methodological Note:** Because the automated sweep above tests only **strict bit-for-bit column equality**, it does not catch near-duplicates, tail-preserving integer offsets, or local replicate-block cloning inside multi-table sheets or ZIP archives. All **`3` prior *Nature Communications* seed papers** tracked in `live_unique_l1_papers_master.csv` are therefore presented transparently below:

| Year | Journal / DOI / PMCID | Role (Auto / Master Ledger) | Notice Status | Master-Ledger Mechanism & Key Evidence |
|---|---|---|---|---|
| 2025 | *Nat Commun* · `10.1038/s41467-025-59473-z` · `PMC12050299` (PMID `40320404`) | `last_or_corresponding` (Shengxi Wu corr.) | CLEAN | **`exact_block_copy; offset_tail_lock`:** `MOESM13_ESM.xlsx::Supplementary Fig. 9h (left)` (`<f> = 0`) — within `Pre`, `Neuron #5` (Col G) mirrors `Neuron #1` (Col C) across 15 consecutive current steps (`100–380 pA`) within **`±0.0001` to `±0.01 Hz`** (e.g., `260 pA`: `129.4497 vs 129.4496`; `340 pA`: `138.6802 vs 138.6801`; `380 pA`: `142.8598 vs 142.8599`), and `Post Neuron #1` (Col I) clones `Pre`. |
| 2022 | *Nat Commun* · `10.1038/s41467-022-28429-y` · `PMC8821657` (PMID `35132099`) | PubMed bucket `middle`; master ledger notes co-corr. alongside Ceng Luo | CLEAN | **`exact_block_copy`:** `MOESM4_ESM.zip!NCOMMS-20-19861C Source Data.xlsx` — `Fig. 5d` (`NR1fl/fl` vs `SNS-NR1-/-` genotype AHP currents, `n=5–6`) vs `Fig. 5j` (`naive` vs `CFA-inflamed` AHP currents, `n=5–7`): all **`22/22` values and row labels** duplicated in `Fig. 5j`. |
| 2021 | *Nat Commun* · `10.1038/s41467-021-25353-5` · `PMC8385008` (PMID `34429415`) | PubMed bucket `middle`; master ledger notes co-corr. (Q. Richard Lu, Xianghui Zhao, Shengxi Wu) | CLEAN | **`offset_tail_lock`:** *Ten-eleven translocation 1 mediated-DNA hydroxymethylation is required for myelination and remyelination in the mouse brain* — cross-figure tail-preserving integer shift and exact replicate-block cloning across unrelated biological assays. |

---

## 3. Modality II: Primer / BLAST & JATS XML Forensics

This modality legally fetched and audited **`100` PMC JATS XML full texts** (`co_corresponding`: `34`, `corresponding_last`: `21`, `middle`: `38`, `first`: `1`, `unknown`: `6`) and **`29` supplementary files** (across `12` papers), extracting **`269` unique `(pmcid, seq)` oligos** from `26` papers for local `blastn` screening against **human, mouse, and rat (`167,574` transcripts) RefSeq RNA databases**. `ICLAC v14` (`560` Table-1 + `48` Table-2 entries) and `50` `statcheck` tests were audited concurrently.

### A. Confirmed Mislabeled Primers (`1` Corresponding-Author Paper, `2` Pairs / `4` Primers)

- **Paper:** *Fundamental Research* 2025 (`10.1016/j.fmre.2025.09.011` | `PMC13644509`) — *Effects of early-life tactile experience enrichment on autistic-like behaviors and synaptic alterations in Shank3 mutant mice*.
- **Author Role:** Shengxi Wu — **corresponding author (`12/13`)**.
- **Finding:** Section 2.8 lists both `Sytl4` and `Gria1` twice in the same sentence. The **first occurrence** of each genuinely matches its named target, whereas the **second occurrence** maps cleanly to an entirely different gene (consistent with a copy-paste or editorial mislabeling error):

| ID | Claimed Gene | Forward Primer (5'-3') | Reverse Primer (5'-3') | Local RefSeq `blastn` True Target |
|---|---|---|---|---|
| `SW-SEQ-001` | `Sytl4` (2nd occurrence) | `CCGGGATTGGTTGGCTTCAA` | `AATGCTGCGAAACTTTGGTTTT` | Mouse **`Pde1a`** (**0 mm** both F+ and R-; 1 mm rat `Pde1a`) |
| `SW-SEQ-002` | `Gria1` (2nd occurrence) | `ACCAGTACCCCTTCACAGGA` | `TTGCTGAATTGAACGTGTACC` | Mouse **`Homer1`** (0 mm F+, 1 mm R-; 0 mm rat `Homer1`) |

### B. Cell-Line Misidentification & Statistical Consistency (`statcheck`)

- **`ICLAC v14` misidentified cell lines:** **`0/100` verified hits (`100%` clean)**. Two raw regex hits on token `207` were eliminated as false positives (`PMC10529758` citation `[207]` and `PMC5562971` density value `207.7 ± 28.16 cells/mm2`).
- **`statcheck` (`n = 50` tests checked):** **`2` gross inconsistencies in `1` middle-author paper** (`0/50` minor inconsistencies, `0` OR/HR/RR CI errors):
  - **`PMC2763217`** (*PLoS ONE*, 2009; Shengxi Wu = **middle author**):
    1. `SW-STAT-001`: Reported *"no significant effects of treatment [F (6, 280) = 2.473, p>0.05]"* → exact upper-tail **`p = 0.02396`** (`< 0.05`).
    2. `SW-STAT-002`: Reported *"interaction between treatment and day [F(12, 160) = 7.092, p>0.05]"* → exact upper-tail **`p = 2.84e-10`** (`< 0.0001`). Denominator df also shifts from `280` to `160` within the same two-way ANOVA.
- **Benign sequence exclusions:** Bacterial 16S rRNA primers (`PMC11411162` × 2, `PMC13200307` × 1), a sequencing adapter (`PMC13748661` × 1), two partial 13–15 nt matches (`PMC13651315`), and valid gene aliases (`BKCa`, `iNOS`, `Cd206`, `tuj1`, `GPR43`, `GPR109`, `IL-1β`).

---

## 4. Modality III: Legal OA Image Forensics (`96/99 = 97.0%` Clean; `3` Last/Corr Anomaly Papers / `2` Verified Pairs)

Strictly using legal open-access assets (`pmc-oa-opendata` AWS S3), **`99` OA papers** (`804` figure images, `5,556` usable atomic sub-panels) were screened across **`244,313` intra-paper pairs** and **`16,762` cross-paper candidates**, with **`22` high-resolution evidence plates** rendered and visually inspected (`3` prior published errata were segregated separately).

**`96/99` (`97.0%`) screened papers are CLEAN.** The **`3` papers with visually verified anomalies form `2` distinct pairs**, and **100% are live, unretracted papers where Shengxi Wu is last and corresponding author**.

### A. `SW-IMG-01` — Intra-Paper Panel Duplication (*Brain Sciences*, 2026)

![Brain Sciences 2026 Fig. 2B WT vs Shank3 KO visual evidence plate](figures/fig2_brainsci2026_fig2b_plate.jpg)

- **Paper:** *Viral-fMOST Reveals Region-Specific and Lateralized Remodeling of Whole-Brain GABAergic Neurons in Shank3 KO Mice* (*Brain Sciences*, 2026; PMID `43088310`; DOI `10.3390/brainsci16111194`; `PMC13801280`)
- **Role & Status:** Shengxi Wu **`11/11` (last, corresponding)** · **Unretracted, no PubMed-linked erratum**
- **Finding:** In **Figure 2B**, the `60 µm` 3D confocal z-stack labeled **`WT`** and the adjacent stack labeled **`Shank3 KO`** are **pixel-identical** across all somata, dendritic branches, and background puncta (4× Inferno diffmap shows only faint compression noise; CLAHE micro-grain zoom matches identically).
- **CV Metrics:** `inliers = 128` · **`HP-NCC = 0.974`** · **`Raw-NCC = 0.996`** · `overlap = 0.69` · `angle = 0.0°` · `scale = 1.00` · `flipped = False`
- **Controls:** Adjacent **Figure 2A** whole-brain sagittal images (`WT` vs `Shank3 KO`) show legitimately distinct brains.

### B. `SW-IMG-02` — Cross-Paper Three-Chamber Trajectory Reuse (*Front Psychiatry* 2019 vs *Front Cell Neurosci* 2019)

![Cross-paper three-chamber trajectory reuse evidence plate](figures/fig3_cross_paper_trajectory_plate.jpg)

| Attribute | Paper A (*Frontiers in Psychiatry* 2019) | Paper B (*Frontiers in Cellular Neuroscience* 2019) |
|---|---|---|
| DOI / PMCID / PMID | `10.3389/fpsyt.2019.00038` / `PMC6379301` / `30809159` | `10.3389/fncel.2019.00447` / `PMC6843030` / `31749684` |
| Author Role | Shengxi Wu **`13/13` (last, corresponding)** | Shengxi Wu **`11/11` (last, corresponding)** |
| Figure & Condition | **Figure 1C** (`KO`: `Empty / Milddle Chamber / Stranger`) | **Figure 5A** (`Shank3b−/− Con`: `Non-social / Social`, 3 wk post-viral injection from 4-wk-old mice) |
| Live Status | Unretracted, no erratum | Unretracted, no erratum |
| CV Metrics | `inliers = 15` · **`HP-NCC = 0.745`** · **`Raw-NCC = 0.768`** · `overlap = 0.76` · `angle = 0.1°` · `scale = 1.30` | `"Milddle Chamber"` label removed while retaining identical underlying trajectory map |

- **Visual reading:** Every loop, crossing, and path turn of the mouse tracking trajectory in Paper A **Figure 1C (`KO`)** is identically reused in Paper B **Figure 5A (`Shank3b−/− Con`)** representing a distinct cohort and experimental paradigm, with the misspelled `"Milddle Chamber"` label removed in the later publication.

### C. Cleared Benign Candidates (`96/99` Clean)

Visual inspection cleared `20` benign plates: generic bar-chart axes/labels (Plates `01–03`, `05–06`), shared experimental timeline cartoon schematics paired with distinct brain slices (Plates `07–12`), distinct bar charts (Plate `13`), same-brain RSP analysis views (Plate `14`), single-channel fluorescence vs Merge (Plates `16`, `18`), a shared hub gene `TMEM107` plotted across distinct cohorts (Plate `17`), and a shared coronal reference plane displaying distinct ROI boxes (`PIR` vs `RSP`).

---

## 5. Scope, Fairness & Deliverables

All findings rely exclusively on legally accessible public metadata and open-access files (PubMed, Europe PMC, Crossref, PMC OA S3, and public supplementary files), with zero paywall bypasses, clear authorship-role separation, and zero personal contact information. For potentially clerical primer mislabeling and prior seed records, independent verification against original laboratory records is recommended before attributing intent.

- **Summary Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Evidence Plate 1 (`SW-IMG-01`):** [fig2_brainsci2026_fig2b_plate.jpg](figures/fig2_brainsci2026_fig2b_plate.jpg) (*Brain Sciences* 2026 Fig. 2B)
- **Evidence Plate 2 (`SW-IMG-02`):** [fig3_cross_paper_trajectory_plate.jpg](figures/fig3_cross_paper_trajectory_plate.jpg) (*Front Psychiatry* 2019 vs *Front Cell Neurosci* 2019)
- **Chinese Dossier:** [README.md](../../具体案例/武胜昔_空军军医大学/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/武胜昔_空军军医大学/figures/fig1_career_and_audit_profile.png)
