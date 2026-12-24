# Modality 2 Audit Report: Lei Li (`李磊`, First Affiliated Hospital of Xi'an Jiaotong University)

- **ORCID**: `0000-0003-4928-8722` | **OpenAlex**: `A5100754578`
- **Department**: Department of Urology, First Affiliated Hospital of Xi'an Jiaotong University
- **Ranking CSV Note**: Prompt cited Rank 116; `author_ranking_batches_of_5.csv` lists Lei Li at `overall_rank=117`, `batch_number=23` (Rank 116 is Keqiang Ye).
- **Seeds**: `10.1002/advs.77298` (*Adv Sci*, Flagged under Primer/shRNA BLAST) and `10.1038/s41556-025-01610-3` (*Nat Cell Biol*, non-PMC subscription / Modality 1 Excel seed).
- **Compute**: Executed on remote server **R1** using local `/biotools/blast/bin/blastn -task blastn-short -num_threads 4` against human and mouse RefSeq/GENCODE transcript DBs.

## 1. Extreme Homonym Firewall & Clean Denominators

- **Initial union candidates**: `86` (EuropePMC ORCID `20`, EuropePMC XJTU+Urology `80`, seeds `2`; OpenAlex returned `HTTP 429`).
- **Expanded EuropePMC unseen candidates**: `320` (First Affiliated Hospital of XJTU, Urology all, Dalin He / Chawnshang Chang collaborator queries).
- **Verified Lei Li (XJTU Urology) corpus**: **`143`** papers (`64` with PMCID).
- **Purged homonyms / non-matches**: **`263`** (`not_exact_lei_li_name: 238`, `failed_strict_firewall: 14`, `xjtu_non_urology_department: 9`, `non_xjtu_homonym: 2`).
- **OA JATS XML harvested**: **`64 / 64` (100%, 0 failed)**.
- **Legal OA ESM files harvested**: **`43 / 48` (89.6%)** across `26` papers.
- **Oligos extracted & BLASTed**: **`311`** extracted (`288` unique) across **`28` sequence-bearing papers**.
- **ICLAC v14 entries loaded**: **`608`** (Table-1 `560`, Table-2 `48`).
- **Math checks evaluated**: `statcheck_n = 0`, `fraction_pct_n = 2`, `effect_ci_n = 18` (`0` anomalies).

### Clean Denominators
- **All audited OA XML papers**: **`61 / 64` (`95.3%` CLEAN)** (3 papers with `L1` oligo findings: 1 seed + 2 net-new).
- **Sequence-bearing papers**: **`25 / 28` (`89.3%` CLEAN)** (`2` corresponding-last including the seed, `1` middle-author).
- **ICLAC v14 Table-1 (`L2`)**: **`0 / 64`** (`1` Table-2 `L3` note `BT-20`; `1` cleared FP `SBC2` motif).
- **Clinical/ML/Statcheck Math**: **`0` anomalies** (`0/2` fraction-pct, `0/18` effect-CI).

## 2. Verified `L1` Findings (Live Crossref Checked — All Unretracted)

### A. Seed Re-Verified (`L1` — `corresponding_last`)
- **`10.1002/advs.77298`** (`PMC13496282`, PMID `42627676`, *Advanced Science* 2026) — **UNRETRACTED** (`Crossref updated_by: []`)
  - **Role**: `corresponding_last` (`15/15`, `corresp=true`, ORCID `0000-0003-4928-8722`; also listed at `pos 5`).
  - **Defect (`WRONG_GENE`, shRNA)**: `CYLD shRNA #1` (`GGCGCGAGCTGCTCTTCAACG`, 21 nt stem from `5'-GGCGCGAGCTGCTCTTCAACGCTCGAGCGTTGAAGAGCAGCTCGCGCC-3'`, Methods Section 4.4) matches **Human `PAK4`** (`ENST00000599386.5`, protein-coding, `plus` strand) at **`21/21` (`0 mm`)**, with **no BLAST hit to `CYLD`**. Companion `shRNA #2` and `#3` both match Human `CYLD` (`ENST00000568704.2`) at `21/21` (`0 mm`).

