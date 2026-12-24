# Full-Career Legal OA Primer/siRNA/shRNA/sgRNA BLAST & PMC JATS XML Audit — Baosheng Guo (郭保生)

**Batch Rank**: Batch 7 #5 (R35)  
**ORCID**: `0000-0002-4510-5418` | **OpenAlex**: `A5080047229`  
**Affiliations**: Nanjing Drum Tower Hospital / Nanjing University Medical School (earlier: Hong Kong Baptist University)

## 1. Executive Summary

| Metric | Count | Notes |
| --- | ---: | --- |
| Raw merged career candidates | 122 | OpenAlex (108) + ORCID (80) + EuropePMC ORCID (64) + EuropePMC name (88) |
| Verified career works (homonyms purged) | 103 | 19 homonyms/unverified excluded; span 2010–2026 |
| Verified works with PMCID | 47 | All 47 fetched (42 EuropePMC, 5 NCBI; **0 unavailable**) |
| Authorship roles (XML denominator, n=47) | — | `corresponding_last`: 8, `co_corresponding`: 9, `first`: 1, `middle`: 28, `unknown`: 1 |
| Unique oligos extracted (≥15 nt) | 55 | Across 9 JATS XML papers |
| Excluded synthetic aptamers / SELEX library | 8 | 4 clinical aptamers (`PMC4632726`) + 4 SELEX library/random oligos (`PMC5508976`) |
| Excluded miRNA / medaka fish oligos | 11 | 4 `miR-214-3p` (`PMC4786676`) + 7 medaka `Oryzias latipes` (`PMC3921145`) |
| Verified mammalian oligos (exact match) | 34 | Matched via local `hm_refseq_rna` + targeted NCBI QBLAST |
| **Confirmed BLAST L1 papers / oligos** | **1 / 2** | **`PMC6783548`** (*Nat Commun* 2019, **`middle` author #11/18**, NOT corresponding) |
| **Confirmed ICLAC v14 Table-1 L2 papers** | **0** | 529 patterns scanned across 47 JATS XML bodies |
| **Closed-form math / statcheck / OR-HR-RR CI issues** | **0** | Scanned across all 47 JATS XML bodies and tables |

---

## 2. Confirmed BLAST L1 Finding (Middle-Author Attribution)

### `R35-BLAST-L1-001` — `PMC6783548` (*Nature Communications*, 2019)
- **DOI**: `10.1038/s41467-019-12163-z`
- **Title**: *HIF1α inhibition facilitates Leflunomide-AHR-CRP signaling to attenuate bone erosion in CRP-aberrant rheumatoid arthritis*
- **Authorship Role**: **Middle author (11 of 18; non-corresponding)** — Hong Kong Baptist University group paper.
- **Finding**: Wrong-species (avian) `HIF1A` primer pair reported for `HIF1α` qRT-PCR in a mouse/rat/human rheumatoid arthritis study:
  - Sense/Forward: `5'-TCCATTATGAGGCTGACCATC-3'` (21 nt) → **21/21 (100%)** match to avian `HIF1A` (`Phasianus colchicus` `XR_016467145`/`XM_090141808`, `Meleagris gallopavo` `XM_085225793`). No significant hit to mouse, human, or rat `HIF1A`.
  - Antisense/Reverse: `5'-CCATCCTCAGAAAGCACCATA-3'` (21 nt) → **21/21 (100%)** match to avian `HIF1A` (`Coturnix japonica` `XR_014946810`/`XM_085549567`, `Phasianus colchicus` `XR_016467145`). No significant hit to mouse, human, or rat `HIF1A`.
- **Internal Controls (same paragraph)**: All other three primer pairs in the same sentence match `Mus musculus` transcripts identically:
  - `CRP`: `Mus musculus Crp` (`NM_007768.4`, 21/21 & 23/23)
  - `TRAP5b`: `Mus musculus Acp5` (`NM_007388.3`, 20/20 & 20/20; `TRAP5b` is an established synonym of `Acp5`)
  - `GAPDH`: `Mus musculus Gapdh` (`NM_001411840.1`/`NM_001411841.1`, 21/21 & 23/23)
- **Anti-FP & Correction Checks**:
  - The only occurrence of `"chicken"` in `PMC6783548` refers to *"immunization with chicken-derived collagen type II"* for the mouse collagen-induced arthritis (CIA) model; no avian cells or tissues were assayed.
  - A published Author Correction (`PMC7308310` / `10.1038/s41467-020-16901-6`, 2020-06-22) replaced Western blot lanes in **Figs. 4i (`ARNT`) and 5a (`HIF1alpha`)** from wrong membranes, but **did NOT address or correct** the `HIF1α` primer sequences.

---

## 3. Ruled-Out Candidates & 0% FP Exclusions

- **`PMC5798567` (2018, middle)** — All 8 Stage-1 `CANDIDATE_WRONG_GENE` flags were sentence-label off-by-one parsing artifacts in semicolon-delimited body text. Verbatim XML + local/online BLAST confirm every pair matches its true target (`GAPDH`, rat `Ihh` `NM_053384` 20/20, `Col2a1`, `Acan`, `Col10a1`, `Mmp13`, `Runx2`, universal `18S rRNA`).
- **`PMC12648000` (2025, `corresponding_last`)** — All 3 siRNAs verified clean: mouse `Crtac1` (19/19), human `CRTAC1` (21/21), human `SIRT3` (19/19).
- **`PMC5117750` (2016, middle)** — All 4 `HIF-1α` oligos (`shRNA #1`, `shRNA #2`, `F`, `R`) verified 100% exact `Rattus norvegicus` `Hif1a` matches via online NCBI QBLAST (19/19, 19/19, 21/21, 20/20); `β-actin` matches `Actb`.
- **`PMC9745557` (2022, `corresponding_last`)** — `si-Mef2c` (`GCATTGAACAAGAAAGAAA`) matches `Mus musculus` `Mef2c` (`NM_025282.4`, 19/19).
- **`PMC4632726` (2015, middle)** — 4 synthetic SELEX aptamers (`Macugen`, `Sgc8`, `TD05`, `ARC1779`) excluded.
- **`PMC5508976` (2015, middle)** — 4 SELEX ssDNA library primers / random control sequence (`Rd`) excluded.
- **`PMC4786676` (2016, middle)** — 4 `miR-214-3p` gRNA and isoform oligos excluded (`Mir214` exact match).
- **`PMC3921145` (2014, middle)** — 7 Japanese medaka (*Oryzias latipes*) bone-metabolism primers (`ChgH`, `ERα`, `Vtg1`, `Vtg2`) excluded as non-mammalian fish targets.

---

## 4. Attribution Assessment
Across all 17 corresponding-author (`corresponding_last` + `co_corresponding`) and 1 first-author JATS XML papers audited in full, **0 confirmed BLAST L1s, 0 ICLAC L2s, and 0 closed-form math/statcheck errors** were found. The single confirmed BLAST L1 (`PMC6783548` avian `HIF1A` primer pair, uncorrected by the 2020 blot erratum) occurs in a **middle-author (11/18, non-corresponding)** HKBU collaborative paper.
