# Modality 2 Scientific Integrity Audit Report: Hongjie Yao (`姚红杰`, Rank 107)

- **Target**: Hongjie Yao (`姚红杰`) — First Affiliated Hospital of Guangzhou Medical University / Guangzhou National Laboratory (formerly GIBH CAS & NIDDK/NIH)
- **ORCID**: `0000-0003-2144-0147` | **OpenAlex**: `A5051729484`
- **Seed DOIs**: `10.1038/s41392-026-02696-3` (*STTT* 2026, `PMC13179957`), `10.1038/s44318-024-00086-5` (*EMBO J* 2024, `PMC11099042`) — both verified and scanned.
- **Modality**: Modality 2 (Primer/siRNA/sgRNA BLAST + ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 & Clinical/ML Math)
- **Headline Verdict**:
  - **`0` L1 oligonucleotide/BLAST defects** (`1/1` extracted oligo paper **`100.0%` CLEAN**; `11` exact 0-mm mouse RT-qPCR matches, `11` bisulfite/IG-DMR genomic epigenetic primers exempt, `3` classic mouse RT-qPCR primers relaxed-checked with `Oct4-F` matching `Pou5f1` `17/19` bp `100.0%`, `0` wrong-gene / NC-hijack / `F==R` hits).
  - **`1` L2 undisclosed ICLAC v14 Table-1 misidentified cell line** (`HO-8910` / `HO8910`, `ICLAC-00606`, contaminant: `HeLa`, **active wet-lab use in Fig. S4**) in **`PMC11480968`** (*Clin Transl Med* 2024, `10.1002/ctm2.70051`, **middle author** `17/22` — NOT corresponding/last author).
  - **`0` L2 statcheck / fraction-pct / OR-HR-RR CI errors**.
  - **Corresponding / Last-Author & Co-Corresponding Track Record**: **`22/22` (`100.0%`) CLEAN** across all scanned PMC JATS XMLs!

## 1. Corpus Disambiguation & Era / Role Split
- **Total verified records**: `50` (`48` non-notice research/review papers; `2` notices excluded; `15` homonyms rejected).
- **Year range**: `2010-2027` | **Retracted**: `0` | **Existing errata**: `0`.
- **Disambiguation note**: OpenAlex returned `HTTP 429` during execution; disambiguation was anchored strictly on EuropePMC ORCID `AUTHORID:"0000-0003-2144-0147"` (`22` records) + exact name/affiliation + lab-verified initial queries.
- **All non-notice papers (`n = 48`) by era**: `{"Guangzhou_China": 44, "US_China_collab": 2, "NIH_US": 2}`
- **All non-notice papers (`n = 48`) by role**: `{"corresponding_last": 31, "middle": 16, "first": 1}`

## 2. Clean Denominators (Scanned Full-Text XML & OA ESM)
- **PMC JATS XMLs scanned**: **`28 / 30`** (2 unavailable: `PMC3764810` non-OA *JBC* 2013, `PMC2975930` *Genes Dev* 2010 `HTTP 429`).
- **Scanned XML era split**: `{"Guangzhou_China": 26, "US_China_collab": 1, "NIH_US": 1}`
- **Scanned XML role split**: `{"corresponding_last": 21, "co_corresponding": 1, "middle": 6}`
- **Legal OA ESM files scanned**: `8` `.xlsx` files across `2` papers (`PMC11217373`: 7 xlsx; `PMC13179957`: 1 xlsx). *Limitation*: remaining Springer Nature `MOESM` URLs returned transient `HTTP 503 Backend is unhealthy` from Varnish during this run.
- **Clean ICLAC v14 XML denominator**: **`27/28` (`96.4%`) CLEAN** (`100.0%` of `corresponding_last`, `co_corresponding`, `US_China_collab`, and `NIH_US` papers CLEAN).
- **Clean oligo paper denominator**: **`1/1` (`100.0%`) CLEAN**.

## 3. Verified L2 Finding (Strictly Middle-Author Attribution)
| Tier | Modality | Year | Journal | PMID / PMCID | DOI | Role (Pos) | Era | Cell Line (ICLAC v14) | Live Crossref |
|---|---|---|---|---|---|---|---|---|---|
| **L2** | `iclac_v14_xml` | 2024 | Clin Transl Med | `39412213` / `PMC11480968` | `10.1002/ctm2.70051` | `middle` (`17/22`) | `Guangzhou_China` | **`HO-8910`** (`HO8910`, `ICLAC-00606`, `no_authentic_stock`, contaminant: `HeLa`, `6` mentions excl. refs) | `UNRETRACTED, NO ERRATUM` |

- **Disclosure found**: `False` | **STR/ATCC/ICLAC claim in body**: `False`
- **Calibrated attribution**: Harmonized strictly as **`L2`** (never inflated to `L1` fabrication) and attributed strictly to **middle-author** role (`17/22`), NOT corresponding/last author.

## 4. Oligonucleotide / BLAST Verification (Epigenetics-Aware)
- **`PMC5833453`** (*Cell Death Dis* 2018, `10.1038/s41419-017-0234-x`, `corresponding_last` `9/9`, `Guangzhou_China`, live Crossref: **UNRETRACTED, NO ERRATUM**):
  - `11` mouse RT-qPCR primers: **exact `0`-mm RefSeq matches** (`Pou5f1/Oct4-R`, `Nanog-F/R`, `Impact-F/R`, `Snurf-F/R`, `Meg3-F/R`, `Mirg-F/R`).
  - `11` bisulfite-PCR / `IG-DMR` genomic primers (Table 2: `Nanog`, `Snrpn/Snurf`, `IG-DMR`, `Impact`): **chemically C-depleted F / G-depleted R converted genomic DNA** -> strictly exempt (`genomic_epigenetic_exempt`).
  - `3` remaining mouse RT-qPCR primers relaxed-blasted: `Oct4_F` (`GGCTTCAGACTTCGCCTCC`) hits mouse `Pou5f1` (`17/19` bp, `100.0%`, `0` mm); `Sox2_F`/`Sox2_R` have `0` wrong-gene hits across human and mouse RefSeq.
- **`11` inline DNA sequences** across 6 other XML papers relaxed-blasted: matched intended targets (`CTCF`, `Yy1`, `Malat1`, `Art3`, `Cxcl10`) or adapters/non-coding regions (`0` wrong-gene hits).

## 5. Statistical / Math Checks & Hygiene
- `xml_with_p_values=21`, `statcheck_tests_checked=0`, `fraction_pct_checked=1`, `effect_ci_checked=0` — **`0` errors**.
- **Hygiene**: All downloads, XML/ESM parsing, ICLAC v14 scan, and local `blastn-short -num_threads 4` ran strictly on **R1**. `0` local heavy compute, `0` local-path leaks, `0` raw emails in deliverables.
