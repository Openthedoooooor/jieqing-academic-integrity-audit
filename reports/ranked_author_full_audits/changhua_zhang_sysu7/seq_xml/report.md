# Modality 2 Forensic Audit — Changhua Zhang (`张常华`, SYSU 7th Hosp)

- **Rank**: 149 (`overall_rank 151`)
- **ORCID**: `0000-0003-4358-4096` | **OpenAlex**: `A5032361140`
- **Institution**: The Seventh Affiliated Hospital of Sun Yat-sen University (Shenzhen; GI surgery / gastric & pancreatic cancer)
- **Overall Modality 2 Verdict**: **`L2`** (Systemic undisclosed ICLAC v14 Table-1 misidentified cell lines across 19 papers, including *Nature* 2024 seed `PMC11254748`)

## 1. Corpus & Homonym Firewall
- **Candidate PMIDs**: 206 (PubMed + EuropePMC + seed DOIs)
- **Accepted SYSU corpus**: **169** (`aff_sysu7`: 141, `aff_sysu`: 16, `orcid`: 10, `seed`: 2)
- **Purged homonyms**: **37** (unrelated Changhua Zhangs in entomology/combustion chemistry/etc.)
- **PMC OA XMLs**: 116 PMCIDs → **116/116** XMLs harvested (**115** scanned in full forensics pass)

## 2. Seed *Nature* Papers
### Seed 1: `10.1038/s41586-024-07620-9` (`PMC11254748`, *Nature* 2024)
- **Verdict**: **`L2`**
- **Confirmed ICLAC v14 Table-1 Misidentified Cell Line**: **`MGC-803`** (`MGC803`, `MGC803-P`, `MGC803-R`) — **30 body/table hits** (28 raw mentions; 20/20 sampled in active experimental context including cisplatin-resistance assays, MCT1 knockdown, and NSG mouse xenografts). **Undisclosed**; ICLAC v14 lists `MGC-803` as `no_authentic_stock` (`Hybrid, HeLa / unknown`).
- **False-Positive Exclusion**: `KAT5` (2 hits) refers to the *KAT5* gene encoding TIP60, NOT the thyroid cell line.
- **ESM Availability**: `static-content.springer.com` and EuropePMC ZIP returned HTTP 503/timeout from R1; no bypass attempted.

### Seed 2: `10.1038/s41586-025-09574-y` (`PMC12675285`, *Nature* 2025)
- **Verdict**: **`CLEAN_XML_ESM_PARTIAL`**
- **XML Scan (197 KB)**: 0 ICLAC hits, 0 inline `statcheck` errors, 0 XML-embedded oligo tables.
- **ESM Availability**: `MOESM4_ESM.xlsx` (antibodies, 13 KB) downloaded and scanned. External oligo tables `MOESM5_ESM.xlsx` (gRNAs), `MOESM6_ESM.xlsx` (RT–qPCR primers), and `MOESM7_ESM.xlsx` (ChIP–qPCR primers) returned HTTP 503/timeout on `static-content.springer.com` and EuropePMC ZIP; logged as pending external access (no bypass attempted).

## 3. Verified ICLAC v14 Table-1 Misidentified Cell Lines (`L2`)
- **Total verified experimental-use `L2` usages**: **37** across **19** papers (3 excluded: `PMC11254748` `KAT5` gene, `PMC7086267` `Tca8113` reference citation, `PMC9835394` `ECV-304` review summary of prior work).
- **Breakdown**: `SGC-7901`: 13, `MGC-803`: 12, `BGC-823`: 5, `MKN28`: 5, `SMMC-7721`: 1, `BEL-7404`: 1

