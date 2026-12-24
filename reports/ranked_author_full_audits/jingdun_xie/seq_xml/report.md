# Modality 2 Forensic Audit Report — Rank 112: Jingdun Xie (`谢敬敦`)

- **Institution**: Department of Anesthesiology, Sun Yat-sen University Cancer Center (SYSUCC)
- **ORCID**: `0000-0002-3820-8435` | **OpenAlex**: `A5077405152`
- **Seed DOIs**: `10.1038/s41467-026-72932-5` (`PMC13376396`, *Nat Commun* 2026, `corresponding_last`); `10.1172/jci174847` (`PMC10940092`, *J Clin Invest* 2024, `corresponding_last`)
- **Modality**: Primer/siRNA/sgRNA BLAST + ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 & Clinical/ML Math

---

## 1. Corpus Disambiguation (Zero Homonym Leakage)

| Metric | Count |
|---|---:|
| Total verified PubMed papers | **70** |
| Notices excluded | 1 |
| **Non-notice verified papers** | **69** (`2012–2026`) |
| Rejected homonyms / non-matches | **137** |
| Retracted papers | **0** |
| Existing errata (segregated) | **3** (*Commun Biol* 2025, *Cell Rep* 2018, *Mol Pharmacol* 2012) |
| Expressions of Concern | **0** |
| Non-notice papers with PMCID | **53** |
| **Full-text OA JATS XMLs scanned (`<body>` valid)** | **45** (`SYSUCC_China`: 45/45) |
| Roles among scanned XMLs | `corresponding_last`: 16, `co_corresponding`: 5, `first`: 4, `middle`: 20 |

## 2. Exact Clean Denominators & Results

| Check | Denominator | Raw Alerts | Verified Findings | Clean Rate |
|---|---:|---:|---:|---|
| **Inline XML Oligo BLAST** (`human` + `mouse` RefSeq, `blastn-short`) | **10** oligos / **2** papers | 0 | **0 `L1`** | **2/2 (100.0%) CLEAN** (`10/10` 0mm exact on-target) |
| **ESM `.docx/.xlsx` Harvester** (19 XML papers with links) | **0** files downloaded | — | N/A (upstream blocked) | See Note 1 |
| **ICLAC v14 Cell Lines** (`608` entries: 560 T1 + 48 T2) | **45** XML papers | 3 | **1 `L2` (Table 1, middle author)** | **44/45 (97.8%) CLEAN** (`21/21` = 100% of corr/co-corr XMLs CLEAN) |
| **`statcheck` (`t`, `F` tests)** | **48** tests / **40** XMLs w/ p-vals | 1 | **0 `L2`** (`1` `L3` typo) | **45/45 (100.0%) CLEAN** of decision errors |
| **Fraction-Percentage Consistency** | **9** checked | 0 | **0** | **9/9 (100.0%) CLEAN** |
| **OR/HR/RR 95% CI Consistency** | **10** checked | 0 | **0** | **10/10 (100.0%) CLEAN** |

> **Note 1 (ESM Legal-Access Status)**: 19 of the 45 JATS XMLs reference `.docx/.xlsx/.xls/.csv/.zip` supplementary files. During this audit, direct downloads from R1 were blocked upstream by HTTP 503 HTML responses (Springer/BMC CDN), 1.8 KB HTML redirect stubs (`pmc.ncbi.nlm.nih.gov/articles/instance/.../bin/...`), and `ReadTimeout`/`ConnectionError` (`europepmc/.../supplementaryFiles`). All HTML stubs were strictly rejected and **no anti-bot or paywall circumvention was attempted**.

## 3. Verified Finding (`L2` — Middle Co-Author)

- **PMC7646167** (*J Cancer* 2020; DOI `10.7150/jca.46630`; PMID `33193895`) — **Role**: `middle` (3/9)
  - **Issue**: Undisclosed **ICLAC v14 Table 1** misidentified hepatoma cell line **`BEL-7402`** (`ICLAC-00549`, `no_authentic_stock`, contaminant: **`HeLa / HCT 8`**), mentioned **25 times** as one of two primary HCC cell lines.
  - **Disclosure check**: `0` mentions of `short tandem`, `ICLAC`, `misidentif`, `contaminat`, `HeLa`, `HCT`, `authentic`, or `mycoplasma`.
  - **Live Crossref check**: `updated-by: []`, `relation: {}` (**UNRETRACTED**, no erratum/corrigendum).
  - **Verbatim Methods snippet**: *"HepG2 and BEL-7402 hepatocellular carcinoma cells were obtained from the Chinese Type Culture Collection (China)."*

## 4. Cleared False Positives & Informational (`L3`)

1. **PMC10724395** (*Adv Sci* 2023, `corresponding_last`, `10.1002/advs.202303113`) — **FP CLEARED**: Raw ICLAC regex match `'Yamada'` (`ICLAC-00445`) occurred in a reference author surname (*Nishida Y., Yamada Y., ...*), not a cell line.
2. **PMC3459133** (*Int J Cancer* 2013, `middle`, `10.1002/ijc.27649`) — **FP CLEARED**: Raw ICLAC regex match `'NCI'` was a substring prefix of authentic cell line `NCI-H69` in Introduction prose.
3. **PMC11425852** (*Adv Sci* 2024, `middle`, `10.1002/advs.202401855`) — **`L3` INFORMATIONAL TYPO**: `"EPM: hM3Dq, n = 5 mice; t(4) = 00617, p = 0.022."` Apparent typesetting/OCR garble (`00617` for `t(4) ≈ 3.617`, which gives two-tailed `p = 0.022`); not a statistical decision error.

## 5. Hygiene Verification

- Local/server `server-home` path leaks: **0**
- Raw email addresses: **0**
- Live Crossref status checked for verified `L2` finding: **YES**
- Bulky temporary XML/ESM/BLAST files cleaned on R1 after deliverable generation: **YES**
