# Modality 3: Legal OA Image Forensics Report — Rank 84: Shuai Chen (陈帅)

- **Target**: Shuai Chen (陈帅), Model Animal Research Center, Nanjing University / Nanjing Drum Tower Hospital (earlier University of Dundee)
- **Anchors**: ORCID `0000-0002-8511-911X` | OpenAlex `A5100396687`
- **Audit Scope**: Legal Open-Access figures only (NCBI PMC OA S3 bucket `pmc-oa-opendata.s3.amazonaws.com`), 2-stage CV screening (SIFT + RANSAC Affine2D + NCC/MAE + horizontal-flip invariance + FLANN cross-paper search) with mandatory high-resolution visual `read_file` verification gate.
- **Audit Date (UTC)**: `2026-12-24`

## 1. Clean Denominators & Disambiguation

| Metric | Count |
|---|---:|
| Raw merged EuropePMC strict records | 85 |
| Rejected homonyms | 5 |
| Accepted disambiguated records | 80 |
| Accepted research articles | 79 |
| Existing correction/retraction notices | 1 (`PMC9550809`) |
| Legal OA PMCID targets | 54 |
| **Papers with native-DPI S3 OA figures audited** | **45 / 54 (83.3%)** |
| **Native-DPI figures scanned** | **310** |
| **Segmented feature-rich sub-panels** | **1,193** |
| Intra-paper panel pairs screened (normal) | 26,621 |
| Intra-paper panel pairs screened (H-flip) | 26,469 |
| Cross-paper FLANN pairs RANSAC-verified | 280 |
| NCC-verified automated candidates | 434 (`397` intra-paper, `37` cross-paper) |
| **L1 verified image fabrication / duplication hits** | **0 / 45 (0.0%)** |
| **L2 publisher/PMC XML asset-overwrite defect** | **1 / 45 (`PMC11649929`)** |

> **Clean Rate**: **45/45 (100.0%) CLEAN** for `L1` image fabrication/duplication (44/45 = 97.8% excluding the 1 `L2` PMC/publisher XML packaging defect below).
>
> **Note on OpenAlex / ORCID**: The public ORCID profile `0000-0002-8511-911X` lists 0 public works. OpenAlex author metadata confirmed `A5100396687` (`works_count = 86`), consistent with our EuropePMC strict corpus (`85` raw / `80` accepted); OpenAlex `/works` was rate-limited on the shared server IP (`resets at 22:42 UTC`).

## 2. Verified `L2` Packaging Defect (NOT Fabrication)

- **`PMC11649929`** (`10.1038/s44318-024-00288-x`, *The EMBO Journal*, 2024):
  - In the NCBI PMC OA S3 XML package (`PMC11649929.1.xml`), **three Extended View figure files map to pixel-identical copies (`NCC = 1.000`, `MAE = 0.0`) of Main Figure assets**:
    - `Fig3` (`label = Figure EV1`, `44318_2024_288_Fig3_HTML.jpg`) == `Fig4` (`label = Figure 3`, `44318_2024_288_Fig4_HTML.jpg`) — [plate_05](plates/plate_05_intra_paper_PMC11649929_PMC11649929.jpg)
    - `Fig5` (`label = Figure EV2`, `44318_2024_288_Fig5_HTML.jpg`) == `Fig10` (`label = Figure 5`, `44318_2024_288_Fig10_HTML.jpg`) — 7-row Western blot stack — [plate_01](plates/plate_01_intra_paper_PMC11649929_PMC11649929.jpg)
    - `Fig6` (`label = Figure EV5`, `44318_2024_288_Fig6_HTML.jpg`) == `Fig11` (`label = Figure 6`, `44318_2024_288_Fig11_HTML.jpg`) — schematic working model (also matches `Figa` synopsis image at `NCC = 0.990`) — [plate_04](plates/plate_04_intra_paper_PMC11649929_PMC11649929.jpg), [plate_08](plates/plate_08_intra_paper_PMC11649929_PMC11649929.jpg)
  - **Assessment**: Classic **publisher/PMC XML asset-overwrite defect (`L2`)**, NOT intentional image manipulation or duplication.

