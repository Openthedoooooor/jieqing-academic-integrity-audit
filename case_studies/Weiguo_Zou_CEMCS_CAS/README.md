**[简体中文](../../具体案例/邹卫国_中国科学院分子细胞科学卓越创新中心/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Weiguo Zou (Center for Excellence in Molecular Cell Science, CAS): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0003-2516-0302` · **Institution:** Center for Excellence in Molecular Cell Science / Shanghai Institute of Biochemistry and Cell Biology (CEMCS / SIBCB), Chinese Academy of Sciences (UCAS) · **Disambiguated Primary Corpus:** `121` papers (`2002–2026`, `88` homonyms purged; `52` last/corresponding authorships) · **Last Updated:** 2026-12-24

> **At a Glance:** Once `88` homonyms and non-skeletal entries are removed, Weiguo Zou's disambiguated bibliography (`n = 121` primary papers) records **`1` Retraction** (*J Clin Invest* 2019, `10.1172/jci124590`, last author `14/14`, **retracted February 2, 2026** via `10.1172/jci204387`), **`0` Expressions of Concern**, and **`1` partial Author Correction** (*Bone Res* 2021, `10.1038/s41413-021-00148-y` → `10.1038/s41413-021-00160-2`, which amended only a Fig. 3k title label and left its wrong-target `Setd2→Setd3` primers unaddressed). Across three legally open-access forensic modalities, the most striking finding sits inside the **Source Data Excel files**: four distinct **senior/corresponding-author** papers spanning five years (**2018–2022**) share an identical **`2×2` reciprocal qPCR housekeeping-cross pseudo-replication signature**—`(c3/c1)×(c4/c2) = 1.000000000000` to 12 decimal places—including a **newly uncovered 2018 *PLoS Biology* paper** (`10.1371/journal.pbio.2006522`). Including `8` duplicated 5-dp micro-CT BV cells in a 2025 *Nature Communications* paper (`10.1038/s41467-025-64361-7`), the senior/corresponding OA Excel anomaly rate is **`5/8` (`62.5%`)** versus `3/8` clean; separating non-senior middle-author collaborations yields `2/5` co-author L1s and `3/5` clean (`6/13 = 46.2%` clean overall). Sequence BLAST screening (`46` OA XMLs, `152` unique oligos) confirms **`2` wrong-target primer papers** (alongside **`0/47`** ICLAC v14 cell-line issues and **`0/47`** closed-form table math errors). By contrast, **`55/55` (`100.0%`)** legally harvested OA image PDFs (`3,044` valid atomic panels, `94,505` pairs, `28/28` 300-DPI Inferno diffmap plates inspected) are **clean**, with zero confirmed image duplications.

![Weiguo Zou Full-Career Three-Modality Integrity Audit Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation & Official Publication Record

Sound integrity audits begin by removing same-name contamination and separating prior publisher actions from newly identified evidence. Anchored to ORCID `0000-0003-2516-0302`, OpenAlex profile `A5022404028` (`122` works), and `197` PubMed XML records, `211` unified candidates were screened.

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw unified candidates | `211` | ORCID (`19` DOIs) + OpenAlex `A5022404028` (`122`) + PubMed (`197` XMLs) |
| Purged homonyms & non-matches | `88` | `86` unverified initial-only `W. Zou` + `2` non-skeletal homonyms (`advs.202204906`, `jhazmat.2021.125321`) |
| Standalone notice records | `2` | `1` Retraction Notice (`10.1172/jci204387`) + `1` Correction (`10.1038/s41413-021-00160-2`) |
| **True primary career corpus** | **`121`** | Peer-reviewed primary articles & reviews (`2002–2026`) |
| **Senior / corresponding roles** | **`52`** | `30` `last_and_corr` + `20` `co_corr_nonlast` + `2` `last_only` |
| **Other author positions** | **`69`** | `55` `middle` + `12` `first` + `2` `unknown` |
| **Official Retractions / EOCs** | **`1` / `0`** | *J Clin Invest* 2019 (`10.1172/jci124590`), **retracted Feb 2, 2026**; zero EOCs |
| **Official Author Corrections** | **`1`** | *Bone Res* 2021 (`10.1038/s41413-021-00148-y` → `10.1038/s41413-021-00160-2`, partial) |

> **Disambiguation catch:** *Journal of Clinical Investigation* 2019 (`10.1172/jci124590`, PMID `30830877`, Weiguo Zou `#14/14` last author) initially lacked affiliation text in PubMed XML and was temporarily filtered out. Cross-checking the standalone **February 2, 2026 Retraction Notice** `10.1172/jci204387` (PMID `41623171`, `PMC12867159`) restored it verbatim to the primary ledger. Notably, this retraction was surfaced via PubMed `RetractionIn/RetractionOf` links; Crossref's `updated-by` field returned `None`.

Underlying sanitized tables: [career_ledger_121.csv](../../具体案例/邹卫国_中国科学院分子细胞科学卓越创新中心/tables/career_ledger_121.csv) · [official_notices_2.csv](../../具体案例/邹卫国_中国科学院分子细胞科学卓越创新中心/tables/official_notices_2.csv) · [verified_anomalies_and_controls.csv](../../具体案例/邹卫国_中国科学院分子细胞科学卓越创新中心/tables/verified_anomalies_and_controls.csv).

---

## 2. Modality I: OA Source Data Excel Forensics (`5/8` Senior L1, `6/13` Clean Overall)

Across `48` open-access candidates checked, **`13` papers (`25` `.xlsx` workbooks)** were legally downloaded and inspected directly at the raw `xl/worksheets/*.xml` `<v>` and `<f>` layer.

### A. Four-Paper, Five-Year (2018–2022) Systemic `2×2` qPCR Reciprocal Ratio Lock

Across four independent **senior/corresponding-author** papers from the Zou laboratory, formula-free qPCR replicate columns obey an exact reciprocal identity across multiple genes:

$$\frac{c_3}{c_1} \times \frac{c_4}{c_2} = 1.000000000000$$

Mathematically, this 12-decimal-place lock is consistent with taking a `2×2` Cartesian cross of two target measurements against two housekeeping measurements, inflating `n = 2` biological replicates to `n = 4`.

### B. Confirmed Raw OOXML L1 Findings (`7/13`: `5` Senior/Corr + `2` Fairly Separated Middle-Author)

| Year | Journal | DOI | Pos / Role | Discovery Status | Workbook / `<f>` | Exact Raw OOXML Coordinates & Verbatim Evidence |
|---|---|---|---|---|---|---|
| 2018 | *PLoS Biol* | `10.1371/journal.pbio.2006522` | `6/6` **last+corr** | **NEW L1** | `s001.xlsx` (`16` summary `<f>`, `0` in data rows) | `Figure 7C` (`sheet20.xml`): **KO (`F3:I6`)** locks all 4/4 genes (`i1, i5, i7, i14`) to `H/F = 0.9450670903`, `I/G = 1.0581259366`, prod = **`1.000000000000`** (12 dp exact). **WT (`B3:E6`)** shares the lock (`D3/B3 = 1.07484135`, `E3/C3 = 0.93036986`, prod = `1.00000000`). |
| 2019 | *PLoS Biol* | `10.1371/journal.pbio.3000350` | `10/11` **co-corr** | Seed re-verified | `s019.xlsx` (`0` in data rows) | `Figure S5A!B3:M6` (`sheet21.xml`): 12-dp cross-gene/cross-timepoint ratio lock across `Irx5/Alp/Osterix` (`D4/D0 == D10/D7`). `Figure S5B!B3:M6` (`sheet22.xml`): **`10` verbatim `D0==D3` / `D1==D5` duplicates** (`Irx5`, `Cebpa`, `Pparg1`). |
| 2020 | *Nat Commun* | `10.1038/s41467-019-14146-6` | `6/6` **sole corr last** | Senior re-verified | `MOESM4` (`0` `<f>`) | `Figure S5!E13:L19` (`sheet10.xml`): 6/7 genes (`piezo1, alp, runx2, osx, bglap, bsp`) lock identically to WT `G/E = 1.042396, H/F = 0.959328` (prod = `1.000000`) & Prx1-CKO `K/I = 0.974321, L/J = 1.026356` (prod = `1.000000`); `col1a1` (`R14`) is also reciprocal (`0.99999975 / 1.00000082`). |
| 2022 | *Nat Commun* | `10.1038/s41467-022-32138-x` | `9/9` **last+corr** | Seed re-verified | `MOESM4` (`0` `<f>`) | `Figure7!A17:L18 == A19:L20` (`sheet11.xml`): **`12` verbatim duplicated 6-dp floats** (`n=2 → n=4` block doubling). `Figure S3!C21:J25` (`sheet14.xml`, labeled `Figure S1 l`): exact 5-gene `2×2` reciprocal ratio lock (`Col2, Acan, Adamts5, Sox6, Sox9`). |
| 2025 | *Nat Commun* | `10.1038/s41467-025-64361-7` | `18/18` **last+corr** | Seed re-verified | `MOESM6` (`0` `<f>`) | `Figure 5!C8:F9 == C10:F11` (`sheet5.xml`, labeled `Figure5I`): **`8` verbatim duplicated 5-dp micro-CT BV cells** across 4 groups (`R8==R10: [0.1338, 0.28934, 0.16865, 0.24057]`; `R9==R11: [0.16672, 0.32466, 0.2665, 0.35299]`). |
| 2026 | *Nat Neurosci* | `10.1038/s41593-026-02422-w` | `13/17` *middle* | Co-author L1 | `MOESM8` (`0` `<f>`) | *Fair attribution: non-senior co-author.* `Extended Data Fig.3!B3:D18 vs G3:I18`: **`33/46`** exact integer tail-lock shifts between `MAP2` and `Nissl`. |
| 2023 | *Nature* | `10.1038/s41586-023-06519-1` | `20/25` *middle* | Co-author L1 | `MOESM4` (`0` `<f>`) | *Fair attribution: non-senior co-author.* `Extended Fig10!D38:G38 == D39:G39`: `wt == mfge8-/-` Tb.Sp `[0.224, 0.225, 0.2049, 0.2209]`. |

> **Fair attribution summary:** Among **senior/corresponding** OA Excel papers (`n = 8`), **`5/8` (`62.5%`)** show confirmed raw OOXML L1 anomalies and **`3/8` (`37.5%`)** are clean. Among **middle-author** OA Excel papers (`n = 5`), **`2/5` (`40.0%`)** carry co-author L1 anomalies and **`3/5` (`60.0%`)** are clean. Overall, **`6/13` (`46.2%`)** harvested OA Excel papers audited clean.

### C. Verified Clean Controls (`6/13 = 46.2%`)

| Year | Journal | DOI | Role | Workbooks | Verdict & Exclusion Notes |
|---|---|---|---|---:|---|
| 2025 | *Nat Commun* | `10.1038/s41467-025-63343-z` | `last_and_corr` | `3` | Clean control (0 flagged sheets) |
| 2023 | *Bone Res* | `10.1038/s41413-023-00269-6` | `last_and_corr` | `1` | Clean control (0 flagged sheets) |
| 2023 | *STTT* | `10.1038/s41392-023-01546-w` | `co_corr_nonlast` | `1` | Clean control (benign 1-dp `log2` proteomics coincidence `[8.4, 8.3, 8.5, 8.1]` in 1,000+ row MitoCarta 3.0 tables) |
| 2024 | *Nat Commun* | `10.1038/s41467-024-46095-0` | `middle` | `1` | Clean control (0 flagged sheets) |
| 2022 | *Nat Commun* | `10.1038/s41467-022-32868-y` | `middle` | `1` | Clean control (0 flagged sheets) |
| 2021 | *Nat Commun* | `10.1038/s41467-021-24376-2` | `middle` | `1` | Clean control (`Ext Fig.7f` fractional digits are exact multiples of `1/7`) |

---

## 3. Modality II: Sequence BLAST & Full-Text XML (`2` Wrong-Target Primer Papers)

Across **`46` legally harvested PMC JATS XML full texts**, `159` oligo occurrences (**`152` unique sequences**) were screened via `blastn-short` against `human_refseq_rna`, `mouse_refseq_rna`, `hg38`, and `mm39` (including `chrM`).

### A. Confirmed Wrong-Target Primer Papers (`2` Papers, Both Exact `0 mm` Matches)

1. **Seed Re-Verified · Half-Patched Erratum — *Bone Research* 2021 (`10.1038/s41413-021-00148-y` | `PMC8185073` | last `9/9` + corr)**
   Primers labeled for mouse **`Setd2`** (H3K36me3 methyltransferase) match mouse **`Setd3`** (`NM_001364266.1`, actin histidine methyltransferase) with zero mismatches:
   - Sense `5′-AAATCAGGTACTGGGGCTACA-3′` (21 nt) → **`Setd3` `250..270 (+)` (`21/21`, `0 mm`)**; zero match to `Setd2`.
   - Anti-sense `5′-GGCCCATTTCATTAGATCAGGGA-3′` (23 nt) → **`Setd3` `477..455 (−)` (`23/23`, `0 mm`)**; zero match to `Setd2`.
   - Predicted amplicon: **`228 bp`** exact on mouse `Setd3`. The **July 26, 2021 Author Correction** (`10.1038/s41413-021-00160-2` / `PMC8313643`) fixed **only the Fig. 3k title label** (`Nsd1f/f;Col2-Cre`) and left the `Setd2→Setd3` primers unaddressed.

2. **Net-New Discovery · Cross-Species Primer Swap — *Bone Research* 2024 (`10.1038/s41413-024-00364-2` | `PMC11484961` | `11/12`, NOT first/last; listed as co-corresponding with Zhenlin Zhang in PubMed metadata)**
   Primers claimed for mouse `mCcn2` (`mCcn2-qF` / `mCcn2-qR`) actually form an exact **`91-bp` human `CCN2` amplicon** (`NM_001901.4`), with **zero alignment** of the forward primer to mouse `Ccn2` (`NM_010217.2`):
   - `mCcn2-qF` (`5′-CTGCAGGCTAGAGAAGCAGAG-3′`, 21 nt) → **human `CCN2` `881..901 (+)` (`21/21`, `0 mm`)**; **zero match** to mouse `Ccn2`.
   - `mCcn2-qR` (`5′-GATGCACTTTTTGCCCTTCT-3′`, 20 nt) → **human `CCN2` `971..952 (−)` (`20/20`, `0 mm`)** (overlapping `hCCN2-qF` at `954..973` on the complementary strand).
   - No correction or notice exists as of `2026-12-24`.

### B. Negative Screens & Benign Exclusions

- **ICLAC v14 cell-line screening:** **`0/47`** OA XMLs flagged (`452` Table-1 entries scanned).
- **Closed-form `OR/HR/RR` table math:** **`0/45`** XMLs flagged with hard mathematical errors.
- **Benign exclusions:** `shCdh1` → `FZR1` (official HGNC symbol for APC/C activator CDH1), `Dcamkl1` → `Dclk1`, `ef1α` → `Eef1a1`, `mBglap` → `Bglap2/3`, cloning/T7 5′ overhangs, and bisulfite MSP primers.

---

## 4. Modality III: Legal OA Image Forensics (`55/55` PDFs Clean)

Strictly using legal open-access sources (public `pmc-oa-opendata` AWS S3 and HTTP-200 publisher OA PDFs; zero paywall or 403 bypasses), **`56` of `85`** OA targets were harvested (**`29/85`** unavailable or HTTP 403 outside legal OA scope). **`55` PDFs** yielded **`3,044` valid atomic sub-panels** (`3,011` RootSIFT-indexed), checked across **`90,005`** exhaustive intra-paper pairs, **`2,000`** BoVW/FLANN cross-paper pairs, and **`2,500`** horizontal-flip pairs (`94,505` total pairs).

- **Visual adjudication:** Every one of the **`28/28`** rendered 300-DPI Inferno diffmap plates was visually inspected and rejected as benign: repeated text/axis labels (`8`), PDF overlay layers (`6`), schematic icons (`5`), same-FOV fluorescence channel split/merge (`2`), distinct bar charts sharing a template (`2`), *PLOS Biology* journal logo (`1`, the sole cross-paper hit), nested sub-crop (`1`), distinct microscopy images sharing text labels (`1`), distinct Circos plots (`1`), and distinct genomics heatmaps (`1`).
- **Outcome:** **`0`** confirmed image duplications, **`0`** undisclosed control reuses, and **`0`** unresolved candidates (**`55/55 = 100.0%` clean**).

---

## 5. Scope, Fairness & Deliverables

All findings draw exclusively on legally accessible public sources (PubMed, Crossref, OpenAlex, PMC OA S3, and HTTP-200 OA supplements/PDFs) with zero paywall bypasses, zero PDFs stored in this dossier, and zero personal contact information.

- **Deliverables:** [career_ledger_121.csv](../../具体案例/邹卫国_中国科学院分子细胞科学卓越创新中心/tables/career_ledger_121.csv) · [official_notices_2.csv](../../具体案例/邹卫国_中国科学院分子细胞科学卓越创新中心/tables/official_notices_2.csv) · [verified_anomalies_and_controls.csv](../../具体案例/邹卫国_中国科学院分子细胞科学卓越创新中心/tables/verified_anomalies_and_controls.csv) · [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png)
