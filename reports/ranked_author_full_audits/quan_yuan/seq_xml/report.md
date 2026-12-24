# Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit

**Author:** Quan Yuan (袁泉) — West China Hospital of Stomatology, Sichuan University  
**ORCID:** `0000-0002-2836-1081` | **OpenAlex:** `A5045136980`  
**Ranking Reference:** Batch 4 prompt Rank #19 (`overall_rank=20` in `author_ranking_batches_of_5.csv`)  
**Access & Hygiene:** 100% legal OA sources (ORCID, OpenAlex, PubMed, EuropePMC/PMC JATS XML, Springer Nature & PLOS direct OA ESM). Zero PDFs archived; zero PII/host paths included.

---

## Executive Summary

| Modality | Denominator | Confirmed `L1` | Harmonized `L2` | Clean Rate |
|---|---:|---:|---:|---:|
| **Primer/siRNA/sgRNA BLAST (XML + ESM)** | 30 oligo papers (416 entries / 381 unique) | **3** (2 re-verified seeds + **1 new**) | 0 | **27/30 (90.0%)** |
| **ICLAC v14 Table-1 (body scan)** | 113 OA JATS XMLs (560 entries, 786 patterns) | 0 | 0 | **113/113 (100.0%)** |
| **Closed-form `OR/HR/RR` & table math** | 113 OA JATS XMLs (0 `OR/HR/RR` instances) | 0 | 0 | **113/113 (100.0%)** |
| **Overall OA XML Corpus** | **113 OA JATS XMLs** (2010–2026) | **3** | **0** | **110/113 (97.3%)** |

- **Live official notices (`FP9`, 113 DOIs checked):** `0` retractions, `0` expressions of concern, `6` original papers with published Corrections/Errata (`3` correction notice records also in corpus). None of the 3 `L1` papers or 2 Excel seed papers has a retraction, EoC, or correction.
- **Disambiguation:** `296` candidate PMIDs → **`251` confirmed** Quan Yuan (SCU West China Stomatology) papers (2003–2026; `140` with PMCID, `113` valid legal OA JATS XMLs parsed with `0` errors) and **`45` homonyms purged** (including `10` chemistry homonyms, `33` unverified homonyms, `1` forename mismatch, `1` negative affiliation despite ORCID). All **`4/4` seed DOIs** were recovered with full legal OA JATS XML.

---

## Confirmed `L1` Findings (Raw-Evidence + BLAST Verified)

### 1. [SEED RE-VERIFIED — Last Author] `PMC11234428` (`10.1002/advs.202308786`, *Adv Sci* 2024, PMID `38696610`)
- **Role:** Last author (Quan Yuan; first author Xinyi Zhou; 13 authors).
- **Evidence (Methods — *Plasmids Transfection*):** Three siRNAs explicitly labeled for human `TNFAIP3` knockdown in HGFs match **mouse `Tnfaip3`** at 100% identity (`0` mismatches), while the co-listed internal control `human METTL3-siRNA` (`CUGCAAGUAUGUUCACUAUGA`) matches `Homo sapiens METTL3` at `21/21` (`0` mm):
  - `human TNFAIP3-siRNA-1` (`CAAAGCACUUAUUGACAGA`) → `Mus musculus Tnfaip3` (`19/19`, `0` mm)
  - `human TNFAIP3-siRNA-2` (`AGAGACAUGCCUCGAACU`) → `Mus musculus Tnfaip3` (`18/18`, `0` mm)
  - `human TNFAIP3-siRNA-3` (`GCACCUAAGCCAACGAGU`) → `Mus musculus Tnfaip3` (`18/18`, `0` mm)
- **Status:** Unretracted; no EoC or erratum.

### 2. [SEED RE-VERIFIED — Last Author] `PMC11653653` (`10.1002/advs.202407346`, *Adv Sci* 2024, PMID `39499780`)
- **Role:** Last author (Quan Yuan; first author Qian Wang; 14 authors).
- **Evidence (Methods — *siRNA-Slc2a1(Glut1) Treatment and Analysis*):** Text states that *"siRNA targeting mouse `Glut1` was designed and used to block `Glut1` in BM neutrophils."* Both strands match **human `SLC2A1`** at `21/21` (`0` mm) with no valid mouse `Slc2a1` match (best mouse RefSeq hit: `Sh2d4b` at `4` mm):
  - Sense (`GGAATTCAATGCTGATGATGA`) → `Homo sapiens SLC2A1` (`21/21`, `0` mm)
  - Antisense (`TCATCATCAGCATTGAATTCC`) → `Homo sapiens SLC2A1` (`21/21`, `0` mm)
