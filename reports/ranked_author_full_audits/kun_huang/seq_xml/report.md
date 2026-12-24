# Modality 2 Audit Report — Rank 71: Kun Huang (黄昆)

- **Affiliation Anchor**: School of Pharmacy, Tongji Medical College, Huazhong University of Science and Technology (Wuhan, China)
- **Identifiers**: ORCID `0000-0002-0808-2325` | OpenAlex `A5000945121` *(note: OpenAlex exhibited homonym merging & HTTP 429; corpus locked via PubMed XML + EuropePMC)*
- **Modality**: Primer/siRNA/sgRNA `blastn` (local Human/Mouse/Rat RefSeq, `-num_threads 4`) + ESM `.docx/.xlsx` Harvester + PMC JATS XML ICLAC v14 & Clinical/ML Math/`statcheck`

---

## 1. Disambiguation & Clean Denominators

| Metric | Count |
|---|---:|
| Unique candidate PMIDs checked via PubMed XML | 207 |
| Purged homonyms / non-HUST (incl. Indiana/OSU, Tongji Univ Shanghai) | 75 |
| Purged Errata / Correction Notices (`2021` Corrigendum, `PMC11992044` 2025 Author Correction) | 2 |
| Verified HUST papers without PMCID (non-OA / unavailable XML) | 60 |
| **Verified OA PMCID Corpus Audited (`JATS XML`)** | **70** (`0` unavailable) |
| — **Shared with R18 Ling Zheng (`郑凌`, Wuhan Univ)** | **32** (`7` seq-papers) |
| — **Independent of R18 Ling Zheng** | **38** (`13` seq-papers) |
| XML-verified author roles | `corresponding_last`: 21, `co_corresponding`: 13, `first`: 2, `middle`: 34 |
| Target ESM files referenced / downloaded | `16` papers referenced / `7` downloaded (`9` publisher-gated) |
| **Papers with extracted oligo sequences** | **20** (`153` paper-oligo entries, `153` unique BLASTed) |

**BLAST Status Breakdown (`153` unique oligos vs Human + Mouse + Rat RefSeq)**:
- `EXACT_HMR_MATCH`: `114`
- `CONTROL_OR_SYNTHETIC_NO_HMR_HIT`: `13`
- `NEAR_1MM_HMR_MATCH`: `1`
- `MISMATCH_ONLY_2_3MM`: `5`
- `NO_HIT_HMR_REFSEQ`: `20`

---

## 2. Verified Findings (Strict 0% FP Calibration & Role Attribution)

### Shared with R18 Ling Zheng (`郑凌`, Wuhan Univ) — `32` OA PMCID papers
- **L1 (BLAST / Math)**: **`0`**
- **L2 (ICLAC v14 T1 / Statcheck)**: **`0`**
- *(1 benign naming note: `PMC11149415` [2024, J Mol Cell Biol] labels mouse `Cxcl15` primers as "Murine IL8".)*

### Independent of R18 Ling Zheng — `38` OA PMCID papers
- **As `corresponding_last` / `co_corresponding` / `first` (`36/70` overall)**: **`0` L1, `0` L2**
- **L1 (BLAST) — `1` Confirmed Hit (middle author)**:
  1. **`PMC3868549`** | `PMID 24367566` | `DOI 10.1371/journal.pone.0082872` | 2013 *PLoS One* | Role: **`middle (2/14)`** | **Independent** | Crossref `updated-by: 0` (unretracted)
     - **Issue**: Table 1 qPCR primer pair labeled **`IL-6`** (`F: GAAGAGCGCCGCTGAGAAT`, `R: GTGCAGAGGGTTTAATGTCAACT`) yields an **exact 0-mismatch 248-bp amplicon targeting human `PPIL6`** (*peptidylprolyl isomerase like 6*), NOT `IL6`! Verified across three `PPIL6` isoforms (`ENST00000440797.6` 701..719 / 948..926; `ENST00000447468.7` 153..171 / 400..378; `ENST00000521072.7` 158..176 / 405..383). `PPIL6` appears **0** times in the article body, whereas `IL-6` appears twice. Classic gene-symbol homonym/typo primer hijack.
- **L2 (ICLAC v14 Table-1, Harmonized Strictly as `L2`) — `1` Confirmed Hit (middle author)**:
  1. **`PMC9016081`** | `PMID 35436984` | `DOI 10.1038/s41419-022-04812-x` | 2022 *Cell Death & Disease* | Role: **`middle (4/14)`** | **Independent** | Crossref `updated-by: 0` (unretracted)
     - **Issue**: Experimental use of **`LO2`** (`ICLAC-00575`, `CVCL_6926`, known HeLa-contaminated human hepatocyte line) — **21 mentions** in body text (BCL6 overexpression `Fig. 5H`, PA-stimulated lipid deposition `Supplementary Fig. S4A`), with no STR authentication claim.

---

## 3. ICLAC v14 & Clinical/ML Math/`statcheck` Summary
- **ICLAC v14 Table-1**: `9` raw alerts → **`8` false positives purged** (`AKI` disease acronym → `CVCL_8170` in 7 papers; `HEK` inside `HEK 293T` → `CVCL_M624` in 2 papers; `McCoy` inside `McCoy's 5A medium` → `CVCL_3742` in 1 paper) → **`1` confirmed `L2` (`PMC9016081`, `LO2`)**. Also scanned all 70 XMLs explicitly for `L02/LO2/HL-7702/SMMC-7721/BEL-7402/BGC-823/MGC-803/SGC-7901/QSG-7701/Chang liver`: only `PMC9016081` (`LO2`) matched.
- **ICLAC v14 Table-2**: `0` hits.
- **Clinical/ML Math & `statcheck`**: `0` raw alerts across `70` JATS XMLs (`0` L1, `0` L2).

---

## 4. Qualified / Benign Notes (NOT Counted as L1/L2)
- **`PMC5102749`** (`2016`, *Oxid Med Cell Longev*, `PMID 27867452`, `middle (6/7)`, Independent): `β-Tubulin` `F` (`GCTCATCGCTTATCACCTCC`) matches mouse `Tubb2a`/`Tubb2al1` (0 mm) & rat homologs (0 mm), while `R` (`GAGCGCTCTGTCCACGTACT`) has no `<=3 mm` hit in local human/mouse/rat RefSeq transcriptomes (best mouse hit `6 mm`). Flagged as **Qualified / Pending external gDNA/nt verification** (NOT L1).
- **Benign conventions purged**: `PMC5102703` `RNLS` siRNA antisense written `3′→5′`; `PMC5216763`/`PMC8047315` BamHI/XhoI cloning primers; `PMC5945625` 51–55 nt `shPRC1` hairpin; `PMC7206029`/`PMC7545717`/`PMC9016081` intronic genotyping, EMSA consensus, and ChIP promoter genomic primers; `PMC9253056` BbsI gRNA overhangs (`ACCG`/`CACCG`).
- **Missing publisher-gated ESMs (`9` papers)**: `PMC11152195`, `PMC11336898`, `PMC11343597`, `PMC11751251`, `PMC12097128`, `PMC8047315`, `PMC8062920`, `PMC9128180`, `PMC9289820`. (`PMC10325996` `MOESM4` 30 MB xlsx was fetched on retry and contained `0` oligo-like rows in its first 15 Source Data sheets.)
