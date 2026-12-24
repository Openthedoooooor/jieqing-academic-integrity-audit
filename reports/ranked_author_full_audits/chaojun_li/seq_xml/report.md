# Rank 57: Chaojun Li (李朝军) — Modality 2 Audit Report (Triaged)

- **ORCID**: `0000-0001-9474-7321` | **OpenAlex**: `A5101543927`
- **Affiliations**: Nanjing Medical University (NJMU) / Nanjing University (NJU, Model Animal Research Center) / Nanjing Normal University (NNU)
- **Homonym Guardrail**: Strictly excluded McGill chemist `Chao-Jun Li` and 4 non-target Nanjing homonyms (2 other Nanjing universities, 2 non-target Nanjing institutions).
- **Compute**: R1 (`/biotools/blast/bin/blastn -num_threads 4`), runtime 684.6s.

## Clean Denominators
| Metric | Count |
|---|---:|
| Disambiguated total corpus (ORCID + PubMed XML aff-verified) | **145** |
| OA / in-PMC candidates (2004–2026) | **71** |
| JATS XML fetched & scanned | **52** (missing: 19) |
| Papers with wanted ESM links (`.docx/.xlsx/.xls/.doc/.csv/.tsv`) | **23** |
| ESM files downloaded & scanned | **40** (`9 .docx, 29 .xlsx, 1 .xls, 1 .doc`) |
| Papers with extracted oligo sequences | **7** |
| Total oligo sequences extracted / BLASTed | **475 / 475** |
| Statcheck tests extracted & verified | **5** |
| Clinical/ML CI & AUC metrics checked | **0** |

## Post-Triage Final Verdicts (0% FP Policy)
| Check | Raw Pre-Triage Flags | Ruled-Out FPs / Artifacts | Verified Hits |
|---|---:|---:|---:|
| Primer / siRNA / sgRNA BLAST (`human` + `mouse` RefSeq + Ensembl genomic check) | 62 | 59 | **3 primers (1 paper, `PMC13128262`)** |
| ICLAC v14 Table-1 misidentified cell lines (harmonized strictly as `L2`) | 12 | 12 | **0** |
| Closed-form `statcheck` (`t`, `F`, `χ²`) | 0 | 0 | **0** |
| Clinical / ML math (`OR/HR/RR` CI symmetry, `AUC` bounds) | 0 | 0 | **0** |

## Verified Finding: `PMC13128262` (2026, *Life Metabolism*, Table S1 in `loag004_supplementary_data.docx`)
All 3 flagged mouse steroidogenesis primer entries were double-checked against **both** local RefSeq transcriptomes (`mouse_transcripts`, `human_transcripts`) **and** full Ensembl genomic DNA (`mus_musculus`, `rattus_norvegicus`, `homo_sapiens`):

1. **`mCYP19a1-F`** (`TGTCCAGTGCTCTCACCTATCA`, 22 nt, claimed mouse *Cyp19a1*): **No match** in mouse/rat/human Ensembl genomic or RefSeq transcriptome (best genomic 16/22 in `ENSMUSG00000032274`). Notably, its paired reverse primer **`mCYP19a1-R`** (`TCCAGACTCGCATGAATTCTCC`, 22 nt) is a **22/22 exact match to human `CYP19A1`** (`ENSG00000137869.16`) versus only 20/22 (2 mismatches) to mouse *Cyp19a1*.
2. **`mCYP11a1-R`** (`TCATACGAATGTCCATCAGCACC`, 23 nt, claimed mouse *Cyp11a1*): **No match** in mouse/rat/human Ensembl genomic or RefSeq transcriptome (best genomic 17/23 in `ENSMUSG00000032323`).
3. **`mHSD3B1-F`** (`CTGAGGTGGAGGCACTTGTG`, 20 nt, claimed mouse *Hsd3b1*): **No match** to mouse *Hsd3b1* (best genomic 14/20 in `ENSMUSG00000027871`); hits mouse *Gtf3c2* (100% in `mouse_transcripts`) and human *ZNF534* (95.2%).

*Fair attribution*: Classified conservatively as **L2 (Supplementary Table S1 reagent/sequence discrepancy)** — consistent with a likely table-compilation, typographical, or human/mouse labeling error rather than evidence of fabrication.

## Ruled-Out False Positives (Zero-FP Documentation)
### BLAST Flags Ruled Out (59 / 62)
- **`PMC10849791`** (18): Merged DOCX table-cell parser artifact (`Nrg3`/`Stra8`/`Zbtb16` carried across rows); all sequences match real mouse genes (*Msr1, Kit, Bmp4, Kitl, Rdh10, Aldh1a1, Aldh1a2, Crabp1, Crabp2, Gm3839*).
- **`PMC13847309`** (31): CRISPR spacer/off-target naming (`-spacer`, `-gRNA1`, `-negRNA1`, `-OT1/-OT3`) and Illumina adapter prefixes; target spacers match *CTLA4, FANCF, HEXA, PRNP* at 100%.
- **`PMC8733232`** (6): Valid mtDNA (*mt-Nd5/MT-ND5*) and genomic β-actin copy-number primers across B6 mouse and human assays.
- **`PMC9421584`** (4): Valid mouse primers (*Ppp2r1a, Ppp2ca, Actb*) mis-tagged as `human` by parser default.

### ICLAC v14 Flags Ruled Out (12 / 12)
- `BTB` (×3: `PMC3727317`, `PMC6150963`, `PMC6554403`) — blood-testis barrier (not BT-B cell line).
- `U937` (×2: `PMC10081785`, `PMC11947120`) — authentic stock known (`ATCC CRL-1593.2` / HPA database mention; not ICLAC Table 1).
- `ND1` / `ND-1` (×2: `PMC10104465`, `PMC9254463`) — mitochondrial gene / mtDNA *MT-ND1*.
- `SH3` (`PMC10534227`) — SH3 protein domain.
- `DAPT` (`PMC11947120`) — γ-secretase / Notch inhibitor compound.
- `CCL3` (`PMC3727317`) — chemokine CCL3.
- `McCoy` (`PMC7373874`) — McCoy's 5A culture medium.
- `L02` (`PMC9254463`) — literature citation only (*"Pang et al reported..."*), not used experimentally.
