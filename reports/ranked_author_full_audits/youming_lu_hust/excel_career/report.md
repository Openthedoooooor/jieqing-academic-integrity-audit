# Modality 1 Audit Report — Youming Lu (鲁友明, Rank 138 / CSV `overall_rank 140`)

- **Investigator**: Youming Lu (`鲁友明`), Institute for Brain Research / Department of Physiology, School of Basic Medicine, Tongji Medical College, Huazhong University of Science and Technology (HUST)
- **Prior Affiliations**: Mount Sinai Hospital / University of Toronto (postdoc, 1997–2000); University of Calgary; University of Central Florida (Orlando, FL); LSU Health Sciences Center (New Orleans, LA)
- **ORCID**: `0000-0002-6754-4411` (employment locked to HUST Tongji College of Medical Science `2011–present`; `0` work entries on ORCID profile)
- **OpenAlex**: `A5033478356`
- **Seeds**: `10.1038/s41467-025-58591-y` (*Nat Commun* 2025, shared with Dan Liu) & `10.1038/s43587-025-01028-4` (*Nature Aging* 2026 / epub 2025)
- **Compute**: Harvested, unpacked, and scanned exclusively on remote server **R2** via legal OA sources (`AWS S3 pmc-oa-opendata` HTTP 200 OK).

---

## 1. Full-Career Disambiguation Summary (`1997–2026`)

