# Modality 1 Audit Report — Rank 132: Prof. Xiao Yu (`余潇`)

> **Critical Identity Correction (Disambiguation Catch):**
> The prompt tentatively labeled Rank 132 as `Xiao Hong Yu (Guangdong Academy of Medical Sciences / Guangdong Provincial People's Hospital)`. Verification via ORCID `0000-0003-2491-9110`, both seed DOIs, EuropePMC/PubMed XML, and official Southern Medical University (SMU) profiles confirms:
> - **Official Name:** **Xiao Yu (`余潇`)** — *not* `Xiao Hong Yu` / `余晓红` / `于小红` / `肖渝` / `余霄`.
> - **Current Position:** Professor & Chair, Department of Immunology, School of Basic Medical Sciences, **Southern Medical University (SMU)**, Guangzhou, China; joint/collaborative affiliation with **Department of Clinical Laboratory Medicine, Guangdong Provincial People's Hospital / Guangdong Academy of Medical Sciences** (confirmed e.g. in `10.1016/j.ard.2026.11.001`).
> - **Root Cause of OpenAlex Error:** OpenAlex `A5022636146` erroneously merged `Xiao Hong Yu`, `肖渝`, AbbVie, Broad Institute, and agricultural/TCM university homonyms onto ORCID `0000-0003-2491-9110`. All **1,609** homonyms/unrelated candidates were strictly purged.

---

## 1. Career Corpus & Official Notices Summary

| Metric | Value |
|---|---|
| Target ORCID | `0000-0003-2491-9110` |
| OpenAlex ID (contaminated merge) | `A5022636146` |
| Raw Unique Candidates Screened | `1,647` |
| Purged Homonyms / Unrelated Candidates | `1,609` |
| **Verified Career Papers** | **`36`** |
| Year Span | `2016–2026` |
| Career Era Split | SMU PI (`2018–present`): `30`; Houston Methodist (`2012–2017`): `5`; SYSU (`2009–2014`): `1` |
| Authorship Role Split | `corresponding_last`: `17`; `co_corresponding_penult`: `5`; `first`: `3`; `middle`: `11` |
| Open Access / PMCID / `hasSuppl` | `22` OA / `26` PMCID / `22` `hasSuppl` |
| Official Notices (Retraction / EoC / Erratum) | **`0`** (EuropePMC corpus + linked-PMID scan + Crossref live check; 1 transient Crossref 429 on `10.1038/s41467-025-65081-8`) |

### Confirmed Career Timeline
- **2005–2009:** B.S. in Biotechnology, Sun Yat-sen University (`中山大学`).
- **2009–2014:** Ph.D. in Biochemistry & Molecular Biology, Sun Yat-sen University (`中山大学`).
- **2012–2017:** Graduate Research Fellow & Postdoctoral Fellow, Houston Methodist Research Institute / Weill Cornell Medicine.
- **2018–present:** Professor & Chair, Department of Immunology, School of Basic Medical Sciences, Southern Medical University (`南方医科大学`), Guangzhou, China.

---

## 2. Legal OA Source Data Excel OOXML Forensics (`7` Unique Workbooks)

- **Downloaded:** `14` spreadsheet files across both seed papers (`7` unique workbooks after SHA256 deduplication; `7` duplicate URL aliases removed).
- **Coverage Limits (Transparent):** `5` Nature Portfolio articles returned transient `HTTP 503: Backend is unhealthy`; EuropePMC `supplementaryFiles` zip endpoints returned timeouts/empty archives for non-seed PMCIDs. No Cloudflare/CAPTCHA bypass was attempted.
- **Privacy Compliance:** Non-author `docProps/core.xml` creator/lastModifiedBy usernames were stripped and are not printed anywhere.

---

## 3. Seed 1 — `10.1371/journal.pbio.3002961` (*PLoS Biology*, 2025, `PMC11790156`)
**Role:** `corresponding_last` | **Workbook:** `plos_s010.xlsx` (`73,436` bytes, `53` sheets, `workbook_total_formulas = 0`, `target_range_formulas = 0`) | **Verdict:** **L1 Confirmed Manipulation**

### Finding 1A: Exact Constant-Delta Translations (`figure S7I`, 10/10 rows each)
- **`col E (March8-WT+Vangl2)` → `col G (March8-W110A+Vangl2)`**: **10/10 rows (100%)** shifted by exact constant **`+29.3163000000`** (`r = 1.0`, `slope = 1.0000000000000009`, `max_residual = 1.42e-14`).
  - Samples: `14.91344 → 44.22974`; `21.30289 → 50.61919`; `24.08418 → 53.40048`; `16.75510 → 46.07140`.
