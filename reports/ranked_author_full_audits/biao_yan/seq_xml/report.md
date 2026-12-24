# Full-Career Primer/siRNA/shRNA/sgRNA BLAST & PMC JATS XML Audit — Biao Yan (颜标)

- **Author**: Biao Yan (颜标) — Batch 8 #1 (R36)
- **ORCID**: `0000-0002-7338-6413` | **OpenAlex**: `A5058567619`
- **Affiliations**: Eye & ENT Hospital of Fudan University; Eye Hospital of Nanjing Medical University; Shanghai Jiao Tong University (homonyms strictly purged)
- **Master Ledger Seeds**: `10.1002/mco2.728` (PMC11450254, image), `10.1167/iovs.66.4.26` (PMC12005444, image), `10.1186/s12951-024-03079-y` (PMC11756024, **BLAST**)

## 1. Corpus & Denominator Summary
| Metric | Count |
|---|---:|
| Total records discovered (OpenAlex + EuropePMC ORCID + Auth/Aff) | 156 |
| Homonyms purged | 20 |
| Kept career papers | 136 |
| Papers with PMCID | 80 |
| PMC JATS XMLs fetched & audited | **72** (incl. all 3 seeds) |
| Oligos extracted from JATS XMLs | 52 (across 12 papers) |
| OA supplementary files downloaded / parsed | 8 / 29 links |
| Oligos extracted from OA supplementary tables | 158 (across 3 papers) |
| **Total oligos audited** | **210** |

## 2. Confirmed BLAST L1 Findings (1 Total: 1 Seed Reproduced, 0 Net-New)
### [L1 — SEED REPRODUCED] `10.1186/s12951-024-03079-y` (`PMC11756024`, *J Nanobiotechnology* 2025)
- **File**: `12951_2024_3079_MOESM1_ESM.docx` (Table 1, Row 4, Col 2)
- **Defect**: Declared **`ICAM-1` Forward primer** (`CTTGGTGAGGTTTGATCCGC`) is a **verbatim copy-paste of the immediately preceding row's `VEGFA` Reverse primer** (`CTTGGTGAGGTTTGATCCGC`).
- **Paired legitimate reverse primer**: `TAGACACTTGAGCTCGGGCA` (100% match to Human `ICAM1`, `NM_000201.3`).
- **Local `blastn-short` (`hm_refseq_rna`)**: 20/20 (100.0%, 0 mismatches, E=0.005) to Human **`VEGFA`** (`NM_001171628.2`).
- **Online NCBI QBLAST (`refseq_rna`, human txid9606)**: `READY(RID=JT5AJUA7016)`
- **Domain guardrail check**: Protein-coding mRNA primer (`ICAM-1` / `VEGFA`), NOT a circRNA/lncRNA divergent primer.

## 3. ICLAC v14 Table-1 Cell Line Audit
- **Confirmed L2s**: **0**
- **Cleared false positive (1)**: `PMC5906557` (`10.1038/s41419-018-0481-5`) mentions `SMMC-7721` (`ICLAC-00554`) **solely in Reference #50** (Wang et al., *BMC Cancer* 2013), not in Methods/Results.

## 4. Closed-Form Math / Statcheck Audit
- **Issues found**: **0** across 72 JATS XMLs.

## 5. False-Positive & Domain-Guardrail Controls (All Cleared)
- `PMC11167814` (`tRNA-Cys-5-0007`) and `PMC11721595` (`tsRNA-Gln-i-0095`): tRNA-derived small RNAs, not protein-coding primers.
- `PMC11268071`: `Scr siRNA` (E=5.1 to predicted ncRNA `Gm57579`) and `CATGTACGTTGCTATCCAGGC` (`ACTB` F primer mislabeled by regex adjacency to `Mgarp`).
- `PMC12412581`: `CHKA` siRNA matches `CHKA` (`NR_164782.1`) 19/19.
- `PMC7575816`: Rat (`Rattus norvegicus`) study; `GAPDH` primer queried against human+mouse DB.
- `PMC9239035`: Standard commercial scramble siRNA (`TTCTCCGAACGTGTCACG`, E=40.0) & exact `MIR620` mimic.
- `PMC5975579`: Sanger genomic DNA validation primers (`CDK11A`/`CDK11B` tandem paralogs; flanking/Alu gDNA).
- `PMC5906557`: Shared flanking primer between `CDKN1AWT` and `CDKN1AMU` luciferase reporter constructs.
- `PMC11756024`: Matched mimic/agomir, inhibitor/antagomir, and NC/scramble pairs share identical sequences by design.
