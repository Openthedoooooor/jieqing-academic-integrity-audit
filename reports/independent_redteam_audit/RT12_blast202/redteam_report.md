# RT-12 Hostile Independent Red-Team Re-Audit: All 202 BLAST L1 Papers

> **Compute & Sources**: Executed on **R1** (`Lu-1`, 6 threads) using fresh `blastn-short` (`word_size=7, dust=no`) against `hm_refseq_rna`, full HGNC/MGI synonym tables (`Homo_sapiens`/`Mus_musculus.gene_info.gz`), live NCBI `chrMT` sequences (`NC_012920.1`, `NC_005089.1`, `NC_001665.2`), and live EuropePMC + Crossref + PubMed E-utilities API sweeps across all **202** DOIs in `blast_202.json`.

## 1. Executive Verdict Summary (`n = 202`)

| Standardized RT-12 Verdict | Count | % | Change vs ADV-5/ADV-15 |
|---|---:|---:|---|
| `CONFIRMED_PRIORITY_L1` | **164** | **81.2%** | +6 upgraded from ADV-15 ORANGE (`chrMT`/universal `si-nc`/`TT` overhang), -2 moved to `ALREADY_CORRECTED_OR_EOC`, -1 moved to `NON_MAINLAND_LEAK` |
| `QUALIFIED_L1_ALT_POSSIBLE` | **22** | **10.9%** | -6 upgraded to `CONFIRMED_PRIORITY_L1`, -3 demoted to `DEMOTE_TO_L2` (1-nt indel typos) |
| `DEMOTE_TO_L2` | **3** | **1.5%** | 3 benign 1-nt indel typos on the correct gene (FP-7) |
| `ALREADY_CORRECTED_OR_EOC` | **12** | **5.9%** | **+2 missed corrections caught** (10 prior + 2 new) |
| `NON_MAINLAND_LEAK` | **1** | **0.5%** | **+1 US-led leak caught** (`10.1038/s41467-020-18379-8`; UK DOI leak `10.1016/j.immuni.2019.09.006` also quarantined under `ALREADY_CORRECTED_OR_EOC`) |
| `ALREADY_RETRACTED` | **0** | **0.0%** | 0 retractions confirmed live |
| `RETRACT_CLAIM_FP` | **0** | **0.0%** | **0 pure wrong-gene BLAST FPs**, *however* ADV-5/ADV-15 had major metadata/attribution/script-logic errors documented below |

- **Manifest gap (202 vs 204)**: `blast_202.json` contains **202** papers (48 ADV-5 + 154 ADV-15). Two ADV-5 papers (`10.1038/s41586-025-08656-1` and `10.1186/s12943-019-1079-y`) are absent from `blast_202.json`.
- **60 Empty PMIDs Explained & Resolved**: `adv5_verdicts.csv` and `adv15_verdicts.csv` actually had **0** empty PMIDs; the **60 empty PMIDs** in `blast_202.json` came from the master CSV failing to backfill resolved PMIDs. Live EuropePMC/PubMed API resolved **60 / 60 (100.0%, 0 remaining)**.

## 2. Critical Red-Team Catches (Overclaims, Missed Notices, & Pipeline Bugs)