- **`col D (March8-WT)` → `col F (March8-W110A)`**: **10/10 rows (100%)** shifted by constant **`+17.10118 ± 0.00001`** (`r = 0.9999999999998219`, `max_residual = 4.84e-6`).
  - Samples: `22.99421 → 40.09539`; `33.55560 → 50.65677`; `28.63196 → 45.73314`; `34.98383 → 52.08500`.

### Finding 1B: Extreme Keyboard-Walk Synthetic Decimals (3 sheets, `0` formulas)
- **`Figure 2E`**: `80` decimals, `58` adjacent (`p = 1.98e-16`), `41` ascending (`p = 4.69e-24`). Heavy repetition of `.23`, `.98`, `.09`, `.12`, `.24`, `.34` on `999.xx` / `1000.xx` / `1111.xx` / `1666.xx` / `1777.xx` entries.
- **`Figure 2F`**: `74` decimals, `57` adjacent (`p = 2.99e-18`), `33` ascending (`p = 2.64e-17`). Identical synthetic typing pattern.
- **`Figure S2B`**: `81` decimals, `56` adjacent (`p = 1.88e-14`), `21` ascending (`p = 1.10e-06`). Identical synthetic typing pattern.

### Finding 1C (L2): Single Shared 5-Decimal Tail (`Figure S7D`)
- `F12 = 98.57143` vs `F13 = 88.57143` (exact `-10.00000` difference).

---

## 4. Seed 2 — `10.7554/elife.87935` (*eLife*, 2024, `PMC11398866`)
**Role:** `corresponding_last` | **Workbooks:** `6` unique workbooks (`workbook_total_formulas = 0`, `target_range_formulas = 0` in all `6`) | **Verdict:** **L1 Systematic Cross-Workbook Fabrication (6/6 Workbooks Positive)**

A single 9-value **master fractional-tail template** (`.817523`, `.738841`, `.84387`, `.657641`, `.919404`, `.193257`, `.439545`, `.399246`, `.782645`) was recycled with **hand-edited integer parts** across **multiple panels and separate workbooks** (`Fig 3`, `Fig S3`, `Fig 4`, `Fig 5`):

| Workbook | SHA256 (16) | Sheets | Formulas | Shared 4–8 Dec Tail Groups | Key Verbatim Examples |
|---|---|---|---|---:|---|
| `d0_Figure_1source_data_21.xlsx` | `6f96764e6b2ef752` | `Fig1`, `Fig S1` | `0` | `2` | `G2=0.532796` vs `J2=1.532796` (`+1`); `J4=120.9553`, `K4=133.9553`, `L4=130.9553` (`+13`, `+10`) |
| `elife-87935-fig2-data2-v1.xlsx` | `8f9a107d874a1bc8` | `Fig 2`, `Fig S2` | `0` | `4` | `I2=410.0753` vs `S2=910.0753` (`+500`); `B3=86.2562` vs `L3=286.2562` (`+200`); `B4=54.7481` vs `L4=254.7481` (`+200`); `I4=436.5061` vs `S4=936.5061` (`+500`) |
| `elife-87935-fig3-data2-v1.xlsx` | `482425c3e12ae6d5` | `Fig 3`, `Fig S3` | `0` | `30` | `Fig 3` (21 groups, incl. 8-dec `.37790841`, `.59241733`); `Fig S3` (9 groups across `IKKa`/`IKKb`/`p65`: exact `+230/+260/+270/+430/+460` shifts across 45 cells) |
| `elife-87935-fig4-data2-v1.xlsx` | `cdb7cf1c7c771d0b` | `Fig 4`, `Fig S4` | `0` | `9` | Same `Fig 3`/`Fig S3` master template rounded to 4 decimals (`.8175`, `.7388`, `.8439`, `.6576`, `.9194`, `.1933`, `.4395`, `.3992`) with integer edits |
| `elife-87935-fig5-data2-v1.xlsx` | `80dc8c4c210101a3` | `Fig 5`, `Fig S5` | `0` | `10` | Same template recycled again; `cols C–F` match `Fig 4 cols C–F` verbatim, while `cols H–K` shift integer parts (`283.8175 → 343.8175`, `157.7388 → 357.7388`) |
| `elife-87935-fig7-data3-v1.xlsx` | `a63aefc36d4ed26b` | `Fig 7`, `Fig S6` | `0` | `1` | 7-dec exact shift: `D2=1006.7334975`, `F2=726.7334975` (`-280`), `G2=776.7334975` (`-230`) |

---

## 5. Overall Modality 1 Assessment
Both seed papers (where Prof. Xiao Yu / `余潇` is **`corresponding_last`** author) exhibit **independent, severe, formula-free L1 Source Data manipulation** — constant-delta shifts and keyboard-walk synthetic decimals in *PLoS Biology* (2025), and systematic cross-workbook integer-digit-edit template recycling across **6/6** unique Source Data workbooks in *eLife* (2024). Zero official retractions, expressions of concern, or corrections were found in EuropePMC/PubMed/Crossref as of audit execution.
