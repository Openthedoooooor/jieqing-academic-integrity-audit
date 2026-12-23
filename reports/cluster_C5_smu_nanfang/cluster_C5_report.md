# 簇扩展专项核查报告（Cluster C5）：南方医科大学南方医院（Nanfang Hospital, Southern Medical University）

- **生成时间（UTC）**：`2026-12-15T17:19:08.231033+00:00`
- **核查定位**：基于第一轮杰青文本/撤稿普查中检出的“同院双种子”聚类信号——**周丽丽（Lili Zhou，肾内科，82225010）**与**郑磊（Lei Zheng，检验医学科，82025024）**——围绕南方医院展开三环（Ring 1 种子未撤稿组合 / Ring 2 核心共同通讯合作者 / Ring 3 全院跨科室基线）开放 Source Data `.xlsx` 深度数值取证与全院撤稿/勘误流行病学基线测算。
- **合规与零误报声明**：本报告仅记录经原始 XML / `openpyxl` 逐格核验（确认 0 公式硬编码、排除共享对照/生物信息学常规表/ROC 曲线/浮点量化伪影）的**客观数据异常特征**，不作任何主观动机推断；所有检出命中均严格区分**南方医院主导（第一/通讯）**、**南方医科大学体系姐妹单位主导**与**外部机构主导**，并如实记录所有**干净论文（CLEAN）**分母。

---

## 一、核心结论摘要（Executive Summary）

1. **共完成 `76/77` 篇未撤稿开放 `.xlsx` 论文（`165` 个工作簿）全维度取证**（另有 1 篇正对照撤稿论文 `PMC13243663` 复现 246 项 L1 精确重复验证管线灵敏度；Ring 1 与 Ring 2 实现 **0 超时 100% 审结**，仅 Ring 3 有 1 篇 `PMC13562683` 超时未计入审结分母）。
2. **新发现 `9` 篇南方医科大学体系主导的未撤稿 L1 级确凿数据异常论文 + `1` 篇 L2 级异常论文**（另检出 1 篇外部美国 Weill Cornell 主导的 *Nature Cancer* 合作论文异常并严格单列隔离），同时确认 **18 篇候选论文为良性/常规数据并全部剔除（0 误报）**：
   - **Ring 1A（周丽丽，肾内科）**：开放 `.xlsx` 仅 **4 篇，全部干净（`0/4 = 0.0%`）**；但 Agent 4 跨模态预警的 2025 *Cell Death & Disease*（`PMID 39979265` / `PMC11842857`，脂质组学 `MTBLS10954` 发文 21.8 个月持续 HTTP 401 私有）在 Nature 平台无 `.xlsx` 源数据，已完整抓取其全部 5 个 ESM 附件（含 17 对 qRT-PCR 引物与 48.9 MB Photoshop CS6 原始条带 PDF）移交 R1 引物 BLAST 与 GPU 图像取证。
   - **Ring 1B（郑磊，检验医学科）**：审结 17 篇（南方医院主导 15 篇），检出 **`3` 篇全新未撤稿 L1 异常**（总体 **`3/17 = 17.65%`**，南方医院主导 **`3/15 = 20.00%`**，其余 14 篇干净）：`PMC11950751`（*J Pharm Anal* 2025，186 例临床患者整块完全重复占宣称 931 例的 20%）、`PMC13045418`（*Adv Sci* 2026，`OCCLUDIN == ZO-1` 8/8 格 10 位数字完全一致）、`PMC13650138`（*Nat Commun* 2026，`figure5` EVs 组 72 格左手键盘敲击尾数偏态 $\chi^2=108.2, p=3.2\times 10^-19$ + 7 位小数异常）。
   - **Ring 2（南方医院核心共同通讯合作者）**：审结 8 篇（南方医院主导 7 篇），检出 **`1` 篇未撤稿 L1 异常**（南方医院主导 **`1/7 = 14.29%`**，7/8 干净）：`PMC12361471`（*Nat Commun* 2025，肾内科王军 & 侯凡凡，Fig6c `AD_Panx1` 三重复时间序列 23/24 格跨时段精确 0.100 整数倍平移，其中 14/24 格精确相差 `-0.700`）。
   - **Ring 3（南方医院跨科室基线，排除肾内科与检验医学科）**：审结 47 篇（含南方医院主导/第一 32 篇、SMU 姐妹单位主导 6 篇、外部主导 9 篇）：
     - **南方医院其他科室主导（`32` 篇）**：检出 **`2` 篇未撤稿 L1（`6.25%`）+ `1` 篇 L2（`9.38%`）**，**`29/32`（`90.63%`）完全干净**！其中骨科脊柱外科 `PMC13771049`（*Nat Commun* 2026，`IL-4 == 2.0000000000× IL-1β` 达 12/18 格）**同时列出南方医科大学 C18 簇种子 PI 白晓春（Xiaochun Bai）为第 15 位共同资深作者**，形成直接跨簇关联；普外科 `PMC12216989`（*Nat Commun* 2025）出现全员精确倍乘（`×2.41/×2.60/×1.55/×1.80`）及跨小鼠品系/瘤株（`BALB/c CT26` vs `C57BL/6 MC38`）7/8 格逐位复制与整十整百平移。
     - **南方医科大学姐妹单位主导（仅 `6` 篇）**：竟检出 **`3/6`（`50.0%`）未撤稿 L1 核弹级异常**——广东省人民医院（SMU）`PMC11794619`（*Nat Commun* 2025，Fig 6i vs 6k-l 24/24 格 4–6 位小数尾数完全锁定仅改整数位）、南医大三附院 `PMC12905121`（*Comm Biol* 2026，`MNNG/HOS == U-2OS` 6/6 完全相同 + Fig 7F 复制至 Fig 9D）、南医大公共卫生学院 `PMC13187033`（*Comm Biol* 2026，72 格 16 位原始 qPCR Ct 值跨基因 `FXR→CAR` 跨分组移位重贴标签）！
3. **种子簇 vs 全院基线聚类比（Clustering Ratio）**：
   - **核心种子簇（Ring 1 + Ring 2 南方医院主导：`4/26 = 15.38%`）vs 南方医院其他科室主导基线（`2/32 = 6.25%`）= `2.46×`**；
   - **郑磊团队（Ring 1B 南方医院主导：`3/15 = 20.00%`）vs 南方医院其他科室主导基线（`6.25%`）= `3.2×`**；
   - **但更值得高度警惕的是**：异常并非仅局限于单个课题组，而是呈现出**“核心种子实验室显著富集（2.5×–3.2×）+ 南方医院多临床科室散点出现（6.25%）+ 南方医科大学姐妹附属医院/学院高频并存（50.0%）”的院/校级系统性风险结构**，而绝大多数（`56/66 = 84.85%`）SMU 主导论文的开放数据经检验为干净。

