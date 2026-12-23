# R2 24核零镜像 C65–C93 临床医院与高危中心全分辨率图像取证报告（Wave-5）

- **生成时间**：2026-12-16 09:53:33
- **计算引擎**：R2 24核全分辨率 RootSIFT + FLANN（GRAY + RGB 单通道/伪彩 `R↔G`）+ RANSAC（`Orig / HFlip / VFlip / Rot90 / Rot180`）+ 双重 `HP-NCC / Bio-HP-NCC` + 零镜像最新 S3 版本锁定 + **强制 300-DPI 原始发表 PDF / 4K 原生无损差分图复核 + 100% 人工视觉核验（0% FP）**
- **严格去重隔离基线**：下载前合并排除全项目既往图像审计池 **`3,130` 篇 PMCID**（覆盖 Waves 1–4、Agent 17/19、GPU W1–W3 `s3_fast_feeder*`、C47、`pi_01..pi_20`，精准拦截 `29` 篇重叠候选）、Retraction Watch **`65,565` 条撤稿 DOI** 及 **`1,172` 篇重名/非通讯作者论文**，确保 Wave-5 **`150/150` 篇全部为严格零重叠未撤稿 OA 新论文**。

## 一、核心审计结论总览（100% 实证清白分母 + 0% 假阳性）

| 核心指标 | Wave-5 实测数值 | 说明 |
|---|---:|---|
| 审计高危中心 / 课题组 | **6 组（均为 `CHINA_LED`）** | 空军军医大学（FMMU）、首医附属医院群（天坛/安贞/宣武/友谊）、深圳三校（SZU/SUSTech/SIAT）、北大医学部基础医学院、复旦上医+南京鼓楼、厦大张杰/周大旺+齐鲁杨其峰+同济戈宝学 |
| 严格零重叠未撤稿 OA 新论文 | **150 / 150 篇（100%）** | 全部成功提取图像（注：`w5_02` 含 1 对同文预印本+正式版 `PMC12458547`/`PMC12781658` 已实证排除） |
| 提取全分辨率新图 / 荧光面板 | **6,665 张新图（744 张荧光图）** | 零镜像锁定预跳过 `20` 个旧 S3 版本、`4` 个 MD5 重复与 `1` 个超大补充 TIF |
| 全分辨率图像对总筛查量 | **2,705,580 对** | 跨论文 `2,567,612` 对 + 论文内 `137,968` 对；Stage-2 RANSAC 精检 `12,000` 对 |
| 候选初筛命中 / 人工视觉复核 | **357 / 357（100.0%）** | 跨论文 `79`、跨图 `125`、图内子图 `153`；100% 人工核验 + 17 篇深度 XML 核查 + 5 篇强制 300-DPI PDF / 4K 无损差分图精验 |
| **新发现未勘误 L1 / L2 图像铁证** | **0 篇 / 0 篇（0% FP）** | 5 个高度疑似初筛候选在 300-DPI PDF 与 4K 原生无损差分图复核下全部证伪排除，坚守零误报底线 |
| **全清白实验室 / 全清白论文分母** | **6 / 6 组（100.0%）｜150 / 150 篇（100.0%）** | 推动全项目累计人工复核图像审计语料突破 **`2,415` 篇（0.0% FP）**，强力再验证**跨模态解耦定律** |

## 二、分中心诚实分母与清白率汇总表

