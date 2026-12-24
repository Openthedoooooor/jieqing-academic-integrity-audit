# Full-Career Legal OA Image Forensics Audit — Jianbo Tian (田剑波)

- **ORCID**: `0000-0001-9493-694X` (OpenAlex `A5011075675`)
- **Affiliations**: Wuhan University School of Public Health (current) / formerly HUST Tongji Medical College
- **Audit Scope**: Career span **2015–2026**, strictly **legal OA only** (AWS S3 `pmc-oa-opendata` + direct HTTP-200 publisher OA PDFs; zero bypass of 401/403/Cloudflare/paywalls)
- **Zero-FP Controls**: Mandatory visual inspection of every top plate via `read_file`, **FP-8** (overlay/channel/shared-control/logo exclusion), **FP-9** (live PubMed/Crossref retraction & errata check), and strict `IoA >= 0.35` self-overlap suppression.

---

## 1. Cohort & Denominator Summary

| Stage | Count | Notes |
|---|---:|---|
| Candidate PMIDs queried | `123` | Union of ORCID, OpenAlex, EuropePMC, PubMed |
| Excluded homonyms / ambiguous | `3` | e.g., Xi'an Univ. of Tech. Civil Eng. (`41828257`), unrelated PeerJ (`35036156`), non-author (`33626611`) |
| Verified research articles | `117` | Plus `3` correction/notice records (`0` duplicate PMCIDs, `0` duplicate DOIs) |
| OA candidate articles | `67` | `53` with verified PMCID + `8` non-PMC direct PDF URLs + others |
| **Papers with harvested OA images** | **`48`** | **`670` raw native figures/PDF rasters** (`3` XML-only no figs; `16` skipped non-200) |
| Atomic panels indexed (`RootSIFT`) | `2,293` | `1,626` sub-panels + `667` full panels (`828` bio-like) |
| Intra-paper pairs screened | `43,274` | `1,459` dedup hits (`368` bio-like) |
| Cross-paper pairs shortlisted | `35,948` | `22` dedup hits (`3` bio-like) |
| Plates visually inspected | `24` | `22` forensic Inferno diffmap plates + `2` labeled PDF-page zooms (`4.87 MB` total) |
| **Clean OA image papers** | **`47 / 48` (`97.92%`)** | Prior notices excluded under **FP-9** (`1` retracted, `3` corrections) |
| **Verified New `L1` Image Duplications** | **`1 / 48` (`2.08%`)** | **`0` as first/last author; `1` as middle author (`#23 / 27`)** |

---

## 2. Verified `L1` Finding (Priority Investigation)

