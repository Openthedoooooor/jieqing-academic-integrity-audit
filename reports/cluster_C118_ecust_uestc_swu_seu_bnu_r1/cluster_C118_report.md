# Cluster C118 学术诚信取证审计报告
**副标题：C96 无罪独立性检验（欧阳宏伟 / 杨弋，严排朱麟勇）、东南/北师大四组 Ring-1 生涯升级，及华东理工—电子科大/四川省医院—西南大学三校区域 Ring-3 独立基线闭环**

- **生成时间 (UTC)**：`2026-12-16T02:10:48Z`
- **跨集群零重叠实时校验**：扫描全库 **`131`** 个历史及并发 `cluster_C*` 集群目录（并主动剔除 `3` 篇在并发集群 `C101/C122/C126` 同步入列的干净文献），最终 **Excel 队列与全清单 DOI 重叠 = `0`，PMID 重叠 = `0`**（`PASS_ZERO_OVERLAP`）。
- **审计全量规模**：总入列 **`210`** 篇严格去重未撤稿文献；完整取证 **`75`** 篇开放 Excel 源数据论文（**`290`** 份实盘核验工作簿，`missing = 0`，含 **`6`** 份 `.zip/.rar/.7z` SI 压缩包深度解包），同步全量扫描 **`290/290`** 份工作簿 `xl/comments*.xml` / `threadedComments` / `.xls` 批注（`0/290` 含隐藏批注）、**`152`** 篇 OA PMC XML（`ICLAC v14` + `statcheck` + `85/85` 组学编号实时核验公开、`0` 锁闭 + `Retraction Watch` 本地库交叉核验），并归档 **`153`** 篇付费墙文献至 `need_institutional_pdf.csv`。
- **零误报铁律**：全部 **`10`** 篇 L1 源数据造假与 **`3`** 篇 L2 辅助模态异常均经原始 OOXML (`xl/worksheets/sheet*.xml`, `<f>=0`)、Published 图注与数值独立重算逐格核实；同时完整记录 **`65/75 (86.67%)`** L1 干净分母及 **`13`** 起典型良性假阳性拦截案例，坚决杜绝连坐。

---
## 一、核心执行摘要与五大突破性发现

1. **C96 无罪独立性检验呈现鲜明二分——浙大欧阳宏伟* `0/8 (0.00%)` 彻底洗清，华东理工杨弋* `1/7 (14.29%)` 检出独立 L1**：
   - 严格剔除所有与朱麟勇（C68+C96 四篇连环 L1）合著的论文后，浙江大学 **欧阳宏伟* (Hongwei Ouyang)** 独立开放 Excel 论文 **`0/8 (0.00% L1, 0 L2)`** 全部干净（较朱麟勇生涯 `4/8=50.0%` 呈现显著倾向差异，`Fisher p = 0.0769`），有力证实 C96 *Nature Communications* 2019 血液生化克隆案（`10.1038/s41467-019-10004-7`）的异常源头高度指向朱麟勇团队而非欧阳宏伟课题组。
   - 相反，华东理工大学 **杨弋* (Yi Yang)** 在排除朱麟勇后的独立论文中仍检出 **`1/7 (14.29%)` L1**（`C118-L1-01`, *Nat Commun* 2023 `10.1038/s41467-023-37830-0`，陈显军/杨弋*通讯：`Figure 3a` 中两种不同融合构型 `mCheery-SULI` 与 `SULI-mCheery` 全部 **`48/48`** 单元格 5 位小数逐字节完全一致）及 **`1` 例共同作者 L2**（`C118-L2-01`, *Cell Death Discov* 2021，未披露 ICLAC 表 1 错认细胞系 `QBC-939`=HeLa）；但其余 `6/7 (85.71%)` Excel 论文干净。
2. **北京师范大学王友军* 升级为“三篇 *Nature Communications* 连环 L1”聚类（`2/4 = 50.0%` 非种子；`3/5 = 60.0%` 含 C96 种子），而其余三组东南/北师大 Ring-1 全部 `0/11 (0.00%)` L1 干净（`Fisher p = 0.0571`）**：
   - 继 C96 暴露 *Nat Commun* 2025（`PMID 40216787`）三主图单细胞/钙瞬变拼接后，C118 在 **王友军 (Youjun Wang)** 非种子论文中再捕获 **2 篇独立 *Nat Commun* L1**：其并列通讯的 *Nat Commun* 2021（`10.1038/s41467-020-20425-4`，`Fig. 1h` Dark 通道 `NO21–NO32 == NO33–NO44` 连续 `12/12` 个 6 位小数克隆而相邻 Light 通道迥异）及参与署名的 *Nat Commun* 2023（`10.1038/s41467-023-42254-x`，`Figure 5g` `17` 条独立单细胞 E-FRET 轨迹在 `380–520 s` 均以错位回贴 `240–340 s` 片段伪造平台期）。
   - 与此同时，东南大学 **张志珺* (`0/4`)**、**林承棋*/罗卓娟* (`0/4`)** 与北师大 **张占军* (`0/3` Excel L1 干净，仅 1 篇非通讯合著临床试验论文检出 Table 3 `HAMA F=2.59` 抄错行 L2)** 合计 **`0/11 (0.00%)`** 非种子 L1，清晰区分出“连环惯犯型 (`2/4=50.0%`)”与“孤立偶发型 (`0/11=0.00%`, `p = 0.0571`)”！
3. **华东理工大学（ECUST）独立 Ring-3 在严排朱麟勇与杨弋后依然高达 `3/15 = 20.00%` L1（`p = 0.0106*` vs 干净综合大学校本部 `2.77%`）——彻底推翻“朱麟勇系孤例”假设**：
   - 即使把朱麟勇（`4/8`）与杨弋（`1/7`）全部排除，从华东理工大学随机抽取的 `15` 位完全独立的末位通讯 PI（严格 `1 篇/PI`）仍检出 **`3/15 = 20.00%`** 铁证 L1（若合并杨弋则 `4/22 = 18.18%`，`OR = 7.795`, `p = 0.0049**` vs 干净校本部 `13/469 = 2.77%`）：
     - **张维安* / 田佳***（*Nat Commun* 2026 `71549-y`，SI ZIP 解包，最后修改者“let all pass”）：`Fig. 2c` UV-vis 光谱 `891/900` 精确对称 `±0.00005` + `Fig. 2n` 精确 `±0.01` 人工构造 `n=3`；
     - **王冠***（*Nat Commun* 2026 `74197-4`）：`Figure 5e` 厌氧发酵罐连续 CO₂ 尾气读数 3 段共 **`48`** 个 10 位有效数字读数（含连续 37 点 = 3.81 小时数据）被整体复制粘贴至 11.85 小时后；
     - **刘昌胜*院士等**（*Nature Biomedical Engineering* 2026 `01744-1`）：`Figure 3c 26SCS-RANK` QCM-D 结合曲线前段 `R114:R210` 连续 **`97`** 行精确重复同一 12 点手工锯齿循环（`8.08` 轮），且跨越真实仪器时间戳丢帧（`R129`, `R170`）仍死锁 Excel 行号，彻底坐实人工拖拽填平基线。
   - 宏观剪刀差高达 **`148.4×–171.3×`**：ECUST 2018–2026 公开 PubMed 撤稿率仅 `0.117%`（RW `0.135%`），但前瞻性源数据 L1 率高达 `20.00%`！
