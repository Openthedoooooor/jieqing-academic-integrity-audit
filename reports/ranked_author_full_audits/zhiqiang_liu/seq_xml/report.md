# Modality 2 Audit Report: Zhiqiang Liu (刘志强, Rank #54)

- **ORCID**: `0000-0002-0677-8097`
- **OpenAlex**: `A5100415088`
- **Affiliation**: Shandong Cancer Hospital and Institute / Tianjin Medical University (prior postdoc: UT MD Anderson Cancer Center, w/ Qing Yi)
- **Compute**: Remote server R1 (`/biotools/blast/bin/blastn -num_threads 4`, local human & mouse transcript BLAST DBs, ICLAC v14 register, live NCBI `nt` QBLAST)

---

## 1. Homonym Disambiguation & Corpus Denominators

Because **Zhiqiang Liu** is an extremely common name, strict disambiguation was enforced:

| Metric | Count |
|---|---:|
| Verified records (`2008–2027`) | **71** (`orcid_exact`: 42; `inst_plus_myeloma_or_coauthor`: 20; `tmu_sch_heme_dept_topic`: 9) |
| Purged homonyms / ambiguous records | **47** (`homonym_unverified`: 38; `homonym_wrong_field`: 5; `purged_tmu_ambiguous_or_other_dept`: 4) |
| Author roles (all 71 verified) | middle: 36, last: 27, first: 8 |
| Unique PMCIDs | **46** |
| JATS XML downloaded | **46 / 46 (100.0%)** (`0` parse errors) |
| Full-body OA XML (`>500` chars) | **40 / 46 (87.0%)** (`2012–2027`; middle: 22, last: 15, first: 3) |
| Meta-only XML | 6 (`PMC10016867`, `PMC3484462`, `PMC3762104`, `PMC4186536`, `PMC7675546`, `PMC8945585`) |
| Direct Springer Nature ESM `.docx/.xlsx` downloaded | 6 (`PMC11108777` ×3, `PMC11782520` ×2, `PMC12302804` ×1) |
| Crossref live notices (`71` DOIs) | 0 retractions, 0 EOCs, **1 corrigendum** (`10.1016/j.canlet.2025.217646`, *Cancer Letters* 2025) |

---

## 2. Primer / siRNA / shRNA / sgRNA BLAST Audit (`L1`)

- **Total oligo entries extracted & audited**: **182** (`86` main-text JATS XML + `96` Springer Nature ESM `.docx`) across **12 unique papers** (`11` XML + `PMC11108777` ESM).
- **Duplicate / orientation checks**: `0` reverse-complement F/R duplicates, `0` cross-paper shared XML sequences.
- **Result**: **`1 / 12` papers verified `L1`** (**`11 / 12` = 91.7% clean**).

### Verified `L1` Finding: `PMC3431299` (*PLoS ONE* 2012, `10.1371/journal.pone.0044121`, PMID `22956998`)
- **Title**: *"Autocrine Sonic hedgehog attenuates inflammation in cerulein-induced acute pancreatitis in mice via upregulation of IL-10."*
- **Fair attribution**: Zhiqiang Liu is a **middle author** (exact ORCID `0000-0002-0677-8097`), not first or corresponding author.
- **Confirmation**: Local human/mouse transcript `blastn` (`-num_threads 4`) **AND** live **NCBI `nt` QBLAST (`RID=JTRXUVSJ016`)** across all 24 primers in Table 1:

