# Cluster C56 四枢纽深度扩核科学诚信审计报告

> **生成时间（UTC）**：`2026-12-15T19:57:55Z` ｜ **重叠校验**：与 C10、C26、C39、C5、C18、C23、C16 及全库历史已核查名单 **0% 重叠**（预排除 `1,938` DOIs / `836` PMCIDs / `1,572` PMIDs，所有 C26 触发种子论文均严格不计入新增分子与分母）｜ **核验标准**：逐单元格原始值 + Raw OOXML `<f>` 公式 + 论文已发表图注/Methods + 线性标定整格校验（**0% 误报**）。

## 一、核心审计结论与诚实干净分母总览

本次 C56 针对 Cluster C26 暴露的 4 组高危跨校/同校种子课题组开展全口径（2016–2026 / 2018–2026）未撤稿公开源数据与 PMC XML 扩核审查。共精准消歧 **`166`** 篇论文（并剔除厦门大学化学学院同名作者 `Qiao Wu` 2 篇 CO₂ 电还原论文 `PMID37039072 / PMID33155428`），严格排除种子/先验已审/综述共 **`41`** 篇后，获得 **`125`** 篇**全新未撤稿原创研究论文**；其中成功获取并完成 9 层零超时 Excel 源数据全审 **`24`** 篇（共 **`115`** 个 `.xlsx` 工作簿），其余 **`101`** 篇无公开 Excel 源数据或付费墙论文全部登记于 `need_institutional_pdf.csv`。

- **新增人工逐单元格复核确认异常**：**`6` 篇全新未撤稿 L1**（`0` L2 / `0` L3），涵盖 **1 篇主刊 *Nature*（2017）**、**1 篇 *Cell Research*（2025）**、**1 篇 *JCI*（2025）**、**1 篇 *The EMBO Journal*（2023）**、**1 篇 *Science China Life Sciences*（2022）** 与 **1 篇 *Acta Pharmaceutica Sinica B*（2023）**。
- **诚实干净分母**：**`18 / 24`（`75.0%`）** 经 9 层扫描及良性排除后**完全干净（CLEAN）**；11 组良性统计/离散/标定/Prism/同工型信号全部经手工核验排除（见第四节）。
- **统计学聚集对比（对比 C26 独立纯厦大基线 `2/44 = 4.55%` L1，`95.45%` 干净）**：
  - **Hub C56-A（林圣彩院士 / 张宸崧）**：新增 **`4 / 9 = 44.44%`** L1（对比纯厦大基线 Fisher 精确检验 **`P = 0.005437`，OR = `16.80`**）；即使严格限定林/张通讯主导新增论文，仍为 **`3 / 7 = 42.86%`**（`P = 0.01476`，OR = `15.75`）；若合并 C26 已审种子与干净论文，该团队全口径源数据异常率达 **`6 / 14 = 42.86%`**（`P = 0.001562`，OR = `15.75`），且包含 **3 篇未撤稿主刊 *Nature*（2017、2025a、2025b）**！
  - **Hub C56-B（吴乔）**：新增 **`1 / 6 = 16.67%`** L1（`5/6 = 83.33%` 干净，含 *Nature Cell Biology* 2024 共 14 份源数据工作簿完全干净）；唯一新增 L1 为 *JCI* 2025（`PMC12435844`，吴乔/陈航姿共同通讯，FIG. S5C 键盘中区 `(4, 5, 6)` 缺失 `P = 4.20 × 10^-21`）。
  - **Hub C56-C（万国辉 / 中山大学药学院合作网）**：新增 **`1 / 8 = 12.50%`** L1（`7/8 = 87.50%` 干净）。**客观归属说明**：万国辉作为末位通讯作者的 **3 篇新审源数据论文（*Gut* 2021、*EMBO J* 2020、*Mol Cancer* 2019）全部 CLEAN**；新增 L1（*APSB* 2023 `PMC10466008`，CRISPR 筛查表 `31/156` 活体 `=I9*2.1` / `=L15*2.1` FDR 公式造假 + `10` 个 `#NUM!` 报错）中万国辉为中间作者，通讯作者为中山大学肿瘤防治中心刘然义及中山大学药学院卜宪章、彭振望。
  - **Hub C56-D（南方医科大学 周东方）**：全口径扩增消歧 `46` 篇 SMU 论文（`38` 篇全新未撤稿），其中 *Nature Communications* 2024（`PMC10761715`）源数据（18 张表）核查为 **`0 / 1` L1（CLEAN）**；其余 `37` 篇纳米生物材料期刊论文均无公开 Excel 源数据，已全量登记待机构 PDF/图像核查。
  - **全组汇总**：新增 **`6 / 24 = 25.0%`**（Wilson 95% CI: `12.0%–44.9%`，对比纯厦大基线 `P = 0.019385`，OR = `7.00`）。

