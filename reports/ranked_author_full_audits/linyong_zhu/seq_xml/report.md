# Batch 7 #2 — R32 Linyong Zhu (朱麟勇) Sequence & PMC JATS XML Audit

- **ORCID**: `0000-0002-0398-7213` | **OpenAlex**: `A5006050211`
- **Affiliations**: East China University of Science and Technology (ECUST) / Shanghai Jiao Tong University (SJTU)
- **Domain Guardrail**: Fluorescent biosensors, optogenetics, synthetic biology, biomaterials, and hydrogels — plasmid/cloning/vector/bacterial primers explicitly excluded from mammalian RefSeq mismatch flagging.

## Executive Summary

| Metric | Value |
|---|---|
| Verified unique career works (OpenAlex + EuropePMC) | **170** (0 homonyms) |
| PMCIDs resolved / XMLs downloaded | **36** / **36** |
| **Full-body PMC JATS XMLs audited** | **33** (28 EPMC + 5 NCBI efetch; 3 stubs) |
| Total 15–60 nt oligo occurrences extracted from XML | **33** (27 unique; 4 synthetic/vector/bacterial excluded) |
| Endogenous mammalian oligos audited (NCBI QBLAST + Ensembl) | **24** (23 unique sequences) |
| **Confirmed BLAST wrong-gene L1** | **0** |
| **Confirmed structural L1 (`F == R` identical pair)** | **1** (`PMC5932483` `GAPDH`, co-author 9/10) |
| **ICLAC v14 Table-1 L2 findings** | **3** papers using `U-87 MG` (`ICLAC-00535` / `CVCL_0022`) |
| **Closed-form math / statcheck / clinical CI flags** | **0 / 0** tested |

## Confirmed L1 Finding (Structural — `F == R` Identical Pair)

- **`PMC5932483`** (*Stem Cells International*, 2018; DOI: `10.1155/2018/7061898`) — *"Low Magnitude of Compression Enhances Biosynthesis of Mesenchymal Stem Cells towards Nucleus Pulposus Cells via the TRPV4-Dependent Pathway"*
  - **Role / Fair Attribution**: Linyong Zhu is a **non-corresponding co-author (9th of 10)**; **`Qiang Zhou*`** is corresponding author.
  - **Finding**: Table 1 reports **identical** Forward and Reverse primer sequences for **`GAPDH`** (expected size `532 bp`):
    - Forward: `5′-GGAGTTGCTGTTGAAGTCGCA-3′`
    - Reverse: `5′-GGAGTTGCTGTTGAAGTCGCA-3′`
  - **Verification**: Ensembl REST maps `GGAGTTGCTGTTGAAGTCGCA` to mouse *Gapdh* (`ENSMUST00000484841`, minus strand, pos `915`), confirming the Reverse primer was pasted verbatim into the Forward row. The other 3 primer pairs in Table 1 (`Aggrecan`, `Type II Collagen alpha1`, `Sox-9`) are verified on-target.

## BLAST & Ensembl Verification (0 Wrong-Gene L1s)

All 23 unique endogenous mammalian oligo sequences were verified via batch NCBI QBLAST (`core_nt`, `RID=JT44YNUH014`) and exact Ensembl REST locus/transcript matching:
- **`PMC10560847`** (*Cell Metabolism*, 2023): `MT-ND1` F/R (`+1997`/`-2129`, 153 bp) and `HBB` F/R (`-3733`/`+3485`, 268 bp) — **ON-TARGET**.
- **`PMC10701361`** (*Materials Today Bio*, 2023; co-corr.): rat `Arg1` F/R (23/23, 22/22), rat `Mrc1` F/R (`ENSRNOT00000024736`, 166 bp), and cross-species `GAPDH` F/R (`ENST00000466525`) — **ON-TARGET**.
- **`PMC5555402`** (*Nature Methods*, 2017): human `NADK` shRNA #1/#2 (21/21) and `G6PD` shRNA #1/#2 (21/21) — **ON-TARGET**.
- **`PMC5932483`** (*Stem Cells Int.*, 2018): `Aggrecan`, `Col2a1`, `Sox-9` (194 bp exact match) — **ON-TARGET**; `GAPDH` — **`F == R` L1 above**.
- **`PMC7323873`** (*Developmental Cell*, 2020): mouse `Terc` genotyping `mTRWtF` (exact chr3) and `mTRR` (22/23 match, canonical Greider/JAX `mTR-COM` primer, ~204 bp WT product) — **ON-TARGET**.

## ICLAC v14 Table-1 Cell Line Audit (L2 Lineage Notes)

- **0 hits** for classic HeLa-contaminated Chinese lines (`SMMC-7721`, `BEL-7402`, `SGC-7901`, `BGC-823`, `MGC-803`, `L02`, `Chang liver`, `KB`, `WISH`, `HEp-2`, `MDA-MB-435`, `Eca-109`, `HO-8910`, `ECV304`).
- **3 papers** mention experimental use of **`U-87` / `U87` / `U87-SNAPf` (`ICLAC-00535` / `CVCL_0022`)**, listed in ICLAC Table 1 as a misidentified glioblastoma line of unknown origin (Allen et al., 2016; still a human glioblastoma model; classified conservatively as **L2** lineage note):
  1. `PMC10264356` (*Cell Discovery*, 2023; DOI `10.1038/s41421-023-00546-y`) — `U87-SNAPf-expressing cells` xenografts.
  2. `PMC7840992` (*Nature Communications*, 2021; DOI `10.1038/s41467-021-20913-1`; middle author 7/10) — `U-87 cells (Cell Bank of Chinese Academy of Science)`.
  3. `PMC4427571` (*Cell Metabolism*, 2015; DOI `10.1016/j.cmet.2015.04.009`; middle author 15/20, pre-2016) — `U87` cancer cell line.

## Closed-Form Math & Statcheck Audit

- **0** statcheck-formatted `t/F/chi2/r` equations and **0** clinical `OR/HR/RR/CI` tables detected in the 33 full-body JATS XMLs (chemistry / biosensor / optogenetics / biomaterials corpus).

## Limitations

- 29/30 unique OA supplementary URLs attempted from PMC binary endpoints returned HTML interstitial pages rather than binary PDF/DOCX files and were excluded; additional primer tables may exist inside publisher-hosted supplementary PDFs.
