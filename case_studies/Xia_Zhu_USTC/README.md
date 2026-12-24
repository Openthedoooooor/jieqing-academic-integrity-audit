**[简体中文](../../具体案例/朱霞_中国科学技术大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Xia Zhu (University of Science and Technology of China): Disambiguated Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0001-6732-9570` · **OpenAlex:** `A5021264172` · **Verified Affiliation:** Division of Life Sciences and Medicine / First Affiliated Hospital of USTC, University of Science and Technology of China (Hefei) · **Verified Primary Corpus:** `18` peer-reviewed papers (`2019–2026`; plus `1` preprint and `2` standalone correction notices) · **Shared-Lab Cross-Reference:** [Zhi Zhang (USTC)](../Zhi_Zhang_USTC/README.md) · **Last Updated:** 2026-12-24

> **At a Glance:** Fair evaluation of Xia Zhu rests on **strict homonym purging** and **zero double-counting across a shared laboratory**. First, **`167`** homonyms/non-matches were purged from the career/Excel ledger (**`551`** in the broader XML pull)—explicitly removing FMMU psychology homonyms and same-university **USTC polymer/electrochemistry homonyms**—to isolate **`18`** verified USTC neuroscience primary papers (`2019–2026`). Second, **all `18/18` (`100%`) primary papers and all `3/3` confirmed Source Data Excel anomalies are shared with Batch 2's [Zhi Zhang](../Zhi_Zhang_USTC/README.md)** (zero double-counting), while noting fairly that Xia Zhu holds **publisher-verified corresponding or co-corresponding authorship on all `3/3` flagged Source Data papers** (`2` `corresponding_last`, `1` `co_corresponding`). Official-notice screening found **`0` retractions, `0` expressions of concern, and `3` corrected primary papers**. All other audited modalities are clean: the newly audited non-seed Excel control (*Nat Metab* 2023, `15` `.xlsx` / `82` sheets) was rigorously dismissed as benign monotonic curves quantized to exact integer multiples of `2/3`; **`6/8` PMC JATS XMLs plus `23` real OA *Nature* Portfolio supplements** yielded **`0` BLAST anomalies, `0/6` ICLAC v14 misidentified cell lines (`100%` clean), and `14/14` clean `statcheck` expressions (`0` decision errors)**; and **`5/18` legally harvested OA image papers** (`468` panels, `34/34` plates visually inspected) were **`0/5` (`100.0%` clean)**.

![Xia Zhu Disambiguated Career and Three-Modality Integrity Audit Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Strict Homonym Purge & Authorship Structure

"Xia Zhu" is a high-frequency name spanning neuroscience, psychology, pathology, and chemistry. Because OpenAlex author cluster `A5021264172` conflated `92` works across unrelated institutions (including Sun Yat-sen University, Gansu Agricultural University, Xuzhou Medical College, and Suzhou Municipal Hospital), disambiguation anchored **ORCID `0000-0001-6732-9570`**, USTC Hefei neuroscience affiliation, and co-authorship topology.

### A. Cross-Database Disambiguation Funnel

| Pipeline Scope | Raw Candidates | Purged Homonyms | Verified Result |
|---|---:|---:|---|
| Career & Excel Ledger (ORCID + PubMed + seed DOIs) | `188` | **`167`** | **`21` records:** `18` primary papers + `1` Research Square preprint (`10.21203/rs.3.rs-4473024/v1`) + `2` standalone correction notices |
| Broader XML Pull (ORCID + EuropePMC + PubMed) | `571` | **`551`** | **`20` verified records** (purged `39` FMMU/Xi'an homonyms, `43` ambiguous `X. Zhu` at USTC, and `6` manually verified non-neuroscience homonyms) |

> **Key Homonym Exclusions:**
> - Same-university **USTC polymer chemistry** homonym `10.1021/acsami.2c13339` was manually purged from the career/Excel ledger (included in the `167` purged total).
> - Anhui Medical University pathology (`PMID 36417878`), **USTC electrochemistry/chemistry** (`PMID 42112771`, `42677357`, `43223877`), and FMMU psychology homonyms were strictly purged prior to sequence and image screening.

### B. Authorship Role Breakdown (`n = 18` Primary Papers, `2019–2026`, `18/18` Shared w/ Zhi Zhang)

| Publisher-Verified Role | Count | Share | Flagged Excel Papers |
|---|---:|---:|---:|
| `corresponding_last` | `2` | `11.1%` | **`2`** (`s41467-025-68057-w`, `s41467-025-57050-y`) |
| `co_corresponding` | `1` | `5.6%` | **`1`** (`s42255-022-00688-5`) |
| `first` | `3` | `16.7%` | `0` |
| `middle` | `12` | `66.7%` | `0` (`1` clean control: `s42255-023-00866-z`) |
| **Total** | **`18`** | **`100.0%`** | **`3` (all shared)** |

---

## 2. Official Notices Census (Crossref + PubMed)

Cross-referencing Crossref and PubMed returned **`0` retractions**, **`0` expressions of concern**, and **`3` corrected primary papers**:

| Year | Journal | Primary DOI | Official Notice Type & DOI | Notice Date / PMID |
|---:|---|---|---|---|
| 2023 | *Nature Metabolism* | `10.1038/s42255-023-00866-z` | Author Correction `10.1038/s42255-026-01648-z` | Nov 2026 · PMID `42839107` |
| 2026 | *Cell Reports* | `10.1016/j.celrep.2025.116734` | Erratum `10.1016/j.celrep.2026.117070` | Feb 2026 · PMID `41691625` |
| 2019 | *Nature Neuroscience* | `10.1038/s41593-019-0468-2` | Publisher Correction `10.1038/s41593-019-0522-0` | Nov 2019 · PMID `31576056` |

---

## 3. Modality I: Raw OOXML Source Data Excel Forensics (`3/4` Confirmed; `1/4` Clean Control)

Raw `xl/worksheets/sheet*.xml` payloads were parsed directly across **`4` OA Source Data papers**, **`32` valid `.xlsx` workbooks**, and **`210` sheets**. One supplementary file (`10.1016/j.celrep.2019.11.003`, `NIHMS1068444-supplement-Supplemental_Table_S1.xlsx`) returned a non-ZIP payload and is excluded from the clean denominator.

### A. Stratified Denominators

| Stratum | Audited | Confirmed High-Priority | Clean Control (Benign Cleared) |
|---|---:|---:|---:|
| **Shared w/ Zhi Zhang** | `4` | **`3`** | `1` |
| **Independent of Zhi Zhang** | `0` | `0` | `0` |
| **Corresponding / Co-corresponding** | `3` | **`3`** | `0` |
| **Middle (non-corresponding)** | `1` | `0` | **`1`** |

### B. Paper-by-Paper Raw OOXML Verdicts

1. **`10.1038/s41467-025-68057-w`** (*Nature Communications* 2026, `corresponding_last` `14/14`, `1` xlsx / `17` sheets, `<f>=0`) — **Confirmed High-Priority Anomaly (`P < 1e-30`, shared w/ Zhi Zhang)**
   - `41467_2025_68057_MOESM7_ESM.xlsx`, sheet `ED Fig. 13` contains **`10` verbatim 6-decimal floats cloned across two blocks**:
     - `mCherry` `C11:C15 == C18:C22`: `0.773331, 0.786771, 0.735212, 0.763064, 0.770349`
     - `hM4Di-mCherry` `D11:D15 == D18:D22`: `0.841829, 0.744789, 0.836679, 0.733613, 0.781161`
2. **`10.1038/s41467-025-57050-y`** (*Nature Communications* 2025, `corresponding_last` `12/12`, `1` xlsx / `16` sheets, `<f>=0`) — **Confirmed High-Priority Anomaly (`P < 1e-40`, shared w/ Zhi Zhang)**
   - `41467_2025_57050_MOESM14_ESM.xlsx` shows two **exact constant additive offsets** and two **exact block copies**:
     - **Constant offset `+2.57` (`8/8` pairs):** `Supplementary Figure 1` `S33:S40` (`42.34, 33.70, 25.89, 29.86, 36.92, 30.33, 40.12, 38.34`) `+ 2.57 ==` `Supplementary Figure 2` `S20:S27` (`44.91, 36.27, 28.46, 32.43, 39.49, 32.90, 42.69, 40.91`)
     - **Constant offset `+0.85` (`8/8` pairs):** `Supplementary Figure 1` `X19:X26` (`18.24, 17.13, 15.93, 17.65, 16.43, 15.48, 18.23, 16.58`) `+ 0.85 ==` `Supplementary Figure 2` `X6:X13` (`19.09, 17.98, 16.78, 18.50, 17.28, 16.33, 19.08, 17.43`)
     - **Exact block copies (`8/8` pairs each):** `Fig.1` `AH17:AH24 == AI17:AI24` (`0, 0.333333, 0.666667, 0, 1, 0.333333, 0.333333, 0.333333`); `Supplementary Figure 1` `O6:O13 == Supplementary Figure 3` `W19:W26` (`40.66, 40.55, 32.36, 30.55, 28.12, 38.58, 40.18, 38.52`)
3. **`10.1038/s42255-022-00688-5`** (*Nature Metabolism* 2022, `co_corresponding` `10/11`, `15` xlsx / `95` sheets, `<f>=0` in affected sheets) — **Confirmed High-Priority Anomaly (`P < 1e-40`, shared w/ Zhi Zhang)**
   - `42255_2022_688_MOESM7_ESM.xlsx`, sheet `Fig. 2b`: `E4:E17 == Q4:Q17` (**`14/14` consecutive floats cloned** across 12 columns: `7.613333, 9.283333, 16.86333, 4.21, 3.703333, 8.93, 14.21, 4.716667, 3.96, 14.93, 4, 10.46667, 9.036667, 1.223333`)
   - `42255_2022_688_MOESM19_ESM.xlsx`, sheet `E Fig. 10c`: `H6:H11 == M3:M8` (**`6/6` 6-decimal floats cloned**: `4.71, 3.496667, 1.686667, 1.686667, 1.766667, 3.286667`)
4. **`10.1038/s42255-023-00866-z`** (*Nature Metabolism* 2023, `middle` `2/14`, `15` xlsx / `82` sheets, `<f>=0`) — **Clean Non-Seed Control (Benign Dismissal; `0` New Anomalies)**
   - Both automated 5-cell matches (`MOESM12 Fig. 5d AD3:AD7 == MOESM19 E Fig. 8d S4:S8`: `0, 0.6666667, 6.666667, 12, 14.66667`; `MOESM15 E Fig. 3k J3:J7 == K3:K7`: `0, 4.666667, 16.66667, 26, 32`) are benign monotonic curves quantized to exact integer multiples of `2/3` that diverge immediately afterward. This paper also carries an official Nov 2026 Author Correction (`10.1038/s42255-026-01648-z`).

---

## 4. Modality II: Sequence / XML, Cell Lines & Statistical Consistency (Clean)

Six of eight PMC IDs yielded full JATS XMLs (`PMC12868878`, `PMC11845469`, `PMC11714174`, `PMC10945766`, `PMC7948800`, `PMC7020652`; *Acta Pharmacol Sin* PMCIDs `PMC12644522` and `PMC10310783` were unavailable). In addition, **`23` real OA *Nature* Portfolio supplements** (`861,456` extracted characters) were audited after excluding six `1,817 B` challenge placeholders:

| Check | Denominator | Hits / Errors | Verdict |
|---|---:|---:|---|
| Oligo / primer extraction & BLAST screen | `6` XMLs + `23` OA supps | `0` extracted / **`0` anomalies** | **Clean** (no oligo sequences published in audited OA text/supplements) |
| ICLAC v14 misidentified cell lines (body only) | `560` entries × (`6` XMLs + `23` supps) | **`0/6` (`0` hits)** | **Clean (`100%`)** |
| Closed-form OR / HR / RR 95% CI math | `6` XMLs | `0` reported / `0` alerts | **Clean (N/A)** |
| `statcheck` decision consistency | `14` expressions (`12` XML + `2` supp) | **`0` decision errors** | **Clean (`100%`)** |

---

## 5. Modality III: Legal OA Image Forensics (`0/5`, `100.0%` Clean)

Strictly honoring legal open-access boundaries (`0` paywall or HTTP 403 bypasses), **`5/18`** primary papers yielded legal OA image packages (`S3 pmc-oa-opendata`: `PMC12868878`, `PMC11714174`, `PMC11845469`, `PMC10945766`, `PMC7948800`; **`33` native figures**). The remaining **`13/18` (`72.2%`)** papers lacked legally accessible image packages (paywalled, HTTP 403, or XML-only).

- **Screening scale:** **`468` extracted panels** (`387` atomic sub-panels + `81` embedded PDF rasters; `107` fluorescence-like), **`27,435`** exhaustive intra-paper pairs, **`2,000`** capped cross-paper FLANN-voted pairs (`24,001` raw votes), and **`34/34` Inferno diffmap plates visually inspected** (`2.67 MB`).
- **Outcome:** **`0` confirmed image duplications and `0` confirmed image defects — `5/5` (`100.0%`) visually clean**. All `34` rendered plates were benign: bar-chart axis/star templates (`10`), mouse-brain/slice-recording schematic cartoons (`7`, including reusable cartoon Plate #34), S3-vs-PDF self-matches (`8`), same-figure fluorescence channel splits (`3`), 2×2 immunofluorescence label/grid chrome (`3`), EPM heatmap templates (`2`), and a header-box style match (`1`).

---

## 6. Fair Attribution & Deliverables

- **Shared-Lab Note:** All `18/18` verified primary papers and all `3/3` confirmed Source Data Excel anomalies belong to the shared **Zhi Zhang / Xia Zhu (USTC)** neuroscience cluster (zero double-counting with Batch 2 Zhi Zhang). At the same time, Xia Zhu's publisher-verified corresponding/co-corresponding authorship on all `3/3` flagged Source Data papers is documented transparently.
- **Compliance:** Derived strictly from legally accessible public metadata and open-access files, with no stored PDFs, no rejected benign image plates, no internal operational labels, and no personal contact data.
- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Chinese Dossier:** [README.md](../../具体案例/朱霞_中国科学技术大学/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/朱霞_中国科学技术大学/figures/fig1_career_and_audit_profile.png)
- **Collaborator Cross-Reference:** [Zhi Zhang (USTC)](../Zhi_Zhang_USTC/README.md)