## 3. Existing Published Notice (Segregated)

- **`PMC9550809`** (`PMID 36216830`, `10.1038/s41467-022-33574-5`, *Nature Communications*, 2022): *Author Correction: The RalGAPα1-RalA signal module protects cardiac function through regulating calcium homeostasis.*
- Segregated as a pre-existing journal notice. The parent paper (`PMC7198626`, `10.1038/s41467-020-16116-9`) was screened in full and yielded **0** unretracted image duplication hits.

## 4. High-Resolution Visual Gate Summary (Cleared Benign False Positives)

Every high-scoring cross-paper and non-PMC11649929 intra-paper candidate was visually inspected at high resolution (`read_file`, `MediaResolution="high"`):
- **Cross-paper IF template matches (`PMC12528421` vs `PMC12627490`, *Nat Commun* 2025)**: Companion `AS160-imKO` and `TBC1D1-imKO` papers share the same black-background 2×4 white-grid IF layout (`DAPI | PAX7 | EdU/MYOD1/Ki67 | Merge`); Inferno diffmaps and CLAHE zooms confirm all myofibers and nuclei are distinct — [plate_26](plates/plate_26_cross_paper_PMC12528421_PMC12627490.jpg), [plate_31](plates/plate_31_cross_paper_PMC12528421_PMC12627490.jpg), [plate_33](plates/plate_33_cross_paper_PMC12528421_PMC12627490.jpg), [plate_35](plates/plate_35_cross_paper_PMC12528421_PMC12627490.jpg), [plate_38](plates/plate_38_cross_paper_PMC12528421_PMC12627490.jpg), [plate_40](plates/plate_40_cross_paper_PMC12528421_PMC12627490.jpg).
- **Cross-paper schematic icon (`PMC13671750` vs `PMC13748538`)**: Reused Golgi cartoon diagram — [plate_25](plates/plate_25_cross_paper_PMC13671750_PMC13748538.jpg).
- **Single-channel vs Merge (`PMC9270398` Fig7)**: Same `Ppary mRNA` red channel paired with its own `Merge` — [plate_12](plates/plate_12_intra_paper_PMC9270398_PMC9270398.jpg), [plate_15](plates/plate_15_intra_paper_PMC9270398_PMC9270398.jpg).
- **Bar charts, confusion matrices, condition tables, and distinct IF panels**: All visually cleared as distinct data — [plate_13](plates/plate_13_intra_paper_PMC13748538_PMC13748538.jpg), [plate_17](plates/plate_17_intra_paper_PMC8809606_PMC8809606.jpg), [plate_18](plates/plate_18_intra_paper_PMC8809606_PMC8809606.jpg), [plate_23](plates/plate_23_intra_paper_PMC4705965_PMC4705965.jpg), [plate_24](plates/plate_24_intra_paper_PMC4705965_PMC4705965.jpg), [plate_27](plates/plate_27_intra_paper_PMC4705965_PMC4705965.jpg), [plate_28](plates/plate_28_intra_paper_PMC4705965_PMC4705965.jpg), [plate_30](plates/plate_30_intra_paper_PMC13748538_PMC13748538.jpg), [plate_32](plates/plate_32_intra_paper_PMC12528421_PMC12528421.jpg), [plate_36](plates/plate_36_intra_paper_PMC12592035_PMC12592035.jpg), [plate_39](plates/plate_39_cross_paper_PMC4958281_PMC4705965.jpg), [plate_extra_01](plates/plate_extra_01_PMC5320548_srep43245-f7_p0_vs_srep43245-f7_p1.jpg)–[plate_extra_08](plates/plate_extra_08_PMC12592035_g004_p9_vs_g004_p10.jpg), [plate_hflip_09](plates/plate_hflip_09_PMC4705965.jpg), [plate_hflip_12](plates/plate_hflip_12_PMC4958281.jpg).
