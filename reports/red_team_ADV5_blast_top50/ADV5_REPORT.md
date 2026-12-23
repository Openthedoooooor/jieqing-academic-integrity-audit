# Red-Team ADV-5：Top-50 最高影响力 BLAST/引物 L1 论文对抗性红队复核报告

> **执行环境**：R1 (`Lu-1`, 本地 `hm_refseq_rna` `blastn-short` + Crossref/PubMed/EuropePMC Live API + Ensembl REST `GRCh38`/`GRCm39` ±10 kb gDNA & `chr:MT` 坐标复核)。已排除 `BH-BLAST-VERIFY` 已审的 6 篇黄波论文。

## 一、核心裁决汇总（n = 50）

| 裁决等级 | 篇数 | 占比 | 含义 |
|---|---:|---:|---|
| 🔴 `PRIORITY_CONFIRMED_MISMATCH` | **40** | **80.0%** | 经 RefSeq RNA + gDNA/chrMT + 同义词 + 文献状态四重锁定，确认为真实错基因/嵌合对/F==R/NC劫持/错物种 |
| 🟠 `QUALIFIED_AMBIGUOUS_OR_HEADER_MISLABEL` | **6** | **12.0%** | 存在客观序列或标签差异，但存在良性解释（如表头物种误标、1-nt 缺失笔误、序列退化无确凿脱靶） |
| 🔵 `ALREADY_CORRECTED_OR_EOC_OR_RETRACTED` | **4** | **8.0%** | 期刊已正式发布 Correction/Erratum 通知 |
| ❌ `RETRACT_CLAIM_FP` | **0** | **0.0%** | 彻底假阳性（ChIP 启动子/官方同义词/异构体/提取错误） |

- **严格存活率（🔴 / 50）**：**`80.0%`（40/50）**
- **非假阳性率（(🔴+🟠+🔵) / 50）**：**`100.0%`（50/50，0 篇纯假阳性）**
- **未更正活跃异常（🔴+🟠）**：**`46 / 50`（92.0%）**

## 二、关键对抗性发现（纠偏与降级明细）

### 1. 🔵 已发布期刊更正（4 篇）
- **#01** `10.1186/s12943-019-1079-y` (*Molecular Cancer*, 2019, `PMID 31619268`) → 2026 Correction `10.1186/s12943-026-02719-1` (`PMID 42436539`)；原线索仅为 `GAPDH` 1-nt 缺失笔误。
- **#07** `10.1186/1476-4598-10-10` (*Molecular Cancer*, 2011, `PMID 21276221`) → 2026 Correction `10.1186/s12943-026-02709-3` (`PMID 42393733`)；原错配真实（`GAPDH → PTEN`, 75 bp, 0/0 mm）。
- **#22** `10.1186/s13045-024-01643-5` (*JHO*, 2024, `PMID 39696364`) → 2025 Correction `10.1186/s13045-025-01685-3` (`PMID 40102959`)；原错配真实（`SLC38A2 → Mouse Slc38a2`, 134 bp, 0/0 mm）。
- **#24** `10.1038/s41392-023-01560-y` (*STTT*, 2023, `PMID 37553374`) → 2023 Correction `10.1038/s41392-023-01599-x`；原错配真实（`mouse vcam1 → Mouse Col1a1`, 163 bp, 0/0 mm）。

### 2. 🟠 保守降级 / 存在良性解释（6 篇）
- **#05** `10.1038/s42255-022-00642-5` (*Nature Metabolism*, 2022, `PMID 36192599`)：标称 Human `ARRDC1`，虽 0/0 mm 命中 Mouse `Arrdc1` (197 bp)，但距人类 `ARRDC1` 仅 2 mm。
- **#13** `10.1038/s41467-022-29401-6` (*Nature Communications*, 2022, `PMID 35361799`)：`mouse p65 (Rela)` shRNA 实命中 Human `RELA` (0/21 mm)；因全文混用人鼠模型，存表头误标可能。
- **#28** `10.1038/s41419-025-07438-x` (*Cell Death & Disease*, 2025, `PMID 39979265`)：标称 Human `CD44`，命中 Mouse `Cd44` (1/1 mm，前序报 Rat `Cd44` 0/0 mm)；摘要仅见小鼠模型，存表头误标可能。
- **#31** `10.15252/emmm.201911002` (*EMBO Mol Med*, 2020, `PMID 32239625`)：唯一异常为小鼠 `Gapdh` 反向引物 1-nt 缺失笔误。
- **#37** `10.1038/cddis.2014.518` (*Cell Death & Disease*, 2014, `PMID 25476897`)：`human_only` 论文中 `HPRT` 与 `GAPDH` 两对引物均 0/0 mm 匹配小鼠，符合表头物种误标特征（类比 `CAN-21-0753`）。
- **#45** `10.7150/thno.13350` (*Theranostics*, 2016, `PMID 26877785`)：`Pfn1` siRNA 距 `Pfn1` 达 6 mm 且无任何 0–2 mm 确凿脱靶基因，属序列损坏/笔误候选。

