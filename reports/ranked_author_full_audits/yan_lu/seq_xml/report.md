# Modality 2 Audit Report — Rank 66: Yan Lü (吕艳)

- **ORCID**: `0000-0003-3468-2241`
- **OpenAlex IDs**: `A5002413682;A5126971140` *(note: `A5002413682` conflates 155 works across unrelated homonyms; strictly disambiguated)*
- **Primary Affiliation**: Institute of Metabolism and Regenerative Medicine, Shanghai Sixth People's Hospital Affiliated to Shanghai Jiao Tong University School of Medicine (formerly Department of Endocrinology and Metabolism, Zhongshan Hospital, Fudan University; Ruijin Hospital, SJTU School of Medicine)
- **Audit Scope**: Legal OA Primer/siRNA/shRNA/sgRNA BLAST (`human_transcripts` + `mouse_transcripts`, `blastn-short -num_threads 4`) + ESM (`.docx/.xlsx`) + PMC JATS XML (ICLAC v14 Table 1 + Closed-Form `statcheck` & OR/HR/RR CI Math)
- **Email Redaction**: All corresponding-author emails redacted to `[REDACTED_EMAIL]`.

## 1. Corpus Disambiguation & Coverage
- Raw merged EuropePMC/PubMed candidates: **413**
- Strictly excluded homonyms / non-target records: **339**
- Verified Yan Lü career works: **74** (2010-2026)
- Verified works with PMCID: **52**
- PMC JATS XML fetched & audited: **48/52** (4 unavailable in OA XML endpoints)
- ESM files downloaded (legal Springer CDN / OA): **33/64** across **6** papers (`32 .xlsx`, `1 .docx`)
- Roles across XML-audited papers: `{'middle': 20, 'co_corresponding': 11, 'corresponding_last': 13, 'first': 3, 'last_author': 1}`
- Seeds status: `10.1038/s41590-025-02100-2` (`PMC11957992`, XML + 14 `.xlsx` ESM audited); `10.1038/s41590-026-02454-1` (non-OA, no PMCID); `10.1038/s42255-022-00627-4` (non-OA, no PMCID).

## 2. Clean Audit Denominators
- Papers with harvested oligos: **17** (`XML tables`: 2, `XML inline body`: 15, `ESM .docx table`: 1)
- Total unique harvested oligos `(pmcid, seq)`: **278** (`XML table`: 104, `XML inline`: 72, `ESM .docx`: 102)
- F/R identical sequence in same row: **0**
- Confirmed **`L1`** wrong-target primer/oligo papers: **1** (**2** primer oligos forming 1 complete wrong-target pair; author role: **co-corresponding**)
- ICLAC v14 scan: **48** XMLs scanned (`608` register rows, `644` variant keys, `563` active patterns); `4` Stage-1 raw hits (all ruled out as benign gene/English words); confirmed **`L2`**: **0**
- Closed-form `statcheck` inconsistencies: **0** (0/48 XMLs contained APA `t(df)/F(df1,df2)/r(df)/chi2(df)` strings)
- Invalid / strongly log-asymmetric OR/HR/RR 95% CIs: **0**/48 XMLs

## 3. Confirmed `L1` Finding
### `PMC13692983` — Wrong-Target Primer Pair (`Nfkb1` declared → `Rela` amplified)
- **Citation**: *Hepatic Orosomucoid 2 aggravates demyelination and drives microglial DAM-like activation.* **Journal of Neuroinflammation** (2026), PMID `42919384`, DOI `10.1186/s12974-026-03988-9`.
- **Yan Lü role**: `co_corresponding` (**8/10**, `corresp=yes`, with #9 Wenjing Shi and #10 Qian Wang).
- **Source**: `12974_2026_3988_MOESM9_ESM.docx`, Supplementary Table 1, rows 53–54 (`Nfkb1`).
- **Forward Primer**: `GGCGGCACGTTTTACTCTTT` (20 nt) → mouse `Rela` (`ENSMUST00000238000`: 1994–2013+, `ENSMUST00000025867`: 2125–2144+), **20/20 (100.0%, 0 mm)**; 0 hits to `Nfkb1`/`NFKB1`.
- **Reverse Primer**: `CCGTCTCCAGGAGGTTAATGC` (21 nt) → mouse `Rela` (`ENSMUST00000238000`: 2063–2043-, `ENSMUST00000025867`: 2194–2174-), **21/21 (100.0%, 0 mm)**; 0 hits to `Nfkb1`/`NFKB1`.
- **Amplicon**: Canonical **70 bp** convergent amplicon on both `Rela` transcripts.
- **Subunit swap confirmation**: Rows 55–56 immediately below list a distinct valid `Rela` primer pair (`F: GGCCTCATCCACATGAACTT`, `R: CACTGTCACCTGGAAGCAGA`). Thus `Nfkb1` (NF-κB p105/p50, chr3) was never targeted; both rows amplify `Rela` (NF-κB p65, chr19).
- **Existing erratum**: None found via EuropePMC DOI search.

## 4. Ruled-Out Stage-1 False Positives (0% FP Control)
- **`PMC6046442`**: `SREBP-1c` → `Srebf1` (100%), `IL-6` → `Il6` (100%) — symbol truncation/alias.
- **`PMC13692983`**: `Fgf19` → mouse `Fgf15` (ortholog); `Sepp1` → `Selenop`, `ApoJ` → `Clu`, `Cd206` → `Mrc1` (aliases); `Manf` F/R (`ATGGATCC`/`ATGAATTC` 5′ *BamHI*/*EcoRI* restriction-site cloning tails with 3′ 16 nt matching `Manf` at 100%).
- **ICLAC v14**: `PMC10020372`, `PMC12369747`, `PMC8720708` matched `'grey'` (WGCNA module/color word, not Grey cell line); `PMC6079209` matched `'ACC2'` (acetyl-CoA carboxylase 2 enzyme, not ACC2 cell line).

## 5. Inconclusive / Unhit Oligos (Not Upgraded to `L1`)
- `PMC13692983` `Fgf1` (F/R), `Fgf2` (F, 17 nt), `Cebpb` (R), `Traf2` (F/R): no full-length hit in human/mouse RefSeq transcriptomes; documented transparently without over-claiming.
