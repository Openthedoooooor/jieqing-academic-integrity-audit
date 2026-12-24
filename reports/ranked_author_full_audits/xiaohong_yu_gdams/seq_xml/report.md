# Modality 2 Audit Report: Rank 132 — Xiao Hong Yu (GDAMS / GDPH)

- **ORCID**: `0000-0003-2491-9110`
- **OpenAlex**: `A5022636146`
- **Seeds**: `10.1371/journal.pbio.3002961` (*PLoS Biology*, 2025, `PMC11790156`) & `10.7554/elife.87935` (*eLife*, 2024, `PMC11398866`)
- **Audit Scope**: Disambiguation firewall, PMC JATS XML & OA ESM `.docx/.xlsx` harvesting, NCBI `blastn-short` (`human_transcripts` & `mouse_transcripts`) + Ensembl REST genomic/cDNA verification, ICLAC v14 (`608` entries, `<ref-list>` excluded), `statcheck`, and live PubMed notice check.

## 1. Disambiguation & Homonym Firewall

| Metric | Count |
|---|---:|
| Global PubMed raw exact-name hits (`Yu, Xiaohong` / `Xiao-Hong` / `Xiao Hong`) | **377** |
| Univ. of South China atherosclerosis homonym PMIDs excluded | **65** |
| Unique candidates inspected via PubMed EFetch XML | **496** |
| Rejected (inspected: 458 initial-only, 13 off-topic/homonym, 4 homonym aff) | **475** |
| **Accepted ORCID-verified corpus** (`20` with PMCID, `1` Commentary w/o PMCID) | **21** |

- **By Role**: `senior_or_corr`: **15**, `first_or_co_first`: **6**
- **By Era**: `2023–2026 (GDAMS)`: **12**, `2019–2022 (HMRI transition)`: **6**, `2014–2018 (HMRI)`: **3**
- **By Type**: Research articles: **19**, Reviews: **2**
- **Live PubMed Notice Status**: **0** retractions, **0** expressions of concern, **0** errata across **21/21** PMIDs.

## 2. Coverage & Model Organisms

- **PMC JATS XMLs downloaded**: **17 / 20** PMCIDs (missing/embargoed: `PMC10761048`, `PMC12949226`, `PMC12881556`).
- **Genuine binary OA ESM files audited** (`PK` zip magic verified): **6** files across both seeds (`PMC11398866`: `supp2.docx`, `supp3.docx`, `supp4.docx`, `fig4_data2.xlsx`; `PMC11790156`: `S1 Table` `.docx`, `S1 Data` `.xlsx`). **13** HTML challenge/redirect stubs from PMC/EuropePMC were detected by magic-byte check and discarded (zero anti-bot bypass).
- **Model Organisms**: Predominantly **mouse/human** mammalian immunology; several papers also study *Toxoplasma gondii* (`PMC11348266`, `PMC9765454`) or *Plasmodium* (`PMC10470592`, `PMC9353503`, `PMC7128466`, `PMC6251914`), with **0** parasite oligos mixed into mammalian BLAST denominators.

## 3. Summary of Findings (`0%` FP)

| Check | Audited | Confirmed L1 | Confirmed L2 | L3 / Info-Only | FP Purged |
|---|---:|---:|---:|---:|---:|
| Primer / siRNA / sgRNA BLAST (`human` + `mouse` + Ensembl) | **114** (63 XML + 51 seed ESM) | **0** | **3** | **4** | **0** |
| ICLAC v14 (`608` entries, `<ref-list>` excluded) | **17** XMLs + **6** ESMs | **0** | **0** | **1** (`U-937`, Table-2) | **2** (`SH-2`, `CCL3`) |
| `statcheck` (APA `t/F/r/χ²` tuples) | **17** XMLs | **0** | **0** | **0** | **0** |
| Live PubMed notices (`CommentsCorrectionsList`) | **21** PMIDs | **0** | **0** | **0** | **0** |

## 4. Confirmed `L2` Reagent-Table Findings (Both OA Seeds)

