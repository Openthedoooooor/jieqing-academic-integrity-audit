# Full-Career OA Image Forensics Report — Sen Zhang (CAMS IMM / PUMC)

- **Mission ID**: `CAMS-SZ-3`
- **Audit Date**: 2026-12-23
- **Protocol**: Red Team 0% False-Positive Standard (100% Legal OA via official PMC Open Data S3 & PubMed E-utilities; zero personal contact info; zero infrastructure identifiers)

## 1. Strict Author Disambiguation & Clean Denominator

Using PubMed XML full author names (`<ForeName>Sen</ForeName> <LastName>Zhang</LastName>`) matched per-author to CAMS Institute of Materia Medica / Peking Union Medical College / State Key Laboratory of Bioactive Substance and Function of Natural Medicines:

| Stage | Count | Notes |
|---|---:|---|
| Union of EuropePMC + PubMed candidates | 271 | Initial broad retrieval |
| Rejected other `S* Zhang` authors | −127 | e.g., Siqi (43), Sulin (39), Shuai (13), Shiyan (7), Shijie (6), etc. |
| Rejected non-IMM `Sen Zhang` authors | −57 | Different affiliations |
| **Verified Sen Zhang (CAMS IMM) records** | **87** | 2012–2026 |
| Linked Erratum/Correction notice articles | −5 | Separated from denominator (retained for FP-9) |
| **Clean research/review paper denominator** | **82** | 46 with PMCID; 36 non-PMC |
| **OA papers harvested & CV-screened** | **34** | 33 hi-res PMC Open Data S3 figure packages + 1 S3 PDF |
| **Original figures screened (RootSIFT + RANSAC + NCC)** | **246** | 247 harvested; 1 below size/variance threshold |
| Raw geometric candidates (intra + cross) | 447 | 199 same-fig, 140 intra-paper, 108 cross-paper |
| NCC-verified 300-DPI-style plates rendered | 40 | Plus 2 dedicated 3-way triad verification plates |

## 2. Primary Visually Confirmed Findings (2 Findings / 3-Paper 2025 Cluster)

All candidates were inspected at high resolution via `read_file`, including zoomed aligned crops, Inferno `|A-B|` diffmaps, full JATS XML text scans for FP-2 reuse disclosures/cross-citations, and live PubMed XML notice checks (FP-9).

### Finding `SZ-IMG-001` — Undisclosed Cross-Paper Reuse of 6/6 Mouse Wound Photographs (`QUALIFIED_L1_ALT_POSSIBLE`)
- **Paper A**: `PMC12171013` | PMID `40529896` | DOI `10.2147/JIR.S519713` | *J Inflamm Res* (2025-06-12) — **Fig. 8B**
- **Paper B**: `PMC12635780` | PMID `41278441` | DOI `10.4239/wjd.v16.i11.109859` | *World J Diabetes* (2025-11-15) — **Fig. 2B (Subcutaneous injection)**
- **CV metrics**: `inliers=71/146`, `NCC=0.783`, `rotation=89.5°`, `scale=0.596`
- **Visually confirmed identical pairs**:
  - `JIR Fig. 8B` **Control Day 0 & Day 7** ↔ `WJD Fig. 2B` **Control Day 0 & Day 7**
  - `JIR Fig. 8B` **Model Day 0 & Day 7** ↔ `WJD Fig. 2B` **Model Day 0 & Day 7**
  - `JIR Fig. 8B` **ADSCs Day 0 & Day 7** ↔ `WJD Fig. 2B` **Low Day 0 & Day 7**
- **Verification plates**: [cand_02_PMC12171013_vs_PMC12635780.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/sen_zhang/images/plates/cand_02_PMC12171013_vs_PMC12635780.jpg), [TRIAD_01_WOUND_PHOTOS.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/sen_zhang/images/plates/TRIAD_01_WOUND_PHOTOS.jpg)
- **Control check**: `PMC12613079` Fig. 8C wound photos are **distinct** (not reused).

### Finding `SZ-IMG-002` — Undisclosed 3-Way Cross-Paper Reuse of Masson Trichrome Histology (`QUALIFIED_L1_ALT_POSSIBLE`)
- **Paper A**: `PMC12171013` | PMID `40529896` | *J Inflamm Res* (2025-06-12) — **Fig. 8D (Masson)**
- **Paper B**: `PMC12613079` | PMID `41230809` | *J Cell Mol Med* (2025-11-13) — **Fig. 8E (Masson)**
- **Paper C**: `PMC12635780` | PMID `41278441` | *World J Diabetes* (2025-11-15) — **Fig. 6A (Masson)**
- **Visually confirmed identical pairs**:
  - `PMC12171013 Fig. 8D` **Control** ↔ `PMC12613079 Fig. 8E` **Control** (`cand_03`: `inliers=48/274`, `NCC=0.570`; identical follicles/dermis, different green thickness arrows)
  - `PMC12171013 Fig. 8D` **Model** ↔ `PMC12613079 Fig. 8E` **Model** (`cand_03`: pitch-black Inferno `|A-B|` diffmap — near-pixel-identical)
  - `PMC12613079 Fig. 8E` **ADSCs** ↔ `PMC12635780 Fig. 6A` **Low** (`cand_05`: `inliers=24/53`, `NCC=0.546`; identical tissue section AND identical green thickness measurement arrow)
- **Verification plates**: [cand_03_PMC12171013_vs_PMC12613079.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/sen_zhang/images/plates/cand_03_PMC12171013_vs_PMC12613079.jpg), [cand_05_PMC12613079_vs_PMC12635780.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/sen_zhang/images/plates/cand_05_PMC12613079_vs_PMC12635780.jpg), [TRIAD_02_MASSON_HISTOLOGY.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/sen_zhang/images/plates/TRIAD_02_MASSON_HISTOLOGY.jpg)
- **Control check**: `PMC12171013 Fig. 8D ADSCs` is **distinct** from `PMC12613079 Fig. 8E ADSCs`.

## 3. Fair Attribution & Mandatory FP Checks

- **FP-2 (Disclosed Shared Control/Cohort?)**: **No disclosure found.** Full JATS XML scans show zero cross-citations between `PMC12171013`, `PMC12613079`, and `PMC12635780`, and zero statements disclosing reuse of wound photographs or Masson micrographs.
- **FP-9 (Retraction/Erratum?)**: **None** for the three 2025 DFU/ADSCs papers. Across the broader career, **5 prior papers** already have published Corrections/Corrigenda (listed in [image_verdicts.json](file:///d:/coding/论文审查/reports/cams_full_career_audits/sen_zhang/images/image_verdicts.json)); none are retracted.
- **Authorship Fairness**: On all three papers in the 2025 DFU/ADSCs cluster, **Sen Zhang is a middle co-author** (`pos 4/11`, `pos 8/10`, `pos 4/9`) — **NOT first author and NOT corresponding author**. All three papers share the same lead/corresponding PUMCH team studying ADSCs in DFU mouse models, making unannotated shared-cohort reuse plausible; hence the conservative Red Team verdict is **`QUALIFIED_L1_ALT_POSSIBLE`** rather than `CONFIRMED_PRIORITY_L1` fabrication.
- **Remaining 31/34 OA papers**: **0 confirmed image duplications** after visual inspection. Every other top-scoring CV candidate was verified benign (`_OC`/`_PB` color/BW archive duplicates in `PMC11135856`, graphical abstract mirror in `PMC13464069`, BioRender icon, study-design flowchart, Venn/UpSet/KM chart templates, text labels, and distinct Western blot panels in `PMC10859026`).
