# CAMS-YM-2: Full-Career Primer/siRNA/sgRNA BLAST & OA PMC JATS XML Audit — Yanni Ma (CAMS IBMS / PUMC)

> **Scope & Protocol**: 100% legal Open Access only (EuropePMC, NCBI E-utilities, publisher OA static-content). Disambiguated strictly to CAMS Institute of Basic Medical Sciences / Peking Union Medical College. Zero personal contact details, zero SSH hostnames, 0% false-positive discipline (`FP-1..FP-12`). All compute ran on R1 (`-num_threads 4`).

## 1. Exact Career Denominators & Author Roles

| Metric | Count | Notes |
|---|---:|---|
| Candidate PubMed/EuropePMC records queried | 78 | Broad recall query |
| Excluded (other affiliation / non-target author) | 16 | Strict disambiguation |
| Confirmed CAMS IBMS/PUMC PubMed records | 62 | Includes 2 `Published Erratum` notices |
| **Clean original articles / reviews** | **60** | 9 first, 6 last, 45 middle co-author (2005–2026) |
| Records with PMCID | 37 | 6 returned non-OA stubs without `<body>` (skipped legally) |
| **OA JATS XMLs downloaded & parsed (`<body>`)** | **31** | Full-text ICLAC + math + inline oligo audit |
| XMLs containing `<table-wrap>` | 3 | Closed-form table math audited |
| OA ESM supplementary files downloaded / total | 81 / 134 | 50 xlsx, 21 pdf, 5 csv, 2 xls, 1 docx, 1 txt, 1 doc |
| **Unique `(PMCID, seq)` oligos BLASTed** | **325** | Across 7 papers (22 XML + 304 ESM, 1 overlap) |
| Already retracted career papers (FP-9) | 2 | `PLoS Genet` 2016 (ret. 2026), `PLoS One` 2014 (ret. 2023) |
| Career papers with `ErratumIn` notices | 5 | `J Exp Med` 2022, `Dev Cell` 2021, `EMBO J` 2015, `Gastric Cancer` 2015, `NAR` 2014 |

## 2. Executive Verdict Summary

- **BLAST Oligo Audit (325 unique oligos, 7 papers)**: **0 confirmed L1 sequence fabrication/mismatch defects** (`243 RNA_EXACT`, `2 RNA_1MM`, `27 GDNA_EXACT`, `2 GDNA_1MM`, `0 CHRM_EXACT`, `51 NO_EXACT_OR_1MM` raw). All **52** automated candidates (51 unmapped + 1 gene-label flag) were individually reviewed and cleanly acquitted under **FP-7**:
  - `PMC5681548` (*Nat Commun* 2017, 158 oligos): All 29 unmapped are restriction-overhang cloning primers (SgfI/MluI/SpeI/HindIII/EcoRI/NotI) or site-directed mutagenesis primers (`MS2-129`/`RUNX1` mutants). The lone gene-label mismatch flag (`si-KSRP`: `GATCAACCGGAGAGCAAGA`) is a benign NCBI synonym collision (`KSRP` mapped to `COL18A1`/`OXSM`, whereas true protein `KSRP = KHSRP`, **0-mm exact hit** to *Homo sapiens* `KHSRP`).
  - `PMC12480842` (*Nat Commun* 2025, 84 oligos): **100% clean** (`79 RNA_EXACT`, `5 GDNA_EXACT`, `0` unmapped).
  - `PMC6764945` (*Nat Commun* 2019, 62 oligos): 44 `RNA_EXACT`, 1 `RNA_1MM`, 1 `GDNA_EXACT`, 15 benign FP-7 (`XbaI`/`BamHI` 3'-UTR/CDS cloning overhangs, `miR-574` mutants, `cel-miR-67` NC-mimic, and `GAPDH` `TCAACGACCACTTTGTCAAGCTCAGCT` matching *Homo sapiens* `GAPDH` `NM_002046.7` at **100.0% across 24/27 bp** with 3-bp trailing `GCT`).
  - `PMC5363596` (*Oncotarget* 2016, 12 oligos): 8 `RNA_EXACT`, 4 benign FP-7 (Kozak/EcoRI/NotI cloning + mature `miR-451`).
  - `PMC4950576` (*Oncol Rep* 2016, 5 oligos): 3 `RNA_EXACT`, 2 mature miRNA forward primers (`miR-148a`, `miR-375`).
  - `PMC4700416` (*Sci Rep* 2016, 2 oligos): 1 `RNA_EXACT`, 1 commercial scramble NC (`TTCTCCGAACGTGTCACGT`).
  - `PMC5589672` (*Oncotarget* 2017, 2 oligos): 2 `RNA_EXACT`.

- **ICLAC v14 Table-1 Audit (31 OA XMLs, 529 guarded patterns)**: **4 genuine wet-lab hit papers** (**+3 newly surfaced beyond prior C163 scan**); **3 LIVE unretracted (`DEMOTE_TO_L2`)**, **1 already retracted (`ALREADY_RETRACTED`, FP-9)**. All 4 are `middle_coauthor` positions:

| PMCID | Year | Journal | DOI | Role | Retraction | ICLAC v14 Cell Line(s) | Active Body Mentions | False ATCC Claim | Verdict |
|---|---|---|---|---|---|---|---:|---|---|
| `PMC6764945` | 2019 | *Nat Commun* | `10.1038/s41467-019-12292-5` | middle (13/14) | LIVE | **MGC-803** (`ICLAC-00588`, HeLa/unknown) | 32 | **Yes** (`obtained from the ATCC`) | `DEMOTE_TO_L2` |
| `PMC6599845` | 2019 | *Mol Oncol* | `10.1002/1878-0261.12527` | middle (5/12) | LIVE | **MGC-803** (`ICLAC-00588`; also lists `SGC7091` typo for `SGC-7901`) | 31 | **Yes** (`obtained from the ATCC`) | `DEMOTE_TO_L2` |
| `PMC4700416` | 2016 | *Sci Rep* | `10.1038/srep18824` | middle (12/15) | LIVE | **MGC-803** (`ICLAC-00588`) + **SGC-7901** (`ICLAC-00577`, HeLa) | 26 + 5 | No | `DEMOTE_TO_L2` |
| `PMC3909310` | 2014 | *PLoS One* | `10.1371/journal.pone.0088057` | middle (14/18) | **RETRACTED (2023)** | **MGC-803** + **SGC-7901** | 31 + 8 | No | `ALREADY_RETRACTED` |

- **Closed-Form Table Math Audit (3 XMLs with `<table-wrap>`)**: **0 anomaly candidates, 0 confirmed L1 math defects.**

## 3. Deliverable Paths
- `seq_xml_verdicts.json`
- `summary.json`
- `report.md`
