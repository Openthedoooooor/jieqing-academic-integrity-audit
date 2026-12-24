# Modality 2 Audit Report — Rank 98: Cheng-Chao Ruan (`阮承超`)

- **ORCID**: `0000-0001-5229-9428` | **OpenAlex**: `A5005379148` (note: OpenAlex returned HTTP 429 during discovery; corpus anchored strictly on ORCID + PubMed + EuropePMC + seed DOIs)
- **Affiliations**: Department of Physiology and Pathophysiology, School of Basic Medical Sciences, Fudan University; formerly Shanghai Institute of Hypertension, Ruijin Hospital, Shanghai Jiao Tong University School of Medicine
- **Modality**: Primer/siRNA/shRNA/sgRNA BLAST (`blastn-short`, `-num_threads 4` on R1) + Legal OA ESM (`.docx/.xlsx/.zip`) + PMC JATS XML ICLAC v14 + Closed-Form Clinical/ML Math & `statcheck`
- **Overall Result**: **`0` L1 violations**; **`1` independent L2 primer-citation defect** (`PMC9795367`, `last_author` `10/10`, unretracted, no erratum); **`32/33` (`97.0%`) OA JATS XMLs CLEAN**.

## 1. Corpus Disambiguation & Shared-Lab Split (vs. R66 Yan Lü)

| Metric | Count |
|---|---:|
| Verified career works (2010–2026) | `65` |
| Excluded non-target `C Ruan` records (`target_author_not_found`) | `57` |
| Excluded ambiguous records (`insufficient_disambiguation`) | `0` |
| Verified works with PMCID | `35` |
| **PMC JATS XMLs fetched & audited** | **`33 / 35`** (2 HTTP 500: `PMC11105183`, `PMC10393074`) |
| **Institution era (33 XML-audited)** | `Fudan_Univ`: `20`, `Ruijin_SJTU`: `10`, `Both_Fudan_Ruijin`: `3` |
| **Institution era (65 verified)** | `Ruijin_SJTU`: `31`, `Fudan_Univ`: `28`, `Both_Fudan_Ruijin`: `5`, `Other`: `1` |
| **Authorship role (33 XML-audited)** | `middle`: `20`, `co_corresponding`: `9`, `last_author`: `4` |
| **Shared with R66 Yan Lü (`shared_with_R66_Yan_Lu=true`)** | `3` total (`2` XML-audited: `PMC11981629`, `PMC11462375`; `1` non-OA seed `10.1038/s41590-026-02454-1`) |
| **Independent (`shared_with_R66_Yan_Lu=false`)** | `62` total (`31` XML-audited) |
| **OA ESM files downloaded** | `5` files across `4` papers (`.xlsx`: `3`, `.docx`: `1`, `.zip`: `1`; `16` papers had `24` ESM refs, `12` timed out on bulk EuropePMC ZIP) |

### Seeds & Prior PubMed Notices
- Seed `10.1038/s41467-024-46357-x` (`PMID: 38443404`, `PMC10914760`, 2024, `co_corresponding 18/18`, `shared_with_R66=false`): XML + 2 `.xlsx` Source Data files audited -> **CLEAN** on Modality 2. Existing PubMed notice: `ErratumIn` `PMID: 38961169` (*Nat Commun* 2024; `10.1038/s41467-024-49969-5`).
- Seed `10.1038/s41590-026-02454-1` (`PMID: 41760906`, 2026, `last_author 11/11`, `shared_with_R66=true`): Non-OA (no PMCID).
- Other PubMed `ErratumIn` notices in verified corpus: `PMID: 35904197` (`PMC9375493`, 2022, `middle 10/19`, `ErratumIn PMID: 36789862`) and `PMID: 30017353` (no PMCID, 2018, `first 1/7`, `ErratumIn PMID: 33027676`).

## 2. Modality-by-Modality Clean Denominators

