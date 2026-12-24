# Modality 2 Audit Report — Rank 99: Cliff Y. Yang

- **Affiliation**: Sun Yat-sen University Zhongshan School of Medicine (formerly UC San Diego, Ananda Goldrath lab)
- **Research Field**: T-cell / ILC / mucosal / tumor immunology
- **ORCID**: `0000-0002-2162-2912`
- **OpenAlex ID**: `A5035657151`
- **Seed DOIs**: `10.1038/s41467-021-24352-w`; `10.1038/s41467-026-69959-z`
- **Overall Status**: **CLEAN** (`0` L1, `0` L2, `0` L3 anomalies; `0` retractions/errata/corrigenda)

## 1. Strict Disambiguation & Corpus Denominators

Anchored strictly on ORCID `0000-0002-2162-2912`, PubMed `efetch` XML (`ForeName` = `Cliff Y` / `Cliff`), and EuropePMC (aligned with Modality 1 `career_ledger.csv`), **12 verified publications** were included and **3 homonyms** were explicitly excluded:
- Excluded `PMID:40555465` (`PMC12418551`, *Gut* 2025, `10.1136/gutjnl-2025-335577`) — no Cliff Y. Yang author match in XML.
- Excluded `PMID:33719193` (2021, dermatology homonym `Cliff Yang`).
- Excluded `PMID:40422969` (2025, chemistry homonym `Cliff Yang`).

### Era / Geography & Authorship Role Split (`n = 12`)
| Dimension | Category | Count |
|---|---|---:|
| **Era / Geography** | `SYSU_China` | 5 |
| | `UCSD_US` | 5 |
| | `US_China_collab` | 2 |
| **Authorship Role** | `corresponding_last` | 4 |
| | `co_corresponding` | 1 |
| | `first` | 1 |
| | `middle` | 6 |

### Audit Coverage Denominators
- **Verified PubMed papers**: `12`
- **Papers with PMCID**: `10` (`9` full-text OA JATS XMLs audited; `1` metadata-only stub `PMC3507145`; `2` non-PMC OA unavailable: `PMID:37738362`, `PMID:36905521`)
- **Legal OA ESM files inspected**: `3` Source Data `.xlsx`/`.zip` bundles (`PMC13039115` `MOESM4`, `PMC10762000` `MOESM4`/`Source data.xlsx`, `PMC8253787` `MOESM3`); `0` `.docx` oligo tables present in XML references.
- **Oligonucleotides extracted & local BLASTed (`blastn-short`, 4 threads vs human/mouse RefSeq)**: `17` total (`9` targeting RT-qPCR/sgRNA oligos; `8` non-targeting/genomic: `2` mouse genotyping, `6` ChIP genomic).
- **ICLAC v14 register scanned**: `608` entries (`1` raw token hit `C16` in `PMC10762000` cleared as false positive — lipid chemistry term `"saturated C16 lipid palmitate"`).
- **Clinical/ML Math & `statcheck`**: `0` `t`/`F` inline tests parsed, `0` fraction-percentage pairs parsed, `0` OR/HR/RR CI expressions parsed (`0` discrepancies).
- **Live Crossref notice check**: `0` retractions, errata, corrigenda, or expressions of concern across all `12` verified papers.

## 2. Oligonucleotide / BLAST Verification Detail

- **`PMC10762000` (`10.1038/s41467-023-43650-z`, 2024, *Nat Commun*, `SYSU_China`, `co_corresponding`) — 9/9 CLEAN**:
  - sgRNAs: `Ppt1` (`GCTGGTGATCTGGCATGGGA` → mouse `Ppt1` 0mm), `Tlr9` (`GCTGAAGCCTCATGGCCTGG` → mouse `Tlr9` 0mm), `Zdhhc3` (`GCCATGTGGTTTATCCGAGA` → mouse `Zdhhc3` 0mm).
  - RT-qPCR primers: `Ppt1` F/R (`TTGTGGACCCTGTCGACTCT` / `GATGGTCCCCTTCCTTAGCC` → mouse `Ppt1` 0mm), `Ifna` F/R (`AACCTCCTCTGACCCAGGAA` / `GGCTCTCCAGACTTCTGCTC` → mouse `Ifna4`/`Ifna1` 0mm), `β-actin` F/R (`GTGACGTTGACATCCGTAAAGA` / `GCCGGACTCATCGTACTCC` → mouse `Actb` 0mm).
- **`PMC13039115` (`10.1038/s41467-026-69959-z`, 2026, *Nat Commun*, `SYSU_China`, `corresponding_last`) — 2/2 CLEAN (non-targeting genotyping)**:
  - `Ehf-fl-Fwd` / `Ehf-fl-Rvs` (`TTGTCTCCTTGTCCGCATCC` / `CTGAATACCCACGGTGTGCT`).
- **`PMC3943952` (`10.4049/jimmunol.1302904`, 2014, *J Immunol*, `UCSD_US`, `middle`) — 4/4 CLEAN (ChIP genomic)**:
  - `Zbtb16` E-box site 1 & 2 ChIP primers (non-exonic genomic regions).
- **`PMC3872000` (`10.1038/ni.2158`, 2011, *Nat Immunol*, `UCSD_US`, `first`) — 2/2 CLEAN (ChIP genomic)**:
  - `Id2` STAT-binding site ChIP primers (`TGTGCAAACCCCACTAATGA` / `CGCTTTTGGGAAGTCACATT`).

## 3. Conclusion

Across all `9/9` auditable full-text OA PMC JATS XMLs, all `3` available ESM Source Data `.xlsx`/`.zip` files, `17/17` extracted oligonucleotides (including `9/9` targeting RT-qPCR/sgRNA reagents), and `608` ICLAC v14 register entries, **Cliff Y. Yang (`0000-0002-2162-2912`) shows `0` L1/L2/L3 findings (`CLEAN`)** in Modality 2.