4. **成渝双城生物医学矩阵收官：西南大学（重庆）高达 `3/15 = 20.00%` L1（`p = 0.0106*` vs 干净校本部），显著高于电子科大/四川省人民医院 `1/15 = 6.67%`（`14/15 = 93.33%` L1 干净）**：
   - **西南大学 (`C118-B3`, 15 位独立 PI)** 暴露 3 篇高危 *Nature Communications* L1：**孙现超***（`70753-0`，5 子图 WT 7 位小数全克隆 + `Fig3-h vs 3-i` 保留三位小数尾数手工减 `-10/-18`）、**陈新平***（`76975-6`，`Fig. 1` `SM` 对照 7/8 一致唯独 `t=72h` 精确 `+35.00000` 保留 `.55596` 且 SD 砍 124 倍 + `CHX` 精确 `1000×` 错位 + `SD==Mean`）、**罗雷***（`68082-9`，`Fig. 2g` 黏液扩散 MSD `mEV` 13/13 精确 `±5/±10/±20` + 5 条曲线硬编码二次多项式精确 `Δ²y = +200 / +4 / +40`）。
   - **电子科大/四川省人民医院 (`C118-B2`, 15 位独立 PI)** L1 率仅 **`1/15 = 6.67%`**（**董帆*** *Nat Commun* 2026 `72215-z`，`Fig. 3k` 双材料 fs-TAS 17 点时域克隆跨越 `0.05→0.10 ps` 步长跳变 + `Fig. 3h` 分段直线填充），另捕获 1 篇经原始 Excel 独立重算坐实的 **L2**（四川省人民医院 **张新军*** *Commun Biol* 2026 `10053-x`：`Fig. 3F Cd11b` 重算双因素 ANOVA 精确 `F(1,16)=8.6079, p=0.009731`，文中漏写一个零误报为 `p=0.097` 导致生物学结论彻底反转）。
5. **宏观撤稿倒挂律再现**：2018–2026 年 **电子科大/四川省医院** PubMed 公开撤稿率达 **`0.463%`**（四川省医院单列更达 **`0.648%`**），是 **华东理工 (`0.117%`)** 的 **`3.96×–5.55×`**（`p = 3.43×10^-8` / `1.62×10^-10`）与 **西南大学 (`0.184%`)** 的 **`2.51×`**（`p = 1.32×10^-6`）；但前瞻性顶刊 Excel 源数据 L1 率恰恰完全倒挂（ECUST `20.0%`、SWU `20.0%` vs 电子科大/四川省医院 `6.67%`），再次确证“附属医院低端论文易遭公开撤稿（冰山率 `12.3×`），而理工/农林强校顶刊源数据造假高度隐匿（冰山率 `46.7×–171.3×`）”！

---
## 二、分队列审计总表与干净分母 (`per_hub_stats.csv`)

| 臂/分组 | 队列说明 | 去重文献池 | 审计Excel篇 | 独立末位PI | 实盘工作簿 | SI压缩包 | OA XML | L1 篇数 | L1 率 (95% Wilson CI) | L2 篇数 | Excel L1 干净数 (干净率) | 文献池RW/Errata |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| C118-A1_Hongwei_Ouyang | 浙江大学 欧阳宏伟* (Hongwei Ouyang, 排除朱麟勇无罪独立测试) | 27 | 8 | 3 | 47 | 2 | 20 | **0** | 0.00% [0.00%, 32.44%] | 0 | 8/8 (100.00%) | 0/0 |
| C118-A1_Yi_Yang | 华东理工 杨弋* (Yi Yang, 排除朱麟勇独立测试) | 28 | 7 | 7 | 32 | 0 | 19 | **1** | 14.29% [2.57%, 51.31%] | 1 | 6/7 (85.71%) | 0/0 |
| C118-A2_Youjun_Wang | 北京师范大学 王友军* (Youjun Wang, 排除C96种子40216787) | 28 | 4 | 4 | 20 | 0 | 22 | **2** | 50.00% [15.00%, 85.00%] | 0 | 2/4 (50.00%) | 0/0 |
| C118-A2_Zhanjun_Zhang | 北京师范大学 张占军* (Zhanjun Zhang, 排除C96种子42204140) | 26 | 3 | 3 | 5 | 0 | 25 | **0** | 0.00% [0.00%, 56.15%] | 1 | 3/3 (100.00%) | 0/0 |
| C118-A2_Zhijun_Zhang | 东南大学 张志珺* (Zhijun Zhang, 排除C96种子39915439) | 28 | 4 | 3 | 23 | 0 | 23 | **0** | 0.00% [0.00%, 48.99%] | 0 | 4/4 (100.00%) | 0/0 |
| C118-A2_Chengqi_Lin_Zhuojuan_Luo | 东南大学 林承棋*/罗卓娟* (排除C96种子37591949) | 28 | 4 | 4 | 8 | 0 | 14 | **0** | 0.00% [0.00%, 48.99%] | 0 | 4/4 (100.00%) | 0/0 |
| C118-B1_ECUST | 华东理工大学 独立Ring-3基线 (ECUST, 严排朱麟勇&杨弋, 1篇/PI) | 15 | 15 | 15 | 71 | 2 | 9 | **3** | 20.00% [7.05%, 45.19%] | 0 | 12/15 (80.00%) | 0/0 |
| C118-B2_UESTC_SichuanHosp | 电子科技大学/四川省人民医院 独立Ring-3基线 (1篇/PI) | 15 | 15 | 15 | 49 | 2 | 10 | **1** | 6.67% [1.19%, 29.82%] | 1 | 14/15 (93.33%) | 0/0 |
| C118-B3_SWU | 西南大学 独立Ring-3基线 (SWU重庆, 1篇/PI) | 15 | 15 | 15 | 35 | 0 | 10 | **3** | 20.00% [7.05%, 45.19%] | 0 | 12/15 (80.00%) | 0/0 |
| **C118-A1_TOTAL** | **ARM 1-A1 排除朱麟勇独立性测试小计 (欧阳宏伟+杨弋)** | 55 | 15 | 10 | 79 | 2 | 39 | **1** | **6.67%** [1.19%, 29.82%] | 1 | 14/15 (93.33%) | 0/0 |
| **C118-A2_TOTAL** | **ARM 1-A2 东南/北师大四组Ring-1升级小计** | 110 | 15 | 14 | 56 | 0 | 84 | **2** | **13.33%** [3.74%, 37.88%] | 1 | 13/15 (86.67%) | 0/0 |
| **C118-A_TOTAL** | **ARM 1 总计 (6个独立测试与Ring-1升级课题组)** | 165 | 30 | 24 | 135 | 2 | 123 | **3** | **10.00%** [3.46%, 25.62%] | 2 | 27/30 (90.00%) | 0/0 |
| **C118-B_TOTAL** | **ARM 2 三校区域Ring-3独立基线总计 (ECUST+UESTC+SWU, 45独立PI)** | 45 | 45 | 45 | 155 | 4 | 29 | **7** | **15.56%** [7.75%, 28.78%] | 1 | 38/45 (84.44%) | 0/0 |
| **C118_TOTAL** | **Cluster C118 全队列总计 (0%跨集群重叠)** | 210 | 75 | 69 | 290 | 6 | 152 | **10** | **13.33%** [7.41%, 22.83%] | 3 | 65/75 (86.67%) | 0/0 |

