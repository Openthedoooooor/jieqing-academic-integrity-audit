# Ping Gao (高平) — Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit

- **Target Author**: Ping Gao (高平), Guangdong Academy of Medical Sciences (GAMS) / Guangdong Provincial People's Hospital / South China University of Technology (SCUT); formerly University of Science and Technology of China (USTC) & Johns Hopkins University (JHU) — Cancer Metabolism
- **ORCID**: `0000-0002-6930-7989` (OpenAlex `A5047395375`)
- **Access Hygiene**: 100% legal Open Access (PMC JATS XML + EuropePMC + Springer Nature ESM CDN); **0 PDFs stored**; **0 owner PII / credentials / infrastructure details**.

---

## 1. Critical Homonym Disambiguation (0% FP Guardrail)

> **CRITICAL FINDING**: OpenAlex author cluster `A5047395375` (`0000-0002-6930-7989`) was **severely polluted with ~89+ papers from a DIFFERENT Ping Gao at South China Agricultural University (SCAU)** (College of Animal Science / Swine & Poultry Breeding Lab / Guangdong Province Key Lab of Animal Nutritional Regulation — skeletal muscle hypertrophy, phytol, succinate, oleic/stearic acid, *J Agric Food Chem*, *Brain Res Bull*, *EMBO Rep* `10.1038/s44319-023-00028-y`, and the retracted *Sci Rep* 2016 `10.1038/srep26802`), plus 5 Brigham & Women's / Dana-Farber MECT1-MAML2 papers (2002–2005).
>
> **ALL 293 homonyms (`192` pass 1 + `101` pass 2) were strictly purged.** Zero SCAU papers entered the 29 downloaded XMLs, and **zero retractions** belong to GAMS/SCUT/USTC/JHU Ping Gao.

---

## 2. Executive Summary

| Modality | Scope / Denominator | Verified Findings | Clean Rate |
|---|---|---:|---:|
| **Disambiguated Corpus** | 182 OpenAlex (`A5047395375` / ORCID) + 278 EuropePMC candidates (`293` homonyms purged) | **78** verified primary papers (2007–2026: `50` corr/last, `25` middle, `3` first); **48** legal OA PMCIDs | — |
| **PMC JATS XML + ESM Harvest** | 29/48 legal OA full-text XMLs (`19` non-OA-XML manuscripts skipped) + 18 Springer Nature ESM files (`8` papers) | **10** seq-bearing papers, **227** unique XML/ESM oligos (+ **16** seed PDF oligos re-verified) | — |
| **Primer/siRNA/sgRNA BLAST** | Fresh `blastn-short` vs `hg38_rna_chrM` + `mm39_rna_chrM` + `rat_rna_chrM` | **3 `L1` papers** (**10** broken pairs / **20** oligos; **3/3 seed DOIs re-verified**, **0 new `L1` papers** beyond seeds) | **7/10 (70.0%)** seq papers CLEAN |
| **ICLAC v14 Body Scan** | `iclac_v14_table1_clean.json` (**560** Table-1 entries) over 29 XML bodies | **0** verified `DEMOTE_TO_L2` / active hits (**5/5** raw hits FP-acquitted) | **29/29 (100.0%)** CLEAN |
| **Closed-Form `OR/HR/RR` Math** | 29 XML bodies (case-sensitive `OR/HR/RR` + 95% CI bounds/log-symmetry) | **0** mismatches | **29/29 (100.0%)** CLEAN |
| **Live FP-9 Notices** | 78 verified primary papers (Crossref `updated-by` + PubMed `esummary`) | **3** base papers with `ErratumIn`; **0 retractions, 0 EoCs** | — |

---

## 3. Re-Verified `L1` Seed Findings (`3/3` Confirmed, `10` Broken Pairs / `20` Oligos)

All 3 seed BLAST papers were independently re-verified via fresh `blastn-short` runs against local RefSeq RNA + `chrM` (`hg38_rna_chrM` & `mm39_rna_chrM`). **All 3 remain live-unretracted and uncorrected** (Crossref + PubMed `esummary` clean).

