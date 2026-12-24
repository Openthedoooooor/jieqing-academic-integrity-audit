# Modality 1 Audit Report — Rank 130: Weidong Han (`韩为东`, Chinese PLA General Hospital / 301 Hospital)

## 1. Identity Disambiguation & Homonym Firewall
- **Canonical Name**: Weidong Han (`韩为东`)
- **ORCID**: `0000-0003-3207-3899` (Professor, Department of Bio-therapeutic, First Medical Center, Chinese PLA General Hospital / 301 Hospital, Beijing, China; 2003–present)
- **Education (ORCID-verified)**: BS, Changzhi Medical College (1985–1990); Master Degree, Shanxi Medical University (1995–1998); Ph.D., Military General Hospital of Beijing PLA (1998–2001); Visiting Scholar, University of London (2003-03 to 2003-09).
- **Secondary Affiliation**: Nankai University (`11` joint `PLA301+Nankai` papers verified).
- **OpenAlex Warning (`A5067287490`)**: OpenAlex's merged profile (`works_count=355`) is **contaminated** with Sir Run Run Shaw Hospital / Zhejiang University (`韩卫东`), Zhejiang Cancer Hospital, and La Jolla Institute (1997). Therefore, all disambiguation was anchored strictly on **ORCID `0000-0003-3207-3899` + PubMed EFetch XML author-level affiliations**.
- **ZJU/SRRSH Homonym Purge Count (`韩卫东`)**: **`143` papers PURGED** (including **`13` official notices** belonging to ZJU `韩卫东` — completely quarantined).
- **Other Purged Candidates**: `1` other-institution homonym + `3` non-matching author records (`0` dual Weidong Han co-authored papers detected).

## 2. Complete Career Corpus Denominators
- **Total candidate PMIDs EFetch-parsed**: `435`
- **Verified PLA 301 Weidong Han corpus**: **`281` primary/review papers** (`288` total records including `7` linked Published Erratum notices)
- **Year span**: `2003-2026`
- **Era split (primary papers)**: `2003-2010`: 26, `2011-2015`: 82, `2016-2020`: 101, `2021-2026`: 72
- **Authorship role split (primary papers)**: `corresponding_last`: 163, `senior_near_last`: 57, `middle`: 38, `co_corresponding`: 16, `first`: 7
- **Institution tags (primary papers)**: `PLA301`: 205, `PLA301_paper_level`: 65, `PLA301+Nankai`: 11
- **OA / PMCID candidates**: `162` (`276` with DOI)

## 3. Official Retraction / EoC / Correction Notices (Full Career)
- **Retractions**: **`0`**
- **Expressions of Concern (EoC)**: **`0`**
- **Distinct primary papers with Published Erratum / Correction**: **`8`** (confirmed across PubMed XML `CommentsCorrectionsList` + live Crossref `updated-by` sweep over `276` DOIs; `138` non-200/rate-limited Crossref responses noted transparently).

| Parent PMID | DOI | Year | Journal | Role | Notice Link |
|---|---|---|---|---|---|
| `23995790` | `10.1038/onc.2013.340` | 2014 | Oncogene | — | Erratum: `10.1038/onc.2015.28` (PMID `26865224`, 2016) |
| `28488245` | `10.1007/s13238-017-0415-5` | 2017 | Protein & Cell | — | Erratum: `10.1007/s13238-017-0427-1` (PMID `28646361`, 2018) |
| `28820388` | `10.7554/eLife.27301` | 2017 | eLife | — | Correction: `10.7554/eLife.57666` (PMID `32297858`, 2020) |
| `29416757` | `10.18632/oncotarget.23249` | 2018 | Oncotarget | — | Erratum: `10.18632/oncotarget.27405` (PMID `32064053`, 2020) |
| `32245502` | `10.1186/s13045-020-00856-8` | 2020 | J Hematol Oncol | — | Correction: `10.1186/s13045-020-00878-2` (PMID `32423426`, 2020) |
| `32299851` | (Science 2020) | 2020 | Science | — | Erratum: `10.1126/science.aej7549` (PMID `42424476`, 2026-07-09) |
| `34225766` | `10.1186/s13045-021-01120-3` | 2021 | J Hematol Oncol | — | Correction: `10.1186/s13045-021-01154-7` (PMID `34556168`, 2021) |
| `34381179` | `10.1038/s41423-021-00749-x` | 2021 | Cell Mol Immunol | — | Correction: `10.1038/s41423-026-01478-9` (PMID `43120064`, 2026-12-02) |

## 4. Legal OA Source Data Excel OOXML Forensics (12 Detectors + Guardrail #7 + Verbatim Seed Reconciliation)
- **Result Summary**: **`2/2` pre-existing *Nature Communications* seeds reproduced verbatim (Priority Investigation, zero-formula cell-level block duplications & integer tail-preserving shifts)**; **`6/6` (`100.0%`) net-new OA Excel papers CLEAN (`0` net-new L1 / `0` L2)**.
- **Reconciliation Note**: The initial M1 automated pass labeled both seeds `CLEAN` because its global detectors missed exact cross-row/cross-sheet block duplications; targeted cell-level re-verification on R2 directly from AWS S3 `pmc-oa-opendata` (`HTTP 200`, `0` comments in both workbooks) reproduced **every single claimed anomaly verbatim**.
- **Access Transparency**: `www.nature.com` returned `HTTP 503` for both seed article pages; all Source Data workbooks were legally obtained via AWS S3 `pmc-oa-opendata.s3.amazonaws.com` (HTTP 200).

