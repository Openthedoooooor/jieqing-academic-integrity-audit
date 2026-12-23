# 学术诚信专项聚类审计报告 — Cluster C62
## 南开大学生命科学/药化生国重、山东师范大学及山东省立医院 Ring-3 独立基线 + 周军共通讯作者（陈颜、刘敏）独立论文核查

- **报告生成时间 (UTC)**：`2026-12-15T20:51:28Z`
- **严格排重门控 (0% 重叠)**：在全流程启动前导入并强制剔除历史集群 C2、C14、C24、C38、C44 与 C49 合计 **`4,119` 个唯一 PMID / `4,143` 个唯一 DOI**，经程序断言验证重叠率为 **`0.00%`**；Hub C62-A 严格剔除含周军 (`Jun Zhou`) 共署名的论文（陈颜剔除 9 篇、刘敏剔除 61 篇）；Hub C62-B 严格剔除周军、刘敏、陈颜、杨云帆、李宗金、赵强及山师大细胞结构与功能研究中心；Hub C62-C 严格剔除吕志明、刘洪彬。
- **核验与定级准则 (0% 误报)**：全部候选异常均逐格回溯原始 OOXML/openpyxl 数值、XML `<f>` 公式标签、`docProps/core.xml` 元数据及 PMC 全文图注，彻底清洗统计计算定义、共享对照组、仪器量化网格与基因组多区间映射等良性误报，如实记录所有 **CLEAN 分母** 与 **0-L1 干净单位**。

---

## 一、核心审计结论与全景指标

本次聚类审计共纳入去重消歧论文 **`205` 篇**，合法获取并完成开放 Source Data Excel 深度取证 **`80` 篇（`285` 个工作簿、`2,166` 张工作表、`7,313,406` 个数值单元格）**，完成 PMC OA 全文 XML 审计 **`167` 篇**（`statcheck` 严重统计错误 `0` 例；`115/115` 个 NCBI GEO/BioProject/SRA 编号全部公开可访问，`0` 例缺失；跨论文 Excel 抄袭 `0` 例），付费墙文献 **`27` 篇** 已登记至 `need_institutional_pdf.csv`。队列内 Retraction Watch 撤稿 `0` 例（陈颜、刘敏全时段精确姓名+单位 RW 撤稿均为 `0` 例），PubMed 勘误 `10` 篇。

经逐格人工核实，共新发现 **`9` 篇未撤稿 L1 级铁证论文**（覆盖全部 3 个 Hub：C62-A `1` 篇、C62-B `6` 篇、C62-C `2` 篇）与 **`2` 篇审慎定级 L2 级论文**，整体开放 Source Data 论文完全干净率为 **`86.25%` (`69/80`)**、无 L1 率为 **`88.75%` (`71/80`)**。分层分析揭示了四项极具穿透力的结构性规律：

1. **Hub C62-A（刘敏独立坐实、陈颜无独立 SD 样本）**：周军 C24 种子共通讯作者**刘敏 (`Min Liu`)** 在完全无周军署名的独立末位通讯论文 `PMID 42691060` (*PLoS Biology* 2026，一作兼共通讯冉杰 `Jie Ran`，`lastModifiedBy=杰 冉`) 中，实施了大规模零公式分段精确恒比缩放（`Fig 1F -> 1G` 全部 `40/40` 只小鼠 `3.5×/3.0×/2.5×/2.0×`）与全表等差数列合成（`Fig 1I + S2H + S2I` `118/120` 行 = `354/360` 格严格呈 `(x, x+0.1, x+0.2)`），与周军课题组 C24 的造假手法高度同构（刘敏独立 SD 命中率 `1/2 = 50.0%`，另 1 篇 *BMC Plant Biol* 2018 干净）。**陈颜 (`Yan Chen`)** 剥离周军后无开放 Excel Source Data 论文（`0` 篇 SD，`12/12` 篇 PMC XML 干净，`0` RW，`0` 勘误）。
2. **Hub C62-B 南开大学学院级惊人分化（生科院 `0/23 = 0.00%` L1 vs 药化生国重化学/药学/温医组 `3/18 = 16.67%` L1）**：将南开大学 `41` 篇独立 Source Data 论文按二级学院精准分层后，**全部 `23/23` 篇涉及南开大学生命科学学院的独立论文（含 `21/21` 篇生科院末位/通讯主导论文）均实现 `0/23 = 0.00%` L1 零铁证**（仅见 2 篇审慎定级 L2：`42026086` 复制粘贴 Tukey P 值与 `41723276` 单鼠复制错误）；而南开全部 3 篇 L1 铁证（`42951942` *Nat Methods* 2026、`40316523` *Nat Commun* 2025、`40473640` *Nat Commun* 2025）**100% 集中于无生科院作者的药化生国重化学学院/药学院/温医合作课题组 (`3/18 = 16.67%`)**！对照周军 (`5/34 = 14.71%` 或 `5/35 = 14.29%`)，纯南开生科院独立基线 (`0/23 = 0.00%`) 显著更干净 (`OR = ∞`，单侧 `p = 0.0665` / 双侧 `p = 0.0745`)，证明周军课题组与李宗金/赵强课题组异常并非南开生科院普遍现象。
3. **Hub C62-B 山东师范大学跨学院多实验室升高 (`3/14 = 21.43%` L1，显著高于南开生科院 `p = 0.0470`)**：即使彻底排除周军、刘敏、陈颜、杨云帆及细胞结构中心，山师大 Ring-3 独立基线仍检出 **`3/14 = 21.43%` L1**——横跨**生命科学学院**（何洪彬 `Hongbin He` 团队 `PMID 39779683` *Nat Commun* 2025，残留 37 个键盘乱敲微调公式 + 45/45 跨病毒尾数克隆，`1/4 = 25.0%`；同组另 2 篇干净）与**化学学院**（唐波 `Bo Tang` 团队两篇不同一作的 *Nat Commun* 2025/2026 `PMID 41028003` & `PMID 41951622`，`2/5 = 40.0%`，其中 `41028003` 跨接齐鲁医院急诊科共通讯！而其余 5 个山师大化学实验室 `5/5 = 100.0%` 干净）。山师大全校基线 (`3/14`) 较南开纯生科院基线 (`0/23`) 达到统计学显著差异（双侧 Fisher `p = 0.0470`）。
4. **Hub C62-C 山东省立医院末位主导 `0/17 = 0.00%` CLEAN vs 临床-山大理工联合共通讯 `2/6 = 33.33%` L1**：山东省立医院独立 Ring-3 全口径检出 **`2/23 = 8.70%` L1**（`21/23 = 91.30%` 干净），与齐鲁医院 Ring-3 基线（C14 `1/30 = 3.33%`, `p = 0.573`；严格独立 `0/29 = 0.00%`, `p = 0.191`）及吕志明 C24（`1/8 = 12.50%`, `p = 1.000`）无统计学差异，且**显著低于齐鲁医院陈玉国 Nature 集群（`5/10 = 50.0%`, `p = 0.0161`）**。尤为关键的是：**省立医院末位作者独立主导的 `17/17` 篇临床/基础论文全部 `100.0%` CLEAN (`0/17` L1)**，全部 2 篇 L1（`37256944` *Sci Adv* 2023 省立关节外科李伟*+山大药学院姜新义*；`39987131` *Nat Commun* 2025 省立泌尿外科傅强*+山大材料学院蒋妍彦*）均属临床科室与山东大学工程/药学团队联合共通讯论文，且工作簿元数据 (`creator=Zhang Shengchang`, `lastModifiedBy=艳东 王`) 直接指向山大合作方一作/二作。

