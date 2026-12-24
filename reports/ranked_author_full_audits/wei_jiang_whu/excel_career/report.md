# Modality 1 Audit Report — Rank 126: Wei Jiang (蒋卫)

- **ORCID**: `0000-0002-6463-7356` | **OpenAlex**: `A5100698474`
- **Verified Official CJK Name**: **蒋卫** (`Wei Jiang`)
- **Primary Affiliation**: Medical Research Institute / Zhongnan Hospital, **Wuhan University** (2015–present); Institute of Biomedical Innovation, **Nanchang University** (PI, 2025/2026–present)
- **Prior Verified Career Eras** (from ORCID & PubMed XML):
  - Peking University, College of Life Sciences (`B.S.` 2001–2005; `Ph.D.` 2005–2010)
  - HHMI – University of North Carolina at Chapel Hill, Lineberger Comprehensive Cancer Center (`Postdoc` 2011–2012)
  - HHMI – Harvard Medical School, Boston Children's Hospital (`Research Fellow` 2012–2015)

---

## 1. Full-Career Disambiguation & Homonym Firewall

`Wei Jiang` is an ultra-common Chinese name. **Zero unfiltered name queries were run.** Discovery was anchored strictly on ORCID `0000-0002-6463-7356` works (`56` DOIs) plus targeted EuropePMC/PubMed institution/topic queries.

| Metric | Count |
|---|---:|
| Candidate PubMed XML records parsed | **381** |
| Non-matching author XMLs filtered out | 261 |
| Exact `Wei Jiang` / `W. Jiang` homonyms purged | **45** |
| **Verified PubMed records (all)** | **75** |
| — Unique articles / reviews | **73** |
| — PubMed `Published Erratum` notice records | **2** |
| ORCID-only unmatched items (incl. 1 bioRxiv preprint) | 4 |
| Verified papers with PMCID | 46 |
| Year span | **2005–2027** |

**Homonym Rejection Breakdown (`45` purged)**: `EXTERNAL_INST_HOMONYM`: `30`, `TOPIC_OR_ERA_MISMATCH`: `11` (incl. distinct PKU Health Science Center `HBP1` group, BWH surgery, PUMCH ICU, NCC radiation oncology), `INITIAL_ONLY_OR_DIFF_FORENAME:W`: `2`, `NON_BIO_TOPIC_HOMONYM`: `1` (Argonne CHARMM), `WHU_WRONG_DEPT_HOMONYM`: `1`.

**Era Breakdown (`75` verified records)**: `WHU_MRI_2015_2026`: `57`, `PKU_CLS_2005_2010`: `8`, `NCU_IBI_2025_2026`: `5`, `HMS_BCH_HHMI_2012_2015`: `4`, `UNC_HHMI_2011_2012`: `1`.

**Authorship Role Breakdown (`73` articles/reviews)**: `corresponding_last`: `31`, `co_corresponding`: `8`, `first`: `5`, `middle`: `29`.

---

## 2. Official Notices (`PubMed XML` + `Crossref` 75/75 checked, 0 errors)

- **Retractions**: **`0`**
- **Expressions of Concern (EOC)**: **`0`**
- **Errata / Corrigenda**: **`4`** distinct papers:
  1. `PMID 29175458` | `10.1016/j.canlet.2017.11.015` (*Cancer Lett* 2018, `middle`) → Corrigendum `PMID 34785090` / `10.1016/j.canlet.2021.11.013`
  2. `PMID 34214484` | `10.1016/j.stemcr.2021.06.001` (*Stem Cell Rep* 2021, `corresponding_last`) → Erratum `PMID 34525386` / `10.1016/j.stemcr.2021.07.019`
  3. `PMID 35909206` | `10.1186/s13619-022-00125-8` (*Cell Regen* 2022, `corresponding_last`) → Correction `PMID 35995881` / `10.1186/s13619-022-00134-7`
  4. `PMID 40103228` | `10.1093/nar/gkaf181` (*Nucleic Acids Res* 2025, `middle`) → Erratum `PMID 41166446`

---

## 3. Legal OA Source Data Excel OOXML Forensics (AWS S3 `pmc-oa-opendata`)

- **Targets probed**: `50` (all `46` PMCID papers + `4` non-PMCID `10.1038/*` papers)
- **OA papers with Excel workbooks downloaded & unpacked**: **`13` papers / `34` workbooks** (`2` seeds / `4` workbooks + **`11` net-new papers / `30` workbooks**)
- **Transparent Springer CDN skips (`HTTP 503`)**: **`11`** papers (`10.1038/cr.2007.28`, `cr.2009.28`, `cr.2012.119`, `srep35783`, `s41419-018-1109-5`, `s41419-019-1432-5`, `s41586-020-2928-y`, `s41420-022-00867-z`, `s41421-022-00446-7`, `s41589-025-01874-8`, `s41598-025-26956-4`). Zero Cloudflare/CAPTCHA bypasses attempted.

### 3.1 Seed Reproduction (`2/2 = 100%` Digit-for-Digit Verified)

