# Modality 2 Audit Report — Rank 127: Wei Kong (孔炜, PKU HSC)

- **Institution**: Department of Physiology and Pathophysiology, School of Basic Medical Sciences, Peking University Health Science Center
- **ORCID**: `0000-0001-6720-6810` | **OpenAlex**: `A5032109161`
- **Seeds**: `10.1038/s41586-025-08792-8` (*Nature* 2025) & `10.1038/s44161-023-00364-1` (*Nature Cardiovascular Research* 2023)
- **Overall Modality 2 Verdict**: **CLEAN** — `0` confirmed L1 critical errors, `0` confirmed L2 major errors, `1` L3 info-only mention, `3` raw candidates rejected as false positives, `0` retractions.

## 1. Corpus & Extreme Homonym Firewall

Anchored strictly on ORCID `0000-0001-6720-6810`, EuropePMC (`57` ORCID hits), and PubMed EFetch XML requiring exact full name (`Wei Kong` / `Kong Wei`) + PKU/cardiovascular context while firewalling Jilin University (`孔维`) vaccine/HIV/enterovirus homonyms and other non-target names.

| Metric | Count |
|---|---|
| PubMed candidate union | 271 |
| Rejected homonyms / non-target names | 106 (`103` no_kong_wei_author, `2` ambiguous/non-target, `1` non-PKU affil) |
| **Verified clean PKU corpus** | **165** |
| Verified with PMCID | 66 |
| OA JATS XMLs downloaded & scanned | 50 (`0` parse errors; remaining `16`: 8 ReadTimeout, 8 HTTP 500) |
| Retractions in clean corpus | **0** |
| Errata / Author Corrections in corpus | **2** |

- **Era split** (`n=165`): `pre-2016`: 29, `2016-2020`: 60, `2021-2026`: 76
- **Role split**: `last_corresponding`: 28, `last`: 35, `corresponding`: 11, `first`: 1, `middle`: 90

### Live Crossref & PubMed Notice Status
- `10.1038/s41586-025-08792-8` (*Nature* 2025): **No updates / retractions / corrections**.
- `10.1038/s44161-023-00364-1` (*Nature Cardiovascular Research* 2023): **1 Author Correction** (`10.1038/s44161-025-00720-3`, 2025-09-01, PMID `40890368`, last_corresponding).
- `10.7554/elife.110882` (*eLife* 2026, PMID `41641812`, `PMC12875608`): **1 Correction** (middle author, non-seed).

## 2. Modality 2 Screening Results (Human + Mouse + Rat BLAST, ICLAC v14, Math/`statcheck`)

| Check | Result |
|---|---|
| OA JATS XMLs parsed cleanly | 50 / 50 (`0` parse errors) |
| Springer Nature CDN ESM HTTP 503 skips (no bypass) | 432 |
| EuropePMC supplementaryFiles ZIP extracted | 0 tabular files (`27` ReadTimeout, `22` ConnectionError, `1` HTTP 200 non-ZIP) |
| BLASTN-short databases | `human_transcripts` (ok), `mouse_transcripts` (ok), `rat_transcripts` (ok, 67,574 RefSeq seqs) |
| Assayable oligos extracted & blasted | 38 (`31` non-coding/genotyping/ChIP/CRISPR segregated) |
| Confirmed L1/L2 oligo gene mismatches | **0** (`1` raw candidate verified 19/19 100% mouse `Lpcat3` match) |
| ICLAC v14 entries screened (`ref-list` excluded) | 528 regex-safe variants (from 608 v14 entries) |
| Confirmed L1/L2 ICLAC cell-line uses | **0** (`2` FPs rejected, `1` Table-2 L3 info-only mention) |
| Authentic endothelial control (`EA.hy926`) | 1 paper (`PMC5936987`, authentic hybrid line) |
| `statcheck` / Clinical / ML math errors | **0** |

## 3. Manual Adjudication of All Raw Candidates (`0%` FP Verification)

| Category | PMCID / DOI | Token | Raw Tier | Final Verdict | Rationale |
|---|---|---|---|---|---|
| ICLAC v14 | `PMC7679402` (`10.1038/s41467-020-19691-z`) | `DAPT` | L2 candidate | **FP (Rejected)** | Notch/γ-secretase chemical inhibitor DAPT, not the HeLa-contaminated cell line. |
| ICLAC v14 | `PMC7674170` (`10.3389/fcell.2020.574706`) | `U-937` | L3 review | **L3 (Info-only)** | ICLAC Table 2 (`authentic_stock_known`); literature mention, not primary lab use. |
| ICLAC v14 | `PMC12439347` (`10.7150/thno.118958`) | `Grey` | L3 low-ctx | **FP (Rejected)** | Immunofluorescence channel color `CD68 (grey)`, not a cell line. |
| BLASTN-short | `PMC10008839` (`10.1038/s41392-023-01313-x`) | `GACGGGGACATGGGAGAGA` | raw mismatch | **FP (Rejected)** | 19/19 (100.0%, 0 mm, `+`) exact match to mouse `Lpcat3` (`ENSMUST00000133797`). |

## 4. Limitations & Hygiene
- OpenAlex API returned `0` works in this run; corpus discovery relied on ORCID-anchored EuropePMC + PubMed EFetch XML.
- External ESM `.xlsx`/`.docx` supplements behind Springer CDN HTTP 503 (`432` probes) and timed-out EuropePMC ZIPs were skipped transparently without anti-bot bypass. Findings therefore cover the `50` legally accessible full-text PMC JATS XMLs (plus live Crossref/PubMed notice status for the full `165`-paper clean corpus).
- Bulky temporary files (`xmls/`, `esm/`, `rat_db/`, `*.fa`, `*.tsv`) cleaned up on R1 after extracting compact deliverables.
