# Modality 2 Audit Report: Primer/siRNA/shRNA/sgRNA BLAST & PMC JATS XML — Lei Zheng (郑磊)

**Rank**: Rank 60  
**ORCID**: `0000-0003-2576-8780` | **OpenAlex**: `A5087284408`  
**Anchor Affiliation**: Department of Laboratory Medicine, Nanfang Hospital, Southern Medical University, Guangzhou, China  
**Homonym Guardrail**: Strictly purged Johns Hopkins / UT Health `Lei Zheng` homonyms and `Zheng L` initial collisions (`Li Zheng`, `Lina Zheng`, etc.).

---

## 1. Executive Summary & Clean Denominators

| Metric | Count | Notes |
| --- | ---: | --- |
| Raw merged candidates | 674 | ORCID (51) + EuropePMC ORCID (74) + EuropePMC name/SMU (660) + PubMed check (620 PMIDs); OpenAlex API returned 0 (timeout) |
| Metadata-stage homonyms excluded | 8 | Explicit Johns Hopkins / UT Health affiliations |
| Verified works with PMCID | 348 | 338 JATS XMLs fetched (10 unavailable) |
| Initial-collision XMLs purged | 168 | No `Lei Zheng` / target ORCID in JATS `<contrib-group>` |
| **Verified `Lei Zheng` XMLs audited** | **170** | **170/170 (100.0%) confirmed Nanfang Hospital / SMU** (39 EuropePMC, 131 NCBI; 2 errata; 2010–2027) |
| Authorship roles (n = 170 XMLs) | — | `corresponding_last`: **40**, `co_corresponding`: **46**, `last_unconfirmed`: **11**, `first`: **1**, `middle`: **72** |
| ESM files identified in XML | 101 | 0 downloadable from R1 (EuropePMC `/bin` HTTP 403; PMC `/bin` HTTP 200 HTML challenge; REST `supplementaryFiles` timeout) |
| Unique oligos extracted (≥15 nt) | 54 | Across 7 JATS XML papers (2 biosensor/aptamer + 2 miRNA excluded) |
| Declared mammalian target oligos BLASTed | 50 | Local `blastn-short` (`human_transcripts` + `mouse_transcripts`, `-num_threads 4`) |
| **Confirmed BLAST `L1` papers / oligos** | **1 / 2** | **`PMC7052121`** (*Front Genet* 2020, **`middle` #9/11**, non-corresponding) |
| **Confirmed ICLAC v14 Table-1 `L2` papers** | **2** | **`PMC5987644`** (`corresponding_last` #11/11) & **`PMC4741803`** (`middle` #9/10); **602 patterns scanned** |
| **Closed-form math / `statcheck` / ratio-CI** | **0** | Scanned across all 170 JATS XML bodies and tables |

---

## 2. Confirmed ICLAC v14 Table-1 Findings (`L2`)

### `R60-ICLAC-L2-001` — `PMC5987644` (*J Exp Clin Cancer Res*, 2018) — **Corresponding-Last**
- **DOI**: `10.1186/s13046-018-0727-1`
- **Title**: *Long non-coding RNA UBE2CP3 enhances HCC cell secretion of VEGFA and promotes angiogenesis by activating ERK1/2/HIF-1α/VEGFA signalling in hepatocellular carcinoma.*
- **Role**: **`corresponding_last` (11/11)** — Department of Laboratory Medicine Center, Nanfang Hospital, Southern Medical University.
- **Misidentified Cell Line**: **`SMMC-7721`** (`ICLAC-00554`, HeLa-contaminated; **14 XML mentions** including 10 `SMMC-7721` + 4 `SMMC7721`).
  - Evidence: *"HepG2 and SMMC-7721 cells were transfected with Lv-UBE2CP3 or Sh-UBE2CP3 virus to obtain stably over-expressing..."*
- **Disclosure Check**: 0 mentions of HeLa, STR authentication, or contamination in the full JATS XML.

### `R60-ICLAC-L2-002` — `PMC4741803` (*Oncotarget*, 2015) — **Middle Author**
- **DOI**: `10.18632/oncotarget.5667`
- **Title**: *HBx-related long non-coding RNA DBH-AS1 promotes cell proliferation and survival by activating MAPK signaling in hepatocellular carcinoma.*
- **Role**: **`middle` (9/10)** — Laboratory Medicine Center, Nanfang Hospital, Southern Medical University.
- **Misidentified Cell Lines (3 distinct Table-1 HeLa-contaminated lines)**:
  - **`SMMC-7721`** (`ICLAC-00554`, HeLa; **19 XML mentions**)
  - **`LO2` / `L-O2`** (`ICLAC-00575`, HeLa; **12 XML mentions**)
  - **`QSG7701` / `QSG-7701`** (`ICLAC-00553`, HeLa; **2 XML mentions**)
  - Evidence: *"...hepatic immortal cell line LO2 and QSG7701..."* and *"...constructed HepG2 and SMMC-7721 cell lines with stably overexpressed DBH-AS1..."*
- **Disclosure Check**: 0 mentions of HeLa, STR authentication, or contamination in the full JATS XML.

---

## 3. Confirmed Local BLAST Finding (`L1`)

### `R60-BLAST-L1-001` — `PMC7052121` (*Frontiers in Genetics*, 2020) — **Middle Author**
- **DOI**: `10.3389/fgene.2020.00009`
- **Title**: *Hsa_Circ_0007843 Acts as a mIR-518c-5p Sponge to Regulate the Migration and Invasion of Colon Cancer SW480 Cells.*
- **Role**: **`middle` (9/11, non-corresponding)** — Department of Laboratory Medicine, Nanfang Hospital, Southern Medical University.
- **Finding**: Table 3 declares an `MMP2` siRNA duplex whose sequences show **0 hits** to human `MMP2` or mouse `Mmp2` transcripts under deep local `blastn-short` (`-word_size 7 -evalue 100 -dust no`, testing sense, antisense, 19-nt core, and reverse complement):
  - Sense: `5'-ACUUUUCUCCUCUUUUUUCCU-3'` (21 nt) → 0 `MMP2`/`Mmp2` hits (top unrelated human hits: `USP13` 19/20, `ENSG00000285354` 19/20).
  - Antisense: `5'-GAAAAAAGAGGAGAAAAGUGG-3'` (21 nt) → 0 `MMP2`/`Mmp2` hits (top unrelated human hits: `OPA3` 17/18, `ARSH` 17/17, `DMD` 17/17).
- **Internal Control (same paper)**: Table 2 `MMP2` qPCR primers match human `MMP2` **100%** (`F: GATGCCGCCTTTAACTGG`, 18/18; `R: TCAGCAGCCTAGCCAGTCG`, 19/19).
- **Limitation**: Outbound NCBI QBLAST from R1 encountered intermittent `Network is unreachable` errors during follow-up verification.

---

## 4. Ruled-Out Stage-1 Candidates (0% FP Control)

- **ICLAC False Positives (6 raw hits ruled out)**: `PMC12356129` (`NCI` → `NCI-H1975`/`NCI-H226`), `PMC4679757` (`NCI` → `NCI-N87`), `PMC7003411` (`HES` → `Notch1/HES-1 pathway`), `PMC8602930` (`HEK` → `HEK-293T`), `PMC9634529` (`ACN` → acetonitrile solvent).
- **BLAST False Positives (32 raw candidates ruled out)**:
  - `PMC4289273`: `HNF-3β` (`FOXA2`) `F` matches `FOXA2` 17/18 (94.4%), `R` matches `FOXA2` 22/22 (100%), siRNA matches `FOXA2` 19/19 (100%), `β-actin` matches `ACTB` 21/21 (100%).
  - `PMC7003365`: 6 ChIP-qPCR primers targeting the `PD-L1` genomic promoter (`−1178 bp` to `−32 bp`), outside mRNA transcripts.
  - `PMC7052121`: 6 `hsa_circ_*` divergent primer pairs (row-label carryover from `β-actin`), universal `RT(miRNAs)` stem-loop primer, and 2 siRNA sense/antisense duplexes flagged as `F == R` revcomp.
  - `PMC7307364`: `PD-1` matches `PDCD1` (22/22, 21/21); `β-Actin` matches `ACTB`/`ACTG1` family.
  - `PMC8602930`: `TSPAN8` shRNA hairpin and 20-nt target match human `TSPAN8` 20/20 (100%).

---

## 5. Attribution Assessment
Across **86 verified corresponding-author** (`40 corresponding_last` + `46 co_corresponding`) and **1 first-author** JATS XML papers audited:
- **0 confirmed BLAST `L1`s** (the single `L1` in `PMC7052121` is a **middle-author #9/11** paper).
- **1 confirmed ICLAC v14 Table-1 `L2`** (`PMC5987644`, `SMMC-7721`, **`corresponding_last` #11/11**), plus 1 middle-author `L2` (`PMC4741803`, `SMMC-7721` / `LO2` / `QSG7701`).
- **0 closed-form math / `statcheck` / ratio-CI errors**.