## 二、四枢纽量化统计表（per_hub_stats.csv）

| 枢纽 | 检索年份 | 触发种子（已排除） | 原始消歧 | 排除数 | 新增未撤稿 | 源数据已审 (xlsx数) | 新增 L1 | 干净数 (干净率) | L1率 (95% CI) | Fisher P (vs纯厦大基线) | 待PDF | RW撤稿 / Errata |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Sheng-Cai Lin & Chen-Song Zhang (XMU LifeSci)** | 2016-2026 | PMC12222012 & PMC12222023 (Twin Nature 2025 L1s) | 48 | 18 | 30 | 9 (69) | **4** | 5 (55.56%) | 44.44% (18.88–73.34%) | 0.005437 (OR=16.80) | 21 | 0 / 4 |
| **Qiao Wu (XMU LifeSci)** | 2016-2026 | PMC9584821 (Nat Metab 2022 L1) | 27 | 5 | 22 | 6 (21) | **1** | 5 (83.33%) | 16.67% (3.01–56.35%) | 0.324286 (OR=4.20) | 16 | 0 / 1 |
| **Guohui Wan (SYSU PharmSci)** | 2018-2026 | PMC11742432 (Nat Commun 2025 L1 P<1e-700) | 45 | 10 | 35 | 8 (24) | **1** | 7 (87.5%) | 12.5% (2.24–47.09%) | 0.400724 (OR=3.00) | 27 | 0 / 3 |
| **Dongfang Zhou (Southern Medical Univ)** | 2018-2026 | PMC13002906 (Nat Commun 2026 L1) | 46 | 8 | 38 | 1 (1) | **0** | 1 (100.0%) | 0.0% (0.0–79.35%) | 1.0 (OR=0.00) | 37 | 0 / 1 |
| **Cluster C56 Pooled (All 4 Hubs, 0% Overlap)** | 2016-2026 | 5 C26 seed L1s + 36 prior/review/homonym exclusions | 166 | 41 | 125 | 24 (115) | **6** | 18 (75.0%) | 25.0% (12.0–44.9%) | 0.019385 (OR=7.00) | 101 | 0 / 9 |

## 三、全部 6 项全新未撤稿 L1 核验实锤明细（0% 误报，0% 重叠）

### C56-A-001 — `PMC5544942`（2017 *Nature*，DOI: `10.1038/nature23275`）
- **枢纽与署名角色**：C56-A 厦门大学生命科学学院 林圣彩院士 / 张宸崧 ｜ 匹配学者：`Sheng-Cai Lin & Chen-Song Zhang` [`LAST (Senior Corresponding)`] ｜ 通讯归属：`Sheng-Cai Lin (XMU); Chen-Song Zhang (co-first/core lab)`
- **发表状态与异常类别**：`UNRETRACTED` ｜ 级别：**`L1`** ｜ 类别：`intra_row_sample_duplication_n_inflation` ｜ 置信度：`0.999`
- **源数据文件**：`41586_2017_BFnature23275_MOESM12_ESM.xlsx (Source Data to Extended Data Fig. 7)`
- **中文客观核验摘要**：【主刊 Nature 2017 未撤稿 L1】Extended Data Fig. 7d（HEK293T 细胞 siGFP Unstarved 组 Mander's 共定位系数，公开标注 n=57）源数据 Sheet1 第 9 行中，连续 16 个单细胞测量值（T9:AI9）与同一行前端 C9:R9 100% 逐位完全复制（0.41, 0.39, 0.22, 0.36, 0.38, 0.49, 0.36, 0.45, 0.40, 0.63, 0.56, 0.41, 0.45, 0.49, 0.43, 0.45），导致样本量由真实 41 例人为膨胀至论文发表的 n=57（+39.0%，P < 1e-20）并直接计入 ANOVA 统计（0 公式硬编码）。
- **可复现技术坐标与证据**：`Sheet1!C9:R9 == Sheet1!T9:AI9 (16/16 consecutive 2-decimal single-cell Mander's overlap coefficients verbatim duplicated within row R9 'd | siGFP Unstarved', 0 formulas; published caption explicitly states n=57 for siGFP unstarved in Extended Data Fig. 7d, matching the 57 total cells C9:BG9 including the 16 duplicated cells; random match probability P < 1e-20).`