### A. Hallucinated DOI + UK-Paper Leak + Missed 2025 Erratum (`10.1016/j.immuni.2019.09.006`)
- **`blast_202.json` and ADV-5 #18** stamped `10.1016/j.immuni.2019.09.006` (`PMID 31628053`, `CLEAN`, `PRIORITY_CONFIRMED_MISMATCH`).
- That DOI belongs to a **completely unrelated UK-led *Immunity* 2019 paper**: *"Butyrophilin-like 3 Directly Binds a Human Vγ4+ T Cell Receptor Using a Modality Distinct from Clonally-Restricted Antigen"* (Hayday & Willcox, King's College London / University of Birmingham, UK).
- Root cause: `special_BH9_primers_w2_moesm/special_BH9_summary.json:64` literally guessed `"10.1016/j.immuni.2019.09.006 (confirm via title: ...)"`, and both **ADV-5** and **`impact_grader_S_to_D`** (which gave it S-tier, 183 citations!) blindly carried the UK paper's PMID and citation count forward.
- The **real** Chinese paper (*"Targeting Degradation of the Transcription Factor C/EBPβ Reduces Lung Fibrosis by Restoring Activity of the Ubiquitin-Editing Enzyme A20 in Macrophages"*, CAMS & PUMC, Beijing) is **`10.1016/j.immuni.2019.06.014` (`PMID 31471107`)** — AND it **already has a Published Erratum**: **`10.1016/j.immuni.2025.06.015` (`PMID 40562039`, *Immunity* 2025)**.

### B. Missed TWO Published Corrections (`10.1007/s13238-020-00728-4`)
- **ADV-5 #29** (*Protein & Cell* 2020, `PMID 32504224`, SIRT7) was marked `CLEAN` / `PRIORITY_CONFIRMED_MISMATCH`.
- Live EuropePMC/Crossref API reveals **TWO** published Corrections:
  1. `10.1093/procel/pwad037` (`PMID 37452701`, Jan 2024)
  2. `10.1093/procel/pwaf031` (`PMID 40391739`, May 2025)
- Reclassified to `ALREADY_CORRECTED_OR_EOC`. (The underlying 7-row primer table shift is real, but EuropePMC leaves correction abstracts blank, so publisher full-text check is needed to verify if the primer table was fixed.)

### C. US-Led Corresponding Authorship Leak (`10.1038/s41467-020-18379-8`)
- *Nature Communications* 2020 (*"Intercalated disc protein Xinβ is required for Hippo-YAP signaling in the heart"*) has senior/corresponding authors **Da-Zhi Wang** and **William T. Pu** (**Boston Children's Hospital / Harvard Medical School, USA**), with only a collaborating author (Y. Chen, Qilu Hospital, Shandong University) in Mainland China.
- Reclassified to `NON_MAINLAND_LEAK` (FP-10).

### D. 6 Systematic ADV-15 False Downgrades (Upgraded to `CONFIRMED_PRIORITY_L1`!)
ADV-15's automated script downgraded **6 genuine hard-core defects** to `ORANGE` because it lacked `chrMT`, rat mtDNA, universal `si-nc` recognition, and 3'-`TT` overhang stripping:
1. `10.1038/s41419-026-08809-8` (*Cell Death Dis* 2026): `Human ANT1 (SLC25A4)` → **`Human MT-ND1`** (`+:3434..3453 / -:3490..3509`, 76 bp, 0/0 mm on `NC_012920.1`).
2. `10.1038/s41413-026-00524-6` (*Bone Res* 2026): `mouse mt-Co3` → **`Mouse mt-Atp6`** (`+:8104..8124 / -:8292..8311`, 208 bp, 0/0 mm on `NC_005089.1`).
3. `10.1038/s41467-025-56414-8` (*Nat Commun* 2025): `rat MT-CO2` → **`Rat CYTB`** (`+:14687..14713 / -:14871..14897`, 211 bp, 0/0 mm on `NC_001665.2`).
4. `10.1038/s41467-026-72779-w` (*Nat Commun* 2026): `mouse Tert` (nuclear reference!) → **`Mouse mtDNA D-loop`** (`+:15686..15708 / -:15751..15775`, 90 bp, 0/0 mm on `NC_005089.1`).
5. `10.1038/s41419-025-07562-8` (*Cell Death Dis* 2025): `si-ILF3` (`ACGTGACACGTTCGGAGAATT` / `TTCTCCGAACGTGTCACGTTT`) is verbatim the **universal GenePharma/RiboBio negative control `si-nc` (`UUCUCCGAACGUGUCACGUTT`)** and its exact antisense strand.
6. `10.1038/s41419-021-03671-2` (*Cell Death Dis* 2021): `"control siRNA"` (`GGTTGAATCTGCAAAGCTTTT` / `AAGCTTTGCAGATTCAACCTT`) matches the paper's own headline target gene **`Mouse Elavl1` (HuR)** with 19/19 core identity (the 1–2 mm was only the `3'-TT` overhang). ADV-15 mislabeled it `"NC_no_exact_hit"`.

### E. ADV-15 Script / Report Quality Defects
- **13 empty `declared_target` rows** in `adv15_verdicts.csv`, yet ADV-15 still emitted `RED` with malformed text `"确证错基因扩增：标称，实测..."`.
- **Self-contradicting reason text** on `10.1002/advs.79046`: printed `"确证错基因命中：非同义词0 mm命中无关基因 (F->Human:ROCK1(0 mm) | R->Human:ROCK1(0 mm))"` (real defect is **same `+` strand pair** on `Human ROCK1`).
- **Grass carp genes BLASTed against human/mouse RefSeq**: `10.1186/s40104-025-01224-7` (`nectin`) and `10.1016/j.aninu.2025.03.018` (`CAT`) are genuinely `F==R` identical (defect real), but ADV-15 embarrassingly reported hits to `Mouse:Nkain1 (1/18 mm)` and `Mouse:Pdcd11 (4/20 mm)`.
- **Missed exact reverse-complement pair**: `10.1016/j.omtn.2024.102135` (`OTOF`) has `F == revcomp(R)` (21/21 exact), misclassified by ADV-15 as `NO_AMP_SAME_GENE`.
- **3 benign 1-nt indel typos demoted to `DEMOTE_TO_L2`**: `10.1038/s41467-026-78588-5` (`Rela`), `10.3389/fcell.2025.1621705` (`PAK2`), and `10.15252/emmm.201911002` (`Gapdh`).

## 3. Transition Matrix (`orig_verdict -> rt12_verdict`)

| Transition | Count |
|---|---:|
| `ALREADY_CORRECTED_OR_EOC` → `ALREADY_CORRECTED_OR_EOC` | 10 |
| `PRIORITY_INVESTIGATION` → `ALREADY_CORRECTED_OR_EOC` | 2 |
| `PRIORITY_INVESTIGATION` → `CONFIRMED_PRIORITY_L1` | 158 |
| `PRIORITY_INVESTIGATION` → `NON_MAINLAND_LEAK` | 1 |
| `QUALIFIED_ALTERNATIVE_POSSIBLE` → `CONFIRMED_PRIORITY_L1` | 6 |
| `QUALIFIED_ALTERNATIVE_POSSIBLE` → `DEMOTE_TO_L2` | 3 |
| `QUALIFIED_ALTERNATIVE_POSSIBLE` → `QUALIFIED_L1_ALT_POSSIBLE` | 22 |

## 4. Bottom Line for the Main Report
- The **core BLAST sequence-mismatch signal is genuinely robust** (**0 pure wrong-gene BLAST FPs** across the 202 papers; **164** `CONFIRMED_PRIORITY_L1` + **22** `QUALIFIED_L1_ALT_POSSIBLE` = **186** active unretracted/uncorrected Mainland China-led papers after quarantining **12** corrected papers, **1** US-led leak, and **3** benign 1-nt typos).
- **HOWEVER, ADV-5 & ADV-15's claim of "100% API-locked / spotless 0% error" is FALSE**: we caught a **hallucinated DOI pointing to an unrelated UK paper**, **2 missed published corrections** (including a 2025 *Immunity* Erratum on the real underlying paper), **1 US-led authorship leak**, **60 un-backfilled empty PMIDs** in the master table, **6 false downgrades** from missing `chrMT`/universal `si-nc`/`TT`-overhang logic, **13 empty `declared_target` rows**, and multiple script-text artifacts.