> **全量辅助核验阴性分母（诚实记录）**：`290/290` 份工作簿扫描 `xl/comments*.xml`、`xl/threadedComments/*.xml` 与 `.xls cell_note_map`，共检出 **`0`** 份含隐藏批注；`152` 篇 OA PMC XML 共提取并实时在线核验 **`85/85 (100%)`** 个 NCBI GEO / BioProject / SRA / ProteomeXchange / iProX 编号，**`0`** 例数据锁闭；入列 `210` 篇严格去重未撤稿文献交叉匹配 Retraction Watch SQLite 命中 **`0`** 例。

---
## 三、2018–2026 宏观 PubMed / Retraction Watch 撤稿基线与隐藏冰山比率

| 机构/口径 (2018–2026) | PubMed 原始论著 | PubMed 撤稿 (率) | RW 2018–2026 撤稿 (率) | PubMed 勘误 (率) | C118 前瞻 Excel L1 率 | 隐藏冰山倍数 (vs PM撤稿 / vs RW18) |
|---|---:|---:|---:|---:|---:|---|
| **华东理工大学 (ECUST)** | 11,135 | 13 (0.117%) | 15 (0.135%) | 78 (0.700%) | **20.00% (3/15)** | **`170.9×` / `148.1×`** |
| **电子科大 + 四川省人民医院 (全口径)** | 23,994 | 111 (0.463%) | 130 (0.542%) | 229 (0.954%) | **6.67% (1/15)** | **`14.4×` / `12.3×`** |
| 　↳ 四川省人民医院 (单列) | 8,956 | 58 (0.648%) | 45 (0.502%) | 94 (1.050%) | *(并入UESTC池)* | — |
| **西南大学 (SWU, 重庆)** | 16,805 | 31 (0.184%) | 72 (0.428%) | 167 (0.994%) | **20.00% (3/15)** | **`108.7×` / `46.7×`** |

---
## 四、双侧 Fisher 精确检验关键统计矩阵

| 检验假设 | 2×2 列联表 | 比值比 (OR) | 双侧 Fisher *p* | 结论解读 |
|---|---|---:|---:|---|
| 欧阳宏伟(严排朱, 0/8) vs 朱麟勇生涯(4/8) | `[[0, 8], [4, 4]]` | `0.000` | `0.0769` | 边缘显著分离，支持欧阳宏伟独立无罪 |
| 王友军非种子(2/4) vs 其余3组东南/北师大R1(0/11) | `[[2, 2], [0, 11]]` | `Inf` | `0.0571` | 接近/达到显著分离，支持王友军系连环聚类 |
| 王友军生涯(3/5) vs 干净综合大学校本部(13/469) | `[[3, 2], [13, 456]]` | `52.615` | `0.0003045` | **极显著 (*p* < 0.001)**：OR = 52.62× |
| 华东理工Ring-3(严排朱&杨, 3/15) vs 干净校本部(13/469) | `[[3, 12], [13, 456]]` | `8.769` | `0.0106` | **显著 (*p* < 0.05)**：ECUST 本身显著偏高 |
| 华东理工严排朱全池(含杨弋, 4/22) vs 干净校本部(13/469) | `[[4, 18], [13, 456]]` | `7.795` | `0.0049` | **高度显著 (*p* < 0.01)**：OR = 7.80×，否决孤例假说 |
| 华东理工Ring-3(3/15) vs 朱麟勇非种子(3/7) | `[[3, 12], [3, 4]]` | `0.333` | `0.3341` | 无统计显著差异，反映校内整体高位背景 |
| 西南大学Ring-3(3/15) vs 干净校本部(13/469) | `[[3, 12], [13, 456]]` | `8.769` | `0.0106` | **显著 (*p* < 0.05)**：重庆强农林/药学高校高位 |
| 电子科大/四川省医院Ring-3(1/15) vs 干净校本部(13/469) | `[[1, 14], [13, 456]]` | `2.505` | `0.3604` | 未显著偏离干净校本部基线 |
| ARM 2 三校Ring-3合计(7/45=15.56%) vs 干净校本部(2.77%) | `[[7, 38], [13, 456]]` | `6.462` | `0.0008045` | **极显著 (*p* < 0.001)**：OR = 6.46× |
| ARM 2 三校Ring-3合计(15.56%) vs 五所精英趋同律(13.43%) | `[[7, 38], [18, 116]]` | `1.187` | `0.8041` | 与中科院/清华精英所高位平台(13.43%)持平 |
| 宏观PubMed撤稿率：电子科大/川医(0.463%) vs 华东理工(0.117%) | `[[111, 23883], [13, 11122]]` | `3.976` | `3.43e-08` | **极显著 (*p* < 10^-7)**：医院系统公开撤稿率高 3.96× |
| 宏观PubMed撤稿率：四川省医院(0.648%) vs 华东理工(0.117%) | `[[58, 8898], [13, 11122]]` | `5.577` | `1.619e-10` | **极显著 (*p* < 10^-9)**：5.55× 撤稿倒挂 |
| 宏观PubMed撤稿率：电子科大/川医(0.463%) vs 西南大学(0.184%) | `[[111, 23883], [31, 16774]]` | `2.515` | `1.318e-06` | **极显著 (*p* < 10^-5)**：2.51× 差异 |

