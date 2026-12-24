# Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit

**Target (Rank #23, Batch 5):** Quentin Liu (刘强)  
**Affiliations:** Sun Yat-sen University Cancer Center (SYSUCC) / Dalian Medical University (Institute of Cancer Stem Cell)  
**ORCID:** `0000-0002-0999-9805` | **OpenAlex:** `A5083967743`  

## 1. Executive Summary

| Metric | Value |
|---|---|
| Strict disambiguated papers | **229** (2006–2027) |
| Purged homonyms (incl. SYSUCC Preventive Med / unrelated Q Liu) | **515** |
| Legal OA PMC JATS XML full texts scanned | **117** |
| Deduplicated oligo instances / unique sequences BLASTed | **261 / 243** |
| Confirmed L1 sequence/primer/siRNA/sgRNA mismatches or NC hijacks | **0** |
| ICLAC Table-1 cell-line papers (`DEMOTE_TO_L2`) | **5** (+1 literature mention exempted) |
| Closed-form OR/HR/RR table math errors (`L2`) | **2** rows in **1** paper (`PMC8390239` Table 4) |
| Live Crossref notice check (`225` DOIs) | **1 retraction**, **0 EOC**, **10 corrections/corrigenda** |

## 2. Oligo BLAST Verification (0% False Positives)

- **Databases:** local fast `human_refseq_rna`, `mouse_refseq_rna`, `hg38` (incl. `chrM`), `mm39` (incl. `chrM`) via `blastn-short` (no bulk `nt` scans).
- **Oligo breakdown (261 instances):** 131 primers, 72 siRNAs, 18 shRNAs, 17 sgRNAs, 15 cloning primers, 4 ChIP primers, 4 genotyping primers.
- **Manual adjudication:**
  - **11 `REVIEW_NC_HIT` flags:** 11/11 benign context bleed (real gene-targeting siRNAs/primers appearing in the same sentence as a negative control mention).
  - **85 `REVIEW_POTENTIAL_WRONG_TARGET` flags:** 85/85 benign aliases/HGNC renames (`CCN1`/`CYR61`, `CCN2`/`CTGF`, `CD274`/`PD-L1`, `BBC3`/`PUMA`, `IL1B`/`IL-1β`, `MRC1`/`CD206`, `SNAI1`/`SNAIL`, `TWIST1`/`TWIST`, `EEF2`/`EF2`, `COL1A1`/`Collagen type I`, `BCL2L1`/`Bcl-xL`, `AURKA`/`Aur-A`, `PTGS2`/`COX-2`, `XRCC5`/`Ku80`, `HASPIN`/`GSG2`), conserved actin paralogs (`POTEJ`/`POTEI`), or adjacent-sentence label bleed.
  - **37 `REVIEW_UNRESOLVED_NO_LOCAL_HIT` flags:** plasmid cloning primers with restriction-site overhangs, pLKO.1 shRNA hairpin cassettes (`CCGG...CTCGAG...TTTTTG`), and lentiCRISPRv2 sgRNA cloning oligos (`CACCG...` / `AAAC...`).
- **Verdict:** **0 confirmed L1 primer/siRNA/sgRNA fabrication or mislabeling findings.**

## 3. ICLAC v14 Table-1 Cell-Line Audit (`DEMOTE_TO_L2`)

Six strict-corpus papers mentioned classic ICLAC Table-1 cell lines (six additional hits in the initial unpurged pull were excluded as non-Quentin-Liu homonyms):

| PMCID | Year | Journal | DOI | Cell Line(s) | Verdict |
|---|---:|---|---|---|---|
| `PMC3577665` | 2013 | PLoS One | `10.1371/journal.pone.0056919` | MDA-MB-435 | `DEMOTE_TO_L2` |
| `PMC5109251` | 2016 | Scientific Reports | `10.1038/srep37052` | BEL7402, SMMC-7721, LO2 | `DEMOTE_TO_L2` |
| `PMC5302913` | 2016 | Oncotarget | `10.18632/oncotarget.10517` | L02 | `DEMOTE_TO_L2` |
| `PMC5337621` | 2017 | Oncogenesis | `10.1038/oncsis.2016.80` | BGC823 | `DEMOTE_TO_L2` |
| `PMC6281615` | 2018 | Cell Death & Disease | `10.1038/s41419-018-1211-8` | MGC803 | `DEMOTE_TO_L2` |
| `PMC9767959` | 2022 | Frontiers in Oncology | `10.3389/fonc.2022.887035` | SGC7901 | `EXEMPT_LITERATURE_CITATION_OR_PRIOR_WORK` |

## 4. Closed-Form OR/HR/RR Table Math Audit

- **Automated scan:** 75 XML tables scanned, 61 ratio cells checked; all 9 automated Wald p-value flags resolved to benign multi-column pairings (univariate HR/CI vs. multivariate `P`/HR).
- **Manual deep-check finding — `PMC8390239` (2021 *Cancer Cell International*, `10.1186/s12935-021-02127-z`, Table 4):**
  - **Validation group, `pT` (Multivariate):** reports **`HR = 3.5 (95% CI: 0.094–0.99), P = 0.49`** — the reported hazard ratio **3.5** lies **outside** its own 95% confidence interval `(0.094–0.99)` (mathematically impossible; likely a transcription/typesetting error, logged at `L2`).
  - **Validation group, `Sex` (Multivariate):** reports **`HR = 0.013 (95% CI: 0.003–0.46), P = 0.017`** — severe log-asymmetry (`3.566` vs `1.466`, 2.43× ratio) and Wald p-value discrepancy.

## 5. Live Crossref Retraction / Notice Audit (225 DOIs)

- **1 Retraction:** `PMC5295444` (2016 *Oncotarget*, `10.18632/oncotarget.11298`, retraction notice `10.18632/oncotarget.28803`) — *"Elevated eukaryotic elongation factor 2 expression is involved in proliferation..."*
- **0 Expressions of Concern.**
- **10 Corrections / Corrigenda:**

| Type | Year | Journal | DOI | Notice DOI |
|---|---:|---|---|---|
| correction | 2016 | Autophagy | `10.1080/15548627.2015.1100356` | `10.1080/15548627.2016.1147886` |
| correction | 2017 | Cell death & disease | `10.1038/cddis.2016.438` | `10.1038/s41419-024-06793-5` |
| correction | 2025 | Nature aging | `10.1038/s43587-025-00956-5` | `10.1038/s43587-025-00994-z` |
| correction | 2023 | Signal transduction and targeted therapy | `10.1038/s41392-023-01487-4` | `10.1038/s41392-025-02389-3` |
| correction | 2014 | Molecular cancer | `10.1186/1476-4598-13-203` | `10.1186/s12943-023-01852-5` |
| correction | 2014 | Molecular cancer therapeutics | `10.1158/1535-7163.mct-13-1029` | `10.1158/1535-7163.mct-22-0150` |
| corrigendum | 2020 | Journal of oncology | `10.1155/2020/2368164` | `10.1155/2021/3735726` |
| correction | 2021 | Cell death & disease | `10.1038/s41419-021-04190-w` | `10.1038/s41419-025-07968-4` |
| correction | 2024 | Apoptosis : an international journal on programmed cell death | `10.1007/s10495-024-01949-2` | `10.1007/s10495-026-02405-z` |
| correction | 2009 | Cancer Biology & Therapy | `10.4161/cbt.8.15.8958` | `10.1080/15384047.2022.2038427` |