- **Total PubMed EFetch candidates evaluated**: `534` (union of ORCID `auid`, PubMed exact `Lu, Youming` / `Lu, You-Ming`, EuropePMC, institutional+neurology query, and 5 rescued classic/HUST initials-only records: `9185557`, `9478899`, `10798404`, `16735094`, `28886009`)
- **Purged homonyms / unrelated records**: **`391`** (primarily: Shenzhen Univ / Hanshan Normal Univ materials science ZnO/GaN photodetectors, Shanghai Jiao Tong Univ Affiliated Sixth People's Hospital neurosurgery, Shanghai Institute of Materia Medica CAS LC-MS/MS pharmacokinetics, and Nantong Univ neuroregeneration 2026)
- **Verified records**: **`140`** (`133` substantive papers + `7` PubMed notice records)
- **OA/PMCID papers**: **`84`**

### Era / Geography Split (`n = 133` substantive papers)
| Era / Geography | Count | % |
|---|---:|---:|
| `HUST_China` | **108** | 81.2% |
| `US_Canada_PI_LSU_UCF_Calgary` | **14** | 10.5% |
| `Pre2011_Unparsed_Aff_Likely_USCA` | **4** | 3.0% |
| `Toronto_Postdoc_MountSinai` (1997–2000) | **3** | 2.3% |
| `US_Canada_HUST_collab` | **2** | 1.5% |
| `Unparsed_Aff` | **2** | 1.5% |

### Authorship Role Split (`n = 133` substantive papers)
| Role | Count | % |
|---|---:|---:|
| `corresponding_last` | **41** | 30.8% |
| `middle_near_last` (likely co-corresponding / senior) | **65** | 48.9% |
| `middle` | **24** | 18.0% |
| `first` (`1997 J Neurosci`, `1998 Science`, `2000 Neuron`) | **3** | 2.3% |

---

## 2. Official Notices (PubMed `CommentsCorrectionsList` + Crossref)

- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Errata / Author Corrections**: **`10`** (`7` indexed as separate PubMed notice records; see `official_notices.csv`):
  1. `41254283` (*Nat Neurosci* 2026, `10.1038/s41593-025-02137-4`) -> `42386951` (`10.1038/s41593-026-02356-3`)
  2. `39160208` (*Cell Discov* 2024, `10.1038/s41421-024-00706-8`) -> `40087265` (`10.1038/s41421-025-00782-4`)
  3. `34702328` (*Mol Neurodegener* 2021, `10.1186/s13024-021-00494-9`) -> `37189202` (`10.1186/s13024-023-00607-6`)
  4. `33398092` (*Cell Death Differ* 2021, `10.1038/s41418-020-00685-9`) -> `38575681` (`10.1038/s41418-024-01290-w`)
  5. `33068460` (*Aging Cell* 2020, `10.1111/acel.13235`) -> `39945592` (`10.1111/acel.70006`)
  6. `32222058` (*Aging Cell* 2020, `10.1111/acel.13144`) -> `33725427` (`10.1111/acel.13327`)
  7. `31959917` (*Cell Res* 2020, `10.1038/s41422-020-0273-1`) -> `33707743` (`10.1038/s41422-021-00492-y`)
  8. `28597200` (*Mol Neurobiol* 2018, `10.1007/s12035-017-0621-4`) -> `28688002` (`10.1007/s12035-017-0672-6`)
  9. `27955702` (*Acta Neuropathol Commun* 2016, `10.1186/s40478-016-0398-0`) -> `28279228` (`10.1186/s40478-017-0423-y`)
  10. `21041529` (*J Physiol* 2010, `10.1113/jphysiol.2010.198424`) -> *J Physiol* 2012;590(Pt 6):1511

*(Note: Crossref checked 57/133 DOIs cleanly; 75 returned HTTP errors/rate-limits. PubMed `CommentsCorrectionsList` covered 100% of 133 substantive papers.)*

---

## 3. Legal OA Source Data Excel OOXML Forensics (`AWS S3 pmc-oa-opendata`)

- **Clean denominator**: **`9 / 13` (69.2%)** scanned OA workbook papers clean post-Zero-FP (`37` workbooks scanned across `13` papers; `5` clean from initial scan + `4` automated alerts cleared as FP).
- **L1 / Priority Investigation**: **`4 / 13` (30.8%)** (`2` seeds reproduced live + **`2` net-new** unretracted papers!).
- **Springer CDN note**: `static-content.springer.com` returned `HTTP/2 503` (Varnish); all live re-downloads used `AWS S3 pmc-oa-opendata` (`HTTP 200 OK`). No CAPTCHA/Cloudflare gates were bypassed.

### A. Seed Reproduction (Both 100% Reproduced Live via S3)
1. **`PMC12823430` (*Nature Aging* 2026, `10.1038/s43587-025-01028-4`, PMID `41419665`, `corresponding_last`, Unretracted)**
   - File: `43587_2025_1028_MOESM14_ESM.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`)
   - Ascending keyboard-adjacent 2-decimal pairs (`{.12,.23,.34,.45,.56,.67,.78,.89}`, excluding `.X0`):
     - `Fig. 7d`: **`23/33` (69.70%, `p = 2.533e-17`)**
     - `Fig. 7e`: **`66/89` (74.16%, `p = 6.000e-50`)**
     - `Fig. 7f`: **`29/38` (76.32%, `p = 2.387e-23`)**
     - Combined: **`118/160` (73.75%)** vs `8/90 = 8.89%` random null.
   - FP check: `MOESM9/12/13/15/20` `affine_ratio_alerts` match `1/sqrt(n)` (`SEM = SD/sqrt(n)`) and were cleared.
2. **`PMC11985912` (*Nat Commun* 2025, `10.1038/s41467-025-58591-y`, PMID `40210897`, `corresponding_last`, shared with Dan Liu, Unretracted)**
   - File: `41467_2025_58591_MOESM6_ESM.xlsx` (23 sheets, `workbook_total_formulas = 0`, `target_range_formulas = 0`)
   - Sheet `Figure 8` (`Fig.8d`, rows `4–164`, cols `B`/`C`): **`160/160` (100.0%)** non-zero frames satisfy `|Mean(t)| / SEM(t) = 4.472136 = sqrt(20)` (`min = 4.472135`, `max = 4.472136`).

