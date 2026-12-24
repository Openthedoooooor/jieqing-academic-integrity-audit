# Modality 2 Audit Report — Baohui Liu (刘宝辉)

- **Rank**: `144` (`overall_rank 146`)
- **Author**: Baohui Liu (`刘宝辉`), School of Life Sciences, Guangzhou University (formerly Northeast Institute of Geography and Agroecology, CAS)
- **ORCID**: `0000-0003-3491-8293` | **OpenAlex**: `A5055177100` (returned `0` works on API query during discovery; corpus built from EuropePMC + PubMed EFetch XML)
- **Seed DOIs**: `10.1038/s41467-021-25800-3` (`PMC8440769`, `PMID 34521854`), `10.1038/s41467-024-50623-3` (`PMC11263555`, `PMID 39039090`)
- **Overall Modality 2 Verdict**: **CLEAN / LOW-SEVERITY CLERICAL ERROR ONLY** (no retractions, no ICLAC hits, no statistical decision errors, no fabricated/garbage primer strings; **1 verified same-row F==R clerical copy-paste error** in a 2023 *Nature Communications* Supplementary Table ESM).

## 1. Homonym Firewall & Clean Denominators

To separate Guangzhou University / IGA-CAS soybean geneticist **Baohui Liu (`刘宝辉`)** from the Wuhan University Renmin Hospital neurosurgery/glioma homonym **Baohui Liu**, discovery anchored strictly on ORCID `0000-0003-3491-8293`, both PubMed name forms (`"Liu, Baohui"[Author]` and `"Liu, Bao-Hui"[Author]`), Guangzhou University / IGA-CAS / soybean / *Glycine max* affiliations and topics, and the flowering/photoperiod co-author network (`Fanjiang Kong`, `Sijia Lu`, `Jun Abe`, etc.).

| Metric | Count |
|---|---:|
| OpenAlex raw (`A5055177100`) | 0 |
| EuropePMC raw unique records | 260 |
| PubMed EFetch XML raw unique records (`240` `Liu, Baohui` + `13` `Liu, Bao-Hui`) | 253 |
| Merged unique candidate works | 276 |
| **Accepted clean soybean/plant corpus** | **143** |
| Accepted with DOI | 143 |
| Accepted with PMCID | 81 |
| **Rejected homonyms / unrelated total** | **133** |
| — Rejected: Wuhan Univ Renmin Hosp neurosurgery / glioma | **99** |
| — Rejected: Other medical / clinical homonyms | 11 |
| — Rejected: Unrelated non-soybean fields | 23 |

## 2. OA PMC JATS XML & ESM Table Harvest

| Metric | Count | Notes |
|---|---:|---|
| PMCID targets | 81 | From clean corpus |
| **PMC JATS XML harvested** | **75** | `ncbi_efetch_pmc`: 74, `cache`: 1 (AWS S3 `pmc-oa-opendata` returned HTTP 404 for tested keys; EuropePMC `fullTextXML` timed out) |
| Table/doc/zip ESM files discovered | 139 | Across 75 JATS XMLs |
| **ESM files downloaded** | **42** | `springer_esm`: 42 (`.xlsx`: 17, `.zip`: 25; `.zip` archives held `.seq` sequence files, not `.xlsx/.docx` tables) |
| Skipped (>25 MB) / Unavailable | 1 / 96 | Zero anti-bot bypass |

## 3. Soybean / Plant-Safe Oligo Forensics (`0%` FP Guardrail)

**Policy**: Zero soybean/plant primers were BLASTed against human/mouse RefSeq databases. All extracted sequences (`312/312` classified as `soybean_plant`, `0` `non_plant_unclear`) underwent strictly species-agnostic deterministic checks (same-row `F == R`, cross-row exact duplicate across unrelated genes, homopolymer/non-DNA garbage strings).

| Check | Count | Adjudication |
|---|---:|---|
| JATS XML tables scanned | 39 | 75 XMLs |
| ESM files scanned | 42 | 17 `.xlsx` + 25 `.zip` |
| Primer/oligo tables detected | 12 | Containing `312` oligo sequences |
| Homopolymer (`>=12`) / non-DNA garbage strings | **0** | Clean |
| Same-row `F == revcomp(R)` (INFO) | 1 | Benign QuikChange mutagenesis design (`PMC10560287` row 27, `GmGAox-like394R`) |
| Cross-row exact dup across flagged labels | 2 | **0 errors — both cleared as benign intentional marker reuse** |
| **Same-row `F == R` copy-paste error** | **1** | **1 verified low-severity clerical error** |