### B. Net-New Finding #1 (`L1` — `corresponding_last`)
- **`10.1038/s41418-022-00951-y`** (`PMC9345960`, *Cell Death & Differentiation* 2022) — **UNRETRACTED** (`Crossref updated_by: []`)
  - **Role**: `corresponding_last` (`10/10`, `corresp=true`, ORCID `0000-0003-4928-8722`).
  - **Defect (`IDENTICAL_F_R`, primer)**: Materials & Methods lists identical Forward and Reverse primers for internal control `β-actin`:
    `β-actin (forward primer, 5ʹ-TAATCTTCGCCTTAATACTT-3ʹ; reverse primer, 5ʹ-TAATCTTCGCCTTAATACTT-3ʹ)`.
    Both sequences (`20/20 nt`, `0 mm`) map to Human `ACTB` (`ENST00000675515.1`) on the `plus` strand; identical same-strand primers cannot amplify dsDNA target. *(Calibrated note: likely reporting/copy-paste error; does not by itself establish fabrication without lab records.)*

### C. Net-New Finding #2 (`L1` — `middle` author, Separate Attribution)
- **`10.1038/s41556-020-0562-4`** (`PMC7484128`, *Nature Cell Biology* 2020) — **UNRETRACTED** (`Crossref updated_by: []`)
  - **Role**: **`middle` author (`23/27`, non-corresponding)** — strictly separated from Lei Li's corresponding-last papers.
  - **Defect (`WRONG_GENE` + `CROSS_SPECIES`, 3 primer pairs in `Supplementary Table 9` of `NIHMS1613951-supplement-1613951_Supp_Tab1-9.xlsx`)**:
    1. **`R12–R13` labeled `HLA-A`**: Forward `GGACGAAGGAATTTACACCTGC` (`22 nt`) & Reverse `ACGCTGCATATTAAGAAGCTGT` (`22 nt`) → both **`0 mm`** exact matches to **Human `HHLA2`** (`ENST00000482099.1`, `plus`/`minus`, protein-coding); **no BLAST hit to `HLA-A`**.
    2. **`R21–R22` labeled `PD-L1`**: Forward `CCAAGGCGCAGATCAAAGAGA` (`21 nt`) & Reverse `AGGACCCAGACTAGCAGCA` (`19 nt`) → both **`0 mm`** exact matches to **Human `PDCD1` (`PD-1`)** (`ENST00000343705.3` `plus`, `ENST00000334409.10` `minus`, protein-coding); **no BLAST hit to `CD274` (`PD-L1`)**.
    3. **`R36–R37` labeled `mouse Pd-l2`**: Forward `GTCTTGGGAGCCAGGGTGAC` (`20 nt`) & Reverse `TGAAAAGTGCAAATGGCAAGC` (`21 nt`) → both **`0 mm`** exact matches to **Human `PDCD1LG2`** (`ENST00000397747.5`, `plus`/`minus`, protein-coding), vs mouse `Pdcd1lg2` `5 mm` (Reverse) / no hit (Forward).
  - **Secondary `L3` note**: `BT-20` (`ICLAC-00104`, Table 2 `authentic_stock_known`) appears in cell culture Methods. Not counted as `L2`.

## 3. Cleared False Positives (Zero-FP Gate)
- **ICLAC**: `PMC12259254` (`10.1172/jci189048`) matched token `SBC2` — verified as SPOP-binding consensus motif (`SBC1 and SBC2`), NOT the `SBC-2` cell line.
- **Oligo NC_HIJACK / Alias traps**: All 5 automated `NC_HIJACK` flags (e.g., `shUSP20-1`, `si-ATG5`, `hAR`) were cleared as neighboring-sentence context bleed; all non-reported `shRNA/siRNA` and primer flags (e.g., `CtIP=RBBP8`, `53BP1=TP53BP1`, `S1P=MBTPS1`, `S2P=MBTPS2`, `PrLZ=TPD52`, `ERβ=ESR2`, `Kibra=WWC1`, `CD54=ICAM1`, `HLA-H=HFE`, `B7-H3=CD276`, `B7-H4=VTCN1`, `IL28A/B=IFNL2/3`, `ERV/MER/MLT` retroelement loci) were cleared.

## 4. Hygiene Check
- Local deliverables contain `0` server home-directory path leaks and `0` raw email addresses.
- Bulky temporary downloads (`xml/`, `esm/`, `blast_*.tsv`, `tmp_*`) on R1 cleaned up.