### 3. 线粒体基因组（`chr:MT`）假阳性排除核验
- 对 `#36` (`10.1038/s41467-024-50878-w`, *Nat Commun* 2024) 与 `#33/#35` (*Adv Sci* 2024) 的 `±10 kb` 查询覆盖了整条 16.6 kb 线粒体环状 DNA，故经 Ensembl 精确坐标复核：
  - 人类 `MT-ND1` (`3307..4262`) 实打 `6450..6530`（**`MT-CO1`**, `5904..7445`）；`MT-ND2` (`4470..5511`) 实打 `15254..15343`（**`MT-CYB`**, `14747..15887`）。
  - 小鼠 `mt-Co3` (`8607..9390`) 实打 `8104..8292`（**`mt-Atp6`**, `7927..8607`）。
  - 结论：**均非假阳性，100% 确证为真实错基因（🔴）**。

## 三、Top-50 完整对抗性裁决表

| # | 裁决 | 期刊 (年) | DOI | PMID | 文献状态 | 标称靶标 | R1 实测命中 | 裁决依据 |
|---:|:---:|---|---|---|---|---|---|---|
| 1 | 🔵 | Molecular Cancer (2019) | `10.1186/s12943-019-1079-y` | `31619268` | CORRECTION | GAPDH | F->Mouse:Gm29667(1/21 mm) | 已发2026年Correction(10.1186/s12943-026-02719-1, PMID 42436539)；原线索仅为GAPDH反向引物1-nt缺失笔误(human_only, lncrna) |
| 2 | 🔴 | Science Translational Medicine (2025) | `10.1126/scitranslmed.adr4458` | `40203081` | CLEAN | Mouse Ifng | Mouse Ifnb1 (ref/NM_010510.2/, 0/0 mm, 124 | 3对引物均R1复核0/0 mm错配：Ifng→Ifnb1(124 bp)、Tgfb→Tgfbr2(103 bp)、Il8→Cxcl15(108 bp，小鼠无Il8直系同源) |
| 3 | 🔴 | Signal Transduction and Targeted Therapy (2023) | `10.1038/s41392-023-01685-0` | `37925421` | CLEAN | si-hnRNPA2B1#1 | F->Human:LOC105379130(3/21 mm) | si-hnRNPA2B1#1正义/反义链逐字相同(F==R=GCAATTCATTGAGCGCATTTT)，且距HNRNPA2B1≥3 mm，无法形成有效siRNA双链 |
| 4 | 🔴 | Signal Transduction and Targeted Therapy (2020) | `10.1038/s41392-020-0155-5` | `32371956` | CLEAN | MCU (siMCU) | F->Human:MCUR1(0/19 mm) | siMCU正反链0/19 mm完全匹配Human MCUR1而非MCU（不同基因） |
| 5 | 🟠 | Nature Metabolism (2022) | `10.1038/s42255-022-00642-5` | `36192599` | CLEAN | Human ARRDC1 (LX-2 cells) | Mouse Arrdc1 (ref/NM_001162485.1/, 0/0 mm, | 标称Human ARRDC1(LX-2细胞)，实测0/0 mm匹配Mouse Arrdc1(197 bp)，但距人类ARRDC1仅2 mm，且摘要物种未明，存在跨物种设计或表头误标可能 |
| 6 | 🔴 | Nature Immunology (2025) | `10.1038/s41590-024-02059-6` | `39881000` | CLEAN | CCL2 (human) | F->Human:CCL2(0/20 mm) | CCL2引物对呈嵌合体：F→Human CCL2(0 mm)，R→Human S100A4(0 mm, 同向plus链)，无法扩增CCL2 |
| 7 | 🔵 | Molecular Cancer (2011) | `10.1186/1476-4598-10-10` | `21276221` | CORRECTION | GAPDH | Human PTEN (ref/NM_001304718.2/, 0/0 mm, 7 | 已发2026年Correction(10.1186/s12943-026-02709-3, PMID 42393733)；原错配本身真实(标称GAPDH→实测Human PTEN 0/0 mm, 75 bp) |
| 8 | 🔴 | JHO (2022) | `10.1186/s13045-022-01388-z` | `36527118` | CLEAN | CD206 (human) | Human TGFB1 (ref/NM_000660.7/, 0/0 mm, 86  | 标称human CD206，实测F/R均0/0 mm匹配Human TGFB1(86 bp) |
| 9 | 🔴 | Nature (2025) | `10.1038/s41586-025-08656-1` | `40011786` | CLEAN | NC (non-target control micro | F->Mouse:Bbx(0/23 mm) | Nature 2025小鼠受精卵显微注射非靶向阴性对照NC siRNA(23 nt含TT)竟0/23 mm完全匹配小鼠真实基因Bbx(NM_027444.3) |
| 10 | 🔴 | Signal Transduction and Targeted Therapy (2021) | `10.1038/s41392-021-00822-x` | `34916489` | CLEAN | Mouse Pfkl | Mouse Pck1 (ref/NM_011044.3/, 0/0 mm, 179  | 双错配：Mouse Pfkl→Pck1(0/0 mm, 179 bp)且Human Mafk→MAFF(0/0 mm, 189 bp) |
| 11 | 🔴 | eLife (2019) | `10.7554/elife.47454` | `31290742` | CLEAN | ALP (bone ALPL) | Human ALPP (ref/NM_001632.5/, 0/0 mm, 81 b | 骨型ALP(ALPL)引物对0/0 mm扩增胎盘型ALPP(81 bp，chr1 vs chr2非同义词)；另有Piezo1 1-nt笔误 |
| 12 | 🔴 | Nature Communications (2016) | `10.1038/ncomms13608` | `27905400` | CLEAN | Fn14 (TNFRSF12A) | Human CIP2A (ref/NM_020890.3/, 0/0 mm, 130 | 标称Fn14(TNFRSF12A)，实测0/0 mm扩增Human CIP2A(130 bp) |
| 13 | 🟠 | Nature Communications (2022) | `10.1038/s41467-022-29401-6` | `35361799` | CLEAN | mouse p65 (Rela) shRNA #1 | F->Human:RELA(0/21 mm) | 标称mouse p65 (Rela) shRNA #1/#2，实测均0/21 mm匹配Human RELA(距小鼠5–6 mm)；因论文同时使用人鼠模型(species_hint=both)，存在表头物种误标可能 |
| 14 | 🔴 | Journal of Experimental Medicine (2018) | `10.1084/jem.20171116` | `29339449` | CLEAN | hYAP (YAP1) | Human NYAP1 (ref/NM_173564.4/, 0/0 mm, 117 | 双错配：hYAP(YAP1)→Human NYAP1(0/0 mm, 117 bp)且mGAPDH→精子型Gapdhs(0/0 mm, 213 bp) |
| 15 | 🔴 | Nature Communications (2015) | `10.1038/ncomms9471` | `26419610` | CLEAN | Actin (human ACTB) | Human PUM1 (ref/NM_014676.3/, 0/0 mm, 211  | 标称human Actin(ACTB)，实测0/0 mm扩增Human PUM1(211 bp) |
| 16 | 🔴 | Nature Communications (2021) | `10.1038/s41467-021-21963-1` | `33782401` | CLEAN | RAD51 | F->Human:RAD51(0/22 mm) | RAD51引物F==R逐字相同，且hPRMT9引物对0/0 mm扩增FBXO11(171 bp) |
| 17 | 🔴 | Nature Communications (2024) | `10.1038/s41467-024-45712-2` | `38351096` | CLEAN | CD40 (Human, NM_001250.6) | Human CD40LG (ref/NM_000074.3/, 0/0 mm, 11 | 多重硬错配(18条记录)：CD40→CD40LG(119 bp受体/配体)、MUC1→MUC12(141 bp)、Pdcd1lg2→Cd274(238 bp) |
| 18 | 🔴 |  (2019) | `10.1016/j.immuni.2019.09.006` | `31628053` | CLEAN | Human TGFB1 | Human BMP7 (ref/NM_001719.3/, 0/0 mm, 160  | 标称Human TGFB1，实测0/0 mm扩增Human BMP7(160 bp) |
| 19 | 🔴 | Nature Communications (2024) | `10.1038/s41467-024-54081-9` | `39521768` | CLEAN | GZMB (Mouse 4T1 tumor) | Human GZMB (ref/NR_144343.2/, 0/0 mm, 110  | mouse_only论文中4T1小鼠肿瘤GZMB引物对0/0 mm精确匹配Human GZMB(110 bp，GRCh38 chr14实测确认) |
| 20 | 🔴 | STTT (2022) | `10.1038/s41392-022-01127-3` | `36068203` | CLEAN | siNC (Mouse negative control | F->Mouse:Spp1(0/19 mm) | 阴性对照siNC正义链0/19 mm完全匹配Mouse Spp1(NM_001204201.1) |
| 21 | 🔴 | Cell Research (2014) | `10.1038/cr.2014.36` | `24662483` | CLEAN | Rad51 (RAD51) | F->Human:RAD51C(0/19 mm) | Rad51(RAD51) siRNA pool全部3条序列均0/19 mm匹配旁系基因Human RAD51C |
| 22 | 🔵 | Journal of Hematology & Oncology (2024) | `10.1186/s13045-024-01643-5` | `39696364` | CORRECTION | SLC38A2 (Human CRC DLD1/HCT1 | Mouse Slc38a2 (ref/NM_001355633.1/, 0/0 mm | 已发2025年Correction(10.1186/s13045-025-01685-3, PMID 40102959)；原错配本身真实(human SLC38A2→Mouse Slc38a2 0/0 mm, 134 bp) |
| 23 | 🔴 | Nature Communications (2025) | `10.1038/s41467-025-63377-3` | `40858620` | CLEAN | GFP | Human RB1 (ref/NM_001407165.1/, 0/0 mm, 13 | GFP引物对0/0 mm扩增Human RB1(133 bp)；MAX引物对错配FBXO31/PANX2 |
| 24 | 🔵 | Signal Transduction and Targeted Therapy (2023) | `10.1038/s41392-023-01560-y` | `37553374` | CORRECTION | mouse vcam1 | Mouse Col1a1 (ref/NM_007742.4/, 0/0 mm, 16 | 已发2023年Correction(10.1038/s41392-023-01599-x)；原错配本身真实(mouse vcam1→Mouse Col1a1 0/0 mm, 163 bp) |
| 25 | 🔴 | Clinical Cancer Research (2023) | `10.1158/1078-0432.ccr-22-3836` | `36951687` | CLEAN | OASL | Human OAS1 (ref/NM_001032409.3/, 0/0 mm, 1 | OASL→Human OAS1(122 bp, 0/0 mm)；RAD51引物F==R逐字相同；hPRMT9→FBXO11(171 bp, 0/0 mm) |
| 26 | 🔴 | Cell Discovery (2023) | `10.1038/s41421-023-00578-4` | `37488127` | CLEAN | Sh3bp5 | Mouse Sh3bp5l (ref/NM_024480.5/, 0/0 mm, 1 | Mouse Sh3bp5→Sh3bp5l(0/0 mm, 131 bp) |
| 27 | 🔴 | Molecular Cancer (2019) | `10.1186/s12943-019-1037-8` | `31221168` | CLEAN | LBCS-2 (lncRNA LBCS FRET oli | F->Mouse:Actg1(0/24 mm) | FRET探针LBCS-2→ACTC1/Actg1(0/24 mm)；AR-2/AR-3→RNU6-1(0/22 mm)，系误粘贴内参序列 |
| 28 | 🟠 | Cell Death & Disease (2025) | `10.1038/s41419-025-07438-x` | `39979265` | CLEAN | CD44 (Human) | Mouse Cd44 (ref/NM_009851.2/, 1/1 mm, 156  | 标称Human CD44(HKC-8细胞)，实测Mouse Cd44 1/1 mm(156 bp，前序报告为Rat Cd44 0/0 mm)；摘要仅见小鼠模型(mouse_only)，保守降级为物种误标候选 |
| 29 | 🔴 | Protein & Cell (2020) | `10.1007/s13238-020-00728-4` | `32504224` | CLEAN | MCP1 (CCL2) | Human CCL20 (ref/NM_004591.3/, 0/0 mm, 102 | 7行连续错位(Excel行偏移)：MCP1→CCL20、CCL20→IL1A、IL1A→IL1B、IL1B→MMP3、CCL5→IFIT1、ISG56→MX1，全部0/0 mm确认 |
| 30 | 🔴 | Advanced Science (2023) | `10.1002/advs.202206663` | `37404090` | CLEAN | SLC25A25 | Human SLC22A5 (ref/NM_001308122.2/, 0/0 mm | Human SLC25A25→SLC22A5(0/0 mm, 234 bp) |
| 31 | 🟠 | EMBO Molecular Medicine (2020) | `10.15252/emmm.201911002` | `32239625` | CLEAN | GAPDH (Gapdh) | F->Mouse:Gapdh(1/21 mm) | 唯一线索为小鼠Gapdh反向引物1-nt缺失笔误(正向引物1/21 mm匹配Gapdh)，非错基因/跨物种硬造假，保守降级 |
| 32 | 🔴 | Nature Communications (2024) | `10.1038/s41467-024-51232-w` | `39134530` | CLEAN | ECHS1 (human) | F->Human:ECHS1(0/25 mm) | ECHS1引物对呈嵌合体：F→Human ECHS1(0 mm)，R→Human GAPDH(0 mm, minus链) |
| 33 | 🔴 | Advanced Science (2024) | `10.1002/advs.202308786` | `38696610` | CLEAN | human TNFAIP3-siRNA-1 | F->Mouse:Tnfaip3(0/19 mm) | 4条跨物种siRNA(hTNFAIP3-1/2/3→mTnfaip3 0 mm，mGlut1→hSLC2A1 0 mm) + mt-Co3→mt-Atp6(chrMT 8104..8292属mt-Atp6 7927..8607，非mt-Co3 8607..9390) |
| 34 | 🔴 | Journal of Experimental Medicine (2020) | `10.1084/jem.20192083` | `32324863` | CLEAN | Mouse Ifna4 | Mouse Ifnb1 (ref/NM_010510.2/, 0/0 mm, 138 | Mouse Ifna4→Ifnb1(0/0 mm, 138 bp)；Ifit3反向引物错配Mouse Ccl22(0 mm) |
| 35 | 🔴 | Advanced Science (2024) | `10.1002/advs.202407346` | `39499780` | CLEAN | mouse Glut1 (Slc2a1) siRNA i | F->Human:SLC2A1(0/21 mm) | 含mGlut1双链→hSLC2A1(0/21 mm) + hTNFAIP3→mTnfaip3(0 mm) + mt-Co3→mt-Atp6(chrMT 8104..8292) |
| 36 | 🔴 | Nature Communications (2024) | `10.1038/s41467-024-50878-w` | `39107301` | CLEAN | Human MT-ND1 | F->Mouse:Lrp1(5/20 mm) | chrMT坐标复核确证非假阳性：标称MT-ND1(3307..4262)实hit 6450..6530(MT-CO1)；标称MT-ND2(4470..5511)实hit 15254..15343(MT-CYB) |
| 37 | 🟠 | Cell Death & Disease (2014) | `10.1038/cddis.2014.518` | `25476897` | CLEAN | HPRT (HPRT1) | Mouse Hprt1 (ref/NM_013556.2/, 0/0 mm, 240 | 论文为human_only，但HPRT与GAPDH两对引物均0/0 mm匹配小鼠(240/258 bp)，符合表头物种误标模式(类似CAN-21-0753) |
| 38 | 🔴 | Mol Cancer (2026) | `10.1186/s12943-026-02581-1` | `41634790` | CLEAN | si-RAB7A | F->Human:IMMP2L(0/19 mm) | si-RAB7A(human) 0/19 mm完全匹配Human IMMP2L(NM_001350964.3) |
| 39 | 🔴 | Cancer Research (2018) | `10.1158/0008-5472.can-17-3719` | `29764867` | CLEAN | Itgb3 (RT-qPCR) | F->Mouse:Itgb3(0/19 mm) | Itgb3引物F==R逐字相同；Human GAPDH→GAPDHS(0/0 mm, 116 bp) |
| 40 | 🔴 | Signal Transduction and Targeted Therapy (2024) | `10.1038/s41392-024-01790-8` | `38654010` | CLEAN | h-CDX2 | Mouse Actb (ref/NM_007393.5/, 0/0 mm, 598  | h-CDX2→Mouse Actb(0/0 mm, 598 bp)；h-INS正反链同为plus链无法扩增 |
| 41 | 🔴 | Theranostics (2019) | `10.7150/thno.30707` | `31754401` | CLEAN | Ep300 (p300) | F->Mouse:Crebbp(0/21 mm) | Ep300(p300) shRNA双发卡均0/21 mm匹配旁系Crebbp(CBP)；另有Tnf无匹配 |
| 42 | 🔴 | Cell Death & Disease (2020) | `10.1038/s41419-019-2221-x` | `31932581` | CLEAN | chREBP (Human OC cells) | F->Mouse:Mlxipl(0/20 mm) | chREBP引物F==R逐字相同且0 mm匹配Mouse Mlxipl；SREBP2→Mouse Srebf2(0/0 mm, 131 bp) |
| 43 | 🔴 | Signal Transduction and Targeted Therapy (2024) | `10.1038/s41392-023-01727-7` | `38263084` | CLEAN | β-actin (mouse) | Mouse Acta2 (ref/NM_007392.3/, 0/0 mm, 103 | Mouse β-actin→Acta2(α-SMA, 0/0 mm, 103 bp) |
| 44 | 🔴 | Cell Research (2016) | `10.1038/cr.2016.16` | `26823206` | CLEAN | Mex3D (MEX3D) | F->Human:MEX3A(0/19 mm) | Mex3D shRNA 0/19 mm匹配旁系Human MEX3A |
| 45 | 🟠 | Theranostics (2016) | `10.7150/thno.13350` | `26877785` | CLEAN | profilin-1 (Pfn1) | F->Human:PPFIBP1(5/20 mm) | 标称小鼠Pfn1 siRNA，实测距Pfn1达6 mm且无任何0–2 mm脱靶基因(最佳Inhbb 4 mm/PPFIBP1 5 mm)，属序列损坏/笔误候选，缺确凿拷贝错配证据 |
| 46 | 🔴 | Signal Transduction and Targeted Therapy (2020) | `10.1038/s41392-020-0140-z` | `32327643` | CLEAN | Cul2 (Human siRNA) | F->Human:UBE2M(0/25 mm) | Human Cul2 siRNA 0/25 mm匹配Human UBE2M(Ubc12) |
| 47 | 🔴 | EMBO Reports (2020) | `10.15252/embr.202050308` | `32644293` | CLEAN | FOXP3 | Human EOMES (ref/NM_001278183.2/, 0/0 mm,  | Human FOXP3→EOMES(0/0 mm, 231 bp) |
| 48 | 🔴 | EMBO Reports (2024) | `10.1038/s44319-024-00237-z` | `39256595` | CLEAN | Bglap (Osteocalcin) | Mouse Runx2 (ref/NM_009820.6/, 0/0 mm, 207 | Mouse Bglap(Osteocalcin)→Runx2(0/0 mm, 207 bp) |
| 49 | 🔴 | Nature Communications (2021) | `10.1038/s41467-021-25227-w` | `34389728` | CLEAN | Centlein / Cntln (mouse, chr | F->Mouse:Pzp2(0/23 mm) | Mouse Cntln(chr4)双CRISPR sgRNA(含GGG/TGG PAM)均0/23 mm匹配Mouse Pzp/Pzp2(chr6) |
| 50 | 🔴 | Nature Communications (2022) | `10.1038/s41467-022-30338-z` | `35534502` | CLEAN | TCF20 | Human IFIT1 (ref/NM_001270930.2/, 0/0 mm,  | Human TCF20→IFIT1(0/0 mm, 236 bp) |
