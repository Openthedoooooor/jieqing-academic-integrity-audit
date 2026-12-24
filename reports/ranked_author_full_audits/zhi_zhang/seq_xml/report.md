# Zhi Zhang (张智) — Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit

- **Target Author**: Zhi Zhang (张智), University of Science and Technology of China (USTC) — Neuroscience / Pain & Emotion Circuits
- **ORCID**: `0000-0002-4205-3181`
- **Access Hygiene**: 100% legal Open Access (PMC JATS XML + EuropePMC + Springer Nature ESM CDN); **0 PDFs stored**; **0 owner PII / credentials / infrastructure details**.

---

## 1. Executive Summary

| Modality | Scope / Denominator | Verified Findings | Clean Rate |
|---|---|---:|---:|
| **Disambiguated Corpus** | 215 OpenAlex + 534 PubMed/EuropePMC candidates (`463` homonyms purged, incl. `114` from polluted OpenAlex cluster `A5100410690`) | **118** verified USTC neuroscience papers (2005–2026); **65** legal OA PMCIDs | — |
| **PMC JATS XML + ESM Harvest** | 65/65 legal OA XMLs + 17 Springer Nature ESM files (10 papers) | **5** seq-bearing papers, **52** unique oligos | — |
| **Primer/siRNA/sgRNA BLAST** | `mm39_rna_chrM` + `hg38_rna_chrM` + `rat_rna_chrM` + live NCBI `refseq_rna` (`JSUK9WD0014`) & `nt` (`JSUMM3TG014`) | **1 `L1` paper (`2` oligos / `1` full pair)** | **4/5 (80.0%)** seq papers CLEAN |
| **ICLAC v14 Body Scan** | Official `iclac_v14.xlsx` (`Table 1`: **576** entries; `Table 2`: **64** entries) over 65 XML bodies | **0** verified Table-1 (`DEMOTE_TO_L2`); **2/2** raw hits FP-acquitted | **65/65 (100.0%)** CLEAN |
| **Closed-Form `OR/HR/RR` & `statcheck`** | 65 XML bodies (`265` t/F tests; case-sensitive `OR/HR/RR`) | **0** mismatches (`13` case-insensitive `"or"` FPs purged) | **65/65 (100.0%)** CLEAN |
| **Live FP-9 Notices** | 118 verified papers (PubMed `esummary` + Crossref `updated-by`) | **7** base papers with `ErratumIn` (**11** total records incl. 4 erratum-item PMIDs); **0 retractions, 0 EoCs** | — |

---

## 2. Priority `L1` Finding (Full-Pair Wrong-Target qPCR Primers)

### 🔴 Priority Investigation — `PMC9337222` (`PMID:35910255`, `DOI:10.3389/fncel.2022.898346`)
- **Title**: *Microglial Engulfment of Spines in the Ventral Zona Incerta Regulates Anxiety-Like Behaviors in a Mouse Model of Acute Pain.*
- **Journal / Year**: *Frontiers in Cellular Neuroscience* (2022)
- **Author Role**: Zhi Zhang — co-corresponding / last-group author (`#5/6`: Zahra Farzinpour, An Liu, Peng Cao, Yu Mao, **Zhi Zhang**, Yan Jin; First Affiliated Hospital of USTC).
- **Live Notice Status**: **UNRETRACTED, NO Erratum, NO Expression of Concern** (live PubMed `esummary` clean; Crossref `update-to: None`, `updated-by: None`).
- **Verbatim Methods Claim**: `IL6 (forward 5′-GCCAACATTTTATTTCCGGGA-3′, reverse 5′-CCACTGAGCATATTTCTCGGG-3′)`

| Claimed Gene | Primer | Sequence (`5'→3'`) | Actual Local `mm39_rna_chrM` Hit | Coords / Strand | Mismatches | Live NCBI `refseq_rna` (`JSUK9WD0014`) | Verdict |
|---|---|---|---|---|---:|---|---|
| **`IL6`** | Forward | `GCCAACATTTTATTTCCGGGA` | **`NM_007429.5` *M. musculus* `Agtr2`** | `695–715 (+)` | **`0` (21/21)** | **`NM_007429` *M. musculus* `Agtr2` (21/21)** | **`L1` Wrong-Target** |
| **`IL6`** | Reverse | `CCACTGAGCATATTTCTCGGG` | **`NM_007429.5` *M. musculus* `Agtr2`** | `788–768 (−)` | **`0` (21/21)** | **`NM_007429` *M. musculus* `Agtr2` (21/21)** | **`L1` Wrong-Target** |
| `TNFα` (control) | F / R | `CCTGTAGCCCACGTCGTAG` / `GGGAGTAGACAAGGTACAACCC` | `NM_013693.3` *M. musculus* `Tnf` | `438–585` (`148 bp`) | `0` | On-target | CLEAN |
| `IL-1β` (control) | F / R | `TTCAGGCAGGCAGTATCACTC` / `GAAGGTCCACGGGAAAGACAC` | `XM_006498795.5` *M. musculus* `Il1b` | `792–866` (`75 bp`) | `0` | On-target | CLEAN |