1. **Seed 1 — `10.1038/s41467-022-32295-z` (`PMC9357003`, `PMID 35933409`, *Nat Commun* 2022, `corresponding_last`)** — **`L1 Priority Investigation`**
   - File: `41467_2022_32295_MOESM7_ESM.xlsx` (`37` sheets, `workbook_total_formulas = 0`, `sheet_formulas = 0`, `target_range_formulas = 0`)
   - Sheet `'S4k'` (verbatim headers: `A2='PCGF6'`, `H2='shMYC#1'`, `K2='shMYC#2'`, `A3='NEG'`, `A6='KLF1'`):
     - **`4/6` (`66.7%`)** replicates of `KLF1` (`R6`) equal `NEG` (`R3`) **+ `0.100000000` exactly to 9 decimal places**:
       - `H`: `0.015911689 -> 0.115911689` (`Δ = +0.100000000`)
       - `I`: `0.038434572 -> 0.138434572` (`Δ = +0.100000000`)
       - `K`: `0.034621885 -> 0.134621885` (`Δ = +0.100000000`)
       - `L`: `0.040225910 -> 0.140225910` (`Δ = +0.100000000`)
       - (`J`: `Δ = +0.051968091`; `M`: `Δ = +0.253591629` — partial-group constant-offset decimal-tail lock.)
2. **Seed 2 — `10.1038/s41467-024-54151-y` (`PMC11557932`, `PMID 39532884`, *Nat Commun* 2024, `corresponding_last`)** — **`L1 Priority Investigation`**
   - File: `41467_2024_54151_MOESM4_ESM.xlsx` (`12` sheets, `workbook_total_formulas = 0`, `sheet_formulas = 0`, `target_range_formulas = 0`)
   - Sheet `'Fig.2'` (`A2='Fig.2a'`; `C3='A/A'`, `G3='A/G'`, `K3='G/G'`):
     - **`B7='NKX6-1'` (`C7:N7`) === `B10='INS'` (`C10:N10`) across ALL `12/12` cells** (`8` non-trivial 8-decimal values in `G:N`), **yet hardcoded Mean/SD rows disagree**: `NKX6-1` `G8=0.9425` (`SD=0.09056`), `K8=1.279` (`SD=0.07167`) vs `INS` `G11=1.083` (`SD=0.05491`), `K11=1.272` (`SD=0.09047`) — consistent with post-statistics cell overwrite.
   - Sheet `'Fig.5'` (`A228='Fig.5j'`; `C230='day0'`):
     - `STZ-A/G` (`H230:M230`) === `solvent-A/G` (`U230:Z230`) across all `6/6` mice (`[9.2, 9.1, 9.5, 9.4, 9.7, 8.1]`; `Mean=9.1667`, `SD=0.5645`), while `day3` and subsequent timepoints diverge.
     - *(Note: `Fig.5m/n` `chow-A/A`, `chow-A/G`, `chow-G/G` 0-min overlaps are benign shared baseline readings and are NOT counted as anomalies.)*

### 3.2 Net-New OA Workbooks (`11` papers / `30` workbooks) — **`0` Net-New L1, `0` Net-New L2 (`11/11 = 100.0% CLEAN`)**

All automated naive triage alerts across the 11 net-new papers were verified against raw OOXML and rejected as benign FP traps:
- **`PMC8536677`** (*Cell Death Dis* 2021): `MOESM3` (`workbook_total_formulas = 90`, all benign `=-LOG10(E3)` helpers) & `MOESM4` (`0` formulas) contain DAVID `GOTERM_BP_DIRECT` enrichment tables (identical `Count/Total/Pop Total=16792/Bonferroni=1.0`).
- **`PMC10124006`** (*Genome Biol* 2023): `MOESM6` `Table S4-mass spectrometry data` `J` vs `R` (`R39:R69`, `31/31` equal) repeats known protein molecular weights (`MW` in kDa, e.g., `Q9Y6M1 = 66.081`). Remaining 7 workbooks clean.
- **`PMC12790727`** (*Stem Cell Rep* 2025): `mmc2.xlsx` is a `61,217`-row RNA-seq TPM matrix rounded to `2` decimal places (`0.0` padding & rounding collisions).
- **`PMC13022444`** (*Nat Commun* 2026): `MOESM3` is metabolomics isotopologue data (`0.0` padding). `MOESM5` (`16` Figure Source Data sheets, `workbook_total_formulas = 0`, `1,916` numeric cells) passed strict non-zero exact-clone, sub-block partial offset-tail-lock, and 5-dp midpoint audits with **`0` anomalies**.
- Remaining `7` net-new papers (`PMC7486217`, `PMC8282469`, `PMC8455897`, `PMC9122532`, `PMC9473485`, `PMC12015255`, `PMC13319313`): **`0` anomalies**.

---

## 4. Calibrated Assessment & Privacy Hygiene

- **Summary**: Across `73` unique disambiguated articles/reviews (`2005–2027`, `0` retractions, `0` EOCs, `4` errata/corrigenda) and `13` OA papers / `34` Source Data workbooks, **both seed *Nature Communications* papers (2022 & 2024, `corresponding_last`) reproduce as `L1 Priority Investigation`**, while **all `11` legally accessible net-new OA papers (`30` workbooks, including *Nature Communications* 2026 `PMC13022444`) are `100% CLEAN`**.
- **Privacy**: Zero third-party Excel `docProps/core.xml` usernames, zero raw email addresses, and zero internal server paths appear in any deliverable.
