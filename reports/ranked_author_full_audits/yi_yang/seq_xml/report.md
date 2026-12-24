# Modality 2 Audit Report — Rank 86: Yi Yang (杨弋, ECUST)

- **ORCID**: `0000-0001-7896-1184`
- **OpenAlex**: `A5022054064`
- **Primary Affiliation**: School of Pharmacy / Optogenetics & Synthetic Biology Interdisciplinary Research Center, East China University of Science and Technology (ECUST), Shanghai, China
- **Overall Modality 2 Verdict**: **CLEAN** — **0 verified L1/L2 findings** across 69 JATS XML full texts, 22 ESM `.xlsx` files, 207 BLASTed oligos, ICLAC v14 (608 entries), and closed-form math/`statcheck`.

## 1. Corpus Disambiguation & Homonym Control
- **Sources queried**: ORCID (`171`), EuropePMC ORCID (`137`), EuropePMC `AUTH:"Yi Yang" + ECUST` (`147`), PubMed (`147`), OpenAlex `A5022054064` (`0` returned by API).
- **Merged candidates**: `197` → **Verified**: `185` (`163` ORCID-verified, `22` ECUST + domain-matched), **Excluded homonyms/unverified**: `12`.
  - *Manual spot-check note*: 1 non-PMCID work (`10.1088/1361-6560/aeb060`, cardiac cine MRI registration) is a likely non-biosensor ECUST homonym and does not enter the XML/ESM audit. Clean career estimate: `184` works (`1995–2027`).
- **OA PMCID corpus**: **`69` verified PMCIDs** — **`69/69` (100%)** JATS XMLs retrieved from NCBI E-utilities (`0` errata; `59` biosensor/optogenetics papers).
- **Author roles in 69 XMLs**: `corresponding_last: 17`, `co_corresponding: 8`, `first: 3`, `middle: 41`.
- **ESM attachments**: `44` table/doc references found; **`22` `.xlsx` files downloaded and scanned** across `6` papers (`22` publisher/PMC URLs unavailable).

## 2. Oligo / Primer / siRNA / shRNA BLAST Audit
- **Local BLAST**: `blastn-short` (`-num_threads 4`) against Human & Mouse RefSeq transcripts.
- **Guardrails applied**: Biosensor/fluorescent-protein/optogenetics/cloning/mutagenesis/non-mammalian oligos (e.g., `cpYFP`, `SoNar`, `Frex`, `iNap`, `FiNad`, `LightOn`, `mCherry`, `pET/pCDNA`) were explicitly classified and excluded from mammalian RefSeq mismatch flagging.
- **Denominators**: **`16` papers with oligos**, **`207` paper-unique / global-unique oligos** extracted and BLASTed:
  - `sirna_shrna`: `104`
  - `biosensor_cloning_unlabeled`: `63`
  - `control_synthetic`: `12`
  - `cloning_or_vector`: `10`
  - `biosensor_or_reporter`: `10`
  - `rt_qpcr_primer`: `6`
  - `genotyping_genomic`: `2`
- **BLAST results**:
  - `EXACT_HM_MATCH`: `171`
  - `NEAR_1MM_HM_MATCH`: `4` (all cleared: `2` `SOD1` C111S site-directed mutagenesis primers in `PMC5833406`, `1` `SIRT5` shRNA 1-mm in `PMC6373945`, `1` `M-Ngn3-RT-R` → `Neurog3` 1-mm in `PMC7431567`)
  - `MISMATCH_ONLY_2_3MM`: `7` (`1` raw review candidate cleared below; remaining `6` biosensor/cloning/control/genotyping)
  - `NO_HIT_HM_REFSEQ`: `1` (cleared below)
  - `CONTROL_OR_SYNTHETIC_NO_HM_HIT`: `10`
  - `BIOSENSOR_CLONING_UNLABELED_EXCLUDED`: `7`
  - `BIOSENSOR_REPORTER_EXCLUDED_FROM_HM_FLAG`: `4`
  - `CLONING_OR_VECTOR_NO_HM_HIT`: `3`
- **Same-row `F==R` duplicates**: **`0`**
- **Raw review candidates manually cleared (`2/2` false positives)**:
  1. `PMC7323873` (`mTRWtF`, `CTAAGCCGGCACTCCTTACAAG`, `NO_HIT_HM_REFSEQ`) — mouse knockout **genotyping primer** (`wildtype ~ 200 bp and knockout ~ 180 bp`).
  2. `PMC7323873` (`5PPGK`, `GGGGCTGCTAAAGCGCAT`, `3 mm` to `LINC03014`) — PGK-neo cassette **genotyping primer** paired with `mTRWtF`/`mTRR`.
- **0-mm gene-symbol/alias verification**:
  - `PMC13694716` `Human-SCAF1-shRNA` → `COX7A2L` (canonical alias, 0 mm).
  - `PMC7431567` `M-RT-Pkm-R` → verified 0-mm exact match to mouse `Pkm` (plus `Pklr`/`Gm*` paralogs).
  - `PMC7431567` `M-RT-Phgdh-F` → verified 0-mm exact match to mouse `Phgdh` (plus `Gm*` pseudogenes).
- **Verified L1/L2 sequence errors or wrong-gene swaps**: **`0`**.

## 3. ICLAC v14 Misidentified Cell Line Scan (`L2` Harmonization)
- **Register loaded**: `608` entries (`560` Table 1 `no_authentic_stock`, `48` Table 2 `authentic_stock_known`; `683` T1 / `62` T2 regex patterns).
- **Raw hits**: `5` T1 alert papers, `0` T2 alert papers.
- **Manual adjudication (`5/5` false positives cleared)**:
  - `PMC10105765` (2023): `HEK` inside `"HEK 293 T cell line"` (authentic HEK293T).
  - `PMC10413652` (2023): `KAT4`/`KAT5` are lysine acetyltransferase **gene symbols**, not colon cancer cell lines.
  - `PMC4526408` (2015): `HEK` is shorthand for `HEK293` (explicitly named 3× in body text).
  - `PMC7946372` (2021): `222` matched `"A total of 222 cells were examined (B)"`.
  - `PMC9390836` (2018): `HEK` inside `"293T (HEK 293T)"` (authentic HEK293T).
- **Verified `L2` ICLAC v14 misidentified cell line papers**: **`0`**.

## 4. Closed-Form Clinical / ML Math & `statcheck`
- **XMLs scanned**: `69`
- **`statcheck` discrepancies (`t`, `F`, `r`)**: **`0`**
- **Percentage/fraction mismatches (`>1.5%` diff)**: **`0`**
- **Ratio/CI inconsistencies (`OR/HR/RR`)**: **`0`**
