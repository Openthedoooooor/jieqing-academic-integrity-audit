# Modality 2 Audit Report — Yongjin J. Zhou (周雍进)

- **Rank / Institution**: Rank 53 — Dalian Institute of Chemical Physics, CAS (`DICP`)
- **Identifiers**: ORCID `0000-0002-2369-3079` | OpenAlex `A5010716351`
- **Audit Track**: Modality 2 (Microbial-Safe Primer/sgRNA/gRNA Analysis + PMC JATS XML ICLAC v14 & Math)
- **Overall Verdict**: **CLEAN** (`0` L1 verified, `0` L2 verified, `0` retractions, `0` integrity notices)

> **Domain Guardrail Applied (Yeast / Synthetic Biology)**: Yongjin J. Zhou works on *Saccharomyces cerevisiae*, *Ogataea polymorpha*, *Yarrowia lipolytica*, *Pichia pastoris* (*Komagataella phaffii*), and heterologous metabolic pathways. All `53/53` JATS XML papers are microbial/yeast synthetic biology (`41` pure microbial/yeast + `12` mixed-keyword check, all verified microbial/life-science journals). **Zero** yeast/microbial/plasmid/Gibson-overhang/homologous-recombination primers were evaluated against human/mouse RefSeq.

## 1. Corpus Disambiguation & OA JATS XML Harvest

| Metric | Value | Notes |
| --- | --- | --- |
| Disambiguated unique works | `134` | `2009–2026` (`87` `orcid_exact`, `45` `name_aff_exact`, `1` `inits_aff_dicp_chalmers`, `1` `paper_aff_zhou`) |
| Homonyms purged | `3` | Non-DICP/non-Chalmers author collisions removed |
| OpenAlex works API | HTTP `429` | Shared-IP daily budget exhausted (profile confirmed `158` works); expanded via EuropePMC + PubMed |
| Unique PMCIDs identified | `55` | Deduplicated across EuropePMC + PubMed + PMC |
| Valid JATS XML downloaded | `53/55` (`96.4%`) | `2011–2026` (`33` cached, `17` `ncbi_efetch`, `3` `europepmc`, `2` `download_failed`) |
| Retractions / EOCs | `0` | `0` retractions, `0` Expressions of Concern |
| Benign Author Corrections | `1` | `PMC13669329` (`10.1038/s41467-026-78589-4`, *Nat Commun* 2026) — chemical nomenclature/scope correction |

## 2. Microbial-Safe Primer / sgRNA / gRNA Verification

- **ESM Spreadsheet / Document Harvest**: `50` unique `.xlsx/.xls/.docx/.doc/.csv/.tsv` supplementary links found across the `53` XML files; `46` downloaded and parsed (`4` legacy `.doc/.xls` skipped). All `46` yielded `0` oligo tables (`51` `.xlsx` links are predominantly Springer Nature/Nature Communications numerical Source Data workbooks audited under Modality 1; `53` `.pdf` links typically hold Supplementary Information primer tables).
- **Main-Text JATS XML DNA Audit (`53` papers)**:
  - `2` papers with parsed table/inline oligos (`34` unique sequences); `3` papers total containing any DNA string ≥ 15 nt (`42` unique strings: `PMC3831814` [16], `PMC8040119` [18], `PMC9077519` [8]).
  - `PMC9077519` verified as canonical *S. pyogenes* sgRNA scaffold (`GTTTTAGAGCTAGAAATAGCAAGTTAAAATAAGGC`) plus an exact reverse-complement 20-nt spacer cloning pair (`CCTTGACCCTGCAACCTCAG` / `CTGAGGTTGCAGGGTCAAGG`).
  - **`F == R` identical amplification pairs**: **`0`**
  - **Corrupted / non-DNA garbage characters**: **`0`**
  - **Cross-gene duplicate sequences**: **`0`**
  - **Clean rate**: **`53/53 (100.0%)`**

## 3. ICLAC v14 Table 1 Cell Line Contamination Check

- Register scanned: **`608`** total entries (`560` Table 1 *no authentic stock*, **`603`** compiled regex patterns).
- XML papers scanned: **`53`**.
- Raw alphanumeric token hits: **`17`** (`2` also occurred within 100 chars of a generic cell-line/purchase keyword) → **`17/17 (100.0%)` manually acquitted benign false positives**:
  - `C16` (`ICLAC-00296`) × `13`: fatty acid / fatty alcohol carbon chain length (`C16:0` palmitic acid, `C16:1`, hexadecanol, `C16–C30`).
  - `ACN` (`ICLAC-00623`) × `2`: acetonitrile HPLC solvent (`PMC11267555`, `PMC9077519` — matched `"purchased from Merck"`).
  - `YAP` (`ICLAC-00287`) × `1`: yeast AP-1-like transcription factor (`YAP-like TF`, `PMC12091107`).
  - `CH1` (`ICLAC-00459`) × `1`: archaeal strain *Pyrococcus yayanosii* `CH1` in references (`PMC12400123`).
- **Confirmed ICLAC v14 L2 hits**: **`0/53 (0.0%)`**.

## 4. Statistical Reporting (`statcheck` & OR/HR/RR Math)

- XML papers scanned: **`53`**.
- APA-formatted `t`/`F`/`r` tests detected: **`0`** (`0` mismatches).
- Clinical `OR`/`HR`/`RR` 95% CI expressions detected: **`0`** (`0` outside CI bounds).
- Expected for yeast metabolic engineering / synthetic biology literature (which reports titers, yields, fold changes, and *t*-test bar-plot p-values rather than APA clinical regression strings).

## 5. Benign Notice Detail

- **`PMC13669329`** (`10.1038/s41467-026-78589-4`, *Nature Communications* 2026) — *Author Correction: A microbial platform for selective biosynthesis of monoterpene esters* (correcting `10.1038/s41467-026-71681-9`). Yongjin J. Zhou is a middle co-author (corresponding author: Xiaoqiang Ma, Shanghai Jiao Tong University, `[REDACTED_EMAIL]`). Changes are strictly chemical nomenclature/labeling (`monoterpenyl ester`, `geranoyl-CoA`, `perilloyl-CoA`) and scope phrasing (`61.2% of the predefined combinatorial ME space evaluated in this study`).