### C56-A-002 — `PMC12690099`（2025 *Cell Research*，DOI: `10.1038/s41422-025-01195-4`）
- **枢纽与署名角色**：C56-A 厦门大学生命科学学院 林圣彩院士 / 张宸崧 ｜ 匹配学者：`Sheng-Cai Lin & Chen-Song Zhang` [`LAST (Senior Corresponding)`] ｜ 通讯归属：`Sheng-Cai Lin & Chen-Song Zhang (XMU)`
- **发表状态与异常类别**：`UNRETRACTED` ｜ 级别：**`L1`** ｜ 类别：`multi_experiment_exact_constant_offset_zero_variance` ｜ 置信度：`0.998`
- **源数据文件**：`zip_Source_Data_Fig._4.xlsx, zip_Source_Data_Fig._S10.xlsx, zip_Source_Data_Fig._S11.xlsx`
- **中文客观核验摘要**：【Cell Research 2025 未撤稿 L1】主图 Fig. 4m vs Fig. S10a（抗 CD8 耗竭实验 n=25）、Fig. S11a vs S11b（JHH-7 裸鼠原位瘤 n=37）及 Fig. S11g vs S11h（Huh7 裸鼠原位瘤 n=34）三套独立动物实验共 96/96 只小鼠（7/7 实验组）中，每只小鼠的“肝重 - 瘤重”（非瘤残余肝重）均呈现零方差的组内精确常数（SD=0.0000：抗 CD8 三组恒为 1.100/0.908/0.930 g；JHH-7 Veh 16/16 恒为 1.180 g、Aldo 21/21 恒为 0.830 g，致瘤重与肝重标准差完全一致且 P 值由 0.2259 ns 变为 0.0075 **；Huh7 Veh 17/17 恒为 1.110 g、Aldo 17/17 恒为 0.940 g，P 值由 0.1329 ns 变为 <0.0001 ****）；而同一论文其余 4 套完全相同的原位肝癌实验（Fig. 1f/S5b、2f/S6m、4n/S10n、S15b/S15c）96/97 只小鼠均呈现正常个体差异（0.47–1.59 g），且 Methods 对常数加减法零披露（0 公式硬编码）。
- **可复现技术坐标与证据**：`Exact mouse-by-mouse (liver_weight - tumor_weight) across 3 experiments (96/96 mice, 7/7 arms, 0 formulas): (1) Main Fig. 4m vs Fig. S10a (anti-CD8): Veh(n=8) ALL diff=1.1000 g, Aldo(n=9) ALL diff=0.9080 g, Aldo+anti-CD8(n=8) ALL diff=0.9300 g; (2) Fig. S11a vs S11b (JHH-7): Veh(n=16) ALL diff=1.1800 g (identical SD=0.6785, Range=1.82), Aldo(n=21) ALL diff=0.8300 g (identical SD=0.6387, Range=2.05), shifting t-test P=0.2259 (ns) to P=0.0075 (**); (3) Fig. S11g vs S11h (Huh7): Veh(n=17) ALL diff=1.1100 g (SD=0.7629), Aldo(n=17) ALL diff=0.9400 g (SD=0.3237), shifting Mann-Whitney P=0.1329 (ns) to P<0.0001 (****). Contrasts directly with 4 sibling orthotopic HCC experiments in the SAME paper (Fig. 1f/S5b, 2f/S6m, 4n/S10n, S15b/S15c) showing 96/97 distinct biological residual liver weights (0.47-1.59 g); zero methodological disclosure in full text or MOESM11 PDF.`

