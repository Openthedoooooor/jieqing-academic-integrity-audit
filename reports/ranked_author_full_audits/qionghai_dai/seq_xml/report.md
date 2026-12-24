# Modality 2 Audit Report — Rank 122: Qionghai Dai (`戴琼海`)

- **Canonical Primary Institution**: Tsinghua University (Department of Automation, Beijing, China)
- **Secondary Affiliations Verified**: Institute for Brain and Cognitive Sciences / THBI (`58`), Beijing National Research Center for Information Science and Technology / BNRist (`53`), IDG/McGovern Institute for Brain Research (`26`), Shenzhen (`4`), Beijing Innovation Center for Future Chips (`1`).
- **ORCID**: `0000-0001-7043-3061` | **OpenAlex**: `A5080722708` (`908` works across CS/IEEE/Optics/Bioimaging)
- **Seeds (Crossref Live Verified)**:
  - `10.1038/s41467-024-45745-7` — HTTP 200, **0 retractions / 0 corrections / 0 EoC**
  - `10.1038/s41467-024-48575-9` — HTTP 200, **0 retractions / 0 corrections / 0 EoC**

## Executive Summary

**CLEAN (0 confirmed L1/L2 findings)** across all scanned full-text PMC JATS XMLs, ESM files, oligo BLAST checks, ICLAC v14 screening, and ML/clinical math checks.

| Check | Denominator | Confirmed L1/L2 Alerts | Clean Rate |
|---|---|---|---|
| Retractions / EoC (PubMed corpus) | `210` non-notice papers (`2008–2026`) | `0` retracted / `0` EoC (`3` existing Publisher Corrections/Errata) | **100.0%** |
| Oligo / sgRNA `blastn-short` (`human_transcripts` & `mouse_transcripts`) | `4` rows extracted (`3` mammalian BLASTed, `1` genomic knock-in segregated) | `0` wrong-gene / `0` F=R | **2/2 (100.0%)** |
| ICLAC v14 (`608` entries, `<ref-list>` excluded) | `89/92` (`96.7%`) full-text PMC JATS XMLs (`1` raw hit ruled out as `Expi293F`/HEK293 FP) | `0` Table-1 L2 | **89/89 (100.0%)** |
| ML / Imaging Metric Bounds & F1 Consistency | `70` metrics checked across `89` XMLs | `0` alerts | **89/89 (100.0%)** |
| `statcheck` (`t/F/r/chi2`) | `0` APA-format test tuples reported in `89` optics/imaging XMLs | `0` alerts | **N/A (0 tests)** |

## Corpus Disambiguation & Coverage

- **PubMed + EuropePMC union**: `267` PMIDs (`epmc_orcid_extra_missed = 0`).
- **Verified**: `212` (`2` notices excluded → **`210`** non-notice papers, `2008-2026`).
- **Era / Geography (all non-notice)**: `{"Tsinghua_secondary_or_collab": 7, "Non_Tsinghua_verified_collab": 75, "Tsinghua_China": 90, "Tsinghua_China_intl_collab": 38}`.
- **Author Role (all non-notice)**: `{"corresponding_last": 147, "middle": 62, "first": 1}`.
- **Rejected legacy/unlinked (`55`)**: In the `40`-item saved rejected sample, **`40/40` (`100%`) had empty `<Affiliation>` on non-first authors** (pre-2014 NLM omission on IEEE TPAMI / TIP / Opt Lett legacy papers), with `0` confirmed unrelated biomedical homonyms.
- **OA JATS XML fetched**: **`89/92` (`96.7%`)** (`epmc_xml: 34`, `ncbi_efetch: 55`, `unavailable: 3`).
- **ESM `.docx/.xlsx/.csv/.zip` harvested**: **`63` valid real files (magic-byte verified)** across **`25` papers**. Transparent skips (zero anti-bot bypass): `25` non-zip/HTML interstitial responses from `pmc_bin`, `35` Springer CDN HTTP `503` responses, and `1` connection reset.

## Detailed Verification of Candidate Hits

### 1. Oligo / sgRNA `blastn-short` Verification (0 Alerts)
1. **`PMC11099110`** (`10.1038/s41467-024-48575-9`, Seed 2) — `CGAGCAGCACTCCTAATGAT` (20 nt, labeled `SC35`): **100.0% identity (20/20, 0 mismatches, E=0.001)** to human **`SRSF2`** (`SC35` is the canonical alias of `SRSF2`). **Verdict: `MATCHED_OK`.**
2. **`PMC11099110`** (`10.1038/s41467-024-48575-9`, Seed 2) — `CTATCTAGCCTGGTGCACGC` (20 nt, labeled `LAMP1`): **100.0% identity (20/20, 0 mismatches, E=0.001)** to human **`LAMP1`**. **Verdict: `MATCHED_OK`.**
3. **`PMC11099110`** (`10.1038/s41467-024-48575-9`, Seed 2) — `TCGCTCCTCGGCCGCGCAAT` (20 nt, labeled `RAB11A` CRISPR-Cas9 knock-in sgRNA): **100.0% identity (20/20, 0 mismatches, E=0.001)** to human **`RAB11A`** (`ENST00000261890.7`, `ENSG00000103769.10`). **Verdict: `MATCHED_OK`.**
4. **`PMC8058278`** (`10.1039/d0lc01233e`) — `CCTCACTTGCCCTCGTGCCT` (20 nt, labeled `"targeting a CRISPR site 77nt after the stop codon of TOP1"`): genomic 3'-downstream knock-in sgRNA cloned into `pX330`. **Verdict: `SEGREGATED_GENOMIC_CLONING_OK`.**

### 2. ICLAC v14 Verification (0 Confirmed L2; 1 FP Ruled Out)
- **`PMC11900858`** (`10.1126/sciadv.adq6399`, *Sci Adv* 2025, `middle` author): matched `"HEK"` (`ICLAC-00063`). Exact text: `"human embryonic kidney (HEK) 293 suspension culture cells (Expi293F)"`. `Expi293F` is an authentic HEK293 derivative, **not** the HeLa-contaminated historical `HEK` cell line. **Verdict: `FALSE_POSITIVE_RULED_OUT`.**

### 3. Existing Notices / Errata Context (0 Retractions, 0 EoC)
- `2018` *Sci Rep* (`PMID 29904173`, `PMC6002378`, `10.1038/s41598-018-27467-1`, `corresponding_last`) — Publisher Correction `PMID 29973696`.
- `2022` *Nat Biotechnol* (`PMID 35347329`, `10.1038/s41587-022-01251-z`, `middle`) — Publisher Correction `PMID 35505109`.
- `2022` *Lancet Digit Health* (`PMID 35725824`, `10.1016/s2589-7500(22)00090-5`, `corresponding_last`) — Erratum `PMID 35786541`.

## Hygiene
- All downloads, XML parsing, ESM extraction, and NCBI `blastn -task blastn-short -num_threads 4` ran strictly on **R1**.
- Zero remote home-directory path leaks and zero raw email leaks verified programmatically.
- Bulky temporary `xmls/`, `esm/`, `*.fa`, `*.tsv` directories cleaned on R1.
