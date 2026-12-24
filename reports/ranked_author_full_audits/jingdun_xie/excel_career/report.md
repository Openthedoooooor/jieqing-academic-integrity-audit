# Rank 112: Jingdun Xie (`谢敬敦`) — Modality 1 Full-Career Audit Report

- **Institution**: Department of Anesthesiology, Sun Yat-sen University Cancer Center (SYSUCC)
- **Identifiers**: ORCID `0000-0002-3820-8435` | OpenAlex `A5077405152` (`works_count=71`, `cited_by_count=1755`)
- **Seeds Verified**: `10.1038/s41467-026-72932-5` (PMID `42120379`, `PMC13376396`, *Nat Commun* 2026, `last_corresponding`) and `10.1172/jci174847` (PMID `38319733`, `PMC10940092`, *J Clin Invest* 2024, `last`)

## 1. Full-Career Disambiguation & Trajectory

- **Critical Disambiguation Finding**: Querying only unhyphenated `"Xie, Jingdun"` misses **26 real publications** indexed under hyphenated **`"Xie, Jing-Dun"`**, including the entire **2016–2018 MD Anderson Cancer Center Pain Lab era** (`Center for Neuroscience and Pain Research, Department of Anesthesiology and Perioperative Medicine`, 5 papers: *Cell Rep* 2016/2018, *J Biol Chem* 2016/2017, *Neuropharmacology* 2017) plus early 2010–2015 SYSUCC papers and recent 2023–2026 SYSUCC PI papers. (Note: OpenAlex author metadata succeeded, while OpenAlex `/works` pagination hit the shared-IP daily rate limit; combined ORCID + PubMed both spellings + EuropePMC recovered **76 total records** — **73 PubMed XML**, **71 primary research**, **2 official notice records**, **3 ORCID/non-PubMed records**, **0 homonyms retained**.)
- **Note on US Trajectory**: Based strictly on live PubMed XML affiliations, Dr. Xie's US training era was **MD Anderson Cancer Center** (Houston, TX; 2016–2018), not Johns Hopkins or University of Maryland.

### Era Breakdown (`n = 76` total records)
| Era | Count |
|---|---:|
| `SYSUCC_PI_2020_2026` | 52 |
| `SYSUCC_Early_Pre2020` | 8 |
| `US_MDAnderson_PainLab_2016_2018` | 5 |
| `SYSUCC_Early_AffilUnlisted_2010..2014` | 6 |
| `OpenAlex_ORCID_NoPubMed` | 3 |
| `Official_Notice_Record` | 2 |

### Authorship Role Breakdown (`n = 76`)
| Role | Count |
|---|---:|
| `middle` | 34 |
| `last_corresponding` | 12 |
| `last` | 11 |
| `co_corresponding` | 9 |
| `first` | 6 |
| `co_first` | 1 |
| `unknown_no_pubmed` | 3 |

## 2. Official Notices Audit (PubMed XML + Crossref)

- **Retractions**: **`0 / 71`** primary PubMed papers
- **Expressions of Concern (EOC)**: **`0 / 71`** primary PubMed papers
- **Errata / Publisher Corrections**: **`3 / 71`** primary PubMed papers (`2` linked notice records also appear in the 73-record PubMed ledger; `10` total notice events across PubMed XML + Crossref):
  1. `10.1038/s42003-025-08119-3` (PMID `40348921`, *Commun Biol* 2025, **`co_corresponding`**) — Publisher Correction `10.1038/s42003-025-08552-4` (PMID `40715477`).
  2. `10.1016/j.celrep.2018.02.021` (PMID `29490268`, *Cell Rep* 2018, **`middle`**, MD Anderson era) — Erratum `10.1016/j.celrep.2022.110308` (PMID `35081351`, 2022).
  3. `10.1124/mol.111.076299` (PMID `22491935`, *Mol Pharmacol* 2012, **`middle`**, early era) — Erratum `10.1124/mol.111.076299err` (PMID `39557496`, 2024).

Both seed papers (`10.1038/s41467-026-72932-5` and `10.1172/jci174847`) are **UNRETRACTED** with **0 official notices** as of 2026-12-24.

## 3. Legal OA Source Data Excel OOXML Forensics (0% FP Gate)

