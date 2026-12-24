# Full-Career Legal OA Primer/Oligo & PMC JATS XML Forensics Audit — Fanjiang Kong (孔凡江)

**Rank #25 (Batch 5)** | **ORCID**: `0000-0001-7138-1478` | **OpenAlex**: `A5081419044`  
**Affiliation**: Guangzhou University / Northeast Institute of Geography and Agroecology, CAS  
**Research Domain**: Plant biology / soybean (*Glycine max*) & *Arabidopsis* genetics  
**Overall Verdict**: **CLEAN** (0 confirmed integrity anomalies; 0% false positives enforced)

## 1. Corpus Disambiguation & Legal OA XML Harvest

| Metric | Value |
|---|---|
| Total merged career works (2005–2026) | **277** |
| Exact ORCID-linked works | 207 |
| Name + affiliation/plant-topic verified (Europe PMC) | 46 |
| Name + affiliation/plant-topic verified (PubMed) | 24 |
| Works with DOI / PMID | 274 / 235 |
| Unique PMCIDs resolved | **142** |
| Legal OA PMC JATS XML downloaded | **142 / 142** (120 Europe PMC + 22 NCBI efetch; 0 unavailable) |
| XML parse errors | 0 |
| Articles with `<body>` full text / `<table-wrap>` tables | 124 / 59 |

## 2. Plant-Biology Primer / Oligo Forensics

> **Domain Control**: Because Fanjiang Kong studies soybean (*Glycine max*) and *Arabidopsis*, valid plant primers are **never** penalized for not matching human/mouse RefSeq. Screening targets `F==R` identical/reverse-complement pairs, cross-gene verbatim duplicate pairs, and targeted plant NCBI QBLAST only for suspicious swaps.

| Check | Result |
|---|---|
| Papers with inline oligo/primer sequences in XML | 11 |
| Total extracted inline oligo entries | 70 |
| Unique inline oligo sequences | **70** |
| `F == R` identical or reverse-complement pairs | **0** |
| Cross-gene verbatim duplicate pairs | **0** |
| Suspicious swaps triggering plant NCBI QBLAST | **0** |

**Manual spot-check of the 70 unique inline sequences**: All represent standard, domain-appropriate molecular biology oligonucleotides, including gene-specific cloning primers with restriction overhangs (`EcoRI`/`NdeI`/`BamHI`/`XhoI`), USER-cloning uracil primers (`PMC3929636`), and bacterial 16S rRNA universal primers (`ACTCCTACGGGAGGCAGCA` / `ACTCCTACGGGAGGCAGCAG`, `PMC13113292` and `PMC9403479`) in rhizosphere/microbiota studies.

**Coverage Transparency Note**: 14 explicit primer/oligo supplementary Excel files (e.g., *Plant Biotechnology Journal* Table S1 files) were referenced in JATS XML `<supplementary-material>` metadata, but could not be retrieved via sanctioned automated endpoints (Europe PMC `supplementaryFiles` timed out within the 15 s cap; PMC `bin/` returned HTTP/HTML redirects). No access-control bypass was attempted.

## 3. ICLAC v14 Misidentified Cell-Line Scan

- **Full Register Scanned**: All **459** ICLAC v14 Table-1 entries (`no_authentic_stock`), yielding **322** alphanumeric patterns.
- **Alphanumeric Raw Hits**: **0** across all 142 JATS XML files.
- **Numeric-Only Pattern Audit**: An initial unfiltered pass flagged 7 matches to the bare numeric string `"222"` (`PMC10560287`, `PMC11020666`, `PMC12913949`, `PMC7293418`, `PMC7936130`, `PMC8590347`, `PMC9616897`). Context inspection confirmed every hit was a benign number (page range `212–222` / `215–222`, SNP position `222`, journal volume `222`, temperature `222°C`, sample count `n = 222`, microbiota table value `18.222`).
- **Confirmed ICLAC v14 Hits**: **0** (expected for plant genetics).

## 4. Closed-Form `OR/HR/RR` 95% CI Math Audit

- Reported `OR/HR/RR` expressions with 95% CIs detected & verified: **9**
- Point estimates outside reported 95% CI: **0**
- High log-scale CI asymmetry flags (`|ln(U/E) - ln(E/L)| > 0.25`): **0**

## 5. Live Retraction & Notice Check

- **Retractions**: **0** across 277 merged career works.
- **Notices Reviewed**: **1** (`PMC11224158` / `10.1007/s42994-024-00161-9`, *aBIOTECH* 2024, *"Correction: Current overview on the genetic basis of key genes involved in soybean domestication"*). Full XML text confirms this is strictly an **Open Access license conversion** (authors opted for Open Choice CC-BY 4.0 after Online First publication of `10.1007/s42994-022-00074-5`) with **zero** scientific or data changes.
- **Integrity-Related Corrections / Expressions of Concern**: **0**.

## 6. Conclusion

Across **277** disambiguated career works (2005–2026) and **142/142** legally harvested OA PMC JATS XML full texts, **Fanjiang Kong (`0000-0001-7138-1478`)** shows **0 retractions, 0 integrity notices, 0 ICLAC v14 cell-line hits, 0 `F==R` or cross-gene duplicate inline primer anomalies, and 0 `OR/HR/RR` CI math errors**. Overall `seq_xml` audit verdict: **CLEAN**.
