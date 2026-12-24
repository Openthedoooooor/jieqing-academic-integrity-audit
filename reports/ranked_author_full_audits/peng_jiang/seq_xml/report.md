# Peng Jiang (江鹏, Tsinghua SLS) — Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit

- **Generated (UTC):** `2026-12-24T01:25:12Z`
- **Target Author:** Peng Jiang (江鹏), School of Life Sciences, Tsinghua University & Tsinghua-Peking Center for Life Sciences
- **Verified Career Lineage:** PhD under Mian Wu (USTC) → Postdoc under Xiaolu Yang (UPenn Perelman School of Medicine) → PI at Tsinghua SLS
- **Verified Active ORCID (from *Nat Microbiol* 2025 XML):** `0000-0002-4218-0092` (secondary web profile ORCID: `0009-0000-8687-4056`)
- **Compute & Data Hygiene:** Remote Linux compute only; zero owner PII, zero PDFs stored, zero false positives enforced (FP-7 + FP-9 + manual curation).

---

## Executive Summary

| Dimension | Result | Tier / Status |
|---|---|---|
| Career disambiguation | **193** candidates → **72** verified (68 primary + 4 linked notices, 2006–2026); **121** purged | Clean (0 homonyms) |
| Legal OA PMC JATS XML | **26** full-text XMLs harvested (35 with PMCID) | Complete OA coverage |
| FP-9 live PubMed notices | **1 RETRACTION** (`PMID: 40251448`, *Nat Microbiol* 2025, retracted Apr 2026 via `41781464`) + **3 Errata/Corrections** (`30842655`, `34244426`, `37178684`) | **CONFIRMED RETRACTION (Senior Author)** |
| Primer/siRNA/sgRNA BLAST | **149** oligo instances (**145** unique) vs 86,394 human + 137,393 mouse RefSeq RNAs + GRCh38/NCBI `core_nt` | **0 L1 fabricated; 1 L2 reporting error (`PJ-SEQ-001`)** |
| ICLAC v14 Table 1 body scan | **554** Table 1 entries scanned; 4 raw hits → **all 4 manually acquitted as FPs** (`3×` *McCoy's 5A Medium*, `1×` *MT-ND1* gene) | **0 Table 1 undisclosed hits** (2 Table 2 info) |
| Closed-form `OR/HR/RR` audit | **0** ratio entries extracted from preclinical OA XML bodies | 0 discrepancies |

---

## 1. Author Disambiguation & Homonym Purge Log

Strict affiliation, collaborator (Mian Wu / Xiaolu Yang / Wenjing Du), and cancer-metabolism topic filters purged **121** non-matching records:

| Purge Bucket | Count |
|---|---|
| `NO_PENG_JIANG_AUTHOR` | 74 |
| `HOMONYM_OTHER` | 28 |
| `HOMONYM_TSINGHUA_NONBIO` | 15 |
| `HOMONYM_NIH_NCI` | 3 |
| `HOMONYM_TSINGHUA_OTHER` | 1 |

---

## 2. FP-9 Live PubMed Notice Check (MAJOR FINDING)

### Retracted Senior/Corresponding-Author Article
- **Primary Article:** `PMID: 40251448` / `PMCID: PMC12055588` — *Metabolic remodelling produces fumarate via the aspartate–argininosuccinate shunt in macrophages as an antiviral defence*, ***Nature Microbiology*** 2025 May;10(5):1115–1129 (`doi:10.1038/s41564-025-01985-x`). **Peng Jiang is last/senior corresponding author** (ORCID `0000-0002-4218-0092`).
- **Escalation Timeline (verified directly from harvested PMC JATS XML bodies):**
  1. **2025-11 Author Correction** (`PMID: 41116034`, `doi:10.1038/s41564-025-02188-0`): Extended Data Fig. 7g actin disclosed as accidental duplicate from Extended Data Fig. 6g.
  2. **2025-12 Editorial Expression of Concern** (`PMID: 41188385`, `doi:10.1038/s41564-025-02195-1`): Concerns regarding identical values across different groups in Fig. 1d and e source data; Publisher also identified high similarity between Extended Data Fig. 6g middle panel Actin lanes 1–3 and Extended Data Fig. 7g right panel Actin lanes 2–4.
  3. **2026-04 Retraction Note** (`PMID: 41781464`, `doi:10.1038/s41564-026-02307-5`): Retracted due to repetitive values in Fig. 1d and e source data (*"the data consistency was too high for these results to originate from different samples"*). All authors agreed.

### Other Linked Corrections / Errata (Informational)
- **`PMID: 30842655`** (*Nature* 2019, p53/urea cycle) → Publisher Correction `PMID: 31086338` (`10.1038/s41586-019-1121-7`): Fig. 1c `p53+/+` and `p53-/-` labels inadvertently swapped; corrected online.
- **`PMID: 34244426`** (*PNAS* 2021, MTHFD2/p53) → Correction to Supporting Information `PMID: 41499409` (`10.1073/pnas.2536995123`, Jan 2026).
- **`PMID: 37178684`** (*Cell Metab* 2023, fumarate/CD8+ T cells) → Erratum `PMID: 42869011` (`10.1016/j.cmet.2026.10.006`, Nov 2026).

---

## 3. Primer / siRNA / sgRNA BLAST Forensics (0% False Positives)

- **Databases:** Complete gene-annotated human RefSeq/RefGene RNA (**86,394** transcripts), complete mouse RefSeq RNA shards 1–3 (**137,393** transcripts), targeted `GRCh38` chr12 locus check, and NCBI `core_nt` QBLAST (`RID: JSWZFV3R014`).
- **Note on Supplementary Tables:** PMC direct `/articles/instance/.../bin/` downloads returned non-binary responses (0/108 downloaded); this audit covers all sequences embedded inside the **26** legal OA PMC JATS XML full texts (tables + Methods prose).

### Verdict Breakdown (149 Extracted Oligo Instances)

| Verdict | Count |
|---|---|
| `VALID_EXACT` | 94 |
| `VALID_GENOMIC_CHIP_FP7` | 21 |
| `VALID_CLONING_OVERHANG_FP7` | 9 |
| `UNCLASSIFIED_GENOMIC_CHECK` | 4 |
| `VALID_EXOGENOUS_FP7` | 4 |
| `VALID_SHRNA_HAIRPIN_FP7` | 4 |
| `VALID_OVERHANG_FP7` | 3 |
| `VALID_NC_FP7` | 3 |
| `VALID_SIRNA_3P_OVERHANG_FP7` | 2 |
| `VALID_SGRNA_OVERHANG_FP7` | 2 |
| `VALID_SGRNA_XML_SPACE_FP7` | 2 |
| `VALID_CLONING_XML_SPACE_FP7` | 1 |

### Confirmed L2 Sequence-Reporting Finding (`PJ-SEQ-001`)
- **Paper:** `PMID: 34179023` / `PMCID: PMC8223876` (*Frontiers in Cell and Developmental Biology*, 2021; Peng Jiang = last/corresponding author).
- **Reported `ATF1` sgRNA (in `px330-GFP`):**
  - Sense: `5'-CACCGGAACGCTGACGTCATCAACCCG-3'` (22-nt spacer after `CACCG`: `GAACGCTGACGTCATCAACCCG`)
  - Antisense: `5'-AAACGCACCGACTCGGTGCCAC-3'` (18-nt after `AAAC`: `GCACCGACTCGGTGCCAC`)
- **Verification Evidence:**
  1. **Non-complementary duplex:** `RC(sense) = CGGGTTGATGACGTCAGCGTTCC` ≠ `GCACCGACTCGGTGCCAC` — cannot physically anneal.
  2. **Off-target exact hit (NCBI QBLAST `core_nt`, RID `JSWZFV3R014`):** `ATF1_sg_s` matches **`NG_033959.1`** (*Homo sapiens* `PARP2` / `RPPH1` H1 RNA region on **chr14**, pos `5021..5000`) at **22/22 (100%, E = 0.012, Bits = 41.0)** — NOT `ATF1` on chr12.
  3. **Zero `ATF1` chr12 hits:** Exact search on `GRCh38 chr12` returned `0` hits for both sense and antisense oligos.
- **Fair Classification:** **`L2` (`REPORTED_SGRNA_MISMATCH_AND_NONCOMPLEMENTARY_PAIR`, MODERATE)** — most plausibly a Methods transcription/copy-paste error (the paired `CREB1` sgRNA in the same sentence is 100% exact and complementary), NOT escalated to L1 fabrication.

---

## 4. ICLAC v14 Cell Line Scan (460+ Table 1 Registry; 554 Entries Loaded)

- **True undisclosed Table 1 hits (`DEMOTE_TO_L2`):** **0**
- **Raw regex hits manually adjudicated as False Positives (4/4):**
  - `PMID: 23811687`, `30409970`, `34179023`: matched `McCoy` (`ICLAC-00079`) inside **"McCoy's 5A Medium"** (standard growth medium for U2OS cells) → **FP Acquitted**.
  - `PMID: 30773485`: matched `ND-1` (`ICLAC-00244`) inside mitochondrial gene symbol **`MT-ND1`** → **FP Acquitted**.
- **Informational Table 2 hits (authentic stock exists, 2):**
  - `PMID: 32049046` (*Cancer Cell* 2020): **`HPB-ALL`** (`ICLAC-00290`, Table 2 — authentic stock exists; some stocks contaminated with JURKAT).
  - `PMID: 32273511` (*Nat Commun* 2020): **`U937` / `U-937`** (`ICLAC-00168`, Table 2 — authentic stock exists).

---

## 5. Closed-Form `OR/HR/RR` Table Math Audit

- Extracted **0** `OR`/`HR`/`RR` confidence-interval ratio statements across the 26 preclinical molecular/metabolism OA XML bodies → **0 discrepancies**.