| Sub-Check | Denominator / Volume | Stage-1 Raw Alerts | Ruled Out (FP) | Confirmed Hits |
|---|---|---:|---:|---:|
| **Oligo / Primer BLAST** (`human_transcripts` + `mouse_transcripts`, local `blastn-short`) | `113` harvested / `105` unique oligos across `6` papers (`xml_inline`: 93, `xml_table`: 20); `0` same-row `F==R` dups | `23` mismatch + `1` unhit | `21` (alias/species/regex FPs: `Srebp-1c`->`SREBF1`, `MCP-1`->`CCL2`, `IL-1β`->`IL1B`, `IL-4`, `Foxp3`, `GAPDH`, `U6`, `miR-145-5p`, `Lyve1` genotyping) | **`0` L1**, **`1` L2** (`PMC9795367` `AIFM1` pair) -> **`5/6` oligo papers CLEAN** |
| **ICLAC v14 Cell-Line Scan** (`608` rows, `531` active hyphen-normalized patterns) | `33` XMLs (`23` mentioning cells) | `3` | `3` (bibliography author surnames: `Parks` x1, `Yamada` x2) | **`0` L2** -> **`33/33` CLEAN** |
| **Closed-Form Math & `statcheck`** (`scipy.stats`, pct-fractions, OR/HR/RR CI) | `33` XMLs (`0` APA `t`/`F`, `0` pct-fractions, `13` `OR/HR/RR 95% CI`) | `0` | `0` | **`0` L2** -> **`33/33` CLEAN** |

*Note on rat RefSeq coverage*: No local rat RefSeq DB is installed on R1. A targeted live NCBI `refseq_rna` BLAST (`txid10116`) plus direct RefSeq sequence check was run specifically for `PMC9795367`'s `AIFM1` and `GAPDH` primers.

## 3. Detailed Finding (`L2`, Independent, Unretracted)

### `PMC9795367` (`10.1016/j.bj.2021.11.012`, `PMID: 34863964`) — Wrong-Species / Intronic Genomic Primer Pair Cited for RT-qPCR
- **Title**: *AIFM1, negatively regulated by miR-145-5p, aggravates hypoxia-induced cardiomyocyte injury.* (*Biomedical Journal*, 2022)
- **Role & Attribution**: **`last_author` (`10/10`)** | **Shared with R66 Yan Lü**: `false` (**independent**) | **Live Status**: **UNRETRACTED, no erratum** (Crossref `update-to: None`, `updated-by: None`, `relation: {}`).
- **Location**: Main-text Table 1 (`tbl1`).
- **Sequences**:
  - `AIFM1` Forward: `5'-TCTGGACACTGGCAAACATC-3'`
  - `AIFM1` Reverse: `5'-GCTTTCCCCAGAAAGACACA-3'`
- **Forensic Verification**:
  1. The same Table 1 lists `GAPDH` primers (`GCAAGTTCAACGGCACAG` / `GCCAGTAGACTCCACGACAT`), which are **exact 100% matches to rat `Gapdh` mRNA (`NM_017008.4`)** (matching the study's rat `H9c2` cardiomyoblast model).
  2. Both listed `AIFM1` primers have **`>=6` mismatches** against **rat `Aifm1` mRNA (`NM_031356.2`)** and **`>=6–7` mismatches** against **human `AIFM1` mRNA (`NM_004208.4`)**, with no exact hits to rat `Aifm2`/`Aifm3` or mouse `Aifm1` RefSeq mRNAs.
  3. Live NCBI `refseq_rna` BLAST (`txid10116`, *Rattus norvegicus*) for `AIFM1` Forward returned zero full-length `Aifm1` hits (top hit `18/19`, `mm=1`, to uncharacterized ncRNA `XR_015620695`). Local `human_transcripts` returned only `18/19` (`mm=1`, minus strand) to `TBXT`, **ruling out a wrong-gene mRNA swap**.
  4. Literature cross-check shows `TCTGGACACTGGCAAACATC` / `GCTTTCCCCAGAAAGACACA` is a published **human genomic/intronic `AIFM1` Sanger-sequencing primer pair** (~491 bp human chrX amplicon). It cannot amplify rat, mouse, or human `AIFM1` cDNA in RT-qPCR.
- **Calibration**: Graded **`L2` (`Qualified — Alternative Explanations Possible`)** rather than `L1` fabrication or gene-swap, as this is consistent with copying an incompatible genomic `AIFM1` primer pair into Table 1.

## 4. Hygiene Verification
- Synced deliverables: `summary.json`, `seq_xml_verdicts.json`, `report.md` only.
- Verified `0` remote home-directory path leaks and `0` raw email addresses in all synced deliverables.