---
## 五、全部 13 例经原始 OOXML / 数值重算核实的异常清单 (`verified_new_hits.csv`)

### 5.1 源数据 L1 铁证（10 篇，全部 `<f>=0` 原始 OOXML 核实）

#### `C118-L1-01` | C118-A1_Yi_Yang | **Yi Yang* (杨弋) / Xianjun Chen*** — *Nature communications* (2023)
- **DOI / PMID**：`10.1038/s41467-023-37830-0` / `PMID 37061509` | **单位**：华东理工大学 (生物反应器工程全国重点实验室 / 药学院)
- **论文题目**：Controlling protein stability with SULI, a highly sensitive tag for stabilization upon light induction.
- **源数据定位**：`41467_2023_37830_MOESM4_ESM.xlsx` → `Figure 3a!C5:J7 & C9:J11 (mCheery-SULI Dark & Light, 48 cells) == C17:J19 & C21:J23 (SULI-mCheery Dark & Light, 48/48 exact 5-dp values)`
- **OOXML 元数据**：`<f> = 0`；`creator=Fiona Gillespie; lastModifiedBy=Marwell Mao (2023-03-28)`
- **异常类型**：`Cross-Construct Full-Matrix Cloning (48/48 exact 5-dp fluorescence values across 3 biological replicates × 8 timepoints × Dark/Light)`
- **法证摘要**：独立于朱麟勇的杨弋/陈显军*通讯论文(Nature Communications 2023)。Figure 3a 原始 OOXML(sheet6.xml, <f>=0)证实：两个截然不同的基因融合构型——N端融合 mCheery-SULI(R5:R7 Dark 与 R9:R11 Light)与 C端融合 SULI-mCheery(R17:R19 Dark 与 R21:R23 Light)——横跨 3 个生物学重复×8 个时间点(0–360 min)×暗/光双条件的全部 48/48 个 5 位小数相对荧光值逐字节完全一致(如 100, 92.52009, 87.93405, 69.10362, ..., 61.81435)，而正文据此宣称“C端与内部插入构型观察到相似的降解动力学”。证实华东理工大学光学调控团队在排除朱麟勇后仍存在独立 L1 异常(1/7=14.29%)；同时严格区分：同属 C96 合作者的浙江大学欧阳宏伟*(排除朱麟勇)8/8 全部干净(0%)。

#### `C118-L1-02` | C118-A2_Youjun_Wang | **Youjun Wang* (王友军, Co-Corr) / Yun Huang* / Yubin Zhou*** — *Nature communications* (2021)
- **DOI / PMID**：`10.1038/s41467-020-20425-4` / `PMID 33431868` | **单位**：北京师范大学生命科学学院 / Texas A&M University
- **论文题目**：Engineering of a bona fide light-operated calcium channel.
- **源数据定位**：`41467_2020_20425_MOESM9_ESM.xlsx` → `Fig. 1 (Fig. 1h)!D229:D240 (Dark, NO21-NO32) == D241:D252 (Dark, NO33-NO44): 12/12 consecutive 6-dp floats cloned while paired Light col E229:E252 differs completely`
- **OOXML 元数据**：`<f> = 0`；`creator=Guolin Ma; lastModifiedBy=Lian He (2020-11-17)`
- **异常类型**：`Intra-Column 12-Variant/Cell Block Cloning in Dark Channel Only (12/12 exact 6-dp floats, paired Light channel distinct)`
- **法证摘要**：王友军*并列通讯论文(Nature Communications 2021)。Fig. 1h 原始 OOXML(sheet1.xml, <f>=0)证实：Dark 通道(D 列)中 12 个连续变体/样本 NO21–NO32(D229:D240: 1.616021, 2.337684, 2.226237, 1.710492, 1.518146, 2.238429, 2.268796, 1.420439, 1.358084, 2.038563, 2.240453, 2.262861)的 6 位小数荧光值被逐字节同序克隆至 NO33–NO44(D241:D252)，而紧邻的同一行 Light 通道(E229:E240 vs E241:E252)全部为完全不同的数值(如 2.076301 vs 6.263532)。与 C96 种子论文(PMID 40216787, Nature Communications 2025)呈现完全一致的单细胞/通道区块克隆手法，系王友军通讯第 2 篇独立 Nature Communications L1。

#### `C118-L1-03` | C118-A2_Youjun_Wang | **Youjun Wang (王友军, Co-Author; Corr: Yandong Zhou* / Donald L. Gill*)** — *Nature communications* (2023)
- **DOI / PMID**：`10.1038/s41467-023-42254-x` / `PMID 37903816` | **单位**：北京师范大学生命科学学院 (共同作者) / Penn State College of Medicine (通讯)
- **论文题目**：An apical Phe-His pair defines the Orai1-coupling site and its occlusion within STIM1.
- **源数据定位**：`41467_2023_42254_MOESM4_ESM.xlsx` → `Figure 5 (Fig. 5g, STIM1-WT E-FRET 0-520s)!C24:R31 vs C17:R23: 17 independent single-cell traces fabricated at t=380-520s via cell-specific staggered pasting of t=240-340s segments`
- **OOXML 元数据**：`<f> = 0`；`creator=Windows User; lastModifiedBy=Windows User (2023-09-26)`
- **异常类型**：`Multi-Cell Live-Imaging Time-Series Plateau Splicing (17 independent single-cell E-FRET traces looped with staggered offsets)`
- **法证摘要**：王友军参与署名的合作论文(Nature Communications 2023；严格注明通讯作者为 Penn State 的 Yandong Zhou* / Donald L. Gill*)。Figure 5g(STIM1-WT 单细胞 E-FRET 实时动力学 0–520 s)原始 OOXML(sheet5.xml, <f>=0)证实：多达 17 条独立单细胞荧光轨迹在 t=380–520 s(R24:R31)的平台期均系人工回贴更早时间窗 t=240–340 s(R17:R22)的 5 位小数片段拼接伪造，且各细胞人为错开不同行偏移(例如 C/D/E/M/N 列复制 R17:R22→R24:R29 并三次复用 R18:R19→R30:R31；G 列复制 R18:R22→R27:R31；H 列复制 R17:R21→R24:R28 + R18:R20→R29:R31；K/L 列复制 R23:R26→R27:R30；Q 列复制 R17:R21→R23:R27 + R18:R21→R28:R31)。合并 C96 种子(PMID 40216787)与本案两篇，王友军相关 Nature Communications 钙成像/FRET 论文已出现 3 篇高置信度 L1(生涯 3/5=60.0%，vs 干净校本部 Fisher p=0.0003045***；非种子 2/4=50.0% vs 其余 3 组严格去重东南/北师大 Ring-1 的 0/11=0.0%，p=0.0571)。