| 池编号 | 来源归属 | 目标 PI / 中心 | 新论文数 | 提取新图 | 筛查图像对数 | 视觉复核候选 | 未勘误 L1 | 未勘误 L2 | 清白分母 | 最终结论 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `w5_01_fmmu_serial_hubs` | `CHINA_LED` | Ya-Yun Wang / Lina Niu / Shengxi Wu / Jinliang Xing / Xingan Wu (王亚云 / 牛丽娜 / 武胜昔 / 邢金良 / 吴兴安) | 25/25 | 1289 | 642,622 | 50/50 | **0** | 0 | 25/25 (100.0%) | CLEAN (25/25 = 100.0%) |
| `w5_02_ccmu_hosps_hubs` | `CHINA_LED` | Yaou Liu / Yulin Li / Jie Du / Zhenzhen Chen / Junwei Hao / Yonggen Jia (刘亚欧 / 李玉琳 / 杜杰 / 陈真真 / 郝峻巍 / 贾永根) | 25/25 | 1061 | 360,157 | 121/121 | **0** | 0 | 25/25 (100.0%) | CLEAN (25/25 = 100.0%) |
| `w5_03_szu_sustech_siat_hubs` | `CHINA_LED` | Wei-Guo Zhu / Peng Huang / Feng Rao / Keqiang Ye (朱卫国 / 黄鹏 / 饶枫 / 叶克强) | 25/25 | 1108 | 447,201 | 29/29 | **0** | 0 | 25/25 (100.0%) | CLEAN (25/25 = 100.0%) |
| `w5_04_pku_hsc_basic_hubs` | `CHINA_LED` | Ying Wang / Weijuan Yao / Kai Wang / Lemin Zheng (王应 / 姚伟娟 / 王凯 / 郑乐民) | 25/25 | 874 | 263,331 | 26/26 | **0** | 0 | 25/25 (100.0%) | CLEAN (25/25 = 100.0%) |
| `w5_05_fudan_shmc_drumtower_hubs` | `CHINA_LED` | Chao Zhao / Rong Zhang / Guoxiang Cai / Huixiong Xu (Fudan SHMC) + Jun Xie / Chang Liu / Song Liu (Nanjing Drum Tower) | 25/25 | 1121 | 467,251 | 96/96 | **0** | 0 | 25/25 (100.0%) | CLEAN (25/25 = 100.0%) |
| `w5_06_xmu_jiezhang_qilu_yang` | `CHINA_LED` | Jie Zhang / Dawang Zhou (XMU) + Qifeng Yang (Qilu Hosp SDU) + Baoxue Ge (Tongji Univ) | 25/25 | 1212 | 525,018 | 35/35 | **0** | 0 | 25/25 (100.0%) | CLEAN (25/25 = 100.0%) |

## 三、强制 300-DPI 原始 PDF / 4K 原生无损差分图零误报阻断记录（8 大关键案例）

Wave-5 再次证明：**仅依赖 640–900 px 缩放图的 SIFT/HP-NCC 阈值极易产生看似逼真的条带/动物/柱图假阳性，唯有强制回溯 300-DPI 原始发表 PDF 与 4K 原生无损图逐像素差分，才能确保 0.0% 假阳性！**