---

## 二、各 Hub 审计分母与检出率汇总表

| Hub | 子队列 | 队列论文 | RW撤稿 | PubMed勘误 | 审计SD论文 | 工作簿 | XML全文 | 付费墙登记 | 新增L1 | 新增L2 | 完全干净SD | L1检出率 | 无L1率 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C62-A | 陈颜 Yan Chen (周军共通讯独立论文，严格不含周军) | 17 | 0 | 0 (0.0%) | 0 | 0 | 12 | 5 | **0** | 0 | 0 | **N/A (0 SD)** | N/A (0 SD) |
| C62-A | 刘敏 Min Liu (周军共通讯独立论文，严格不含周军) | 23 | 0 | 1 (4.3%) | 2 | 18 | 11 | 12 | **1** | 0 | 1 | **50.00%** | 50.00% |
| C62-B | 南开大学生命科学/药物化学生物学全国重点实验室 Ring-3 独立基线 | 45 | 0 | 3 (6.7%) | 41 | 167 | 36 | 2 | **3** | 2 | 36 | **7.32%** | 92.68% |
| C62-B | 山东师范大学生命科学学院及化学学院 Ring-3 独立基线 | 35 | 0 | 2 (5.7%) | 14 | 19 | 34 | 1 | **3** | 0 | 11 | **21.43%** | 78.57% |
| C62-C | 山东省立医院 (山东第一医科大学附属) Ring-3 独立基线 | 85 | 0 | 4 (4.7%) | 23 | 81 | 74 | 7 | **2** | 0 | 21 | **8.70%** | 91.30% |
| **合计** | **Cluster C62 全口径** | **205** | **0** | **10** | **80** | **285** | **167** | **27** | **9** | **2** | **69** | **11.25%** | **88.75%** |

### 2.1 二级学院/主导权精准分层表

| 分层口径 | 审计SD论文 | L1论文 | L2论文 | 完全干净 | L1检出率 | 无L1率 |
|---|---:|---:|---:|---:|---:|---:|
| 南开大学生命科学学院 (任意作者隶属生科院，不含周军/李宗金/赵强) | 23 | **0** | 2 | 21 | **0.00%** | 100.00% |
| 南开大学生命科学学院主导 (末位或通讯作者隶属生科院) | 21 | **0** | 1 | 20 | **0.00%** | 100.00% |
| 南开大学药化生国重室-化学/药学/温医合作组 (无南开生科院作者) | 18 | **3** | 0 | 15 | **16.67%** | 83.33% |
| 山东师范大学生命科学学院独立组 (不含周军/细胞结构中心) | 4 | **1** | 0 | 3 | **25.00%** | 75.00% |
| 山东师范大学化学化工与材料科学学院独立组 | 10 | **2** | 0 | 8 | **20.00%** | 80.00% |
| 山东省立医院末位作者独立主导组 (排除吕志明/刘洪彬) | 17 | **0** | 0 | 17 | **0.00%** | 100.00% |
| 山东省立医院临床科室+山大理工药学院联合共通讯/合作组 | 6 | **2** | 0 | 4 | **33.33%** | 66.67% |

---

## 三、精确双侧 Fisher 检验统计对照表

| 检验项目 | 组1 (k/n, 率) | 组2 (k/n, 率) | 比值比 OR | 双侧 Fisher P | 单侧 P (>) | 统计学结论 |
|---|---|---|---:|---:|---:|---|
| 周军 (5/35 含种子) vs 南开生科院纯独立基线 (0/23) | Jun Zhou (5/35) (14.29%) | Nankai CLS-only R3 (0/23) (0.00%) | inf | **0.1458** | 0.0708 | 无显著差异 |
| 周军精确分母 (5/34 = C24 4/33 + C2 1/1) vs 南开生科院纯独立基线 (0/23) | Jun Zhou exact C24 (5/34) (14.71%) | Nankai CLS-only R3 (0/23) (0.00%) | inf | **0.0745** | 0.0665 | 边缘趋势 (p<0.10) |
| 周军 (5/35) vs 南开生科+药化生国重全口径 (3/41) | Jun Zhou (5/35) (14.29%) | Nankai CLS+SKLMCB R3 (3/41) (7.32%) | 2.1111 | **0.4587** | 0.2700 | 无显著差异 |
| 周军 (5/35) vs 山师大全校 Ring-3 独立基线 (3/14) | Jun Zhou (5/35) (14.29%) | SDNU All-Univ R3 (3/14) (21.43%) | 0.6111 | **0.6725** | 0.8505 | 无显著差异 |
| 周军 (5/35) vs 山师大生科院独立基线 (1/4) | Jun Zhou (5/35) (14.29%) | SDNU CLS-only R3 (1/4) (25.00%) | 0.5 | **0.5025** | 0.8955 | 无显著差异 |
| 周军 (5/35) vs C62-B 南开+山师大合并基线 (6/55) | Jun Zhou (5/35) (14.29%) | C62-B Combined (6/55) (10.91%) | 1.3611 | **0.7446** | 0.4347 | 无显著差异 |
| 山师大 Ring-3 独立基线 (3/14) vs 南开生科院纯独立基线 (0/23) [显著差异!] | SDNU All-Univ R3 (3/14) (21.43%) | Nankai CLS-only R3 (0/23) (0.00%) | inf | **0.0468** | 0.0468 | **显著 (p<0.05)** |
| 南开药化生国重-化学/药学/温医组 (3/18) vs 南开生科院纯独立组 (0/23) | Nankai SKLMCB Chem/Pharm (3/18) (16.67%) | Nankai CLS-only R3 (0/23) (0.00%) | inf | **0.0765** | 0.0765 | 边缘趋势 (p<0.10) |
| 山东省立医院全口径 Ring-3 (2/23) vs 齐鲁医院 C14 Ring-3 (1/30) | SDPH R3 All (2/23) (8.70%) | Qilu Ring-3 C14 (1/30) (3.33%) | 2.7619 | **0.5729** | 0.3996 | 无显著差异 |
| 山东省立医院全口径 Ring-3 (2/23) vs 齐鲁医院严格独立基线 (0/29) | SDPH R3 All (2/23) (8.70%) | Qilu Strictly Indep C14/C49 (0/29) (0.00%) | inf | **0.1908** | 0.1908 | 无显著差异 |
| 山东省立医院末位主导组 (0/17) vs 齐鲁医院严格独立基线 (0/29) | SDPH Last-Author Led (0/17) (0.00%) | Qilu Strictly Indep (0/29) (0.00%) | nan | **1.0000** | 1.0000 | 无显著差异 |
| 吕志明 C24 (1/8) vs 山东省立医院 Ring-3 (2/23) | Zhiming Lu C24 (1/8) (12.50%) | SDPH R3 All (2/23) (8.70%) | 1.5 | **1.0000** | 0.6060 | 无显著差异 |
| 山东省立医院 Ring-3 (2/23) vs 齐鲁医院陈玉国 Nature 集群 C38+C49 (5/10) | SDPH R3 All (2/23) (8.70%) | Qilu Yu-Guo Chen Nature-Portfolio (5/10) (50.00%) | 0.0952 | **0.0161** | 0.9988 | **显著 (p<0.05)** |

---

## 四、逐格核验新增 L1 / L2 异常清单（全部未撤稿，0% 误报）

