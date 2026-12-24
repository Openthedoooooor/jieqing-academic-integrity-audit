# Modality 2 Audit Report: Bin Xue (`薛斌`, Rank 146 / Overall 148)

**Institution**: Nanjing Medical University / formerly Model Animal Research Center, Nanjing University  
**Seeds**: `10.1038/s41467-020-14450-6` (*Nature Communications*, 2020; notices: none), `10.1186/s13041-023-01010-4` (*Molecular Brain*, 2023; notices: none)  
**Modality 2 Overall Verdict**: **0 L1 | 3 L2 Oligo Candidates (2 high-confidence, 1 single-primer) | 0 ICLAC Table-1 L2 | 0 `statcheck` errors**

## 1. Strict Homonym Firewall & Clean Denominators

> **Critical Identity Alert**: ORCID `0000-0002-5472-1300` (conflated by OpenAlex `A5012375412`) belongs to a separate US Cypre Inc / Berkeley scientist, **not** NJMU Bin Xue. All analyses were strictly anchored on NJMU / NJU-MARC / Sir Run Run Hospital / `Chaojun Li` biomedical network.

| Metric | Count |
|---|---:|
| Raw merged candidates (PubMed EFetch targeted + EuropePMC + OpenAlex) | 208 |
| **Total homonyms purged** | **126** |
| — NJU Physics / Hydrogel (`Yi Cao / Wei Wang` lab, incl. post-audit purge of `PMC12988206`) | 101 |
| — Cypre / Berkeley / CSHL ORCID conflation | 15 |
| — USF Bioinformatics (`Uversky` / disorder) | 1 |
| — Other unverified / non-biomedical | 9 |
| **Clean kept biomedical papers** | **82** |
| Clean kept papers with PMCID | 50 |
| **Clean PMC JATS XMLs audited (100% of PMCIDs)** | **50** |
| **Clean ESM `.docx/.xlsx/.txt/.zip` files scanned** | **35** |
| Unique oligo entries extracted & BLASTed (`blastn-short`, human + mouse) | 337 |

## 2. Adjudicated L2 Oligonucleotide Candidates (0% FP Screened)

### M2-F1 — `PMC13616314` (`10.1002/advs.77875`, *Adv Sci* 2026) — `L2_HIGH_CONFIDENCE_CANDIDATE`
- **Source**: `ADVS-13-e77875-s001.docx`, Paragraph 49
- **Claimed target**: *"targeting the 3' untranslated region (3'UTR) of mouse Fbp1"*
- **Sequences**: Sense `5'-GGAUGAGAAUGUGAAGAAUTT-3'`, Antisense `5'-AUUCUUCACAUUCUCAUCCTT-3'`
- **Evidence**: Fails to match mouse `Fbp1` (`NM_019395.3`, best 5 mm / 19 nt), human `FBP1` (`NM_000507.4`, best 5 mm / 19 nt), or rat `Fbp1` (`NM_012558.3`, best 5 mm / 19 nt), and has zero `Fbp1`/`FBP1` hits in local GENCODE `mouse_transcripts` or `human_transcripts` (closest transcript hit: human `GGCX`, 18/19 nt, 1 mm).
- **Note**: Graded `L2` pending manual check against full unannotated mouse genomic *Fbp1* 3'UTR.

### M2-F2 — `PMC9684557` (`10.1038/s41419-022-05353-z`, *Cell Death Dis* 2022) — `L2_HIGH_CONFIDENCE_CANDIDATE`
- **Source**: `41419_2022_5353_MOESM5_ESM.docx`, Table S4 (*"Primer sequences used"*, *Mus musculus*)
- **Claimed target**: `PP2Acα` (`Ppp2ca`)
- **Sequences**: F `5'-GAACAATAGCCAGTTATTCAGG-3'`, R `5'-TAATGAGCAATGGTAAGGAGC-3'`
- **Evidence**: Fails to match mouse `Ppp2ca` (`NM_019411.4`, F 9 mm / 22 nt, R 8 mm / 21 nt), human `PPP2CA` (`NM_002715.4`, F 8 mm / 22 nt, R 7 mm / 21 nt), or rat `Ppp2ca` (`NM_017039.3`, F 9 mm / 22 nt, R 8 mm / 21 nt). By contrast, Table S3's human `siPP2Acα` in the same paper matches human `PPP2CA` **19/19 exact (0 mm)**.
- **Note**: Graded `L2` pending manual check against genomic *Ppp2ca* locus (e.g., potential mislabeled genotyping primers or transcription error).

### M2-F3 — `PMC9260440` (2022) — `L2_SINGLE_PRIMER_MISMATCH`
- **Source**: PMC JATS XML, Table (*"Primer sequences used for quantitative PCR"*)
- **Claimed target**: `Calcineurin` (mouse `Ppp3ca`)
- **Sequences**: F `5'-TTACGGAGGTATGCGCTGAC-3'`, R `5'-ATGCGGGGAGCAGTTGAAC-3'`
- **Evidence**: Reverse primer is an **exact minus-strand match** to mouse `Ppp3ca` (`NM_008913.6`, pos=1692), whereas the forward primer fails to match `Ppp3ca` (best 7 mm / 20 nt; best local mouse transcript hit 14/20 to `Pik3r2`).
- **Note**: Single-primer mismatch; graded `L2` (possible typo or exon-junction primer).

## 3. ICLAC v14 Cell Line Screen (608 Entries, `<ref-list>` Excluded)
- **Table-1 (`no_authentic_stock`, L2)**: **0 hits**.
- **Table-2 (`authentic_stock_known`, L3/FP)**: 6 raw hits — `U-937` (`PMC10081785`, HPA database mention, L3), `MKN28` (`PMC12684256`, L3), `WRL 68` (`PMC13281769`, L3), plus 3 benign terminology FPs (`SH-3` -> `SH3 domain` in `PMC7205775`; `KAT4` -> antibody in `PMC9260440`; `ACC2` -> enzyme in `PMC9421584`).

## 4. Clinical/ML Math & `statcheck`
- Extracted **8** complete statistical test tuples (`t`, `F`, `chi2`, `r`, `z`) across 50 clean XMLs: **0 inconsistent**, **0 gross decision errors**.

## 5. Segregated Benign Oligos (0% FP Verification)
- **20/20** classified `QPCR_PRIMER` entries matched exact target transcripts.
- **94** CRISPR `CTLA4-spacer` cloning oligos (`PMC13847309`), **30** genotyping/ChIP/cloning/mutagenesis oligos, **6** SNP genotyping primers (`PMC12961355`: `rs6688441`, `rs3806394`), **3** non-targeting scramble siRNAs (`PMC6341897`, `PMC9684557`), and **4** `Runx2`/`Bglap` 1-mm target-gene matches were cleanly segregated as benign.