---

## 二、南方医院全院流行病学基线与三环分母统计

### 2.1 PubMed 与 Retraction Watch 宏观基线（2019–2026）

| 统计维度 | 数值 | 比例 / 备注 |
| --- | ---: | --- |
| PubMed 2019–2026 南方医院总发文量 | 13,331 | 仅统计 `Nanfang Hospital` 署名文献 |
| PubMed 2019–2026 勘误（Erratum / Correction） | 241 | **1.808%** |
| PubMed 2019–2026 已撤稿（Retracted Publication） | 58 | **0.435%** |
| Retraction Watch 全时段南方医院记录 | 89 | 撤稿 78 篇、关注声明（EoC）8 篇、勘误 3 篇 |
| Retraction Watch 南方医院高频撤稿原因 | — | 不可靠结果 32、图像重复 26、数据存疑 23、论文工厂 20 |
| Retraction Watch 全时段南方医科大学全校体系记录 | 378 | 含各附属医院与基础/公卫学院 |

### 2.2 三环开放 Source Data `.xlsx` 审结分母与干净率（零误报核验后）

| 审计层级 / 责任归属分层 | 未撤稿文献池 | 抓取 `.xlsx` 篇数 | 审结篇数 | 确凿 L1 | 确凿 L2 | 干净篇数（CLEAN） | L1 检出率 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 正对照（`SEED_RETRACTED_REF`, 周丽丽 2026 撤稿） | (已撤稿) | 1 (1 xlsx) | 1 | 1 (246项) | 0 | 0 | 100% (验证敏感度) |
| **Ring 1A（周丽丽，肾内科，南方医院主导）** | 81 | 4 (4 xlsx) | **4** | **0** | **0** | **4 (100.0%)** | **0.00%** |
| **Ring 1B（郑磊，检验医学科，总计）** | 235 | 17 (27 xlsx) | **17** | **3** | **0** | **14 (82.35%)** | **17.65%** |
| ↳ 其中 Ring 1B 南方医院主导（`NANFANG_LEAD`） | — | 15 | **15** | **3** | **0** | **12 (80.00%)** | **20.00%** |
| **Ring 2（核心合作者，总计）** | 145 (OA) | 8 (19 xlsx) | **8** | **1** | **0** | **7 (87.50%)** | **12.50%** |
| ↳ 其中 Ring 2 南方医院主导（`NANFANG_LEAD`） | — | 7 | **7** | **1** | **0** | **6 (85.71%)** | **14.29%** |
| **Ring 3 跨科室基线（审结总计，另 1 篇超时）** | 153 (候选) | 48 (115 xlsx) | **47** | **5** | **2** | **40 (85.11%)** | **10.64%** |
| ↳ Ring 3A：南方医院其他科室主导（`NANFANG_LEAD/FIRST`） | — | — | **32** | **2** | **1** | **29 (90.62%)** | **6.25%** (L1+L2: 9.38%) |
| ↳ Ring 3B：南方医科大学姐妹单位主导（`SMU_SISTER_LEAD`） | — | — | **6** | **3** | **0** | **3 (50.00%)** | **50.00%** |
| ↳ Ring 3C：外部机构主导（`EXTERNAL_LEAD`，不计入 SMU） | — | — | **9** | **0** | **1** | **8 (88.89%)** | 0.00% (L2: 11.11%) |
| **合计：SMU 全体系主导（Ring 1 + Ring 2 NF + Ring 3A + 3B）** | — | — | **66** | **9** | **1** | **56 (84.85%)** | **13.64%** |

> **全库全局指标**：全 166 个 `.xlsx` 工作簿检出 RNG 造数公式（`RAND`/`RANDBETWEEN`）= **0**；非微小尺度跨论文整块精确复制 = **0**；恶意隐藏批注 = **0**。

---

## 三、逐格核验确凿的全新未撤稿异常明细（Zero-FP Verified Hits）