> [!IMPORTANT]
> These findings are strictly **reagent-table documentation, copy-paste, and species-label errors** verified verbatim from the official OA supplementary tables and Ensembl genomic/cDNA sequences. They are **not** claims of data fabrication; they warrant author clarification or corrigendum.

1. **`R132-L2-001` — `PMC11398866` (*eLife*, 2024, `10.7554/elife.87935`, `Table S2`)**
   - **`Human-Gapdh` Reverse primer copy-paste error**: Lists `CCCTATTCCCCACAACACAC`, duplicated verbatim from the adjacent `Human-Vangl2` Reverse row (exact RC match to human `VANGL2` genomic `ENSG00000162738`).
2. **`R132-L2-002` — `PMC11790156` (*PLoS Biology*, 2025, `10.1371/journal.pbio.3002961`, `S1 Table`)**
   - **Concatenated mouse `Gapdh` primers**:
     - `Gapdh-F`: `AAGGTCATCCCAGAGCTGAATGAGGGCCTCTTCATCTCC` (39 nt) = 20-nt `Gapdh-F` + 19-nt mouse `Vangl2-F` (`TGAGGGCCTCTTCATCTCC`).
     - `Gapdh-R`: `CTGCTTCACCACCTTCTTGAGCCCGTGGAGTTAATTGGT` (39 nt) = 20-nt `Gapdh-R` + 19-nt mouse `Vangl2-R` (`GCCCGTGGAGTTAATTGGT`).
3. **`R132-L2-003` — `PMC11790156` (*PLoS Biology*, 2025, `10.1371/journal.pbio.3002961`, `S1 Table`)**
   - **Species-mismatched mouse `Vangl2` siRNA**: Labeled `Vangl2 siRNA (Mouse)`, sequence `UCCCAAGUCACACAAGUUUTT` (core 19-mer `TCCCAAGTCACACAAGTTT`) is a **19/19 exact match to human `VANGL2` (`ENSG00000162738`)**, with **2 internal mismatches** to mouse `Vangl2` (`ENSMUSG00000026556`: `TCCCAAGTCACATAAGTTC`).

## 5. Minor `L3` Observations & Clean Verifications

- **`PMC11790156` `S1 Table` `GAPDH-F` (human section)**: `GCTGGTCATCAACGGGAAA` has `0/19` match to human `GAPDH` (`ENSG00000111640`) and matches mouse `Gapdh` (`ENSMUSG00000057666`) with 2 mismatches (`GCTTGTCATCAACGGGAAG`).
- **`PMC11398866` & `PMC11790156` mouse `Vangl2-R` (`GCCCGTGGAGTTAATTGGT`)**: Propagated across both papers; aligns to mouse `Vangl2` (`ENSMUSG00000026556`) with a 1-nt indel (`ACCAATTAACTCCACGGGC` vs `CACCAATAACTCCACGGGC`).
- **`PMC11398866` `Mouse-Il1b-F` (`CACAGCAGCACATCAACAAG`)**: 1-nt mismatch vs mouse `Il1b` (`CGCAGCAGCACATCAACAAG`).
- **`PMC8278075` (*J Cell Mol Med*, 2021) `Sox9` primers**: `TACCTACGGCATCAGCAGCTC` aligns to `Sox9` with 5' mismatches vs mouse/human/rat.
- **`PMC4860955` (*Cell Discovery*, 2016)**: `U-937` is ICLAC v14 **Table-2 (`authentic_stock_known`)** info-only (`L3`).
- **Cleanly verified (0% FP)**: 2 CRISPR sgRNAs with `CACCG` overhangs (`Inpp5d`, `Socs1`), 9 siRNAs with `TT` overhangs (`PMC9031956`), 2 scrambled controls (`PMC4860955`, `PMC11398866`), `Human-Pdlim2` exon-exon junction siRNA (`PMC11398866`), and `Human-VANGL2` genomic primers (`PMC11398866` & `PMC11790156`).
- **ICLAC FPs purged**: `SH-2` (`PMC10470592` = SHIP1 `SH2 domain`), `CCL3` (`PMC7758250` = chemokine `CCL3`).
