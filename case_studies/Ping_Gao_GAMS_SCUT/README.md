**[简体中文](../../具体案例/高平_广东省医学科学院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Case Study: Ping Gao (Guangdong Academy of Medical Sciences / SCUT)

> **Scope and Caution**: This dossier compiles independently verifiable findings from public publication records, legal open-access (OA) Source Data Excel workbooks, and PMC full-text JATS XML files. Without access to laboratory notebooks, raw instrument exports, or formal author responses, it offers **neither administrative findings nor moral judgments**—only a transparent, cell-by-cell ledger of public evidence.

| Core Profile Metric | Verified Count |
|---|---|
| **Investigator / ORCID** | Ping Gao · `0000-0002-6930-7989` (OpenAlex `A5047395375`, **homonym-purged**) |
| **Institution & Trajectory** | Medical Research Institute / Guangdong Academy of Medical Sciences / Guangdong Provincial People's Hospital / South China University of Technology (formerly USTC; postdoctoral fellow with Chi V. Dang at Johns Hopkins University) |
| **True Career Denominator** | **91 peer-reviewed papers** (2007–2026; **52** last/corresponding, 36 middle, 3 first [incl. 2 also corr.]) |
| **Official Editorial Notices** | **0 Retractions** · **0 Expressions of Concern** · **3 Corrections** (5 notice records, after purging SCAU homonym notices) |
| **OA Source Data Excel Audit** | **3 / 15** confirmed priority-L1 papers (84 `.xlsx` workbooks) · **1** qualified watch (not L1) · **11 / 15 (73.3%) clean** |
| **Sequence BLAST & XML Audit** | **3 / 10** seq-bearing papers confirmed priority-L1 (10 broken pairs / 20 oligos) · **7 / 10 (70.0%) clean** |
| **ICLAC v14 & Closed-Form Math** | **29 / 29 (100%)** ICLAC v14 clean · **29 / 29 (100%)** closed-form `OR/HR/RR` math clean |
| **Legal OA Image Forensics** | **0 new** unretracted image duplications (`42 / 79` legal OA PDFs, `8,786` sub-panels) · **2 / 2** prior notices blindly recalled |
| **Unique Priority-L1 Papers** | **5 papers** (all corresponding or last-author; **all 5 unretracted and uncorrected**; *Nat Commun* 2024 is dual-modality L1) |

---

## 1. First Safeguard: Separating Two Completely Different People

In any serious integrity audit, the easiest mistake to make is not missing a real anomaly—it is pinning someone else's record on the wrong scholar.

OpenAlex cluster `A5047395375` conflated **~82–89 papers** belonging to an entirely different **Ping Gao at South China Agricultural University (SCAU)** (animal nutrition and skeletal-muscle physiology, porcine/poultry studies), including a retracted *Scientific Reports* 2016 article (`10.1038/srep26802`) and several animal-science corrections. Anyone relying blindly on the raw database profile would have falsely attributed a retraction to the GAMS/SCUT cancer-metabolism researcher.

Cross-checking ORCID, institutional transitions (JHU → USTC → GAMS/SCUT), research topics, and co-author networks resolved the conflation completely:

- **Career & Notice Disambiguation**: From `301` raw OpenAlex and PubMed candidates, `8` notice records were separated and **`202` homonyms** (including `82` SCAU animal-science papers) were purged; `2` early collaborative papers (`10.1128/mcb.00440-07` and `10.1021/jm301191p`) were recovered during false-purge checks, yielding a verified true corpus of **`91` peer-reviewed career papers** (2007–2026).
- **Sequence & XML Disambiguation**: In the independent PMC / EuropePMC harvest, **`293` homonyms** (`192` pass 1 + `101` pass 2) were strictly purged. Zero SCAU papers entered the `29` downloaded JATS XMLs or `18` Springer Nature ESM files.
- **Verified Official Notice Record**: Across all `91` true career papers (`84` PMIDs, `90` DOIs), Ping Gao has **0 retractions, 0 expressions of concern, and 3 corrected papers** (`5` notice records):
  1. *Cancer Cell* 2010 (`10.1016/j.ccr.2010.08.009`, middle author) — Erratum `10.1016/j.ccr.2010.10.011` (Oct 2010).
  2. *Nature Communications* 2017 (`10.1038/ncomms15278`, last & corr.) — Author Correction `10.1038/ncomms16195` (PMID `29600805`, Mar 2018).
  3. *Protein & Cell* 2022 (`10.1007/s13238-022-00906-6`, corr.) — Correction `10.1093/procel/pwaf036` (PMID `40468822`, Jan 2026).

![Ping Gao disambiguated full-career output and multi-modal audit profile](figures/fig1_career_and_audit_profile_en.png)

---

## 2. OA Source Data Excel Forensics (3 / 15 Confirmed L1)

Direct inspection of raw OOXML cells and `<f>` formula nodes across all **`15` legal OA Excel papers (`84` `.xlsx` workbooks)** confirmed **`3` priority-L1 papers**—all three led by Ping Gao as corresponding or last-and-corresponding author. Against those three stand **`11 / 15` (73.3%) clean OA Excel controls** (`5` initially unflagged plus `6` raw alerts cleared as benign) and `1` qualified watch item held short of L1.

### 1. Confirmed Priority-L1 Excel Workbooks (Verbatim OOXML Re-Verification)

| Paper & Year | Role | Workbook & Sheet | Verbatim OOXML Evidence | Notice Status |
|---|---|---|---|---|
| ***Nature Communications* 2024**<br>[`10.1038/s41467-024-45712-2`](https://doi.org/10.1038/s41467-024-45712-2)<br>*(HKDC1 — **Dual-Modality L1**)* | `last_and_corr`<br>(19/19) | `MOESM4` :: `Supplementary Fig. 1a`<br>(`sheet49.xml`, WB `<f>=157`, sheet `<f>=55`) | **55 / 56** glycolysis genes use live `-LOG(D_row,10)` formulas in Col E and exact `D_row == J_row` equivalence. **ONLY Row 26 (title gene `HKDC1`)** breaks the formula (`E26 <f>=None`): `D26 = 0.0393153318970296`, `J26 = 0.0243153318970296` (exact diff **`-0.0150000000000000`**), and hardcoded `E26 = 1.61411979806517` matches `-log10(J26)` rather than `-log10(D26) = 1.405438053701`. | Unretracted, uncorrected |
| ***Nature Chemical Biology* 2024**<br>[`10.1038/s41589-024-01776-1`](https://doi.org/10.1038/s41589-024-01776-1)<br>*(MBD2c)* | `corr`<br>(14/15) | `MOESM12` :: `Sheet1`<br>(`0` `<f>` across all 10 MOESM workbooks) | Fig. 1h Input% displays 14- to 16-decimal tail-preserving edits: `G18 = 1.61916308056378` → `E20 = 0.219163080563789` (exact **`-1.4`**) → `G21 = 0.61916308056378877` (exact **`-1.0`**); `H18 = 1.45324905511828` → `D20 = 0.24532490551182801` (leading `'0.2'` insertion preserving 10 decimal digits) → `H21 = 0.84532490551182826` (exact **`+0.6`**). | Unretracted, uncorrected |
| ***Nature Cancer* 2021**<br>[`10.1038/s43018-021-00299-1`](https://doi.org/10.1038/s43018-021-00299-1)<br>*(ENO1 / IRP1)* | `corr`<br>(19/20) | `MOESM4` :: `Figure 1`<br>(`sheet1.xml`, `<f>=0`) | Fig. 1e RIP-qPCR BioRep 1 contains exact 15-sig-fig clones at `K92:M92 == N92:P92` (`17.892864846895637`, `17.979293839027871`, `17.88167230176478`), paired with exact **`+3.000`** Ct shifts (`8×`) at `N93-K93 = +3.000000000000004`, `O93-L93 = +3.000000000000007`, and `P93-M93 = +2.999999999999975`. Fig. 1i contains **16+ exact 15-sig-fig clones** (`E151:J153` vs `E161:J163`). | Unretracted, uncorrected |

### 2. Qualified Watch Item (Held Out of L1)

- ***Nature Communications* 2023** ([`10.1038/s41467-023-37227-z`](https://doi.org/10.1038/s41467-023-37227-z), corr. `19/20`, `MOESM8 :: Figure 3e`, `<f>=0`): Among 54 relative proteomics intensity cells, two exact 9-decimal duplicates (`H5=I7=-1.329159664`; `F8=G12=-0.241270432`) and one exact `+1.000000000` shift (`H9=-1.477944251` vs `D10=-0.477944251`) appear. Without the raw un-normalized MS matrix to rule out quantized `log2` ratios, this paper is held as a **qualified watch item**, not L1.

### 3. Honest Clean OA Excel Controls (11 / 15, 73.3%)

- **Six raw alerts cleared as benign**: `10.1038/s41589-023-01391-6` (*Nat Chem Biol* 2023; exact `count/176` rational fractions and 30 active formulas), `10.1038/s41590-023-01719-3` (*Nat Immunol* 2024; IEEE-754 representations of 1–4 decimal measurements), `10.1038/s41467-024-51882-w` (*Nat Commun* 2024; IEEE-754 tails and reused reference control), `10.1038/s41467-023-43988-4` (*Nat Commun* 2023; IEEE-754 tails across 25 sheets), `10.1038/s41467-019-13485-8` (*Nat Commun* 2019; proteomics MW duplicates and IEEE-754 tails), and `10.1038/s41419-021-04199-1` (*Cell Death Dis* 2021; uniform `0.9982496198` normalization factor).
- **Five initially unflagged clean papers**: `10.1002/advs.202416590` (*Adv Sci* 2025), `10.1007/s13238-021-00846-7` (*Protein & Cell* 2021), `10.15252/embj.2021108028` (*EMBO J* 2021), `10.15252/embr.202051519` (*EMBO Rep* 2021), and `10.26508/lsa.202402978` (*Life Sci Alliance* 2025).

---

## 3. Sequence BLAST & Full-Text XML Audit (3 / 10 Confirmed L1)

Across **`29` PMC JATS XMLs** and **`18` Springer Nature ESM files**, **`227` unique oligos** (plus **`16` seed PDF oligos**) were re-verified using `blastn-short` against local RefSeq RNA + `chrM` databases (`hg38_rna_chrM`, `mm39_rna_chrM`, `rat_rna_chrM`).

### 1. Confirmed Priority-L1 Sequence Papers (10 Broken Pairs / 20 Oligos, All Unretracted & Uncorrected)

1. ***Nature Communications* 2024** ([`10.1038/s41467-024-45712-2`](https://doi.org/10.1038/s41467-024-45712-2), `PMC10864387`, last & corr. — **Dual-Modality L1**): **8 / 8 broken primer pairs (`16` oligos, `0/0 mm`)** in Supplementary Table 2:

| ID | Claimed Species & Gene | Actual `blastn-short` Target (`0/0 mm`) | Amplicon & Transcript | Pattern |
|---|---|---|---|---|
| S01 | Human `CD40` | **Human `CD40LG`** (ligand, not receptor) | `119 bp` (`NM_000074.3`) | Ligand/receptor swap |
| S02 | Human `MUC1` | **Human `MUC12`** | `141 bp` (`NM_001164462.2`) | Paralog swap |
| S03 | Mouse `Pdcd1lg2` | **Mouse `Cd274`** (PD-L1) | `238 bp` (`XM_030251021.2`) | Copy-paste from `Cd274` |
| S04 | Mouse `Cd276` | **Mouse `Lgals9`** | `105 bp` (`NM_010708.2`) | 4-row mouse table shift (#1) |
| S05 | Mouse `Vtcn1` | **Mouse `Cd276`** | `216 bp` (`NM_133983.5`) | 4-row mouse table shift (#2) |
| S06 | Mouse `Cd133` (`Prom1`) | **Mouse `Vtcn1`** | `186 bp` (`NM_178594.4`) | 4-row mouse table shift (#3) |
| S07 | Mouse `Gpc3` | **Mouse `Prom1`** (`Cd133`) | `117 bp` (`XR_004942456.1`) | 4-row mouse table shift (#4) |
| S08 | Mouse `Muc1` | **Mouse `Muc15`** | `133 bp` (`NM_172979.3`) | Paralog swap |

2. ***The EMBO Journal* 2024** ([`10.1038/s44318-024-00201-6`](https://doi.org/10.1038/s44318-024-00201-6), `PMC11445549`, last & corr.): Human `EPCAM` lists **verbatim identical `F == R`** (`ATAACCTGCTCTGAGCGAGTG`, same strand)—physically incapable of exponential PCR amplification.
3. ***EMBO Reports* 2026** ([`10.1038/s44319-026-00829-x`](https://doi.org/10.1038/s44319-026-00829-x), `PMC13400630`, corr.): Claimed Human **`MVK`** primers (`CCTTTCGGAAGGACATGATCC` / `TCTCCGTGTGTCACTCACCA`) amplify **`PMVK`** (`NM_006556.4`, `122 bp`, **`0/0 mm`**), a distinct downstream enzyme in the mevalonate pathway.

> **Clean XML Arms**: Beyond those 3 seed papers, **zero new L1 sequence errors** were found. All `26 / 26` other raw alerts were acquitted (`20` official HGNC immune-checkpoint aliases, `4` ChIP genomic/promoter primers, `1` on-target `G6PD` inline primer, and `1` on-target `MIRLET7A1HG` cloning primer), yielding **`7 / 10` (70.0%) clean sequence-bearing papers**. Full-text scans across all `29` JATS XMLs returned **`29 / 29` (100%) ICLAC v14 clean** (`5 / 5` raw hits acquitted: `KAT5`, `ACN`, `MDS`, and `HEK 293T`) and **`29 / 29` (100%) closed-form `OR/HR/RR` math clean**.

---

## 4. Full-Career Legal OA Image Forensics (0 New Unretracted Defects)

If Source Data Excel sheets and primer tables test numerical and textual discipline, **image forensics asks a complementary question: across a career's visual record, are there unreported duplications—and can the detector prove it would have caught one if it existed?**

Operating strictly within legal open-access (OA) boundaries (zero paywall, HTTP-403, or restriction bypasses), this arm audited **`42 / 79` legally accessible OA PDFs** from the image-audit disambiguated Ping Gao corpus (`37` paywalled or restricted papers remained outside legal OA scope):

| Image Forensics Metric | Verified Count |
|---|---|
| **Legal OA PDFs downloaded & screened** | **`42 / 79`** (`37` non-OA / restricted papers excluded) |
| **Atomic sub-panels extracted / indexed** | **`8,786` extracted** / **`7,846` indexed** |
| **Candidate pairs screened (CV verification)** | **`25,000` pairs** (`8,241` intra-paper · `16,759` cross-paper) |
| **300-DPI Inferno diffmap plates inspected** | **`22` plates** + **`5` full-page context images** (**100% visually verified**) |
| **New unretracted / uncorrected duplications** | **`0`** (`42 / 42` scanned OA PDFs carry zero new unaddressed defects) |
| **Blind positive-control recalls (prior notices)** | **`2`** (both previously corrected image errors independently rediscovered) |
| **Remaining top visual candidates acquitted** | **`20 / 20`** cleanly rejected (**0.0%** visual false-positive rate) |

### 1. Blind Positive-Control Validation: Both Prior Image Corrections Rediscovered

Without seeding any list of historical corrections into the pipeline, computer-vision screening followed by 4.5× Inferno diffmap and full-page context inspection independently flagged two pixel-identical panels. Cross-checking against PMC and PubMed confirmed that **both are precisely the two image errors already corrected by editorial notices**—providing direct empirical validation of detector sensitivity:

1. ***Protein & Cell* 2022** ([`10.1007/s13238-022-00906-6`](https://doi.org/10.1007/s13238-022-00906-6), `PMC9237198`, co-corresponding `16/17`): **Fig. 4C (left panel), row `Organoid 1T`** displays pixel-identical brightfield images for `CTR Met−` and `CTR Met+` (`Raw-NCC = 0.9056`, `HP-NCC = 0.8527`, `57` inliers), while `Organoid 2T` directly below differs completely. Full-text verification of `PMC12888915` confirmed this is the exact duplication already addressed in *Protein Cell* 2026;17(1):89 ([`10.1093/procel/pwaf036`](https://doi.org/10.1093/procel/pwaf036)).
2. ***Nature Communications* 2017** ([`10.1038/ncomms15278`](https://doi.org/10.1038/ncomms15278), `PMC5424160`, last & corresponding `19/19`): **Fig. 6l vs Fig. 6n** (`Nile Red` / `Merge`) match identically (`Raw-NCC = 0.9708`, `HP-NCC = 0.8976`, `225` inliers). This exact duplication was already fixed by Author Correction *Nat Commun* 2018;9:16195 ([`10.1038/ncomms16195`](https://doi.org/10.1038/ncomms16195), appended as page 15 of the PMC PDF).

*(Note: The third corrected paper, `PMC3078749` — Cancer Cell 2010, `10.1016/j.ccr.2010.08.009` — produced `0` candidate hits.)*

### 2. Acquittal of Remaining Candidates & Additional Homonym Protection

- **20 / 20 remaining candidates acquitted**: Every remaining rendered plate was visually inspected and cleanly rejected: **repeated text, axis, or legend labels (`8`)**, **same-figure multi-channel fluorescence or brightfield overlays (`6`)**, **header-matched but morphologically distinct Western blot strips (`3`)**, **publisher logo or solid bar-chart templates (`2`)**, and a **reused protein-surface graphic in a working-model schematic (`1`)**.
- **Homonym firewall reinforced**: During the image-audit bibliography build, **`118` unrelated homonyms** merged under OpenAlex `A5047395375` were purged—including SCAU animal-nutrition papers, SCUT environment/energy studies, GDPH geriatric respiratory papers, and a **retracted Hindawi paper from USTC emergency medicine** (`10.1155/2022/7687437`, *Cryotherapy plus Flurbiprofen Axetil*), preventing false attribution to cancer-metabolism Ping Gao.

> **Multi-Modal Synthesis**: Taken together, the evidence paints a disciplined and internally consistent picture. Across **42 legally accessible OA PDFs**, Ping Gao's group shows **zero new unretracted or uncorrected image duplications**—only two independently rediscovered prior notices already fixed by journals. The **5 unique priority-L1 papers** meriting further editorial or author verification sit entirely in the **OA Source Data Excel workbooks (`3`) and primer-sequence / XML tables (`3`, with `1` dual-modality overlap)**.

*Scope Limitation: Because `37 / 79` disambiguated career papers are paywalled or otherwise restricted outside legal OA access, the finding of zero new image duplications applies strictly to the **42 legally accessible OA PDFs** examined.*

---

## 5. Sanitized Machine-Readable Tables (Zero PII)

Three de-identified CSV ledgers accompany this dossier (hosted in the sibling Chinese folder to avoid duplicate storage):

- [`career_ledger_91.csv`](../../具体案例/高平_广东省医学科学院/tables/career_ledger_91.csv) — Complete **91-paper** disambiguated career ledger (2007–2026, with DOI/PMID/PMCID, authorship role, OA status, and editorial notice flag).
- [`official_notices_3.csv`](../../具体案例/高平_广东省医学科学院/tables/official_notices_3.csv) — Official notice details for the **3 corrected papers** (5 notice records; 0 retractions, 0 EoCs).
- [`verified_anomalies_and_controls.csv`](../../具体案例/高平_广东省医学科学院/tables/verified_anomalies_and_controls.csv) — Unified ledger of confirmed L1 anomalies, the qualified watch item, and all clean controls with acquittal reasons.
