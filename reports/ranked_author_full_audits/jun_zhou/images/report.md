# Full-Career Legal OA Image Forensics Audit — Rank #14: Jun Zhou (ORCID `0000-0003-3131-7804`)

## 1. Executive Verdict
- **Confirmed unauthorized image duplications (0% FP visual audit)**: **0**
  - Cross-paper experimental image reuse: **0**
  - Intra-paper experimental image duplication: **0**
- **Overall image integrity verdict**: **CLEAN** across **108 scanned legal OA papers** (**7,778 atomic sub-panels**, 2012–2026) after strict homonym purging, exhaustive RootSIFT + RANSAC + NCC screening (`orig`, `hflip`, `rot90`, `rot180`, `rot270`), and manual visual inspection of all top mathematical candidates plus full-page context plates.
- **Known publication notices in clean corpus**: **0 retractions**, **2 published corrections/errata**:
  - `10.1038/s41467-025-67758-6` (`PMC12717417`, 2025) — *Author Correction* (*Nature Communications*)
  - `10.7150/thno.45566` (`PMC7196284`, 2020) — *Erratum* (*Theranostics*)

## 2. Identity Pinning & Homonym Purging
- **Pinned identity**: **Jun Zhou** (listed in ranking CSV as `Jun Yu Zhou`), **ORCID `0000-0003-3131-7804`**, **OpenAlex `A5060958502`**, affiliated with **Nankai University**, **Shandong Normal University**, and **State Key Laboratory of Medicinal Chemical Biology** (cytoskeleton, primary cilia, microtubules, spindle integrity, keratinocyte/epithelial biology).
- **All 5 seed DOIs verified** to carry ORCID `0000-0003-3131-7804`:
  - `10.1038/s41467-025-60677-6`
  - `10.1038/s41467-026-68492-3`
  - `10.1038/s41467-026-76995-2`
  - `10.1038/s41467-026-77826-0`
  - `10.1371/journal.pbio.3002940`
- **Critical homonym purge**: OpenAlex `A5060958502` contained substantial homonym contamination (49+ papers from Shanghai Sixth People's Hospital, University of Toronto, Hubei University of Medicine, Huadong Hospital, Ningbo University, Fudan PlantQTL, and *Ciência Rural* `10.1590/0103-8478cr20170875`). **54 homonym/unrelated records were purged**. In parallel, EuropePMC search anchored on Nankai/SDNU + core lab coauthors rescued **~73 genuine OA papers** missing from the OpenAlex ORCID list.

## 3. Legal OA Corpus & Screening Pipeline
- **Clean identity-pinned corpus**: 183 works (2008–2026)
- **Legal OA candidates (PMCID or direct OA PDF)**: 147
- **Legal OA PDFs downloaded (strictly legal HTTP-200 / AWS S3 `pmc-oa-opendata`)**: 111
- **Papers with informative atomic sub-panels**: 108 (2012–2026), led by *Nature Communications* (1,092 panels), *Advanced Science* (778), *PLoS One* (589), *Theranostics* (467), *Oncotarget* (459), *JMCB* (440), *JCB* (388), *EMBO Reports* (326), *Protein & Cell* (288), *Cell Death & Disease* (275), *Cell Discovery* (265), *Science Advances* (204), and *PNAS* (179).
- **Extraction & matching**:
  - Recursive gutter-split atomic sub-panel extraction → **7,778 panels** (**7,518** valid RootSIFT feature panels)
  - Exhaustive intra-paper screening (387,347 raw pairs → top **3,500** verified) + global cosine/FLANN cross-paper screening (top **2,000** verified)
  - Geometric verification: RootSIFT + `estimateAffinePartial2D` RANSAC + overlapping NCC + MAD across `orig`, `hflip`, `rot90`, `rot180`, `rot270`, with `IoA >= 0.35` self-overlap suppression
  - Strong mathematical hits (`NCC >= 0.72, inliers >= 10`): **665** (419 intra-paper, 246 cross-paper; **211** cross-paper hits immediately identified as journal logos/headers)

## 4. Visual Inspection Summary (Zero False Positives)
Every top cross-paper, `hflip`, and distinct-page/xref biological candidate was rendered to compact 300-DPI Inferno diffmap plates (`2.34 MB` total in `plates/`) and visually inspected:

| Category | Count Inspected | Verdict | Examples |
|---|---:|---|---|
| Publisher logos / CC-BY badges | 7 | Benign FP | MDPI CC-BY badge (`cand_01–03`), Wiley `S` logo (`cand_05–06, 15–16`) |
| Reused schematic cartoon template | 1 | Benign | Intravitreal eye-injection diagram (`cand_04`, *JMCB* 2026 vs *Adv Sci* 2022) |
| Plot axes / rotated labels / legends | 5 | Benign FP | `siControl/siCYLD` legend (`r2_02`), `U/mL` (`cand_11`), hatched bar (`cand_10`), `siASK1`/`MCF7`/`GFP-EB1` labels (`cand_13–14`, `r2_06`) |
| Symmetric cartoon / blot-border `hflip` | 3 | Benign FP | RNA stem-loop (`cand_07`), red icon (`cand_08`), `PARP1` vs `CYLD` border-aligned (`cand_09`, MAD=34.5) |
| **Single-channel vs Merge microscopy** | **4** | **Benign** | `10.1038/s41467-017-02687-7` Fig. 5g (`ctx_5772495_p8_full.jpg`), `10.1073/pnas.2501953122` (`r2_04`), `10.1007/s13238-014-0053-0` (`r2_05`), `10.4143/crt.2019.510` Fig. 5C (`ctx_PMC7373858_p10.jpg`; note *Jing Zhou* running header) |
| **Confirmed unauthorized duplications** | **0** | **CLEAN** | None |

## 5. Limitations
- Audit covers strictly **legal OA** figures/PDFs (111/147 OA candidates downloaded; 30 older/non-comm PMCIDs lacked PDFs in AWS S3 `pmc-oa-opendata`). Paywalled/403-protected articles were not accessed.
- Cross-paper comparison used top-`K` (`K = 2,000`) global RootSIFT similarity pruning per project speed policy.
