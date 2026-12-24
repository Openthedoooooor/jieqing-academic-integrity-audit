**[简体中文](../../具体案例/颜标_复旦大学附属眼耳鼻喉科医院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Biao Yan (Eye & ENT Hospital of Fudan University / Affiliated Eye Hospital of Nanjing Medical University): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0002-7338-6413` · **OpenAlex:** `A5058567619` (merged split profiles `A5106574530` and domain-filtered `A5013379188`) · **Verified Institutional Trajectory:** Affiliated Eye Hospital, Nanjing Medical University → Eye & ENT Hospital of Fudan University (Shanghai; State Key Laboratory of Medical Neurobiology; note: OpenAlex also linked some records to Shanghai Jiao Tong University) · **Disambiguated Primary Corpus:** `270` papers (`855` homonyms purged; `2005–2027`; `180` senior/corresponding roles) · **Last Updated:** 2026-12-24

> **At a Glance:** Biao Yan represents a rare **tri-modal convergence** across legally accessible open-access forensics. Once `855` homonym collisions are purged, the disambiguated primary corpus (`n = 270` articles, plus `5` separated notice records) records **`0` retractions**, **`0` Expressions of Concern (EOCs)**, and **`5` unique corrected original papers** (`4` tracked via Crossref/PubMed plus the June 2025 *IOVS* Figure 1B erratum `10.1167/iovs.66.6.26`). Independently across all three forensic modalities, hard anomalies are confirmed: (1) **Source Data Excel OOXML (net-new career-sweep discovery):** **`1/8` (`12.5%`)** audited `.xlsx` papers (`26` workbooks) shows bit-for-bit identical hard-coded floats—in *Nature Biomedical Engineering* 2023 (`10.1038/s41551-023-01137-8`, co-corresponding penultimate author, `<f> = 0`), sheet `Fig.1i Correct rate` duplicates all **`20/20` 17-digit IEEE-754 floats** verbatim between the **UV** and **Green** stimulus blocks across all 3 experimental groups (`Normal`, `Blind+Glass`, `Blind+NW`; $P \ll 10^{-100}$) while **Blue** differs completely; **`7/8` (`87.5%`)** audited `.xlsx` papers are clean (`4/5` senior clean + `3/3` middle clean; `1` earlier paper holds `6` legacy `.xls` files only); (2) **Legal OA Image Forensics (re-verified uncorrected pair):** across **`79` legally harvested OA papers** (`3,256` extracted panels, `33` diffmap plates visually inspected), *MedComm* 2024 (`10.1002/mco2.728`, `PMC11450254`, Fig. 7F **`M3 OE`** overexpression) and *IOVS* 2025 (`10.1167/iovs.66.4.26`, `PMC12005444`, Fig. 2 **`Scr siRNA`** negative control) share an identical EdU/DAPI field of view (SIFT `50/160` inliers, scale `1.89`, rotation `−0.1°`, warped gray correlation **`0.976`**), and the **June 2025 *IOVS* erratum (`10.1167/iovs.66.6.26`) corrected ONLY Figure 1B (`cKIF6` DAPI)—NOT Figure 2 (`Scr siRNA`)**; **`77/79` (`97.5%`)** legal OA papers are free of confirmed duplication (`0` net-new duplications); and (3) **Primer / BLAST & JATS XML Forensics:** across **`72` PMC JATS XMLs** (`210` oligos audited), *Journal of Nanobiotechnology* 2025 (`10.1186/s12951-024-03079-y`, `PMC11756024`, Table 1) contains a confirmed verbatim copy-paste of the **`VEGFA` Reverse primer** into the **`ICAM-1` Forward primer** slot (`CTTGGTGAGGTTTGATCCGC`, `20/20` 0-mm match to human `VEGFA`), with **`0` net-new BLAST hits**, **`0/72` misidentified cell lines (`ICLAC v14`, `100%` clean)**, and **`0/72` closed-form math/statcheck errors (`100%` clean)**.

![Biao Yan Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Career Trajectory & Official Notice Census

Because "Biao Yan" carries substantial homonym density in biomedical databases, disambiguation anchored **ORCID `0000-0002-7338-6413`** and **OpenAlex `A5058567619`**, carefully merging two validated split profiles (`A5106574530` and domain-filtered `A5013379188`) and cross-checking PubMed / Europe PMC records to ensure every metric belongs to the same researcher.

### A. Disambiguation Funnel & Authorship Breakdown

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw unique candidates | `1,130` | Merged OpenAlex + ORCID + PubMed records |
| Purged homonyms | `855` | Non-ophthalmology / non-vision-neuroscience and other-institution homonyms |
| Separated official notice records | `5` | Tracked independently as corrections and errata |
| **True primary career corpus** | **`270`** | Publication span `2005–2027`; all `3/3` baseline reference papers retained |
| — `corresponding_last` | **`118`** | `43.7%` of primary corpus |
| — `co_corresponding` | **`32`** | `11.9%` of primary corpus |
| — `penultimate_co_senior` | **`30`** | `11.1%` of primary corpus (**`180` senior/corresponding roles = `66.7%`**) |
| — `first` | **`9`** | `3.3%` of primary corpus |
| — `middle` | **`70`** | `25.9%` of primary corpus |
| — `unknown` | **`11`** | `4.1%` of primary corpus |

### B. Official Notice Census (`0` Retractions, `0` EOCs, `5` Corrected Original Papers)

Cross-querying `257` DOIs via Crossref, PubMed, and Europe PMC yields **`0` retractions** and **`0` Expressions of Concern (EOCs)**. Combining the `4` unique original papers in `official_notices.csv` (`14` bidirectional metadata records / `5` in-career notice records) with the June 2025 *IOVS* erratum gives **`5` corrected original papers**:

| Year | Journal | Primary DOI | Notice Type & Date | Notice DOI(s) / Scope |
|---|---|---|---|---|
| 2025 | *IOVS* | `10.1167/iovs.66.4.26` | Erratum (`2025-06`) | `10.1167/iovs.66.6.26` (`PMC12155654`, PMID `40478564`) — **corrects ONLY Fig. 1B (`cKIF6` DAPI); does NOT address Fig. 2 (`Scr siRNA`)** |
| 2021 | *Frontiers in Neuroscience* | `10.3389/fnins.2021.617175` | Corrigendum (`2021-07-26`) | `10.3389/fnins.2021.738004` |
| 2016 | *BBRC* | `10.1016/j.bbrc.2016.11.110` | Corrigendum (`2017-12-16`) | `10.1016/j.bbrc.2017.09.160` |
| 2015 | *EMBO Molecular Medicine* | `10.15252/emmm.201505725` | **2 Errata** (`2016-09-01`, `2022-12-07`) | `10.15252/emmm.201606749`, `10.15252/emmm.202216660` |
| 2014 | *Cell Physiol Biochem* | `10.1159/000356654` | Erratum (`2017`) | `10.6084/m9.figshare.5241583` |

---

## 2. Modality I: OA Source Data Excel OOXML Forensics (`1/8` Net-New Discovery; `7/8` Clean)

Among `270` primary papers, **`9`** carry harvested Excel supplementary files: **`8`** with modern `.xlsx` OOXML workbooks (**`26` workbooks** parsed directly at the raw `xl/worksheets/*.xml` `<v>` and `<f>` layer) plus `1` earlier paper (*Mol Biol Rep* 2014, `10.1007/s11033-014-3320-5`) holding `6` legacy `.xls` files only (noted separately outside the `.xlsx` denominator).

### A. Clean Denominators by Authorship Role (`.xlsx`, `n = 8`)

| Role Group | Audited Papers | Confirmed Hard Numeric Anomaly | Audited Clean | Clean Share |
|---|---:|---:|---:|---:|
| **All `.xlsx` Papers** | **`8`** | **`1`** | **`7`** | **`87.5%`** |
| — Senior / Co-corresponding / Penultimate | `5` | `1` | `4` | `80.0%` |
| — Middle co-author | `3` | `0` | `3` | `100.0%` |

### B. Net-New Discovery — `10.1038/s41551-023-01137-8` (*Nature Biomedical Engineering*, 2023)

- **Title:** *Assessment of visual function in blind mice and monkeys with subretinally implanted nanowire arrays as artificial photoreceptors* (captured via merged split OpenAlex profile `A5013379188`).
- **Fair Attribution:** Biao Yan (Eye & ENT Hospital of Fudan University) is **co-corresponding / penultimate author** (co-senior with Jiayi Zhang last).
- **Workbook / Sheet:** `41551_2023_1137_MOESM12_ESM.xlsx` :: `Fig.1i Correct rate` (`xl/worksheets/sheet6.xml`; **formulas `<f> = 0`**, 100% static IEEE-754 floats).
- **Verbatim Proof:** Distinct stimulus-wavelength blocks **UV** (Rows 1–9) and **Green** (Rows 11–19) contain **bit-for-bit identical 17-digit IEEE-754 floats across all `20/20` cells in all 3 experimental groups** (`Normal`, `Blind+Glass`, `Blind+NW`; difference `0.0`, $P \ll 10^{-100}$), whereas **Blue** (Rows 21–29) differs completely:

| Group (`n`) | UV Block Cells | Green Block Cells | Verbatim Identical 17-Digit IEEE-754 Floats |
|---|---|---|---|
| `Normal` (`n = 6`) | `B2:B7` | `B12:B17` | `95.667103546512749`, `93.169202266717633`, `94.917753126618976`, `93.169202266717633`, `92.41995166704767`, `92.41995166704767` |
| `Blind+Glass` (`n = 6`) | `C2:C7` | `C12:C17` | `28.226464138087277`, `23.210697533741786`, `19.102296763528905`, `12.430213186051882`, `9.9771311867326737`, `7.4923063562524126` |
| `Blind+NW` (`n = 8`) | `D2:D9` | `D12:D19` | `88.178191077868746`, `87.424248927681205`, `87.424248927681205`, `82.407983222216842`, `81.579774825539246`, `81.53725141021016`, `77.427652797312035`, `74.935141809600935` |

> **Fairness Note:** Verbatim cross-block duplication can stem either from a copy-paste assembly error when compiling the `Green` Source Data table from `UV` or from duplicated reporting. Independent verification against the published Fig. 1i plotted points and raw laboratory logs is recommended before attributing intent.

### C. Benign Exclusions (`7/8` Audited `.xlsx` Papers Clean)

- **`10.1186/s12967-024-05141-7` (*J Transl Med* 2024, penultimate co-senior):** Feature-selection subsetting (`after ICC+U test` → `modeling`) and PyRadiomics 2-gray-level mathematical identity (`glcmContrast` ≡ `glcmInverseVariance` for $|i-j|=1$) — **cleared**.
- **`10.1186/s13059-026-04177-w` (*Genome Biol* 2026, middle):** Repeated enrichment/odds-ratio/FDR summary rows in Tables S7/S11/S12 — **cleared**.
- **Within `10.1038/s41551-023-01137-8`:** `Fig.1c`/`1d` (`sqrt`/normalized), `Fig.3c` (`SpatialFre` shared x-axis), and `Fig.7i left Hit_rate` (quantized step `~19.063`) — **cleared**.
- Five additional clean `.xlsx` papers with zero candidate anomalies: `10.1186/s12967-018-1522-7`, `10.1038/s41467-025-63746-y`, `10.1038/s41467-026-74768-5`, `10.1038/s41467-024-48972-0`, and `10.1186/s12886-020-01648-x`.

---

## 3. Modality II: Legal OA Image Forensics (`1` Uncorrected Cross-Paper Pair; `77/79` Clean)

Strictly using legal open-access sources (`68` AWS S3 `pmc-oa-opendata` native-figure papers, `6` S3 PDFs, and `5` OpenAlex direct HTTP-200 PDFs; **zero** paywall or anti-bot bypasses), **`79` OA papers** were harvested (`3,256` extracted images: `587` parent figures + `2,669` atomic sub-panels), checked across `71,507` intra-paper pairs and `2,000` cross-paper BoVW/dHash candidates, with **`33` plates visually inspected**.

### A. Confirmed Cross-Paper Image Duplication (Uncorrected)

![Cross-paper EdU/DAPI duplication forensic plate](figures/fig2_cross_paper_edu_dapi_plate.jpg)

| Attribute | Paper A (*MedComm* 2024) | Paper B (*IOVS* 2025) |
|---|---|---|
| DOI / PMCID | `10.1002/mco2.728` / `PMC11450254` | `10.1167/iovs.66.4.26` / `PMC12005444` |
| Figure & Source Asset | Fig. 7F (`MCO2-5-e728-g007.jpg`) | Fig. 2 (`iovs-66-4-26-f002.jpg`) |
| Labeled Condition | **`M3 OE`** (Flag-METTL3 **overexpression**) | **`Scr siRNA`** (**negative control**) |
| Geometric Alignment | High-density SIFT **`50/160` inliers** · scale **`1.89`** · rot **`−0.1°`** · corr **`0.976`** | Pixel-level overlap of every EdU/DAPI nucleus |
| Live Erratum Status | **None** on Crossref / Europe PMC | **June 2025 erratum `10.1167/iovs.66.6.26` corrected ONLY Fig. 1B (`cKIF6` DAPI); Fig. 2 (`Scr siRNA`) remains unpatched** |

- **Visual reading:** In the right-hand **Warped Inferno `|A−B|` difference map**, the entire microscopy field is **pitch-black**, confirming pixel-for-pixel alignment of blue DAPI and magenta EdU+ nuclei across contradictory experimental conditions; bright residuals appear strictly on the mismatched text labels (`M3 OE` vs `Scr siRNA`) and panel borders.

### B. Clean Image Denominator (`77/79 = 97.5%`) & Benign Exclusions

- **Net-new confirmed duplications:** **`0`**.
- **Cleared benign plates:** Benchmark fluorescein fundus angiography (FFA) retinal images reused across three deep-learning microaneurysm detection studies (`PMC10740408` *Bioengineering* 2023, `PMC11220251` *Front Med* 2024, `PMC8770497` *Sci Rep* 2022); a Creative Commons CC BY-NC-ND icon; a dual-contrast OCT B-scan pair (`PMC8238965` Fig. 4); and a spatial-transcriptomics tissue outline showing two marker overlays (`PMC13501727`).

---

## 4. Modality III: Legal OA Primer / BLAST & JATS XML Forensics (`1/72` Re-Verified; `0/72` Cell-Line & Math Errors)

Across **`72` legally fetched PMC JATS XML full texts**, **`210` oligonucleotide sequences** were extracted and audited (`52` from XML bodies and `158` from `8` public supplementary files).

### A. Re-Verified Primer Copy-Paste Error (`1` Paper, `0` Net-New)

- **Paper:** *Journal of Nanobiotechnology* 2025 (`10.1186/s12951-024-03079-y` | `PMC11756024` | PMID `39844301`).
- **Defect:** In `12951_2024_3079_MOESM1_ESM.docx` (**Table 1, Row 4, Col 2**), the declared **`ICAM-1` Forward primer** (`CTTGGTGAGGTTTGATCCGC`) is a **verbatim copy-paste of the `VEGFA` Reverse primer** directly above it.
- **Verification:** Local `blastn-short` confirms a `20/20` (`100.0%`, 0 mismatches, `E = 0.005`) match to human **`VEGFA`** (`NM_001171628.2`), corroborated by online NCBI QBLAST (`refseq_rna`, human `txid9606`, **`RID=JT5AJUA7016`**). The paired reverse primer `TAGACACTTGAGCTCGGGCA` matches human `ICAM1` (`NM_000201.3`) at `100%`.

| Table 1 Gene | Declared Forward Primer (5'-3') | Declared Reverse Primer (3'-5') | Audit Note |
|---|---|---|---|
| `VEGFA` | `GGAGGAGGGCAGAATCATCAC` | **`CTTGGTGAGGTTTGATCCGC`** | Legitimate `VEGFA` primer pair |
| `ANGPT2` | `AACTTTCGGAAGAGCATGGAC` | `CGAGTCATCGTATTCGAGCGG` | Legitimate |
| `ICAM-1` | **`CTTGGTGAGGTTTGATCCGC`** | `TAGACACTTGAGCTCGGGCA` | **Forward primer copied verbatim from `VEGFA` Reverse** |

### B. Clean XML Denominators & Benign Controls

- **`ICLAC v14` misidentified cell lines:** **`0/72` (`100%` clean)**. The single raw hit (`SMMC-7721`, `ICLAC-00554` in `PMC5906557`, `10.1038/s41419-018-0481-5`) appeared **solely in Reference #50** and was not used experimentally.
- **Closed-form math / statcheck:** **`0/72` (`100%` clean)**.
- **Cleared sequence candidates:** tRNA-derived small RNAs (`PMC11167814`, `PMC11721595`), standard scramble siRNA controls, a rat `GAPDH` primer queried against human/mouse RefSeq (`PMC7575816`), genomic Sanger validation primers (`PMC5975579`), and a shared flanking primer for WT/MUT luciferase reporter cloning (`PMC5906557`).

---

## 5. Scope, Fairness & Deliverables

All findings rely exclusively on legally accessible public metadata and open-access files (PubMed, Crossref, OpenAlex, PMC OA S3, and HTTP-200 publisher supplementary files), with zero paywall bypasses, clear authorship-role separation, zero PDFs copied into this dossier, and zero personal contact information.

- **Summary Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Cross-Paper Image Plate:** [fig2_cross_paper_edu_dapi_plate.jpg](figures/fig2_cross_paper_edu_dapi_plate.jpg) (*MedComm* 2024 vs *IOVS* 2025)
- **Chinese Dossier:** [README.md](../../具体案例/颜标_复旦大学附属眼耳鼻喉科医院/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/颜标_复旦大学附属眼耳鼻喉科医院/figures/fig1_career_and_audit_profile.png)