### B. Net-New `L1 / Priority Investigation` Findings (Unretracted, Not in Prior C13 HUST List)
1. **`PMC10866652` (*J Clin Invest* 2024, `10.1172/jci172802`, PMID `38175724`, Role: `middle_near_last 13/15`, `HUST_China`, Unretracted)**
   - Title: *The interaction of Synapsin 2a and Synaptogyrin-3 regulates fear extinction in mice.*
   - File: `jci-134-172802-s101.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`), sheet `fig2 `, block **`Fig 2B` (`Control`)**.
   - **Within-row duplicate floats**: **11/11 protein rows** repeat identical 6-decimal floats inside the same `Control` row (`col B == col D` in 10/11 rows, e.g., `syn2a`: `1.004654` `[B,D,G]`, `syn2b`: `0.943956` `[B,D,F]`, `vamp2`: `1.049010` `[B,D,F]`, `Syn1`: `1.091892` `[D,F,H]`, `sv-2a`: `0.963166` `[C,D,G]`).
   - **Cross-protein row clone**: Distinct proteins **`syp` (row 11)** and **`syntaxin` (row 12)** share **4 exact 6-decimal values** (`B=1.031246, C=0.839479, D=1.031246, E=1.035540`).
   - **Calibrated tier**: `L1 / Priority Investigation` — requires raw Western blots and unnormalized densitometry to distinguish unflagged control/mean-padding from cross-protein copy-paste.
2. **`PMC11100570` (*Sci Adv* 2024, `10.1126/sciadv.adi7024`, PMID `38758791`, Role: `middle_near_last 11/12`, `HUST_China`, Unretracted)**
   - Title: *Phosphorylation of Doc2 by EphB2 modulates Munc13-mediated SNARE complex assembly and neurotransmitter release.*
   - File: `adi7024_Data_S2.xlsx` (unpacked from `sciadv.adi7024_data_s1_and_s2.zip`; `workbook_total_formulas = 0`, `target_range_formulas = 0`), sheet `Fig 5J`, block **`Doc2A-/- + Doc2B` (`Time (s) = 5..80`, rows `22–37`)**.
   - **Exact column clone**: **15/15 consecutive timepoint rows** in columns `V` and `W` are 100% identical to 6 decimal places (`1.022028, 1.55945, 0.866136, 0.740528, 0.855107, 0.95675, 0.932165, 0.70823, 0.696961, 1.228529, 0.77462, 0.650731, 0.966644, 0.440468, 0.842588`), whereas in the upper block (`rows 3–18`) `V` and `W` are distinct.
   - **FP check**: Separate workbook `adi7024_Data_S1.xlsx` contains `18,120` workbook formulas and its `affine_ratio_alerts` (`slope ~1.55e-5`) were cleared as legitimate normalized fluorescence traces.
   - **Calibrated tier**: `L1 / Priority Investigation`.

### C. Cleared Automated Alerts (`0% FP` Gate)
- `PMC10121173` (*Sci Adv* 2023, `abq7105_Table_S1.xlsx`): Only `7` true 2-dec non-`.X0` values (`1/7=14.3%`, `p=0.479`).
- `PMC11721575` (*Sci Adv* 2025, `adr8687_data_s1.xlsx`): Only `5` true 2-dec non-`.X0` values (`0/5=0.0%`).
- `PMC6798056` (*Front Genet* 2019, `Table_1.xlsx`): Benign comment (`"Note that gene names should be italicized."`) + large-N RNA-seq table (`39,676` cells).
- `PMC7998005` (*Nat Commun* 2021, `41467_2021_22196_MOESM5_ESM.xlsx`): True 2-dec distributions normal (`S7`: `2/49`, `p=0.94`; `S8`: `15/126`, `p=0.15`; `Fig 6`: `20/220`, `p=0.49`).

*(Privacy note: Zero non-author third-party Excel `docProps/core.xml` creator/modifier usernames, zero raw email addresses, and zero internal server filesystem paths are printed in this report or accompanying deliverables.)*
