**[简体中文](../../具体案例/江鹏_清华大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Peng Jiang (Tsinghua University): Full-Career Scientific Data Integrity Dossier

> **Subject**: Peng Jiang (江鹏), School of Life Sciences / Center for Life Sciences, Tsinghua University (previously PhD with Mian Wu at USTC; postdoctoral fellow with Xiaolu Yang at the University of Pennsylvania)  
> **Identifiers**: ORCID `0000-0002-4218-0092` · **Career span audited**: 2006–2026 (**54** disambiguated peer-reviewed papers)  
> **Evidence base**: Live PubMed / Crossref / OpenAlex publication records, raw OOXML inspection of legally open-access (OA) Springer Nature Source Data workbooks, OA image-forensics screening, and 26 PMC JATS XML full-text oligo BLAST and ICLAC v14 cell-line audits  
> **Structured tables**: [`career_ledger_54.csv`](../../具体案例/江鹏_清华大学/tables/career_ledger_54.csv) · [`official_notices_6.csv`](../../具体案例/江鹏_清华大学/tables/official_notices_6.csv) · [`verified_anomalies_and_controls.csv`](../../具体案例/江鹏_清华大学/tables/verified_anomalies_and_controls.csv)

---

## Executive Summary

Over the past decade, Peng Jiang's laboratory at Tsinghua University has published extensively on cancer metabolism and anti-tumour immunity in flagship venues including *Nature*, *Nature Metabolism*, *Nature Chemical Biology*, *Nature Microbiology*, and *Nature Cancer*. When that body of work is examined under a single disambiguated bibliography and consistent open-access standards, a sharp—and unusually lopsided—pattern emerges: **the integrity anomalies sit overwhelmingly in numerical Source Data spreadsheets, not in published images.**

First, **legal open-access image forensics returned zero confirmed duplications.** Across **21** OA papers with downloadable figure assets (**692** extracted atomic panels; **234,955** intra-paper and cross-paper pairs), visual inspection of the top **30** difference-map plates cleared every high-scoring candidate. One apparent near-perfect match (`NCC = +0.994` in `PMC6224601`, *Nature Communications* 2018) proved to be a stacked PDF double-layer rendering artefact separated by just `0.1 pt`.

Second, **the official publication record already contains a full three-stage retraction escalation.** Among **54** strictly disambiguated career papers, **4 corresponding-author papers** carry **6 official publisher or editorial notices**. Most notably, *Nature Microbiology* (2025) moved within five months from an Author Correction (November 2025) to an Editorial Expression of Concern (December 2025) and finally to a **full Retraction (April 2026)**, stating that consistency in the Fig. 1d and 1e source data was *"too high for these results to originate from different samples."*

Third, **numerical Source Data anomalies are frequent—and include a previously unreported unretracted finding.** Across **12** Springer Nature papers with legally OA Source Data workbooks scanned directly from raw XML (**130 `.xlsx` files**), **6 papers (50.0%)** fall into the unretracted Priority/L1 category: five previously recorded seed papers re-verified verbatim, plus a **brand-new finding in *Nature Cancer* (2025)** (`10.1038/s43018-024-00892-0`), where `Ctrl` and `IFNα` replicate columns under `3 DAY` `ETV7 mRNA` are bit-for-bit identical to 16 decimal digits while `2 DAY` immediately above is distinct. Alongside those sit **1 retracted paper (8.3%)** (*Nature Microbiology* 2025), **1 qualified case (8.3%)** (*Nature* 2019), and **4 clean controls (33.3%)**.

Fourth, **full-text oligonucleotide BLAST, cell-line screening, and table-math audits uncovered zero fabricated sequences and zero undisclosed misidentified cell lines.** Across **26** legally OA PMC JATS XML full texts (**149** oligo instances; **145** unique sequences aligned against human and mouse RefSeq RNA, `GRCh38 chr12`, and live NCBI `core_nt` QBLAST), there were **`0` confirmed Tier-1 fabricated sequences** and just **`1` verified Tier-2 sequence-reporting error** (`PMC8223876`, *Front Cell Dev Biol* 2021, where the declared `ATF1` sgRNA pair cannot anneal and the sense spacer matches human `chr14 PARP2/RPPH1`). ICLAC v14 Table-1 screening yielded **`0/26` undisclosed misidentified cell lines** (`4/4` raw hits acquitted as growth media or a mitochondrial gene symbol), and closed-form `OR/HR/RR` table math found **`0` ratio entries** (`0` discrepancies).

Fair attribution remains essential. One of the five re-verified *Nature Communications* (2020) seed papers (`10.1038/s41467-020-15819-3`) lists Peng Jiang as a **middle author**, not corresponding author. And while bit-exact cross-condition duplication in a Source Data workbook is statistically extraordinary, published spreadsheets alone cannot identify who entered the values or whether the cause was inadvertent copy-paste or deliberate manipulation. Establishing that requires raw instrument files and institutional review.

![Peng Jiang Career Output, Official Notices and Data Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Strict Career Disambiguation (0% Homonym Contamination)

"Peng Jiang" is a common name in biomedical literature. Automated aggregation without manual checking introduces serious misattribution: OpenAlex record `A5038161005` merges papers from homonyms at Sichuan University/West China Hospital, Jiangsu University, Guangxi University of Traditional Chinese Medicine, and Rutgers University neuroscience. Conversely, the profile of NIH/NCI computational biologist Peng Jiang (ORCID `0000-0002-7828-5486`, `A5025010135`) leaks six Tsinghua-affiliated records.

Every candidate gathered from PubMed and OpenAlex (**278 records**) was individually disambiguated by institutional affiliation, co-author graph, and research topic:

| Disambiguation Metric | Count | Notes |
| --- | ---: | --- |
| Raw candidates (PubMed + OpenAlex) | 278 | Unified search spanning 2006–2026 |
| Homonyms and standalone notices purged | 224 | Separates NIH/NCI (`0000-0002-7828-5486`), Rutgers, and other homonyms |
| **True peer-reviewed career corpus** | **54** | USTC PhD → UPenn postdoc → Tsinghua SLS PI |
| — Corresponding / last-corresponding author | 25 | `corresponding`: 24; `corresponding_last`: 1 |
| — First author | 6 | Concentrated in PhD and early postdoctoral work |
| — Middle author | 23 | Collaborative studies across cancer biology and immunology |

The full 54-paper disambiguated ledger is available in [`career_ledger_54.csv`](../../具体案例/江鹏_清华大学/tables/career_ledger_54.csv).

---

## 2. Official Notice Census (4 Papers / 6 Notices)

Full PubMed and Crossref reconciliation shows that **4 of the 54 career papers** carry **6 official editorial or publisher notices**. **All 4 are corresponding-author papers.**

| Target Paper | Year | Role | Notice Type | Notice Date | Notice DOI | Scope |
| --- | ---: | --- | --- | --- | --- | --- |
| *Nature Microbiology* `10.1038/s41564-025-01985-x` | 2025 | corr (last) | **Author Correction** | 2025-11 | `10.1038/s41564-025-02188-0` | ED Fig. 7g actin blot replaced (described as accidental duplicate of ED Fig. 6g) |
| *Nature Microbiology* `10.1038/s41564-025-01985-x` | 2025 | corr (last) | **Editorial Expression of Concern** | 2025-12 | `10.1038/s41564-025-02195-1` | Identical values across groups in Fig. 1d/1e source data + ED Fig. 6g/7g actin similarity |
| *Nature Microbiology* `10.1038/s41564-025-01985-x` | 2025 | corr (last) | **Retraction Note** | 2026-04 | `10.1038/s41564-026-02307-5` | **Full retraction**: Fig. 1d/1e source-data consistency *"too high for these results to originate from different samples"* |
| *Cell Metabolism* `10.1016/j.cmet.2023.04.017` | 2023 | corr | **Published Erratum** | 2026-11-03 | `10.1016/j.cmet.2026.10.006` | PubMed-indexed erratum (`PMID 42869011`; no abstract text exposed in XML) |
| *PNAS* `10.1073/pnas.2019822118` | 2021 | corr | **Erratum (SI Correction)** | 2026-01-13 | `10.1073/pnas.2536995123` | Correction to Supporting Information (`PMID 41499409`) |
| *Nature* `10.1038/s41586-019-0996-7` | 2019 | corr | **Publisher Correction** | 2019-05-14 | `10.1038/s41586-019-1121-7` | Fig. 1c labels `p53+/+` and `p53-/-` inadvertently swapped; corrected online |

The *Nature Microbiology* (2025) retraction is particularly telling: escalation hinged not on image screening alone, but on **excessive consistency in numerical Source Data**. Our independent raw OOXML inspection of the same article's `MOESM25` workbook likewise surfaced cross-row, cross-panel 16-digit exact duplicates between `ED Fig. 7d` (VSV) and `ED Fig. 7e` (SeV) (for example, `C18:H18 == C26:H26` and `L18:Q18 == L26:Q26`).

---

## 3. Open-Access Source Data Excel Forensics (130 Workbooks)

We inspected the raw OOXML values and formula tags (`<f>`, distinguishing workbook-wide totals from sheet-level counts) across **130 `.xlsx` Source Data workbooks** spanning **12 legally OA Springer Nature papers**. For transparency, one additional master-ledger L1 seed—***Journal of Clinical Investigation* (2024) `10.1172/jci171788`** (`jci-134-171788-s030.xlsx`)—returned a 1,816-byte HTML redirect stub from PMC and was **not re-fetched**; it is retained outside the 12-paper denominator with its verified master-ledger `p21` vs `PCYT1B` finding noted separately.

### 3.1 Prevalence and Clean Denominators

Among the **12 Springer Nature OA papers** scanned directly:

- **Unretracted Priority / L1**: **6/12 (50.0%)** — five previously known seeds re-verified verbatim, plus **one new unretracted finding in *Nature Cancer* (2025)**. Five of the six are corresponding-author papers; one (*Nature Communications* 2020 `10.1038/s41467-020-15819-3`) is a **middle-author** paper.
- **Retracted ground truth**: **1/12 (8.3%)** — *Nature Microbiology* (2025), retracted April 2026.
- **Qualified**: **1/12 (8.3%)** — *Nature* (2019), carrying an existing 2019 Fig. 1c label correction; identical `3d`/`3e` values share the same `p53+/+ sictrl` and `sitriple` labels, consistent with shared reference/control data.
- **Clean controls**: **4/12 (33.3%)** — *Nature Metabolism* (2026), *Nature Communications* (2024), *Nature Cell Biology* (2021), and *Nature Communications* (2018). Reporting these clean controls anchors the denominator against selection bias.

### 3.2 Complete Audit Table (12 Scanned OA Papers + 1 PMC-Blocked Seed)

| Year | Journal | DOI | Role | Workbooks | `wb_<f>` | Verdict | Key Verified Evidence |
| ---: | --- | --- | --- | ---: | ---: | --- | --- |
| 2026 | *Nature Metabolism* | `10.1038/s42255-026-01586-w` | corr | 15 | 0 | **CLEAN** | Single 2-decimal coincidence (`delta=0.26`) ruled out |
| 2025 | *Nature Cancer* | `10.1038/s43018-024-00892-0` | corr | 18 | 81 | **NEW — PRIORITY** | **Unretracted**: `Fig. E2` `3 DAY` `ETV7 mRNA` `Ctrl` == `IFNα` 3/3 bit-exact to 16 digits (see §3.3) |
| 2025 | *Nature Microbiology* | `10.1038/s41564-025-01985-x` | corr (last) | 14 | 0 | **RETRACTED (Apr 2026)** | Independent XML scan corroborates 16-digit dupes in `MOESM25` `ED Fig. 7d/7e` |
| 2024 | *Nature Chemical Biology* | `10.1038/s41589-024-01690-6` | corr | 17 | 0 | **CONFIRMED L1 (Seed)** | `MOESM18` `Extended Fig.4a` matches documented GMP/SAM duplicate |
| 2024 | *JCI* | `10.1172/jci171788` | corr | 0* | — | **SEED L1 (not re-fetched)** | PMC returned HTML stub; retains verified `p21` vs `PCYT1B` 3/3 9-digit duplicate |
| 2024 | *Nature Communications* | `10.1038/s41467-024-44772-8` | corr | 3 | 4 | **CLEAN** | 704 raw hits are identical UniProt accession rows in a proteomics table |
| 2022 | *Nature Chemical Biology* | `10.1038/s41589-022-01052-0` | corr | 14 | 1,557 | **CONFIRMED L1 (Seed)** | `MOESM4` `Fig1a`: `OGDH` vs `MDH` 4/4 Ct values identical to 15–17 digits |
| 2022 | *Nature Metabolism* | `10.1038/s42255-022-00532-w` | corr | 15 | 855 | **CONFIRMED L1 (Seed)** | `MOESM12` `Ext Fig. 1i`: `ME2` vs `p53` 20/20 high-precision clones |
| 2021 | *Nature Cell Biology* | `10.1038/s41556-020-00615-4` | corr | 17 | 0 | **CLEAN** | 87 concentration axes + 1 legitimate shared `naive` baseline |
| 2020 | *Nature Communications* | `10.1038/s41467-020-15573-6` | corr | 1 | 2,332 | **CONFIRMED L1 (Seed)** | Hardcoded raw groups yielding identical SD (`0.11`) and constant shifts |
| 2020 | *Nature Communications* | `10.1038/s41467-020-15819-3` | **middle** | 1 | 11,212 | **CONFIRMED L1 (Seed)** | 5 integer-shifted 16-digit decimal-tail-locked Ct series (Fig. 4 vs Fig. 6) |
| 2019 | *Nature* | `10.1038/s41586-019-0996-7` | corr | 13 | 2,977 | **QUALIFIED** | Existing 2019 Fig. 1c label correction; `3d`/`3e` share `p53+/+ sictrl` label |
| 2018 | *Nature Communications* | `10.1038/s41467-018-07127-8` | corr | 2 | 0 | **CLEAN** | Zero raw alerts across 2 workbooks |

### 3.3 New Unretracted Finding: *Nature Cancer* (2025) `10.1038/s43018-024-00892-0`

In workbook `43018_2024_892_MOESM13_ESM.xlsx`, sheet **`Fig. E2`** (`sheet_<f> = 0`; `wb_total_<f> = 81` across 18 workbooks), **`3 DAY` `ETV7 mRNA level`** shows **`Ctrl` (`A11:A13`)** and **`IFNα` (`B11:B13`)** matching **3/3 bit-for-bit to 16 decimal digits**:

| Time point | Group | Replicate 1 | Replicate 2 | Replicate 3 | Comparison |
| --- | --- | ---: | ---: | ---: | --- |
| `2 DAY` | `Ctrl` (`A5:A7`) | `1.2570133745218268` | `1.0792282365044268` | `0.73713460864554992` | Distinct |
| `2 DAY` | `IFNα` (`B5:B7`) | `0.65067092772096635` | `0.61132013884603542` | `0.70710678118654746` | Distinct |
| **`3 DAY`** | **`Ctrl` (`A11:A13`)** | **`1.1198716040467596`** | **`1.0968249796946257`** | **`0.81413126760570009`** | **Bit-exact (16 digits)** |
| **`3 DAY`** | **`IFNα` (`B11:B13`)** | **`1.1198716040467596`** | **`1.0968249796946257`** | **`0.81413126760570009`** | **Bit-exact (16 digits)** |

**Calibrated assessment**: Underlying `log2` values (`0.16333, 0.13333, -0.29667`) show `0.03`-cycle spacing rather than coarse rounding. Contrasted with the distinct `2 DAY` rows immediately above, the pattern is consistent with an unintended copy-paste of `Ctrl` into `IFNα` during source-data assembly or duplicate entry. No correction or erratum exists; the paper warrants **priority editorial inquiry** for verification against raw qPCR exports.

---

## 4. Legal OA Image Forensics (0 Confirmed Duplications)

In sharp contrast to the spreadsheet record, legal open-access image screening across all three career phases returned no confirmed duplications:

- **Harvest scope**: **21** OA papers with downloadable images (`12` native uncompressed figure sets from AWS S3 `pmc-oa-opendata` + `9` direct HTTP-200 OA publisher PDFs), yielding **692** extracted atomic panels (**686** valid textured panels passing feature filtering).
- **Screening scale**: **234,955** intra-paper and cross-paper pairs tested across original, horizontal-flip, and full-rotation transforms; **30** difference-map plates visually inspected.
- **Outcome**: **`0` confirmed image duplications / `0` unresolved suspicious pairs.**

**Notable false-positive trap caught and acquitted (`PMC6224601`, *Nature Communications* 2018)**: An initial match scored `NCC = +0.994` (`p4_xref199` vs `p4_xref204`). Placement-coordinate verification proved the two objects sit at `[89.5, 412.6, 169.0, 493.1]` and `[89.4, 412.6, 169.1, 493.2]`—a `0.1 pt` delta on page 4—representing a single Fig. 2i panel duplicated by a benign PDF composite transparency layer. Similarly, `PMC10326024` (*STTT* 2023; `NCC = +0.967`) proved to be two distinct scatter-bar plots sharing axis templates and a normalized `1.0` baseline, and `PMC10805786` (*Nature Communications* 2024) was a standard single-channel versus merged immunofluorescence split.

---

## 5. Legal OA Primer/siRNA/sgRNA BLAST, Cell-Line, and Table-Math Forensics

To check for systematic methodological errors beyond spreadsheets and images, we audited **26** legally OA PMC JATS XML full texts (from the 35 career papers carrying a PMCID). Because direct PMC binary supplementary downloads returned non-binary responses (`0/108` downloaded), sequence screening strictly covers oligos embedded inside the **26** OA JATS XML Methods sections and tables.

### 5.1 Primer / siRNA / sgRNA Sequence BLAST (`0` Tier-1 Fabricated / `1` Tier-2 Reporting Error)

All **149** extracted oligo instances (**145** unique sequences) were aligned against complete human RefSeq/RefGene RNA (**86,394** transcripts) and complete mouse RefSeq RNA (**137,393** transcripts), with targeted `GRCh38 chr12` locus verification and live NCBI `core_nt` QBLAST confirmation (`RID: JSWZFV3R014`):

| Category | Count | Outcome |
| --- | ---: | --- |
| Exact RefSeq RNA matches | 94 | Clean |
| ChIP / promoter / genotyping genomic primers | 21 | Valid non-mRNA genomic targets, acquitted |
| Cloning overhangs, pLKO.1 hairpin stems, exogenous targets, and XML-space splits | 22 | Standard molecular design, acquitted |
| Universal controls (e.g., `GL2` / `SHC002`) and standard siRNA/sgRNA overhangs | 7 | Valid controls and overhangs, acquitted |
| Short genomic checks (informational) | 4 | Below anomaly threshold |
| **Confirmed Tier-1 fabricated sequences** | **`0`** | **None detected** |
| **Verified Tier-2 sequence-reporting error** | **`1`** | **`PMC8223876` `ATF1` sgRNA** |

- **Single Tier-2 sequence-reporting error (`PMC8223876` / `PMID: 34179023`)**: *Frontiers in Cell and Developmental Biology* (2021; Peng Jiang is last/corresponding author). The declared `ATF1` sgRNA sense (`5'-CACCG+GAACGCTGACGTCATCAACCCG-3'`) and antisense (`5'-AAAC+GCACCGACTCGGTGCCAC-3'`) oligos are **non-complementary** (cannot physically anneal into a cloning duplex), show **`0` hits on `GRCh38 chr12 (ATF1)`**, and the 22-nt sense spacer matches **`22/22` (100%, `E = 0.012`)** to human **`chr14 PARP2/RPPH1`** (`NG_033959.1`, positions `5021..5000`) via live NCBI `core_nt` QBLAST (`RID: JSWZFV3R014`). Because the paired `CREB1` sgRNA reported in the same sentence is 100% exact and complementary, this finding is fairly tiered as a **Tier-2 Methods transcription/copy-paste error** rather than Tier-1 fabrication.

### 5.2 ICLAC v14 Table-1 Cell-Line Scan (`0/26` Undisclosed)

Scanning all 26 OA XML bodies against ICLAC v14 Table 1 (**554** entries loaded) returned **`0/26` undisclosed misidentified cell lines**. All **4** raw regex hits were manually adjudicated and acquitted as false positives:

- **3 media-name hits** (`PMID: 23811687`, `30409970`, `34179023`): matched **`McCoy's 5A Medium`** used to culture U2OS cells, not `McCoy` cells (`ICLAC-00079`).
- **1 mitochondrial gene hit** (`PMID: 30773485`): matched gene symbol **`MT-ND1`** in an RNA-seq list, not `ND-1` cells (`ICLAC-00244`).
- **2 informational Table 2 mentions** (authentic stock exists): `HPB-ALL` (`ICLAC-00290`) in `PMID: 32049046` (*Cancer Cell* 2020) and `U-937`/`U937` (`ICLAC-00168`) in `PMID: 32273511` (*Nature Communications* 2020).

### 5.3 Closed-Form `OR/HR/RR` Table Math

Across the **26** preclinical molecular/metabolism OA XML bodies, **`0` `OR/HR/RR` ratio entries** were present (**`0` discrepancies**).

---

## 6. Limitations and Fair Attribution

1. **Legal OA coverage boundary**: Image forensics covers only the **21** OA papers whose figure assets are legally downloadable without bypassing access controls. Source Data Excel auditing covers **12** Springer Nature OA papers; *JCI* (2024) returned a PMC HTML stub and was excluded from the 12-paper denominator.
2. **Evidentiary limits**: Without access to raw instrument exports, laboratory notebooks, or spreadsheet revision histories, anomalies in published files establish objective numerical irregularities—not individual culpability or intent. Where Peng Jiang is a middle author (`10.1038/s41467-020-15819-3`), responsibility should be weighed distinctly from corresponding-author papers.
3. **Balanced perspective**: Finding **4 clean controls (33.3%)** alongside **6 unretracted Priority/L1 papers (50.0%)** and **1 retracted paper (8.3%)** within the same laboratory and publisher portfolio suggests uneven source-data quality control rather than uniform failure, underscoring the value of independent primary-record verification.

---

*All counts, verdicts, and official notices can be reproduced directly from the zero-PII CSV tables linked above and their public DOIs/PMIDs.*
