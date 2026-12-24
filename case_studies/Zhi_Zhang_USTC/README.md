**[简体中文](../../具体案例/张智_中国科学技术大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Zhi Zhang (USTC): Full-Career Multi-Modal Scientific Integrity Audit Dossier

> **Subject**: Zhi Zhang (张智), Division of Life Sciences and Medicine, University of Science and Technology of China (USTC) / Department of Anesthesiology & Pain Medicine, First Affiliated Hospital of USTC  
> **Identifier**: ORCID `0000-0002-4205-3181` (manually disambiguated from the severely contaminated OpenAlex cluster `A5100410690`)  
> **Audit Date**: 2026-12-24 · **Access Boundary**: 100% legal Open Access (Springer Nature raw OOXML/`.xls` Source Data, PMC JATS XML, AWS S3 `pmc-oa-opendata` imagery; **0 stored PDFs, 0 owner PII**)

---

## Executive Summary

Lift a single anomalous spreadsheet out of a twenty-year career and it is easy to overstate the problem; flatten a multi-laboratory collaboration into a single author's name and it is just as easy to misattribute blame. A complete, three-modality audit of neuroscientist **Zhi Zhang** at the University of Science and Technology of China (USTC)—spanning raw Excel Source Data, primer/RNA sequences and XML text, and open-access figures—reveals a **sharply stratified picture**.

Strict zero-homonym disambiguation purged **`1,205` non-target records** from `1,327` raw candidates, including **`116` homonyms erroneously merged inside OpenAlex's own author profile (`A5100410690`)** (soil science, building engineering, IEEE, food chemistry, Fudan University, and Amsterdam UMC papers). Across the resulting **`117–118` verified USTC neuroscience primary papers (2005–2026)**, the official publication record stands at **`0` retractions, `0` expressions of concern (EOCs), and `7` published corrections/errata**.

Across all three forensic modalities, the evidence separates cleanly:

1. **Open-Access Image Forensics — 100% Clean (`46/46`)**: Exhaustive RootSIFT + RANSAC + high-pass normalized cross-correlation screening over **`2,802` atomic sub-panels** and **`131,858` pairs** (`118,983` intra-paper, `12,875` cross-paper) yielded **`0` confirmed L1/L2 image duplications**. All **`27/27`** top diverse Inferno diffmap plates inspected visually resolved as benign axis labels, schematics, chart templates, or same-slice multi-channel fluorescence splits.
2. **Cell-Line & Statistical Integrity — 100% Clean (`65/65`)**: Body-text screening of all `65` legal OA PMC JATS XMLs against the official `ICLAC v14` registry (`576` Table-1, `64` Table-2 entries) found **`0` verified hits**. Automated statistical consistency checking (`statcheck`) verified **`265` *t/F* tests with `0` decision mismatches**, and case-sensitive closed-form ratio checks (`OR/HR/RR`) returned `0` alerts.
3. **Source Data Excel & Primer Sequence Findings — Stratified by Authorship Role**:
   - Across all confirmed Source Data Excel anomalies (`4` verified seed L1s + `1` new *Communications Biology* 2026 cross-panel `900`-cell duplicate + `1` qualified shared-cohort review in *Nature Communications* 2025 `s41467-025-58851-x`) and the `1` primer-BLAST L1 (*Frontiers in Cellular Neuroscience* 2022 `IL6 → Agtr2`, `21/21` `0`-mismatch pair), **Zhi Zhang is last + co-corresponding author on only ONE Excel L1 paper (`10.1038/s42255-022-00688-5`, *Nature Metabolism* 2022)**.
   - On every other flagged paper, he is **co-corresponding non-last**, sharing senior authorship with collaborating USTC laboratories.
   - Conversely, **`3/4` (75%) of his newly audited last + co-corresponding OA Excel papers are completely clean** (*Nat Metab* 2023, *Nat Commun* 2026, *Acta Pharmacol Sin* 2026), and **`4/5` (80%) of sequence-bearing OA papers are completely clean**.

> **Scope & Fairness Statement**: This dossier renders neither administrative findings nor moral judgments. Without access to laboratory notebooks, raw instrument exports, or formal author responses, it serves as a reproducible public ledger: pinpointing specific workbooks and reagent sequences that warrant technical clarification while giving full weight to clean companion workbooks, clean image/statistical screens, and exact authorship boundaries.

![Zhi Zhang (USTC) full-career authorship stratification and multi-modal audit scorecard](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Zero-Homonym Disambiguation & Career Denominators

Because "Zhi Zhang" is among the most common names in biomedical publishing, relying uncritically on aggregated database clusters introduces severe error. This dossier anchors every record via ORCID `0000-0002-4205-3181`, PubMed affiliation/neuroscience cross-checks, and verified continuity with his MD Anderson Cancer Center postdoctoral period (Zhizhong Z. Pan lab, 2010–2013).

| Metric | Excel / Career Ledger | Seq / XML Ledger | Image Audit Ledger | Notes |
|---|---:|---:|---:|---|
| Raw candidate records | 1,327 | 749 (215 OA + 534 PM) | — | Same ORCID anchor across all three modalities |
| Homonyms purged | **1,205** | 463 | All non-neuro homonyms | Incl. **114–116** polluted inside OpenAlex `A5100410690` |
| **Verified primary / review corpus** | **117** | **118** | 99 (2010–2026) | Minor delta reflects 2005–2008 co-authored papers & standalone errata filtering |
| Standalone erratum records | 5 | 4 (separate erratum PMIDs) | 4 | Excluded from primary-paper denominator |
| **Retractions** | **0** | **0** | **0** | Verified via live PubMed & Crossref |
| **Expressions of Concern (EOCs)** | **0** | **0** | **0** | Verified via live PubMed & Crossref |
| **Primary papers with corrections** | **7** | **7** | — | Listed in full below |

> **Authorship Role Note (`career_ledger_117.csv`)**: Exact row-level classification across the `117` primary papers gives **14 Last + Co-Corr**, **34 Co-Corr Non-Last** (including `10.1038/nm.2442`, *Nature Medicine* 2011, where he is first and co-corresponding), **8 Last Only (Non-Corr)**, **5 First Only**, and **56 Middle**.

---

## 2. Official Editorial Notice Census (0 Retractions · 0 EOCs · 7 Corrections)

Dual PubMed `CommentsCorrections` and Crossref `updated-by` verification confirms **zero retractions and zero EOCs**, alongside **7** primary papers carrying published corrections or errata (full table: [`official_notices_7.csv`](../../具体案例/张智_中国科学技术大学/tables/official_notices_7.csv)):

| Year | Journal | Primary DOI (PMID) | Zhi Zhang Position / Role | Notice Type | Correction DOI |
|---:|---|---|---|---|---|
| 2019 | *Nature Neuroscience* | `10.1038/s41593-019-0468-2` (`31451801`) | 26/26 (Last + Co-Corr) | Correction | `10.1038/s41593-019-0522-0` |
| 2019 | *Pain Research and Management* | `10.1155/2019/1648919` (`30809320`) | 5/6 (Middle) | Corrigendum | `10.1155/2021/9760961` |
| 2022 | *Nature Metabolism* | `10.1038/s42255-022-00633-6` (`36109623`) | 9/14 (Middle, Wei Xiong lab) | Correction (Sep 2026) | `10.1038/s42255-026-01602-z` |
| 2023 | *Immunity* | `10.1016/j.immuni.2022.12.017` (`36693372`) | 18/26 (Middle) | Erratum (May 2023) | `10.1016/j.immuni.2023.03.019` |
| 2023 | *Nature Metabolism* | `10.1038/s42255-023-00866-z` (`37592008`) | 14/14 (Last + Co-Corr) | Correction (Nov 2026) | `10.1038/s42255-026-01648-z` |
| 2025 | *Cell Reports* | `10.1016/j.celrep.2025.116734` (`41417730`) | 19/20 (Co-Corr Non-Last) | Erratum (Feb 2026) | `10.1016/j.celrep.2026.117070` |
| 2026 | *Science* | `10.1126/science.ady6455` (`41855333`) | 17/17 (Last Only) | Correction (Sep 2026) | `10.1126/science.ael2773` |

---

## 3. Raw OOXML Source Data Excel Forensics (15 Papers, 79 Workbooks)

All 15 Nature Portfolio papers with legal OA Source Data Excel files were audited directly from raw `xl/worksheets/*.xml` (or `xlrd` for legacy `.xls`), without relying on visual screenshots.

### 3.1 Confirmed L1 Findings & New Review Items (Stratified by Authorship)

| DOI (Year / Journal) | Pos / N | Role (Corresponding Authors) | WBs / `<f>` | Verdict | Key Verbatim Evidence |
|---|---:|---|---:|---|---|
| `10.1038/s42255-022-00688-5`<br>(2022 *Nat Metab*) | **11 / 11** | **Last + Co-Corr**<br>(Ji Liu, Jun-Ma Yu, Xia Zhu, **Zhi Zhang**) | 15 / 3 | **CONFIRMED L1** | `MOESM7` sheet `Fig. 2b`: **`E4:E17 == Q4:Q17`** — **14 consecutive 5-decimal floats** identical across columns separated by 12 positions in the same panel (`7.613333, 9.283333, 16.86333, 4.21, 3.703333, ...`). `MOESM6` `Fig. 1m` holds 3 benign `=SUM()` formulas. |
| `10.1038/s41467-025-68057-w`<br>(2026 *Nat Commun*) | 11 / 14 | **Co-Corr (Non-Last)**<br>(**Zhi Zhang**, Wei Wang, Qi-Xin Zhou, Xia Zhu) | 1 / 0 | **CONFIRMED L1** | `MOESM7` sheet `ED Fig. 13`: mathematically impossible identity — **`Post/Pre` ratio** (`C11:C15`, `D11:D15`) equals **`Post-Pre (s)` difference** (`C18:C22`, `D18:D22`) verbatim to 6 decimal places across all 10 mice (`0.773331, 0.786771, 0.735212`; `0.841829, 0.744789, 0.836679`). |
| `10.1038/s41467-025-67765-7`<br>(2025 *Nat Commun*) | 8 / 10 | **Co-Corr (Non-Last)**<br>(Xiaoqing Chai, **Zhi Zhang**, Sheng Wang, Peng Cao) | 1 / 0 | **CONFIRMED L1** | `MOESM8` sheet `Fig1`: adjacent columns **`K4:K8 == L4:L8`** (5 consecutive identical floats: `46.51, 20.69, 66.37, 77.33, 63.235`) while row 3 differs (`171.52` vs `182.85`). (`Fig S10` transpose dismissed as benign.) |
| `10.1038/s41467-025-57050-y`<br>(2025 *Nat Commun*) | 10 / 12 | **Co-Corr (Non-Last)**<br>(**Zhi Zhang**, Wenjuan Tao, Xia Zhu) | 1 / 0 | **CONFIRMED L1** | `MOESM14` sheet `Fig.1`: **`AH17:AH24 (Saline BL) == AI17:AI24 (Saline CFA)`** across all 8 mice (`0, 0.333333, 0.666667, 0, 1, 0.333333, 0.333333, 0.333333`). Also `Fig. 4 P21:P26 == Fig. 6 Q21:Q26` (`hM4Di`: `25.41, 22.98, 18.88, 16.87, 25.28, 15.96`). |
| `10.1038/s42003-026-11086-y`<br>(2026 *Commun Biol*) | 16 / 19 | **Co-Corr (Non-Last)**<br>(**Zhi Zhang**, Yan Jin, Yu Mao, Guanghong Xu) | 2 / 0 | **NEW FLAG (900-cell review)** | `MOESM5`: **`Figure 4K E2:G301 == Figure 4P E2:G301`** — all **900 cells** of `SINE+EXE-1/2/3` are verbatim identical (`-6.73, -6.07, -5.44; ...`) while `SINE-1/2/3` (`B2:D301`) differ completely (`1.83` vs `0.55`). Shared running-distance covariates in `Supp Fig 4C/6C/11G` are benign cohort reuse. |
| `10.1038/s41467-025-58851-x`<br>(2025 *Nat Commun*) | 8 / 10 | **Co-Corr (Non-Last)**<br>(**Zhi Zhang**, Juan Li, Peng Cao) | 1 / 0 | **QUALIFIED REVIEW** | `MOESM4`: `Figure 6` and `Supp Fig 9` match across `mCherry` columns; `Figure 2 C6:G6 == Supp Fig 7 C8:G8` (`2.12439, 2.42439, 2.40244, 3.07317, 4.26585`). Likely shared cohort plotted across main and supplementary panels; merits legend verification. |
| `10.1038/s41467-024-44704-6`<br>(2024 *Nat Commun*) | 10 / 12 | **Co-Corr (Non-Last)**<br>(**Zhi Zhang**, Peng Cao, Yan Jin) | 4 / 0 | **NOT RE-TRIGGERED** | 4 workbooks, `0` formulas, `0` exact duplicate 5-cell vectors in raw XML scan (prior seed flag may reflect a shorter block or non-exact-duplicate check). |

### 3.2 Clean Control Workbooks & Other-Lab Separation

| DOI (Year / Journal) | Pos / N | Role | WBs / `<f>` | Verdict | Notes |
|---|---:|---|---:|---|---|
| `10.1038/s42255-023-00866-z` (2023 *Nat Metab*) | 14 / 14 | **Last + Co-Corr** | 15 / 0 | **CLEAN CONTROL** | `E Fig. 8d` rows 8–9 match = plateaued cumulative counts divided by 3 (benign). Nov 2026 correction logged. |
| `10.1038/s41467-026-72214-0` (2026 *Nat Commun*) | 14 / 14 | **Last + Co-Corr** | 1 (`.xls`) / 0 | **CLEAN CONTROL** | 14 sheets parsed via `xlrd`; repeats are discrete quantized von Frey filament force thresholds (benign). |
| `10.1038/s41401-026-01907-5` (2026 *Acta Pharmacol Sin*) | 9 / 9 | **Last + Co-Corr** | 1 / 0 | **CLEAN CONTROL** | 0 formulas, 0 duplicate 5-cell vectors. |
| `10.1038/s41467-023-40860-3` (2023 *Nat Commun*) | 12 / 14 | Co-Corr (Non-Last) | 2 / 0 | **CLEAN CONTROL** | 0 formulas, 0 high-precision duplicate vectors. |
| `10.1038/s42255-022-00633-6` (2022 *Nat Metab*) | 9 / 14 | Middle (Wei Xiong lab) | 17 / 0 | **CLEAN CONTROL** | 0 formulas, 0 high-precision duplicates. Sep 2026 correction logged. |
| `10.1038/s41467-024-52815-3` (2024 *Nat Commun*) | 8 / 14 | Middle (Ji Liu lab) | 1 / 28 | **CLEAN CONTROL** | 28 benign `=D5-C5` / `=AVERAGE()` formulas. |
| `10.1038/s41467-026-79778-x` (2026 *Nat Commun*) | 13 / 16 | Middle (Li Bai lab) | 1 / 16 | **CLEAN CONTROL** | 16 benign `=AVERAGE()` formulas; `Fig.3e` plateaued cumulative food intake (benign). |
| `10.1038/s41590-025-02081-2` (2025 *Nat Immunol*) | 15 / 18 | Middle (Zusen Fan lab) | 16 / 0 | **OTHER-LAB CHECK** | 5-float match (`1.021, 1.086, 1.036, 0.912, 0.984`) belonging to Zusen Fan cohort — **NOT attributed to Zhi Zhang lab**. |

---

## 4. Primer/siRNA BLAST, ICLAC v14 & Statistical Checks

- **Primer / siRNA / sgRNA BLAST (`4/5 = 80.0%` Clean)**: From `65` legal OA PMC JATS XMLs and `17` Springer Nature ESM files, `5` papers carried sequences (`52` unique oligos), audited against local `mm39_rna_chrM` / `hg38_rna_chrM` / `rat_rna_chrM` and live NCBI `refseq_rna` (`JSUK9WD0014`) + `nt` (`JSUMM3TG014`).
  - **Single L1 Finding (`PMC9337222` / `PMID:35910255` / `10.3389/fncel.2022.898346`, *Front Cell Neurosci* 2022; `#5/6` Co-Corr Non-Last)**: Primers declared for mouse **`IL6`** (`F: 5′-GCCAACATTTTATTTCCGGGA-3′`, `R: 5′-CCACTGAGCATATTTCTCGGG-3′`) match mouse **`Agtr2` (`NM_007429.5`)** at **`21/21` (`0` mismatches)** on both strands, forming a textbook **`94 bp`** amplicon (`695–788`). Control primers (`TNFα`, `IL-1β`) are strictly on-target. Currently **unretracted with no erratum**.
  - **4 Clean Sequence Controls**: `PMC11452707` (`Crhr2-Cre`), `PMC6199378` (15 mammalian primers on-target; 9 bacterial 16S primers excluded as non-mammalian targets), `PMC8219131` (7 `Cbln1` primers on-target; 9 novel `lncRNA-PM`/RACE oligos excluded as non-reference transcripts), and `PMC5960646` (no full-length off-target match).
- **ICLAC v14 Cell-Line Scan (`65/65 = 100.0%` Clean)**: Official `iclac_v14.xlsx` (`576` Table-1, `64` Table-2 entries) produced 2 raw string hits, both acquitted (`CCL3` cytokine protein name; `Yamada` literature citation).
- **Statcheck & Closed-Form Math (`65/65 = 100.0%` Clean)**: `265` *t/F* tests returned **`0` decision mismatches**; case-sensitive `OR/HR/RR` screening purged `13` lowercase `"or"` false positives with **`0` alerts**.

---

## 5. Legal OA Image Forensics (`46/46 = 100.0%` Clean)

Legally harvested from AWS S3 `pmc-oa-opendata` (`44` papers) and direct HTTP-200 OA PDFs (`2` papers), covering **`262` native figures** and **`2,802` atomic sub-panels**:

- Exhaustive intra-paper pairs (`IoA < 0.35`): **`118,983`**
- Cross-paper FLANN descriptor-vote pairs (`>= 5` hits): **`12,875`**
- Raw geometric hits: `2,420` (`2,333` intra / `87` cross); auto-tagged `101` same-figure fluorescence splits and `4` inset zooms
- Visual inspection of **`27/27`** top diverse plates (side-by-side / Cyan-Red / 4× Inferno diffmap): **all `27` ruled benign** (`23` axis labels/templates/schematics, `4` label-frame/atlas overlays) — **`0` confirmed L1/L2 image duplications**.

---

## 6. Limitations & Fair Attribution

1. **Paywall Coverage Boundary**: `53` papers (`53.5%` of the image-audit denominator), including older paywalled *Cell*, *Nature Neuroscience*, *Neuron*, and *Science* articles, lacked legal OA access and were **not** downloaded or audited. No conclusions are extrapolated beyond the legal OA scope.
2. **Co-Corresponding Authorship Does Not Equal Bench Attribution**: Outside *Nature Metabolism* 2022 (`10.1038/s42255-022-00688-5`), Zhi Zhang is non-last on every flagged Excel or primer-sequence paper. Any technical follow-up should engage all co-corresponding and first authors jointly.
3. **Not a Finding of Misconduct**: Spreadsheet duplication, impossible metric identities, and swapped primer strings can reflect clerical errors, mislabeling, or deeper record-keeping failures; only original laboratory records can distinguish between them.

---

## 7. Companion Sanitized Data Tables

- [`career_ledger_117.csv`](../../具体案例/张智_中国科学技术大学/tables/career_ledger_117.csv) — Zero-homonym `117`-paper primary career ledger with exact authorship stratification
- [`official_notices_7.csv`](../../具体案例/张智_中国科学技术大学/tables/official_notices_7.csv) — `7` primary papers with published corrections/errata (`0` retractions, `0` EOCs)
- [`verified_anomalies_and_controls.csv`](../../具体案例/张智_中国科学技术大学/tables/verified_anomalies_and_controls.csv) — All confirmed Excel/BLAST findings, new cross-panel review flag, clean controls, and cross-modal summary rows
