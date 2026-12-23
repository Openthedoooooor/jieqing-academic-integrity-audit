# Cluster C215 — Non-Nature High-Impact Flagship ESM-BLAST Primer Wave-9

## 1. Audit Scope & Zero-Overlap Verification
- **Server**: R1 (`Lu-1`), reusing local RefSeq RNA BLAST DB `~/audit_M10_blast_w7/db/hm_refseq_rna`.
- **Target Window**: 2023–2026 Open-Access biomedical papers (non-*Nature* high-impact journals).
- **Exclusion Universe**: **60,214 DOIs / 53,340 PMIDs / 30,808 PMCIDs** (strictly unioning `C209`, `M10`, `M19`, `M20`, `M25`, and `BH` series). Verified **0 overlap**.

## 2. Clean Denominators
| Metric | Value |
|---|---:|
| `papers_audited` | **120** |
| `papers_with_supp` | 117 |
| `papers_with_primers` | **22** (18.33%) |
| `total_oligo_units_extracted` | 338 |
| `testable_units` | 322 |
| `unique_oligos_blasted` | 376 |
| `total_oligos_verified` | **382** |
| `F_eq_R_identical_pairs` | 0 |
| `cross_gene_identical_seq_collisions` | 4 (3 benign/conserved, **1 L1 defect**) |
| `raw_blast_triage_candidates` | 2 (1 FP rejected, 1 L2 typo downgraded) |
| `L1_papers` | **1** |
| `L2_papers` | **1** |

## 3. Verified L1 Hit (0.0% FP Standard)
### `PMC13470223` — *EMBO Molecular Medicine* (2026) | DOI: `10.1038/s44321-026-00469-7` | PMID: `42373888`
- **Title**: *Single-nuclei UPR profiling by flow cytometry reveals bortezomib resistance mechanisms in multiple myeloma*
- **Corresponding Author / Affiliation**: Philippe Pierre (Aix Marseille Université, CNRS, INSERM, CIML, Marseille, France); co-affiliated author at Shanghai Institute of Immunology, SJTU School of Medicine, Shanghai, PR China (`FR_LEAD_CN_COLLAB`).
- **Defect (`CROSS_GENE_PRIMER_COPY_PASTE_WRONG_GENE`)**:
  - `DNAJC3` Forward: `GGAGAGGATTTGCCACTGCTTTTC` → `24/24` (0 mm) to human `DNAJC3` (`NM_006260`, plus strand).
  - `DNAJC3` Reverse: **`TCGTCGGTTCCTCCTTACCTCC`** → **0 hit to `DNAJC3`!** Verbatim copy-paste of **`ATF6A` Forward primer (`TCGTCGGTTCCTCCTTACCTCC`)** in the same Reagents and tools table; matches human `ATF6` (`XM_054335216` `22/22`, 0 mm; `NM_007348` `21/22`, 1 mm, plus strand).
  - Result: Published `DNAJC3` primer pair physically cannot amplify `DNAJC3`.
- **Retraction/Corrigendum Status**: None (Crossref `update-to: []`, `relation: []`).

## 4. Downgraded L2 & Rejected False Positives
- **L2 Downgrade — `PMC12675146` (*Theranostics*, 2026, `10.7150/thno.122009`, Weiming Zheng, Univ of Macau)**:
  - Inline Methods lists `Hox1` (`F: TGAAGGAGGCCACCAAGGAGG`, `R: AGAGGTCACCCAGGTAGCGG`) immediately before `Acsl4`. Both primers are `0 mm` exact matches to mouse **`Hmox1`** (`NM_010442`, opposite strands `+`/`-`). Clearly a minor gene-symbol typo (`Hox1` → `Hmox1`, ferroptosis marker), **not** a wrong-gene primer. Downgraded to **L2**.
- **Rejected FP — `PMC13838693` (*EMBO Reports*, 2026, `10.1038/s44319-026-00986-z`, Wenqi He)**:
  - Raw label `Ddx58-antisense` (`AGCTCCAGTTGGTAATTTCTTGG`) was truncated by automated regex to `DDX5`. `Ddx58` is the official former symbol of mouse `Rigi` (`NM_172689`, 0 mm exact match). **100% False Positive — rejected.**
- **Benign Cross-Gene Seq Overlaps (3)**: `PMC13470223` `XBP1tot`/`XBP1u`/`XBP1S` (spliced/unspliced isoforms sharing sequence) and `PMC13270133` `HLA-B-L`/`HLA-E-L` (conserved MHC class I exon sequence).

## 5. Per-Journal Breakdown
| Journal Key | Audited | With Supp | With Primers | Oligo Units | Oligos | L1 | L2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Theranostics | 25 | 23 | 1 | 5 | 10 | 0 | 1 |
| Cell Rep | 11 | 11 | 0 | 0 | 0 | 0 | 0 |
| Cell Rep Med | 10 | 10 | 1 | 7 | 7 | 0 | 0 |
| PNAS | 10 | 10 | 0 | 0 | 0 | 0 | 0 |
| Nucleic Acids Res | 10 | 10 | 0 | 0 | 0 | 0 | 0 |
| iScience | 8 | 8 | 2 | 5 | 5 | 0 | 0 |
| EMBO J | 8 | 8 | 5 | 84 | 116 | 0 | 0 |
| EMBO Rep | 8 | 8 | 5 | 86 | 90 | 0 | 0 |
| EMBO Mol Med | 8 | 8 | 6 | 145 | 170 | 1 | 0 |
| PLOS Biol | 8 | 7 | 1 | 1 | 1 | 0 | 0 |
| eLife | 8 | 8 | 0 | 0 | 0 | 0 | 0 |
| JCB | 6 | 6 | 1 | 5 | 5 | 0 | 0 |
