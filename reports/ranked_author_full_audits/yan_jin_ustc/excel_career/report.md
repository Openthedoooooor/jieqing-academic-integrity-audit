# Rank 135 — Yan Jin (`晋艳`, USTC): Modality 1 Full-Career Audit & Source Data Excel Forensics

- **Official Name**: Yan Jin (`晋艳` — verified at USTC; NOT `金艳` and NOT FMMU Stomatology `金岩`)
- **ORCID**: `0000-0002-9250-2766` (public profile has 0 listed works/employments; anchored via PubMed/EuropePMC XML + USTC neuroscience affiliation + core lab co-author network)
- **OpenAlex ID**: `A5101888973`
- **Current Affiliation**: Stroke Center and Department of Neurology, The First Affiliated Hospital of USTC, Division of Life Sciences and Medicine, University of Science and Technology of China (USTC), Hefei, China
- **Seeds**: `10.1038/s41467-024-44704-6` (`PMC10781988`, Excel) & `10.3389/fncel.2022.898346` (`PMC9337222`, BLAST)

## 1. Two-Pass Homonym Firewall & Clean Career Denominators

- Total candidate PMIDs harvested (EuropePMC + PubMed): **608**
- Pass 1 automated purges (non-target `Jin`, wrong institutions, non-bio USTC departments, conflicting ORCIDs): **425**
- Pass 2 manual domain/department purges: **152**
  - High-energy physics (`Phys Rev Lett`, `Sci Bull`, `Science` — BESIII/STAR/Belle II `Y Jin`): **132**
  - Wrong-forename USTC/China homonyms (`Yu Jin`: 5, `Yi Jin`: 2, `Ye Jin`: 1): **8**
  - Same-institution USTC non-neuroscience `Yan Jin` homonyms (**Dept of Geriatrics / Xiangting Wang lab**: 4 [including `34111112` *PLoS Biol* 2021], **Dept of Nephrology**: 3, **Dept of Hematology**: 1): **8**
  - Other China/Hefei homonyms (Anhui Univ of Chinese Medicine Wilson disease: 2, Yunnan hepatobiliary: 1, ESCC GWAS: 1): **4**
- **Total purged**: **577**
- **Clean verified corpus**: **31** publications (**30** original research articles + **1** Publisher Correction notice `PMID 31576056`)
- **Year span (research articles)**: **2015-2026**
- **Shared-lab overlap with Zhi Zhang (`张智`, USTC)**: **22/30** (73.3%)
- **Authorship roles (PubMed XML, research articles)**: `first` = **3**, `corresponding_last` = **7**, `middle` = **19**

### Career Era Split (Research Articles)
- Era 1 (2015-2017): School of Life Sciences / Auditory Research Lab, USTC: **6**
- Era 2 (2018-2021): Hefei Natl Lab / CAS Key Lab Brain Function & Disease, USTC: **6**
- Era 3 (2021-2026): Dept of Anesthesiology / Neurobiology, 1st Affil Hosp USTC: **3**
- Era 3 (2022-2026): Dept of Neurobiology / CAS Key Lab, Div Life Sci & Med, USTC: **4**
- Era 3 (2022-2026): Stroke Center & Dept of Neurology, 1st Affil Hosp USTC: **11**

### Official Notices (PubMed XML + Crossref Live)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Publisher Corrections**: **1** — `PMID 31576056` / `10.1038/s41593-019-0522-0` (*Nat Neurosci* 2019;22(11):1945) for `PMID 31451801` / `10.1038/s41593-019-0468-2` (*A neural circuit for comorbid depressive symptoms in chronic pain*).
- Note: `BMC Psychiatry` (`PMID 35922834` / `36585616`) and `Phys Rev Lett` (`PMID 36399732` / `37115904`) errata were **purged as homonyms** (`Yu Jin` nursing & BESIII physics respectively).

## 2. Source Data Excel OOXML Forensics

- **OA/PMCID/Nature candidates checked**: **20**
- **Papers with accessible Excel workbooks**: **1** (Seed `PMC10781988` = 4 workbooks: `MOESM4`, `MOESM5`, `MOESM6`, `MOESM8`)
- **Total workbooks scanned**: **4**
- **Springer Nature CDN HTTP 503 skips (transparently documented; no bypass attempted)**: **6** (`10.1038/s41593-019-0468-2`, `10.1038/s41593-019-0522-0`, `10.1038/s41593-021-00811-x`, `10.1038/s41401-022-01046-7`, `10.1038/s41401-025-01621-8`)
- **Privacy note**: `docProps/core.xml` creator/modifier usernames are NOT printed.

