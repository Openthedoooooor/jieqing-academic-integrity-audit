# Full-Career Legal OA Plant-Safe Primer/Oligo & PMC JATS XML Forensics Audit — Xiangdong Fu (傅向东)

**Rank #81** | **ORCID**: `0000-0001-9285-7543` | **OpenAlex**: `A5069625727`  
**Affiliation**: Institute of Genetics and Developmental Biology, Chinese Academy of Sciences (IGDB CAS), Beijing  
**Research Domain**: Plant biology — *Oryza sativa* (rice), *Arabidopsis*, and *Triticum aestivum* (wheat) genetics  
**Overall Verdict**: **CLEAN** (0 confirmed integrity anomalies; 0% false positives enforced)

## 1. Extreme Homonym Disambiguation & Legal OA XML Harvest

> **Homonym Guardrail**: Strictly excluded **`Xiang-Dong Fu` (付向东, UCSD / Westlake University, RNA splicing / PTB / neurobiology)** and removed all non-plant IGDB/PubMed homonyms. During the ICLAC v14 scan, we also detected and purged one hidden IGDB neurobiology homonym (`PMC5170866`, *MBoC* 2016, author **Xiuping Fu** in Jia-Jia Liu's lab).

| Metric | Value |
|---|---|
| OpenAlex author profile verification | `A5069625727` (`Xiangdong Fu`, `0000-0001-9285-7543`, IGDB CAS, `works_count=145`) |
| Total clean merged career works (1998–2026) | **151** |
| Exact ORCID-linked works (EuropePMC) | 96 |
| Name + plant-aff/topic verified (EuropePMC) | 48 (47 aff+topic, 1 plant genomics) |
| Name + plant-topic verified (PubMed) | 7 |
| Homonyms / non-plant records excluded | **30** (7 homonym aff, 4 homonym topic, 12 insufficient plant evidence, 6 PubMed manual purges, 1 Xiuping Fu IGDB homonym `PMC5170866`) |
| Works with DOI / PMID | 151 / 149 |
| Unique PMCIDs resolved | **68** |
| Legal OA PMC JATS XML downloaded | **68 / 68** (0 unavailable, 0 parse errors) |
| Articles with `<body>` full text / `<table-wrap>` tables | 52 / 16 |
| Legal ESM files fetched & audited (`.docx`/`.xlsx`) | 7 saved / **6 audited** (2 papers; 23 candidates timed out on EuropePMC `supplementaryFiles`) |

*Note*: OpenAlex `/works` pagination returned HTTP 429 during collection; the career corpus was cleanly harvested via EuropePMC (ORCID + name/affiliation) and PubMed.

## 2. Plant-Safe Primer / Oligo Forensics

> **Domain Control**: Because Xiangdong Fu studies rice (*Oryza sativa*), *Arabidopsis*, and wheat, valid plant/plasmid/CRISPR/genotyping primers are **never** flagged as human/mouse RefSeq mismatches. Checks strictly targeted indisputable internal defects (`F == R` identical/reverse-complement pairs, corrupted non-DNA garbage, and exact cross-gene duplicate rows within the same table).

| Check | Result |
|---|---|
| Papers with extracted oligo/primer sequences (XML + ESM) | **5** |
| Total extracted oligo entries / unique sequences | 25 / **25** |
| `F == R` identical or reverse-complement pairs | **0** |
| Exact cross-gene duplicate rows (same table) | **0** |
| Corrupted non-DNA oligos (confirmed) | **0** |

**Manual review of 2 initial hyphen-flagged candidates (`PMC10814556`, Table 1)**: Both were verified as valid **LAMP** (loop-mediated isothermal amplification) inner primers using standard hyphens to delimit F1c–F2 and B1c–B2 segments (`FIP (F1C-F2)`: `TTCGGTTTGCAGCAAGAAGG-CTGCTCATGCTGTAAACCTA`; `BIP (B1C-B2)`: `TGCGATACATCGTGCTGCAA-GGGCATCGACAACCCA`).

**Coverage Transparency Note**: 8 explicit oligo/primer supplementary files were referenced in JATS XML `<supplementary-material>` metadata; sanctioned EuropePMC `supplementaryFiles` returned 7 files from 2 papers (6 `.docx`/`.xlsx` audited), while 23 candidate requests timed out within the 18 s cap. No access-control bypass was attempted.

## 3. ICLAC v14 Misidentified Cell-Line Scan

- **Register Scanned**: Full `Cross-Contaminations_v14_distribution.xlsx` (**608** entries; **176** unambiguous alphanumeric patterns).
- **Raw Hits (Clean 68-XML Corpus)**: **3**, all verified benign plant-corpus false positives:
  - `PMC13775145` (`"Mixture"`): *Gaussian Mixture Model (GMM)* statistical analysis.
  - `PMC7747982` (`"Mixture"`): *dNTP Mixture (2.5 mM each)* PCR reagent.
  - `PMC7801245` (`"HeLa"`): Literature citation to a prior mammalian proteomics study on ubiquitinated substrates in HeLa cells (not used experimentally).
- **Bonus Homonym Detection**: `PMC5170866` triggered `"HeLa"` and was traced to **Xiuping Fu** (Jia-Jia Liu lab, IGDB neurobiology), immediately purged from the corpus.
- **Confirmed ICLAC v14 Misidentified Cell Lines**: **0**.

## 4. Statistical / Closed-Form Math Audit

- Reported clinical `OR/HR/RR` (95% CI) expressions detected: **0**
- Inline APA-style `t(df)` / `F(df1, df2)` expressions detected: **0**
- Math / `statcheck` inconsistencies: **0**

## 5. Live Retraction & Notice Check

- **Retractions**: **0** across 151 clean career works.
- **Integrity Corrections / Expressions of Concern**: **0**.

## 6. Conclusion

Across **151** strictly disambiguated plant-biology career works (1998–2026) and **68/68** legally harvested OA PMC JATS XML full texts (+ **6** audited ESM files), **Xiangdong Fu (`0000-0001-9285-7543`, IGDB CAS)** shows **0 retractions, 0 integrity notices, 0 ICLAC v14 hits, 0 `F == R` / corrupted / cross-gene duplicate oligo defects, and 0 math inconsistencies**. Overall `seq_xml` audit verdict: **CLEAN**.
