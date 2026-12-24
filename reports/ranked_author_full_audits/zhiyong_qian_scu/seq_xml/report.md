# Modality 2 Audit Report — Rank 142 (`overall_rank 144`): Zhiyong Qian (钱志勇)

- **Institution**: State Key Laboratory of Biotherapy, West China Hospital, Sichuan University
- **ORCID**: `0000-0003-2992-6424` | **OpenAlex**: `A5025816379`
- **Seeds**: `10.1038/s41467-025-56507-4` (Excel), `10.7150/thno.19680` (Image)
- **Audit Timestamp (UTC)**: `2026-12-24T13:50:32Z`

## 1. Corpus Disambiguation & Denominators
- Merged EuropePMC candidate pool (`orcid=105`, `name_scu=368`, `init_scu=46`, `all_name=540`, `seeds=2`): **547** unique records
- **Clean verified corpus**: **360** papers (`exact_orcid_xml=56`, `verified_seed=2`, `exact_name_scu_aff_domain=158`, `exact_name_legacy_first_aff_scu_domain=143`, `exact_name_chengdu_domain=1`)
- **Rejected homonyms / unverified**: **187** (`non_scu_homonym=107`, `unverified_affiliation=53`, `no_pubmed_xml_unverified=19`, `author_name_mismatch_in_xml=8`)
  - *Key disambiguation catch*: Retracted paper `10.1155/2021/5551325` (`PMID 33997005`, `RetractionIn Biomed Res Int. 2024;2024:9761507`) was strictly **rejected as `non_scu_homonym`** and NOT attributed to Zhiyong Qian (SCU).
- **Era split** (`n=360`): `pre_2010`: 48, `2010_2015`: 116, `2016_2020`: 67, `2021_2026`: 129
- **Role split** (`n=360`): `first`: 1, `middle`: 82, `second_last`: 62, `last`: 215
- **Full-text / ESM coverage**: `127` clean papers with PMCID (`115` OA); **119** JATS XMLs downloaded & parsed; **38** AWS S3 `.docx/.xlsx` ESM files downloaded & parsed.

## 2. Executive Modality 2 Verdict
- **Confirmed `L1` (fabrication / retraction / primer mismatch)**: **0**
- **Confirmed `L2` (ICLAC v14 Table-1 primary lab-use misidentified cell line)**: **2 papers** (both senior author!)
- **Primer / siRNA / shRNA / sgRNA BLAST mismatches**: **0**
- **Clinical / ML Math & `statcheck` inconsistencies**: **0** (`0` inline `t/F/r/chi2` tests reported)
- **Retractions / EoCs in verified corpus**: **0** retractions, **0** EoCs (**12** primary papers with PubMed `ErratumIn` notices; **20** notice-linked records total including `ErratumFor` pairs)
- **Live Crossref notice check on seeds**: `10.1038/s41467-025-56507-4` (clean), `10.7150/thno.19680` (clean)

## 3. Confirmed `L2` ICLAC v14 Table-1 Findings (0% FP Manually Adjudicated)
| PMCID | DOI | Year | Journal | Qian Role | Reported Cell | ICLAC v14 Entry | Contaminant | Status |
|---|---|---|---|---|---|---|---|---|
| `PMC10907778` | `10.1016/j.mtbio.2024.100980` | 2024 | *Materials Today Bio* | `last` | `LO2` | `L-02` (`ICLAC-00575`, Table 1) | `HeLa` (`CVCL_0030`) | `L2` confirmed primary lab use |
| `PMC8177784` | `10.1111/cas.14903` | 2021 | *Cancer Science* | `second_last` | `LO2` | `L-02` (`ICLAC-00575`, Table 1) | `HeLa` (`CVCL_0030`) | `L2` confirmed primary lab use |

Both papers explicitly cultured `LO2` as "normal human liver" / hepatocyte controls in Methods; ICLAC v14 Table 1 classifies `L-02`/`LO2` (`ICLAC-00575`) as having **no authentic stock** (STR profile matches **HeLa**).

## 4. `L3` Info-Only ICLAC Mentions & Purged False Positives
- **`L3` info-only / review / Table-2 mentions**: 7 papers (notably `PMC3329521` mentions `KB` and `Tca8113` only in Discussion citing Ref. 32; `PMC11672279` and `PMC5436517` use Table-2 `U-87 MG`; 4 review articles cite `U-87 MG`, `BIU-87`, or `MDA-MB-435`).
- **False positives purged**: 8 token classes (`HEK` in `HEK-293/293T`, `McCoy` in `McCoy's 5A` medium, `AO` = acridine orange, `FL` = fluorescence/Florida, `T-1` = T1-weighted MRI, `K5` = Wyatt detector cell, `RB` = repaired bone/scaffold, `NCI` in `NCI-H929`).