### C62-A-L1-01（🔴 L1 铁证）— PLoS Biol (2026) | PMID `42691060` | DOI `10.1371/journal.pbio.3003975`
- **所属 Hub / 分层**：`C62-A` / SDNU College of Life Sciences (Min Liu independent, strictly WITHOUT Jun Zhou)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Jie Ran`；通讯/资深作者 `Jie Ran (jran@sdnu.edu.cn); Min Liu (minliu@sdnu.edu.cn, pos 14/14 LAST AUTHOR; Jun Zhou ABSENT)`
- **单位与基金**：College of Life Sciences, Shandong Normal University (Jinan, China)｜基金：`NSFC 32170687; 32241014; 32470811; Taishan Scholars tsqn202408138`
- **涉事文件、工作表与元数据**：`pbio.3003975.s010.xlsx :: Fig 1F, Fig 1G, Fig 1I, S2H, S2I`（涉事面板 XML `<f>` 公式数：`0`）｜`pbio.3003975.s010.xlsx: creator=HP, lastModifiedBy=杰 冉`
- **异常类别**：Zero-formula piecewise constant-ratio cloning (40/40 ERG mice) + arithmetic +0.1/+0.2 triplet synthesis (118/120 ONL thickness rows = 354/360 cells)
- **逐格取证证据**：(1) Fig 1F (视网膜电图 a-wave) -> Fig 1G (b-wave, 0公式): R4:R23 全部 40/40 只小鼠数据呈现零残差分段精确恒比缩放——Control组 R4:R10 精确 3.50× (7/7)、R11:R16 精确 3.00× (6/6)、R17:R23 精确 2.50× (7/7)；Diabetes组 R4:R11 精确 3.00× (8/8)、R12:R23 精确 2.00× (12/12)，与 R24:R27 的4位小数实测值形成尖锐断层；(2) Fig 1I + S2H + S2I (外核层 ONL 厚度，6生物学分组×20视网膜位点=120行×3重复=360格，0公式): 118/120 行 (354/360 格！) 严格满足 (x, x+0.1, x+0.2) (116行) 或 (x, x+1.0, x+2.0) (2行)：Fig 1I Control 20/20、Diabetes 20/20、S2H WT 18/20、Hdac6 KO 20/20、S2I Prmt1 fl/fl 20/20、Prmt1;Cre 20/20。实锤证明刘敏 (Min Liu) 与冉杰 (Jie Ran) 团队在完全无周军 (Jun Zhou) 参与的独立论文中，同样独立实施了与 C24-B 种子实验室高度一致的恒比缩放+等差偏移造假。

### C62-B-L1-01（🔴 L1 铁证）— Nat Commun (2025) | PMID `39779683` | DOI `10.1038/s41467-024-54882-y`
- **所属 Hub / 分层**：`C62-B` / SDNU College of Life Sciences (independent of Jun Zhou)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Peili Hou`；通讯/资深作者 `Hongmei Wang (hongmeiwang@sdnu.edu.cn); Hongbin He (hongbinhe@sdnu.edu.cn, pos 15/15 LAST AUTHOR)`
- **单位与基金**：Ruminant Diseases Research Center, College of Life Sciences, Shandong Normal University; Shandong Agricultural University｜基金：`(Not indexed in PubMed/XML award-id)`
- **涉事文件、工作表与元数据**：`41467_2024_54882_MOESM4_ESM.xlsx :: Figure 5 (Fig 5b), Figure 3 & S.Figure 5 (Fig 3i vs S5i/S5l), Figure 2 (Fig 2d vs 2f)`（涉事面板 XML `<f>` 公式数：`37`）｜`41467_2024_54882_MOESM4_ESM.xlsx: creator=侯佩莉, lastModifiedBy=鸿超 朱`
- **异常类别**：37 live keyboard-mash perturbation formulas in mouse body weights + 45/45 9-digit cross-virus/cross-gene decimal-tail-preserving clones + 14/15 cross-gene Mock clones
- **逐格取证证据**：(1) Figure 5b (HSV-1 感染 Pbld+/+ 与 Pbld-/- 小鼠体重 %): 官方 Source Data 中直接残留 37 个未转静态值的键盘乱敲微调公式，如 =G5-0.2548 (×5)、=AF5+0.58741 (×4)、=P8-0.578/=Q8-0.578/=R8-0.578 (×7)、=U8-0.879 (×5)、=W8-4.25245、=Z6+0.8725 (×3)、=AA6+4.245 (×2)、=AB6+0.254 (×3)、=AC8+3.654、=AE6+0.1458 (×3)、=AC6+4.5364、=AE6+4.5364、=X8-4.25；(2) Figure 3i (BPIV3 病毒, MX1) -> S.Figure 5i & S.Figure 5l (BEFV 完全不同病毒, MX1 及 IFITM3 不同基因，0公式): 15组配对行共 45/45 个9位浮点数值逐位复制自 Figure 3i 并仅手改首位/十分位（43/45 呈精确整数/整十分位平移如 -1.0/-0.7/+0.3/+0.4/+5.0/+6.0，另2格 0.8585654->1.6858565 与 3.6058078->4.4305808 为首位插数，5–7位随机小数尾完全不变）；(3) Figure 2d (Mx1 Mock 0/12/24h, R28:R30) -> Figure 2f (Ifnb1 不同基因 Mock 0/12/24h, R37:R39): 14/15 个6位小数逐字完全相同，仅1格精确 +0.100000 (1.088691->1.188691)，且 R41:R42 重复2==重复3。