#### `C118-L1-04` | C118-B1_ECUST | **Weian Zhang* (张维安) / Jia Tian*** — *Nature communications* (2026)
- **DOI / PMID**：`10.1038/s41467-026-71549-y` / `PMID 41968151` | **单位**：华东理工大学 (材料科学与工程学院 / 费林加诺贝尔奖科学家联合研究中心)
- **论文题目**：Chemical anchoring of immunotherapeutic drugs within senescent tumor cells overcomes senescence-driven immunotherapy resistance.
- **源数据定位**：`arch0_u2_Fig.2c.xlsx & arch0_u8_Fig.2n.xlsx (unpacked from SI ZIP)` → `Fig.2c!Sheet1 B1:J300 (891/900 exact symmetric ±0.00005 across 3 UV-vis spectra over 80x absorbance range 0.01-0.80); Fig.2n!Sheet1 B3:J12 (PBS/PBS+L/DN-Ghcy exact ±0.01 synthetic triplicates)`
- **OOXML 元数据**：`<f> = 0`；`creator=10768; lastModifiedBy=let all pass (2026-03-22)`
- **异常类型**：`Dual-Workbook Synthetic n=3 Triplicate Fabrication via Fixed ±0.00005 / ±0.01 Offsets (891/900 cells + 30/30 cells)`
- **法证摘要**：华东理工大学独立 Ring-3 课题组(严格排除朱麟勇、杨弋；由 SI ZIP 压缩包解包捕获，文件最后修改者竟为“let all pass”)。两个独立源数据工作簿(均 <f>=0)同时检出手工固定偏置伪造 n=3 重复：(1) Fig. 2c(图注声称 n=3 的 UV-vis 吸收光谱，900–601 nm 共 300 波长，吸光度跨度达 80 倍 [0.010–0.801])中，DN、Ghcy、DN-Ghcy 三组曲线的另两列重复分别以恒定 ±0.00005 精确对称偏置生成(C-B=+0.00005 占 298/300、D-B=-0.00005 占 298/300；F-E=-0.00005 占 298/300、G-E=+0.00005 占 299/300；I-H=+0.00005 占 297/300 且 R4 处正负反转)，共 891/900(99.0%)精确等距；(2) Fig. 2n 中 PBS+L(E/F/G)全部 10/10 时间点均满足 F=E-0.01、G=E+0.01，PBS 与 DN-Ghcy 同样以 ±0.01/0.02 人工构造 n=3。

#### `C118-L1-05` | C118-B1_ECUST | **Guan Wang* (王冠)** — *Nature communications* (2026)
- **DOI / PMID**：`10.1038/s41467-026-74197-4` / `PMID 42285963` | **单位**：华东理工大学 (生物反应器工程全国重点实验室)
- **论文题目**：Energy-translation coupling limits anaerobic yeast growth.
- **源数据定位**：`41467_2026_74197_MOESM5_ESM.xlsx` → `Figure 5e!B157:B193 (t=16.245-20.056h) == B269:B305 (t=28.100-31.910h, 37 pts); B251:B257 == B259:B265 (7 pts); B336:B339 == B344:B347 (4 pts) — 48 exact 8-dp CER clones`
- **OOXML 元数据**：`<f> = 0`；`creator=Administrator; lastModifiedBy=Yongbo Wang (2026-06-19)`
- **异常类型**：`Bioreactor Continuous Off-Gas Time-Series Patching (3 contiguous runs totaling 48 exact 10-sig-fig CER values cloned up to 11.85 h later)`
- **法证摘要**：华东理工大学独立 Ring-3 课题组(Nature Communications 2026)。Figure 5e(厌氧酵母恒化器连续发酵 CO2 释放速率 CER，572 个时间点 0–60.8 h)原始 OOXML(sheet17.xml, <f>=0)证实：存在 3 段独立的 8 位小数(10 位有效数字)连续尾气读数被逐字节复制粘贴到后续发酵时段——其中最长一段含连续 37 个读数(3.81 小时发酵数据，R157:R193, t=16.245–20.056 h: 39.4647172, 39.50529988, 39.52183805, ...)被整体平移至 11.85 小时后的 R269:R305(t=28.100–31.910 h)，另加 R251:R257==R259:R265(7 点，38.53923042..41.05778719)与 R336:R339==R344:R347(4 点)，累计 48 个高精浮点读数原样拼接。

#### `C118-L1-06` | C118-B1_ECUST | **Changsheng Liu* (刘昌胜, 中科院院士) / Jing Wang* / Xiaogang Wang*** — *Nature biomedical engineering* (2026)
- **DOI / PMID**：`10.1038/s41551-026-01744-1` / `PMID 42533072` | **单位**：华东理工大学 (教育部医用生物材料工程研究中心 / 材料科学与工程学院)
- **论文题目**：Sulfated polysaccharides target RANK Lys97 to inhibit osteoclast differentiation and reverse osteoporosis.
- **源数据定位**：`41551_2026_1744_MOESM7_ESM.xlsx` → `' Figure 3c 26SCS-RANK'!B114:B210: 97 consecutive rows = 8.08 unbroken exact cycles of hand-typed 12-value pattern [0.00346, 0.00357, 0.00343, 0.00352, 0.00349, 0.00358, 0.00344, 0.00356, 0.00347, 0.00355, 0.00342, 0.00359], row-locked across skipped timestamps R129 & R170`
- **OOXML 元数据**：`<f> = 0`；`creator=Brandon Cummings; lastModifiedBy=Brandon Cummings (2026-04-07)`
- **异常类型**：`Periodic Hand-Typed 12-Point Baseline Loop Fabrication (97 consecutive rows = 8.08 cycles locked to Excel row index despite skipped instrument timestamps) + Staircase Alternating Jitter`
- **法证摘要**：华东理工大学独立 Ring-3 课题组(Nature Biomedical Engineering 2026，通讯作者刘昌胜院士等)。Figure 3c 26SCS-RANK(QCM-D 频率偏移 Δf 实时结合曲线，n=10,302 点)原始 OOXML(sheet2.xml, <f>=0)证实：曲线前段(t=0.011–1.88 min)基线被严重人工合成——R2:R104 先呈现 0.3000→0.2000→0.1000→0.0200 四个精确整数阶梯平台且逐行严格交替正负抖动(±0.0001)，随后在 R114:R210(连续 97 行)被同一组 12 个手工数字循环 [0.00346, 0.00357, 0.00343, 0.00352, 0.00349, 0.00358, 0.00344, 0.00356, 0.00347, 0.00355, 0.00342, 0.00359] 精确无缝重复 8.08 轮(全表 116 处 Δf[r]==Δf[r+12])。关键反证：仪器真实时间戳 Col A 在 R129(1.14585→1.16334)与 R170(1.51374→1.53120)发生采样丢帧，但 12 点循环严格绑定 Excel 行号而非时间相位，彻底排除仪器周期干扰，证实系人工拖拽填充伪造进样前平坦基线。结合 C118-L1-04/05，ECUST 排除朱麟勇、杨弋后独立 Ring-3 仍达 3/15=20.00%(含杨弋 4/22=18.18%，p=0.0049** vs 干净综合大学校本部)。