| PMCID | DOI | Seed? | Workbooks | Verdict | Zero-FP / Verbatim Verification Note |
|---|---|---:|---:|---|---|
| `PMC11322526` | `10.1038/s41467-024-51495-3` | YES | 1 | **PRIORITY_INVESTIGATION (Reproduced)** | `41467_2024_51495_MOESM4_ESM.xlsx` (`30` sheets, `662,446` B, `wb_f=0`, `0` comments). Reconciled verbatim: (1) `Figure8!D98:X98` (IL-1 C1) == `D112:X112` (IL-2 C1): `16/16` non-empty byte-identical (`ELI` and `C2` differ); (2) `Figure3!D31:K31` (`0.625`) == `Figure S8!D11:K11`: `8/8` identical (`[1.343, 1362, 1322, 1345, 1.337, 1324, 1351, 1336]`); (3) `Figure2!D35:I35` (Fig. 2G, `t=0`) == `Figure S9!D19:I19` (Fig. S9D, `t=0`): `6/6` identical (`[0.5, 0.54, 0.44, 0.49, 0.52, 0.48]`); (4) `Figure1` MC38-OVA: `ELI 30mg-9` (`AP2:AP6`) == `ELI 100mg-10` (`BK2:BK6`) `5/5`, `ELI 60mg-5` (`AV2:AV7`) == `ELI 60mg-8` (`AY2:AY7`) `6/6`, `ELI 0mg-7` (`J2:J6`) == `ELI 0mg-10` (`M2:M6`) `5/5`. |
| `PMC7814040` | `10.1038/s41467-020-20696-x` | YES | 3 | **PRIORITY_INVESTIGATION (Reproduced)** | `MOESM4`/`MOESM5` clean DMP tables (`wf=0`). `41467_2020_20696_MOESM9_ESM.xlsx` (`64` sheets, `18,427,958` B, `wb_f=18` all in `Fig.2.cDNA`, `0` comments). Reconciled verbatim (all target ranges `f_cnt=0`): (1) `Fig.8d!B12:E16` (FASL) == `B22:E26` (IFN): `20/20` byte-identical 5–6dp floats; (2) `Fig.6.b!M2:M6` (`NT` mouse #1) vs `V2:V6` (`NT` mouse #10): row 2 differs (`7623915` vs `7230000`), rows 3–6 identical `[36706886, 35529325, 125667987, 80958475]`; (3) `Fig.3.c`: `1;1` (`A2:N2`) == `1:10` (`A21:N21`) `13/13` numeric, `1:20` (`A32:K32`) == `1:30` (`A39:K39`) `10/10` numeric, plus `NT` integer shifts `E25=3.5326193 -> E33=9.5326193 (+6.0)` and `D28=3.9224612 -> D36=13.9224612 (+10.0)`. |
| `PMC10065084` | `10.1172/jci165673` | No | 10 | **CLEAN_FP_CLEARED** | 10 workbooks (jci-133-165673-s108..s117.xlsx), workbook_total_formulas=0 across all. Affine alerts: p.adjust vs qvalues (r=1.0) in GSEA; CellRanger QC summary spanning 8 orders of magnitude (Number of Reads ~4e8 vs Valid |
| `PMC13819685` | `10.1172/jci207142` | No | 1 | **CLEAN_FP_CLEARED** | jci-136-207142-s229.xlsx (wf=0). Fig 4G clones/affine alerts strictly affect _X time-axis columns (-27.6 s onward) across serial dilution cycles (0.0098-0.625 uM). Fig 4I exact C==D matches (25/9,765 genes) span only 6 d |
| `PMC13686971` | `10.1038/s41467-026-77904-3` | No | 12 | **CLEAN_FP_CLEARED** | 12 workbooks (MOESM3-MOESM16, wf=0). Affine alerts: RichFactor vs FoldEnrichment (exact GO mathematical identity) and p.adjust vs qvalue. Midpoint alerts: Seurat FindMarkers pct.1=2*pct.2 when p_val_adj=0.0. Comments in  |
| `PMC8977349` | `10.1038/s41392-022-00915-1` | No | 1 | **CLEAN_FP_CLEARED** | 41392_2022_915_MOESM2_ESM.xlsx (wf=0). neg|lfc === pos|lfc across 18,625 genes is standard MAGeCK gene_summary output format; neg|score vs neg|p-value ties near 0.99999 are standard RRA permutation rounding. Guardrail #7 |
| `PMC9649996` | `10.1182/bloodadvances.2022007891` | No | 2 | **CLEAN_FP_CLEARED** | BLOODA_ADV-2022-007891-mmc1/mmc2.xlsx (wf=0). Identical MAGeCK format (neg|lfc === pos|lfc across 18,481 genes). Guardrail #7: CLEAN. |
| `PMC7538811` | `10.3389/fonc.2020.541330` | No | 3 | **CLEAN_FP_CLEARED** | 3 legacy .XLS workbooks (Table_2.XLS ImmuneDiff: dec_total=5,348, p_adj=9.27e-18, p_asc=0.60, benign bioinformatics rounding). |

## 5. Privacy & Hygiene Verification
- All third-party Excel `docProps/core.xml` creator/modifier usernames were **suppressed** (`0` printed).
- Programmatic scan verified **`0` server-home path leaks** and **`0` raw email leaks** across all synced deliverables.
- No clinical patient PII was reproduced or exposed.