| Year | PMCID | DOI | Cell Line | Variants | Body Hits | ICLAC Contaminant |
|---|---|---|---|---|---:|---|
| 2024 | `PMC11254748` **[SEED]** | `10.1038/s41586-024-07620-9` | **`MGC-803`** | MGC803, MGC803-P, MGC803-R | 30 | Hybrid, HeLa / unknown |
| 2025 | `PMC12215898` | `10.1038/s41598-025-01472-7` | **`MGC-803`** | MGC-803, MGC803 | 9 | Hybrid, HeLa / unknown |
| 2025 | `PMC12215898` | `10.1038/s41598-025-01472-7` | **`SGC-7901`** | SGC-7901, SGC7901 | 3 | HeLa |
| 2024 | `PMC10921793` | `10.1186/s12943-024-01966-4` | **`SGC-7901`** | SGC-7901, SGC7901 | 31 | HeLa |
| 2023 | `PMC10265871` | `10.1186/s12943-023-01790-2` | **`MGC-803`** | MGC803 | 7 | Hybrid, HeLa / unknown |
| 2023 | `PMC10314404` | `10.1186/s40824-023-00401-x` | **`SMMC-7721`** | SMMC7721 | 11 | HeLa |
| 2023 | `PMC10339815` | `10.3389/fimmu.2023.1117255` | **`MGC-803`** | MGC-803 | 4 | Hybrid, HeLa / unknown |
| 2023 | `PMC10356661` | `10.1007/s00432-022-04529-6` | **`SGC-7901`** | SGC-7901 | 3 | HeLa |
| 2022 | `PMC9117636` | `10.3389/fphar.2022.868830` | **`BGC-823`** | BGC823 | 4 | HeLa |
| 2022 | `PMC9117636` | `10.3389/fphar.2022.868830` | **`SGC-7901`** | SGC7901 | 10 | HeLa |
| 2022 | `PMC9568353` | `10.1155/2022/7104592` | **`BGC-823`** | BGC823 | 4 | HeLa |
| 2022 | `PMC9568353` | `10.1155/2022/7104592` | **`MKN28`** | MKN28 | 4 | MKN74 |
| 2022 | `PMC9568353` | `10.1155/2022/7104592` | **`SGC-7901`** | SGC7901 | 37 | HeLa |
| 2022 | `PMC9654580` | `10.3390/cancers14215381` | **`MKN28`** | MKN28 | 17 | MKN74 |
| 2022 | `PMC9654580` | `10.3390/cancers14215381` | **`SGC-7901`** | SGC7901 | 23 | HeLa |
| 2022 | `PMC9682532` | `10.7150/ijbs.73431` | **`MGC-803`** | MGC803 | 1 | Hybrid, HeLa / unknown |
| 2022 | `PMC9682532` | `10.7150/ijbs.73431` | **`MKN28`** | MKN28 | 1 | MKN74 |
| 2022 | `PMC9682532` | `10.7150/ijbs.73431` | **`SGC-7901`** | SGC7901 | 16 | HeLa |
| 2022 | `PMC9817965` | `10.3390/cancers15010027` | **`BEL-7404`** | BEL-7404 | 7 | HeLa |
| 2021 | `PMC7950221` | `10.18632/aging.202440` | **`MGC-803`** | MGC-803 | 8 | Hybrid, HeLa / unknown |
| 2021 | `PMC8247386` | `10.7150/jca.55719` | **`MGC-803`** | MGC803 | 2 | Hybrid, HeLa / unknown |
| 2021 | `PMC8247386` | `10.7150/jca.55719` | **`MKN28`** | MKN28 | 1 | MKN74 |
| 2021 | `PMC8247386` | `10.7150/jca.55719` | **`SGC-7901`** | SGC-7901, SGC7901 | 13 | HeLa |
| 2021 | `PMC8375208` | `10.1186/s13046-021-02052-z` | **`MGC-803`** | MGC-803 | 45 | Hybrid, HeLa / unknown |
| 2021 | `PMC8375208` | `10.1186/s13046-021-02052-z` | **`SGC-7901`** | SGC-7901 | 45 | HeLa |
| 2020 | `PMC7086267` | `10.7150/jca.40744` | **`BGC-823`** | BGC-823 | 11 | HeLa |
| 2020 | `PMC7086267` | `10.7150/jca.40744` | **`MGC-803`** | MGC-803 | 11 | Hybrid, HeLa / unknown |
| 2020 | `PMC7086267` | `10.7150/jca.40744` | **`SGC-7901`** | SGC-7901 | 11 | HeLa |
| 2020 | `PMC7408597` | `10.1016/j.tranon.2020.100841` | **`MGC-803`** | MGC-803, MGC803-shControl, MGC803-shFYN | 18 | Hybrid, HeLa / unknown |
| 2020 | `PMC7408597` | `10.1016/j.tranon.2020.100841` | **`SGC-7901`** | SGC-7901, SGC7901 | 20 | HeLa |
| 2019 | `PMC8955044` | `10.1158/1078-0432.ccr-18-3567` | **`BGC-823`** | BGC-823, BGC-823-shCXCR2 | 16 | HeLa |
| 2019 | `PMC8955044` | `10.1158/1078-0432.ccr-18-3567` | **`MGC-803`** | MGC-803 | 1 | Hybrid, HeLa / unknown |
| 2019 | `PMC8955044` | `10.1158/1078-0432.ccr-18-3567` | **`SGC-7901`** | SGC-7901 | 1 | HeLa |
| 2018 | `PMC5859474` | `10.7150/ijbs.23756` | **`BGC-823`** | BGC823 | 2 | HeLa |
| 2018 | `PMC5859474` | `10.7150/ijbs.23756` | **`MGC-803`** | MGC803 | 2 | Hybrid, HeLa / unknown |
| 2018 | `PMC5859474` | `10.7150/ijbs.23756` | **`MKN28`** | MKN28 | 1 | MKN74 |
| 2018 | `PMC5859474` | `10.7150/ijbs.23756` | **`SGC-7901`** | SGC7901 | 1 | HeLa |

## 4. Primer / siRNA / shRNA / sgRNA `blastn` Forensics
- **Extracted**: 39 oligos (33 unique sequences blasted against `human_transcripts` & `mouse_transcripts` via `blastn -task blastn-short -num_threads 4`).
- **Verified Errors**: **0** wrong-gene, **0** `F==R`, **0** NC-hijack, **0** cross-species.
- **0%-FP Triage**: All 9 raw `potential_wrong_gene` flags were parser-label artifacts (3 GeneCopoeia clone IDs in `PMC11157765` matching `OLFM4`/`MYH9`, and 6 inline-text regex captures of `"and"` in `PMC5239509`/`PMC9654580` matching `TUG1`, `GAPDH`, `IGF2BP2`, `HMGA1`).

## 5. Clinical/ML Table Math & Inline `statcheck`
- **Inline `statcheck` (`t`/`F`/`χ²`/`r`)**: 0 tests found; **0** errors.
- **Table `n (%)` cells**: 839 checked; **0** verified math errors (raw flags chiefly in `PMC10473466` Table 1 traced to multi-row `colspan` header parsing: e.g., `108/202 = 53.5%`, `549/1757 = 31.2%`).

## 6. Access & Completeness Limitations
- All 116/116 OA PMCID XMLs were successfully retrieved via NCBI EFetch/EuropePMC.
- External publisher ESM downloads (including `PMC12675285` `MOESM5/6/7_ESM.xlsx` and `PMC11254748` `MOESM3–8`) experienced intermittent `HTTP 503`/read timeouts from `static-content.springer.com` and EuropePMC `supplementaryFiles`; no anti-bot bypass was attempted. Once accessible, those 3 *Nature* 2025 oligo tables should be BLAST-verified.