- **Status:** Unretracted; no EoC or erratum.

### 3. [NEW `L1` DISCOVERY — Middle Author] `PMC6668979` (`10.1111/cpr.12631`, *Cell Prolif* 2019, PMID `31038259`)
- **Role (Fair Attribution):** **Middle co-author** (first author Hongke Luo; last author Weiqing Liu; 9 authors). Separated strictly from last-author findings.
- **Evidence (`Table 1`, `cpr12631-tbl-0001`):** Both Forward and Reverse primers labeled as human **`ADIPOQ`** (adiponectin ligand) match **`Homo sapiens ADIPOR2`** (adiponectin receptor 2, a distinct gene) at 100% identity (`0` mm):
  - `ADIPOQ Forward` (`CCCTCTCTTACAAGCCCATCA`) → `Homo sapiens ADIPOR2` (`21/21`, `0` mm; e.g., `NM_001375364.1`)
  - `ADIPOQ Reverse` (`GAGCCAGTCTGGTAGTACATCA`) → `Homo sapiens ADIPOR2` (`22/22`, `0` mm; e.g., `NM_001375364.1`, `NM_024551.3`)
- **Internal Control:** Mouse `Adipoq` Forward (`CGTCACTGTTCCCAATGT`) in the same table correctly matches `Mus musculus Adipoq` (`18/18`, `0` mm).
- **Status:** Unretracted; no EoC or erratum.

---

## Benign Exclusions & 0%-FP Adjudication

- **ICLAC v14 (`1` raw hit → `0` verified `L2`):** `PMC13133405` (`10.1038/s41392-026-02711-7`, 2026) triggered `ICLAC-00079` (`McCoy`) strictly inside `"U2OS cells were cultured in McCoy’s 5A medium (Immocell, China)"` — culture medium, not the misidentified mouse fibroblast line. **Acquitted.**
- **Wrong-gene BLAST candidates (`3` benign FPs acquitted):**
  - `PMC3281333` (`10.5114/aoms.2010.13886`, 2010): `OCN` → `Bglap2/Bglap3` (osteocalcin gene-cluster paralogs).
  - `PMC3281333` (`10.5114/aoms.2010.13886`, 2010): `BMP-2` → `Bmp2` (gene-alias mapping artifact vs `BMPR2`).
  - `PMC9090922` (`10.1038/s41392-022-00957-5`, 2022, ESM `.docx`): `RANKL -23kB` → `Gm30662` (ChIP-qPCR enhancer primer `-23 kb` upstream of `Tnfsf11` overlapping predicted lncRNA).
- **Unresolved vs `hm_refseq_rna` + `hg38` (`47/47` manually verified benign):** Exclusively mouse intronic genotyping/transgene/Cre/loxP/Rosa26/iDTR/Polg-Mut primers, ChIP-qPCR promoter/enhancer primers, gut/oral bacteria 16S primers, rat primers, mitochondrial `mt-Co3`, universal non-targeting control siRNA (`TTCTCCGAACGTGTCACGT`), EcoRI/BamHI cloning primers, and a synthetic DNA confocal probe.
- **Verbatim `F==R` duplicates:** `0`.

---

## Separate Non-Seq/XML Seed Context

Two of the 4 master-ledger seed DOIs belong strictly to the **Source Data Excel** track (audited separately) and showed no seq/xml violation here:
- `10.1172/jci177220` (`PMC11473147`, *J Clin Invest* 2024)
- `10.1038/s41467-020-19360-1` (`PMC7645772`, *Nat Commun* 2020)

---

## Calibration Note

All findings represent reproducible sequence/alignment anomalies derived from publicly available legal OA artifacts under strict benign-exclusion controls; final attribution of experimental intent or reagent-sheet error requires original lab records, synthesis orders, and author responses.
