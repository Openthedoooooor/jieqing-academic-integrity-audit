# Full-Career Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit — Jie Zhang (张杰)

- **Target Author**: Jie Zhang (张杰), Fujian Provincial Key Laboratory of Neurodegenerative Disease and Aging Research, Institute of Neuroscience, School of Medicine, Xiamen University
- **ORCID / OpenAlex**: `0000-0003-1040-5848` / `A5100436845`
- **Audit Date**: 2026-12-24
- **Protocol**: Strict 0% false-positive adjudication (NCBI RefSeq human+mouse RNA exact scan + live Ensembl REST cDNA/genomic verification across mouse/human/rat + targeted NCBI QBLAST `core_nt` + full ICLAC v14 Table-1 body scan + live Crossref/EuropePMC notice check)

---

## 1. Full-Career Disambiguation & Legal OA Corpus

| Metric | Count |
|---|---:|
| OpenAlex works (`A5100436845`) | 59 |
| EuropePMC ORCID exact hits (`0000-0003-1040-5848`) | 17 |
| EuropePMC XMU + neuroscience candidate hits | 800 |
| Purged homonyms (EuropePMC + 1 pre-2005 WashU outlier) | 756 |
| **Confirmed HIGH-CONFIDENCE Jie Zhang papers (2008–2026)** | **69** |
| Confirmed papers with PMCID | 33 |
| **PMC JATS XMLs downloaded & scanned** | **24** |
| Core supplementary files scanned (`.xlsx`/`.docx`) | 5 |
| Additional Nature-family seed ESM `.xlsx` files checked | 26 |
| Papers with extracted oligonucleotides | 10 |
| Total oligo occurrences extracted | 123 |
| Unique oligo sequences screened | 92 |
| Official ICLAC v14 Table-1 entries scanned (`no_authentic_stock`) | **353** (`476` regex patterns) |

---

## 2. Confirmed `L1_HARD` Sequence / Wrong-Target Findings (**2 papers**, 0% FP)

Both confirmed `L1_HARD` findings are **last/corresponding-author (16/16) seed papers**, both **`CLEAN_LIVE` (unretracted)**, and independently verified by **both** targeted NCBI QBLAST (`core_nt`) **and** live Ensembl REST cDNA alignment across mouse, human, and rat.

| Finding ID | Year | Journal | DOI / PMCID / PMID | Author Pos | Category | Claimed Target | Exact Published Sequence(s) (5'→3') | Actual Target / Proof | Live Status |
|---|---|---|---|---|---|---|---|---|---|
| `JZ-SEQ-L1-001` | 2023 | *PLoS Biology* | `10.1371/journal.pbio.3002033` / `PMC10019680` / `36928253` | `16/16` | `WRONG_GENE_TARGET` | Mouse `Menin` (`Men1`, Table 2) | F: `TGCCATGCGGCTCTCTGATG`<br>R: `CTTGACGGAGGCCGTTGGGTT` | **100% exact Mouse `Hk1` (hexokinase 1, `ENSMUSG00000037012`)**, forming a **106 bp** convergent amplicon on all 6 tested transcripts (`ENSMUST00000409294`: F=619, R_rc=704; `ENSMUST00000099691`: F=547, R_rc=632; `ENSMUST00000116238`: F=300, R_rc=385; `ENSMUST00000409295`: F=543, R_rc=628; `ENSMUST00000548550`: F=200, R_rc=285; `ENSMUST00000409307`: F=156, R_rc=241). **ZERO match** to Mouse `Men1`, Human `MEN1`, or Rat `Men1`. | `CLEAN_LIVE` |
| `JZ-SEQ-L1-002` | 2025 | *Molecular Psychiatry* | `10.1038/s41380-025-03217-4` / `PMC12602357` / `40913114` | `16/16` | `WRONG_GENE_TARGET` | Mouse parvalbumin (`Pvalb`, AAV-MIR30-shRNA) | `GCTGGATGCTTTGCTGAAAGA` (21 nt) | **100% exact Mouse `Calb1` (calbindin 1, `ENSMUSG00000028222`)** on all 6 tested transcripts (`ENSMUST00000418597`: +979; `ENSMUST00000418600`: +847; `ENSMUST00000029876`: +844; `ENSMUST00000418598`: +841; `ENSMUST00000418599`: +787; `ENSMUST00000418610`: +2515). **ZERO match** to Mouse `Pvalb`, Human `PVALB`, or Rat `Pvalb`. | `CLEAN_LIVE` |

