# Modality 2 Forensic Audit Report — Rank 65: Xiang-Hong Ou (欧湘红)

- **ORCID**: `0000-0001-9047-1612` | **OpenAlex**: `A5057799757` (112 total works reported on author profile)
- **Affiliations**: Guangdong Provincial People's Hospital / Guangdong Second Provincial General Hospital
- **Overall Modality 2 Verdict**: **CLEAN — 0 verified defects** across all 43 retrieved JATS XML full-text articles (BLASTn, ICLAC v14 Table-1, `statcheck`, and closed-form clinical/ML math).
- **Important Scope Note**: Early-career mouse oocyte papers from Institute of Zoology, CAS (e.g., 2010–2013) were excluded by the strict Guangdong affiliation/ORCID filter; **48** ESM `.xlsx/.docx/.csv/.doc` links across **18** papers could not be retrieved directly without bypassing PMC HTML landing gates / EuropePMC HTTP 403 / EBI timeouts.

## 1. Clean Corpus Denominators

| Metric | Count |
|---|---:|
| EuropePMC candidates screened | 107 |
| Verified Guangdong/ORCID corpus | 88 |
| Rejected / excluded candidates | 19 |
| Verified papers with PMCID | 53 |
| Verified OA papers with PMCID | 46 |
| JATS XML fetched & audited | 43 |
| Papers with harvested oligos | 15 |
| Total oligo entries harvested (XML) | 62 |
| Unique oligo sequences BLASTed (human + mouse) | 56 |
| ICLAC v14 Table-1 regex patterns scanned | 684 |
| ESM `.xlsx/.docx/.csv/.doc` hrefs identified | 48 (across 18 papers; 0 binary downloads) |
| Direct `n/N (%)` clinical fraction pairs detected | 0 |
| `OR/RR/HR (95% CI)` expressions checked | 2 |
| APA `statcheck` strings detected | 0 |

## 2. Primer / siRNA / Morpholino BLASTn Adjudication

- **BLAST DBs**: Local `human_transcripts` (254,065 tx) and `mouse_transcripts` (142,361 tx) with `gene_aliases.sqlite` (345,706 genes, 658,281 aliases, 17,479 human–mouse ortholog pairs), using `blastn -task blastn-short -num_threads 4`.
- **Verified Sequence Defects**: **0**
- All **21** initial automated `GENE_MISMATCH_CANDIDATE` flags, **5** `NEAR_OFFTARGET_OR_ISOFORM_REVIEW` flags, and **1** `shared_seq_different_gene` flag were manually verified against exact adjacent XML text and ruled **CLEAN**:
  - `PMC12573825` (2 oligos): `ms-Star` F/R -> exact `mouse:STAR` (mm=0).
  - `PMC11831433` (2 oligos): `NUSAP1-MO` / `CDH1-MO` -> exact RC `mouse:NUSAP1` and `mouse:FZR1` (official symbol for Cdh1, mm=0).
  - `PMC10520637` (1 oligo): `mtB6 reverse` -> `mouse:MT-ND5` (mm=0).
  - `PMC9705293` (8 oligos): `ms-Tjp1`, `ms-Gja1`, `ms-Ncam1`, `ms-Cldn11` F/R -> all exact `mouse` matches (mm=0).
  - `PMC9295060` (6 oligos): `Ehmt2-qF1/qR1`, `Ehmt2-qF2/qR2`, `Gapdh-qF/qR` -> exact `mouse:EHMT2` and `mouse:GAPDH` family (mm=0).
  - `PMC5764387` (2 oligos): `B6 forward/reverse` -> exact `mouse:MT-ND5` (mm=0).
  - Shared sequence `TTCTCCGAACGTGTCACGTTT` (`PMC11289097`, `PMC11095938`): worldwide standard GenePharma negative-control (scramble) siRNA.

## 3. ICLAC v14 Table-1 Misidentified Cell Line Scan (`L2`)

- **Database**: ICLAC Cross-Contaminations Register v14 (`table1_no_authentic_stock`: 560 entries -> 684 compiled patterns).
- **Verified `L2` Hits**: **0**
- All **5** raw regex hits were verified as false positives:
  - `PMC13212896`: `C16` = fatty acid `C16:0`; `d11` = isotope standard `d11-bataine`; `d17` = sphingolipid `d17:1 Sph`.
  - `PMC13554399`: `183` = citation volume `Cell 183, no. 6 (2020)`.
  - `PMC9705293`: `BTB` = Blood–Testis Barrier.

## 4. Clinical / ML Math & `statcheck`

- **APA `statcheck` gross/total errors**: **0 / 0** (0 exact APA-formatted test-statistic strings present in body/tables).
- **Closed-form `OR/RR/HR (95% CI)` inconsistencies**: **0** (2 expressions checked).
- **Direct `n/N (%)` / impossible AUC inconsistencies**: **0** (0 direct `n/N (%)` inline strings present in main-text XMLs; clinical IVF papers in this corpus were mostly behind non-OA/ESM tables).