### C56-A-003 — `PMC9068507`（2022 *Science China Life Sciences*，DOI: `10.1007/s11427-021-2099-7`）
- **枢纽与署名角色**：C56-A 厦门大学生命科学学院 林圣彩院士 / 张宸崧 ｜ 匹配学者：`Sheng-Cai Lin & Chen-Song Zhang` [`CO-LAST (Co-Corresponding linsc@xmu.edu.cn)`] ｜ 通讯归属：`Sheng-Cai Lin (linsc@xmu.edu.cn) & Zhanxiang Wang (wangzx@xmu.edu.cn), XMU`
- **发表状态与异常类别**：`UNRETRACTED` ｜ 级别：**`L1`** ｜ 类别：`cross_cytokine_entire_sheet_duplication_and_cross_metabolite_splice` ｜ 置信度：`0.999`
- **源数据文件**：`11427_2021_2099_MOESM5_ESM.xlsx`
- **中文客观核验摘要**：【Sci China Life Sci 2022 未撤稿 L1】林圣彩院士共同通讯（linsc@xmu.edu.cn）的 COVID-19 代谢物细胞因子风暴论文源数据 MOESM5_ESM.xlsx（0 公式）存在双重硬实锤：(1) 不同细胞因子整表 100% 复制：Figure.4F IL-10 与 Figure.4F IL-17A（2-QC 给药 10h，4 个剂量组 0/20/60/200 mg/kg）全部 49/49 个单元格逐位完全一致（如 20mg/kg: 1.8, 0, 2.49, 0, 1.02, 10.07, 25.42；60mg/kg: 0.84, 4.06, 29.69, 9.1, 3.77；200mg/kg: 10.94, 0.84, 26.35, 13.71）；(2) 跨代谢物跨时间点拼贴：Figure.4F IL-6（2-QC, 10h）中 15/43（34.9%）个非整数 2 位小数数值（含 200 mg/kg 组 10/12 只小鼠）与完全不同化学物及时间点的 Figure.4D IL-6（agmatine, 1h, 1/3 mg/kg）完全一致（292.87, 1098.37, 120.29, 219.55, 299.63, 631.28, 83.24, 182, 121.15, 588.85, 205.91, 40.97 等），且 4E TNF（putrescine 2h）与 4F TNF（2-QC 10h）共享 9 个 2 位小数精确值。
- **可复现技术坐标与证据**：`(1) 49/49 cells (100%) identical between Figure.4F IL-10 and Figure.4F IL-17A across all 4 doses (0, 20, 60, 200 mg/kg, 0 formulas) representing two distinct cytokines; (2) 15/43 non-integer 2-decimal values (34.9%) in Figure.4F IL-6 (2-QC, 10h — including 10/12 mice in 200 mg/kg: 292.87, 1098.37, 120.29, 219.55, 299.63, 631.28, 83.24, 182, 121.15, 588.85) match Figure.4D IL-6 (agmatine, 1h, 1 & 3 mg/kg) verbatim, plus 9 exact 2-decimal overlaps between 4E TNF (putrescine 2h) and 4F TNF (2-QC 10h). Confirmed distinct metabolites & timepoints directly from published PMC9068507.1.pdf Figure 4 caption (p.7).`

