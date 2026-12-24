# Modality 2 Audit Report — Rank 125: Tao Wang (`王涛`, Wuhan University of Technology)

- **ORCID**: `0000-0002-5887-534X` | **OpenAlex**: `A5100453558`
- **Confirmed Domain**: Organic Electronics & Photovoltaics (Organic & Perovskite Solar Cells, Polymer Materials)
- **Seed Papers**:
  - `10.1038/s41467-023-42071-2` (`PMC10562425`, PMID `37813902`, *Nature Communications*, 2023) — Live notices: **0**
  - `10.1038/s41467-024-51359-w` (`PMC11316771`, PMID `39127750`, *Nature Communications*, 2024) — Live notices: **0**

## 1. Extreme Homonym Firewall

`Tao Wang` is one of the highest-frequency names in China; even OpenAlex `A5100453558` (`works_count=560`) contains multi-institution conflation. No unfiltered name query was used.

| Stage | Count |
|---|---:|
| EuropePMC `AUTHORID:"0000-0002-5887-534X"` | **51** |
| EuropePMC `(AUTH:"Tao Wang" OR AUTH:"Wang T") AND AFF:"Wuhan University of Technology"` | **131** |
| Unique candidates screened | **147** |
| **Rejected homonyms** | **89** (`87` initial/non-WHUT, `1` microbial ecology, `1` non-target domain) |
| **Accepted clean corpus** | **58** (`51` ORCID-anchored, `5` exact name + WHUT + domain, `2` exact name + WHUT + seed co-author + domain) |
| Accepted with PMCID (full-text OA XML downloaded) | **12 / 12** |

## 2. Live Retraction / Correction Notice Checks

- **PubMed EFetch XML**: **58 / 58** checked, **0** flagged (`Retracted Publication` / `Expression of Concern` / `Erratum`).
- **Crossref REST API**: **58 / 58** checked (`0` errors), **0** `update-to` / `updated-by` / retraction notices.

## 3. Materials/Photovoltaics-Safe Full-Text XML Audit (`n = 12` OA PMC JATS XMLs)

Note: AWS S3 `pmc-oa-opendata` returned `404` on unversioned paths for these 12 PMCIDs; all **12 / 12** legal OA JATS XMLs were retrieved via **EuropePMC `fullTextXML`** (11) and **NCBI PMC EFetch** (1, `PMC8748545`).

| Check | Result |
|---|---|
| **ICLAC v14** (`608` records, `866` names `len>=3`) | **0** verified mammalian cell-culture hits (**19** non-bio/materials false-positive strings suppressed: `mixture` ×7, `hybrid` ×7, `MDS` ×2, `Parks` ×2, `Hybrid` ×1) |
| **Nucleic acid oligo / primer scan** | **0** genuine biomedical oligos (`blastn-short` not triggered; `0` non-bio ACGT strings) |
| **APA / NHST `statcheck`** | **0** statistical test strings found (`0` raw `p`-value mentions; consistent with physical chemistry/PV domain) |
| **PV Table Math (`Voc × Jsc × FF / 100` vs `PCE`)** | **23** table rows audited across `<table-wrap>` XMLs; **22 / 23** agree within `<=0.3` percentage points; **1** minor control-row discrepancy (`>0.5 pp`, `0 >1.0 pp`) |
| **Data Availability Statements** | **3 / 12** papers include an explicit XML Data Availability section (`PMC10562425`, `PMC11316771`, `PMC8748545`) |

### Minor Reporting Discrepancy Noted (`0%` Overclaiming)

- **`PMC7610334`** (*Advanced Science*, 2020, `10.1002/advs.202000421`), **Table 1, Row 1 (`100 °C` control ZnO ETM device)**:
  - Reported: `Voc = 1.08 V`, `Jsc = 11.14 mA cm⁻²`, `FF = 43.1%`, `PCEmax = 5.91%`, `PCEave = 4.85 ± 1.05%`.
  - Computed `Voc × Jsc × FF / 100`: **`5.19%`** (absolute difference **`+0.72` percentage points** vs reported `PCEmax = 5.91%`).
  - Rows 2–4 (`130`, `150`, `200 °C`) all match within **`≤0.04` pp** (`15.28%` vs `15.32%`, `16.84%` vs `16.84%`, `13.81%` vs `13.84%`).
  - **Fair assessment**: Consistent with a single-digit typographical error (e.g., `FF = 49.1%` reproduces `5.91%`) or non-matching scan values in the non-champion control row; **not** evidence of systematic manipulation.

## 4. Overall Modality 2 Verdict

**CLEAN / NO SUBSTANTIVE INTEGRITY ISSUES FOUND** across 58 live-checked clean-corpus papers and 12 audited OA PMC JATS XMLs (1 minor single-row arithmetic/typographical discrepancy documented in `PMC7610334` Table 1).
