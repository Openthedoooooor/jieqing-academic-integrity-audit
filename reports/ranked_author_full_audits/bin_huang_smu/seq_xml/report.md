# Modality 2 Audit Report — Rank 145 (`overall_rank 147`): Bin Huang (`黄斌`, Third Affiliated Hospital of Southern Medical University)

- **ORCID**: `0000-0001-6295-6647`
- **OpenAlex ID**: `A5087113049` (author profile confirmed `works_count=76`; `/works` endpoint returned HTTP 429 on shared IP)
- **Institution Anchor**: Academy of Orthopedics / Department of Orthopedics, The Third Affiliated Hospital of Southern Medical University (SMU)
- **Seed DOIs**:
  - `10.1038/s41467-026-68399-z` (`PMC12909930`, *Nat Commun* 2026, `14/16`, shared w/ R113 Kai Li `16/16` & Xiaochun Bai) → **CLEAN**
  - `10.1038/s43587-022-00285-x` (*Nat Aging* 2022, `14/14` last/corr, shared w/ R113 Kai Li `11/14` & Xiaochun Bai) → **Double-Corrected** (`10.1038/s43587-023-00458-2`, `10.1038/s43587-026-01199-8`; no OA PMC XML)
- **Audit Scope**: Primer/siRNA/sgRNA `blastn-short` (`human_transcripts` & `mouse_transcripts`) + AWS S3 `pmc-oa-opendata` ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 (`608` entries, `<ref-list>` excluded) + `statcheck` / clinical-ML math + live Crossref notice check

## 1. Extreme Homonym Firewall & Corpus Denominators

Because **Bin Huang (`黄斌`)** is an ultra-common Chinese name, zero unfiltered name queries were used. Every candidate was anchored on ORCID `0000-0001-6295-6647`, EuropePMC, and PubMed EFetch XML requiring exact name (`Bin Huang`) plus **Third Affiliated Hospital of Southern Medical University / Academy of Orthopedics**.

| Metric | Count |
|---|---:|
| Total unique raw candidates screened | **47** |
| **Accepted strictly anchored SMU Orthopedics records** | **31** (26 active non-notice + 1 retracted primary + 4 correction notices) |
| **Purged homonyms rejected** | **16** (7 `OTHER_INST_HOMONYM`, 8 `NO_BIN_HUANG_AUTHOR_MATCH`, 1 `NO_AFF_NO_ORCID_NO_ANCHOR`) |
| Active non-notice papers with PMCID | **15** |
| Legal OA PMC JATS XMLs fetched & scanned | **15 / 15 (100%)** |
| OA ESM files fetched via AWS S3 `pmc-oa-opendata` | **10 files across 7 PMCIDs** (1 `.zip` skipped at 30 MB cap; `DataSheet1.doc` verified `0` primer strings) |
| Oligo-bearing papers audited (`blastn-short`) | **8** (`PMC4572734`, `PMC11374990` [shared], plus 6 CLEAN: `PMC4524707`, `PMC5171795`, `PMC6382712`, `PMC6544986`, `PMC7381095`, `PMC8901653`) |
| Structured oligo rows extracted / unique seqs BLASTed | **65 rows / 61 unique seqs** + **35 extra raw `[ACGT]{16,35}` XML seqs** |
| ICLAC v14 register loaded (Table 1 / Table 2) | **608** (560 / 48) |
| ICLAC v14 raw hits / verified hits | **2 raw / 0 verified (CLEAN)** |
| `statcheck` / `fraction_pct` / `effect_CI` / same-row `F==R` alerts | **0** |

*Note*: `PMC6003561` contained a single T7-tagged promoter/bisulfite reverse primer (properly segregated as non-cDNA). `PMC12909930` had `0` oligos in XML/ESM (`MOESM4_ESM.xlsx` = Source Data).

## 2. Net-New Verified `L1` Sequence Integrity Finding (`0%` FP)