### Seed Reproduction (`10.1038/s41467-024-44704-6`, `PMC10781988`, `41467_2024_44704_MOESM8_ESM.xlsx`)
- `workbook_total_formulas` = **0** across all 18 sheets (`target_range_formulas` = **0**); `comments` = **0**; `hidden_sheets` = **0**; `size` = **8,683,835 bytes** (15 embedded images).
- `MOESM4_ESM.xlsx`, `MOESM5_ESM.xlsx`, `MOESM6_ESM.xlsx`: **0 formulas, 0 hits** across all 12 OOXML detectors.
- **`MOESM8_ESM.xlsx` — 4 Independently Reproduced Cross-Sheet / Cross-Treatment L1 Clone Clusters**:
  1. **R135-SEED-L1-A** (`Figure 2f` [`ARS-2h+mino`/`ARS+mino`, 0.5h & 12h] <-> `Figure 4i` [`ARS-2h+vehicle`, 0.5h]): **9 exact 4–5 dp values** verbatim (`25.2285`, `18.4578`, `13.4422`, `10.1616`, `3.44586`, `17.6232`, `4.00096`, `9.03928`, `5.99784`).
  2. **R135-SEED-L1-B** (`Figure 2g` [`ARS-2h+mino`, 0.5h & 12h] <-> `Figure 4j` [`ARS-2h+vehicle`, 0.5h]): **9 exact 4–6 dp values** verbatim (`21.75742`, `7.52211`, `33.9214`, `32.24258`, `24.9745`, `38.0810`, `27.8736`, `14.7224`, `3.751146`).
  3. **R135-SEED-L1-C** (`Figure 1c right` [12h] <-> `Supplementary Figure 15b` [`Control + mCherry`]): **7/7 exact 4–5 dp values** verbatim (`31.0686`, `30.6327`, `55.5821`, `31.5175`, `39.9584`, `20.7208`, `28.1150`); two values also appear in `Figure 2f!L24,M24`.
  4. **R135-SEED-L1-D** (`Figure 5i` [`ARS-2h + mCherry`] <-> `Supplementary Figure 15d` [`Control + mCherry`] <-> `Figure 1e right` [12h] <-> `Figure 4j` [`ARS-2h+vehicle`, 0.5h & 12h]): **6/7 exact 5 dp clones** between `Figure 5i!F49:F52,F54:F55` and `Supplementary Figure 15d!E12:E17` (`39.9968`, `26.73602`, `52.0987`, `46.5933`, `29.7026`, `41.1315`), plus `F53=13.8439` == `Figure 4!H51` and `E18=65.5921` == `Figure 4!H52`.
- **Honest Negative Control (Unreproduced Prior Claim)**: An earlier summary note citing `Figure 3h (0.5h vs 12h) 24 consecutive 6-dec values scaled by exact ratio 1.017500 (r=1.000000)` was **NOT reproduced** on `Figure 3h!R22:R23` across all 106 columns (ratios span 0.30–2.58 with no 1.0175 cluster).

### Net-New OA Workbook Check (`PMC9945406`, `10.1093/nsr/nwac275`)
- `nwac275_supplemental_files.zip`: status = `ok_unpacked`, workbooks found = **0**, entries = `['Fig. S1.pdf', 'Fig. S10.pdf', 'Fig. S11.pdf', 'Fig. S12.pdf', 'Fig. S13.pdf', 'Fig. S14.pdf', 'Fig. S15.pdf', 'Fig. S16.pdf', 'Fig. S17.pdf', 'Fig. S18.pdf', 'Fig. S19.pdf', 'Fig. S2.pdf', 'Fig. S20.pdf', 'Fig. S3.pdf', 'Fig. S4.pdf']`.

## 3. Fairness & Attribution Note
Co-authorship, last-author position, or shared institutional affiliation indicates collaborative credit rather than direct data-entry responsibility. Cross-sheet exact value reuse in `MOESM8_ESM.xlsx` warrants transparent author/editorial raw-data clarification and cannot by itself adjudicate inadvertent copy-paste versus intentional reuse.
