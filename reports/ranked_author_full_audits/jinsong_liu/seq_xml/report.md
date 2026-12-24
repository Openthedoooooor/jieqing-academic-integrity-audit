# Rank 59 Jinsong Liu (刘劲松) — Modality 2 Audit (BLAST + ESM + PMC JATS XML ICLAC v14 & Math/statcheck)

- **Author**: Jinsong Liu (刘劲松)
- **ORCID**: `0000-0003-2317-0558` | **OpenAlex**: `A5100611766`
- **Affiliations**: Guangzhou Institutes of Biomedicine and Health (GIBH), Chinese Academy of Sciences / University of Science and Technology of China (USTC)
- **Homonym Guardrail**: Strictly anchored on GIBH CAS / USTC structural biology & medicinal chemistry (`ORCID 0000-0003-2317-0558`). MD Anderson pathologist `Jinsong Liu` and HUST gastroenterologist `Jinsong Liu` strictly purged (`2` ambiguous/non-GIBH EuropePMC records rejected; `0` homonym PMCIDs entered the audited set).
- **Audit Date**: `2026-12-24`

## Clean Denominators

| Metric | Value |
|---|---|
| Raw EuropePMC hits (`ORCID` + `GIBH` + `USTC` structural/med-chem) | **97** |
| Disambiguated works kept (incl. `1` PubMed GIBH backfill, 2008–2026) | **96** (`OpenAlex works_count=311`) |
| Verified PMCIDs | **35** (`0` purged homonym PMCIDs) |
| Full-body PMC JATS XMLs audited | **33 / 35 (94.3%)** (`2` unavailable: `PMC3034614`, `PMC12373922`) |
| OA supplementary files discovered in XML | **63** |
| OA supplementary files downloaded & parsed (`.xlsx/.docx/.csv/.txt/.zip`) | **58 / 63 (92.1%)** (`2` unretrieved legacy/table files: `PMC13272390 Table_1.docx`, `PMC3375297 pone.0038939.s002.doc`) |
| Oligos extracted & deduplicated (XML + supp) | **24** (**23 unique sequences** BLASTed locally vs RefSeq human & mouse DBs) |
| XMLs with raw 15+ nt ACGT runs spot-checked manually | **12** |
| **Confirmed BLAST L1 papers** | **0** |
| **Confirmed ICLAC v14 Table-1 (`no_authentic_stock`) L2 papers** | **1** (`PMC9249674` — `MGC-803` / `ICLAC-00588`) |
| **Conditional ICLAC caution (`authentic_stock_known`)** | **1** (`PMC9249674` — `MKN-7` / `ICLAC-00166`) |
| **Closed-form clinical/ML math & `statcheck` L1 papers** | **0** (`0/0` formal `t/F/r/chi2` tuples; `0/5` `k/n (%)` mismatches >2%) |

## Confirmed L2 Finding (ICLAC v14 Table 1)

### 1. [CONFIRMED L2] `PMC9249674` — *iScience* (2022)
- **DOI**: `10.1016/j.isci.2022.104591`
- **Title**: *A small-molecule Skp1 inhibitor elicits cell death by p53-dependent mechanism.*
- **Author Role**: **Last author (`9/9`)**, explicitly linked to **ORCID `0000-0003-2317-0558`** at GIBH, CAS.
- **Confirmed Misidentified Cell Line (`no_authentic_stock`, `L2`)**:
  - **`MGC-803`** (`ICLAC-00588`, `CVCL_5334`): Claimed human gastric carcinoma; actually a **HeLa / unknown somatic hybrid**.
  - **Context (Methods, 1 occurrence)**:
    > *"A549, H460, H1650, H1299, H358, C4-2B, Du145, LNCaP, 22RV1, Huh-7, **MGC-803**, **MKN-7**, and NCI-N87 cells were cultured in Roswell Park Memorial Institute (RPMI) 1640 medium supplemented with 10% FBS (Biowest), nonessential amino acids (Gibco), penicillin–streptomycin (HyClone), and GlutaMax (Gibco)."*
- **Conditional Caution (NOT counted as primary Table-1 `no_authentic_stock` L2)**:
  - **`MKN-7`** (`ICLAC-00166`, `CVCL_1417`, `authentic_stock_known`): ICLAC notes stocks obtained from Dr. Suzuki (`JCRB0082`) are misidentified, though authentic stocks exist. Because no repository stock ID or STR verification is reported in the text, this is logged strictly as a conditional caution.

## 0% False-Positive Exclusions (Manual Verification)

- **`PMC11259961` (*Redox Biology*, 2024, `10.1016/j.redox.2024.103253`)**: Initial flags on `β-actin` (`ACTB`/`Actg1`), `mSNX25` (mouse `Snx25`), and `SNX25` (`orward` parser-truncated prefix) verified clean; shRNA uses standard `pLKO.1` `CTCGAG` hairpin loop.
- **`PMC11387744` (*Communications Biology*, 2024, `10.1038/s42003-024-06820-3`)**: Initial flag on `BCOR` (`orward` parser-truncated prefix) verified clean; shRNA uses standard `pLKO.1` `CTCGAG` hairpin loop.
- **`PMC12420805` (*STTT*, 2025, `10.1038/s41392-025-02378-6`)**: Single 26 nt sequence is a valid human `ACTB` TaqMan probe (`CTGTGCTATCCCTGTACGCCTCTGGC-VIC`).
- **`PMC9347709` (*Small Methods*, 2022, `10.1002/smtd.202200387`)**: SARS-CoV-2 `S` gene RT-qPCR primers (viral target).
- **Cloning / mutagenesis primers** across structural biology papers (`PMC3375297`, `PMC4004552`, `PMC9057199`, `PMC9451113`, `PMC9519457`): Restriction-site overhangs (`BamHI`, `EcoRI`, `SalI`, `NheI`, `XhoI`, `NdeI`, `NotI`) excluded as non-defect expression cloning constructs.

## Notes
- Because Jinsong Liu's core research is structural biology and medicinal chemistry (crystallography, cryo-EM, SAXS/SANS, small-molecule inhibitors), very few papers include qPCR oligo tables or formal `t(df)/F(df1,df2)` APA statistical tuples.
- No email addresses or server-internal paths are included in this report.
