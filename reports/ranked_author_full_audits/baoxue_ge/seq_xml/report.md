# Modality 2 Audit Report: Baoxue Ge (戈宝学) — Rank 78

- **ORCID**: `0000-0002-4086-8299` | **OpenAlex**: `A5067986549`
- **Primary Affiliation**: Tongji University School of Medicine / Shanghai Pulmonary Hospital / Shanghai Key Laboratory of Tuberculosis
- **Modality**: Primer/siRNA/sgRNA BLAST + ESM `.docx`/`.xlsx` + PMC JATS XML ICLAC v14 & Clinical/ML Math
- **Domain Guardrail**: *Mycobacterium tuberculosis* (`Mtb`, H37Rv, BCG), bacterial, viral, zebrafish, MassARRAY SNP-tag, and cloning/genotyping oligos strictly excluded from human/mouse RefSeq mismatch flags.

## 1. Corpus Disambiguation & Clean Denominators

Initial multi-source discovery (ORCID + EuropePMC ORCID/full-name/affiliation + PubMed; OpenAlex returned HTTP 429) merged **183** candidate records, yielding **114** affiliation-matched records (**63** with PMCIDs). Out of 63 PMCIDs, **57 full-text JATS XMLs** were retrieved from NCBI PMC (6 unavailable).

XML author-level disambiguation (exact ORCID or full given name `Baoxue` / `Bao-Xue`) cleanly separated:
- **36 verified Baoxue Ge full-text PMC XMLs** (2013–2026): `{'middle': 14, 'corresponding_last': 21, 'co_corresponding': 1}`
  - *Mtb* / mycobacterial papers in verified XMLs: **18**
  - CRISPR papers in verified XMLs: **0** | Errata/Corrections: **0**
- **21 excluded homonym XMLs** sharing the Tongji affiliation: 18 papers by **Bujun Ge** (GI surgeon, ORCID `0000-0002-2502-8021`), 2 by **Beilei Ge**, and 1 by **Biao-xue Ge** (`PMC7101868`).

## 2. Oligo Extraction & Local `blastn-short` Verification (Human & Mouse RefSeq)

- **ESM files downloaded & scanned (true Baoxue Ge XMLs)**: **21**
- **Papers with extracted oligo sequences**: **18 / 36**
- **Total paper-unique oligos**: **206** (**198** globally unique sequences blasted on R1 with `-task blastn-short -num_threads 4`)
- **Oligo classification**: `{'crispr_guide': 10, 'sirna_shrna': 21, 'rt_qpcr_primer': 133, 'bacterial_mtb_or_plasmid': 24, 'control_synthetic': 9, 'genotyping_genomic': 5, 'cloning_or_vector': 4}`
- **BLAST status**: `{'CRISPR_GUIDE_GENOMIC_NO_REFSEQ_HIT': 6, 'EXACT_HM_MATCH': 96, 'BACTERIAL_MTB_EXCLUDED_FROM_HM_FLAG': 18, 'MISMATCH_ONLY_2_3MM': 27, 'NEAR_1MM_HM_MATCH': 12, 'NO_HIT_HM_REFSEQ': 39, 'CONTROL_OR_SYNTHETIC_NO_HM_HIT': 2, 'GENOTYPING_GENOMIC_NO_REFSEQ_HIT': 3, 'CLONING_OR_VECTOR_NO_HM_HIT': 3}`
- **Same-row `F == R` broken pairs**: **0**
- **Raw mammalian review candidates (`rt_qpcr_primer` / `sirna_shrna` with >=2mm or no-hit)**: **57** — all 100% adjudicated as benign:
  - `bacterial_mtb_rpsl_rrs_excluded` (`PMC4021344`): 8 (*Mtb* drug-resistance genes `rpsL`, `rrs`)
  - `massarray_snp_genotyping_tag_excluded` (`PMC6172286`): 34 (10-bp `ACGTTGGATG` MassARRAY SNP genotyping primers)
  - `sirna_3prime_tt_overhang_exact_target` (`PMC6375925`): 8 (mouse `Plcb1/2/3/4` siRNAs with 3'-`TT` overhang matching exact target gene at 19/19 nt)
  - `zebrafish_il6_genotyping_excluded` (`PMC8490369`): 3 (zebrafish `il6` primers/deleted sequence)
  - `viral_cva16_primer_excluded` (`PMC6375925`): 2 (Coxsackievirus A16 primers)
  - `mir27a_antagomir_excluded` (`PMC6191460`): 1 (`miR-27a` antagomir)
  - `mouse_nlrp3_neo_genotyping_primer_excluded` (`PMC9603546`): 1 (mouse `Nlrp3` KO tail-genotyping neomycin-cassette primer)
- **Wrong-target mammalian oligos (`exact`/`1mm` label vs `gene_aliases.sqlite` + orthologs)**: **0 verified errors** (all initial string mismatches were `Reverse` continuation rows, standard `Gapdh` primers whose top truncated BLAST hits were `Gapdh-ps*` pseudogenes, Greek-letter `IFN-β`/`Ifnb1`, `fibronectin`/`FN1`, `Defa (global)`, SNP extension primers, or tail-genotyping primers).
- **Verified L1/L2 mammalian oligo errors**: **0** (*Mtb*/bacterial primers incorrectly flagged: **0**).

## 3. ICLAC v14 Misidentified Cell Line Scan

Scanned all **36 verified Baoxue Ge XMLs** against **ICLAC Register v14 SQLite** (569 Table-1 `no_authentic_stock` patterns; 52 Table-2 `authentic_stock_known` patterns):
- **Table-1 (`no_authentic_stock`, L2) hits**: **0 / 36**
- **Table-2 (`authentic_stock_known`) hits**: **0 / 36**

## 4. Closed-Form Clinical / ML Math & `statcheck` Scan

Scanned all **36 verified Baoxue Ge XMLs**:
- Tests detected & checked: `t`-tests = **0**, `F`-tests = **0**, `r`-tests = **0**, percentage fractions `k/N (p%)` = **0**, `OR/HR/RR (95% CI)` = **0**
- **Confirmed math / `statcheck` errors**: **0**

## 5. Overall Verdict

**CLEAN** — **0** L1 hits, **0** L2 hits, **0** L3 review items across the verified **36** Baoxue Ge full-text PMC XMLs (excluding 21 Tongji homonym XMLs).