### Verified Finding (Low-Severity Clerical Error)
- **`PMC10560287` (`10.1038/s41467-023-41824-3`, *Nature Communications*, 2023)** — *"UV-B irradiation-activated E3 ligase GmILPA1 modulates gibberellin catabolism to increase plant height in soybean"*:
  - File: `41467_2023_41824_MOESM5_ESM.xlsx` (`Sheet1`, row 26)
  - Entry: `GmGAox-like407R` (Purpose: `K407R` site-directed mutagenesis)
  - Forward primer (`5-3`): `TCAGAATCACCACAGGAAGGAGGGATGGCGAAGTC` (35 nt)
  - Reverse primer (`5-3`): `TCAGAATCACCACAGGAAGGAGGGATGGCGAAGTC` (35 nt — identical copy-paste of Forward; expected reverse complement is `GACTTCGCCATCCCTCCTTCCTGTGGTGATTCTGA`)
  - Context control: Adjacent row 27 (`GmGAox-like394R`, Purpose: `K394R`) correctly provides a 39-nt forward primer and its exact reverse complement (`ACAACGCTATCGACCATTTAGGTACGAAGATTTGAGGGA` / `TCCCTCAAATCTTCGTACCTAAATGGTCGATAGCGTTGT`).
  - Live Crossref status: `0` updates / `0` retractions / `0` expressions of concern.
  - Fair attribution: Clearly a minor Supplementary Table clerical copy-paste error; does not imply data fabrication.

### Cleared False Positives (`0%` FP)
- **`PMC11263555` (`10.1038/s41467-024-50623-3`, Seed 2)** — `41467_2024_50623_MOESM4_ESM.xlsx` (`Sheet1`):
  - `M07-F/R` (rows 15–16, *Fine mapping*) and `PE1Lb-seq-F/R` (rows 93–94, *Sequencing*) share `TGGTCATGTGGATATGCTG` / `AACAAATGGAATATATGACTTAGT`. This is standard, intentional reuse of the fine-mapping primer pair flanking the *E1Lb* promoter (`PE1Lb`) for Sanger sequencing. **Cleared (benign).**

## 4. ICLAC v14 (Strict Mammalian Cell-Culture Context Gate)

- Register loaded: **`608` ICLAC v14 records** (`736` unique `>=3`-char terms)
- Raw token matches across 75 JATS XMLs: **`8`**
- Suppressed by strict plant / non-mammalian context gate: **`8`**
- **Confirmed mammalian cell-culture hits: `0`**

| PMCID | Matched Token | ICLAC Canonical Name | Suppression Reason |
|---|---|---|---|
| `PMC11263555` | `Grey` | `Grey` | `no_mammalian_ctx` |
| `PMC11551413` | `T-1` | `T-1` | `no_mammalian_ctx` |
| `PMC11592272` | `ACN` | `ACN` | `no_mammalian_ctx` |
| `PMC11672739` | `Grey` | `Grey` | `no_mammalian_ctx` |
| `PMC3698206` | `Yamada` | `Yamada` | `no_mammalian_ctx` |
| `PMC3698206` | `Yamada` | `Yamada` | `no_mammalian_ctx` |
| `PMC3698206` | `Yamada` | `Yamada` | `no_mammalian_ctx` |
| `PMC3698206` | `Yamada` | `Yamada` | `no_mammalian_ctx` |

## 5. Bio `statcheck`, Table Math & Live Notice Status

- JATS XMLs scanned: **`75`**
- Inline APA `t`/`F`/`χ²` test strings detected: `0` (`0` inconsistencies, `0` decision errors)
- `fraction_pct` checks (`k/n (x%)`, `x% (k/n)`, `k of n (x%)`): `2` checked, **`0` mismatches**
- `OR`/`HR`/`RR` 95% CI checks: `0` checked, **`0` errors**
- Live Crossref notice check on seeds (`10.1038/s41467-021-25800-3`, `10.1038/s41467-024-50623-3`) and candidate hit (`10.1038/s41467-023-41824-3`): **`0` retractions / `0` expressions of concern / `0` updates**.
