# Jihui Hao (郝继辉) — Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit

**Rank #17 (Batch 4)** | **ORCID:** `0000-0002-1607-1730` | **OpenAlex:** `A5079537374`  
**Affiliation:** Tianjin Medical University Cancer Institute & Hospital (天津医科大学肿瘤医院)  
**Audit Date:** 2026-12-24  
**Scope:** Legal OA PMC JATS XML full texts, supplementary oligo tables (`.docx`/`.xlsx`), local fast RefSeq RNA `blastn-short` (+ targeted online NCBI QBLAST for unresolved hits), official ICLAC Register v14 Table-1 body scan, closed-form clinical `OR/HR/RR` table math & fraction-% audit, and full-career live PubMed notice verification.

---

## 1. Executive Summary

| Metric | Count | Notes |
|---|---|---|
| Verified Jihui Hao papers (2007–2026) | **192** | 68 homonyms/non-matches purged from 260 union candidates (`107` last, `82` middle, `3` unknown) |
| Legal OA PMC JATS XMLs downloaded | **104 / 105** | `58` last, `45` middle, `1` unknown; `1` XML unavailable |
| Valid ESM files downloaded & checked | **77 / 130** | `57 .xlsx`, `17 .docx`, `1 .xls`, `1 .doc`, `1 .csv` (`35` HTML stubs purged by magic bytes, `18` failed) |
| Unique oligo sequences BLASTed | **513** | `933` total rows across `9` papers (`917` from ESM, `16` from XML tables) |
| **New L1 BLAST violations** | **0** | `113` qPCR primers verified `mm=0` on-target/alias + `1` targeted online QBLAST cross-species acquittal (`ODC-F`) |
| **ICLAC v14 Table-1 `L2` (`DEMOTE_TO_L2`)** | **1** | **`PMC12541617`** (*Acta Pharm Sin B* 2025, **co-corresponding `8/9`**): undisclosed `SGC7901` + `LO2` (both HeLa) |
| **Closed-form clinical math `L2`** | **1** | **`PMC5253665`** (*Nat Commun* 2017, **last author `15/15`**): Table 2 Cox RFS CI/P copy-paste duplication |
| **Clean OA XML denominator** | **102 / 104** | `98.1%` clean within this stream (excl. `2` `L2` findings) |
| Full-career retracted publications (PubMed) | **3** | `PMID 24198204` (2013), `PMID 30922919` (2019), `PMID 37443111` (2023; retracted Jan 2026) |
| Full-career erratum-linked articles (PubMed) | **6** | `0` Expressions of Concern; both newly flagged `L2` papers are **unretracted with no erratum** |

---

## 2. Verified Findings (0% False Positives)

### 2.1 `L2` (`DEMOTE_TO_L2`) — Undisclosed ICLAC v14 Table-1 Misidentified Cell Lines
- **Paper:** `PMC12541617` | `PMID 41132830` | `10.1016/j.apsb.2025.07.040`  
- **Journal / Year:** *Acta Pharmaceutica Sinica B* (2025)  
- **Author Role:** Co-corresponding author (`8/9`, JATS XML `xref="corresp:cor1"`)  
- **Live Status:** **UNRETRACTED** (no erratum or EOC)  
- **Finding:** Active wet-lab use (Methods + Results Fig. S4H) of **two** HeLa-contaminated cell lines with no disclosure of misidentification:
  - **`SGC7901`** (`ICLAC-00577`, canonical `SGC-7901`, contaminated by **HeLa**)
  - **`LO2`** (also known as `HL-7702`/`L-02`, contaminated by **HeLa**; verified directly from the Methods snippet)
- **Authentication Statement:** Paper states all listed lines *"were obtained from ATCC and BFB"* (note: ATCC does not distribute SGC-7901).
- **Calibration:** Strictly harmonized as **`L2` (`DEMOTE_TO_L2`)** per protocol.