### `JT-IMG-L1-01` — *Cancer Research* 2025, `PMID: 40758996` / `PMCID: PMC12485374`
- **DOI**: [`10.1158/0008-5472.can-24-5018`](https://doi.org/10.1158/0008-5472.can-24-5018)
- **Title**: *Integrated Omics and Multicohort Analyses Identify an Enhancer Variant Linking Ferroptosis to Precision Therapy in Prostate Cancer.*
- **Authorship Role & Fair Attribution**: **Middle co-author (`#23 / 27`)**. First-author wet-lab team: *Ma et al.* No evidence links Jianbo Tian personally to Figure 5P assembly.
- **Live Status (FP-9)**: **Unretracted, zero Erratum / Corrigendum / Expression of Concern** (verified via live PubMed `esummary` and Crossref API on `2026-12-24`).
- **Exact Anomaly — Figure 5P (`JC-1 probe` mitochondrial membrane potential assay)**:
  - **`C4-2 Vector | Aggregates (Red)`** (PDF p. 12, `xref=336`, row 3 col 1) is duplicated against **`C4-2 OE-NCOA4 | Aggregates (Red)`** (PDF p. 12, `xref=337`, row 1 col 1) — two mutually exclusive experimental treatments (control vs overexpression).
  - **Full-panel RootSIFT+RANSAC**: **`169 / 170` inliers**, `HP-NCC = 0.9962`, `NCC = 0.9987`, `Grad-NCC = 0.9913`, `scale = 1.00`, `mode = orig`.
  - **Cropped cell-interior SIFT+RANSAC**: **`133 / 134` inliers**, shift = `(+0.1, +0.6) px`, overlap = `94.4%`, `NCC = 0.9836`.
  - **Corroborating Single-Channel & Merge Check**:
    - `C4-2 Vector | Monomers (Green)` vs `C4-2 OE-NCOA4 | Monomers (Green)`: unaligned gray `NCC = 0.8624` (same cell field visually confirmed).
    - `C4-2 OE-NCOA4 | Aggregates (R)` vs `C4-2 OE-NCOA4 | Merge`: `NCC = 0.9391` (internally consistent).
    - `C4-2 Vector | Aggregates (R)` vs `C4-2 Vector | Merge`: **`NCC = 0.4075`** (different microscopy field!).
  - **Calibrated Interpretation**: Strongly consistent with an unaddressed **figure-assembly copy-paste error** (single-channel `C4-2 OE-NCOA4` panels pasted into the `C4-2 Vector` row while retaining the true `C4-2 Vector` `Merge` image), though raw microscopy files and author confirmation are required to distinguish honest error from intentional reuse.
- **Evidence Plates**:
  - [IBC02_PMID_40758996.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jianbo_tian/images/plates/IBC02_PMID_40758996.jpg)
  - [VER_PMID_40758996_fig5p_zoom.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jianbo_tian/images/plates/VER_PMID_40758996_fig5p_zoom.jpg)
  - [VER_PMID_40758996_p12_fig5p.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jianbo_tian/images/plates/VER_PMID_40758996_p12_fig5p.jpg)

---

## 3. Summary of Visually Cleared Candidates (0% FP Verification)

All `21` other top-ranked intra-paper and cross-paper plates were visually inspected and cleared as **BENIGN**:
- **Cross-paper (`CX01–CX06`)**: Elsevier publisher logo (`CX01`), shared NSFC grant text block (`CX02`), recycled non-experimental chromosome/circle overview schematic icon between `metQTLs Atlas` (*Genome Med* 2025) and `pQTL-Atlas` (*Nat Commun* 2025) (`CX03–CX05`), and single-word glyph (`CX06`).
- **Intra-paper bio-like (`IBS01–IBS05`, `IBC01`, `IBC03–IBC05`)**: Cardiac MRI raw vs DLANet segmentation mask overlays (`IBS01`, `IBS02`, `IBC01` — FP-8), schematic human-silhouette risk icon (`IBS03`), world basemap template (`IBS04`), single red channel vs its own Merge row in `PMID_40758996` (`IBS05` — FP-8), and native figure vs PDF page-render self-mirrors (`IBC03–IBC05`).
- **Intra-paper non-bio (`IN01–IN06`)**: Duplicate PDF/S3 extractions of identical Manhattan/volcano/bar plots, sub-panel vs full composite self-matches, and paired Female/Male Th8 circos plot (`IN04` — FP-8).

---

## 4. Prior Notices & Retractions Tracked (FP-9)

- **Retracted (`1`)**: `PMID: 40854986` (*Nat Cancer* 2025, `doi:10.1038/s43018-025-01031-z`), retracted Dec 8, 2026 (`doi:10.1038/s43018-026-01317-w`) — excluded from new findings under FP-9.
- **Published Corrections (`3`)**: `PMID: 39320349` (*eLife* 2024, Correction Oct 2026 `42873657`), `PMID: 39223350` (*Nat Immunol* 2024, Author Correction Aug 2026 `42409950`), `PMID: 30206226` (*Nat Commun* 2018, Author Correction Apr 2025 `40216770`).

---

## 5. Methodology Quality Note

During initial visual inspection of Run 1, a PubMed XML XPath bug (`art.findall(".//ArticleIdList/ArticleId")` pulling cited-reference PMCIDs/DOIs) was caught immediately, patched to `./PubmedData/ArticleIdList/ArticleId`, and asserted programmatically (`duplicate_pmcids == 0`, `duplicate_dois == 0`). All numbers, plates, and verdicts above derive **exclusively** from the clean, API-locked Run 2 harvest (`48` genuine papers, `670` raw assets).
