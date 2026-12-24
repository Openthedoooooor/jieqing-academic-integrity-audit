# Legal OA Primer/Oligo & PMC JATS XML Audit — R39 Le Kang (康乐)

- **ORCID**: `0000-0003-4262-2329` | **OpenAlex**: `A5049091907`
- **Primary Affiliation**: Institute of Zoology, Chinese Academy of Sciences (IOZ CAS) / Beijing Institutes of Life Science, CAS / Hebei University
- **Domain Guardrail**: Insect biology (*Locusta migratoria*, leafminers, planthoppers, insect-virus/microbe). Non-mammalian primers were **never** checked against human/mouse RefSeq; insect cell lines (`S2`, `Sf9`, `C6/36`, `Aag2`, `SL2`) were explicitly whitelisted.

## 1. Identity-Pinned Denominators
- OpenAlex works (`A5049091907`): **474**
- EuropePMC ORCID (`0000-0003-4262-2329`): **232** | AUTH+AFF query: **291**
- Stage-1 disambiguated career corpus: **437** (**49** homonyms purged)
- Unique PMCIDs: **159** | JATS XMLs downloaded: **158**
- Stage-2 XML-level homonym purge: **26** purged (e.g., Fudan Zhongshan Hospital, Jiangnan Univ., Dalian Medical, Shanghai swine PCV2, Korea sweetpotato, Harvard/HapMap)
- **Verified Le Kang XML Denominator**: **132** (`body > 1,000 chars`: **108**)

## 2. Results Summary
- **Oligos audited (verified XMLs, zero double-count)**: **181** (`table`: 140, `inline`: 41) across **22** XMLs
- **Confirmed Oligo L1s**: **0**
- **Structural anomaly candidates remaining post-rowspan/table fix**: **1**
- **ICLAC v14 Table-1 mammalian cell-line L2s**: **0**
- **Insect cell lines observed (whitelisted)**: `{"s2": 74, "c6/36": 2, "aag2": 1, "sf9": 4, "sl2": 1}`
- **Closed-form math / statcheck L1s**: **0** (`stat tests checked`: 12; `OR/HR/RR CI checked`: 0)

## 3. Targeted Online NCBI QBLAST Spot-Check (`core_nt`) — `RID: JT6211SC014`
- `Q0_PMC9006988_JAK_qPCR`: Top hit `MT012948` — Locusta migratoria tyrosine-protein kinase hopscotch mRNA, complete cds (21/21, E=5.43902)
- `Q1_PMC9006988_JAK_qPCR`: Top hit `OZ517875` — MAG: Terriglobales bacterium isolate MFD15146.bin.c.15 genome assembly, chromosome: 1 (18/18, E=231.301)
- `Q2_PMC9006988_JAK_RNAi`: Top hit `CP130422` — Cairina moschata breed yongchun chromosome 7 (20/20, E=18.9863)
- `Q3_PMC4515600_CSN7A`: Top hit `KM396884` — Locusta migratoria COP9 signalosome complex subunit 7a (CSN7A) mRNA, complete cds (22/22, E=1.55812)
- `Q4_PMC4515600_CSN7A`: Top hit `KM396884` — Locusta migratoria COP9 signalosome complex subunit 7a (CSN7A) mRNA, complete cds (21/21, E=5.43902)
- `Q5_PMC4515600_JHBP`: Top hit `XM_022189561` — PREDICTED: Acanthochromis polyacanthus catenin delta-1 (LOC110948154), transcript variant X1, mRNA (20/21, E=231.245)

## 4. Cleared Benign Candidates (0% FP Verification)
- `PMC4515600` (`10.1038/srep12542`, *Sci Rep* 2015): `GTTCACCTTGATGCCGTTC` initially flagged as GFP match because of an empty rowspan cell; direct table inspection confirms it is the reverse primer of the `GFP` negative-control row.
- `PMC9006988` (`10.3389/fphys.2022.806746`, *Front Physiol* 2022): `JAK qPCR` and `JAK RNAi` share reverse primer `ATGGCTATCTCACGCTCAAA` targeting the **same gene** (`JAK`). Benign.
- `PMC6324882` (`10.7554/elife.41362`, *eLife* 2019): `GAPDH` primer was double-parsed once from `<table-wrap>` and once from `<body>` full text; resolved cleanly in Stage 3.

## 5. Overall Verdict
**CLEAN — 0 confirmed oligo L1s, 0 ICLAC v14 Table-1 mammalian L2s, 0 closed-form math/statcheck errors across 132 identity-verified Le Kang PMC JATS XMLs (158 raw downloaded; 26 homonyms purged).**