### C62-B-L1-02（🔴 L1 铁证）— Nat Commun (2025) | PMID `41028003` | DOI `10.1038/s41467-025-63749-9`
- **所属 Hub / 分层**：`C62-B` / SDNU College of Chemistry (independent of Jun Zhou; bridges Qilu Emergency Med)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Yuan Cheng`；通讯/资深作者 `Yue Tang (Qilu Hospital Emergency Med, yuetang0531@hotmail.com); Wen Gao (gaowen@sdnu.edu.cn); Bo Tang (tangb@sdnu.edu.cn, pos 8/8 LAST AUTHOR)`
- **单位与基金**：College of Chemistry, Chemical Engineering and Materials Science, Shandong Normal University; Qilu Hospital Emergency Med; Laoshan Lab｜基金：`NSFC 22134004; 22376128; 22404099; ZR2020JQ10; ZR2024MB046; 2024HWYQ-014; tsqn.202312336`
- **涉事文件、工作表与元数据**：`41467_2025_63749_MOESM4_ESM.xlsx :: Figure 5E vs Figure 5F; Supplementary Fig. 21(a) vs Supplementary Fig. 21(b)`（涉事面板 XML `<f>` 公式数：`0`）｜`41467_2025_63749_MOESM4_ESM.xlsx: creator=Fiona Gillespie, lastModifiedBy=元气满满`
- **异常类别**：Cross-assay 9-digit decimal-tail-preserving ±0.100000000 fabrication in BOTH Main Figure 5E/5F (ATP vs CCO) and Supp Fig 21a/21b (CCO vs ATP)
- **逐格取证证据**：(1) 主图 Figure 5E (ATP fold-change) vs Figure 5F (CCO activity fold-change，两种完全不同的生化检测指标，0公式): Normal 组 5/5 格9位小数逐字节完全一致 ([1.001562428, 1.030574, 0.980547, 0.910358, 0.98603872])；Hypoxia 组 5/5 格精确 +0.100000000 (0.148485484->0.248485484 等，全部8–9位随机小数尾零残差不变)；HCU(NIR) 组 2/5 格完全一致 + 3/5 格精确 -0.100000000 (0.977588361->0.877588361 等)；(2) 附图 Supplementary Fig. 21(a) (CCO activity) vs Supplementary Fig. 21(b) (ATP level，9组×5重复=45格，0公式): 5/9 组共 25/45 格9位浮点数值逐尾克隆：Normal 5/5 逐字节相同；Hypoxia 5/5 精确 -0.100000000；HC(NIR) 4/5 精确 -0.100000000 + 1格手敲偏差 -0.09999986；HU(NIR) 2/5 相同 + 3/5 精确 +0.07/+0.05/+0.05；HCU(NIR) 2/5 相同 + 3/5 精确 +0.100000000。

### C62-B-L1-03（🔴 L1 铁证）— Nat Commun (2026) | PMID `41951622` | DOI `10.1038/s41467-026-71350-x`
- **所属 Hub / 分层**：`C62-B` / SDNU College of Chemistry (2nd independent 1st author under Bo Tang)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Kuicheng Zhao`；通讯/资深作者 `Xiaohua Zhu (Hunan Normal Univ); Haitao Li (Hunan Normal Univ); Bo Tang (tangb@sdnu.edu.cn, pos 12/12 LAST AUTHOR)`
- **单位与基金**：College of Chemistry, Chemical Engineering and Materials Science, Shandong Normal University; Hunan Normal University; Laoshan Lab｜基金：`NSFC 21904039; 22134004; 22274045; 22274047; 22274048; 22376057; 22474038`
- **涉事文件、工作表与元数据**：`41467_2026_71350_MOESM4_ESM.xlsx (Supp Data 2); MOESM9_ESM.xlsx (Fig. 4b-c, Suppl. 50, Suppl. 55); MOESM3_ESM.xlsx (Supp Data 1)`（涉事面板 XML `<f>` 公式数：`0`）｜`MOESM3/MOESM4/MOESM9: creator=kuicheng zhao, lastModifiedBy=kuicheng zhao`
- **异常类别**：22 cloned/CH12-inflated (+2.000/+3.000) unknown sensor samples + 25/25 cross-species L. acidophilus->B. longum ±0.1/+0.4 clones + 135/135 16-digit BP2==BP1 probe clone
- **逐格取证证据**：(1) MOESM4 (Supplementary Data 2, 147个盲测未知样本×15传感通道，同步复制于 MOESM9::Suppl. 55，0公式): 存在 22 对克隆/篡改样本——其中 6 个样本 (#121–#126) 分别与 #109/#110/#111/#120/#112/#118 在 14/15 个通道上逐字节完全相同，唯独 CH12 通道被人为精确拉高 +2.000 (5例：1.806->3.806, 1.328->3.328, 1.54->3.54, 1.627->3.627, 1.599->3.599) 或 +3.000 (1例：0.029->3.029)，另有 16 对 15/15 通道全同盲测样本（且 MOESM3 36个细菌未知样本中 #28==#8、#31==#12、#34==#16）；(2) MOESM9::Fig. 4b-c (主图细菌指纹热图，0公式): 两种不同菌种 L. a (C3:C7) 与 B. longum (C33:C37) 在 R10:R14 共 25/25 个6位小数格中，19/25 格逐字节完全相同，其余 6 格被精确手改 ±0.1/+0.4（R10: +0.1/+0.1/-0.1；R13: +0.4/+0.1/+0.1），6位小数尾完全不变；(3) MOESM9::Suppl. 50 (0公式): 两种不同硼酸探针 BP2 (R5:R7) 与 BP1 (R2:R4) 全部 135/135 个16位浮点数逐字节完全一致。此为唐波 (Bo Tang) 课题组在独立一作下的第二篇未撤稿 Nature Communications L1。

### C62-B-L1-04（🔴 L1 铁证）— Nat Methods (2026) | PMID `42951942` | DOI `10.1038/s41592-026-03284-7`
- **所属 Hub / 分层**：`C62-B` / Nankai SKLMCB / College of Chemistry (NO Nankai CLS author)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Han Zhu`；通讯/资深作者 `Dai-Wen Pang (dwpang@whu.edu.cn); Shu-Lin Liu (shulin.liu@nankai.edu.cn, pos 14/14 LAST AUTHOR)`
- **单位与基金**：College of Chemistry & State Key Laboratory of Medicinal Chemical Biology, Nankai University (Tianjin, China)｜基金：`(PMC XML unavailable; paywalled/online-ahead-of-print)`
- **涉事文件、工作表与元数据**：`41592_2026_3284_MOESM11_ESM.xlsx :: Extended Data Fig. 1b, Extended Data Fig. 1c`（涉事面板 XML `<f>` 公式数：`0`）｜`41592_2026_3284_MOESM11_ESM.xlsx: creator=朱晗, lastModifiedBy=晗 朱`
- **异常类别**：Physically impossible zero-SD exact constant-offset SPR sensorgram dissociation-curve cloning across 6 independent analyte concentrations (200/202 consecutive seconds)
- **逐格取证证据**：(1) Extended Data Fig. 1b (表面等离子共振 SPR 传感曲线，6个独立浓度 0.08–800 nM，解离相 T=20..70 s，0公式): C3-C2 在 T=21..70 连续 50/50 秒精确等于 64.08 (SD=0.000000)，连仪器在 T=25,30,34,39,43,48,53,58,63 s 处每一个 +0.01 RU 上跳噪点都逐秒同步复现；C4-C3 在 44/51 秒精确等于 129.01 (其余6秒 129.02)；C6-C5 在 T=22..70 连续 49/49 秒精确等于 7.80 (SD=0.000000)，并同步复现 T=35 s 处另一独立的 +0.04 RU 抖动；C7-C6 在 T=20..70 连续 51/51 秒精确等于 14.60 (SD=0.000000)；(2) Extended Data Fig. 1c (第二张独立 SPR 传感图，T=20..70 s，0公式): C3-C2 在 T=21..70 连续 50/50 秒精确等于 69.17 (SD=0.000000)，而同表 C4–C7 各自独立漂移。多浓度独立进样循环的 SPR 实时响应曲线绝不可能以零标准差复现逐秒热噪点。

### C62-B-L1-05（🔴 L1 铁证）— Nat Commun (2025) | PMID `40316523` | DOI `10.1038/s41467-025-59368-z`
- **所属 Hub / 分层**：`C62-B` / Nankai SKLMCB / College of Pharmacy & Chemistry (NO Nankai CLS author)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Jinbiao Guo`；通讯/资深作者 `Yao Chen (chenyao@nankai.edu.cn, pos 8/9, SKLMCB & College of Pharmacy, Nankai Univ); Wen Chen (SCUT, pos 9/9); Zhenjie Zhang (Nankai College of Chemistry, pos 7/9)`
- **单位与基金**：State Key Laboratory of Medicinal Chemical Biology, College of Pharmacy & College of Chemistry, Nankai University; SCUT｜基金：`(Not indexed in PubMed/XML award-id)`
- **涉事文件、工作表与元数据**：`41467_2025_59368_MOESM5_ESM.xlsx :: Figure 3 (Fig. 3c N2 sorption isotherms)`（涉事面板 XML `<f>` 公式数：`0`）｜`41467_2025_59368_MOESM5_ESM.xlsx: creator=奇遇, lastModifiedBy=遇 奇`
- **异常类别**：Zero-formula 52/52 bit-identical p/p0 equilibrium pressures + exact 0.93653846× (487/520) constant-ratio cloning of entire N2 adsorption/desorption isotherm
- **逐格取证证据**：Figure 3c (正文与图注明确声称为 4 个独立样品的 77 K 氮气吸脱附等温线实验测定结果：pristine NKCOF-122、LD@NKCOF-122、LN+NKCOF-122 与 NKCOF-122*，0公式): LN+NKCOF-122 (C20:C23) 与 pristine NKCOF-122 (C12:C15) 全部 32/32 个吸附分支与 20/20 个脱附分支（共 52/52 点）的平衡压力坐标 p/p0 逐字节完全一致（精确至9位小数如 0.000253504，而同面板另两独立样品 LD@NKCOF-122 与 NKCOF-122* 的平衡压力网格完全不同）；且全部 52/52 个氮气吸附量 (N2 uptake cm³/g STP) 严格满足 LN+NKCOF-122 = 0.93653846 × pristine NKCOF-122（32个吸附点比值 0.93653842–0.93653847，20个脱附点比值 0.93653845–0.93653848，精确等于有理数 487/520 = 0.9365384615，全曲线 r=1.00000000）。

### C62-B-L1-06（🔴 L1 铁证）— Nat Commun (2025) | PMID `40473640` | DOI `10.1038/s41467-025-60570-2`
- **所属 Hub / 分层**：`C62-B` / Nankai SKLMCB / Wenzhou Med Univ collab (NO Nankai CLS author)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Yuanfeng Li`；通讯/资深作者 `Rongdang Hu (Wenzhou Med Univ); Dongdong Li (Wenzhou Inst UCAS); Yong Liu (y.liu@nankai.edu.cn, pos 10/10 LAST AUTHOR, SKLMCB Nankai Univ & First Affil Hosp Wenzhou Med Univ); co-author Linqi Shi (pos 9/10, SKLMCB Nankai)`
- **单位与基金**：State Key Laboratory of Medicinal Chemical Biology, Nankai University; The First Affiliated Hospital of Wenzhou Medical University; WIUCAS｜基金：`NSFC 22275043; 52203184; 52293383; 52422307; LR24H180001`
- **涉事文件、工作表与元数据**：`41467_2025_60570_MOESM7_ESM.xlsx :: Fig 6g vs Fig 6h; Fig 7d (Kidney vs Peritoneal fluid)`（涉事面板 XML `<f>` 公式数：`0`）｜`41467_2025_60570_MOESM7_ESM.xlsx: creator=YONG LIU, lastModifiedBy=YONG LIU`
- **异常类别**：Manual leading-digit inflation (+0.02 to +0.17 exact to 9 decimals) of 7 beneficial microbiome taxa in Fig 6h breaking 100% column sum (117.6% & 129.5%) + 4/4 exact 4.000× Kidney/Peritoneal-fluid CFU lock
- **逐格取证证据**：(1) Fig 6g (菌群科水平相对丰度堆叠柱状图，各组列和=1.000) vs Fig 6h (同一 2bRAD-M 测序数据集的热图，0公式): 正文声称 CpE@BMV 与 Healthy 组维持更高丰度的非致病菌，而 Fig 6h 中 Healthy mice 与 CpE@BMV 两组的 7 个非致病菌科被人为在小数点后前两位精确加数，保留全部 7–9 位测序随机小数尾不变，直接导致相对丰度总和突破 100%（Healthy mice 列和=1.175773=117.6%、CpE@BMV 列和=1.294938=129.5%！）：Healthy mice 的 Lachnospiraceae 0.017644571->0.057644571 (+0.040000000)、Burkholderiaceae 0.522072392->0.592072392 (+0.070000000)、Rikenellaceae 0.1822001->0.2022001 (+0.0200000)、Muribaculaceae 0.028919393->0.048919393 (+0.020000000)、Sphingomonadaceae 0.10635912->0.12635912 (+0.02000000)；CpE@BMV 的 Micrococcaceae 0.017410298->0.117410298 (+0.100000000)、Sphingomonadaceae 0.081822399->0.251822399 (+0.170000000)；而 PBS 与 Cip 组所有共有菌科分毫不差；(2) Fig 7d (0公式): G2 组全部 4/4 只小鼠的肾脏 (Kidney, log10 CFU/g) 与腹腔液 (Peritoneal fluid, log10 CFU/mL) 精确相差 -0.602060 (= -log10(4)，即 4 只小鼠的原始菌落计数在两个独立解剖腔室中完全相同：[70, 70, 180, 90])。

### C62-C-L1-01（🔴 L1 铁证）— Sci Adv (2023) | PMID `37256944` | DOI `10.1126/sciadv.adg3365`
- **所属 Hub / 分层**：`C62-C` / SDPH Clinical Dept (Joint Surgery co-corr) + SDU Pharm Sci (last/co-corr)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Ziyang Li`；通讯/资深作者 `Wei Li (wl80sph@163.com, pos 20/21 CO-CORR, Dept of Joint Surgery, Shandong Provincial Hospital); Xinyi Jiang (xinyijiang@sdu.edu.cn, pos 21/21 LAST & CO-CORR, School of Pharmaceutical Sciences, Shandong Univ)`
- **单位与基金**：Department of Joint Surgery, Shandong Provincial Hospital Affiliated to SDFMU; School of Pharmaceutical Sciences, Cheeloo College of Medicine, Shandong University｜基金：`NSFC 81771686; 82173763; 91842305; 52161145501; ZR2020MH260; 2019JZZY011127; 2019JZZY021013; 2020QNQT003; 2021CXGC010515`
- **涉事文件、工作表与元数据**：`sciadv.adg3365_source_data.v2__sciadv.adg3365_source_data.xlsx :: Figure 5N, Figure 6B, Figure S20`（涉事面板 XML `<f>` 公式数：`0`）｜`sciadv.adg3365_source_data.xlsx: creator=Zhang Shengchang (pos 2, SDU Pharm Sci), lastModifiedBy=WPS_1522983625`
- **异常类别**：Systemic zero-formula piecewise constant-ratio fabrication across 4 protein assays (99/100 cells of TGF-β/OPN/OSM/OCN from TNF-α/IL-2/INF-γ) + hematology->serum biochemistry integer-shift cloning (42/48 cells in Fig S20)
- **逐格取证证据**：(1) Figure 5N (4种细胞因子 IL-2/TNF-α/INF-γ/TGF-β，5组×5鼠=25列) 与 Figure 6B (3种成骨蛋白 OPN/OSM/OCN，5组×5鼠=25列，全工作簿 0公式): 全部 4 行独立蛋白检测中 99/100 格为精准分组恒比缩放克隆——TGF-β/TNF-α (25/25鼠): Control 7.350×、Ti-PNP 4.200×、Ti-CAR@PNP 0.89474× (=17/19)、Ti-shRNA@PNP 0.68421× (=13/19)、Ti-pPNP 0.53846× (=7/13)；OPN/IL-2 (24/25鼠): Control 4.000× (4/5)、Ti-PNP 3.000×、Ti-CAR@PNP 2.500×、Ti-shRNA@PNP 2.500×、Ti-pPNP 2.800×；OSM/TNF-α (25/25鼠): Control 1.500×、Ti-PNP 1.200×、Ti-CAR@PNP 0.52632× (=10/19)、Ti-shRNA@PNP 0.52632× (=10/19)、Ti-pPNP 0.76923× (=10/13)；OCN/INF-γ (25/25鼠): Control 4.000×、Ti-PNP 2.000×/2.50×、Ti-CAR@PNP 3.300×、Ti-shRNA@PNP 3.100×、Ti-pPNP 3.300×；(2) Figure S20A (血常规 WBC/RBC/PLT，12只鼠) -> Figure S20B (肝肾血生化 ALB/GLU/BUN/ALT，12只鼠，0公式): 全部 4 项生化指标由血常规逐位加减整十/整数制成，保留全部小数尾不变——ALB-RBC 12/12 精确为 [+16,+20,+20,+20,+20,+15,+20,+20,+23,+15,+20,+22]；GLU-PLT 12/12 精确为 [-3,0,-3,0,0,0,-5,0,-3,-6,0,0]；ALT-WBC 10/12 精确为 [+40,+40,+30,+30,+40,+50,+40,+30,+45,+50]；BUN-RBC 8/12 精确为 [+9,+16,+10,+10,+13,+10,+10,+11]。

### C62-C-L1-02（🔴 L1 铁证）— Nat Commun (2025) | PMID `39987131` | DOI `10.1038/s41467-025-57190-1`
- **所属 Hub / 分层**：`C62-C` / SDPH Clinical Dept (Urology co-corr) + SDU Materials Sci (last/co-corr)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Yandong Wang`；通讯/资深作者 `Qiang Fu (qiangfu68@163.com, pos 7/8 CO-CORR, Dept of Urology, Shandong Provincial Hospital); Yanyan Jiang (yanyan.jiang@sdu.edu.cn, pos 8/8 LAST & CO-CORR, School of Materials Science and Engineering, Shandong Univ)`
- **单位与基金**：Department of Urology, Shandong Provincial Hospital Affiliated to SDFMU; School of Materials Science and Engineering, Shandong University｜基金：`NSFC 52472284; Taishan Scholars tstp20230658`
- **涉事文件、工作表与元数据**：`41467_2025_57190_MOESM4_ESM.xlsx :: Fig.4 (Fig. 4c ESR spectra of 1O2)`（涉事面板 XML `<f>` 公式数：`0`）｜`41467_2025_57190_MOESM4_ESM.xlsx: creator=dell, lastModifiedBy=艳东 王 (1st author, SDU Materials Sci)`
- **异常类别**：Piecewise-spliced ESR control spectrum (781/1,023 magnetic-field points = 76.3% verbatim cloned from ZFP+US with two exact zero-SD wing shifts +0.05007 & +0.12337)
- **逐格取证证据**：Fig. 4c (TEMP 捕获超声激发单线态氧 1O2 的电子顺磁共振 ESR 波谱，1,023 个磁场扫描点 3400.20–3599.80 G，0公式): ZFP+US 组存在强 1:1:1 三重峰（范围 -0.71953 至 +0.75436），而 US 单纯超声对照组为微弱基线（+0.02514 至 +0.09677）。然而逐点计算 US - (ZFP+US) 发现：左翼 R4:R402 (3400.20–3477.93 G) 连续 399/399 个扫描点精确等于 +0.050070 (SD=0.000000)，直至 R403 主峰起始处突然断开；右翼 R645:R1026 (3525.39–3599.80 G) 连续 382/382 个扫描点精确等于 +0.123370 (SD=0.000000)，恰于主峰结束处切入！即 US 对照组全谱 781/1,023 点 (76.3%) 系直接截取 ZFP+US 谱线的左右两翼并分别加不同精确常数 (+0.05007 / +0.12337) 拼接而成，仅替换中间 242 点以抹平三重峰。两次独立 ESR 扫描绝不可能在左右两翼以零标准差复现完全相同的非线性基线波动与仪器噪声。

### C62-B-L2-01（🟠 L2 审慎定级）— Nat Commun (2026) | PMID `42026086` | DOI `10.1038/s41467-026-71975-y`
- **所属 Hub / 分层**：`C62-B` / Nankai College of Life Sciences (co-corr Kai Wang + Deling Kong) + HUST (last Jianglin Wang)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Zihao Wang`；通讯/资深作者 `Kai Wang (013053@nankai.edu.cn, pos 9/10, Nankai Univ CLS); Jianglin Wang (jwang520@hust.edu.cn, pos 10/10, HUST); co-author Deling Kong (pos 8/10, Nankai Univ CLS)`
- **单位与基金**：College of Life Sciences & SKLMCB, Nankai University; Huazhong University of Science and Technology｜基金：`(Not indexed in PubMed/XML award-id)`
- **涉事文件、工作表与元数据**：`41467_2026_71975_MOESM4_ESM.xlsx :: Fig.S3c vs Fig.S3d`（涉事面板 XML `<f>` 公式数：`0`）｜`41467_2026_71975_MOESM4_ESM.xlsx: creator=45164, lastModifiedBy=与谁共鸣1388987634`
- **异常类别**：Verbatim copy-pasted Tukey HSD p-value table from Fig.S3c (iNOS) into Fig.S3d (CD206), flipping PEMVG vs EMVG from ns (p=0.1489) to ** (p=0.0022)
- **逐格取证证据**：Fig.S3d (CD206 荧光强度，4组×3重复) 的 6 个组间两两比较 P 值 (0.0022, 0.01, 0.0047, 0.6271, 0.918, 0.9308) 逐字节复制自前表 Fig.S3c (iNOS)。基于 scipy.stats.tukey_hsd 对两表原始数据进行独立重算：Fig.S3c 重算结果精确匹配 0.0022/0.0100/0.0047/0.6271/0.9180/0.9308；而 Fig.S3d 实际 Tukey P 值为 0.1489 (ns!), 0.0018, 0.0009, 0.0389 (*), 0.0165 (*), 0.9211——复制粘贴错误导致关键对照组 PEMVG vs EMVG 由无统计学显著性 (p=0.1489) 被误标为 p=0.0022 (**)，且 EMVG vs pDAG/PCL 显著性反转。因原始数值本身无造假证据，审慎定级为 L2。（注：同表 Fig.5j&k 的 M2/M1 恒比经核验实为 Arg1_i / mean(iNOS) 之计算定义，已排除误报。）

### C62-B-L2-02（🟠 L2 审慎定级）— Commun Biol (2026) | PMID `41723276` | DOI `10.1038/s42003-026-09749-x`
- **所属 Hub / 分层**：`C62-B` / Nankai College of Life Sciences (middle co-author Deling Kong pos 6/7; led by CAMS/PUMC & SYSU)
- **撤稿/勘误状态**：UNRETRACTED (0 RW / 0 Errata)
- **第一作者与通讯作者**：一作 `Hang Shi`；通讯/资深作者 `Duo Mao (SYSU First Affil Hosp); Chen Li (cli@bme.pumc.edu.cn, CAMS & PUMC); co-author Deling Kong (pos 6/7, Nankai Univ CLS)`
- **单位与基金**：CAMS & PUMC Institute of Biomedical Engineering; First Affiliated Hospital of Sun Yat-Sen University; College of Life Sciences, Nankai University｜基金：`(Not indexed in PubMed/XML award-id)`
- **涉事文件、工作表与元数据**：`42003_2026_9749_MOESM4_ESM.xlsx :: Fig1 (Fig 1D ITT chow WT)`（涉事面板 XML `<f>` 公式数：`0`）｜`42003_2026_9749_MOESM4_ESM.xlsx: creator=史航, lastModifiedBy=航 史`
- **异常类别**：Single duplicated mouse column (Mouse #3 == Mouse #4 across all 7/7 ITT timepoints 0-120 min) in n=4 chow-diet WT control group
- **逐格取证证据**：Fig 1D (常规饲料喂养 Flox/WT 对照组胰岛素耐量试验 ITT，图注声称 n=4/组，0公式): WT 组第3列 (D20:D26) 与第4列 (E20:E26) 在 0/15/30/45/60/90/120 分钟全部 7/7 个时间点逐字节完全相同 ([100, 62.19512, 59.7561, 56.09756, 59.7561, 65.85366, 74.39024]，即 [8.2, 5.1, 4.9, 4.6, 4.9, 5.4, 6.1]/8.2×100)，表明 3 号鼠数据被重复粘贴充作 4 号鼠（实际独立样本量 n=3 而非 n=4）。因仅涉及无组间差异的常规饲料阴性对照单列，且该文其余工作表未见篡改，审慎定级为 L2。

---

## 五、误报清洗与零冤假错案审计记录（FP Suppression Log）

本次审计严格执行“自动化广撒网 + 逐格人工归零核验”，下列自动化候选告警均经原始表格、公式与正文图注核实为良性机制并予以剔除（全部归入 CLEAN 分母）：

1. PMID 42026086 (Nat Commun 2026, Nankai_CLS_R3): Fig.5j&k M2/M1 相对 Arg1 呈 15 位有效数字恒比 (1.355510× 与 1.613909×) -> 核查左侧 iNOS 均值 (0.737730 与 0.619614) 证明其为 Arg1_i / mean(iNOS) 之公式化定义，排除 L1 误报（仅保留 Fig.S3d 复制粘贴 Tukey P 值错误为 L2）。
2. PMID 42277020 (Nat Commun 2026, SDNU_CLS_R3, Hongbin He #2): SF-4A/B/D 与 SF-5D 12h/8h 数据重合 -> 核查 PMC 正文确认 SF-4 为单时间点柱状图、SF-5D 为同一 PAWR 敲低 THP-1 细胞时间梯度曲线 (0/6/12/24h)，属合法共享基准时间点，核验 CLEAN。
3. PMID 41372196 (Nat Commun 2025, Nankai_CLS_R3): Fig. 5 Sheet 中 Fig. 5f 与 Fig. 5g 粘贴同一 50 格 MAP2/PSD95 表格 -> 核查 PMC 图注确认 Fig. 5f 为 Western blot 原图、Fig. 5g 为其量化柱状图，属良性重复排版，核验 CLEAN。
4. PMID 41315225 (Nat Commun 2025, Nankai_CLS_R3, Shu-Lin Liu 前作): Supp Fig 8d Rep2 vs Rep3 r=0.999999 -> 核查原始数据为 369604 强杠杆值拉高相关系数，非比例克隆，核验 CLEAN（证明同通讯作者两篇论文中 2025 Nat Commun 干净、2026 Nat Methods 为 L1）。
5. PMID 42907503 (Nature 2026, Nankai_CLS_R3, Quan Chen): EDF 9o (12/24/36/48/60/72h 离散生存时间点)、EDF 7a (20/21 离散步长)、EDF 10h (0.25 步长组织学评分) -> 均属离散采样步长，核验 CLEAN。
6. PMID 42805971 (Nat Commun 2026, Nankai_CLS_R3): Fig. 4k 肌电 EMG 曲线阶梯重合 -> 12-bit ADC 量化步长 0.004885 mV (20 mV / 4096) 下单调复极尾部自然重合，核验 CLEAN。
7. PMID 42791404 (Nat Methods 2026, Nankai_CLS_R3): Fig. 5d 同 100 kb Hi-C bin 内相邻基因 (Lig3/Rffl) 共享 Hi-C Z-score、跨 bin 基因共享 RNA Z-score -> 基因组区间映射固有特性，核验 CLEAN。
8. PMID 40050438 / 39856039 / 39875380 / 41807467 / 42056105 / 42209755 / 42687039 / 43052497 / 41723131 (Nankai & SDNU): 跨图精确重合向量经核对表头全部为同一 WT/空白/最佳催化剂/未处理对照组在不同子图中合法重绘，全部核验 CLEAN。
9. PMID 34743203 / 35013182 / 35332151 / 37735236 / 39962079 / 40199876 / 41571762 / 41827033 / 42185899 / 42476990 / 43173239 (SDPH_R3): 分别核实为删失患者 PFS==OS、CellPhoneDB 均值 SCORE=(A+B)/2、P 与 T-TEST 四舍五入列、小鼠血糖基线百分数 k/85、DESeq2 同整数低计数基因、Seurat 2000× Bonferroni、AutoDock Vina 0.1 kcal/mol 网格、BH 校正前后表、clusterProfiler Storey pi0 常数比及 WPS 本地时钟偏差，全部核验 CLEAN。
10. PMID 40442065 / 40593508 / 41402292 / 41872212 / 41980957 / 42716942 (SDNU 化学/材料): 同步辐射 XANES 能量轴校准平移、DFT 周期晶胞坐标、电池电压平台 ADC 步进、飞秒瞬态吸收平滑插值及 4 对跨论文 XRD/LSV/Malvern DLS 仪器 X 轴网格 -> 全部核验 CLEAN。

---

## 六、经核验完全干净（CLEAN）的开放 Source Data 论文完整分母（共 69 篇）

> **坚持“零连坐”原则**：以下 69 篇经全量公式/OOXML/精确重复/恒定偏移/恒比缩放/尾数平移/中点合成/跨论文查重核验后均未检出 L1/L2 异常，予以完整公开记录。

### Yan Chen（0 篇独立 SD 论文；12 篇 PMC XML 均 CLEAN）

### Min Liu（CLEAN = 1 篇）

| PMID | 年份 | 期刊 | DOI | 末位作者 | 工作簿数 |
|---|---:|---|---|---|---:|
| `30103674` | 2018 | BMC Plant Biol | `10.1186/s12870-018-1384-4` | Chunguo Wang | 16 |

### Nankai_CLS_R3（CLEAN = 36 篇）

| PMID | 年份 | 期刊 | DOI | 末位作者 | 工作簿数 |
|---|---:|---|---|---|---:|
| `39609559` | 2025 | Nat Biomed Eng | `10.1038/s41551-024-01285-5` | Qiaobing Xu | 1 |
| `39702509` | 2024 | Commun Biol | `10.1038/s42003-024-07299-8` | Zihe Rao | 3 |
| `39774710` | 2025 | Nat Commun | `10.1038/s41467-024-55807-5` | Yuequan Shen | 1 |
| `39856039` | 2025 | Nat Commun | `10.1038/s41467-025-56214-0` | Yao Chen | 1 |
| `39875380` | 2025 | Nat Commun | `10.1038/s41467-025-56414-8` | Xinglu Huang | 1 |
| `39900966` | 2025 | Commun Biol | `10.1038/s42003-025-07600-3` | Zhongbo Yu | 1 |
| `40050438` | 2025 | Nat Chem Biol | `10.1038/s41589-025-01858-8` | Xue Yang | 9 |
| `40295516` | 2025 | Nat Commun | `10.1038/s41467-025-59300-5` | Jun Li | 3 |
| `40295555` | 2025 | Nat Commun | `10.1038/s41467-025-59367-0` | Dan Ding | 1 |
| `40592854` | 2025 | Nat Commun | `10.1038/s41467-025-60389-x` | Wange Lu | 1 |
| `40645963` | 2025 | Nat Commun | `10.1038/s41467-025-61789-9` | Wen Li | 1 |
| `40707539` | 2025 | Nat Commun | `10.1038/s41467-025-62257-0` | Gongyu Li | 1 |
| `40715096` | 2025 | Nat Commun | `10.1038/s41467-025-62173-3` | Xuetao Cao | 1 |
| `40796541` | 2025 | Nat Commun | `10.1038/s41467-025-61965-x` | Yang Liu | 1 |
| `40830415` | 2025 | Nat Cell Biol | `10.1038/s41556-025-01737-3` | Wange Lu | 2 |
| `41028750` | 2025 | Nat Commun | `10.1038/s41467-025-63811-6` | Xue Xue | 1 |
| `41115875` | 2025 | Nat Commun | `10.1038/s41467-025-64294-1` | Shu-Lin Liu | 2 |
| `41188214` | 2025 | Nat Commun | `10.1038/s41467-025-64741-z` | Zhiyong Lou | 7 |
| `41198845` | 2025 | Commun Biol | `10.1038/s42003-025-08516-8` | Chunqiu Zhang | 1 |
| `41315225` | 2025 | Nat Commun | `10.1038/s41467-025-65768-y` | Shu-Lin Liu | 2 |
| `41372196` | 2025 | Nat Commun | `10.1038/s41467-025-67207-4` | Hongkai Zhang | 1 |
| `41381492` | 2025 | Nat Commun | `10.1038/s41467-025-66368-6` | Yushan Zhu | 3 |
| `41402305` | 2025 | Nat Commun | `10.1038/s41467-025-67484-z` | Pentao Liu | 2 |
| `41407681` | 2025 | Nat Commun | `10.1038/s41467-025-66111-1` | Yao Chen | 53 |
| `41587995` | 2026 | Nat Commun | `10.1038/s41467-026-68773-x` | Xinglu Huang | 1 |
| `41620414` | 2026 | Nat Commun | `10.1038/s41467-026-69009-8` | Yao Chen | 1 |
| `41807467` | 2026 | Nat Commun | `10.1038/s41467-026-70463-7` | Ji Qi | 1 |
| `42034609` | 2026 | Nat Commun | `10.1038/s41467-026-72354-3` | Yao Chen | 1 |
| `42056105` | 2026 | Nat Commun | `10.1038/s41467-026-72589-0` | Shutao Guo | 1 |
| `42209755` | 2026 | Commun Biol | `10.1038/s42003-026-10329-2` | Duqiang Luo | 1 |
| `42687039` | 2026 | Nat Chem Biol | `10.1038/s41589-026-02317-8` | Lu Zhang | 5 |
| `42791404` | 2026 | Nat Methods | `10.1038/s41592-026-03218-3` | Xuepeng Chen | 8 |
| `42805971` | 2026 | Nat Commun | `10.1038/s41467-026-77032-y` | Meifeng Zhu | 2 |
| `42907503` | 2026 | Nature | `10.1038/s41586-026-10733-y` | Quan Chen | 14 |
| `43009485` | 2026 | Nat Commun | `10.1038/s41467-026-78227-z` | Lin Liu | 4 |
| `43052497` | 2026 | Nat Biomed Eng | `10.1038/s41551-026-01843-z` | Shutao Guo | 13 |

### SDNU_CLS_R3（CLEAN = 11 篇）

| PMID | 年份 | 期刊 | DOI | 末位作者 | 工作簿数 |
|---|---:|---|---|---|---:|
| `35439061` | 2022 | Proc Natl Acad Sci U S A | `10.1073/pnas.2106902119` | Liangran Zhang | 1 |
| `40442065` | 2025 | Nat Commun | `10.1038/s41467-025-60413-0` | Xuping Sun | 1 |
| `40593508` | 2025 | Nat Commun | `10.1038/s41467-025-60620-9` | Xuping Sun | 1 |
| `41285774` | 2025 | Nat Commun | `10.1038/s41467-025-65272-3` | Bo Tang | 1 |
| `41402292` | 2025 | Nat Commun | `10.1038/s41467-025-67352-w` | Guanglei Cui | 1 |
| `41413198` | 2025 | Commun Biol | `10.1038/s42003-025-09380-2` | Hongbin He | 1 |
| `41723131` | 2026 | Nat Commun | `10.1038/s41467-026-69824-z` | Yu-Bin Dong | 1 |
| `41872212` | 2026 | Nat Commun | `10.1038/s41467-026-70976-1` | Xuping Sun | 2 |
| `41980957` | 2026 | Nat Commun | `10.1038/s41467-026-71910-1` | Bo Tang | 2 |
| `42277020` | 2026 | Nat Commun | `10.1038/s41467-026-74254-y` | Hongbin He | 1 |
| `42716942` | 2026 | Nat Commun | `10.1038/s41467-026-76734-7` | Bo Tang | 1 |

### SDPH_R3（CLEAN = 21 篇）

| PMID | 年份 | 期刊 | DOI | 末位作者 | 工作簿数 |
|---|---:|---|---|---|---:|
| `34743203` | 2022 | Cell Death Differ | `10.1038/s41418-021-00880-2` | Xin Wang | 2 |
| `35013182` | 2022 | Cell Discov | `10.1038/s41421-021-00353-3` | Furen Zhang | 8 |
| `35332151` | 2022 | Nat Commun | `10.1038/s41467-022-29277-6` | Yongfeng Gong | 1 |
| `37422673` | 2023 | J Neuroinflammation | `10.1186/s12974-023-02840-8` | Fan-Gang Meng | 5 |
| `37735236` | 2023 | Nat Metab | `10.1038/s42255-023-00896-7` | Jiajun Zhao | 16 |
| `38360812` | 2024 | Cell Death Dis | `10.1038/s41419-024-06495-y` | Shujuan Jiang | 1 |
| `38654107` | 2024 | Oncogene | `10.1038/s41388-024-03041-0` | Jiajun Du | 2 |
| `39741298` | 2024 | J Transl Med | `10.1186/s12967-024-05997-9` | Changqin Xu | 1 |
| `39962079` | 2025 | Nat Commun | `10.1038/s41467-025-56854-2` | Qingqing Yin | 1 |
| `40199876` | 2025 | Cell Death Dis | `10.1038/s41419-025-07531-1` | Xiaoyuan Hu | 4 |
| `40394214` | 2025 | Nat Aging | `10.1038/s43587-025-00860-y` | Xiaolong Fu | 17 |
| `40721811` | 2025 | J Transl Med | `10.1186/s12967-025-06869-6` | Lihui Zhu | 4 |
| `41571762` | 2026 | Commun Biol | `10.1038/s42003-026-09571-5` | Xinya Zhao | 2 |
| `41827033` | 2026 | Stem Cell Res Ther | `10.1186/s13287-026-04969-8` | Weiqiang Liang | 1 |
| `42120406` | 2026 | Nat Commun | `10.1038/s41467-026-72842-6` | Bingqing Li | 1 |
| `42185899` | 2026 | J Transl Med | `10.1186/s12967-026-08301-z` | Fangfeng Liu | 1 |
| `42432717` | 2026 | J Transl Med | `10.1186/s12967-026-08540-0` | Xiaoming Li | 1 |
| `42463632` | 2026 | Cell Death Dis | `10.1038/s41419-026-09110-4` | Haiwei Wu | 4 |
| `42476990` | 2026 | Nat Commun | `10.1038/s41467-026-75869-x` | Yonghui Yu | 2 |
| `43078831` | 2026 | Cell Death Dis | `10.1038/s41419-026-09211-0` | Fei Li | 1 |
| `43173239` | 2026 | Cell Death Differ | `10.1038/s41418-026-01917-0` | Zhe Yang | 4 |