### 3.1 `PMC10864387` (`PMID:38351096`, `DOI:10.1038/s41467-024-45712-2`) — *Nature Communications* (2024)
- **Title**: *HKDC1 promotes tumor immune evasion in hepatocellular carcinoma by coupling cytoskeleton to STAT1 activation and PD-L1 expression.*
- **Source**: Published ESM PDF `41467_2024_45712_MOESM1_ESM.pdf` (Supp Table 2, pp. 20–21; **0 PDFs stored**).
- **Author Role**: Co-corresponding (`Xiuying Zhong, Ping Gao, Huafeng Zhang`).
- **Status**: **8/8 broken primer pairs (`16` oligos) re-verified as `0 mm / 0 mm` exact wrong-gene amplicons**:

| # | Claimed Species & Gene | Actual `blastn-short` Exact Target (`0/0 mm`) | Transcript & Amplicon | F / R Coords | Pattern |
|---|---|---|---|---|---|
| S01 | Human `CD40` | **Human `CD40LG`** (ligand, not receptor!) | `NM_000074.3` (**119 bp**) | `101–123 (+)` / `219–198 (−)` | Ligand/receptor swap |
| S02 | Human `MUC1` | **Human `MUC12`** | `NM_001164462.2` (**141 bp**) | `177–197 (+)` / `317–297 (−)` | Paralog swap |
| S03 | Mouse `Pdcd1lg2` | **Mouse `Cd274`** (PD-L1) | `XM_030251021.2` (**238 bp**) | `77–97 (+)` / `314–294 (−)` | Copy-paste from `Cd274` |
| S04 | Mouse `Cd276` | **Mouse `Lgals9`** (Gal9) | `NM_010708.2` (**105 bp**) | `158–179 (+)` / `262–241 (−)` | Row-shifted (#1 of 4) |
| S05 | Mouse `Vtcn1` | **Mouse `Cd276`** | `NM_133983.5` (**216 bp**) | `448–468 (+)` / `663–645 (−)` | Row-shifted (#2 of 4) |
| S06 | Mouse `Cd133` (`Prom1`) | **Mouse `Vtcn1`** | `NM_178594.4` (**186 bp**) | `166–186 (+)` / `351–331 (−)` | Row-shifted (#3 of 4) |
| S07 | Mouse `Gpc3` | **Mouse `Prom1`** (`Cd133`) | `XR_004942456.1` (**117 bp**) | `548–566 (+)` / `664–642 (−)` | Row-shifted (#4 of 4) |
| S08 | Mouse `Muc1` | **Mouse `Muc15`** | `NM_172979.3` (**133 bp**) | `513–533 (+)` / `645–624 (−)` | Paralog swap |

### 3.2 `PMC11445549` (`PMID:39152265`, `DOI:10.1038/s44318-024-00201-6`) — *The EMBO Journal* (2024)
- **Title**: *EPDR1 promotes PD-L1 expression and tumor immune evasion by inhibiting TRIM21-dependent ubiquitylation of IkappaB kinase-beta.*
- **Source**: PMC JATS XML Primer Table. **Role**: Co-corresponding (`Xiuying Zhong, Ping Gao`).
- **Finding (`S09`)**: Claimed Human `EPCAM` has **verbatim identical `F == R`** (`ATAACCTGCTCTGAGCGAGTG`, `HG38|NM_002354.3:592–612 (+)`, same strand — physically incapable of exponential PCR amplification).
- **FP-7 Acquittals**: All **20** other immune-checkpoint primers in this table (`B7-1`, `B7-H2`, `B7-H3`, `B7-H4`, `PDL2`, `VISTA`, `HVEM`, `OX40L`, `4-1BBL`, `PD-L1`) matched official HGNC aliases (`CD80`, `ICOSLG`, `CD276`, `VTCN1`, `PDCD1LG2`, `VSIR`, `TNFRSF14`, `TNFSF4`, `TNFSF9`, `CD274`); `2` ChIP control primers matched `CD274` locus. **Acquitted.**

### 3.3 `PMC13400630` (`PMID:42265306`, `DOI:10.1038/s44319-026-00829-x`) — *EMBO Reports* (2026)
- **Title**: *Lactate-mediated cholesterol uptake promotes liver cancer progression via the SCARB1-autophagy axis.*
- **Source**: PMC JATS XML Primer Table. **Role**: Co-corresponding (`Jin Li, Ping Gao, Tong Zhang`).
- **Finding (`S10`)**: Claimed Human **`MVK`** (`CCTTTCGGAAGGACATGATCC` / `TCTCCGTGTGTCACTCACCA`) amplifies **Human `PMVK`** (`HG38|NM_006556.4`, **`122 bp`**, `246–266 (+)` / `367–348 (−)`, **`0/0 mm`**) — a distinct downstream gene in the mevalonate pathway.
- **FP-7 Acquittal**: `SCARB1-promoter` ChIP primer pair matched `LOC105370050` (non-coding locus overlapping the `SCARB1` promoter). **Acquitted.**

---

## 4. Full-Career Scan Beyond Seeds (`0` New `L1` Papers)

- Across all **29** downloaded PMC JATS XMLs and **18** Springer Nature ESM tables (`8` papers), **227** unique oligos were extracted and BLASTed (`hg38_rna_chrM`, `mm39_rna_chrM`, `rat_rna_chrM`).
- **All 28 raw candidate alerts** were inspected individually: `2` re-confirmed `PMC13400630` `MVK→PMVK`, and **26/26** were FP-7 acquitted (`20` HGNC immune-checkpoint aliases, `4` ChIP genomic/promoter primers, `1` on-target `G6PD` inline primer in `PMC5686148`, `1` on-target `MIRLET7A1HG` pri-miRNA primer in `PMC3672885`).
- **Exact Clean Sequence Denominator**: **`7 / 10` (`70.0% CLEAN`)** seq-bearing OA papers.

---

## 5. ICLAC v14 Body Scan (`0/29` Active Hits — `100.0%` CLEAN)

All **5/5** raw matches from the 560-entry `iclac_v14_table1_clean.json` scan over 29 JATS XML bodies were **FP-acquitted**:
1. `PMC11924114` (2025) `KAT5` → lysine acetyltransferase gene `KAT5` (TIP60), not HT-29.
2. `PMC10024721` (2023) `ACN` → acetonitrile solvent (`60% ACN with 5% TFA`).
3. `PMC9243210` (2021) `KAT5` → histone acetyltransferase `KAT5` in abbreviations list.
4. `PMC9243210` (2021) `MDS` → myelodysplastic syndrome in abbreviations list.
5. `PMC4458872` (2015) `HEK` → standard `HEK 293T` cells, not ICLAC `HEK`.

---

## 6. Live FP-9 PubMed/Crossref Notices (`3` Errata, `0` Retractions, `0` EoCs)

| PMID | PMCID / DOI | Year | Journal | Notice |
|---|---|---:|---|---|
| `35217990` | `PMC9237198` / `10.1007/s13238-022-00906-6` | 2022 | *Protein & Cell* | `ErratumIn`: *Protein Cell* 2026;17(1):89 (`10.1093/procel/pwaf036`) |
| `28474697` | `PMC5424160` / `10.1038/ncomms15278` | 2017 | *Nature Communications* | `ErratumIn`: *Nat Commun* 2018;9:16195 (`10.1038/ncomms16195`) |
| `20832749` | `PMC3078749` / `10.1016/j.ccr.2010.08.009` | 2010 | *Cancer Cell* | `ErratumIn`: *Cancer Cell* 2010;18(4):397 |

---

## 7. Scope Limitations

- Non-OA paywalled papers (`30/78` without PMCID) and `19/48` PMCIDs lacking legal OA full-text XML (older NIHMS/author manuscripts) were not audited.
- Only legal OA JATS XMLs and direct Springer Nature ESM `.xlsx/.docx/.csv/.tsv/.txt` tables were harvested; **0 PDFs were stored**.
