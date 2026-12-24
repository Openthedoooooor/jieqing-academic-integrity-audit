# Modality 2 Audit Report — Rank 129: Wei-Cai Yang (`杨维才`, IGDB CAS)

- **ORCID**: `0000-0003-0252-7079` | **OpenAlex**: `A5068046498`
- **Seeds**: `10.1038/s41467-025-62067-4` (*Nat Commun* 2025) & `10.1038/s41477-020-0599-1` (*Nature Plants* 2020)
- **Overall Modality 2 Verdict**: **`CLEAN_NO_VERIFIED_MODALITY2_ISSUES` (`0` verified anomalies, `0` false positives)**

## 1. Strict Disambiguation & Corpus Denominators
- **PubMed candidate PMIDs queried** (both `"Yang, Wei-Cai"` and `"Yang, Weicai"` + ORCID + IGDB/TLSLL affiliation): **114**
- **EuropePMC unique records**: **78**
- **Verified kept papers**: **111** (including **6** rescued classic 2005–2013 plant papers lacking PubMed affiliation tags, verified via plant-reproduction co-authors such as Grossniklaus/Rotman/Jianmin Wan; **both** seed DOIs present)
- **Rejected non-IGDB homonyms**: **3**
  - `PMID 34871261` (*Medicine (Baltimore)* 2021 — Anesthesiology, First People's Hospital)
  - `PMID 41829311` (*Polymers (Basel)* 2026 — Water Conservancy / Polyurea)
  - `PMID 43174694` (*Materials (Basel)* 2026 — Water Resources / Asphalt)
- **Kept corpus era split**: `<=2010`: **25** | `2011-2018`: **37** | `2019-2026`: **49**
- **Kept corpus role split**: `senior_last`: **64** | `middle`: **45** | `first`: **2** | `unknown`: **0**

## 2. Live Notice Status (Crossref & PubMed)
- `10.1038/s41467-025-62067-4` (*Nat Commun* 2025): **0** retractions, **0** EOCs, **0** updates (full-text XML `PMC12311136` audited).
- `10.1038/s41477-020-0599-1` (*Nature Plants* 2020): **0** retractions, **0** EOCs, **0** updates (no OA PMC full-text XML available).
- **Corpus PubMed notices**: **0** retractions / **0** EOCs; **2 routine Erratum pairs**:
  - `10.1038/nature16975` (*Nature* 2016) <-> `10.1038/nature17985`
  - `10.1016/j.jgg.2021.10.002` (*J Genet Genomics* 2022) <-> `10.1016/j.jgg.2022.02.015`

## 3. OA Full-Text XML & ESM Audit Coverage
- **Kept papers with PMCID**: **57**
- **Full-text PMC JATS XMLs audited**: **33** (`16` EuropePMC `fullTextXML` + `17` NCBI `efetch db=pmc`)
  - *Era split (audited XMLs)*: `<=2010`: **1** | `2011-2018`: **11** | `2019-2026`: **21**
  - *Role split (audited XMLs)*: `senior_last`: **20** | `middle`: **13**
- **Metadata-only PMC stubs (non-OA full text)**: **20** | **Unavailable**: **4**
- **ESM tables detected**: **42** links; **9** legal OA ESM files downloaded (PLOS `s001–s006` `.xlsx` & `s009–s011` `.docx`), **8** containing parsable tables.

## 4. Plant-Biology-Safe Oligo Audit (`0%` FP)
- **Organism classification across 33 audited XMLs**: `plant`: **31**, `mixed_plant_dominant`: **1** (`PMC13780356`, *Paenibacillus polymyxa* nitrogen fixation), `mammalian`: **1** (`PMC5515870`, 2017 review on 5hmC DNA modification; no oligos).
- **Plant oligos cleanly segregated (NOT BLASTed against human/mouse RefSeq)**: **117**
- **Mammalian oligos sent to BLAST**: **0**
- **Plant same-row `F == R` copy-paste duplicate primers**: **0**
- **Plant homopolymer / garbage oligo strings**: **0**

## 5. ICLAC v14 & Math/`statcheck` Audit (`0%` FP)
- **ICLAC v14 register**: **628** strict entries (`len >= 4`, plant acronym collision blocklist applied) + secondary scan of classic short cell lines (`HEp-2`, `KB`, `WISH`, `L929`, `HeLa`, etc.) requiring strict mammalian wet-lab cell-culture context.
  - **ICLAC v14 verified hits**: **0**
- **Statistical & table math**:
  - Non-APA plant-biology `p`-value expressions detected across XML bodies: **220**
  - APA `statcheck` tests (`t`, `F`, `chi2`): **0** extracted | **0** mismatches
  - Table & body `fraction_pct` (`a/b (xx.x%)`): **0** extracted | **0** mismatches

## 6. Hygiene & Notes
- No heavy analysis was executed locally; all downloads, XML/ESM parsing, and checks ran on R1.
- Bulky temporary `xmls/`, `esm/`, `*.fa`, and `*.tsv` artifacts are removed after syncing the 3 compact deliverables (`summary.json`, `seq_xml_verdicts.json`, `report.md`).
- OpenAlex `works_count=139` includes non-PubMed/Chinese/book-chapter/preprint items outside the PubMed EFetch XML denominator; no anti-bot bypass was used for closed-access publisher PDFs/ESM.
