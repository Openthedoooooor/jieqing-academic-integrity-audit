# Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit — Xiaochun Bai

- **Author**: Xiaochun Bai (Southern Medical University / Third Affiliated Hospital of Southern Medical University)
- **ORCID**: `0000-0001-9631-4781` | **OpenAlex**: `A5100636559` | **ROR**: `0050r1b65`
- **Batch / Rank**: Batch 1, Overall Rank #1
- **Audit Date**: 2026-12-24
- **Protocol**: Strict 0% False-Positive verification (full FP-7 acquittals + ICLAC `DEMOTE_TO_L2` + live FP-9 notice check)

---

## 1. Career Disambiguation & Legal OA Harvest

- **Confirmed unique Xiaochun Bai papers**: **246**
- **Purged homonyms**: **279**
- **Papers with PMCID**: **137**
- **Valid legal OA PMC JATS XML downloaded**: **118 / 137** (**115** unique XML files scanned; 0 parse errors)
- **Seed DOIs covered**: **9 / 11** have legal OA JATS XML (2 subscription-only papers without PMCID legally excluded: `10.1038/s41593-026-02422-w`, `10.1038/s43587-021-00165-w`)
- **Supplementary oligo links inspected**: **81** (downloaded tabular files were numeric Source Data rather than oligo lists)

---

## 2. Executive Verdict Summary

| Modality | Scope | Raw Flags | Acquitted (FP-7 / Benign) | Confirmed L1 |
| :--- | :--- | :---: | :---: | :---: |
| **Primer/siRNA/sgRNA BLAST** (`hg38`, `mm39`, `chrM`, NCBI `nt`, `refseq_rna`, `txid:10090`) | **530** entries / **398** unique oligos (60 NCBI `nt`, 18 seed `refseq_rna`, 10 mouse-filtered `refseq_rna`) | 60 queried | 50 acquitted | **3 papers (5 primer pairs / 10 primers)**: **1 re-verified seed L1 + 2 net-new L1s** |
| **ICLAC v14 Table-1 Body Scan** | **560** clean Table-1 entries (`567` alias patterns) across 115 XMLs | 6 | **6 / 6** | **0** |
| **Closed-Form `OR/HR/RR` Table Math** | 115 XML full texts & tables | 0 | 0 | **0** |
| **Live FP-9 Notice Check (Crossref)** | 120 unique DOIs | 11 correction links | 0 retractions, 0 EoCs | 2 corrections on seed `PMC6381187` did **not** fix primers |

---

## 3. Confirmed L1 Primer-Species Mismatches (0% False Positives)

### A. `XB-SEQ-L1-01` — RE-VERIFIED SEED L1: *Bone Research* 2019 (`10.1038/s41413-018-0041-8`, `PMC6381187`)
- **Title**: *Activation of mTORC1 in subchondral bone preosteoblasts promotes osteoarthritis by stimulating bone sclerosis and secretion of CXCL12*
- **Role**: Last author (Xiaochun Bai)
- **Live FP-9 Status**: **Unretracted.** Two corrections exist — `10.1038/s41413-019-0065-8` (`PMC6804799`, Fig. 5j legend & Fig. 6f,j) and `10.1038/s41413-025-00462-9` (`PMC12532457`, image layout fixes in Fig. 2b, 6b, 6c, Supp Fig. 3g). **Neither correction addressed the primer sequences.**
- **Findings**:
  1. **Claimed mouse `ACAN`**:
     - F: `5'-GAAGGTGAAGGTCGGAGTC-3'` (19 nt) — `hg38` exact (`chr12`), `mm39` miss (best mouse `refseq_rna`: unrelated `Eomes` 18/19). Actual target: **Human/primate `GAPDH` (19/19)**.
     - R: `5'-GAAGATGGTGATGGGATTTC-3'` (20 nt) — `hg38` exact (`chrX`), `mm39` miss (best mouse `refseq_rna`: unrelated `Gm31880` 18/20). Actual target: **Human/primate `GAPDH` (20/20)**.
  2. **Claimed mouse `Col10`**:
     - F: `5'-AAGTGGACCGAAAGGAGACA-3'` (20 nt) — miss in both `hg38` & `mm39` (best mouse `refseq_rna`: unrelated `Mbl2` 15/20). Actual target: **Rabbit (*Oryctolagus cuniculus*) `COL10A1` (`XM_051854386`, 20/20)**.
     - R: `5'-TGGAAACCCATTCTCACCTC-3'` (20 nt) — miss in both `hg38` & `mm39` (best mouse `refseq_rna`: unrelated `Gm53958` 16/20). Actual target: **Rabbit (*Oryctolagus cuniculus*) `COL10A1` (`XM_051854386`, 20/20)**.
- **Internal positive controls**: `Cxcl12`, `Col2`, `MMP-13`, and `GAPDH` in the same paragraph match `mm39` 100% (`20/20`, `25/25`, `20/20`, `23/23`).