### C56-A-004 — `PMC10577635`（2023 *The EMBO Journal*，DOI: `10.15252/embj.2023113743`）
- **枢纽与署名角色**：C56-A 厦门大学生命科学学院 林圣彩院士 / 张宸崧 ｜ 匹配学者：`Chen-Song Zhang` [`CO-LAST (Non-Corresponding Collaborator; Sole Corresp = Jing Zhang, WHU)`] ｜ 通讯归属：`Jing Zhang (Wuhan University, jing_zhang@whu.edu.cn); Chen-Song Zhang is penultimate non-corresponding co-author`
- **发表状态与异常类别**：`UNRETRACTED` ｜ 级别：**`L1`** ｜ 类别：`cross_group_mouse_trajectory_exact_duplication` ｜ 置信度：`0.999`
- **源数据文件**：`44318_2023_BFEMBJ2023113743_MOESM6_ESM.zip::Figure3/3G.xlsx`
- **中文客观核验摘要**：【EMBO J 2023 未撤稿 L1（外部合作署名，唯一通讯作者为武汉大学 Jing Zhang；张宸崧为倒数第二非通讯作者）】Figure 3G（MDA-MB-231 裸鼠异种移植瘤生长曲线，n=6/组，第 6/9/12/15/18/21/24 天连续 7 次游标卡尺测算瘤体积，0 公式）源数据 3G.xlsx 中，Ctrl+shEglN1 对照组第 4 号小鼠（E2:E8）与不同基因型实验组 EglN1 Δβ2β3+shEglN1 第 3 号小鼠（P2:P8）连续 7/7 个时间点精确至小数点后 4 位 100% 逐位完全一致（26.6955, 20.1465, 26.568, 34.656, 43.706, 67.626, 143.2585；随机重合概率 P < 1e-25）。客观责任归属明确区分：通讯主导方为武汉大学 Jing Zhang 团队。
- **可复现技术坐标与证据**：`Figure3/3G.xlsx::Sheet1!E2:E8 ('Ctrl+shEglN1' mouse #4) == P2:P8 ('EglN1 Δβ2β3+shEglN1' mouse #3): all 7/7 consecutive caliper tumor-volume measurements across Days 6, 9, 12, 15, 18, 21, 24 bit-identical to 4 decimals [26.6955, 20.1465, 26.568, 34.656, 43.706, 67.626, 143.2585], 0 formulas, P < 1e-25. Attribution clearly separates sole corresponding author Jing Zhang (jing_zhang@whu.edu.cn) from non-corresponding collaborator Chen-Song Zhang.`

### C56-B-001 — `PMC12435844`（2025 *Journal of Clinical Investigation*，DOI: `10.1172/jci188872`）
- **枢纽与署名角色**：C56-B 厦门大学生命科学学院 吴乔 ｜ 匹配学者：`Qiao Wu` [`CO-LAST (Co-Corresponding qiaow@xmu.edu.cn)`] ｜ 通讯归属：`Hang-Zi Chen (chenhz@xmu.edu.cn), Qiao Wu (qiaow@xmu.edu.cn), Xianming Deng (xmdeng@xmu.edu.cn), XMU`
- **发表状态与异常类别**：`UNRETRACTED` ｜ 级别：**`L1`** ｜ 类别：`keyboard_digit_mashing_center_row_deficit` ｜ 置信度：`0.999`
- **源数据文件**：`jci-135-188872-s029.xlsx::Figure S5 (FIG. S5C)`
- **中文客观核验摘要**：【JCI 2025 未撤稿 L1】吴乔与陈航姿共同通讯（qiaow@xmu.edu.cn / chenhz@xmu.edu.cn）的 STING 细胞焦亡论文全本源数据（17 张工作表，0 公式）中，仅 Figure S5 :: FIG. S5C（R4–R5 共 30 个 6 位小数硬编码 LDH 释放值）出现极端异常的双手顶行键盘乱敲数字分布：全部 179 位小数数字中，中区键 {4, 5, 6} 仅出现 5 次（2.79% vs 理论期望 30.0% = 53.7 次，精确二项检验 P = 4.20 × 10^-21；其中 '4' 仅 1 次、'5' 仅 2 次、'6' 仅 2 次），而两侧键 {1, 2, 3, 7, 8, 9} 占比高达 165/179（92.18%），伴随高频重复三连键型（817×5, 172×4, 371×3, 781×3, 237×3, 923×3, 281×3，如 43.187101, 44.817201, 17.28171, 17.897121, 17.187182, 44.817235, 45.817281）；同期同一工作簿其余 12 张小数丰富工作表 {4,5,6} 频率均完全正常（27.7%–33.8%），且已排除 Fig. S5G/2I 线性标定整格及 Fig. 1A/3/S1/S3 的 qPCR 2^(-ΔΔCt) 与 k/896 良性离散重合（零误报）。
- **可复现技术坐标与证据**：`jci-135-188872-s029.xlsx::Figure S5 R4-R5 (FIG. S5C, 30 hardcoded 6-decimal floats, 0 formulas): 179 fractional digits with counts {'0':9,'1':47,'2':31,'3':18,'4':1,'5':2,'6':2,'7':22,'8':33,'9':14}; {4,5,6}=5/179 (2.79% vs 30.0% uniform, exact binomial P = 4.196e-21); {1,2,3,7,8,9}=165/179 (92.18%); repeated 3-digit typing motifs 817(5x), 172(4x), 371(3x), 781(3x), 237(3x), 923(3x), 281(3x). Every other decimal-rich sheet in the same workbook shows normal {4,5,6} rates (27.7%-33.8%). Benign calibration lattices in FIG. S5G (exact step 0.006518539) & FIG. 2I (half-integer lattice) and qPCR 2^(-ΔΔCt) / k/896 ties in Fig. 1A/3/S1/S3 verified and explicitly dismissed.`