### 2.2 `L2` — Closed-Form Clinical Math / Copy-Paste Duplication in Multivariate Cox Table
- **Paper:** `PMC5253665` | `PMID 28102193` | `10.1038/ncomms14035`  
- **Journal / Year:** *Nature Communications* (2017)  
- **Author Role:** Last / senior author (`15/15`)  
- **Live Status:** **UNRETRACTED** (no erratum or EOC)  
- **Finding:** In **Table 2** (*Cox's proportional hazard model analysis of prognostic factors in patients with pancreatic carcinoma*, Multivariate analysis, **Relapse-free survival**):

| Row | Variable | Reported HR (95% CI) | Reported *P* | Geometric Midpoint $\sqrt{L \times U}$ | Forensic Check |
|---|---|---|---|---:|---|
| R14 | **Tumour size** (`≥5/<5`) | `2.369 (1.147–3.234)` | `0.0130*` | **`1.9260`** | **Copy-paste mismatch** (`log_gap = 0.2065`, ~23% ratio shift) |
| R15 | **Nodal involvement** (`+/−`) | `1.926 (1.147–3.234)` | `0.0130*` | **`1.9260`** | **Exact match** (source row of duplicated CI & *P*) |

- **Interpretation:** The 95% CI `(1.147–3.234)` and `P = 0.0130*` from the *Nodal involvement* row were duplicated verbatim into the *Tumour size* row above it during table assembly. Graded conservatively as **`L2`** (table transcription/copy-paste error without raw patient-level data).

---

## 3. Primer / siRNA / sgRNA BLAST Audit Summary

- **Corpus:** `104` XMLs (`16` XML-table oligos, `7` inline `5'-3'` XML papers flagged for coverage) + `77` valid ESM files (`17 .docx`, `57 .xlsx`, yielding `917` ESM oligo rows — **98.3%** of all extracted oligos).
- **Local Fast DB:** `hm_refseq_rna` (Human + Mouse RefSeq RNA, `blastn-short`, 3 threads) with HGNC/MGI `gene_info` alias resolution.
- **Primary Pass (`933` rows / `513` unique sequences):**
  - `92` exact on-target + `11` benign HGNC/MGI alias on-target = **`103` clean**.
  - `756` excluded non-mRNA assays (`651 sgRNA`, `99 cloning`, `6 ChIP`), `36` negative controls / non-gene labels, `37` unresolvable labels.
  - `1` no exact RefSeq hit (`PMC9652997` `ODC-F`).
  - `0` apparent wrong-gene mismatches.
- **Targeted Recall & Zero-FP Secondary Re-Check:**
  1. **`PMC10476466` Table 1** (`PLD1-F/R`, `GSTT2-F/R`, `NLRP1-F/R`, `IL7R-F/R`): mis-grouped under `sgRNA` because rows 1–2 were `sgRNAactseqs1F/R`. All 8 qPCR primers manually confirmed **`mm=0` exact on-target** against `hm_refseq_rna`.
  2. **`PMC9652997` `Prkcb-F/R`**: manually confirmed **`mm=0` exact on-target** to *Mus musculus* `Prkcb`.
  3. **All remaining 35 unresolvable-label rows**: `26` ChIP promoter primers (`c-JunCh-IP-*`, `TEAD1Ch-IP-*`) in `PMC10157938` + `9` JASPAR TF motif IDs (`PB0195.1`, `PB0091.1`) in `PMC9984425` — all legitimately non-mRNA.
  4. **Targeted Online NCBI QBLAST (`RID=JT22D9KZ016`, `nt` DB)** for **`PMC9652997` `ODC-F` (`TGTATCTGCTTGACATTGGTGGTG`)**: **100% exact match to *Rattus norvegicus* `Odc1`** (`XM_087552255.1` etc.; 2 mm vs mouse `Odc1`, `ODC-R` 1 mm). Acquitted as conserved cross-species ortholog primer.
- **BLAST Verdict:** **`0` L1 violations** (`9 / 9` oligo-table papers clean).

---

## 4. ICLAC v14 & Clinical Math Denominators

- **ICLAC v14 Table-1 Body Scan:** `104` XMLs scanned against `560` Table-1 entries (`525` guarded regex terms) → `3` raw alerts:
  - **`1` confirmed `L2`:** `PMC12541617` (`SGC7901` + snippet-verified `LO2`).
  - **`2` acquitted FPs:** `PMC4714664` (`Hep2` reference-list citation only) and `PMC5454319` (`CCL3` chemokine gene symbol).
- **Closed-Form Clinical Math Audit:** `104` XMLs, `135` tables, `283` `OR/HR/RR` 95%-CI cells, `11` fraction-% cells → `0` fraction-% anomalies, **`1` confirmed `L2`** (`PMC5253665` Table 2).

---

## 5. Full-Career Live PubMed Notices (192 Verified PMIDs)

### Retracted Publications (`3`)
1. `PMID 24198204` (`10.1007/s12032-013-0756-8`, *Med Oncol* 2013, **last `10/10`**) — Retracted `2015-02` (`PMID 25572808`).
2. `PMID 30922919` (`10.1016/j.canlet.2019.03.036`, *Cancer Lett* 2019, **last `14/14`**) — Retracted `2023-04` (`PMID 36813650`).
3. `PMID 37443111` (`10.1038/s41392-023-01478-5`, `PMC10344882`, *STTT* 2023, **last `17/17`**) — Prior erratum `2024-01` (`PMID 38177109`); **Retracted `2026-01-02` (`PMID 41484065`)**.

### Erratum-Linked Original Articles (`6`, `0` EOC)
- `PMID 25544770` (*Oncotarget* 2015, last) → `PMID 31565190`
- `PMID 25678112` (*Biomaterials* 2015, last) → `PMID 34890971`
- `PMID 30676731` (*ACS Nano* 2019, middle) → `PMID 31927949`
- `PMID 37443111` (*STTT* 2023, last; later retracted) → `PMID 38177109`
- `PMID 39918588` (*J Med Chem* 2025, last) → `PMID 40263944`
- `PMID 40382984` (*Drug Resist Updat* 2025, last) → `PMID 40517065`
