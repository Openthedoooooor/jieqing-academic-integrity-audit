# Modality 2 Audit Report — Rank 85: Wei Xiong (熊伟, USTC)

- **Target**: Wei Xiong (熊伟), Division of Life Sciences and Medicine, University of Science and Technology of China (Hefei)
- **ORCID**: `0000-0002-1585-3749` | **OpenAlex**: `A5079895756`
- **Headline Verdict**: **CLEAN** — **0** verified `L1` sequence fabrication hits, **0** verified `L2` ICLAC v14 misidentified cell line hits, **0** `statcheck`/clinical-ML math errors, and **1** minor `L3` primer-tail copy-paste typo in a middle-author paper (`PMC7877555`).

## 1. Corpus Disambiguation & Homonym Guardrail

- Raw candidates retrieved (ORCID + EuropePMC + PubMed): **151**
- Pre-XML disambiguated records: **117** verified, **34** excluded
- Unique OA PMC JATS XMLs fetched: **47**
- XMLs purged after manual author-affiliation/ORCID audit: **24** (purged `Wanxiang Xiong`, `Weixue Xiong`, `Wei-Dong Xiong`, `Wenhui Xiong`, `Wenjuan Xiong`, `Wenqi Xiong`, `Wenli Xiong`, Sun Yat-sen/GMU/Zhongyuan/Anhui Eng Research Center, and USTC chemistry/wafer `Wei Xiong`)
- **Clean Verified Target-Author XMLs Audited**: **23**
- Role distribution: `corresponding_last`: **12**, `co_corresponding`: **4**, `middle`: **6**, `first`: **1**

## 2. Oligo / Primer / shRNA Local BLASTn-short Audit (`-num_threads 4`)

- ESM table/doc files scanned (verified papers): **4**
- Papers with extractable oligos: **6** / **23**
- Unique oligos blasted (human & mouse RefSeq): **61**
- Kind breakdown: `{'genotyping_genomic': 1, 'sirna_shrna': 8, 'rt_qpcr_primer': 42, 'control_synthetic': 5, 'fish_or_labeled_probe': 5}`
- BLAST status breakdown: `{'GENOTYPING_GENOMIC': 1, 'EXACT_HM_MATCH': 53, 'MISMATCH_ONLY_2_3MM': 3, 'NO_HIT_HM_REFSEQ': 2, 'FISH_OR_LABELED_PROBE': 1, 'CONTROL_SYNTHETIC': 1}`
- Same-row `F == R` copy-paste hits: **0**
- **Verified `L1` fabrication hits: 0**
- **Verified `L3` minor reporting typo: 1**
  - **`PMC7877555`** (middle author, *Front Cell Dev Biol* 2020) — `Nppb-R` (`GTGAGGCCTTGGTCCTTCAAGGTCACT`, 27 nt): first 21 nt match mouse `Nppb` (`ENSMUST00000103231`, pos 388–368, minus strand, 100%) pairing cleanly with `Nppb-F` (`CACCGCTGGGAGGTCACT`, pos 247–264, plus strand, 142 bp amplicon). The final 8 nt (`AGGTCACT`) duplicate the 3′-tail of `Nppb-F`, leaving a 6 nt non-templated overhang (`GTCACT`) consistent with an accidental manuscript text copy-paste typo (non-fabrication, `L3`).
- **Other 3 raw candidates (all benign / non-fabrication)**:
  - `PMC11106304` `shTubAR-2` & `shTubAR-3`: target novel lncRNA `TubAR` (absent from protein-coding RefSeq mRNA DB).
  - `PMC11106304` `Tuba1a-F` (`TGGGAGGGTGTCTTGGTATCT`): 3 mm short-DB hit to `Myo3b`; not indicative of fabrication.

## 3. ICLAC v14 Misidentified Cell Line Scan (`L2`)

- Register loaded: **560** Table-1 entries (**683** patterns) + **48** Table-2 entries (**62** patterns)
- Raw keyword alerts: **3** Table-1, **0** Table-2
- **Verified `L2` hits: 0 / 23** (all 3 raw hits are confirmed false positives):
  - `PMC4019963`: `HEK` = shorthand for HEK 293/293T (not `ICLAC-00063` HeLa-contaminated HEK).
  - `PMC8147113`: `HEK` = matched inside `HEK 293T cell transfection and recording`.
  - `PMC9887066`: `CMP` = Common Myeloid Progenitor hematopoietic cells (`Lin-cKit+Sca1-CD34+CD16/32-`), not `ICLAC-00003`.

