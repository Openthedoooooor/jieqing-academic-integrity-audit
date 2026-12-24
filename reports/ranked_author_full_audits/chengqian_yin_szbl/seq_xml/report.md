# Rank 150 (`overall_rank 152`): Chengqian Yin (`尹成骞`, SZBL) — Modality 2 Audit Report

**Scope:** Human/Mouse Primer, siRNA, shRNA & sgRNA BLAST (`blastn-short`, `-num_threads 4`) + OA ESM Harvester (`pmc-oa-opendata.s3.amazonaws.com` & EuropePMC) + PMC JATS XML ICLAC v14 & Clinical/Table Math / `statcheck`.  
**ORCID:** `0000-0003-4247-6245` | **OpenAlex:** `A5009124230` | **Affiliation:** Shenzhen Bay Laboratory (SZBL), Shenzhen, China (formerly Boston University / Rutao Cui lab).

---

## 1. Homonym Firewall & Corpus Disambiguation
- **Total unique candidates collected (EuropePMC + PubMed):** `89`
- **Accepted corpus:** **`30`** papers (**`18`** with PMCID, both *Nat Commun* seeds included)
- **Purged homonyms/unanchored records:** **`59`** (`57` automated + `2` manual domain/institution purges: `10.1177/2325967120945322` BU Orthopaedics; `10.18632/oncotarget.10202` Drexel Univ with no SZBL/BU/Rutao Cui anchor).

## 2. Harvest & BLAST Coverage
- **PMC JATS XMLs harvested:** **`18 / 18`**
- **Raw oligos extracted (XML + ESM PDF/XLSX/ZIP/TXT):** `305` (`206` unique `(paper, seq)` pairs across `10` papers; `202` unique sequences BLASTed against both human and mouse Ensembl transcriptomes).
- **Seed 1 (`10.1038/s41467-024-54140-1`, `PMC11582648`, *Nat Commun* 2024):** `46` unique oligos audited (`XML` + `MOESM1/2/3`).
- **Seed 2 (`10.1038/s41467-025-56344-5`, `PMC11746948`, *Nat Commun* 2025):** `45` unique oligos audited (`XML` + `MOESM1–6` including `MOESM3/4.xlsx`).

---

## 3. Verified Oligonucleotide Findings

### L1 — Confirmed Oligonucleotide Errors (2 findings, both in `PMC11582648`)

| ID | Paper | Location | Claimed Label | Sequence (5'→3') | Len | Human Transcriptome BLAST | Mouse Transcriptome BLAST | Verdict |
|---|---|---|---|---|---:|---|---|---|
| `R150-SEQ-01` | `PMC11582648` (*Nat Commun* 2024, `10.1038/s41467-024-54140-1`) | Sec24 (`qRT-PCR`) | **`GAPDH` Reverse** | `GCAGCAGAACTTCCACTCGGT` | 21 | **`FOXC1`** (`+`, `protein_coding`, **21/21, 0 mm**) | **`Foxc1`** (`+`, `protein_coding`, **21/21, 0 mm**) | **L1 `WRONG_GENE_PRIMER`** (zero `GAPDH` hit) |
| `R150-SEQ-02` | `PMC11582648` (*Nat Commun* 2024, `10.1038/s41467-024-54140-1`) | Sec24 (`qRT-PCR`) | **`GAPDH` Forward** | `GATCGAATTAAACCTTATCGTCGT` | 24 | **NO HIT** (within `len-2, mm≤2`) | **NO HIT** (within `len-2, mm≤2`) | **L1 `NO_TRANSCRIPTOME_MATCH_PRIMER`** |

