# Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit
**Target:** Jun Cui (崔隽), Sun Yat-sen University (School of Life Sciences / MOE Key Laboratory of Gene Function and Regulation)  
**ORCID:** `0000-0002-8000-3708` | **OpenAlex ID:** `A5022770208` | **Batch:** Rank #29 (Batch 6)

---

## 1. Executive Summary

| Modality | Denominator Scanned | Confirmed `L1` | Harmonized `L2` | Pending / Benign Notes | Clean Rate |
|---|---:|---:|---:|---:|---:|
| **Primer / siRNA / sgRNA BLAST** | **6** oligo-bearing OA papers (**131** entries / **121** unique seqs) | **1 paper** (`PMC8851536`) | **0** | 1 pending (`mIl12b-R`), 7 acquitted, 1 HGNC alias | **5/6 (83.3%)** |
| **ICLAC v14 Table-1 Body Scan** | **75** OA PMC JATS XMLs (560 records / 500 patterns) | **0** | **0** | 2 automated FP hits acquitted | **75/75 (100.0%)** |
| **Closed-Form `OR/HR/RR` CI Math** | **75** OA PMC JATS XMLs (**31** tables + body text) | **0** | **0** | 0 | **75/75 (100.0%)** |
| **Live Notices (FP-9)** | **136** original articles (9 standalone notice records excluded) | — | — | **0 Retractions**, **1 EOC**, **15 Errata/Corrections** | — |

---

## 2. Strict Author Disambiguation (Zero Homonym Leakage)

- **Candidate Union:** OpenAlex `A5022770208` (`228` works / `182` PMIDs) ∪ PubMed ORCID (`55`) ∪ PubMed `Cui J` SYSU (`539`) ∪ PubMed `Cui J` pre-SYSU Baylor/Houston Methodist (`50`) = **`605` unique PubMed records fetched**.
- **Verified Author Email (strict `'cui'` filter on ORCID-exact entries):** `cuij5@mail.sysu.edu.cn` (explicitly excluded co-author email `lyiping@mail.sysu.edu.cn`).
- **Accepted Corpus:** **`145` records** (`136` original research articles + `9` standalone notice entries, years **2010–2026**).
  - `ORCID_EXACT`: 55 | `SYSU_LIFESCI_EXACT`: 49 | `EMAIL_EXACT`: 29 | `PRE_SYSU_BAYLOR_METHODIST`: 3 | `PRE_SYSU_PAPER_AFF_TOPIC`: 3 | `SYSU_ANY_TOPIC_MATCH`: 3 | `COLLAB_PLUS_TOPIC`: 3.
  - Roles (all 145): `middle` 57, `last/corresponding` 37, `last` 32, `corresponding` 13, `first` 6.
  - Roles (75 OA XMLs): `middle` 34, `last` 19, `last/corresponding` 12, `corresponding` 8, `first` 2.
- **Purged Homonyms:** **`460` non-target records** strictly purged (100% of edge-accepted records manually verified as genuine Jun Cui).

---

## 3. OA Harvest & Local Fast BLAST Verification

- **OA PMC JATS XMLs:** **`75/110`** with PMCID successfully downloaded and audited (`14` cached, `31` Europe PMC, `30` NCBI `efetch`), `35` non-OA/no-body, `35` no PMCID, `0` download failures.
- **Supplementary Non-PDF Tables:** `116` links detected across XMLs; `27` legally accessible non-PDF files downloaded (`19` parsed via `openpyxl`/`xlrd`/`zipfile`).
- **Local BLASTN-Short:** Of `121` unique sequences across `6` oligo-bearing papers:
  - `113/121` matched local `human_transcripts` / `mouse_transcripts` / `hm_refseq_rna` / `hg38_gdna` at ≥90% coverage, ≤1 mismatch, 0 gaps.
  - `0` verbatim `F==R` duplicates.
  - `8` unresolved locally (`5` near-hits + `3` non-mRNA) were resolved via direct RefSeq alignment + targeted online NCBI QBLAST (`RID=JT3U1TRM016`).

### Confirmed `L1` Finding — Priority Investigation