## 4. Closed-Form Clinical/ML Math & `statcheck`

- Tests scanned: `{'t_tests': 0, 'f_tests': 30, 'r_tests': 0, 'pct_fracs': 0, 'ratio_cis': 0}`
- **Alert papers / verified errors: 0 / 23**

## 5. Verified Audited Corpus (23 PMC XMLs)

| PMCID | Year | Role | Oligos | Title |
|---|---:|---|---:|---|
| PMC10248534 | 2023 | corresponding_last | 1 | The cannabinoid dehydroxylcannabidiol suppresses neuropathic pain by upregulating a spinal glycine receptor-mediated compensation mechanism |
| PMC11106304 | 2024 | co_corresponding | 30 | LncRNA TubAR complexes with TUBB4A and TUBA1A to promote microtubule assembly and maintain myelination |
| PMC11123470 | 2024 | corresponding_last | 0 | From gut microbiota to brain: implications on binge eating disorders |
| PMC11452707 | 2024 | middle | 2 | Hypothalamus-sympathetic-liver axis mediates the early phase of stress-induced hyperglycemia in the male mice |
| PMC11567838 | 2024 | corresponding_last | 0 | Cerebral small vessel injury in mice with damage to ACE2‐expressing cerebral vascular endothelial cells and post COVID‐19 patients |
| PMC11749847 | 2022 | corresponding_last | 0 | Fat shapes fate: unlock the destiny of a cell with single-cell metabolomics |
| PMC11926267 | 2025 | corresponding_last | 0 | Integrative single-cell metabolomics and phenotypic profiling reveals metabolic heterogeneity of cellular oxidation and senescence |
| PMC11938157 | 2025 | co_corresponding | 0 | Single-cell metabolomics profiling of somatosensory neurons in various stages of neuropathic pain |
| PMC12561365 | 2025 | middle | 0 | SENP6 Maintains Mitochondrial Homeostasis by Regulating Mitochondrial Protein Import Through deSUMOylation of TOM40 |
| PMC13276300 | 2026 | corresponding_last | 0 | Multimodal atlas of single neuron metabolic electrophysiological coupling uncovers circadian rewiring |
| PMC4019963 | 2014 | first | 0 | Presynaptic glycine receptors as a potential therapeutic target for hyperekplexia disease |
| PMC5347563 | 2017 | co_corresponding | 0 | Single-neuron identification of chemical constituents, physiological changes, and metabolism using mass spectrometry |
| PMC6715904 | 2019 | corresponding_last | 0 | Human Hyperekplexic Mutations in Glycine Receptors Disinhibit the Brainstem by Hijacking GABAA Receptors |
| PMC6952599 | 2020 | corresponding_last | 0 | The synthetic cannabinoid dehydroxylcannabidiol restores the function of a major GABAA receptor isoform in a cell model of hyperekplexia |
| PMC7225735 | 2020 | middle | 0 | Melatonin alleviates morphine analgesic tolerance in mice by decreasing NLRP3 inflammasome activation |
| PMC7803741 | 2021 | co_corresponding | 0 | Structural basis of GABARAP-mediated GABAA receptor trafficking and functions on GABAergic synaptic transmission |
| PMC7877555 | 2020 | middle | 20 | Effect of Metformin on Cardiac Metabolism and Longevity in Aged Female Mice |
| PMC7905661 | 2021 | corresponding_last | 0 | Simvastatin impairs hippocampal synaptic plasticity and cognitive function in mice |
| PMC8147113 | 2020 | corresponding_last | 0 | Membrane Cholesterol Dependence of Cannabinoid Modulation of Glycine Receptor |
| PMC8294184 | 2021 | middle | 0 | Brain ethanol metabolism by astrocytic ALDH2 drives the behavioural effects of ethanol intoxication |
| PMC8568936 | 2021 | corresponding_last | 0 | A Brainstem reticulotegmental neural ensemble drives acoustic startle reflexes |
| PMC9887066 | 2023 | middle | 2 | EVA1A regulates hematopoietic stem cell regeneration via ER-mitochondria mediated apoptosis |
| PMC9908028 | 2023 | corresponding_last | 6 | Coordinated activity of a central pathway drives associative opioid analgesic tolerance |