### `BH-SMU-M2-001` — 🟠 Priority Investigation (Middle Co-Author `8/12`, UNRETRACTED)
- **Paper**: *Regulation of bone formation by baicalein via the mTORC1 pathway.* (*Drug Des Devel Ther* 2015; `PMC4572734`, PMID `26392752`, DOI `10.2147/dddt.s81578`)
- **Role & Live Status**: Bin Huang is a **middle co-author (`8/12`)**; live Crossref `updated-by: []` (**UNRETRACTED**).
- **Exact Artifact**: Main-text JATS XML **Table 1** (*"Primer sequences used in RT-PCR and quantitative PCR"*).
- **Verified Defects (caught via raw `[ACGT]{16,35}` recall sweep — unlabelled without `5'-` wrappers)**:
  1. **Row 2 — Claimed `ALP` (`XM_006538500.1` = *Mus musculus* `Alpl`) → ACTUAL TARGET: mouse `Sox9` (`ENSMUST00000000579`)**:
     - Forward: `5'-TCCCCGCAACAGATCTCCTA-3'` → mouse `Sox9` `1595–1614 (+)` (**`20/20 nt, 100%, 0 mm`**), zero hit to `Alpl`.
     - Reverse: `5'-AGGTGGAGTAGAGCCCTGAG-3'` → mouse `Sox9` `1751–1732 (−)` (**`20/20 nt, 100%, 0 mm`**), zero hit to `Alpl`.
     - Exact amplicon length on mouse `Sox9`: **`157 bp`** — **exact match to reported `157 bp`**.
  2. **Row 5 — Claimed `Col1α1` (`NM_000088.3` = *Homo sapiens* `COL1A1`) in a mouse `MC3T3-E1` / OVX-mouse study**:
     - Forward: `5'-AGTGGTTTGGATGGTGCCAA-3'` → human `COL1A1` `929–948 (+)` (**`20/20 nt, 100%, 0 mm`**; conserved in mouse `Col1a1` `923–942`).
     - Reverse: `5'-GCACCATCATTTCCACGAGC-3'` → human `COL1A1` `1098–1079 (−)` (**`20/20 nt, 100%, 0 mm`**; **NO hit to mouse `Col1a1`**).
     - Exact amplicon length on human `COL1A1`: **`170 bp`** — **exact match to reported `170 bp`**.
- **Additional Hygiene Note**: Row 1 (`GAPDH`) cites *Rattus norvegicus* `Gapdh` accession `NM_017008.4` in a mouse `MC3T3-E1` study (rat RefSeq not locally indexed for BLAST confirmation).
- **Calibrated Interpretation**: Clear gene-mislabeling (`ALP` → `Sox9`) and species-accession mismatch (`Col1α1` → human `COL1A1`) in Table 1. Because Bin Huang is a middle co-author (`8/12`) on this 2015 study, attribution should remain strictly proportionate.

## 3. Cross-Referenced Shared Findings (Already Audited Under R113 Kai Li — Not Double-Counted)

- **`KL-SMU-M2-001` (`PMC11374990`, *Bone Res* 2024, `10.1038/s41413-024-00357-1`, Bin Huang `13/16`, Kai Li `16/16` last+corr, UNRETRACTED)**: Re-confirmed `41413_2024_357_MOESM1_ESM.docx` Table S5 Row 8 (`m-Sox9`) is an exact copy-paste duplicate of Row 7 (`m-DCN`) (`TCTTGGGCTGGACCATTTGAA` / `CATCGGTAGGGGCACATAGA` → mouse `Dcn`).
- **`KL-SMU-GOV-001` (`PMC11374990`)**: Supplementary Table S4 publishes unredacted identifiable patient clinical records; **zero patient PII is copied or reproduced in these deliverables**.

## 4. Existing Publisher Notices (Excluded from New Unretracted Hits)

- **RETRACTED (`3/7`)**: `10.2147/dddt.s208458` (`PMC6689118`, *Drug Des Devel Ther* 2019; Retraction `10.2147/dddt.s414031`, PMID `37013138`, `2023-03-28`).
- **DOUBLE-CORRECTED (`14/14` last/corr)**: `10.1038/s43587-022-00285-x` (*Nat Aging* 2022; Corrections `10.1038/s43587-023-00458-2`, `10.1038/s43587-026-01199-8`).
- **CORRECTED (`15/15` last/corr)**: `10.1038/s41413-022-00204-1` (`PMC8901653`, *Bone Res* 2022; Correction `10.1038/s41413-023-00276-7`).
- **CORRECTED (`1/17` first)**: `10.1038/ncomms13885` (`PMC5171795`, *Nat Commun* 2016; Correction `10.1038/s41467-023-42299-y`).

## 5. ICLAC v14 Acquittals (2/2 Benign FPs)

- `PMC4524707` (`DAPT`, `no_authentic_stock`): Gamma-secretase inhibitor drug (`50 μM DAPT`), not the ICLAC cell line.
- `PMC9510634` (`Yamada`, `authentic_stock_known`): Author citation surname (`Yamada et al., 2005`), not a cell line.

## 6. Hygiene Verification

- Raw server home-directory paths in synced deliverables: `0`
- Raw email addresses in synced deliverables: `0`
- Raw patient PII in synced deliverables: `0`
