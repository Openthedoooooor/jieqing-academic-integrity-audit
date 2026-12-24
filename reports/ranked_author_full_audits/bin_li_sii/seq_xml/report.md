# Modality 2 Audit Report — Rank 94: Bin Li (`李斌`, SII / SJTU / Tongji / IPS-CAS / UPenn)

- **ORCID**: `0000-0002-7640-8884` | **OpenAlex**: `A5108140630`
- **Seeds**: `10.1038/s41467-023-44391-9` (*Nat Commun* 2024, `PMC10761945`); `10.15252/embr.202050308` (*EMBO Rep* 2020, `PMC7507386`)
- **Homonym Firewall**: Strictly excluded **Rank 89 `Bin Li` (Soochow University, ORCID `0000-0001-8516-9953`, orthopedics/biomaterials)** — `1` excluded by exact ORCID match and `3` by Soochow/orthopedics affiliation — plus `38` ambiguous/missing-author candidates (`42` purged out of `297` unique candidates).
- **Compute**: All downloads, XML/ESM parsing, ICLAC v14 scanning, and local `blastn-short -num_threads 4` runs were executed on **R1** against local human/mouse RefSeq transcript DBs.

## 1. Exact Clean Denominators

| Dimension | Count | Clean / Notes |
|---|---:|---|
| Unique candidates pre-firewall | 297 | EuropePMC ORCID (177) + SII/IPS (202) + Tongji (85) + UPenn (27) |
| Kept verified Rank 94 Bin Li papers | **255** | `SJTU_Tongji_IPS_China`: 244, `UPenn_US`: 11 (`corresponding_last`: 71, `first`: 8, `middle`: 176) |
| Purged homonyms / non-matching | **42** | Includes 1 exact Rank 89 ORCID + 3 Rank 89 Soochow affil |
| Papers with PMCIDs | 155 | |
| Full OA PMC JATS XMLs scanned | **123** | All `SJTU_Tongji_IPS_China` (manifest: 24 `corresponding_last`, 99 `middle`) |
| Legal OA ESM files scanned | **47** | 44/133 tabular ESM recovered via Springer/Nature CDN + 2 EPMC zips + 1 cached |
| Deduplicated oligos extracted | **653** | Across **45** oligo-bearing papers |
| Unique targeting sequences BLASTed | **564** | Human & Mouse RefSeq (`blastn-short`, `num_threads=4`) |
| **Oligo/BLAST Verified `L1` Papers** | **3 / 45 (6.7%)** | **42 / 45 (93.3%) CLEAN** (0 `F==R` copy-paste hits) |
| **ICLAC v14 Verified `L2` Papers** | **1 / 123 (0.8%)** | **122 / 123 (99.2%) CLEAN** (608 register entries loaded: 560 Table-1, 48 Table-2; 554 regexes) |
| `statcheck` mismatches | **0 / 1** | 1 raw KS-test alert cleared as FP (`PMC4695154`) |
| Clinical/ML closed-form math | **0 / 64** | 1 `fraction_pct` + 63 `effect_ci` checks, 100% CLEAN |

*(Note: OpenAlex API returned HTTP 429 during retrieval; EuropePMC ORCID + affiliation queries already yielded 255 verified papers, matching OpenAlex `works_count=251`. Seed `PMC7507386` archive `EMBR-21-e50308-s007.zip` was unavailable via automated legal OA fetch.)*

## 2. Verified Findings (All Unretracted, Zero Errata, Authentic SII Affiliation Confirmed)

| ID | Status | Tier | Paper | Authorship Role | Defect Summary (Raw Evidence Verified) |
|---|---|---|---|---|---|
| `BL-SII-SEQ-01` | **Seed re-verified** | `L1` | *EMBO Reports* 2020 — `10.15252/embr.202050308` (`PMID 32644293`, `PMC7507386`) | `corresponding_last` (33/33) | XML Methods `FOXP3-F` (`TGCAAAAGGCTTCAGAGACA`) & `FOXP3-R` (`CTCTGTTGGGGTGAAAGGAG`) amplify human **`EOMES`** (20/20 bp, 0 mm both strands); 0 hits on `FOXP3`. |
| `BL-SII-SEQ-02` | **Net-new** | `L1` | *Cell Death & Disease* 2021 — `10.1038/s41419-021-03672-1` (`PMID 33846300`, `PMC8042018`) | `co_corresponding` (12/13) | Hidden in **`41419_2021_3672_MOESM1_ESM.docx` Table 6**: `miR-423-5p` Reverse Primer (`TGTAAACATCCTCGACTGGAAG`) matches human **`MIR30A` (`miR-30a-5p`)** 22/22 bp, 0 mm (+ strand), unlike universal reverse primer `CAGTGCGTGTCGTGGAGTC` in sibling rows. |
| `BL-SII-SEQ-03` | **Net-new** | `L1` | *J Immunol Res* 2021 — `10.1155/2021/6613162` (`PMID 33628844`, `PMC7886505`) | `middle` (12/14) | Main-text **Table 1** has **2 distinct wrong-target pairs**: `Collagen I` F/R (`TCCTGGTGGCAAGGGTGATCGT` / `TGGAGCACCAGAAGGACCAGCA`) -> mouse **`Col3a1`** (22/22, 0 mm both, 148 bp); `Collagen III` F/R (`GCTCACCACACACTGCTTCT` / `GGATTCACAGCTTCACAGGA`) -> mouse **`Usp21`** (20/20, 0 mm both, 239 bp). |
| `BL-SII-ICLAC-01` | **Net-new** | `L2` | *J Exp Clin Cancer Res* 2018 — `10.1186/s13046-018-0679-5` (`PMID 29382357`, `PMC5791374`) | `middle` (8/12) | Undisclosed **ICLAC v14 Table-1** line **`OCM-1` (`OCM1`, contaminated by `M14`)** — 66 mentions, active culture/transfection, 0 disclosures (`M14`/`ICLAC`/`authenticat` = 0). Bin Li verified at `Aff3` (Shanghai Institute of Immunology, SJTU). |

### Seed #2 Clean Check
- `10.1038/s41467-023-44391-9` (`PMID 38167862`, `PMC10761945`, *Nature Communications* 2024, `corresponding_last`): XML + `41467_2023_44391_MOESM4_ESM.xlsx` scanned — **CLEAN** in Modality 2.

## 3. False-Positive Controls & Hygiene
- **BLAST cleared**: 23/26 raw alerts (valid aliases/prefixes: `A2AR`→`ADORA2A`, `h-FPR2`→`FPR2`, `Vimentin`→`VIM`, `miR-185-3p`→`MIR185`, `shTox`→`TOX`, `GDF15-sh`→`GDF15`, `shRNA1-3`→`KRT80`, `Region1/5/7`→`IL13`).
- **ICLAC v14 cleared**: 8/9 raw alerts (`TK-1` gene, `MA-1` author name, `CCL3`×3 chemokine, `SH-2` shRNA label, `McCoy` medium, `CCL-13` chemokine).
- **`statcheck` cleared**: 1/1 raw alert (`PMC4695154` Kolmogorov-Smirnov `Z`, not normal `Z`).
- **Calibrated Interpretation**: These findings represent reproducible quantitative/reagent anomalies establishing investigation priority tiers, not standalone proof of intentional misconduct without lab notebooks and author responses.