| Table 1 Label | Forward Sequence | Reverse Sequence | Actual 100% Match (NCBI `nt` QBLAST `RID=JTRXUVSJ016`) | Verdict |
|---|---|---|---|---|
| `Smo (m)` (87 bp) | `GCAACAAGTATGGGTTGCTG` | `CGCCAGTGAGTTATCAGCTT` | **`DHH` / `Dhh`** (`XM_017019380.2` human & `XM_006520406.5` mouse, 20/20, mm=0) | **L1 Mismatch** |
| `Gli1 (r)` (131 bp) | `GGGACTATGTGCTATGCCAA` | `AGTGCCAAACATGGCAAATA` | **Mouse `Smo`** (`NM_176996.5` / `BC096028.1`, 20/20, mm=0) | **L1 Mismatch** |
| `Gapdh(rodent)` (164 bp) | `TCGGACCACCATTGTGATAG` | `CATTTCCTGCTGTCTGCATT` | **Human `ABCB1` (MDR1 / P-gp)** (`NM_000927.5` / `AF016535.1`, 20/20, mm=0; mouse `Abcb1b` 19/20) | **L1 Mismatch** |
| `Shh(r)` | `AGTGGACATCACCACGTCTG` | `CACCGAGTTCTCTGCTTTCA` | Human `SHH` (`NR_132318.2`, 20/20, mm=0) | Minor species-label typo |
| `Il-10 (r)` | `CCCAGAAATCAAGGAGCATT` | `TCATTCTTCACCTGCTCCAC` | Rat `Il10` (`NM_012854.2`, 20/20, mm=0) | On-target ✅ |

All remaining 7 primer pairs in `PMC3431299` Table 1 (`Shh(m)`, `Dhh(m)`, `Dhh(r)`, `Ihh(m)`, `Ihh(r)`, `Ptch1(m)`, `Ptch2(m)`) are 100% on-target.

### Clean Oligo Papers (`11 / 12`)
All extracted oligos in `PMC11015237`, `PMC11108777` (96 ESM qPCR/shRNA/sgRNA oligos in `41388_2024_3020_MOESM3_ESM.docx`), `PMC11930454`, `PMC3652581`, `PMC3887062`, `PMC5827954`, `PMC5833852`, `PMC6118243`, `PMC7376968`, `PMC8385449`, and `PMC8767114` passed audit without gene-identity mismatch.

---

## 3. ICLAC v14 Table-1 Misidentified Cell Line Scan (`L2`)

- **Papers scanned**: `40` full-body OA XMLs (plus ESM text).
- **Raw automated hits**: `6`.
- **True Table-1 `L2` hits**: **`0 / 40` (100.0% clean)**.
  - `PMC13485896`: `MDS` = *Myelodysplastic syndromes* (disease acronym) & `CMP` = *common myeloid progenitors* (cell-type acronym) -> false positives.
  - `PMC6999853`: `HEK` = `"human embryonic kidney (HEK) 293T cells"` -> authentic HEK293T, false positive.
  - `PMC7884723`: `NCI` = prefix inside `NCI-H929` -> false positive; `NCI-H929` = **Table 2 (`authentic_stock_known`)**, obtained from CAS Cell Bank (Shanghai), NOT Table-1 `L2`.
  - `PMC8989081`: `HEK` = `"HEK‐293T"` (Unicode hyphen `U+2010` bypassed ASCII suffix guard) -> authentic HEK293T, false positive.

---

## 4. Clinical / ML Math (`OR/HR/RR`) & `statcheck`

- **Papers scanned**: `40` full-body OA XMLs.
- **OR/HR/RR CI consistency flags**: **`0`** (`0` instances matched).
- **`statcheck` discrepancies**: **`0`** (`0` instances matched).

---

## 5. Overall Modality-2 Verdict

- **Hard-core `L1` (Seq/Reagent)**: **1** (`PMC3431299`, *PLoS ONE* 2012, **middle author**, 3 pair-level Table 1 primer mislabelings confirmed via live NCBI `nt` QBLAST `RID=JTRXUVSJ016`).
- **Harmonized `L2` (ICLAC v14 Table-1)**: **0**.
- **Minor clerical notes**: **1** (`Shh(r)` species label in `PMC3431299`).
- **Clean OA full-body XMLs**: **39 / 40 (97.5%)**.
