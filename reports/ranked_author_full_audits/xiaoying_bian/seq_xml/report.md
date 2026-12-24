# R50 Xiaoying Bian (卞小莹) — Full-Career Legal OA Primer/Oligo & PMC JATS XML Audit

- **Author**: Xiaoying Bian (卞小莹), State Key Laboratory of Microbial Technology, Shandong University
- **ORCID**: `0000-0002-1356-3211` | **OpenAlex**: `A5036716997`
- **Batch / Rank**: Batch 10 #5 — R50
- **Corpus Denominator**: **91** identity-pinned publications (EuropePMC ORCID + name/affiliation + PubMed E-utilities; OpenAlex API rate-limited with HTTP 429; 0 homonyms retained)
- **PMC JATS XML Denominator**: **38** full-body XMLs (100% downloaded) + **8** direct OA publisher supplementary `.xlsx` workbooks (`Nature Communications` × 6, `eLife` × 2)

## Key Verdicts (0% FP Microbial-Safe Protocol)

| Dimension | Denominator | Confirmed Findings | Notes |
|---|---:|---:|---|
| Oligo / Primer Forensics (`15–120 nt`, microbial-safe) | **771** (755 OA supp `.xlsx` + 16 XML) | **0 confirmed L1** (`0` `F == R`) | 1 cross-gene candidate manually excluded as benign nested-domain construct; QBLAST spot-check **5/5 on-target** |
| ICLAC v14 Table-1 Cell Lines | **38** XMLs (10 mention mammalian lines) | **2 papers / 3 L2 uses** | `SGC-7901` (`PMC10587159`), `SMMC-7721` & `LO2/L-02` (`PMC8860599`) |
| ICLAC v14 Table-2 Advisory (NOT L2) | **38** XMLs | 1 advisory note | `BT-20` (`PMC10574677`, authentic stocks exist) |
| Closed-Form Math / Statcheck | **38** XMLs | **0 checked / 0 errors** | No `t/F/chi2/r` or `OR/HR/RR` CI tables reported |

## Detailed Findings

### 1. Confirmed ICLAC v14 Table-1 Cell Line Issues (**L2**)
All three hits were cross-checked directly against the official `Version 14 Table 1` worksheet of `iclac_v14.xlsx` and verified in Methods/Results context:

1. **`PMC10587159`** (*Nature Communications*, 2023, `10.1038/s41467-023-42387-z`) — *"Biosynthesis and engineering of the nonribosomal peptides with a C-terminal putrescine"*
   - **`SGC-7901`** (**`ICLAC-00577`**, `CVCL_0520`, **Table 1**, no authentic stock exists; misidentified as **HeLa** `CVCL_0030`).
   - Authentication text states *"morphology and gene/protein expression"* — **no STR profiling**.
2. **`PMC8860599`** (*Nucleic Acids Research*, 2022, `10.1093/nar/gkab1076`) — *"Improved dsDNA recombineering enables versatile multiplex genome engineering of kilobase-scale sequences in diverse bacteria"*
   - **`SMMC-7721`** (**`ICLAC-00554`**, `CVCL_0534`, **Table 1**, no authentic stock exists; misidentified as **HeLa** `CVCL_0030`).
   - **`LO2` (alias of `L-02`)** (**`ICLAC-00575`**, `CVCL_6926`, **Table 1**, no authentic stock exists; misidentified as **HeLa** `CVCL_0030`), used as a normal human hepatic selectivity control (`IC50 > 400 μM`).
   - No STR/authentication/mycoplasma statement found.

**Non-L2 exclusions (0% FP)**:
- **`PMC10574677`** (*Molecules*, 2023, `10.3390/molecules28196937`): **`BT-20`** is in **ICLAC Version 14 Table 2** (authentic stocks exist; some stocks contaminated with HeLa) — recorded as advisory only, **not** L2.
- `ACN` (acetonitrile HPLC solvent) and `wish` (English verb) were strictly excluded.

### 2. Microbial-Safe Oligo Forensics (**0 Confirmed L1**)
- Extracted **755** oligos from 4 *Nature Communications* supplementary `.xlsx` primer tables (`PMC10587159`: 140; `PMC11557832`: 369; `PMC7804268`: 56; `PMC8302735`: 190) and **16** inline/table oligos from XMLs (`PMC3950717`: 11; `PMC3880125`: 4; `PMC9712229`: 1).
- **1 algorithmic cross-gene candidate excluded as benign**: in `PMC10587159` (`41467_2023_42387_MOESM5_ESM.xlsx`, sheet `primer`), `ET28b-gdnCsAT-A` (row 57) and `28b-gdnA1T1-primer-A` (row 59) share the identical 63 nt reverse primer because they are nested domain-truncation constructs (`Cs-A-T` vs `A1-T1`) of the same `gdn` NRPS gene cloned into `pET-28b(+)` with distinct forward primers (`ET28b-gdnCsAT-S` vs `28b-gdnA1T1-primer-S`).
- **Reverse-complement pair excluded as intentional**: `PMC3950717` `gryA1`/`gyrA2` (88 nt) are complementary dsDNA mutagenic oligos for *E. coli* `gyrA462` point mutagenesis.
- **Targeted NCBI QBLAST (`core_nt`) spot-check (5/5 passed)**: `gyrA1` & `gyrA2` match *E. coli* (`1e-29`, 95% with intentional mutations); `BACccdB-amp1` matches synthetic vector (`2e-09`, 98%); `PMC3880125 inline_1` matches *Lyngbya majuscula* lyngbyatoxin BGC (`5e-10`, 100%); `inline_2` (21 nt) matches bacterial genome at 100%.

### 3. Closed-Form Math / Statcheck
- **0** APA-formatted `t/F/chi2/r` or `OR/HR/RR` CI tables were found across the 38 XMLs (**0** math errors).