### C56-C-001 — `PMC10466008`（2023 *Acta Pharmaceutica Sinica B*，DOI: `10.1016/j.apsb.2023.05.017`）
- **枢纽与署名角色**：C56-C 中山大学药学院 万国辉（含同院合作网） ｜ 匹配学者：`Guohui Wan` [`MID (Non-Corresponding Co-Author; Corresp = Ran-Yi Liu SYSUCC, Xianzhang Bu & Zhenwang Peng SYSU PharmSci)`] ｜ 通讯归属：`Ran-Yi Liu (liury@sysucc.org.cn, SYSUCC), Xianzhang Bu (phsbxzh@mail.sysu.edu.cn, SYSU PharmSci), Zhenwang Peng (pzhenw@mail.sysu.edu.cn, SYSU PharmSci)`
- **发表状态与异常类别**：`UNRETRACTED` ｜ 级别：**`L1`** ｜ 类别：`live_ooxml_fabrication_formula_fdr_scaling` ｜ 置信度：`1.0`
- **源数据文件**：`mmc2.xlsx::library_sgrna_summary`
- **中文客观核验摘要**：【APSB 2023 未撤稿 L1（活体 Excel 造假公式实锤；注：万国辉为中间作者，通讯作者为同校中山大学肿瘤防治中心刘然义及中山大学药学院卜宪章、彭振望）】CRISPR/Cas9 去泛素化酶（DUB）筛选汇总表 mmc2.xlsx::library_sgrna_summary（共 156 条 sgRNA）中，I 列（FDR）存在 31/156（19.9%）个活体 Excel 乘数造假公式：(1) 排名前 7 的最显著耗竭基因（R2–R8: ADRM1, ATXN7L3, USP18, USP3, BABAM1, UBC, USP8）的 FDR 单元格 I2:I8 并非统计学检验输出，而是直接套用公式 '=I9*2.1' 至 '=I15*2.1'（将下方 7 个完全不同基因 TANK, YOD1, USP3, USP34, VCPIP1, USP4, USP16 的 FDR 硬乘 2.1）并级联驱动 J2:J8（=-LOG10(I2)）；(2) R30–R43（PSMD14 等 14 个基因）的 FDR 套用 '=I16*2.1' 至 '=I29*2.1'；(3) R44–R53（TRAF2, OTUD5 等 10 个基因）因下拉错位套用 '=L15*2.1' 至 '=L24*2.1'（引用空白 L 列），导致 FDR=0 并在 J44:J53 产生 10 个 #NUM! 公式报错！注：万国辉作为末位通讯作者的 3 篇可核查源数据论文（Gut 2021 / EMBO J 2020 / Mol Cancer 2019）本次均核查为 CLEAN。
- **可复现技术坐标与证据**：`mmc2.xlsx::library_sgrna_summary (156 data rows): 31/156 FDR cells in Col I contain live OOXML scaling formulas (21 '=I{k}*2.1' + 10 '=L{k}*2.1'): (1) Top 7 hits R2-R8 (ADRM1, ATXN7L3, USP18, USP3, BABAM1, UBC, USP8): I2:I8 = '=I9*2.1'..'I15*2.1' multiplying 7 unrelated genes' FDRs by 2.1 and feeding J2:J8 '=-LOG10(I2)'; (2) R30-R43 (14 genes starting PSMD14): I30:I43 = '=I16*2.1'..'I29*2.1'; (3) R44-R53 (10 genes starting TRAF2): I44:I53 = '=L15*2.1'..'L24*2.1' referencing blank Col L -> FDR=0 -> 10 literal '#NUM!' errors in Col J (-Log10FDR). Attribution strictly records Guohui Wan as MID co-author and Ran-Yi Liu / Xianzhang Bu / Zhenwang Peng (SYSU) as corresponding authors.`

