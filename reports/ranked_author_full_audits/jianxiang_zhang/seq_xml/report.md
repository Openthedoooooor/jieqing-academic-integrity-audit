# Modality 2 Audit Report — Rank 110: Jianxiang Zhang (`张建祥`)

- **Institution**: Third Military Medical University / Army Medical University (Chongqing), Dept. of Pharmaceutics
- **ORCID**: `0000-0002-0984-2947` | **OpenAlex**: `A5100781833`
- **Seed DOIs**: `10.1038/s41467-022-34878-2` (`PMC9684510`, `corresponding/last`), `10.1038/s41467-025-62248-1` (`PMC12297473`, `corresponding/last`)
- **Modality**: Primer/siRNA/sgRNA BLAST + ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 & Clinical/ML Math

---

## 1. Exact Disambiguated Corpus & Clean Denominators

| Metric | Value | Notes |
|---|---:|---|
| Total disambiguated papers | **146** | EuropePMC + PubMed E-utilities (ORCID `0000-0002-0984-2947` + TMMU/AMU Chongqing); homonyms purged |
| ORCID-verified (EuropePMC) | **100** | OpenAlex paginated API returned HTTP 429; profile (`280` works) & seeds verified |
| OA PMCIDs identified | **57** | Both seed papers confirmed |
| PMC JATS XMLs fetched & audited | **53 / 57** | `4` XMLs unavailable from EuropePMC/NCBI efetch |
| Legal OA ESM files recovered & scanned | **2** | `PMC13870248` `MOESM1_ESM.docx` (17.4 MB) & `PMC11618586` `MOESM1_ESM.pdf` (5.7 MB) |
| Seq-bearing papers / oligos BLASTed | **1 / 80** | `PMC13870248` (*STTT* 2026); **80/80 oligos CLEAN** (`0` wrong-target, `0` NC-hijack, `0` `F==R`) |
| ICLAC v14 XMLs audited (`608` entries) | **53 / 53** | **51 / 53 (96.2%) CLEAN**; **2 verified unretracted `L2` hits** (`1` co-corresponding, `1` middle) |
| Clinical/ML math & `statcheck` XMLs | **53 / 53** | **53 / 53 (100.0%) CLEAN** (`0` `statcheck`, fraction-pct, or CI-bound alerts) |

---

## 2. Verified Findings (Strictly Harmonized as `L2`, Live Crossref/PubMed Checked)

No `L1` oligonucleotide/BLAST errors or statistical reporting errors were detected. Two **unretracted `L2` ICLAC v14 Table-1 misidentified cell line findings** were confirmed:

### 2.1 `PMC6376464` — *Theranostics* (2019) · **Co-Corresponding Author (`5/6`)**
- **DOI**: `10.7150/thno.31485` | **PMID**: `30809298`
- **Title**: *A Synthetic Receptor as a Specific Antidote for Paraquat Poisoning*
- **Authorship**: Jianxiang Zhang is **co-corresponding author (position 5/6, TMMU/AMU)** alongside Ruibing Wang (position 6/6).
- **Finding (`L2`)**: Active wet-lab use (`8` mentions) of **`LO2` (`L-02` / `HL-7702`, ICLAC v14 Table 1, `no_authentic_stock`, HeLa derivative)** obtained from the Cell Bank at the Chinese Academy of Sciences (Shanghai, China) and used as *"normal human hepatic LO2 cells"* in Figure 3C–D cytotoxicity/viability assays.
- **Live Status**: **UNRETRACTED** (Crossref `updated-by: []`; PubMed `Journal Article`, no erratum/corrigendum).

### 2.2 `PMC6063903` — *Nature Communications* (2018) · **Middle Co-Author (`7/9`)**
- **DOI**: `10.1038/s41467-018-05437-5` | **PMID**: `30054483`
- **Title**: *A user-friendly herbicide derived from photo-responsive supramolecular vesicles*
- **Authorship**: Jianxiang Zhang is a **middle co-author (position 7/9)**; corresponding authors are Simon M. Y. Lee (8/9) and Ruibing Wang (9/9).
- **Finding (`L2`)**: Active wet-lab use (`16` mentions) of **`L-02` (`HL-7702`, ICLAC v14 Table 1, `no_authentic_stock`, HeLa derivative)** as *"normal human liver cell line L-02"* in Figure 3a–f cytotoxicity, ROS, and flow-cytometry apoptosis assays.
- **Aggravating Context**: Methods state that *"The normal human liver cell line L-02 and the monkey kidney cell line COS-7 were purchased from ATCC (Shanghai, China), where they were authenticated by DNA fingerprinting, mycoplasma detection, isozyme detection, and cell vitality test."* Authentic L-02 is not carried by ATCC and is known to be HeLa-contaminated.
- **Live Status**: **UNRETRACTED** (Crossref `updated-by: []`; PubMed `Journal Article`, no erratum/corrigendum).

---

## 3. False-Positive Filtering & Coverage Limitations

- **ICLAC v14 FP clearance**: `34/36` raw mentions were cleared as benign FPs, including license tokens (`ND-1` from `CC BY-NC-ND 1`), author surnames (`Y. Hei`, `Yamada`, `McCoy`, `Cole`, `Cave`), abbreviations (`AKI`, `DRO`, `T-1`, `YAP`, `YAA`, `CCL13`), and one review-table citation (`KB-3-1` in `PMC7093330`, citing *Vong and Nagasaki, 2016*).
- **BLAST DB scope**: Local RefSeq databases on R1 cover **Human** and **Mouse** (`blastn-short`, `-num_threads 4`). No local Rat RefSeq DB was installed; `0` rat primers were detected.
- **ESM coverage limitation**: `14` additional PMCIDs referenced supplementary `.docx`/`.xlsx` files that did not return valid OA binaries from automated PMC/EuropePMC/Springer endpoints; those files were not audited.
- **Calibrated language**: Both findings document reproducible reagent-identity/ICLAC-v14 discrepancies (strictly harmonized as `L2`, not data fabrication).

---

## 4. Hygiene Verification

- Server home-directory path leaks in deliverables: **`0`**
- Raw email addresses in deliverables: **`0`**
- Bulky temporary downloads (`xmls/`, `esm/`) cleaned from R1 after audit completion.
