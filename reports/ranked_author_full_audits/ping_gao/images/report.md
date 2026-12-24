# Full-Career Legal OA Image Forensics Audit — Ping Gao (高平)

- **Target PI**: Ping Gao (高平), Guangdong Academy of Medical Sciences / Guangdong Provincial People's Hospital (GAMS / GDPH), South China University of Technology (SCUT), formerly USTC & Johns Hopkins University (cancer metabolism)
- **Identifiers**: ORCID `0000-0002-6930-7989` | OpenAlex `A5047395375`
- **Audit Date**: 2026-12-24
- **Access Policy**: Strictly legal Open Access only (AWS S3 `pmc-oa-opendata` + direct HTTP-200 OA publisher PDFs; **zero** paywall, 403, CAPTCHA, or Cloudflare bypasses).
- **Compute**: Remote multi-core Linux compute node (max 4 threads, `OMP_NUM_THREADS=1`). Zero PDFs transferred locally.

---

## 1. Executive Summary

| Metric | Count |
|---|---:|
| Raw OpenAlex + EuropePMC candidate works | 197 |
| **Homonyms / unrelated works strictly purged** | **118** |
| **Clean disambiguated Ping Gao career papers (2007–2026)** | **79** |
| Clean papers with PMCID | 50 |
| Retracted clean papers | **0** |
| Clean papers with published Erratum / Correction | **3** |
| **Legal OA PDFs downloaded & screened** | **42 / 79** |
| Atomic sub-panels extracted / indexed | 8,786 / 7,846 |
| Candidate pairs verified (RootSIFT + RANSAC + Bio-HP-NCC) | 25,000 (`intra=8,241`, `cross=16,759`) |
| 300-DPI Inferno diffmap plates rendered & visually inspected | **22** (`3.20 MB` total) + **5** full-page context images |
| **New unretracted `L1` / `L2` image findings** | **0 / 0** |
| **Ground-truth recalls (already-corrected prior notices)** | **2** |
| Benign FP-8 / FP-9 alerts visually rejected | **20** |

> **Bottom Line**: Across **42 legally accessible OA PDFs** (7,846 indexed sub-panels), **zero (`0/42`) new unretracted image-duplication defects** were found. Importantly, our pipeline **independently rediscovered BOTH** of Ping Gao's previously published image-duplication corrections (`PMC9237198` *Protein & Cell* 2022 and `PMC5424160` *Nature Communications* 2017), validating high detection sensitivity while maintaining **0.0% visual false positives**.

---

## 2. Critical Author Disambiguation (118 Homonyms Purged)

OpenAlex author profile `A5047395375` erroneously merges multiple unrelated scientists named "Ping Gao". Manual affiliation and topic auditing purged **118** non-target works, preventing severe false attribution:

1. **Ping Gao — South China Agricultural University (SCAU, Guangzhou)**: Largest homonym cluster (animal nutrition, skeletal muscle, swine/poultry breeding, phytol, stearic acid, lauric acid, CLA, succinate/α-ketoglutarate muscle papers).
2. **Ping Gao — SCUT School of Environment and Energy**: Ozone formation and VOCs.
3. **Ping Gao — GDPH Geriatric Respiratory / Pulmonary & USTC Emergency Medicine**: Including the **retracted** Hindawi paper `10.1155/2022/7687437` (*Cryotherapy plus Flurbiprofen Axetil*), which belongs to a homonym, **not** cancer-metabolism Ping Gao.
4. **Other Homonyms**: Dana-Farber `MAML1`/`MECT1-MAML2` (2002–2006) and Institute of Zoology CAS Beijing `gossypol`/`TRX1` (2007–2010).

All **5** seed DOIs from the author ranking (`10.1038/s41467-024-45712-2`, `10.1038/s41589-024-01776-1`, `10.1038/s43018-021-00299-1`, `10.1038/s44318-024-00201-6`, `10.1038/s44319-026-00829-x`) are preserved (`missing_seeds = []`).

---

## 3. Ground-Truth Recalls (Already-Corrected Notices — NOT New Findings)

Both hits below were flagged automatically by RootSIFT + RANSAC + Bio-HP-NCC, confirmed pixel-identical via 4.5× Inferno diffmap and full-page context inspection, and **verified against live PMC/PubMed correction notices**:

1. **`PMC9237198`** — *Protein & Cell* 2022 (`10.1007/s13238-022-00906-6`, PMID `35217990`; Ping Gao co-corresponding author `16/17`)
   - **Plate**: [cand_21_INTRA_PMC9237198_vs_PMC9237198.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ping_gao/images/plates/cand_21_INTRA_PMC9237198_vs_PMC9237198.jpg) | Context: [ctx_PMC9237198_p8.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ping_gao/images/plates/ctx_PMC9237198_p8.jpg)
   - **Finding**: **Fig. 4C (left panel), row `Organoid 1T`** — `CTR, Met−` and `CTR, Met+` are **pixel-identical** brightfield organoid images (`HP-NCC = 0.8527`, `Raw-NCC = 0.9056`, `57` inliers), while `Organoid 2T` directly below differs completely.
   - **Prior Notice Status**: **Already corrected** by *Protein & Cell* 2026 Jan 1;17(1):89 (`PMC12888915`, `doi: 10.1093/procel/pwaf036`), which states the journal's routine check detected the duplication in Fig. 4C (left panel) and issued the corrected figure while preserving the original version of record. No other panel in `PMC9237198` triggered a match.

2. **`PMC5424160`** — *Nature Communications* 2017 (`10.1038/ncomms15278`, PMID `28474697`; Ping Gao last & corresponding author `19/19`)
   - **Plate**: [cand_06_INTRA_PMC5424160_vs_PMC5424160.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ping_gao/images/plates/cand_06_INTRA_PMC5424160_vs_PMC5424160.jpg) | Context: [ctx_PMC5424160_p10.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ping_gao/images/plates/ctx_PMC5424160_p10.jpg), [ctx_PMC5424160_p15.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ping_gao/images/plates/ctx_PMC5424160_p15.jpg)
   - **Finding**: Exact rediscovery of Fig. 6l vs Fig. 6n `Nile Red` and `Merge` duplication (`HP-NCC = 0.8976`, `Raw-NCC = 0.9708`, `225/228` inliers).
   - **Prior Notice Status**: **Already corrected** by Author Correction *Nat Commun* 2018 Mar 30;9:16195 (`doi: 10.1038/ncomms16195`, appended as page 15 of the PMC PDF).

*(Note: The third erratum paper, `PMC3078749` *Cancer Cell* 2010 `10.1016/j.ccr.2010.08.009`, produced **0** candidate hits.)*

---

## 4. Visual FP-8 / FP-9 Rejections (20/20 Confirmed Benign)

All remaining 20 rendered plates were visually inspected and rejected under strict FP-8 / FP-9 rules:
- **Publisher logo / bar-chart rectangles (`2`)**: `cand_01` (`nature` logo), `cand_02` (solid black vs blue bar-chart columns).
- **Repeated text / axis / legend labels (`8`)**: `cand_03`, `cand_05`, `cand_07`, `cand_09`, `cand_12`, `cand_18`, `cand_19`, `cand_20`.
- **Same-figure single-channel vs Merge / multi-channel (`6`)**: `cand_04` (`PMC12550033` Fig. EV5A `LDHA` vs `LDHB`, confirmed via [ctx_PMC12550033_p27.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ping_gao/images/plates/ctx_PMC12550033_p27.jpg)), `cand_08`, `cand_10`, `cand_13`, `cand_16`, `cand_17`.
- **Header-driven match on distinct Western blot strips (`3`)**: `cand_11` (`CTR / Met`), `cand_14` (`Wc / Nuc / Cyt / Mito`), `cand_22` (`Hep3B`) — Cyan/Red overlays & 4.5× Inferno diffmaps confirm completely different band morphologies.
- **Reused schematic model (`1`)**: `cand_15` (`PMC5424160` Fig. 7 Working Model, confirmed via [ctx_PMC5424160_p11.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ping_gao/images/plates/ctx_PMC5424160_p11.jpg)).

*(Exact sum check: `2 + 8 + 6 + 3 + 1 = 20` benign rejections + `2` ground-truth recalls = `22` inspected plates.)*

---

## 5. Limitations & Notes

- **Coverage**: `37/79` disambiguated career papers were non-OA / paywalled / HTTP-403 and were **not** downloaded or bypassed. This report applies strictly to the **42 legally accessible OA PDFs**.
- **Hygiene**: Zero owner PII, zero remote hostnames/ports/usernames, and zero PDFs are stored in this deliverable directory.