## 四、诚实干净论文清单与 11 项良性信号排除留痕（0% 误报保障）

### 4.1 经 9 层审查确认完全干净（CLEAN）的新增源数据论文（18 / 24 篇）
- **C56_A_ShengCai_Lin_ChenSong_Zhang（5 篇 CLEAN）**：PMC11442470 (2024 Cell research, 2 xlsx)；PMC10624847 (2023 Cell research, 1 xlsx)；PMC10435237 (2023 eLife, 8 xlsx)；PMID33664495 (2021 Nature cell biology, 14 xlsx)；PMC7672079 (2020 Nature communications, 5 xlsx)
- **C56_B_Qiao_Wu（5 篇 CLEAN）**：PMC12974909 (2026 Journal of extracellular vesicles, 1 xlsx)；PMC12822405 (2026 Advanced science (Weinheim, Baden-Wurttemberg, Germany), 1 xlsx)；PMID38997456 (2024 Nature cell biology, 14 xlsx)；PMC10709431 (2023 Cell research, 2 xlsx)；PMC5333363 (2017 Nature communications, 2 xlsx)
- **C56_C_Guohui_Wan（7 篇 CLEAN）**：PMC13598008 (2026 Molecular biomedicine, 2 xlsx)；PMC10188588 (2023 Nature communications, 2 xlsx)；PMC9931553 (2023 Molecular therapy : the journal of the American Society of Gene Therapy, 3 xlsx)；PMC9513443 (2022 Acta pharmaceutica Sinica. B, 3 xlsx)；PMC8355885 (2021 Gut, 5 xlsx)；PMC7298296 (2020 The EMBO journal, 5 xlsx)；PMC6437932 (2019 Molecular cancer, 3 xlsx)
- **C56_D_Dongfang_Zhou（1 篇 CLEAN）**：PMC10761715 (2024 Nature communications, 1 xlsx)

### 4.2 经逐格/标定/图注复核排除的良性信号留痕（全部未计入异常）