## 5. Primer / siRNA / shRNA / sgRNA BLAST Verification
- BLASTed **157** unique primer/siRNA/shRNA/sgRNA sequences (`blastn-short -num_threads 4`) against `human_transcripts` (715 hits) and `mouse_transcripts` (761 hits).
- Exact/near-exact hits: **70** / 157. Non-hits are ChIP genomic primers (`PMC11672279` `Primer1..10`) or SARS-CoV-2 viral primers (`PMC8907557`).
- All 7 flagged label-vs-symbol pairs were verified as official mouse gene-alias synonyms (`Fizz1`=`Retnla`, `YM-1`=`Chil4`, `Puma`=`Bbc3`, `Noxa`=`Pmaip1`), and the 2 regex-classified `siRNA` entries in `PMC6993219` are exact `VIM` PCR primers.

## 6. PubMed Errata in Verified Corpus (`ErratumIn` Primary Papers)
- `2025` `10.1039/d4cc06730d` (`PMID 40036055`, role=`last`, *Chemical communications (Cambridge, England)*): Chem Commun (Camb). 2026 Jun 23;62(48):12188. doi: 10.1039/d6cc90175a.
- `2025` `10.1016/j.bioactmat.2024.10.021` (`PMID 39534788`, role=`last`, *Bioactive materials*): Bioact Mater. 2026 May 27;64:865-866. doi: 10.1016/j.bioactmat.2026.05.032.
- `2025` `10.1016/j.bioactmat.2025.02.014` (`PMID 40028237`, role=`last`, *Bioactive materials*): Bioact Mater. 2026 Feb 17;61:290-311. doi: 10.1016/j.bioactmat.2026.02.007.
- `2021` `10.1016/j.bioactmat.2020.05.005` (`PMID 33005821`, role=`last`, *Bioactive materials*): Bioact Mater. 2024 Jun 14;40:275-279. doi: 10.1016/j.bioactmat.2024.06.006.
- `2020` `10.1016/j.bioactmat.2020.04.002` (`PMID 32346657`, role=`last`, *Bioactive materials*): Bioact Mater. 2020 Jun 30;6(1):297-298. doi: 10.1016/j.bioactmat.2020.05.005.
- `2020` `10.1038/s41586-020-2599-8` (`PMID 32726802`, role=`middle`, *Nature*): Nature. 2021 Feb;590(7844):E23. doi: 10.1038/s41586-020-03108-4.
- `2020` `10.1038/s41401-020-0372-z` (`PMID 32123302`, role=`last`, *Acta pharmacologica Sinica*): Acta Pharmacol Sin. 2021 May;42(5):844. doi: 10.1038/s41401-020-0464-9.
- `2019` `10.1021/acsami.8b20364` (`PMID 30628437`, role=`middle`, *ACS applied materials & interfaces*): ACS Appl Mater Interfaces. 2022 Jan 26;14(3):4808-4809. doi: 10.1021/acsami.1c25198.
- `2019` `10.1021/acs.nanolett.9b03968` (`PMID 31610656`, role=`middle`, *Nano letters*): Nano Lett. 2026 Aug 19;26(32):10927-10928. doi: 10.1021/acs.nanolett.6c03283.
- `2018` `10.7150/thno.21693` (`PMID 29896308`, role=`middle`, *Theranostics*): Theranostics. 2019 Jul 17;9(19):5443. doi: 10.7150/thno.37524.
- `2016` `10.1016/j.biomaterials.2016.08.016` (`PMID 27561883`, role=`last`, *Biomaterials*): Biomaterials. 2021 Feb;269:120375. doi: 10.1016/j.biomaterials.2020.120375.
- `2016` `10.1002/smll.201503320` (`PMID 26914158`, role=`middle`, *Small (Weinheim an der Bergstrasse, Germany)*): Small. 2020 Apr;16(13):e2001267. doi: 10.1002/smll.202001267.
- `2009` `10.1111/j.1582-4934.2009.00693.x` (`PMID 19220579`, role=`middle`, *Journal of cellular and molecular medicine*): J Cell Mol Med. 2009 Sep;13(9B):4084
