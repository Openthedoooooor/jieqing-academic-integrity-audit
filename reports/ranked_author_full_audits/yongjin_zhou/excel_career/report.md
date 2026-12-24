# Modality 1 Audit Report — Rank 53: Yongjin J. Zhou (周雍进)

- **Affiliation**: Dalian Institute of Chemical Physics, Chinese Academy of Sciences (DICP, CAS)
- **ORCID**: `0000-0002-2369-3079` | **OpenAlex**: `A5010716351` (158 works, 9,812 citations)
- **Seeds**: `10.1038/s41467-026-72163-8` (co-corresponding, 11/12), `10.1038/s41589-022-01014-6` (last & co-corresponding, 8/8), `10.1038/s42255-022-00601-0` (last & sole corresponding, 4/4)

## 1. Career Disambiguation Summary
- **B.E.**: Jiangnan University (2002–2006)
- **M.E.**: Tianjin University (2006–2008)
- **Ph.D.**: Dalian Institute of Chemical Physics, CAS (2008–2012) — `10` papers tagged `DICP_PhD_or_early`
- **Postdoc**: Chalmers University of Technology (Jens Nielsen group) — `10` papers tagged `Chalmers_Postdoc` (`6` transition 2014–2016)
- **Independent PI**: Professor, DICP CAS (2018–present) — `103` papers tagged `DICP_CAS_PI` (`18` post-2017 unverified affiliation, `8` early/other)
- **Total unified career records**: **`155`** (`153` unique DOIs; ORCID `93`, EuropePMC `87`, PubMed query `177`).

## 2. Official Notices (Crossref Batch + PubMed E-utilities)
- **Crossref batch coverage**: **`147/153`** unique DOIs resolved (6 unresolved are non-Crossref Chinese journal DOIs `10.13345/j.cjb.*`).
- **Retractions**: **`0`** | **Expressions of Concern**: **`0`** | **Corrigenda / Author Corrections**: **`4`**
  1. `10.1038/ncomms2112` (2012, *Nat Commun*, DICP PhD) → Corrigendum `10.1038/ncomms2901` (2013)
  2. `10.1038/ncomms15587` (2017, *Nat Commun*, Chalmers postdoc) → Author Correction `10.1038/ncomms16220` (2018): funding acknowledgement omission (EU Horizon 2020).
  3. `10.1038/s41589-022-01014-6` (2022, *Nat Chem Biol*, DICP PI, **SEED**) → Author Correction `10.1038/s41589-022-01129-w` (2022): `MET6` mislabeled as `EcMET6`, `MET2` reaction arrow reversed, 3 gene sequences + `SeHPAC` source corrected in Supp Data 3, Supp Data 1–7 renumbered.
  4. `10.1038/s41467-026-71681-9` (2026, *Nat Commun*, DICP PI) → Author Correction `10.1038/s41467-026-78589-4` (2026): chemical terminology & scope wording.

## 3. Legal OA Source Data Excel OOXML Forensics
- **Clean Denominators**: **`18`** papers with downloaded OA archives/Excel → **`10`** papers containing `.xlsx`/`.xls` workbooks (**`91`** unique workbooks scanned, **`0`** comments in `xl/comments*.xml`).
- **Paper-level outcome**: **`9/10` (`90.0%`) CLEAN**, **`1/10`** paper with verified reproducible anomalies (`10.1038/s42255-022-00601-0`, *Nature Metabolism* 2022, sole corresponding author Yongjin J. Zhou).

### Verified Findings (`10.1038/s42255-022-00601-0`, *Nature Metabolism* 2022)
1. **`YJZ-01` — `L1` Priority Investigation (Source Data Duplication / Likely Copy-Paste Error)**:
   - **File**: `42255_2022_601_MOESM13_ESM.xlsx`, sheet `d` (`workbook_total_formulas=279`, `sheet_d_formulas=69`).
   - **Evidence**: All **`9/9`** sample rows (`HpFA10-1..3`, `DAS1-1..3`, `DAS2-1..3`) contain **bit-identical 4-dp peak areas** in col `G` (`C16 | Peak area`) and col `I` (`C18-2&C18-1 | Peak area`): `1.2173`, `1.5014`, `0.8926`, `1.4748`, `1.2173`, `1.216`, `2.0247`, `2.3996`, `4.2376`.
   - **Downstream Impact**: Divided by two *different* response factors (`=G/0.186` vs `=I/0.183`) and summed into `Total FFA, mg/L` (`=(F+H+J+L)*D*2`). The duplicated `C18-2&C18-1` term contributes **`46.0%–47.3%`** of reported Total FFA in every row. No other sheet in this paper shows this duplication (`MOESM3` `1e` has distinct `C16` vs `C18-2&C18-1` areas).
   - **Interpretation**: Reproducible column copy-paste duplication error; raw GC-MS chromatograms are required to confirm true `C18-2&C18-1` values and recompute Total FFA.
2. **`YJZ-02` — `L2` Qualified Anomaly (Alternative Explanation Possible)**:
   - **File**: `42255_2022_601_MOESM8_ESM.xlsx`, sheets `6a` & `6b` (`workbook_total_formulas=0`, `target_range_formulas=0`).
   - **Evidence**: **`56/56` (`100.0%`)** non-zero `(Ave, Std)` pairs in sheet `6a` and **`53/54` (`98.1%`)** in sheet `6b` (only `Final` FFA is `13.2490 ± 1.6787`, ratio `0.1267`) satisfy `Std === 0.05000000 × Ave` exactly. Internal control sheet `6c` in the same workbook has **`0/58` (`0.0%`)** at `0.05` (ratios `0.0002–1.0000`).
   - **Caveat**: *Nature Metabolism* 2022 article HTML is paywalled, so the verbatim Fig. 6 caption could not be verified from OA HTML. If the caption discloses an assumed `±5%` error bar for single-bioreactor fed-batch runs, this is merely a mislabeled `Std` header; otherwise it represents hardcoded 5%-of-mean error bars.

### Major Benign False-Positive Traps Verified & Rejected
- `10.1038/s41467-026-71681-9` (`MOESM13`/`MOESM16`): stacked LC-MS/GC-MS plotting offsets (`+1000..+30000`, `slope=1e-5, int=4,8,12...`).
- `10.1038/s41467-026-72163-8` (`Supp Fig. 14`): serial 2-fold dilution grid (`8.0, 4.0, 2.0 mM`).
- `10.1038/s41589-023-01402-6`: kinetic rate slope `-1/72`, `+24 h` time axis, and baseline subtraction.
- `10.1038/s42255-022-00601-0` (`MOESM15` FPKM): `14/14/16` fractional-tail matches across ~4,830 genes match the exact `1/300` uniform random collision null (expected `16.10`).
- `10.1038/s42255-022-00601-0` (`MOESM9` `f`/`g`): `t=0 h` identical baseline replicates with live `=AVERAGE()` and `STDEV=0`.
- `10.1038/s42255-022-00601-0` (`MOESM3/4/7/9/11/13/17`): standard GC-MS response-factor conversions and `DCW = 0.2 × OD` (`6c`).

## 4. Cleanliness & Hygiene
- Zero `/home/` paths in deliverables; emails redacted to `[REDACTED_EMAIL]`.
- Raw downloaded/unpacked archives cleaned up on R2 after verification.
