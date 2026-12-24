# Legal OA Primer/Oligo & PMC JATS XML Audit — R49 Xiaofeng Fang (方晓峰)

- **Author**: Xiaofeng Fang (方晓峰), Center for Plant Biology / School of Life Sciences, Tsinghua University
- **ORCID**: `0000-0003-1161-9186` | **OpenAlex**: `A5044195620` | **Batch**: 10 #4 (Rank 49)
- **Model Organism Guardrail**: *Arabidopsis thaliana* / *Oryza sativa* (plant biology — strictly no mammalian RefSeq mismatch flags)
- **Overall Verdict**: **`CLEAN`** (0 confirmed oligo L1s, 0 ICLAC L2s, 0 closed-form math errors, 0 retractions)

## 1. Identity-Pinned OA Corpus & XML Denominator

| Metric | Value |
| --- | ---: |
| ORCID works (`0000-0003-1161-9186`) | 49 |
| EuropePMC ORCID works | 52 |
| PubMed AUID (`[auid]`) PMIDs | 20 |
| EuropePMC affiliation candidates | 57 |
| Homonyms strictly purged | 21 |
| **Merged unique career works (2010–2026)** | **55** |
| Works with PMCID | 20 |
| **Full-body PMC JATS XMLs downloaded & scanned** | **19** |
| XML unavailable (`PMC4552489`, metadata-only) | 1 |
| Supplementary table/doc refs identified in XMLs | 68 |
| Legal OA supplementary `.xlsx`/`.docx` files downloaded | 38 |
| Retractions | 0 |
| Publisher Errata / Author Corrections | 3 |

> Note: OpenAlex API returned an HTTP connection error from the remote server during harvest; the corpus was identity-pinned via ORCID + EuropePMC ORCID + PubMed AUID plus strictly filtered Tsinghua / John Innes / *Arabidopsis* EuropePMC matches.

## 2. Plant-Safe Oligo Forensics (Inline XML + Legal OA Supplementary Files)

- **Total oligo mentions audited**: **428** (3 inline XML + 425 OA supplementary `.xlsx`/`.docx`)
- **Unique oligo sequences (15–60 nt, complexity-filtered)**: **388** across **5** papers
- **`F == R` identical primer pairs**: **0**
- **`F == rc(R)` raw hits**: 8 → **0 confirmed anomalies** (all 8/8 in `PMC12227672` are site-directed point-mutation, deletion, or domain-swap QuikChange-style complementary primer pairs: `SPD133A`, `SPK136A`, `SPDKK3A`, `SPIDR1R6V`, `SPIDR1E9V`, `SPΔIDR2`, `SPΔNLS`, `NLCD-SP`)
- **Cross-gene verbatim duplicate raw hits**: 5 → **0 confirmed anomalies** (all 5/5 adjudicated below)
- **Negative-control / GFP hijack raw hits**: 1 → **0 confirmed anomalies** (Gateway `attB2` + `OsSEa` reverse primer shared between `221-OsSEa-R` and `pCold-XbaI-OsSEa-GFP-R`)
- **Confirmed Oligo L1 anomalies**: **0**

### Cross-Gene Duplicate & Hijack Adjudication

| PMCID | Pair | Classification | Verification |
| --- | --- | --- | --- |
| `PMC11928522` | `MORF8 N+IDR F` vs `Os MORF8 N+IDR F` | Benign (same gene prefix) | QBLAST 26/26 nt exact hit to *A. thaliana* `AT3g15000` (`MORF8`, `E=2.87e-05`) |
| `PMC11928522` | `psbE-214 F/R` vs `psbF-77 F/R` | Benign (chloroplast operon) | Adjacent co-transcribed genes in `psbEFLJ` operon; QBLAST 20/20 nt exact chloroplast hits (`OZ204937`, `E=0.0074`) |
| `PMC12227672` | `RT-apri-miR528-R` vs `pri-miR528-R` | Benign (sense/antisense alias) | Same rice `miR528` locus; expected no full-length match in *A. thaliana* |
| `PMC13421324` | `SAM8-R` vs `pSAM8-R` | Benign (CDS/construct alias) | Same gene (`SAM8` vs `pSAM8` construct) |
| `PMC12227672` | `221-OsSEa-R` vs `pCold-XbaI-OsSEa-GFP-R` | Benign (Gateway GFP-tag alias) | Same gene `OsSEa`; triggered regex only by `-GFP` in plasmid name |

## 3. Targeted Online NCBI QBLAST Verification (`core_nt`, *Arabidopsis thaliana*)

- **RID**: `JT74P7WX014` | **Status**: `ok` | **Elapsed**: `25.9s` (cap ≤ 180s) | **Queries**: 11
- Confirmed exact on-target hits for `MORF8` (`AT3g15000`, 26/26 and 22/22 nt), chloroplast `psbE-psbF` (`OZ204937`, 20/20 nt F and R), `FCA` (`Z97340`/`Z82993`, 21/21 nt), and canonical SALK T-DNA left border `LBb1.3` (`HG967684`, 19/19 nt). Synthetic stem-loop (`RT-miR528-R`), linker, Gateway `attB2`, and rice-specific `miR528` oligos showed no unexpected *Arabidopsis* nuclear off-target anomalies.
- **QBLAST Anomalies**: **0**

## 4. ICLAC v14 Cell Line Audit & Closed-Form Math

- **ICLAC v14 Table-1 body-only scan** (19 full-body XMLs, Methods/Results): **0** raw hits, **0** context-verified hits.
- **Supplemental mammalian cell-line/culture scan** (40+ canonical lines & culture markers across 19 XML bodies): **8** raw hits, **0** ICLAC high-risk L2 hits.
- **Closed-form math (OR/HR/RR + 95% CI)**: 0 checked, **0** outside CI.
- **Inline statcheck (`t`, `F`, `r`, `chi2`)**: 0 checked, **0** mismatches.

## 5. Retractions & Published Corrections

- **Retractions**: **0**
- **Corrections / Errata**: **3**
  - 2025 *CELL RESEARCH* (`10.1038/s41422-025-01134-3`): A thermosensor FUST1 primes heat-induced stress granule formation via biomolecular condensation in <i>Arabidopsis </i>(may, 10.1038/s41422-0
  - 2026 *Nature plants* (`10.1038/s41477-026-02482-7`): Author Correction: Pathogen-induced condensation of the guard cell RNA-binding protein SAIR1 fine-tunes translation for immunity.
  - 2026 *Nature plants* (`10.1038/s41477-026-02479-2`): Author Correction: Liquid-liquid phase separation of TZP promotes PPK-mediated phosphorylation of the phytochrome A photoreceptor.