| 枢纽 | 论文 | 自动化初筛信号 | 人工复核排除依据（为何系良性） |
|---|---|---|---|
| C56-A | PMC10624847 (2023 Cell Research) | 6 exact proteomics row matches (IP IgG) | MaxQuant/Mascot shared protein-group isoforms (same Group ID: HS71A/B, RSMB/N, ARF3/1, DEF1/3, IF1AY/X, RAP1A/B) — 100% benign. |
| C56-A | PMC10435237 (2023 eLife) | 4-cell -0.001 offset in Fig. 3D Day 0/2 OD600 | Spans boundary across two unrelated groups (sgNC+vector vs 197-580+239-580) in narrow 0.095-0.106 baseline noise — random coincidence. |
| C56-A | PMID33664495 (2021 Nat Cell Biol) | 36 signals across 14 workbooks (lane 1..6 + Fig. 6d) | Sequential lane/week indices (1..6) + raw-to-Prism reshaped data table on same sheet Fig. 6d (with live =AVERAGE formulas) — benign. |
| C56-A | PMC7672079 (2020 Nat Commun) | kbd2 asc 17/25 (.67) in MOESM6 Sheet1 | IRS of p-Tyr795-lipin-1 is 3-pathologist average of integer scores (k/3 -> .33 / .67); '.67' matches ascending keyboard pair '67' — benign quantization. |
| C56-A | PMC5544942 (2017 Nature) MOESM10 | 0 h column repeated across 0..25 mM glucose | Shared 0 h pre-treatment baseline dish (mean=1.0000) before switching to different glucose concentrations — standard protocol (distinct from L1 MOESM12 R9 intra-row copy!). |
| C56-A | PMC12690099 (2025 Cell Research) Fig. 1b/2b/S1/S15m | Prism ANOVA Mean Diff & SE of diff repeats | GraphPad Prism exports identical Mean Diff columns in both summary and detailed ANOVA blocks — benign (distinct from L1 96-mouse Fig. 4m/S10a & S11a/b/g/h constant-offset anomaly!). |
| C56-B | PMC12974909 (2026 JEV) & PMC5333363 (2017 Nat Commun) | eq3/tail_splice/offset on .3333/.6667 IRS columns | 3-pathologist average of integer IHC IRS scores (k/3 discrete grid 0..12) — benign quantization. |
| C56-B | PMC12435844 (2025 JCI) Fig. 1A / 2I / 3 / S1 / S3 / S5G / S5K | 9-dec qPCR ties, k/896 plate ratios, linear pH/calcein lattices | Verified exact step 0.006518539 in S5G, half-integer lattice in Fig. 2I, 2^(-ΔΔCt) for 0.01-rounded Ct in Fig. 3/S1/S3, and k/896 optical ratios in Fig. 1A — all cleanly dismissed (ONLY FIG. S5C P=4.20e-21 two-hand keyboard-mashing retained as L1!). |
| C56-C | PMC7298296 (2020 EMBO J) | 1 single seq6 hit at row D21529 (6.45679) | Single occurrence across >21,529 rows (random expectation ~0.22) — benign. |
| C56-C | PMC6437932 (2019 Mol Cancer) | GSE11612 gds_count=0 in text | Probable minor citation typo for GSE11812 (which IS live and cited in the same paper: cancer cell line expression panel) — logged as non-L1 informational note only. |
| C56-D | PMC10761715 (2024 Nat Commun) | eq3_float on Supplementary Fig. 13 area row (2.577312, 2.6847) | Catheter surface area = cut length (23-26 mm integer increments) × πD (0.107388 cm) — benign geometric quantization. |

## 五、组学数据库 Accession 活体验证与勘误基线
- **PMC XML 公开 Accession 活体核验**：共提取核验 `44` 个数据库编号（GEO / BioProject / ProteomeXchange / NGDC GSA）：**`40/40`** 个 GEO/PRJNA/PXD 经官方 API（NCBI E-utilities `db=gds/bioproject` + ProteomeXchange Central JSON API）核验为 **LIVE**（`3` 个中国 NGDC `CRA` 编号未含公开无鉴权 JSON API）；仅 `1` 例 `PMC6437932`（*Mol Cancer* 2019）正文提及 `GSE11612`（`gds_count=0`），经核系同文已活体引用之 `GSE11812` 的笔误，客观归类为非异常笔误说明。
- **Retraction Watch 与 PubMed 勘误基线**：4 枢纽在本地 `retraction_watch.sqlite` 中作者级撤稿记录均为 **`0`**；PubMed 历史勘误（ErratumIn）累计 **`9`** 篇（Hub A 4 篇：`PMC11821513` *Nature* 2025、`PMC12222012` *Nature* 2025、`PMC11749110` *Life Metab* 2023→2025勘误、`PMC6720459` *Cell Metab* 2019→2025勘误；Hub B 1 篇：`PMC5863541` *Cancer Cell* 2017→2026勘误；Hub C 3 篇：`PMC11640586` *Cells* 2024、`PMC8355885` *Gut* 2021、`PMC6627322` *Cells* 2019→2024勘误；Hub D 1 篇）。

> **科学中立性声明**：本报告仅基于公开发表的开放获取源数据表格、OOXML 底层公式与论文已刊图注/方法文本进行客观数学与技术取证，严格区分通讯主导责任与非通讯合作署名，并如实记录每一项经核验为干净的论文与良性排除项，不对作者主观意图作超越技术证据的推断。最终结论须经双人独立复核确认。