> **Verbatim XML context (`PMC11582648`, Sec24):**  
> *"All experiments were performed in triplicate with three commonly used housekeeping genes **GADPH**, 18s and β-actin as the internal control. ... **GAPDH** Forward `5’-GATCGAATTAAACCTTATCGTCGT −3’`, Reverse `5’-GCAGCAGAACTTCCACTCGGT −3’`."*  
> All other qPCR primers (`NRAS`, `CK1δ`/`CSNK1D`, `CK1ε`/`CSNK1E`, `β-actin`/`ACTB`), shRNAs (`USP46`, `CSNK1D`, `CSNK1E`, standard Addgene scramble), siRNAs (`CTNNB1` #1/#2 with `TT` overhang, GenePharma NC), and cloning primers in `PMC11582648` passed verification.

### L3 — Benign Annotation / Single-nt Mismatch / Manual Check (4 items)
- **`R150-SEQ-03` (`PMC11582648`, Sec24):** `18s` Forward/Reverse (`GAGGATGAGGTGGAACGTGT` / `AGAAGTGACGCAGCCCTCTA`) are a 100% exact match (`20/20`, 0 mm) to **`RPS18`** (40S ribosomal protein S18 mRNA + processed pseudogenes), NOT `18S rRNA`. Benign wet-lab naming conflation.
- **`R150-SEQ-04` (`PMC12199345`, *Adv Sci* 2025, `10.1002/advs.202500566`):** First `Bnp` primer pair (`AAGGACCAAGGCCCTACAAA` / `AACAACCTCGCCCGTCAC`) has no exact human/mouse transcriptome match; a second `Bnp` pair in the same table (`AAGTCCTAGCCAGTCTCCAGA` / `GAGCTGTCTCTGGGCCATTTC`) IS an exact match to mouse `Nppb`. Conservatively graded `L3` (possible non-murine/rat entry or typo).
- **`R150-SEQ-05` (`PMC12199345`):** `Myh7` Forward (`ATGCGGAAGTGGTAGCTGC`) has 1 mismatch (`19/19, mm=1`) to mouse `Myh7`; paired Reverse is exact mouse `Myh7`.
- **`R150-SEQ-06` (`PMC12199345`):** `Ptgs2` Forward (`CTCAGCCATGCAGCAAATCC`) has 1 mismatch (`20/20, mm=1`) to mouse `Ptgs2`; paired Reverse is exact mouse `Ptgs2`.

### Seed 2 Verification (`PMC11746948`, *Nat Commun* 2025, `10.1038/s41467-025-56344-5`)
- **PASS** — `45` oligos extracted (`MOESM1_ESM.pdf` + XML). `FSP1` (`AIFM2`), `APT1` (`LYPLA1`), `APT2` (`LYPLA2`), `shAPT1-1/2`, `shAPT2-1/2`, `sgGPX4-1`, and `sgFSP1-1` all match their claimed human targets (`sgRNAs` carry expected 5'-G U6 promoter extension). Zero `L1`/`L2` oligo errors.

---

## 4. ICLAC v14, `statcheck`, and Table Math
- **ICLAC v14 (`646` unique match tokens from `608` register entries across `18` XMLs):** **`0` confirmed `L2` misidentified cell lines.** Two raw hits were verified as false positives:
  - `PMC11582648`: `McCoy` → `"McCoy’s 5A medium (Gibco)"` (culture medium, not cell line `ICLAC-00079`).
  - `PMC6775198`: `CCL3` → `"chemokines C-C motif chemokine ligand (CCL) 2, CCL3, CCL4, CCL5"` (chemokine gene, not cell line `ICLAC-00381`).
- **Inline `statcheck` (`t`, `F`, `χ²`, `r`):** `0` inline test statistics detected in JATS XMLs; `0` inconsistencies.
- **Closed-form table `n/N (%)` math:** `0` matching cells; `0` anomalies.
- **Duplicate/cross-paper primer checks:** `0` `F==R` errors; `0` NC-hijack errors. Two expected self-citations/reuses of validated primers (`PTGS2` in `PMC11914110` & `PMC12199345`; `Tyr` genotyping & `MC1R` target sequence in `PMC5902815` & `PMC6382811`) were confirmed benign.
