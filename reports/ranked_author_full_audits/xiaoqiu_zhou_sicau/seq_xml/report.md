# Rank 133 — Modality 2 Audit Report: Xiao-Qiu Zhou (`周小秋`, Sichuan Agricultural University)

- **ORCID**: `0000-0001-5266-0041` | **OpenAlex**: `A5027278305`
- **Affiliation**: Animal Nutrition Institute, Sichuan Agricultural University
- **Seeds**: `10.1016/j.aninu.2025.03.018` (`PMC12391779`), `10.1186/s40104-025-01224-7` (`PMC12275285`)

## 1. Corpus Disambiguation & Clean Denominators

- **Accepted PubMed records (2007–2027)**: **254** (253 original articles + 1 published Corrigendum `10.1016/j.fsi.2024.110040` for `10.1016/j.fsi.2020.08.008` [`PMID: 32800984`])
- **Disambiguation breakdown**: `orcid_exact_match=7`, `name_plus_sicau_affil=244`, `initials_plus_sicau_and_coauthors=1`, `seed_verified=2`; **rejected homonyms = 0**
- **Retractions detected**: **0** (both seeds verified `clean_live` on Crossref)
- **OA PMC JATS XMLs fetched & audited**: **41** / 83 with PMCID (`epmc_fulltext`: 41; `failed`: 42 non-redistributable/unavailable via EuropePMC/S3 OA API)
- **ESM `.docx/.xlsx` harvester**: 1 paper with downloaded `.docx/.xlsx` (`epmc_zip_ok`: 2, `epmc_zip_miss`: 28, `no_table_esm_href`: 11)
- **Primer tables parsed**: **10** tables across **10** papers (**245** primer pairs audited)
- **Species-safety guardrail**: **Zero** human/mouse cross-species BLAST was run. All primer checks are 100% species-agnostic deterministic forensics plus direct NCBI EFetch `nuccore` verification against the paper's own cited grass-carp GenBank accessions.

## 2. Live Re-Verification of BOTH Modality 2 Seeds (`2 / 2` CONFIRMED L1)

1. **`10.1016/j.aninu.2025.03.018` (`PMC12391779`, *Animal Nutrition*, 2025)** — **`CONFIRMED_L1` (`SAME_STRAND_PAIR_F_EQ_R`)** — Crossref: `clean_live`
   - **Table 1, row 3 (`CAT`, GenBank `FJ560431.2`)**: Forward `GAAGTTCTACACCGATGAGG` (20 nt) == Reverse `GAAGTTCTACACCGATGAGG` (20 nt).
   - **Direct GenBank proof (`FJ560431.2`, *Ctenopharyngodon idella* catalase mRNA, 2,263 bp)**: oligo matches the **sense strand** (`f_exact_sense=True`, `r_exact_antisense_expected=False`, `r_exact_sense_same_strand=True`). Physically non-amplifying in any species.
2. **`10.1186/s40104-025-01224-7` (`PMC12275285`, *Journal of Animal Science and Biotechnology*, 2025)** — **`CONFIRMED_L1` (`SAME_STRAND_PAIR_F_EQ_R`)** — Crossref: `clean_live`
   - **Table 3, row 14 (`nectin`, GenBank `MN661350.1`)**: Forward `GCCAGTGACCAAGATGAC` (18 nt) == Reverse `GCCAGTGACCAAGATGAC` (18 nt).
   - **Direct GenBank proof (`MN661350.1`, *Ctenopharyngodon idella* nectin-1 mRNA, 546 bp)**: oligo matches the **sense strand** (`f_exact_sense=True`, `r_exact_antisense_expected=False`, `r_exact_sense_same_strand=True`). Physically non-amplifying in any species.

## 3. Net-New Findings & False-Positive Exclusions (`0%` FP Discipline)

- **Net-new L1/L2 primer findings**: **0** (and **0** cross-paper recurrence of either `F == R` oligo).
- **Excluded primer candidates (3 / 3 verified valid shared paralog primers)**:
  - `PMC12275285`, `PMC7823973`, `PMC9495950` share forward primer `GAGGGAATCTGGATGAGC` for `claudin-b` (`KF193860.1`) and `claudin-c` (`KF193859.1`). Live GenBank EFetch verified **exact sense matches on both paralogs** with distinct valid reverse primers (`ATGGCAATGATGGTGAGA` → 122 bp amplicon on `KF193860.1`; `CTGTTATGAAAGCGGCAC` → 241 bp amplicon on `KF193859.1`). **Excluded as NOT erroneous.**
- **ICLAC v14 (608 entries, 590 active normalized patterns, excluding `<ref-list>`, strict mammalian cell-culture context)**: **0** confirmed experimental hits (`4` raw hits reviewed and excluded: `PMC11088780` & `PMC4529687` literature citations of `HEK 293`/`HEK-293T`; `PMC12391779` literature citation of `L02`; `PMC12914810` gene acronym `MT-ND1`).
- **`statcheck` & Table Math**: **0** gross decision-changing errors across 41 XMLs.

## 4. Notable Prior Journal Notice (Contextual)

- `10.1016/j.fsi.2020.08.008` (`PMID: 32800984`, *Fish & Shellfish Immunology*, 2020) carries a published Corrigendum: `10.1016/j.fsi.2024.110040` (`PMID: 39613705`, 2025).