- **PMC XML Inventory**: Screened **`56/56`** PMCID-indexed papers cleanly (zero rate-limit loss).
  - `10/56` declare `.xlsx`/`.xls`/`.zip` supplementary files.
  - `1` (`PMC13464479`, `10.1126/sciadv.aed8901`) is a video archive (`sciadv.aed8901_movies_s1_to_s3.zip`), excluded from Excel denominator.
  - **`9/56`** declare Excel/spreadsheet-candidate archives.
- **Live Accessible Clean Denominator (R2, Iron Law 5 — Zero Bypass)**:
  - **`1/9`** legally downloadable from R2: **`PMC10940092` / `10.1172/jci174847` (`JCI174847.sdval.xlsx`)** via JCI CloudFront (`200 OK`, `95` sheets, `0` raw `<f>` tags, `0` comment XMLs, `core.xml` creator/lastModifiedBy = `weicheng lu`, created `2023-12-13`, modified `2024-01-21`).
    - **Seed L1 Reproduced Live (`Fig. 4D`, wide raw table `R01:R06`)**:
      - `PCX+siMETTL14` (`BO..CA`, `n=13` rats): **ALL `13/13` individual rat scores are 100% identical across Day 4 == Day 7 == Day 10** (`[0, 4, 2, 6, 0, 1, 1, 6, 6, 7, 8, 5, 3]`, `39/39` cells).
      - `SAL` (`B..K`, `n=10` rats): **Rats 1–4 == Rats 5–8 across ALL `5/5` testing days** (`20/20` cells).
      - `SAL+siNC` (`AB..AK`, `n=10` rats): Rats 1–4 == Rats 5–8 across Days `-3, 0, 4, 7` (Rats `2==6` and `3==7` across all `5/5` days).
    - **Other 94 Sheets (`0` net-new L1/L2)**: Scanner raised `47` raw alerts (`45` `exact_block_copy`, `1` `exact_subblock_copy_5`, `1` `affine_zero_formula`). **`47/47` rejected as benign** — `46` GraphPad Prism `Mean Diff.` duplicate-export summary tables + `1` `%NeuN+` vs `%NeuN-` mathematical complement identity (`Fig. S4A`, `slope=-1.0`, `intercept=100.0`).
  - **`8/9`** skipped cleanly due to server-side HTTP/HTML gates (not bypassed):
    - `PMC13376396` (`10.1038/s41467-026-72932-5`, seed, *Nat Commun* 2026) — declared `41467_2026_72932_MOESM4_ESM.xlsx`; Springer CDN `503`, EuropePMC `403`, PMC `1816`-byte HTML gate. Prior master-ledger L1 finding retained by reference.
    - `PMC11300317` (*Front Immunol* 2024), `PMC9626798` (*Front Neurosci* 2022), `PMC9634261` (*Front Psychiatry* 2022), `PMC10453290` (*Curr Issues Mol Biol* 2023), `PMC10724395` (*Adv Sci* 2023), `PMC7743025` (*Cancer Commun* 2020), `PMC7670249` (*Mol Ther Nucleic Acids* 2020) — zero valid OOXML/OLE2 binaries retrievable from R2 without bypassing HTTP/HTML gates.

## 4. Calibrated Conclusion

- **Career record**: `0` retractions, `0` EOCs, `3` errata/corrections across `71` verified PubMed primary research papers (`2010–2026`).
- **Priority seeds**: Both seed L1 anomalies recorded in `live_unique_l1_papers_master.csv` (`10.1038/s41467-026-72932-5`, `last_corresponding`; `10.1172/jci174847`, `last`) remain **unretracted** with **no official notices**.
- **Net-new Excel audit**: `1/1` live-accessible workbook (`JCI174847.sdval.xlsx`, 95 sheets, 0 raw `<f>` tags) **reproduced the seed L1 anomaly in `Fig. 4D` live** (13/13 `PCX+siMETTL14` rats identical across Day 4/7/10; `SAL` Rats 1–4 == Rats 5–8 on all 5/5 days) and yielded **`0` net-new L1/L2 findings** on the remaining 94 sheets after rejecting `47/47` benign Prism/complement alerts. The remaining `8/9` PMC-declared Excel/zip papers (including `PMC13376396` / `10.1038/s41467-026-72932-5`) should be prioritized for follow-up via licensed/browser OA retrieval outside R2's rate-limited/gated egress.