- **`PMC6434841`**（*J Exp Clin Cancer Res* 2019，Jinliang Xing* / Tingting Ren* (FMMU)｜核验手段：`Native 4323x2598 Lossless MOESM3 Diffmap`）：Low-res CV flagged Fig S2c BEL7402 vs MHCC97L beta-actin (6 lanes, HP-NCC=0.995). Mandatory native 4323x2598 pure-gel crop & 5x Inferno diffmap proved distinct band vertical positions, lane-1/lane-4 curvatures, and background gradients (SIFT=0/14) -> STRICTLY REJECTED AS BENIGN (0% FP).
- **`PMC7286819`**（*Oncogene* 2020，Wei-Guo Zhu* (SZU)｜核验手段：`Native 4961x4134 Lossless MOESM5 Diffmap + 2026 Erratum Audit`）：CV flagged Fig S4A PCAF(WT) vs PCAF(KO) FLAG & beta-actin (untouched by July 2026 Correction 10.1038/s41388-026-03881-y which only fixed Fig 1H/2F). Mandatory native 4961x4134 strip-by-strip 5x Inferno diffmap proved high HP-NCC stemmed from crisp 1px rectangular borders while actual FLAG and beta-actin band shapes (lanes 1, 4, 5, 8) are genuinely distinct -> STRICTLY REJECTED AS BENIGN (0% FP).
- **`PMC6274649`**（*Cell Research* 2018，Dawang Zhou / Qiao Wu* (XMU)｜核验手段：`300-DPI Original PDF p.10 Strip-by-Strip Diffmap`）：CV flagged Fig 7d PBS+SSZ/ID10 vs PBS+SSZ/ID2 GSDME/Tubulin blots (HP-NCC=0.894). Mandatory 300-DPI PDF p.10 alignment & 4x Inferno diffmap revealed distinct band profiles across GSDME-FL, GSDME-N, and IB:Tubulin (lane-1 slope & lane-6 curvature differ cleanly) -> STRICTLY REJECTED AS BENIGN (0% FP).
- **`PMC6498137`**（*Advanced Science* 2019，Peng Huang* (SZU) / Weibo Cai* / Quan-Yong Luo*｜核验手段：`300-DPI Original PDF p.7 8-Timepoint ECC Red-Cyan Overlay`）：CV flagged Fig 6A 24h/48h/72h/96h PIT mice (Raw-NCC up to 0.884). Mandatory 300-DPI PDF p.7 clean-cropped sub-pixel Euclidean ECC & Red-Cyan overlays across all 28 pairs proved brightfield HP-NCC=0.014-0.146 with clear ear/paw/body displacement between consecutive days in the 3-slot IVIS nose-cone stage -> STRICTLY REJECTED AS BENIGN (0% FP).
- **`PMC12233908`**（*PLOS Biology* 2025，Jie Zhang* (XMU, 81925010)｜核验手段：`300-DPI Original PDF p.4 + Official S1 Data.xlsx Audit`）：CV flagged Fig 1H (Hippocampus 3M) vs Fig 1J (Hippocampus 6M) Gnb5 bar charts. Mandatory 300-DPI PDF p.4 diffmap + official pbio.3003259.s009.xlsx proved distinct data points (3M 5xFAD: 0.478, 0.365, 0.093, 0.215 vs 6M 5xFAD: 0.438, 0.358, 0.203, 0.084) -> REJECTED ON IMAGE MODALITY (0% FP). Note: incidental Excel cross-check flagged minor Fig 1A duplicate WT cells & Fig 1J plot-vs-xlsx dot drift for separate Source Data triage.
- **`PMC12781658 vs PMC12458547`**（*Cardiovasc Diabetol vs Research Square Preprint* 2025，Jie Du* / Lei Wang* (CCMU Anzhen)｜核验手段：`Cross-Paper Preprint-vs-Published Version Audit (78/79 cross-paper hits)`）：All 78 cross-paper CV hits in w5_02 stemmed from PMC12458547 (Research Square preprint DOI 10.21203/rs.3.rs-7556256/v1, UpdateIn) vs PMC12781658 (published Cardiovascular Diabetology DOI 10.1186/s12933-025-03030-x) of the exact same study -> BENIGN PREPRINT-PUBLISHED PAIR.
- **`PMC11730363 & PMC8726603`**（*Cell Metab / Autophagy* 2021 / 2025，Fudan / Tongji Baoxue Ge｜核验手段：`Publisher S3 Online-Color vs Print-BW Mirror Artifact (73 diff-fig hits)`）：PMC11730363 (64 hits) and PMC8726603 (9 hits, *_OC.jpg vs *_PB.jpg) store both online-color and grayscale print versions of identical figures in the same S3 bucket -> BENIGN PUBLISHER PACKAGING ARTIFACT.
- **`PMC8718665 & PMC4550387 & PMC9285571 & PMC12464868`**（*Redox Biol / PLoS ONE / J Pineal Res / Anim Models Exp Med* 2015-2025，Ya-Yun Wang* / Weijuan Yao* / Shengxi Wu* / Zhenzhen Chen*｜核验手段：`Full-Figure Visual & Caption Verification`）：PMC8718665 explicitly labels shared SNI baseline sample IDs ('Mito No. 73', 'Vac No. 279') across Fig 2 & Fig 8; PMC4550387 matched on empty green-channel headers ('Nuclei/F-actin/Merged') while cells differ; PMC9285571 Neurofilament blots and PMC12464868 log[ACH] vs log[SNP] curves are visually distinct -> ALL BENIGN.

## 四、科学方法学与跨模态解耦定律启示

1. **跨模态解耦定律（Modality Decoupling Law）的跨波次硬核印证**：在覆盖 FMMU、首医附属医院群、深圳三校、北大医学部基础医学院、复旦上医/南京鼓楼与厦大/齐鲁/同济的 6 大 C65–C93 临床与 Excel-L1 高危中心（150 篇新论文、270.6 万对全分辨率图像）中，未检出 1 例确凿的跨论文或论文内摄影/WB/荧光图复制铁证（150/150 图像清白）。这与 Wave-1、Wave-2、Wave-4 形成高度一致的实证规律——**在现代大型 OA 期刊与临床医院高危中心中，数据异常高度向原始表格（Source Data `.xlsx`）、引物序列与统计图表偏移，而非粗放的原图拷贝**。
2. **跨模态线索顺带提示（不计入图像 L1）**：在为验证 *PLOS Biology* 2025（`PMC12233908`，厦大 `Jie Zhang*`）Fig 1H vs 1J 而下载官方 `pbio.3003259.s009.xlsx` 时，顺带观测到 `Fig 1A` 存在精确重复的 Wildtype 浮点单元格（如 `Gnb5` / `Gna11` 列 `Wildtype-3 == Wildtype-5`）及 `Fig 1J` 散点与表格数值存在轻微漂移，已留存记录供 Source Data 专项模态复核，严格不混入本图像取证报告的命中统计。

---
*本报告由 R2 24核零镜像全分辨率图像取证管线（Wave-5）自动汇总并经 357/357 全量人工视觉及 300-DPI 原始发表 PDF / 4K 原生无损图逐项复核生成。*