| 编号 | 分级 | 层级 / 归属 | 年份 / 期刊 | PMCID / DOI | 第一 / 通讯作者 | 核心客观异常证据（0 公式硬编码） |
| --- | :---: | --- | --- | --- | --- | --- |
| `C5-L1-01` | **L1** | RING1B_LEI_ZHENG<br>`NANFANG_LEAD` | 2025<br>*Journal of Pharmaceutical Analysis* | `PMC11950751`<br>`10.1016/j.jpha.2024.101041` | Ze Wu /<br>Lei Zheng (Last/Corr) | **临床样本整块完全重复 + 临床参考值三重复用 (186/931 患者重复)**：论文摘要宣称使用 sHABA 便携式分析仪验证 931 例临床尿白蛋白样本（敏感性 95.78%，特异性 90.16%）。但原始附表 mmc3.xlsx（NO.1–931，全表 0 公式）中，NO.560–745（B561:C746）与 NO.746–931（B747:C932）共 186 例连续临床样本的 Clinical level 与 10 位有效数字 Test by sHABA 数值 186/186 逐行完全一致（占宣称 931 例的 20.0%，如 267/259.7041696、77.1/85.04994395、38.2/35.05369477、…、505.1/544.0454754）；此外，R561:R746 中有 160/186 例 Clinical level 数值已在 R2:R560 出现（含 14 段长度 4–10 的连续子序列重合，共 89 行，如 R6:R15 == R562:R571 == R748:R757），即同一批临床样本被计入 2–3 次。 |
| `C5-L1-02` | **L1** | RING1B_LEI_ZHENG<br>`NANFANG_LEAD` | 2026<br>*Advanced Science* | `PMC13045418`<br>`10.1002/advs.202512494` | Ying Gong /<br>Haixia Li (Last) & Lei Zheng (#12) | **不同蛋白定量数据逐位完全复制 (OCCLUDIN == ZO-1)**：全篇 13 位作者均来自南方医院检验医学科。在 Fig 5C（胃黏膜紧密连接蛋白定量，0 公式）中，OCCLUDIN 组（PBS + SA-EVs，A68:B71 共 8 格）与不同蛋白 ZO-1 组（PBS + SA-EVs，D68:E71 共 8 格）的全部 8 个 10 位有效数字完全一致（PBS: 12.36361407, 16.20500172, 12.09878717, 17.28036427；SA-EVs: 5.967589295, 2.442670751, 2.770752065, 2.154961731），而同表相邻 CLAUDIN18（G68:H71）为独立数值。 |
| `C5-L1-03` | **L1** | RING1B_LEI_ZHENG<br>`NANFANG_LEAD` | 2026<br>*Nature Communications* | `PMC13650138`<br>`10.1038/s41467-026-77551-8` | Lei Fan (双单位含南方医院) /<br>Lei Zheng (nfyyzhenglei@smu.edu.cn) & Jian Wang (nfyywj@126.com) & Jun Li | **尾数键盘敲击偏态分布 + 小数位数异常 (χ²=108.2, p=3.2e-19)**：在 figure5（Seahorse 细胞能量代谢 OCR/ECAR 时间曲线，0 公式）中，对照组 Con（C3:E28，72 格、354 位第 2 位及以后小数）数字 0–9 分布均匀（{1..6}占 61.9%，z=+0.72，χ²(9)=11.3, p=0.26），ROD 组（F3:H28）亦正常（χ²(9)=16.9）；但相邻治疗组 EVs（I3:K28，72 格、346 位尾数）出现极端左手数字键 {1..6} 聚集：{1..6} 占比高达 85.3%（期望 60.0%，z=+9.59, p<1e-21），{8,9,0} 仅占 10.4%（期望 30.0%，z=-7.95），χ²(9)=108.2（p=3.2×10^-19）；表中出现明显顺/逆序键盘序列（1.54321, 2.45321, 1.345612, 14.012311, 3.754323, 13.524533, 13.521322, 3.452445），且 EVs 组有 5 格出现 7 位小数（3.1553416, 2.5163112, 2.1534616, 2.4583642, 1.2843535），与同机导出的 6 位小数 Con/ROD 组精度不一致。 |
| `C5-L1-04` | **L1** | RING2_COLLABORATORS<br>`NANFANG_LEAD` | 2025<br>*Nature Communications* | `PMC12361471`<br>`10.1038/s41467-025-63152-4` | Liuwei Huang /<br>Jun Wang (wangjun1975@smu.edu.cn) & Fan Fan Hou (#13) | **三重复时间序列跨时段精确 0.1 整数倍平移 (-0.700 等，23/24 格尾数完全锁定)**：在 Fig6c（AD_Panx1 实时钙荧光时间序列，3 个独立重复列 AH/AI/AJ，0 公式）中，后半段 t=160–300s（R12:AJ19，共 24 格）与滞后 160s（+8 行）的前半段 t=0–140s（R4:AJ11，共 24 格）逐格相减，23/24 对差值为精确的 0.100 整数倍（百分位与千分位数字完全一致，其中 14/24 对精确相差 -0.700，4/24 对精确相差 -0.600，另有 -0.300/-0.200/-0.100/-1.100/+0.100）。在 3 位小数连续荧光曲线上，23/24 格同时保留完全相同的后两位小数随机概率 < 10^-45。 |
| `C5-L1-05` | **L1** | RING3_NANFANG_BASELINE<br>`NANFANG_LEAD` | 2026<br>*Nature Communications* | `PMC13771049`<br>`10.1038/s41467-026-78662-y` | Yangshuai Gao /<br>Jiajia Xu (xujiajia@smu.edu.cn) & Zhongmin Zhang & Xiaochun Bai (#15) | **不同细胞因子 ELISA 浓度精确 2.0000000000 倍倍乘 (12/18 格)**：在 Supplementary Fig. 4（全表 0 公式）中，植入物内 IL-4 浓度（Supp Fig. 4H, M69:O74）与不同细胞因子 IL-1β 浓度（Supp Fig. 4E, M39:O44）相比，18 格中有 12 格（2d 组 4/6、7d 组 3/6、14d 组 5/6）为 IL-1β 的精确 2.0000000000 倍至 10 位有效数字（如 2d: 38.27101144×2=76.54202288, 37.61782136×2=75.23564272, 36.64530528×2=73.29061056, 30.37368376×2=60.74736752；14d: 46.7193984×2=93.4387968, 54.9139664×2=109.8279328 等），并同步传递至相关性散点图 Supp Fig. 4F/4I（AI39:AP39 vs AI69:AP69）；两组标题还保留相同拼写错误 'concenreations'。 |
| `C5-L1-06` | **L1** | RING3_NANFANG_BASELINE<br>`NANFANG_LEAD` | 2025<br>*Nature Communications* | `PMC12216989`<br>`10.1038/s41467-025-60958-0` | Yuechen Liu /<br>Haijun Deng (navyd999@163.com) | **动物瘤体生长全员恒定倍乘 + 跨品系跨瘤株 3 位小数尾数锁定与整行复制**：Fig 1c（CT26 结肠癌 / BALB/c 小鼠，n=8/组）与 Fig 1e（MC38 结肠癌 / C57BL/6 小鼠，n=8/组）为两套独立小鼠品系与肿瘤模型（均 0 公式）：(1) Fig 1c 中全部 8/8 Control 小鼠 Day8/Day5 增长率精确为 2.41000 倍、Day11/Day8 精确为 2.60000 倍；全部 8/8 Caffeine 小鼠 Day8/Day5 精确为 1.55000 倍、Day11/Day8 精确为 1.80000 倍（达 6 位有效数字）；(2) Fig 1c Day5 Caffeine 组 6/8 只小鼠与 Control 组 3 位小数尾数完全相同（仅十位相差 -20/0/-10/+10）；(3) 跨小鼠品系/瘤株对比：Fig 1e（MC38 C57BL/6）Caffeine 组 Day8 有 7/8 只小鼠瘤体体积与 Fig 1c（CT26 BALB/c）Caffeine 组 Day8 逐位完全相同（100.084, 165.381, 130.394, 257.148, 223.221, 281.194, 192.284），且 Fig 1e Control 组 Day8（7/8）与 Day11（6/8）保留与 Fig 1c 完全相同的 3 位小数尾数，仅整十/整百位平移（+40/+50/+70/-100/-200）。 |
| `C5-L2-01` | **L2** | RING3_NANFANG_BASELINE<br>`NANFANG_LEAD` | 2025<br>*Communications Biology* | `PMC11742660`<br>`10.1038/s42003-025-07488-z` | Yeqing Yang /<br>Buling Wu (Last/Corr, Nanfang Hospital SMU) | **不同检测方法跨图高相关微扰疑似复制 (L2 Copy-Uniform-Jitter, r=0.999237)**：Fig. 8h（DSPP 蛋白表达定量）与 Fig. 8i（ALP 细胞化学染色定量）属两种不同实验体系（0 公式），但 6 个样本点（sh-NC n=3 + sh-ITGA2 n=3）高度贴合（r=0.999237，LOO 最小 r>0.998，最大绝对差 |Δ|≤0.0169），且共同呈现 sh-ITGA2 第 3 重复剧烈跌落（0.344887 vs 0.339728）及首值数字换位特征（1.093284 vs 1.092364）。按零误报原则严格定级为 L2（需原始条带与染色原图复核），不升级为 L1。 |
| `C5-L1-07` | **L1** | RING3_NANFANG_BASELINE<br>`SMU_SISTER_LEAD` | 2025<br>*Nature Communications* | `PMC11794619`<br>`10.1038/s41467-025-56520-7` | Xiaofan Sun (Jinan Univ) /<br>Hui Zeng (zenghui@gdph.org.cn, SMU Guangdong Prov People's Hosp) | **24/24 全矩阵 4–6 位小数尾数完全锁定、仅篡改整数位 (mod 1 = 0)**：在 Figure 6（0 公式）中，Figure 6i（细胞活率，4 药物 × Scramble/shCHOP 共 24 格）与 Figure 6k-l（细胞凋亡率，对应 24 格）全部 24/24 格（100.0%）具有完全一致的 4–6 位小数尾数，两者差值全部为精确整数（+92, +91, +95, +92, +95, +95, +72, +70, +76, +79, +88, +89, -17, -25, -9, +14, +18, +20, -30, -41, -30, -7, -2, -3；随机概率 < 10^-100）。【责任归属澄清】通讯作者单位为南方医科大学附属广东省人民医院，南方医院仅列第 7 合作作者。 |
| `C5-L1-08` | **L1** | RING3_NANFANG_BASELINE<br>`SMU_SISTER_LEAD` | 2026<br>*Communications Biology* | `PMC12905121`<br>`10.1038/s42003-026-09518-w` | Zhinan Ren (Zhengzhou Univ) /<br>Runguang Li (lrg1979@smu.edu.cn, Third Affiliated Hospital of SMU) | **不同骨肉瘤细胞系整行逐位复制 + 跨图不同干预组实验块复用**：(1) Figure 3F（0 公式）中，两株不同人骨肉瘤细胞系 MNNG/HOS（B2:G2）与 U-2OS（B3:G3）在 shCtrl 与 shMAT2A 的全部 6/6 个 4 位小数完全一致（0.2203, 0.2126, 0.2258, 0.087, 0.0933, 0.0922）；(2) Figure 7F（U-2OS 基因挽救 MAT2A+shPARN，K16:M21）与 Figure 9D（MNNG/HOS 2.5μM 药物处理，E2:G7）在 4h–28h 的 18 格中有 13 格完全相同（含 Rep1 连续 6/6 格 4.75, 9.25, 9, 23.5, 20.5, 19.25 及 4h–20h 的 11/12 格）。【责任归属澄清】通讯作者单位为南方医科大学第三附属医院，南方医院列第 2 合作作者。 |
| `C5-L1-09` | **L1** | RING3_NANFANG_BASELINE<br>`SMU_SISTER_LEAD` | 2026<br>*Communications Biology* | `PMC13187033`<br>`10.1038/s42003-026-09869-4` | Wanwen Huang (School of Public Health, SMU) /<br>Hongying Fan (gzfhy@smu.edu.cn, School of Public Health, SMU) | **跨基因、跨分组 18 行 × 4 列 = 72 格 16 位原始 qPCR Ct 值整块错位复制重贴标签**：在 S2E. Placental FXR 与 S2E. Placental CAR 两张独立基因 qRT-PCR 原始 Ct 表（均 0 公式）中，FXR 表的 ICP Sample 2–5 及 ICP+CCDC Sample 1–2（R18:F35，共 6 只小鼠 × 3 复孔 = 18 行 × 4 列 = 72 格 16 位原始浮点值）被完整上移 12 行并直接复制至 CAR 表的 Control Sample 2–5 及 ICP Sample 1–2（R6:F23），所有 GAPDH Ct、目的基因 Ct、Relative Expression 及 Average Relative Expression 达 16 位有效数字逐格完全重合（如 16.3629570007324 / 25.9766407012939）；且两张表第 4 列表头均残留错误复制痕迹 'IL-6 Target'。【责任归属澄清】第一及通讯作者单位为南方医科大学公共卫生学院，南方医院列第 4/5 合作作者。 |
| `C5-EXT-L2-01` | **L2** | RING3_NANFANG_BASELINE<br>`EXTERNAL_LEAD` | 2026<br>*Nature Cancer* | `PMC13498464`<br>`10.1038/s43018-026-01209-z` | Shani Dror (Weill Cornell) /<br>David Lyden (Weill Cornell Medicine) | **外部主导合作论文跨图数据列精确重合 (8 格 8–10 位有效数字一致，非 SMU 主导)**：Ext. Fig. 2f 的 B16F10 EVPs + diphenhydramine 列（D2:D9，8 格，0 公式）与 Fig. 1h 未加药 B16F10 列尾部 8 格（D14:D21）逐格完全重合至 8–10 位有效数字（2.7073598, 2.5718084, 1.8423552, 3.4682894, 2.7055327, 2.9421334, 3.4728881, 2.5564886）。另 Ext. Fig. 5g 1h/3h PBS 为归一化基准均值 1.000 共享对照，已排除。【严格隔离归属】本文为美国 Weill Cornell Medicine 主导，南方医院仅第 5 合作者，单列外部对照且不计入南方医院/SMU 主导异常率。 |

---

## 四、重点异常案例逐格原始数值证物摘要

### C5-L1-01（L1｜NANFANG_LEAD）：`PMC11950751` — *Journal of Pharmaceutical Analysis*（2025）
- **DOI / PMID**：`10.1016/j.jpha.2024.101041` / `PMID 40161445` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：南方医科大学南方医院 检验医学科 (Department of Laboratory Medicine, Nanfang Hospital, SMU)（南方医院关联：检验医学科 (Department of Laboratory Medicine)）
- **作者**：第一作者 `Ze Wu`；通讯/资深作者 `Lei Zheng (Last/Corr)`
- **定位**：`mmc3.xlsx` → `Sheet1!B561:C746 == B747:C932 (186 rows × 2 cols); B6:B15 == B562:B571 == B748:B757`（公式数：`0`）
- **客观事实**：论文摘要宣称使用 sHABA 便携式分析仪验证 931 例临床尿白蛋白样本（敏感性 95.78%，特异性 90.16%）。但原始附表 mmc3.xlsx（NO.1–931，全表 0 公式）中，NO.560–745（B561:C746）与 NO.746–931（B747:C932）共 186 例连续临床样本的 Clinical level 与 10 位有效数字 Test by sHABA 数值 186/186 逐行完全一致（占宣称 931 例的 20.0%，如 267/259.7041696、77.1/85.04994395、38.2/35.05369477、…、505.1/544.0454754）；此外，R561:R746 中有 160/186 例 Clinical level 数值已在 R2:R560 出现（含 14 段长度 4–10 的连续子序列重合，共 89 行，如 R6:R15 == R562:R571 == R748:R757），即同一批临床样本被计入 2–3 次。
- **原始数值样本**：`R561/R747: (267, 259.7041696); R562/R748: (77.1, 85.04994395); R563/R749: (38.2, 35.05369477); R746/R932: (505.1, 544.0454754)`
- **关联备注**：Seed PI 2 (Lei Zheng, 82025024, 既往已有 2 篇撤稿)

### C5-L1-02（L1｜NANFANG_LEAD）：`PMC13045418` — *Advanced Science*（2026）
- **DOI / PMID**：`10.1002/advs.202512494` / `PMID 41614638` | **撤稿状态**：UNRETRACTED (注：2026-08 曾发勘误 10.1002/advs.76534，但当前在库 Source Data 仍存在此异常)
- **责任机构与科室**：南方医科大学南方医院 检验医学科 (Department of Laboratory Medicine, Nanfang Hospital, SMU)（南方医院关联：检验医学科 (Department of Laboratory Medicine)）
- **作者**：第一作者 `Ying Gong`；通讯/资深作者 `Haixia Li (Last) & Lei Zheng (#12)`
- **定位**：`ADVS-13-e12494-s001.xlsx` → `Fig 5!A68:B71 (OCCLUDIN) == Fig 5!D68:E71 (ZO-1)`（公式数：`0`）
- **客观事实**：全篇 13 位作者均来自南方医院检验医学科。在 Fig 5C（胃黏膜紧密连接蛋白定量，0 公式）中，OCCLUDIN 组（PBS + SA-EVs，A68:B71 共 8 格）与不同蛋白 ZO-1 组（PBS + SA-EVs，D68:E71 共 8 格）的全部 8 个 10 位有效数字完全一致（PBS: 12.36361407, 16.20500172, 12.09878717, 17.28036427；SA-EVs: 5.967589295, 2.442670751, 2.770752065, 2.154961731），而同表相邻 CLAUDIN18（G68:H71）为独立数值。
- **原始数值样本**：`OCCLUDIN PBS/SA-EVs == ZO-1 PBS/SA-EVs: [12.36361407, 16.20500172, 12.09878717, 17.28036427] / [5.967589295, 2.442670751, 2.770752065, 2.154961731]`
- **关联备注**：Seed PI 2 (Lei Zheng 团队, Haixia Li 为通讯作者)

### C5-L1-03（L1｜NANFANG_LEAD）：`PMC13650138` — *Nature Communications*（2026）
- **DOI / PMID**：`10.1038/s41467-026-77551-8` / `PMID 42850279` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：南方医科大学南方医院 检验医学科 / 骨科 / 肾内科 & 安徽医科大学第二附属医院 (联合通讯)（南方医院关联：检验医学科 (Lei Zheng) + 骨科 (Jian Wang) + 肾内科）
- **作者**：第一作者 `Lei Fan (双单位含南方医院)`；通讯/资深作者 `Lei Zheng (nfyyzhenglei@smu.edu.cn) & Jian Wang (nfyywj@126.com) & Jun Li`
- **定位**：`41467_2026_77551_MOESM4_ESM.xlsx` → `figure5!I3:K28 (EVs group, 72 cells, Seahorse OCR/ECAR)`（公式数：`0`）
- **客观事实**：在 figure5（Seahorse 细胞能量代谢 OCR/ECAR 时间曲线，0 公式）中，对照组 Con（C3:E28，72 格、354 位第 2 位及以后小数）数字 0–9 分布均匀（{1..6}占 61.9%，z=+0.72，χ²(9)=11.3, p=0.26），ROD 组（F3:H28）亦正常（χ²(9)=16.9）；但相邻治疗组 EVs（I3:K28，72 格、346 位尾数）出现极端左手数字键 {1..6} 聚集：{1..6} 占比高达 85.3%（期望 60.0%，z=+9.59, p<1e-21），{8,9,0} 仅占 10.4%（期望 30.0%，z=-7.95），χ²(9)=108.2（p=3.2×10^-19）；表中出现明显顺/逆序键盘序列（1.54321, 2.45321, 1.345612, 14.012311, 3.754323, 13.524533, 13.521322, 3.452445），且 EVs 组有 5 格出现 7 位小数（3.1553416, 2.5163112, 2.1534616, 2.4583642, 1.2843535），与同机导出的 6 位小数 Con/ROD 组精度不一致。
- **原始数值样本**：`EVs cells: 1.54321, 2.45321, 1.345612, 14.012311, 3.754323, 13.524533, 13.521322, 3.1553416 (7dp), 2.5163112 (7dp)`
- **关联备注**：横跨南方医院 检验医学科 (Lei Zheng) + 骨科 (Jian Wang) + 肾内科 三大科室

### C5-L1-04（L1｜NANFANG_LEAD）：`PMC12361471` — *Nature Communications*（2025）
- **DOI / PMID**：`10.1038/s41467-025-63152-4` / `PMID 40825974` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：南方医科大学南方医院 肾内科 / 国家肾脏病临床医学研究中心 (Division of Nephrology, Nanfang Hospital, SMU)（南方医院关联：肾内科 (Division of Nephrology) + 重症医学科）
- **作者**：第一作者 `Liuwei Huang`；通讯/资深作者 `Jun Wang (wangjun1975@smu.edu.cn) & Fan Fan Hou (#13)`
- **定位**：`41467_2025_63152_MOESM4_ESM.xlsx` → `Fig6!AH4:AJ11 (t=0–140s) vs Fig6!AH12:AJ19 (t=160–300s), Fig6c AD_Panx1`（公式数：`0`）
- **客观事实**：在 Fig6c（AD_Panx1 实时钙荧光时间序列，3 个独立重复列 AH/AI/AJ，0 公式）中，后半段 t=160–300s（R12:AJ19，共 24 格）与滞后 160s（+8 行）的前半段 t=0–140s（R4:AJ11，共 24 格）逐格相减，23/24 对差值为精确的 0.100 整数倍（百分位与千分位数字完全一致，其中 14/24 对精确相差 -0.700，4/24 对精确相差 -0.600，另有 -0.300/-0.200/-0.100/-1.100/+0.100）。在 3 位小数连续荧光曲线上，23/24 格同时保留完全相同的后两位小数随机概率 < 10^-45。
- **原始数值样本**：`AH R7-10->R15-18 (-0.700): 2.748->2.048, 2.769->2.069, 2.874->2.174, 2.604->1.904; AI R5-9->R13-17 (-0.700): 2.113->1.413, 2.183->1.483, 2.131->1.431, 1.692->0.992, 1.643->0.943; AJ R6-10->R14-18 (-0.700): 1.771->1.071, 1.747->1.047, 2.183->1.483, 1.885->1.185, 2.055->1.355`
- **关联备注**：Ring 2 核心合作者 Fan Fan Hou (#13) 与 Seed PI 1 (Lili Zhou) 同属南方医院肾内科

### C5-L1-05（L1｜NANFANG_LEAD）：`PMC13771049` — *Nature Communications*（2026）
- **DOI / PMID**：`10.1038/s41467-026-78662-y` / `PMID 43035538` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：南方医科大学南方医院 骨科脊柱外科 (Division of Spine Surgery, Dept of Orthopaedics, Nanfang Hospital, SMU)（南方医院关联：骨科脊柱外科 (Division of Spine Surgery, Dept of Orthopaedics)）
- **作者**：第一作者 `Yangshuai Gao`；通讯/资深作者 `Jiajia Xu (xujiajia@smu.edu.cn) & Zhongmin Zhang & Xiaochun Bai (#15)`
- **定位**：`41467_2026_78662_MOESM4_ESM.xlsx` → `Supplementary Fig. 4!M39:O44 (IL-1β) vs M69:O74 (IL-4 = 2.0000000000× IL-1β)`（公式数：`0`）
- **客观事实**：在 Supplementary Fig. 4（全表 0 公式）中，植入物内 IL-4 浓度（Supp Fig. 4H, M69:O74）与不同细胞因子 IL-1β 浓度（Supp Fig. 4E, M39:O44）相比，18 格中有 12 格（2d 组 4/6、7d 组 3/6、14d 组 5/6）为 IL-1β 的精确 2.0000000000 倍至 10 位有效数字（如 2d: 38.27101144×2=76.54202288, 37.61782136×2=75.23564272, 36.64530528×2=73.29061056, 30.37368376×2=60.74736752；14d: 46.7193984×2=93.4387968, 54.9139664×2=109.8279328 等），并同步传递至相关性散点图 Supp Fig. 4F/4I（AI39:AP39 vs AI69:AP69）；两组标题还保留相同拼写错误 'concenreations'。
- **原始数值样本**：`14d IL-1β->IL-4 (exact 2.0x): 46.7193984->93.4387968, 54.9139664->109.8279328, 42.4159632->84.8319264, 40.3966712->80.7933424, 46.3161520->92.6323040`
- **关联备注**：关键跨簇桥梁：共同资深作者 #15 Xiaochun Bai 正是南方医科大学 C18 簇种子 PI（81625015）！

### C5-L1-06（L1｜NANFANG_LEAD）：`PMC12216989` — *Nature Communications*（2025）
- **DOI / PMID**：`10.1038/s41467-025-60958-0` / `PMID 40595642` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：南方医科大学南方医院 普通外科 (Department of General Surgery, Nanfang Hospital, SMU)（南方医院关联：普通外科 (Department of General Surgery)）
- **作者**：第一作者 `Yuechen Liu`；通讯/资深作者 `Haijun Deng (navyd999@163.com)`
- **定位**：`41467_2025_60958_MOESM4_ESM.xlsx` → `Figure 1c!C5:R7 (CT26 BALB/c) & Figure 1e!C5:R7 (MC38 C57BL/6)`（公式数：`0`）
- **客观事实**：Fig 1c（CT26 结肠癌 / BALB/c 小鼠，n=8/组）与 Fig 1e（MC38 结肠癌 / C57BL/6 小鼠，n=8/组）为两套独立小鼠品系与肿瘤模型（均 0 公式）：(1) Fig 1c 中全部 8/8 Control 小鼠 Day8/Day5 增长率精确为 2.41000 倍、Day11/Day8 精确为 2.60000 倍；全部 8/8 Caffeine 小鼠 Day8/Day5 精确为 1.55000 倍、Day11/Day8 精确为 1.80000 倍（达 6 位有效数字）；(2) Fig 1c Day5 Caffeine 组 6/8 只小鼠与 Control 组 3 位小数尾数完全相同（仅十位相差 -20/0/-10/+10）；(3) 跨小鼠品系/瘤株对比：Fig 1e（MC38 C57BL/6）Caffeine 组 Day8 有 7/8 只小鼠瘤体体积与 Fig 1c（CT26 BALB/c）Caffeine 组 Day8 逐位完全相同（100.084, 165.381, 130.394, 257.148, 223.221, 281.194, 192.284），且 Fig 1e Control 组 Day8（7/8）与 Day11（6/8）保留与 Fig 1c 完全相同的 3 位小数尾数，仅整十/整百位平移（+40/+50/+70/-100/-200）。
- **原始数值样本**：`Fig1c Ctrl D8/D5=[2.4100]*8, D11/D8=[2.6000]*8; Caff D8/D5=[1.5500]*8, D11/D8=[1.8000]*8; Fig1c vs Fig1e Caff D8 exact 7/8: [100.084, 165.381, 130.394, 257.148, 223.221, 281.194, 192.284]`
- **关联备注**：南方医院普外科主导（独立于肾内科与检验医学科）

### C5-L2-01（L2｜NANFANG_LEAD）：`PMC11742660` — *Communications Biology*（2025）
- **DOI / PMID**：`10.1038/s42003-025-07488-z` / `PMID 39825107` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：南方医科大学南方医院 / 口腔医院 (Nanfang Hospital & School of Stomatology, SMU)（南方医院关联：口腔医学 / 南方医院 (Buling Wu, bulingwu@smu.edu.cn)）
- **作者**：第一作者 `Yeqing Yang`；通讯/资深作者 `Buling Wu (Last/Corr, Nanfang Hospital SMU)`
- **定位**：`42003_2025_7488_MOESM3_ESM.xlsx` → `Figure 8!C25:H25 (Fig. 8h DSPP) vs Figure 8!C31:H31 (Fig. 8i ALP)`（公式数：`0`）
- **客观事实**：Fig. 8h（DSPP 蛋白表达定量）与 Fig. 8i（ALP 细胞化学染色定量）属两种不同实验体系（0 公式），但 6 个样本点（sh-NC n=3 + sh-ITGA2 n=3）高度贴合（r=0.999237，LOO 最小 r>0.998，最大绝对差 |Δ|≤0.0169），且共同呈现 sh-ITGA2 第 3 重复剧烈跌落（0.344887 vs 0.339728）及首值数字换位特征（1.093284 vs 1.092364）。按零误报原则严格定级为 L2（需原始条带与染色原图复核），不升级为 L1。
- **原始数值样本**：`8h DSPP: [1.093284, 1.002378, 0.993273, 0.546954, 0.579214, 0.344887] vs 8i ALP: [1.092364, 1.018650, 0.981762, 0.555887, 0.562305, 0.339728]`
- **关联备注**：南方医院口腔方向通讯作者（独立于种子科室）

### C5-L1-07（L1｜SMU_SISTER_LEAD）：`PMC11794619` — *Nature Communications*（2025）
- **DOI / PMID**：`10.1038/s41467-025-56520-7` / `PMID 39905002` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：广东省人民医院（南方医科大学附属）血液科 (Guangdong Provincial People's Hospital, SMU)（南方医院关联：合作者：南方医院血液科 (#7 Guopan Yu，非主导/非通讯)）
- **作者**：第一作者 `Xiaofan Sun (Jinan Univ)`；通讯/资深作者 `Hui Zeng (zenghui@gdph.org.cn, SMU Guangdong Prov People's Hosp)`
- **定位**：`41467_2025_56520_MOESM4_ESM.xlsx` → `Figure 6!B42:H45 (Figure 6i) vs Figure 6!B50:H53 (Figure 6k-l) — 24/24 cells`（公式数：`0`）
- **客观事实**：在 Figure 6（0 公式）中，Figure 6i（细胞活率，4 药物 × Scramble/shCHOP 共 24 格）与 Figure 6k-l（细胞凋亡率，对应 24 格）全部 24/24 格（100.0%）具有完全一致的 4–6 位小数尾数，两者差值全部为精确整数（+92, +91, +95, +92, +95, +95, +72, +70, +76, +79, +88, +89, -17, -25, -9, +14, +18, +20, -30, -41, -30, -7, -2, -3；随机概率 < 10^-100）。【责任归属澄清】通讯作者单位为南方医科大学附属广东省人民医院，南方医院仅列第 7 合作作者。
- **原始数值样本**：`DMSO: 104.1356->12.1356 (-92), 100.3342->9.3342 (-91), 99.44511->7.44511 (-92); Combo: 7.517091->48.517091 (+41), 23.85726->30.85726 (+7)`
- **关联备注**：南方医科大学体系姐妹附属医院主导（广东省人民医院 SMU）

### C5-L1-08（L1｜SMU_SISTER_LEAD）：`PMC12905121` — *Communications Biology*（2026）
- **DOI / PMID**：`10.1038/s42003-026-09518-w` / `PMID 41530371` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：南方医科大学第三附属医院 骨科中心 (The Third Affiliated Hospital of SMU)（南方医院关联：合作者：南方医院脊柱外科 (#2 Haoming Chen，非主导/非通讯)）
- **作者**：第一作者 `Zhinan Ren (Zhengzhou Univ)`；通讯/资深作者 `Runguang Li (lrg1979@smu.edu.cn, Third Affiliated Hospital of SMU)`
- **定位**：`42003_2026_9518_MOESM4_ESM.xlsx` → `Figure 3F!B2:G2 (MNNG/HOS) == B3:G3 (U-2OS); Figure 7F!K16:M21 (U-2OS MAT2A+shPARN) vs Figure 9D!E2:G7 (MNNG/HOS 2.5μM)`（公式数：`0`）
- **客观事实**：(1) Figure 3F（0 公式）中，两株不同人骨肉瘤细胞系 MNNG/HOS（B2:G2）与 U-2OS（B3:G3）在 shCtrl 与 shMAT2A 的全部 6/6 个 4 位小数完全一致（0.2203, 0.2126, 0.2258, 0.087, 0.0933, 0.0922）；(2) Figure 7F（U-2OS 基因挽救 MAT2A+shPARN，K16:M21）与 Figure 9D（MNNG/HOS 2.5μM 药物处理，E2:G7）在 4h–28h 的 18 格中有 13 格完全相同（含 Rep1 连续 6/6 格 4.75, 9.25, 9, 23.5, 20.5, 19.25 及 4h–20h 的 11/12 格）。【责任归属澄清】通讯作者单位为南方医科大学第三附属医院，南方医院列第 2 合作作者。
- **原始数值样本**：`Fig3F MNNG/HOS==U-2OS: [0.2203, 0.2126, 0.2258, 0.087, 0.0933, 0.0922]; Fig7F K16:K21==Fig9D E2:E7: [4.75, 9.25, 9, 23.5, 20.5, 19.25]`
- **关联备注**：南方医科大学第三附属医院主导（与南方医院骨科合作）

### C5-L1-09（L1｜SMU_SISTER_LEAD）：`PMC13187033` — *Communications Biology*（2026）
- **DOI / PMID**：`10.1038/s42003-026-09869-4` / `PMID 41888318` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：南方医科大学 公共卫生学院 (School of Public Health, Southern Medical University)（南方医院关联：合作者：南方医院新生儿科 & 妇产科 (#4/#5，非主导/非通讯)）
- **作者**：第一作者 `Wanwen Huang (School of Public Health, SMU)`；通讯/资深作者 `Hongying Fan (gzfhy@smu.edu.cn, School of Public Health, SMU)`
- **定位**：`42003_2026_9869_MOESM4_ESM.xlsx` → `S2E. Placental FXR!C18:F35 (ICP/ICP+CCDC) == S2E. Placental CAR!C6:F23 (Control/ICP) — 72 cells`（公式数：`0`）
- **客观事实**：在 S2E. Placental FXR 与 S2E. Placental CAR 两张独立基因 qRT-PCR 原始 Ct 表（均 0 公式）中，FXR 表的 ICP Sample 2–5 及 ICP+CCDC Sample 1–2（R18:F35，共 6 只小鼠 × 3 复孔 = 18 行 × 4 列 = 72 格 16 位原始浮点值）被完整上移 12 行并直接复制至 CAR 表的 Control Sample 2–5 及 ICP Sample 1–2（R6:F23），所有 GAPDH Ct、目的基因 Ct、Relative Expression 及 Average Relative Expression 达 16 位有效数字逐格完全重合（如 16.3629570007324 / 25.9766407012939）；且两张表第 4 列表头均残留错误复制痕迹 'IL-6 Target'。【责任归属澄清】第一及通讯作者单位为南方医科大学公共卫生学院，南方医院列第 4/5 合作作者。
- **原始数值样本**：`FXR ICP-2..5 & ICP+CCDC-1..2 == CAR Control-2..5 & ICP-1..2 (72 cells exact to 16 digits, e.g. 16.3629570007324, 25.9766407012939, 0.128807844586655)`
- **关联备注**：南方医科大学公共卫生学院主导（与南方医院新生儿科/妇产科合作）

### C5-EXT-L2-01（L2｜EXTERNAL_LEAD）：`PMC13498464` — *Nature Cancer*（2026）
- **DOI / PMID**：`10.1038/s43018-026-01209-z` / `PMID 42557402` | **撤稿状态**：UNRETRACTED (0 RW hits, 0 PubMed corrections)
- **责任机构与科室**：美国威尔康奈尔医学院 (Weill Cornell Medicine, New York — 非南方医科大学主导)（南方医院关联：合作者：南方医院骨科 (#5 Jianlong Li，中间合作者，不计入南方医院/SMU 主导聚类率)）
- **作者**：第一作者 `Shani Dror (Weill Cornell)`；通讯/资深作者 `David Lyden (Weill Cornell Medicine)`
- **定位**：`43018_2026_1209_MOESM12_ESM.xlsx & MOESM4_ESM.xlsx` → `Ext. Fig. 2f!D2:D9 (B16F10 EVPs + diphenhydramine) == Fig. 1h!D14:D21 (B16F10)`（公式数：`0`）
- **客观事实**：Ext. Fig. 2f 的 B16F10 EVPs + diphenhydramine 列（D2:D9，8 格，0 公式）与 Fig. 1h 未加药 B16F10 列尾部 8 格（D14:D21）逐格完全重合至 8–10 位有效数字（2.7073598, 2.5718084, 1.8423552, 3.4682894, 2.7055327, 2.9421334, 3.4728881, 2.5564886）。另 Ext. Fig. 5g 1h/3h PBS 为归一化基准均值 1.000 共享对照，已排除。【严格隔离归属】本文为美国 Weill Cornell Medicine 主导，南方医院仅第 5 合作者，单列外部对照且不计入南方医院/SMU 主导异常率。
- **原始数值样本**：`Ext Fig 2f D2:D9 == Fig 1h D14:D21: [2.7073598, 2.5718084, 1.8423552, 3.4682894, 2.7055327, 2.9421334, 3.4728881, 2.5564886]`
- **关联备注**：外部国际机构主导（单列不计入 SMU 聚类率）

---

## 五、跨模态专项预警与跨簇关联移交

### 5.1 Agent 4 跨模态预警：`PMID 39979265`（周丽丽 *Cell Death & Disease* 2025）
- **论文**：`PMC11842857` / `10.1038/s41419-025-07438-x`（`Jiewu Huang` 第一作者，`Lili Zhou` 通讯作者，南方医院肾内科），目前未撤稿。
- **公共数据状态**：脂质组学 `MTBLS10954` 发文 21.8 个月仍为 HTTP 401 私有（而 RNA-seq `GSE252060` 已公开）；Nature 官网该文**未提供任何 `.xlsx` Source Data**。
- **已完成取证归档（R2）**：已完整下载全部 5 个官方 ESM 附件至 `/home/auditor/10T3/paper_audit/cluster_C5_smu_nanfang/pmid_39979265_deep/`：
  - `41419_2025_7438_MOESM1_ESM.docx`：含 17 对人/鼠 qRT-PCR 引物序列（已移交 R1 进行引物错配 BLAST 核查）；
  - `41419_2025_7438_MOESM2_ESM.docx`：附表图注（折磨短语=0、LLM 泄漏=0）；
  - `41419_2025_7438_MOESM5_ESM.pdf`：**48.9 MB、8 页 Adobe Photoshop CS6 导出的原始未裁剪 Western Blot 图像 PDF（内嵌 733 个图像块）**，强烈建议作为 P0 优先级移交 GPU 图像复制取证管线深度扫描。

### 5.2 跨簇桥梁：Cluster C5（南方医院） ↔ Cluster C18（白晓春 / 南方医科大学）
- 本轮在 Ring 3 南方医院骨科脊柱外科主导的 2026 *Nature Communications*（`PMC13771049`, `10.1038/s41467-026-78662-y`, 通讯作者 `Jiajia Xu`）中检出 12/18 格 `IL-4 == 精确 2.0000000000× IL-1β` 异常，其**第 15 位共同资深作者即为 `Xiaochun Bai`（白晓春，南方医科大学杰青 `81625015`，Cluster C18 种子 PI）**。此外，Ring 1B 郑磊团队亦与 `Xiaochun Bai` 存在多篇 *Advanced Science* 合作发表，建议将 C5 与 C18 纳入南方医科大学校级联查视图。

### 5.3 待机构 PDF 全文/图像补查清单（`need_institutional_pdf.csv`）
- 共梳理出 Ring 1 种子作者未撤稿且无开放 `.xlsx` Source Data 的论文 **`295` 篇**（周丽丽 Ring 1A `77` 篇 + 郑磊 Ring 1B `218` 篇），按优先级分层：
  - `P0_CROSS_MODAL_ALERT`：`1` 篇（`PMID 39979265`）；
  - `P1_HIGH_IMPACT_RECENT`（2022–2026 高影响期刊）：`76` 篇；
  - `P2_RECENT_NO_XLSX` / `P2_HIGH_IMPACT_OLDER`：`118` 篇；
  - `P3_STANDARD`：`100` 篇。

---

## 六、人工逐格核验并排除的良性候选项（零误报记录，共 18 篇）

为确保零误报，以下经自动化引擎触发的 18 篇候选论文已全部逐格核验原始表头、公式与实验语境并确认属于良性/正常数据，已全部计入 CLEAN 分母：
- **Ring 1A（1 篇）**：`PMC13453889`（IP-MS 蛋白组 `# Peptides` vs `# PSMs` 常规重合）。
- **Ring 1B（5 篇）**：`PMC11997070`（NTA 粒径分布平滑峰谷局部反相关 + BI/BSI 合并队列/ROC 阶梯）、`PMC10024685`（Fig 1b/1c/1d 同一 40+40 队列散点/相关性/ROC 复用）、`PMC7394696`（罕见剪接事件单样本 Cox 分离）、`PMC11410803`（float32 `1/16` 量化尾数 `.4375/.5625` 与 2 位均值/SD）、`PMC12269530`（MaxQuant 肽段数常规重合）。
- **Ring 2（4 篇）**：`PMC9622807`（侯凡凡 2022 *Nat Commun* 排序 2 位 Mascot 分数）、`PMC11801269`（小样本 5 折交叉验证相同混淆矩阵离散有理数 `24/37, 4/7, 3/4, 27/31`）、`PMC12487692`（同一 15 例活检 PRDM16 相关性重绘）、`PMC13726566`（隐藏空列 `I` 为排版间距）。
- **Ring 3（8 篇代表项）**：`PMC13201860`（HDL 与 LDL/HDL 随访缺失完整性计数一致）、`PMC12234899`（TCGA-READ 中位二分类高相关特征相同 Cox 分组）、`PMC13588794`（ELISA 标曲三复孔 OD450 含真实 `=AVERAGE` 公式）、`PMC13550616`（无事件删失患者 OS=PFS）、`PMC12350937`（Responder+Non-responder 合并相关性）、`PMC12780263`（Day1/Day3 iRFA 并排重绘含 `=AVERAGE/=STDEV`）、`PMC13195097`（明确声明同实验平行凝胶量化及同 TCGA 队列）、`PMC13518810` / `PMC13234175` / `PMC13778203` / `PMC12738713` / `PMC13522447`（相关性/归一化基准/基准集重绘）。