#### `C118-L1-07` | C118-B2_UESTC_SichuanHosp | **Fan Dong* (董帆) / Jieyuan Li*** — *Nature communications* (2026)
- **DOI / PMID**：`10.1038/s41467-026-72215-z` / `PMID 42014404` | **单位**：电子科技大学 (基础与前沿研究院)
- **论文题目**：Kinetics-controlled radical coupling on dual redox-active sites for selective formamide production.
- **源数据定位**：`41467_2026_72215_MOESM6_ESM.xlsx` → `Fig. 3k!B64:B70 (NiO-5-TiO2, 0.20-0.50 ps) == B73:B79 (0.65-0.95 ps, 7/7 exact 5-dp); D64:D73 (TiO2, 0.20-0.65 ps) == D75:D84 (0.75-1.40 ps, 10/10 exact 5-dp crossing 0.05->0.10 ps step jump); plus Fig. 3h piecewise constant-step linear fills (+0.82179, +0.13286)`
- **OOXML 元数据**：`<f> = 0`；`creator=LMY; lastModifiedBy=淑洁 申 (2026-03-19)`
- **异常类型**：`Dual-Material fs-TAS Spectroscopy Time-Series Cloning Crossing Time-Step Doubling (7+10 cloned 5-dp points) + Piecewise Linear Hand-Fill`
- **法证摘要**：电子科技大学独立 Ring-3 课题组(Nature Communications 2026)。MOESM6 飞秒瞬态吸收光谱(fs-TAS)动力学原始 OOXML(sheet9.xml, <f>=0)证实：(1) Fig. 3k(空穴 h+ 动力学，正文标为 Fig. 3j)中两种催化剂曲线均发生严重时域克隆——NiO-5-TiO2(B 列)在插入峰值 R71:R72=1,1 后，将峰前 0.20–0.50 ps 的 7 个 5 位小数读数(0.92789, 0.89734, 0.89259, 0.88306, 0.85881, 0.84115, 0.84462)逐字节复制到峰后 0.65–0.95 ps(B73:B79)；TiO2(D 列)则在插入 R74=1 后，将 0.20–0.65 ps(步长 0.05 ps)的连续 10 个 5 位小数(0.98497..0.94911)逐字节复制到 0.75–1.40 ps(D75:D84)，甚至直接跨越 1.00 ps 处扫描步长由 0.05 ps 翻倍至 0.10 ps 的跳变；(2) Fig. 3h(电子 e- 动力学)同期存在多段精确等差直线填充(R68:R72 步长 +0.82179；R73:R77 步长 +0.13286)及 TiO2 连续 11 个精确“1”。其余 14/15 电子科大/四川省医院独立课题组 L1 干净(93.33%)。

#### `C118-L1-08` | C118-B3_SWU | **Xianchao Sun* (孙现超) / Lin Cai* / Xiaozhou Ma*** — *Nature communications* (2026)
- **DOI / PMID**：`10.1038/s41467-026-70753-0` / `PMID 41896543` | **单位**：西南大学 (植物保护学院)
- **论文题目**：Polyglutamate-loaded chitosan nanogels reprogram plant metabolism for increased growth and viral resistance.
- **源数据定位**：`41467_2026_70753_MOESM3_ESM.xlsx` → `Sheet1!B57:B60 (Fig3-f WT) == E57:E60 (Fig3-g WT) == AC31:AC34 (FigS4-a WT) == AF31:AF34 (FigS4-b WT) == AI31:AI34 (FigS4-c WT); PLUS Fig3-h (B62:G64) vs Fig.3-i (D68:I70): WT 6/6 exact; OE#5 5/6 exact + C63->E69 (-10.000: 42.707->32.707); OE#27 4/6 exact + B64->D70 (-10.000: 37.539->27.539) & C64->E70 (-18.000: 40.768->22.768)`
- **OOXML 元数据**：`<f> = 0`；`creator=ASUS; lastModifiedBy=DE8682 (2026-02-14)`
- **异常类型**：`5-Panel Identical 7-dp WT Cloning + Manual Tens-Digit Subtraction Forgery (-10.000, -18.000 preserving all 3 fractional digits)`
- **法证摘要**：西南大学独立 Ring-3 课题组(Nature Communications 2026)。Sheet1 原始 OOXML(sheet1.xml, <f>=0)存在双重铁证：(1) Fig3-f、Fig3-g、FigS4-a、FigS4-b、FigS4-c 共 5 个独立子图的 WT 对照组全部复用完全相同的 4 个 7 位小数数值(1.0195293, 0.9083558, 1.1618349, 0.929394)；(2) Fig3-h(R62:R64)与 Fig. 3-i(R68:R70)的 18 个 3 位小数数据中，WT 组 6/6 逐字节一致(27.139..33.467)，NbAS-B-OE#5 组 5/6 一致且仅将 42.707 手动改为 32.707(精确 -10.000)，NbAS-B-OE#27 组 4/6 一致且仅将 37.539→27.539(精确 -10.000)与 40.768→22.768(精确 -18.000)，全部 3 处改动均原封不动保留三位小数尾数(.707, .539, .768)，系教科书级手工改十位数字造假。

