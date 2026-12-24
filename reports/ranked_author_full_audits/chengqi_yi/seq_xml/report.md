# Legal OA Primer/Oligo & PMC JATS XML Audit — R58 Chengqi Yi (伊成器)

- **Author**: Chengqi Yi (伊成器), School of Life Sciences / Center for Life Sciences, Peking University
- **ORCID**: `0000-0003-2540-9729` | **OpenAlex**: `A5014470638` | **Rank**: 58
- **Domain Guardrail**: Epitranscriptomics / RNA editing / base editing / sequencing technology — synthetic RNA substrates, library adapters, barcoded RT oligos, pegRNAs, and engineered guide RNAs are **strictly excluded** from RefSeq gene-mismatch flags.
- **Overall Verdict**: **`L2_ICLAC_FLAG`** (**0** confirmed oligo L1s, **1** verified ICLAC v14 Table-1 `L2` cell-line finding in `PMC9124189` [`BGC-823` → HeLa], **0** closed-form math/statcheck errors, **0** retractions, **7** published corrections/errata)

## 1. Identity-Pinned OA Corpus & XML Denominator

| Metric | Value |
| --- | ---: |
| ORCID works (`0000-0003-2540-9729`) | 46 |
| EuropePMC ORCID works | 100 |
| PubMed AUID (`[auid]`) PMIDs | 61 |
| PubMed PKU+RNA name PMIDs | 87 |
| EuropePMC affiliation candidates | 229 |
| Homonyms strictly purged | 82 |
| **Merged unique career works (2008–2026)** | **154** |
| Works with PMCID | 73 |
| **Full-body PMC JATS XMLs downloaded & scanned** | **60** |
| XML unavailable (metadata-only / non-OA) | 13 |
| ESM spreadsheet/docx refs identified in XMLs | 97 |
| Legal OA ESM `.xlsx`/`.docx`/`.xls` files downloaded (publisher CDNs) | 54 |
| Retractions | 0 |
| Publisher Errata / Author Corrections | 7 |

> Note: OpenAlex API returned no response from R1 during harvest; the corpus was identity-pinned via ORCID + EuropePMC ORCID + PubMed AUID plus strictly filtered Peking University School of Life Sciences / CLS / University of Chicago (RNA/epitranscriptomics) matches.

## 2. Oligo Forensics & Local `blastn` (`hm_refseq_rna`, `-num_threads 4`)

- **Total deduplicated oligo mentions audited**: **487** (234 inline/table XML + 253 OA supplementary files)
- **Unique oligo sequences (15–65 nt, complexity-filtered)**: **439** across **18** papers
- **Category breakdown (domain guardrail applied)**:
  - `synthetic_adapter_cloning_other`: **242** (excluded from RefSeq mismatch flags)
  - `guide_edit_sgrna_pegrna`: **13** (excluded from RefSeq mismatch flags)
  - `qpcr_sirna_shrna`: **81**
  - `primer_untyped`: **151**
- **`F == R` identical primer pairs**: **0**
- **`F == rc(R)` raw hits**: **31** → **0 confirmed anomalies** (all 31/31 in `PMC4564277`, `pone.0137439.s013.xlsx`, are synthetic dsDNA EMSA binding probe duplexes: `ERF1`, `2EBS-S5..S13`, `TGT-S9/S10`, `TATA-S10`, `GCG-S10`, `GCGC-S10`, `TEIL-36`, `m1/m2/5m`)
- **Cross-gene verbatim duplicate raw hits**: **0** → **0 confirmed anomalies**
- **Local `blastn` (`blastn-short`, `hm_refseq_rna`, `-num_threads 4`)**:
  - Target oligo mentions queried: **232** (**231** unique sequences)
  - Known-gene-labeled oligos evaluated: **26** (**20** exact 0-mm on-target hits, **6** no full-length RefSeq hit)
  - **`0`-mismatch wrong-gene mismatches**: **0**
- **Confirmed Oligo L1 anomalies**: **0**

## 3. ICLAC v14 Table-1 Misidentified Cell Line Audit (`L2`)

- **Register scanned**: ICLAC v14 Table 1 (**560** `no_authentic_stock` entries) across **60** full-body PMC JATS XMLs (body-only)
- **Raw hits**: **10** | **Context-verified hits**: **2** | **Confirmed `L2` findings**: **1** (**9** false positives strictly rejected: `ACN` acetonitrile, `CMP` common myeloid progenitors, `C16` ceramide, `C13` nucleoside, `CCL3` gene, `MDS` plot/syndrome)

### Verified `L2` Finding

| PMCID | DOI | Year | Journal | Cell Line | ICLAC ID | Contaminant | Author Role | Experimental Scope |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| `PMC9124189` | `10.1038/s41421-022-00395-1` | 2022 | *Cell Discovery* | **`BGC-823`** | `ICLAC-00570` (`CVCL_3360`) | **HeLa** (no authentic stock) | Co-corresponding senior author (`Yi C, Zhou T`) | 13 body mentions: shRNA KD, Western blot (Fig. 6a), Transwell migration/invasion (Fig. 6b–c, Supp. Fig. S3), SCID metastasis (Fig. 6d–f), BALB/c nude xenograft |

> Fair attribution note: `PMC9124189` (*"m6Am methyltransferase PCIF1 is essential for aggressiveness of gastric cancer cells by inhibiting TM9SF1 mRNA translation."*) also independently used AGS gastric cancer cells and PDX-derived cells.

## 4. Closed-Form Math & Inline `statcheck`

- **OR / HR / RR + 95% CI bounds checked**: **0** (**0** outside CI)
- **Inline `statcheck` (`t`, `F`, `chi2`) checked**: **0** (**0** mismatches)

## 5. Retractions & Published Corrections

- **Retractions**: **0**
- **Corrections / Errata**: **7**
  - 2012 Nature Chemical Biology (`10.1038/nchembio1212-1008a`): Erratum: N6-Methyladenosine in nuclear RNA is a major substrate of the obesity-associated FTO (Nature Chemical Biology (2011) 7 (885-887))
  - 2010 EMBO Reports (`10.1038/embor.2010.129`): Erratum: Structural insight into the oxidation-sensing mechanism of the antibiotic resistance of regulator MexR (CNS Drugs (2010) DOI: 10.1038/embor.2010.96)
  - 2026 Journal (`10.1038/s41587-026-03436-2`): Author Correction: Near-cognate tRNAs increase the efficiency and precision of pseudouridine-mediated readthrough of premature termination codons.
  - 2025 Journal (`10.1038/s41586-025-09464-3`): Author Correction: RNA codon expansion via programmable pseudouridine editing and decoding.
  - 2022 Journal (`10.1038/s41421-022-00448-5`): Author Correction: Integrated characterization of SARS-CoV-2 genome, microbiome, antibiotic resistance and host response from single throat swabs.
  - 2024 Journal (`10.1038/s41587-024-02252-w`): Author Correction: Re-engineering the adenine deaminase TadA-8e for efficient and specific CRISPR-based cytosine base editing.
  - 2024 Journal (`10.1038/s41589-024-01622-4`): Author Correction: Engineering a precise adenine base editor with minimal bystander editing.
