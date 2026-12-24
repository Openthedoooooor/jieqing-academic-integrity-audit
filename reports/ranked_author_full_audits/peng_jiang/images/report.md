# Full-Career Legal OA Image Forensics Audit: Peng Jiang (江鹏)

- **Target Researcher:** Peng Jiang (江鹏), School of Life Sciences, Tsinghua University (清华大学生命科学学院)
- **Career Span Covered:** 2006–2026 (USTC PhD w/ Mian Wu → UPenn postdoc w/ Xiaolu Yang → Tsinghua SLS PI)
- **Data Scope:** Strictly legal Open Access only (AWS S3 `pmc-oa-opendata` native publisher figure JPGs + direct HTTP-200 OA publisher PDFs; zero paywall/403/Cloudflare bypasses)
- **Overall Image Forensics Verdict:** **`0` confirmed image duplications / `0` unresolved suspicious pairs** across all `21` harvested legal OA papers (`692` extracted atomic panels, `234,955` scanned intra-paper + cross-paper pairs).

---

## 1. Disambiguation & Denominators

| Metric | Count |
| --- | ---: |
| Unified PubMed + OpenAlex candidates screened | 278 |
| Homonyms & unrelated papers excluded (incl. NIH/NCI, Rutgers, CS/engineering, `ResearchFlow-Eval` arXiv) | 204 |
| Included career records (after purging 1 CS homonym & rescuing 1 USTC paper) | 75 |
| — Research / review papers | 71 |
| — Editorial notices (Correction / EOC / Retraction) | 4 |
| Papers with legally harvested OA figure panels | **21** |
| — Native uncompressed figures from AWS S3 `pmc-oa-opendata` | 12 |
| — Embedded rasters from direct HTTP-200 OA publisher PDFs | 9 |
| Total atomic sub-panels / figures extracted | **692** |
| Valid textured panels passing RootSIFT filter | **686** |
| Total intra-paper + cross-paper pairs scanned (`orig` + `hflip` + full rotation) | **234,955** |

### Harvested Legal OA Papers (`21` Papers With Panels)
Key audited papers span all three career phases:
- **USTC PhD (2006):** *Nucleic Acids Res* (`PMC1440883`, 14 panels)
- **UPenn Postdoc (2013):** *Nature* (`PMC3561500`, 25 panels), *Nature Cell Biology* (`PMC3733810`, 39 panels), *Nature Communications* (`PMID23462994`, 23 panels), *J Carcinog* (`PMC3869960`, 1 panel)
- **Tsinghua SLS (2014–2026):** *Protein & Cell* (`PMC4112277`, 4), *Nature Communications* (`PMC6224601`, 20; `PMC7145870`, 47; `PMC7170963`, 81; `PMC10805786`, 49), *Stem Cell Reports* (`PMC6411485`, 31), *STAR Protocols* (`PMC8683771`, 17), *Front Cell Dev Biol* (`PMC8223876`, 28; `PMC8558413`, 5), *Acta Biochim Biophys Sin* (`PMC10326413`, 3), *STTT* (`PMC10326024`, 105), *JCI* (`PMC10866454`, 45), *JBC* (`PMC11647618`, 6), *JMCB* (`PMC12750447`, 26), *Cell* (`PMID41806834`, 65), *Bioactive Materials* (`PMC12969391`, 58).

---

## 2. Visual Inspection & FP-8 Disqualification of Top Candidates

All top intra-paper and cross-paper RootSIFT + RANSAC + NCC candidates were rendered as compact Inferno diffmap plates (`plates/`, `30` images, `4.93 MB` total) and visually inspected directly via `read_file`. Every high-scoring hit resolved cleanly to a benign false positive:

| Plate | Paper(s) | Metrics | Verdict / FP Category | Visual Verification Summary |
| --- | --- | --- | --- | --- |
| `INTRA_01` | `PMC12969391` (*Bioact Mater* 2026) | inl=346, NCCg=+0.961 | **Benign FP** (FP-8) | Journal Graphical Abstract (`ga1.jpg`) matches Fig. 8 summary schematic (`gr8.jpg`). |
| `INTRA_02` | `PMC10326024` (*STTT* 2023) | inl=316, NCCg=+0.967 | **Benign FP** (FP-8) | Full-page check (`verify_PMC10326024_p5.jpg`): Fig. 3f (`HCT116`) vs Fig. 3g (`AGS`) share identical normalized y-axis (`Cyclin D1 (fold of Ad-β-gal)`), legend, and `1.0` control bar; Inferno shows distinct dot positions and right-hand `+MG132` bars differ completely. |
| `INTRA_03` | `PMC6224601` (*Nat Commun* 2018) | inl=239, NCCg=+0.994 | **Benign FP** (PDF artifact) | PyMuPDF placement rects prove `xref=199` `[89.5, 412.6, 169.0, 493.1]` and `xref=204` `[89.4, 412.6, 169.1, 493.2]` are stacked at the exact same position (`0.1 pt` delta) on page 4 — a single Fig. 2i panel (`verify_PMC6224601_p4.jpg`). |
| `INTRA_04` | `PMC8223876` (*Front Cell Dev Biol* 2021) | inl=196, NCCg=+0.561 | **Benign FP** (FP-8) | Distinct qPCR bar charts (`siCREB1` red vs `siATF1` blue) sharing axis template. |
| `INTRA_05` | `PMC3561500` (*Nature* 2013) | inl=173, NCCg=+0.379 | **Benign FP** (FP-8) | Distinct `ME1`/`β-Tubulin` vs `ME2`/`Prohibitin` blots & activity charts. |
| `INTRA_06–08` | `PMC8223876` (*Front Cell Dev Biol* 2021) | inl=133–180 | **Benign FP** (FP-8) | Distinct y-axis labels and distinct 2/4/6-lane `CREB1/ATF1/Actin` Western blots. |
| `INTRA_09` | `PMC10805786` (*Nat Commun* 2024) | inl=78, NCCgr=+0.938 | **Benign FP** (FP-8) | Multi-channel IF split (green single channel vs merged RGB/DAPI of the same cells). |
| `INTRA_10` | `PMC3733810` (*Nat Cell Biol* 2013) | inl=105, NCCg=+0.424 | **Benign FP** (FP-8) | Distinct `TAp73` vs `ΔNp73` MEF bar charts and *G6pd*/Actin blots. |
| `INTRA_15` | `PMC10326024` (*STTT* 2023) | inl=56, NCCg=+0.995 | **Benign FP** (FP-8) | Text-only match on `'HCT116'` label (`ov=0.03`). |
| `INTRA_16` | `PMC7145870` (*Nat Commun* 2020) | inl=76, NCCg=+0.512 | **Benign FP** (FP-8) | Distinct Western blots from different cell lines (`HEK293` vs `HCT116`). |
| `CROSS_01,02,07,09` | Cross-paper top hits | inl=8–37, NCCg=-0.21–+0.31 | **Benign FP** (FP-8) | Coincidental chart axes, `'Control'`/`'Apoptosis'` labels, or completely unrelated microscopy. |

---

## 3. FP-9 Live Editorial Notices & Retractions Check

1. **`PMC12055588`** — *Nature Microbiology* (2025), *"Metabolic remodelling produces fumarate via the aspartate–argininosuccinate shunt in macrophages as an antiviral defence"*:
   - Author Correction (`PMC12578632`, 2025) → Editorial Expression of Concern (`PMC12669022`, 2025) → **Retraction Note (`PMC13056517`, 2026)**.
   - Retracted specifically due to **repetitive values / excessive consistency in Source Data for Fig. 1d and 1e** (NOT an image-duplication finding from this scan; no OA figure images are hosted in `pmc-oa-opendata` S3 for `PMC12055588`).
2. **`PMID30842655`** — *Nature* (2019), *"p53 regulation of ammonia metabolism through urea cycle controls polyamine biosynthesis"*:
   - Publisher Correction (`PMID31086338`, 2019).

---

## 4. Limitations

- **Coverage boundary:** `50` of `75` included records lack legal OA downloadable figure packages/PDFs (paywalled publisher PDFs, HTTP 403 endpoints, or metadata-only PMC entries without S3 image keys). Those papers were NOT accessed or bypassed, and remain outside the visual image-forensics denominator.
- **No Source Data Excel audit in this module:** Numerical Source Data integrity (including the retracted *Nature Microbiology* 2025 Source Data) is handled by the parallel Excel forensics module.