### B. `XB-SEQ-L1-02` — NET-NEW L1: *Cell Death & Disease* 2022 (`10.1038/s41419-022-04962-y`, `PMC9226026`)
- **Title**: *Pentraxin 3 regulated by miR-224-5p modulates macrophage reprogramming and exacerbates osteoarthritis associated synovitis by targeting CD32*
- **Role**: Co-senior author (3rd-from-last, with Haiyan Zhang & Daozhang Cai)
- **Live FP-9 Status**: **Unretracted**, 0 Crossref notices.
- **Findings**:
  1. **Claimed `mouse COL2`**:
     - F: `5'-CACCCTCAAATCCCTCAACAATCAG-3'` (25 nt) — miss in `hg38` & `mm39` (best mouse `refseq_rna`: unrelated `Dnah17` 18/25). Actual target: **Chicken (*Gallus gallus*) / Human `COL2A1` (`AF452711` / `AH007400`, 25/25)**.
     - R: `5'-TGTCTTTCGTCTTGCTGGTCCACC-3'` (24 nt) — miss in `hg38` & `mm39` (best mouse `refseq_rna`: unrelated `Nipbl` 16/24). Actual target: **Chicken (*Gallus gallus*) / Human `COL2A1` (`AF452711` / `AH007400`, 24/24)**.
  2. **Claimed `mouse SOX9`**:
     - F: `5'-TACCTACGGCATCAGCAGCTC-3'` (21 nt) — miss in `hg38` & `mm39` (best mouse `Sox9` `NM_011448`: only **15/21**). Actual target: **Turkey (*Meleagris gallopavo*) / avian `SOX9` (`XM_010721506`, 21/21)**.
     - R: `5'-TTGCCTTCACGTGGCTTTAAG-3'` (21 nt) — miss in `hg38` & `mm39` (best mouse `refseq_rna`: unrelated `Mcph1` 16/21). Actual target: **Chicken (*Gallus gallus*) `SOX9` (`NM_204281`, 21/21)**.

### C. `XB-SEQ-L1-03` — NET-NEW L1: *Aging* 2021 (`10.18632/aging.202708`, `PMC8064147`)
- **Title**: *BMP5 silencing inhibits chondrocyte senescence and apoptosis as well as osteoarthritis progression in mice*
- **Role**: Co-senior author (3rd-from-last, with Haiyan Zhang & Daozhang Cai)
- **Live FP-9 Status**: **Unretracted**, 0 Crossref notices.
- **Findings**:
  1. **Claimed mouse `BMP5`**:
     - F: `5'-CCACGTACCAAAACCTTGCT-3'` (20 nt) — miss in `hg38` & `mm39` (best mouse `refseq_rna`: unrelated `Unc80` 17/20). Actual target: **Pig (*Sus scrofa*) `BMP5` (`NM_001204901`, 20/20)**.
     - R: `5'-CAATGCTGTTAAGGCGAACA-3'` (20 nt) — miss in `hg38` & `mm39` (best mouse `refseq_rna`: unrelated `L1td1` 17/20 / `Ints2` 14/20). Actual target: **Pig/warthog (*Sus scrofa* / *Phacochoerus africanus*) `BMP5` (`CT954213` / `XM_047796978`, 20/20)**.
- **Internal positive controls**: `Col2a1` (25/25) and `Mmp13` (20/20, 21/21) in the same paper match `mm39` 100%.

---

## 4. ICLAC v14 Table-1 Acquittals (6/6 Benign Collisions)

All 6 raw hits across the 560-entry ICLAC v14 Table-1 body-only scan were manually verified and acquitted:
- `PMC12765898` (`HEK` / `ICLAC-00063`): Trevigen `HEK 293T` cell line.
- `PMC12462494` (`YAP` / `ICLAC-00287`): `EGFR/mTOR/YAP` signaling pathway gene/protein (`YAP1`).
- `PMC10646818` (`HEK` / `ICLAC-00063`): Shorthand for human embryonic kidney (`HEK 293`) cells.
- `PMC10289648` (`HEK` / `ICLAC-00063`): `HEK 293T` cells.
- `PMC5906659` (`AKI` / `ICLAC-00172`): Acute Kidney Injury disease abbreviation.
- `PMC4524707` (`DAPT` / `ICLAC-00040`): Gamma-secretase inhibitor drug (`50 uM DAPT`).

---

## 5. FP-7 Oligo Acquittals

All remaining 50 NCBI-queried sequences were verified benign and acquitted: transgene/vector genotyping primers (`Osx1-GFP::Cre`, `OC-Cre`, `Prrx1-Cre`, `WPRE`, `neo`), commercial scrambled controls (`siNC`, `miR-NC`, `cel-miR-239b-5p` NC), universal Illumina/stem-loop RT adapters, and species-matched exon-spanning RT-qPCR/shRNA reagents.

---

## 6. Cleanliness & Privacy Check

- Zero owner PII, zero SSH hostnames/ports/usernames, and zero PDFs are stored in this deliverable directory.