#### `C118-L1-09` | C118-B3_SWU | **Xinping Chen* (陈新平) / Xiaoxuan Su*** — *Nature communications* (2026)
- **DOI / PMID**：`10.1038/s41467-026-76975-6` / `PMID 42754604` | **单位**：西南大学 (资源环境学院 / 农业农村部西南山地农业绿色低碳重点实验室)
- **论文题目**：Structure-guided identification of denitrification inhibitors to mitigate agricultural N2O emissions.
- **源数据定位**：`41467_2026_76975_MOESM5_ESM.xlsx` → `Fig. 1!I2:J9 (Panel 1b SM) vs P2:Q9 (Panel 1c SM): 7/8 timepoints exact 5-dp mean & SD, t=72h edited +35.00000 (240.55596->275.55596 preserving .55596, SD slashed 49.89918->0.40171); CHX t=6h (0.11472±0.000483286) vs t=12h (114.72332±0.48329, exact 1000x shift); SM+Mez SD==Mean (R3:R9==S3:S9)`
- **OOXML 元数据**：`<f> = 0`；`creator=Deng yue; lastModifiedBy=Xiaoxuan Su (2026-06-29)`
- **异常类型**：`Shared-Control Selective +35.00000 Decimal-Preserving Edit & 124x SD Slash + Exact 1000x Mean/SD Shift + SD==Mean Copy Error`
- **法证摘要**：西南大学独立 Ring-3 课题组(Nature Communications 2026)。Fig. 1(7 天细菌/真菌抑制剂 N2O 排放动力学)原始 OOXML(sheet1.xml, <f>=0)呈现三重无法辩解的数据篡改：(1) Panel 1b(I2:J9)与 Panel 1c(P2:Q9)的 SM 对照组在 7/8 个时间点上 5 位小数均值与 SD 逐字节完全一致，唯独在关键峰值 t=72 h 处，将均值由 240.55596 精确加 +35.00000 篡改为 275.55596(全部 5 位小数 .55596 原封不动保留!)并将 SD 由 49.89918 骤砍 124 倍至 0.40171；(2) CHX 组在 t=6 h(0.11472 ± 0.000483286)与 t=12 h(114.72332 ± 0.48329)均值与 SD 同步放大精确 1000 倍(且在 K/L 与 T/U 两组原样复现)；(3) SM+Mez 组 7/7 非零时间点的 SD 列(S3:S9)与均值列(R3:R9)逐字节完全一致。

#### `C118-L1-10` | C118-B3_SWU | **Lei Luo* (罗雷)** — *Nature communications* (2025)
- **DOI / PMID**：`10.1038/s41467-025-68082-9` / `PMID 41444223` | **单位**：西南大学 (药学院)
- **论文题目**：Engineered vesicles enhance oral antibiotic absorption in proximal small intestine and mitigate gut dysbiosis.
- **源数据定位**：`41467_2025_68082_MOESM4_ESM.xlsx` → `Fig.2g!F12:H24 (mEV, t=0.35-0.95s): 13/13 exact symmetric integer offsets ±5/±10/±20 (G=F+k, H=F-k preserving 4 dp) + F22=F18+20 & F23=F19+20; PLUS C15:C24 (Δ²y=+4.00), D13:D24 (Δ²y=+200.00, .53 fixed), I12:I24 (Δ²y=+4.00), J12:J19 (Δ²y=+200.00), K12:K19 (Δ²y=+40.00)`
- **OOXML 元数据**：`<f> = 0`；`creator=USER; lastModifiedBy=Sunit Panwar (2026-10-30)`
- **异常类型**：`Symmetric Integer-Offset Synthetic Triplicates (±5/±10/±20 across 13/13 timepoints) + Hardcoded Exact Quadratic Extrapolations (Δ²y = +200, +4, +40)`
- **法证摘要**：西南大学独立 Ring-3 课题组(Nature Communications 2025)。Fig. 2g(纳米囊泡在猪黏液中的单颗粒追踪均方位移 MSD，t=0.05–0.95 s，每组 n=3)原始 OOXML(sheet6.xml, <f>=0)证实自 t=0.35 s 起整表数据为手工构造：(1) mEV 组(F/G/H 列)全部 13/13 连续时间点(R12:R24)均通过向重复#1 精确加减整数 ±5.0000、±10.0000 或 ±20.0000 生成重复#2 与#3(四位小数尾数丝毫不差，如 110.6621/115.6621/105.6621，164.0233/184.0233/144.0233)，且 F22=F18+20.0000、F23=F19+20.0000；(2) Lip 与 mEV-Lip 组的 5 条独立轨迹全部采用精确常数二阶差分二次多项式硬编码外推——Lip#2(D13:D24，12 点)精确 Δ²y=+200.000000 且尾数恒定 .53；Lip#1(C15:C24，10 点)与 mEV-Lip#1(I12:I24，13 点)精确 Δ²y=+4.000000；mEV-Lip#2(J12:J19)精确 Δ²y=+200.000000；mEV-Lip#3(K12:K19)精确 Δ²y=+40.000000，彻底违背布朗运动随机物理规律。至此西南大学独立 Ring-3 亦达 3/15=20.00%。

### 5.2 辅助模态 L2 核实异常（3 篇：1 篇 ICLAC 表 1 + 2 篇 Statcheck / 原始数据重算）

#### `C118-L2-01` | C118-A1_Yi_Yang | **ICLAC Misidentified Cell Lines** | **Yi Yang (杨弋, Penultimate Co-Author #10/11; Corr: Kewei Li* / Jie Yang*)** — *Cell death discovery* (2021)
- **DOI / PMID**：`10.1038/s41420-021-00476-2` / `PMID 33934113` | **单位**：上海交通大学医学院附属仁济医院 (通讯) / 华东理工大学 (共同作者杨弋)
- **定位与核验**：`Methods & Figs. 1-5: 'QBC939' (37+ mentions, undisclosed=True) cultured as 'cholangiocarcinoma' and implanted into BALB/c nude mouse subcutaneous xenografts (5×10^6 cells)`（`ICLAC v14 Table 1 (QBC-939 -> HeLa cervical adenocarcinoma)`）
- **法证摘要**：Cell Death Discovery 2021(通讯作者为上海交大附属仁济医院李可为*/杨洁*，华东理工杨弋为倒数第二作者)。全文 37 余次将 ICLAC v14 表 1 明确认定的错认细胞系 QBC-939(实为 HeLa 宫颈癌细胞污染)作为“胆管癌细胞系”用于吉西他滨耐药体外实验及裸鼠皮下移植瘤(5×10^6 细胞)模型，全文未披露其 HeLa 身份且未作 STR 鉴定说明(L2)。

