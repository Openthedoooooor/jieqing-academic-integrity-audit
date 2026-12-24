# Modality 1 Audit Report — Rank 103: Guilian Zhang (张桂莲)

- **Official Chinese Name**: **张桂莲** (verified via Xi'an Jiaotong University & Second Affiliated Hospital official profiles: Director & Chair, Department of Neurology)
- **ORCID**: `0000-0002-9682-093X` | **OpenAlex**: `A5062617303`
- **Institution**: Second Affiliated Hospital of Xi'an Jiaotong University (Department of Neurology)
- **Seed DOIs**: `10.1002/advs.202411873` (`PMC12463099`, PMID `40832885`), `10.1038/s41598-024-53788-5` (`PMC10859379`, PMID `38342932`)

## 1. Full-Career Disambiguation & Clean Denominators
Anchored on EuropePMC + PubMed E-utilities/XML + Crossref (OpenAlex API returned HTTP 429 during harvest):
- **Total merged candidates**: `71`
- **Verified career papers**: **`62`** (`orcid_verified`: `23`, `seed_doi`: `2`, `exact_name_xjtu`: `37`)
- **Purged non-author/homonym papers**: **`9`** (all 9 verified via PubMed XML author list to contain zero `Guilian Zhang` entries)
- **Author-role breakdown** (verified career): `last`: `24`, `first`: `4`, `middle`: `34`

## 2. Official Notices Audit (All 62 Verified Papers)
- **1 Retraction** (`middle` author): `10.1002/jcb.26278` (PMID `28696012`, *Journal of Cellular Biochemistry* 2018, "Inhibition of SNK-SPAR signaling pathway promotes the restoration of motor function in a rat model of ischemic stroke") — retracted by `10.1002/jcb.30031` (PMID `34191290`, *J Cell Biochem* 2021 Nov;122 Suppl 1:S63).
- **1 Correction / Erratum** (`middle` author, ORCID verified): `10.1007/s10571-026-01682-1` (PMID `41649610`, *Cellular and Molecular Neurobiology* 2026, "Mitochondrial Transplantation Therapy for Ischemic Stroke: Progress and Challenges") — corrected by `10.1007/s10571-026-01721-x` (PMID `41941031`, Apr 2026).
- **0 Expressions of Concern**.
- **Both seed DOIs** (`10.1002/advs.202411873`, `10.1038/s41598-024-53788-5`) remain **unretracted and unflagged**.

## 3. Legal OA Source Data Excel OOXML Forensics
Legal OA harvest via AWS `pmc-oa-opendata` S3 across all **`28`** PMCIDs in her verified career yielded **`3` papers / `4` Excel workbooks** (the remaining `25` PMCIDs contain no Excel files — verified against S3 object listings):

| Paper | DOI / PMCID | Role | Seed / Net-New | Workbooks | Workbook `<f>` | Tier | Summary Verdict |
|---|---|---|---|---|---:|---|---|
| *Advanced Science* 2025 | `10.1002/advs.202411873` / `PMC12463099` | last | Seed | `ADVS-12-e11873-s001.xlsx` | 0 | **L1** (Priority Investigation) | Re-verified `Figure8` Fig. 8J `LF` `R62` vs `LH` `R68` (`1dpi`): `Sham`/`Veh` `0/23` matches; `BB-Cl` (`AT:BB`, `9/9`) & `DMM` (`BE:BM`, `9/9`) = **`9/18` bit-identical (`0.000000`) + `9/18` exact `-0.100000` shift** preserving 6 dp. `docProps lastModifiedBy='Zhao Lily'`. |
| *Scientific Reports* 2024 | `10.1038/s41598-024-53788-5` / `PMC10859379` | last | Seed | `MOESM1_ESM.xlsx`, `MOESM2_ESM.xlsx` | 0 | **L1** (Priority Investigation) | Re-verified `MOESM1` `Sheet1` (`Supplementary Table 3`): `FTH1L11` HD (`G4:G7`) → `RBM15B` HD (`O5:O8`, `0/+1.00000` shifts); `FTH1L11` IS (`H4,H6:H8`) → `RBM15B` IS (`P4,P6:P8`, `0/-2.00000` shifts). `MOESM2` `docProps lastModifiedBy='Zhao Lily'`. |
| *Frontiers in Public Health* 2024 | `10.3389/fpubh.2024.1343915` / `PMC11169690` | last | **Net-New** | `Data_Sheet_1.xlsx` | 15 | **L2** (Qualified) | Cross-outcome copy-paste/reporting defect in `Table S3`: `MS` (`R68`, `PM2.5-10`, `MR-PRESSO`, `nsnp=12`) and `PD` (`R86`, `PM2.5-10`, `MR-PRESSO`, `nsnp=20`) share `6/6` bit-identical values (`b=0.065490576`, `SE=0.416189098`, `pval=0.876336178`, `OR=1.06768267542455`). Plus `2` duplicate `(Outcome, Exposure, SNP)` rows in `Table S1` (`R370=R371`, `R430=R431`). Alternative explanation: copy-paste/pipeline error (NOT elevated to L1). |

## 4. Calibrated Assessment & Hygiene
- **Shared First-Author Artifact Fingerprint**: Both unretracted L1 seed workbooks (*Sci Rep* 2024 `MOESM2`, modified `2023-12-04`; *Adv Sci* 2025 `s001`, modified `2025-03-31`) carry the identical Excel metadata `lastModifiedBy = 'Zhao Lily'`, corroborating the published first-author link (`Lili Zhao`).
- **Calibrated Forensic Language**: Without lab notebooks, raw instrument exports, or author replies, these findings represent reproducible quantitative anomalies (`L1` = Priority Investigation; `L2` = Qualified secondary reporting defect), not definitive proof of intent.
- **Hygiene**: Verified `0` raw email addresses and `0` server home-directory paths in all synced deliverables. Bulky temporary download folders cleaned on R2.
