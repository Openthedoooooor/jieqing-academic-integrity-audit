# 2019–2024 旗舰期刊未标红杰青论文图像取证猎杀报告 — Wave-2（Agent 19）

**生成时间**：2026-12-16  
**计算节点**：R1 服务器（CentOS 7，48 核 / 250 GB RAM，并发严格限制 12 线程）  
**远端隔离目录**：`/home/auditor/data4/paper_audit/r1_flagship_image_hunt_w2/`  
**本地汇总目录**：`d:\coding\论文审查\reports\r1_flagship_image_hunt_w2\`

---

## 一、核心取证摘要与跨波次情报突破

在 Wave-1（80 篇）零误报捕获未标红旗舰论文 `PMC7359093`（*Theranostics* 2020，杰青 `81925021`）两处独立 L1 免疫荧光复制的基础上，Wave-2 严格剔除 Wave-1 全部 80 个 PMCID（经程序断言 **0 重叠**），在 R1 上对剩余全部 **799 篇**严格互斥的 2019–2024 旗舰期刊未撤稿杰青候选进行了 AWS S3 `pmc-oa-opendata` 全量探活，筛出 **564 篇**验证杰青 OA 论文，并精选下载排名前 **120 篇严格互斥的医院/医学院旗舰杰青论文**（**116 篇 C9/985 附属医院及医学院 [96.7%] + 4 篇顶尖医科附属医院 [3.3%] = 100% 临床医学与附属医院队列**，覆盖全部 12 种 Agent 13 高危旗舰期刊）。

下载后自动识别并剔除了 11 篇 Springer/Nature 论文的 **57 个 AWS S3 v1/v2 同图重复文件**，对 **871 张唯一高清复合图**运行了三轮递进取证（Pass 1 粗粒度子图 + WB CSTD → Pass 2 1px 紧致网格原子切图 + 精确 RootSIFT SGEMM + 零截断尾部补扫 → Pass 3 重点论文全量原子精审），累计扫描 **11,693 个子图表征**、评估 **881,778 对子图**（篇内 **463,312** 对 + 跨篇 **411,262** 对 + Pass 3 精审 **7,204** 对），并对全部非同排荧光/跨图/翻转/非荧光/尾部候选（共 **151 项** + 15 项 Top WB CSTD）逐一人工目视复核，**零误报**。

### 核心取证结果速览

| 维度 / 指标 | Wave-2 实测结果 |
|---|---|
| 严格排除 Wave-1 后剩余 PMC `esearch` 唯一 PMCID | **810** 篇（经 Retraction Watch 114,573 DOI / 63,935 PMID + 标题排非研究后 **799** 篇） |
| AWS S3 全量探活 / 杰青 OA 验证 / 最终下载 | 探活 **799** 篇 → 验证 **564** 篇 → 下载 **120** 篇（**0** 重叠，**871** 张唯一高清图） |
| C9/985 附属医院及医学院占比 | **116 / 120（96.7%）**（另有顶尖医科附属医院 4 篇，总医院占比 **100%**） |
| 覆盖旗舰期刊 / 课题组跨篇簇 | 全部 **12** 种旗舰期刊；**30** 个同杰青项目号簇、**44** 个同 PI 簇（**50** 对同项目/PI 跨篇，**165** 对含同机构簇） |
| 提取有效子图与累计比对对数 | Pass 1 **2,873** + Pass 2 **8,820**（总 **11,693**）；累计评估 **881,778** 对（篇内 **463,312** + 跨篇 **411,262** + Pass 3 **7,204**） |
| **严格未发现 / 未标红 L2 图像缺陷（0 撤稿 / 0 勘误 / 0 PubPeer）** | **1 处（`PMC11792037` Fig. 2E `3M VP` 合并图相对单通道水平镜像翻转 `hflip`；竟与 Wave-1 命中同一国家杰青项目 `81925021` / PI `Qiang Zhao`！）** |
| **盲扫重现的出版商实证真值 L1 复制（2025 年 5 月已发勘误）** | **1 处（`PMC10558635` Fig. 7C `pH 5.5–6.0` vs `pH 6.1–6.5` 仅 9.5% 边角 H&E 重叠；经 Wiley 官方勘误 `10.1002/advs.202500244` 逐字印证，实证检出极微弱局部复制能力，透明排除出未发现 L1 计数）** |
| 严格未发现 L1 / 跨论文复制 / WB CSTD 拼接 / 误报 | **0 / 0 / 0 / 0** |

> **跨波次（200 篇独立盲扫）核心情报发现**：在 Wave-1（80 篇）与 Wave-2（120 篇）总计 **200 篇严格互斥的未标红旗舰杰青论文**的完全盲扫中，**NSFC 杰青项目 `81925021`（通讯作者 `Qiang Zhao`，南开大学）是唯一在两个独立波次中连续触发目视确证图像异常的项目/团队**——Wave-1 检出 `PMC7359093`（*Theranostics* 2020）两处未发现 L1 跨组/跨模型荧光复制，Wave-2 再次独立盲扫检出 `PMC11792037`（*Advanced Science* 2025）Fig. 2E 未发现 L2 水平镜像翻转缺陷，强力印证了重点团队全量 Ring-1 审计的高优先价值。

---

## 二、Wave-2 120 篇严格互斥队列结构

| 旗舰期刊 | 论文数 | 占比 |
|---|---:|---:|
| *Advanced Science* | 28 | 23.3% |
| *Nature Communications* | 28 | 23.3% |
| *Cell Discovery* | 21 | 17.5% |
| *Signal Transduction and Targeted Therapy* | 17 | 14.2% |
| *Theranostics* | 11 | 9.2% |
| *Cell Death & Disease* | 8 | 6.7% |
| *Molecular Therapy – Nucleic Acids* | 2 | 1.7% |
| *Molecular Cancer* / *Molecular Therapy* / *Oncogene* / *Cancer Research* / *JECCR* | 各 1（共 5） | 4.2% |
| **合计** | **120** | **100.0%** |

- **发表年份**：2019 年 **7** 篇、2020 年 **8** 篇、2021 年 **30** 篇、2022 年 **23** 篇、2023 年 **28** 篇、2024 年 **21** 篇、2025 印刷（2024 epub）**3** 篇。
- **机构层级**：`C9_985_AFFILIATED_HOSPITAL_MED` **116** 篇（96.7%），`TOP_MED_UNIV_HOSPITAL` **4** 篇（3.3%）。

---

## 三、目视确证异常档案（严苛分级 · 零误报）

### 3.1 严格未发现 / 未标红 L2 图像缺陷：`W2-L2-01`（`PMC11792037`）

- **标题**：*Localized COUP-TFII pDNA Delivery Modulates Stem/Progenitor Cell Differentiation to Enhance Endothelialization and Inhibit Calcification of Decellularized Allografts*
- **标识**：PMCID `PMC11792037` ｜ PMID `39656938` ｜ DOI `10.1002/advs.202409744`
- **期刊与年份**：*Advanced Science*（2024 年 12 月在线 / 2025 卷期）
- **国家杰青项目号**：**`81925021`**（与 Wave-1 确证双 L1 论文 `PMC7359093` 属同一杰青项目！）
- **通讯作者（PI）**：**Adam C. Midgley, Guohao Dai, Qiang Zhao**
- **依托/合作机构**：南开大学生命科学学院药物化学生物学国家重点实验室 / 生物活性材料教育部重点实验室；北京大学医学部心血管研究所；美国东北大学
- **未标红核验**：Retraction Watch **0 记录**；PubMed/PMC **无撤稿、无勘误**；实时 Web 检索 PubPeer **0 条曝光（纯新发现）**。
- **异常位置与定性**：**Figure 2E（`3M VP` 行）**——公开发表的合并通道图 **`OC Sca-1 DAPI`** 相对其左侧同一行的两张单通道原图 **`OC`（绿）** 与 **`Sca-1`（红）** 发生了精确的**水平镜像翻转（`hflip`）**，而紧邻下方的 `3M CP` 行则完全未翻转。因发生于同一样本单通道与合并图之间，严格按 L2（未解释的同样本拼图水平镜像翻转缺陷）分级，绝不夸大为 L1 跨组造假。
- **量化取证指标**：
  - Pass 2 1px 紧致网格双通道独立检出：`W2P2_021`（`hflip, ch_G -> ch_G`）**`inliers = 125 / 130 (96.2%)`**，`det(J) = 0.99`，`HP-NCC = 0.846`，`OV-NCC = 0.879`；`W2P2_024`（`hflip, ch_R -> ch_R`）**`inliers = 108 / 113 (95.6%)`**，`det(J) = 1.00`，`HP-NCC = 0.859`，`OV-NCC = 0.903`。
  - 400% 放大内部双通道对照：Green `OC` 原向 `NCC = 0.0926` → 水平翻转后 **`NCC = 0.8701`（`HP-NCC = 0.7410`）**；Red `Sca-1` 原向 `NCC = 0.1122` → 水平翻转后 **`NCC = 0.8591`（`HP-NCC = 0.7646`）**。Pass 3 复核该文全部 9 张大图共 2,926 对原子子图，未见其他跨组复用。
- **高清取证图（212.4 KB）**：[L2_01_PMC11792037_Fig2E_VP_hflip_Merge_vs_SingleChannels.jpg](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt_w2/evidence/L2_01_PMC11792037_Fig2E_VP_hflip_Merge_vs_SingleChannels.jpg)

---

### 3.2 盲扫重现的出版商实证真值 L1 复制：`W2-L1-GT-01`（`PMC10558635` — 2025 年 5 月已勘误）

- **标题**：*Intra-Operative Definition of Glioma Infiltrative Margins by Visualizing Immunosuppressive Tumor-Associated Macrophages*
- **标识**：PMCID `PMC10558635` ｜ PMID `37544917` ｜ DOI `10.1002/advs.202304020`
- **期刊与年份**：*Advanced Science*（2023）
- **国家杰青项目号**：**`82025019`**
- **通讯作者（PI）**：**Xiao Zhu, Ying Mao, Xiao-Yong Zhang, Zuhai Lei, Cong Li**（复旦大学附属华山医院神经外科、附属中山医院、药学院）
- **实时状态核验（透明披露）**：该文未撤稿、无 PubPeer 记录，但经我们实时检索与 NCBI `efetch` 核查，Wiley *Advanced Science* 已于 **2025 年 5 月**发表正式勘误 **`10.1002/advs.202500244`（`PMC12097088`）**，其中逐字确认：*“In Figure 7C, the ‘pH 5.5–6.0’ image was mistakenly chosen from the group ‘pH 6.1–6.5’ during the layout.”*（因其原始文章记录不含 `"Published Erratum"[pt]` 标签而自然进入盲扫池，由此构成极具说服力的**盲扫真值召回率验证案例**；我们严格将其标注为 `L1_BLIND_REDISCOVERY_CORRECTED`，**绝不混充未发现 L1**）。
- **异常位置与量化取证**：
  - **Figure 7C H&E**：**`pH 5.5–6.0`（右下角）** 与 **`pH 6.1–6.5`（左上角）** 仅存在 **9.5% 画面面积的微弱边角重叠**（相对缩放 `1.078×`），通过 Pass 2 零截断尾部补扫（`W2TAIL_003`：`inliers = 27 / 28 [96.4%]`, `HP-NCC = 0.8835`, `OV-NCC = 0.9175`）成功捕获！
  - Pass 3 4× 高分精审验证：**`inliers = 66 / 88 (75.0%)`**，中位重投影误差 **`0.121 px`**，重叠区 **`RGB NCC = 0.9456`（`R = 0.9480`, `G = 0.9503`, `B = 0.8918`）**，**`HP-NCC = 0.8970`**，反色细胞核红青融合图呈 100% 纯白像素级吻合。
- **高清取证图（223.5 KB）**：[L1_GT_01_PMC10558635_Fig7C_HE_pH55_60_vs_pH61_65.jpg](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt_w2/evidence/L1_GT_01_PMC10558635_Fig7C_HE_pH55_60_vs_pH61_65.jpg)

---

## 四、自动门禁与高分近似误报剔除明细

### 4.1 自动化过滤统计

| 阶段 | 有效子图 | 配对总数 | 预过滤非实验图块 | 自动门禁剔除明细 |
|---|---:|---:|---:|---|
| **Pass 1**（219.81 s） | 2,873 | 163,001（篇内 46,615 / 跨篇 116,386） | 12,280（小图标 11,978 等） | 162,973 对（低内点 128,282、模态不匹配 34,568、低 HP-NCC 115、畸变 5、覆盖不足 3） |
| **Pass 2**（921.64 s + 尾部补扫 567 s） | 8,820 | 711,573（篇内 416,697 / 跨篇 294,876；另预跳过 1,389 对同排荧光） | 9,528（小切块 7,342、白底文字 1,570 等） | 711,111 对（低内点 588,280、模态不匹配 120,799、低 HP-NCC 1,533、覆盖不足 432、畸变 36、WB 表头 17、低内点率 9、自动分离缩放插图 5） |
| **Pass 3 精审** | 170 原子块 | 7,204（`PMC11792037`: 2,926；`PMC10558635`: 4,278） | — | 精确验证 2 项实证命中，排除其余全部良性配对 |

### 4.2 重点高分近似误报的严格目视否决案例（确保 0% FP）

1. **`PMC10758046` Fig. 2I vs Fig. 5D（`W2P2_065`，*Theranostics* 2024，杰青 `82325028`）**：跨大图 PET 扫描触发 `HP-NCC = 0.896, OV-NCC = 0.870`，经完整原图与双鼠像素核验确认 42 个内点全部落于套印在两套独立实验小鼠（C57BL/6 `MC38` vs BALB/c `4T1`）外的**同一白色矢量小鼠轮廓模板**，内部真实 PET 信号截然不同（`RGB NCC = 0.6489`），严格否决。
2. **`PMC8922107` Fig. 2 `Input IB:Flag` vs Fig. 6 `Input IB:HA`（`W2P2_282`，*Advanced Science* 2022，杰青 `32025013`）**：4 泳道均匀上样条带纯条带粗 `NCC = 0.9200`，经 500% 像素形态学复核确认二者条带几何形态迥异（上方为平顶矩形条带，下方为明显上翘 U 形笑脸弯曲条带），严格否决。
3. **`PMC10721848` Figs. 2 & 3 vs Fig. 6（`W2P2_030/032/045/049/060/061/066/096/143`，*STTT* 2023，杰青 `81725015`）**：经全文图注核验确认为同一批多阶段食管组织多色荧光（mIF）切片先展示两色（`EFNB1 + EPHB4`，Figs. 2h/3）后叠加第三色（`TP63`，Fig. 6g），属合规多色荧光展示，严格否决。
4. **`PMC9576623` Fig. 5C（`CAND_016 / CAND_019`，*Theranostics* 2022，杰青 `82025006`）**：两列均位于 Panel C 内，分别为同一类器官的分割轮廓标注图与原始红色 PI 荧光叠加图，严格否决。
5. **`PMC7681103` Fig. 2（`W2P2_002`，*Theranostics* 2021，`anti_transpose`, `inl = 264`）**：样本相关性对称热图关于反对角线天然对称，严格否决。
6. **WB CSTD 拼接检测（Top 15 / 193 原始触发）**：100% 目视确认为显式条带分界框线与划痕网格边框，真实拼接 = 0。其余全部同排荧光单通道/Merge（263 对）、FACS 象限框架、比例尺文字（`"100 μm"`）、WB 标头、UMAP 与机制卡通均已逐一排除。

---

## 五、Wave-2 交付物清单（R1 与本地双备份，本地总计 `< 0.6 MB`）

- [flagship_w2_summary.json](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt_w2/flagship_w2_summary.json)
- [verified_image_hits_w2.csv](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt_w2/verified_image_hits_w2.csv)
- [flagship_w2_report.html](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt_w2/flagship_w2_report.html)
- [L2_01_PMC11792037_Fig2E_VP_hflip_Merge_vs_SingleChannels.jpg](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt_w2/evidence/L2_01_PMC11792037_Fig2E_VP_hflip_Merge_vs_SingleChannels.jpg)（217,470 字节）
- [L1_GT_01_PMC10558635_Fig7C_HE_pH55_60_vs_pH61_65.jpg](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt_w2/evidence/L1_GT_01_PMC10558635_Fig7C_HE_pH55_60_vs_pH61_65.jpg)（228,846 字节）