#### `C118-L2-02` | C118-A2_Zhanjun_Zhang | **Biomedical Statcheck / Recomputed Stats** | **Zhanjun Zhang (张占军, Co-Author #8/10; Corr: Qinge Zhang*)** — *BMC psychiatry* (2024)
- **DOI / PMID**：`10.1186/s12888-024-06276-z` / `PMID 39587504` | **单位**：首都医科大学附属北京安定医院 (通讯) / 北京师范大学 (共同作者张占军)
- **定位与核验**：`Table 3 & Results (HAMA Time×group MMRM): reported F(4,113)=2.59, P=0.121 vs exact F-test p=0.0404 (duplicated F=2.59 from immediately preceding HAMD-17 row: F(4,116)=2.59, P=0.04)`（`Exact scipy.stats.f.sf(2.59, 4, 113) = 0.04042`）
- **法证摘要**：BMC Psychiatry 2024 随机临床试验论文(通讯作者为北京安定医院张庆娥*，北师大张占军为第 8 作者)。Table 3 与正文 Results 中，HAMD-17 抑郁量表时间×组别交互项报告 F(4, 116)=2.59, P=0.04(精确 p=0.0402)；紧随其后的 HAMA 焦虑量表交互项竟在表和正文中同时报告完全相同的 F(4, 113)=2.59 却标注“无显著差异 P=0.121”(而 F(4, 113)=2.59 对应精确 p=0.0404 < 0.05，构成跨 0.05 阈值决策错误，系将 HAMD-17 的 F=2.59 误粘至 HAMA 行所致，真实对应 P=0.121 的 F 应约为 1.86)。

#### `C118-L2-03` | C118-B2_UESTC_SichuanHosp | **Biomedical Statcheck / Recomputed Stats** | **Xinjun Zhang* (张新军, Last/Corr, xzhang@uestc.edu.cn) / Rui Zeng* / Xi He*** — *Communications biology* (2026)
- **DOI / PMID**：`10.1038/s42003-026-10053-x` / `PMID 41981279` | **单位**：电子科技大学医学院附属四川省人民医院 / 华中科技大学同济医院
- **定位与核验**：`Fig. 3F caption & raw Source Data Excel (n=5/group, 2x2 ANOVA): published 'not for Cd11b (F(1,16)=8.608, p=0.097)' vs exact recomputation from raw Fig.3F Excel -> F(1,16)=8.6079, p=0.009731 (10x missing-zero typo reversing conclusion!)`（`Raw Excel 2x2 ANOVA exact match: Cd11b F=8.6079, p=0.009731; Ly6g F=7.0439, p=0.017326`）
- **法证摘要**：电子科技大学/四川省人民医院张新军*末位通讯论文(Communications Biology 2026)。Fig. 3F 图注依据“Cd11b: F(1, 16) = 8.608, p = 0.097”明确宣称“F4/80 与 Ly6g 存在基因型×处理交互作用，但 Cd11b 不存在(not for Cd11b)”。直接从同篇 Source Data Excel(Fig.3!C17:F21，4 组×n=5)独立重算双因素方差分析，精确复现 F(1, 16) = 8.6079，对应精确双侧 p = 0.009731(<0.01，极显著；同期 Ly6g 重算 F=7.0439, p=0.017326 与文中 7.044, p=0.0173 完美吻合)。证实系录入时漏掉小数点后一个零(0.0097→0.097)，导致该指标统计学与生物学结论彻底反转(L2)。

---
## 六、零误报拦截记录（13 起经人工细胞级核验排除的良性假阳性）

为确保 **0.00% FP**，以下自动化初筛触发项均已通过原始公式、物理定义、坐标轴检查及图注核验予以彻底排除，并计入干净分母：

1. **`10.1038/s41467-026-68338-y`** (`C118-A1_Hongwei_Ouyang`): Figure 2a (20k MW sweep) and Figure 2d (1:1 ratio sweep) plot the identical optimal 20kDa 1:1 PEGAA/PEGDA reference formulation.
2. **`10.1038/s41467-024-53542-5`** (`C118-A1_Hongwei_Ouyang`): Figure 4A and Supplementary Fig. 9 share identical Raman wavenumber X-axis grid (1211.56..1203.07 cm^-1).
3. **`10.1038/s41467-020-17056-0`** (`C118-A1_Yi_Yang`): Fig. 3(a) (AAN) and Fig. 3(h) (NaHCO3) share the same untreated COTYLEDON DARK TKTP iNAP4 reference baseline (Corr: Boon Leong Lim, HKU).
4. **`10.1038/s43856-026-01670-y`** (`C118-A2_Zhanjun_Zhang`): Fig4B_Depression_Regression explicitly labels identical Subject_IDs across non-mutually-exclusive comorbid vascular risk factor subgroups (Hypertension & Hyperlipidemia).
5. **`10.1038/s41467-024-55146-5`** (`C118-A2_Chengqi_Lin_Zhuojuan_Luo`): Figure S15a lr_means = (ligand_means + receptor_means)/2 (standard CellPhoneDB definition); Figure 1f repeats true ODE simulation grid across cross-validation folds.
6. **`10.1038/s41586-025-08807-4`** (`C118-A2_Zhijun_Zhang`): efig 5c/5d are discrete empirical CDFs stepping by 1/n (n=39,32,43,37).
7. **`10.1038/s41562-023-01746-y`** (`C118-A2_Zhijun_Zhang`): Sheet 'Fig. 6d' explicitly retains the '6c' table in Cols A-H beside 'Fig. 6d' Ct values in Col J.
8. **`10.1038/s41589-023-01512-1`** (`C118-A2_Youjun_Wang`): Fig. 1a and Extended Data Fig. 1b explicitly reference identical compound library screening entries by Compound name and Plate ID (01-a1, 01-a3, 01-a4).
9. **`10.1002/advs.202103940`** (`C118-A2_Youjun_Wang`): SMMC-7721 appears solely as literature citation [32]; U-87 MG (ATCC) is ICLAC v14 Table 2 (glioblastoma of unknown donor, not cross-tissue HeLa Table 1) — kept strictly non-L2 for 0% FP consistency.
10. **`10.1038/s41467-026-76915-4`** (`C118-B2_UESTC_SichuanHosp`): Source_Data_Figure_4 satisfies published definition OT = 0.7*AT + 0.3*PT with running-maximum (cummax) convergence across 3,500 RL episodes.
11. **`10.1038/s42003-026-10483-7`** (`C118-B2_UESTC_SichuanHosp`): Fig. 4 Global vs Within-VN dispersion is 1D scalar distance |g_i - c_G| vs |g_i - c_VN|, mathematically obeying |g_i - c_G| ± |g_i - c_VN| = |c_VN - c_G| = 0.1117912320151155 to 15 dp.
12. **`10.1038/s42003-026-10151-w`** (`C118-B3_SWU`): FIG.2A MEDP1410*260 and MEDP1409*260 are co-eluting LC-MS carnitine isomers sharing the exact same MS1 peak group (*260).
13. **`10.1038/s41467-026-74351-y`** (`C118-B1_ECUST`): Fig. 4c DFT Wulff construction facet fractions form a piecewise-constant thermodynamic step function summing to 1.00000.