- **Paper:** `PMC8851536` | PMID `35145029` | DOI `10.1073/pnas.2113454119` | *Proc Natl Acad Sci U S A* (2022)
  - **Title:** *TRIM14 inhibits OPTN-mediated autophagic degradation of KDM4D to epigenetically regulate inflammation.*
  - **Author Role:** **Last / Corresponding author (7/7)**
  - **Live Notice Status:** Unretracted, **no** Erratum/EOC/Retraction in PubMed or Crossref (`updated-by: []`).
  - **Defect (`wrong_target_gene` + `reversed_labels` + `3-nt duplication typo`):**  
    In Materials and Methods (linked to Fig. 6B *Il12a*, *Il12b*, and *Il23a* qRT-PCR mRNA analysis), the published **`mIl23a` primer pair** does **not** match `Mus musculus Il23a` (`NM_031252.2`) and instead targets **`Mus musculus Il23r` (`NM_144548.2`, interleukin-23 receptor)**:
    - **`mIl23a` forward primer:** `5′-GCCAAGAAGACCATTCCCGA-3′` (20 nt) — **0/20** match to `Il23a`; **20/20 (100.0%, 0 mm, 0 gaps, minus strand, pos `1247–1266`)** exact match to `Il23r` (`NM_144548.2`).
    - **`mIl23a` reverse primer:** `5′-TCAGTGCTACAATCTTCTTCAGAGGACA-3′` (28 nt) — **0/28** match to `Il23a`; binds `Il23r` (`NM_144548.2`, plus strand, pos `1185–1212`) with an internal **3-nt `CTT` duplication/insertion** (`TCAGTGCTACAATCTT[CTT]CAGAGGACA` vs reference `TCAGTGCTACAATCTTCAGAGGACATCC`).
    - Together, the pair defines an **82 bp `Il23r` amplicon** with inverted `F`/`R` strand labels relative to the `Il23r` transcript.

### Pending Secondary Check (NOT counted as `L1`)
- **`mIl12b` reverse primer** (`5′-TCCAGATTCAGACTCCAGGG-3′`) in `PMC8851536` did not align to `NM_001303244.1` mRNA (best alignment 8 mm); its paired forward primer (`GGAGACACCAGCAAAACGAT`) is exact on-target (`NM_001303244.1` pos `92`, minus strand). Requires genomic/5′-UTR/isoform verification before any classification.

### Acquitted Benign Oligos & Alias Note
- **3 ChIP-PCR promoter primers (`PMC12416886`, *eLife* 2025):** `Tnf-R` (`CU407309.9`, mouse chr17 *Tnf* locus), `Il6-F` (`AC112933.16`, mouse chr5 *Il6* locus; `LT727371.1`), and `Il6-R` are genomic ChIP-PCR targets, not mRNA.
- **2 `CGAS` sgRNAs (`PMC13088347`, *Adv Sci* 2026):** Both contain 4-nt BsmBI `CACC` cloning overhangs flanking exact 19–20/20 `CGAS` matches (`NM_138441.3`, `ENST00000370315.4`).
- **2 Standard Controls:** `GFP` sgRNA (`PMC13088347`, synthetic vector constructs `PZ661502.1`/`QB044449.1`) and universal scrambled non-targeting control siRNA `UUCUCCGAACGUGUCACGUTT` (`PMC12416886`).
- **1 Benign HGNC Alias (`PMC5661485`, *Oncol Lett* 2017):** `ATP5B` → `ATP5F1B` (100% exact on-target).

---

## 4. ICLAC v14 Table-1 Body Scan (0% FP Acquittals)

Both automated candidates among 75 full-text XMLs were confirmed benign false positives (`DEMOTE_TO_L2 = 0`):
- **`PMC10236158` (*Cancer Res* 2023, `10.1158/0008-5472.can-22-2485`):** Token `SLR20` refers to the **stem-loop RNA 20 RIG-I agonist**, not the ICLAC-00573 bladder cell line.
- **`PMC11535055` (*EMBO J* 2024, `10.1038/s44318-024-00232-z`):** Token `McCoy` refers to **McCoy’s 5a cell culture medium** (Gibco cat. `16600082`), not the ICLAC-00079 cell line.

---

## 5. Closed-Form `OR/HR/RR` 95% CI Math Audit

- **75/75 (100.0%) CLEAN** — `0` inverted CIs, `0` point estimates outside CI, `0` log-ratio symmetry anomalies across 31 XML tables and full-text bodies.

---

## 6. Live PubMed/Crossref Notice Check (FP-9)

- **Retractions:** **`0`**
- **Expressions of Concern (EOC):** **`1`**
  - `10.1172/jci177924` (PMID `39621307`, *J Clin Invest* 2024) → **EOC issued Oct 15, 2026** (`10.1172/JCI213314`, PMID `42878090`).
- **Original Articles with Erratum / Correction / Addendum:** **`15`** (incl. *Nat Commun* 2021 `10.1038/s41467-021-23201-0`, *Nat Immunol* 2024 `10.1038/s41590-024-01846-5`, *EMBO Rep* 2023 `10.15252/embr.202357828`, *Cancer Res* 2021, *Adv Sci* 2020, *iScience* 2020, *Oncogenesis* 2020, *Autophagy* 2021, *J Allergy Clin Immunol* 2019 & 2021, *Clin Cancer Res* 2019, *J Exp Clin Cancer Res* 2019, *Oncol Lett* 2017, *Cell Discov* 2017, *Immunity* 2012).