- **Forensic Significance**: Both declared `IL6` primers form a **textbook `94 bp` (`788 − 695 + 1`) exponential PCR amplicon** targeting mouse **`Agtr2` (angiotensin II receptor, type 2)** — completely unrelated to *Il6* (interleukin 6), with zero alignment to `Il6`. Both primers also match rat `Agtr2` `21/21`. While a typographical/primer-list swap cannot be ruled out without lab notebooks and raw qPCR melt/sequencing logs, this represents a **reproducible, unretracted reagent-sequence anomaly** warranting Priority Investigation / author clarification.

---

## 3. FP-7 Acquittals & Clean Sequence Denominator (`4/5 = 80.0%` CLEAN)

- **`PMC11452707`** (*Nat Commun* 2024, middle author; 2 oligos): `Crhr2-Cre` genotyping primers — `23/23` (`0 mm`) on NCBI `nt` `JN947268` (lacZ-tagged Cre knock-in allele) and `NM_001288620` (`Crhr2`). **CLEAN**.
- **`PMC6199378`** (2018; 24 oligos): 15 mammalian qPCR primers (`Drd1–5`, `Il4`, `Ifng`, `Th`) verified exact on-target against `mm39_rna_chrM`; 9 bacterial 16S rRNA primers (`Erec`, `Bact`, `MIB`, `Ent`, `Eubacteria`) **FP-7 acquitted** as non-mammalian gut-microbiota primers. **CLEAN**.
- **`PMC8219131`** (2021; 16 oligos): 7 `Cbln1` primers/probes verified `20/20` (`0 mm`) against `NM_019626.3`; 9 novel `lncRNA-PM` / short 16-nt 5′-RACE RT oligos **FP-7 acquitted**. **CLEAN**.
- **`PMC5960646`** (2018; 4 oligos): `CRFR1`/`APRT` primers showed only short 15–17 nt partial matches (zero full-length wrong-target mRNA matches); conservatively classified **CLEAN** under the 0% FP gate.

---

## 4. ICLAC v14 Body Scan (`0/65` Active Hits — `100.0%` CLEAN)

Scanned all **65/65** JATS XML body texts (excluding `<ref-list>`) directly against the official `iclac_v14.xlsx` workbook (**576** Table-1 entries, **64** Table-2 entries):
1. `PMC10548593` (*J Neuroinflammation* 2023) — `CCL3` (`ICLAC-00381` Table-1 chordoma line) → **FP ACQUITTED**: chemokine cytokine *"elevates the secretion of CCL3 and CCL4 from Spp1+ microglia"*.
2. `PMC10213654` (*Front Neurosci* 2023) — `Yamada` (`ICLAC-00445` Table-2) → **FP ACQUITTED**: author citation *"(Yamada et al., 2018)"*.

---

## 5. Live FP-9 PubMed Notices (`7` Base Papers with Errata, `0` Retractions, `0` EoCs)

| PMID | PMCID | Year | Journal | Notice Type & Target PMID |
|---|---|---:|---|---|
| `41855333` | — | 2026 | *Science* | `ErratumIn` → `42691187` (`10.1126/science.ael2773`) |
| `41417730` | — | 2026 | *Cell Reports* | `ErratumIn` → `41691625` (`10.1016/j.celrep.2026.117070`) |
| `37592008` | — | 2023 | *Nature Metabolism* | `ErratumIn` → `42839107` (`10.1038/s42255-026-01648-z`) |
| `36693372` | — | 2023 | *Immunity* | `ErratumIn` → `37163984` (`10.1016/j.immuni.2023.03.019`) |
| `36109623` | — | 2022 | *Nature Metabolism* | `ErratumIn` → `42698003` (`10.1038/s42255-026-01602-z`) |
| `31451801` | — | 2019 | *Nature Neuroscience* | `ErratumIn` → `31576056` (`10.1038/s41593-019-0522-0`) |
| `30809320` | `PMC6369477` | 2019 | *Pain Research & Management* | `ErratumIn` → `34136058` (`10.1155/2021/9760961`) |

---

## 6. Scope Limitations

- Non-OA paywalled articles (**53/118** verified papers without PMCID) were **not** downloaded or audited (100% legal OA boundary).
- Non-Springer Nature supplementary binary attachments hosted behind `pmc.ncbi.nlm.nih.gov/articles/instance/.../bin/` redirected to HTML challenge pages and were skipped cleanly; only JATS XML inline sequences and direct Springer Nature ESM CDN files (`17` files across `10` papers) were harvested.