### Key Benign Exclusions & Acquittals (0% FP Discipline)
- **`PMC6147799` (`10.1038/s41419-018-0983-1`, *Cell Death & Disease* 2018)**: `CDK5` shRNA (`TTGTCAGGCTTCATGATGTTT`) acquitted via NCBI QBLAST (19-nt stem matches `Cdk5`; terminal `TT` is a `pLKO.1` overhang). `CLIC4` shRNA a/b verified 100% exact Human `CLIC4` (`ENSG00000169504`).
- **`PMC10019680` (`10.1371/journal.pbio.3002033`, *PLoS Biology* 2023)**: Table 2 `SSR` F/R verified 100% exact Mouse `Srr` (`ENSMUSG00000001323`, minor spelling typo); `PHGDH`, `PSAT`, `PSPH`, and `Actb` all exact Mouse targets.
- **`PMC11267773` (`10.1186/s40035-024-00425-w`, *Transl Neurodegener* 2024)**: 11/14 Mouse `Htr` pairs exact; `Htr5b` F and `Htr6` F carry single 1-bp mismatches paired with exact reverse primers on the intended genes (acquitted from L1).
- **`PMC12436194` (*Mol Psychiatry* 2025)**: `Slc6a1` promoter-1..5 ChIP primers excluded per benign ChIP rule; `MEN1` EcoRI/BamHI cloning primers exact Human `MEN1`; `Slc6a11/12/13/Gapdh` exact Mouse.
- **`10.1038/s43587-025-01026-6` (`MOESM3_ESM.xlsx`, `Cell States`)**: 2,998 16-nt strings are 10x Genomics scRNA-seq cell barcodes (excluded).

---

## 3. Official ICLAC v14 Table-1 Misidentified Cell Line Scan (**1 `DEMOTE_TO_L2` paper**, 0% FP)

Scanned all **24** PMC JATS XML bodies (excluding references, acknowledgements, affiliations, and funding) against **353** official Table-1 entries (`476` patterns including hyphenless Chinese lab variants).

| Year | Journal | DOI / PMCID | Author Pos | Undisclosed Table-1 Cell Line(s) | Contaminant | STR Claim? | Live Status |
|---|---|---|---|---|---|---|---|
| 2019 | *J Exp Clin Cancer Res* | `10.1186/s13046-019-1297-6` / `PMC6610961` | `11/11` | **`SMMC-7721`** (`ICLAC-00554`, 35 mentions), **`QGY-7701`** (`ICLAC-00555`, 1 mention) | HeLa | No | `CLEAN_LIVE` |

Verbatim Methods snippet: *"Human HCC cell lines HepG2, Hep3B, sk-Hep1, QGY7701, SMMC7721, Huh7, MHCC97h, and LM3 were purchased from Shanghai Cell Bank (Shanghai, China)."*

---

## 4. Other Seed DOIs, Closed-Form Table Math & Live Notices
- **`10.1038/s41593-026-02317-w`** (`PMID: 42192197`, pos `9/10`): No PMCID full text; 10 public ESM `.xlsx` files checked — `0` oligos. `CLEAN_LIVE`.
- **`10.1038/s42255-022-00643-4`** (`PMID: 36203054`, pos `23/23`): No PMCID full text; 10 public ESM `.xlsx` files checked — `0` oligos. **Existing Erratum**: `10.1038/s42255-022-00682-x` (`PMID: 36241712`, Oct 2022).
- **`10.1038/s43587-025-01026-6`** (`PMID: 41419666`, pos `24/24`): No PMCID full text; 6 public ESM `.xlsx` files checked — `0` primer/shRNA oligos (`MOESM3` contains 10x barcodes). `CLEAN_LIVE`.
- **Closed-Form `OR/HR/RR` vs 95% CI Table Math**: `0` CI rows present across the 24 parsed neuroscience XML `<table-wrap>` elements (`0` flags).
