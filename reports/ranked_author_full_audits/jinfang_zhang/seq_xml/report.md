# Modality 2 Audit Report — Rank 76: Jinfang Zhang (张金方)

- **Institution**: Medical Research Institute, Wuhan University (prior BIDMC / Harvard Medical School postdoc, Wenyi Wei lab)
- **Anchors**: ORCID `0000-0001-8487-6007` | OpenAlex `A5100692119`
- **Modality**: Primer/siRNA/sgRNA `blastn` (`-num_threads 4`) + ESM (`.xlsx/.xls/.docx/.csv/.tsv/.txt`) + PMC JATS XML ICLAC v14 Table-1 & Clinical/ML Math (`statcheck` + closed-form ratio/CI)
- **Headline Verdict**: **`0` Hard-Core L1** | **`1` ICLAC v14 `L2`** (`PMC5777296`, `MDA-MB-435`, BIDMC postdoc era, middle author `4/27`)

---

## 1. Corpus Disambiguation & Homonym Guardrails

- **Unique candidates screened**: `73` (EuropePMC `AUTHORID:"0000-0001-8487-6007"` + WHU/MRI + BIDMC/Wenyi Wei + Bo Zhong/Hong-Bing Shu queries; OpenAlex API returned HTTP 429 during live query).
- **Verified corpus**: **`58`** papers (`WHU_PI`: `22`, `WHU_BIDMC_transition`: `14`, `BIDMC_postdoc`: `22`).
- **Purged homonyms / unanchored**: **`15`** (`13` unanchored ambiguous, `2` mixed-affiliation flagged); **`0`** CUHK orthopedics/stem-cell homonyms leaked.
- **PMC coverage**: **`44`** verified papers with PMCID (`18` `in_epmc_oa`, `26` other PMC) → **`22` full-text JATS XMLs audited** (`22` non-OA/embargoed deposits unavailable via EuropePMC/NCBI `efetch`).
- **Era & role breakdown of the `22` XML-audited papers**:
  - Era: `WHU_PI`: `5` | `WHU_BIDMC_transition`: `3` | `BIDMC_postdoc`: `14`
  - Role: `last_corresponding`: `5` | `first`: `4` | `middle`: `13`
- **ESM files harvested & scanned**: **`17 / 17` (100%)** across `7` papers.

---

## 2. Clean Denominators & Modality Results (0% FP Adjudicated)

| Sub-modality | Denominator | Raw Flags | FP Purged | Verified L1 | Verified L2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Primer/siRNA/sgRNA `blastn` (human `254,065` + mouse `142,361` RefSeq transcripts) | `77` unique oligos / `10` papers | `9` | `9` | **`0`** | `0` |
| ICLAC v14 Table-1 cell lines (`501` strict patterns) | `22` XML papers | `2` | `1` | `0` | **`1`** |
| `statcheck` (`t`/`F`/`χ²`/`r`) | `22` XML papers | `0` | `0` | **`0`** | `0` |
| Closed-form clinical/ML ratio & CI math | `22` XML papers | `0` | `0` | **`0`** | `0` |
| **Total (WHU PI era)** | **`5` XML papers** | — | — | **`0`** | **`0`** |
| **Total (WHU–BIDMC transition)** | **`3` XML papers** | — | — | **`0`** | **`0`** |
| **Total (BIDMC postdoc era)** | **`14` XML papers** | — | — | **`0`** | **`1`** |

---

## 3. Verified `L2` Finding (Non-Fabrication Authentication Notice)

- **`PMC5777296`** | `10.1016/j.molcel.2017.12.024` | *Molecular Cell* (2018)
  - **Era & role**: `BIDMC_postdoc` (Wenyi Wei lab), middle author (`4/27`).
  - **Cell line**: **`MDA-MB-435`** (`ICLAC-00235`, `CVCL_0417`; claimed human breast cancer, contaminating/actual line: **M14 melanoma**).
  - **Excerpt**: `"Human: MDA-MB-435 cells ATCCHTB-129"`.
  - **Classification**: Harmonized strictly as **`L2`** (misidentified cell-line authentication notice; NOT fabrication).

---

## 4. Purged False Positives (100% Documented)

1. **`PMC5754234` (*Nature* 2018, `10.1038/nature25015`) — ICLAC FP**: `"McCoy's 5A (Corning, NY) medium"` is a culture medium, NOT McCoy cells (`ICLAC-00079`).
2. **`PMC10954589` (*Cell Chemical Biology* 2024, `WHU_PI`, `26/26` last/corr) — 6× BLAST FPs**: All 6 RT-qPCR primers (`CDS #1/#2`, `3'UTR` F/R) match intended target human **`CD274` (PD-L1)** at **100.0% identity (20/20 nt)** in opposing `plus`/`minus` orientation.
3. **`PMC6726527` (*Cancer Discovery* 2019, `WHU_PI`, `1/13` first) — 2× BLAST FPs**: `sgPTEN-F` / `sgPTEN-R` match intended target human **`PTEN`** at **100.0% identity (17/17 nt trimmed)**; regex grabbed `NSD2` from the prior sentence.
4. **`PMC7081834` (*Science* 2019, `BIDMC_postdoc`, `4/27` middle) — 1× BLAST FP**: `Primer R2` (`CAGCAGCCACTCGGAACC`) matches study target human **`WWP1`** at **100.0% identity (18/18 nt)**.

---

## 5. Limitations

- `22/44` PMCIDs lacked downloadable full-text XML via EuropePMC/NCBI `efetch` (publisher-embargoed/non-OA deposits).
- OpenAlex returned HTTP 429 during live query; EuropePMC ORCID + affiliation/coauthor queries captured the verified corpus cleanly with `0` CUHK homonym leakage.
- Rat RefSeq DB was not pre-built on R1; `blastn` screened human (`254,065`) and mouse (`142,361`) RefSeq transcripts.
