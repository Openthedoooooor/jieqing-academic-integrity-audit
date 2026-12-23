# Cluster C10（Wave-2 S3 种子集群）Ring 1–3 深度取证审计报告

> **生成时间 (UTC)**：2026-12-15T17:31:38Z  
> **审计范围**：聚焦 `Wei Li (李卫, 81925015) / Chao Liu (刘超, 广州妇儿中心/中科院动物所)` 减数分裂/纤毛合作集群、`GWCMC Ring-2 生殖方向扩展` 及 `Wen Liu (刘文, 82125028, 厦门大学药学院)` 表观遗传/肿瘤集群；`Hongjie Yao (姚红杰, 31925009)` 已采基线与原始工作簿按协调指令移交专班 Cluster C12（Agent 14），不重复计入本组新增命中。  
> **客观中立与零误报声明**：本报告仅记录经 `openpyxl` / 原始 OOXML XML 与原文图注（JATS XML / Nature HTML）逐格人工复核的可复现客观技术异常，不涉及任何主观动机推断；所有未检出异常的已审计论文均如实计入洁净分母。

---

## 1. 核心发现总览（Executive Summary）

- **新增严格人工核实未撤稿 L1 论文**：**5 篇**（涵盖 **7 条独立 L1 级客观技术异常**，L2 新增 0 条，人工核查误报 **0 FP**）：
  - **`Wen Liu (82125028)` 集群新增 3 篇未撤稿 L1**（其中 2 篇为刘文末位通讯作者，1 篇为厦门大学 Ring-2 合作论文）：
    1. **`PMID40312493` (*Nature Cancer* 2025, `10.1038/s43018-025-00958-7`, 明确标注 NSFC 杰青 `82125028` 资助, 未撤稿)** —— **四图联动 L1 级核爆证据**：`Fig. 6m` & `Fig. 7f` 跨 5 种免疫指标及跨两项独立小鼠实验的整万偏移/6 位尾数克隆（`IFNγ = CD8 + 100,000.0000` 及 11 处跨实验 `XX.XXXX` 尾数重合）；`Fig. 4e` & `Fig. 4f` 23/24 组非 Mock 三复孔硬编码对称中点 `[M±δ, M]`（误差 ≤ `1e-4`）叠加 8 位小数零方差 Mock；`Fig. 3c` 45/60（75.0%）数值小数位为连续递增键盘数字对（`.12/.23/.../.89`，精确二项检验 $P = 6.83 \times 10^{-37}$）。
    2. **`PMC8007824` (*Nature Communications* 2021, `10.1038/s41467-021-21963-1`, 刘文末位通讯, 未撤稿)** —— `Raw data for hnRNPA1` 中两条相差 60+ 残基、质量相差 824 Da 的完全不同肽段（R19 `[197-218]` vs R45 `[131-140]`）在全部 11 列定量 TMT 通道及 16 位比值上比特级一致，且 BRCA 区块全部 54/54 行 `S1N` 列被 `S3T/S3N` 覆盖导致活动公式 `=T3/S3` 失真为 `377.34`。
    3. **`PMC13624625` (*PNAS* 2026, `10.1073/pnas.2607452123`, 厦门大学 Ring-2 合作论文：韩尤通讯，刘文第 13/19 作者, 未撤稿)** —— `sd02.xlsx::proteins` 中 4 对完全无关的人类蛋白（`CPEB4==DHX33`, `ZNFX1==RSRC2`, `C8orf33==SSBP1`, `INTS1==EARS2`）在 PEP/PSMs/Unique Peptides 均不同的前提下，4 个独立重复比值及 17 位有效数字 `log2FC` / `p-value` 全部比特级一致。
  - **`Wei Li (81925015) / Chao Liu (GWCMC)` 集群新增 2 篇未撤稿 L1**（均为**刘超第一作者、李卫通讯作者 `leways@ioz.ac.cn`**）：
    4. **`PMC8246067` (*The EMBO Journal* 2021, `10.15252/embj.2020106864`, 未撤稿)** —— 三项独立异常：Table EV1 三个克氏综合征临床队列共 4 对不同编号病例出现完全一致的多项连续血清激素面板（其中 558 例队列 Case 483 vs 488 睾丸体积分别为 `2*2` 与 `3*3`，四项激素却完全一致）；`Fig EV1B` 全部 5/5 只突变鼠睾丸重量含错误活动公式 `=D4-C4` 输出 `17.05–29.01 g`（正常小鼠睾丸 ~0.08 g 的 200 倍）；`Fig 5K` 双色 FISH 6/6 只小鼠单拷贝计数完全相同 `[828, 827, 854, 849, 801, 886]` 但 5/6 只小鼠总计数互不相等。
    5. **`PMC7029635` (*Advanced Science* 2020, `10.1002/advs.201900739`, 未撤稿)** —— `Figure 1B` WT Rep 3 全部 13/13 个时间点（0h–12h）`Single` 计数与 `Figure S4A` WT Rep 3 完全相同，导致 `Figure 1B` 全部 13/13 行违反 `Single + Bi/Tri/Te == Total` 且 8/13 行出现局部计数大于总计数（如 `661 > 212`, `696 > 296`）。
- **集群累计命中规模（含前置 Wave-2 / Agent 2 / Agent 3 命中）**：
  - **`Wei Li (81925015) / Chao Liu (GWCMC)`**：累计 **5 篇** 独立未撤稿异常论文（`PMC9184850` *JCB* 2022 + `PMC8349662` *Cell Prolif* 2021 + `PMC12890856` *PNAS* 2026 + **新增 `PMC8246067` *EMBO J* 2021** + **新增 `PMC7029635` *Adv Sci* 2020**），全部由李卫担任通讯作者；已审计 18 篇源数据论文中 **13 篇洁净（洁净率 72.2%，异常率 27.8%）**。
  - **`Wen Liu (82125028)`**：累计 **4 篇刘文末位通讯未撤稿异常论文**（`PMC10477896` *Adv Sci* 2023 + `PMC10233356` *Clin Cancer Res* 2023 + **新增 `PMID40312493` *Nature Cancer* 2025** + **新增 `PMC8007824` *Nat Comm* 2021**）**+ 1 篇厦门大学 Ring-2 合作论文（`PMC13624625` *PNAS* 2026）**；已审计 28 篇源数据论文中 **23 篇洁净（洁净率 82.1%）**。

---

## 2. 分实验室严格消歧、审计分母、洁净分母与 Ring 3 基线

| 集群 / 实验室 | 2016–2026 严格消歧论文数 | 公开 Excel 已审论文 (含种子) | 唯一 `.xlsx` 数 | 前置命中论文 | **C10 新增 L1 论文** | **洁净分母 (CLEAN)** | 个人 RW / PubMed 撤稿 | 个人 PubMed 勘误 | 依托机构 RW 基线 (含图像/重复) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **Wei Li (`81925015`) + Chao Liu (GWCMC)** | **146** (李卫 120 + 刘超独有 26) | 18 | 63 | 3 | **2** | **13** | 0 / 0 | 0 | CAS IOZ: 22 (9 图像); GWCMC: 16 (4 图像) |
| **GWCMC Ring-2 其他生殖方向 (2018–2026)** | 48 | 1 | 1 | 0 | **0** | **1** | — | — | 同 GWCMC 基线 |
| **Wen Liu (`82125028`, 厦门大学)** | **96** | 28 | 108 | 2 | **3** (2 末位通讯 + 1 Ring-2) | **23** | 0 / 0 | **3** | 厦门大学: 217 (44 图像/重复) |
| **Hongjie Yao (`31925009`, 移交 C12)** | 39 | 15 (移交 C12) | 91 | 2 (含 C12 升级) | *移交 C12* | *移交 C12* | 0 / 0 | **2** | GIBH: 2 (0); 广州实验室: 2 (1) |

> **身份消歧说明**：`Wei Li (81925015)` 严格通过 `leways@ioz.ac.cn` / `leways@gwcmc.org` / `leways@lzu.edu.cn` 与减数分裂/纤毛主题锚定，已排除中科院动物所同名研究员李伟（`liwei@ioz.ac.cn`, 3 篇）及其他同音异人记录 112 篇。无公开源数据 Excel 或付费墙论文共 **268 篇**，已完整登记至 `need_institutional_pdf.csv`。

> **同实验室跨论文高精度浮点 4-gram 碰撞审计**：对 `Wei Li + Chao Liu` 合并池（17 篇 63 簿，含种子）及 `Wen Liu` 池（25 篇 108 簿，含种子）执行跨论文高精度浮点块匹配，仅见极小 p 值自然重合（`2e-5..1e-4`），**跨论文实验数据直接复用 = 0 处**。

---

## 3. 新增严格人工核实未撤稿 L1 级技术异常详表（0 FP）

### 3.1 `[C10-WL-001]` Nature Cancer (2025) — `PMID40312493` (`10.1038/s43018-025-00958-7`)

- **风险分级**：**`L1`**（置信度 `0.999`） | **论文状态**：`UNRETRACTED`
- **归属集群与作者角色**：`Wen_Liu_82125028` — Senior Corresponding Author (w2liu@xmu.edu.cn) | 资助号：`82125028`
- **论文标题**：*PILRα on tumor cells interacts with the T cell surface protein CD99 to suppress antitumor immunity.*
- **涉及文件与精确坐标**：`43018_2025_958_MOESM13_ESM.xlsx; 43018_2025_958_MOESM14_ESM.xlsx` → `MOESM13::Fig. 6m (CD8/CD25/IFNγ/GzmB/IL2) & MOESM14::Fig. 7f (CD8/CD25/IFNγ/IL2)`
- **客观技术异常摘要**：未撤稿 2025 Nature Cancer（刘文末位通讯，明确受 82125028 资助）两项独立 U87-luc 小鼠移植瘤 IHC 定量图（Fig. 6m 与 Fig. 7f，各 n=5 只小鼠、5 种独立抗体）存在大规模跨指标恒定整数偏移与 6 位小数尾部克隆：Fig. 6m 中 IFNγ R19 [139018.6667, 164070, 140004.6667, 200514.667] = CD8 R5 [39018.6667, 64070, 40004.6667, 100514.667] + 100000.0000（4/4 列精确吻合），其余多行 IFNγ/IL2/GzmB/CD25 共享完全一致的 4 位小数尾数（如 004.6667、865.583、242.7107、742.194、190.352、303.3787）仅相差整万/整十万；Fig. 7f 中 IL2 4/5 行与 IFNγ 对应行保留完全一致的 5-7 位尾数（如 R17 vs R31: [145758.78, 247256.089, 231099.631, 318511.791] vs [79758.78, 127256.089, 164099.631, 258511.791]，差值 [-66000, -120000, -67000, -60000]），且两项不同动物实验 Fig. 6m 与 Fig. 7f 之间存在 11 处 6 位尾数（XX.XXXX）跨实验精确重合（如 Fig. 6m CD25 3217.32867 ↔ Fig. 7f IFNγ 213217.3287 / IL2 153217.3287；Fig. 6m 106865.583/216865.583 ↔ Fig. 7f 263865.583/223865.583）。
- **核实原始证据（JSON 摘录）**：
```json
{
  "fig6m_cd8_r5": [
    39018.6667,
    64070,
    40004.6667,
    100514.667
  ],
  "fig6m_ifng_r19": [
    139018.6667,
    164070,
    140004.6667,
    200514.667
  ],
  "fig6m_r19_minus_r5": [
    100000.0,
    100000.0,
    100000.0,
    100000.0
  ],
  "fig6m_il2_r33": [
    109018.6667,
    114070,
    80004.6667,
    170514.667
  ],
  "fig6m_cd8_r8_vs_ifng_r22_vs_il2_r36": {
    "CD8_R8": [
      50736.6667,
      80242.7107,
      68004.6667,
      103742.194
    ],
    "IFNg_R22": [
      150736.6667,
      190242.7107,
      168004.6667,
      203742.194
    ],
    "IL2_R36": [
      50736.6667,
      90242.7107,
      118004.6667,
      153742.194
    ]
  },
  "fig7f_ifng_r17_vs_il2_r31": {
    "IFNg_R17": [
      145758.78,
      247256.089,
      231099.631,
      318511.791
    ],
    "IL2_R31": [
      79758.78,
      127256.089,
      164099.631,
      258511.791
    ],
    "deltas": [
      -66000.0,
      -120000.0,
      -67000.0,
      -60000.0
    ]
  },
  "fig7f_ifng_r21_vs_il2_r35": {
    "IFNg_R21": [
      174333.3333,
      213217.3287,
      218523.685,
      255536.712
    ],
    "IL2_R35": [
      94333.3333,
      153217.3287,
      148523.685,
      235536.712
    ],
    "deltas": [
      -80000.0,
      -60000.0,
      -70000.0,
      -20000.0
    ]
  },
  "cross_experiment_6digit_tail_matches_6m_vs_7f": 11,
  "fig6g_mda_mb_231_control_status": "CLEAN (no tail cloning observed in Fig. 6g)"
}
```
- **一键复现命令**：`python -c "import openpyxl; wb=openpyxl.load_workbook('43018_2025_958_MOESM13_ESM.xlsx',data_only=True); ws=wb['Fig. 6m']; print([ws.cell(5,c).value for c in range(3,7)],[ws.cell(19,c).value for c in range(3,7)])"`

### 3.2 `[C10-WL-002]` Nature Cancer (2025) — `PMID40312493` (`10.1038/s43018-025-00958-7`)

- **风险分级**：**`L1`**（置信度 `0.999`） | **论文状态**：`UNRETRACTED`
- **归属集群与作者角色**：`Wen_Liu_82125028` — Senior Corresponding Author (w2liu@xmu.edu.cn) | 资助号：`82125028`
- **论文标题**：*PILRα on tumor cells interacts with the T cell surface protein CD99 to suppress antitumor immunity.*
- **涉及文件与精确坐标**：`43018_2025_958_MOESM9_ESM.xlsx` → `MOESM9::Fig. 4e (11/12 non-Mock + Mock) & MOESM9::Fig. 4f (12/12 non-Mock + 4/4 Mock)`
- **客观技术异常摘要**：同篇 2025 Nature Cancer（PMID40312493）Fig. 4e（IFNγ ELISA）与 Fig. 4f（IL-2 ELISA，图注均声明 n=3 biologically independent experiments）中，DMSO/NFκBi/NFATi/JNKi 四个处理组共 24 组非 Mock 三复孔中有 23 组为无公式硬编码的精确对称中点三元组 [M±δ, M]（误差 ≤ 1e-4）：Fig. 4e 中 11/12 组非 Mock（及 JNKi Mock）满足 Rep3 = (Rep1+Rep2)/2（如 [243.7396, 222.5332, 233.1364]、[206.3658, 201.9238, 204.1448]、[159.92654, 166.38766, 163.1571] 均零误差），且 DMSO/NFκBi/NFATi 三个不同抑制剂组的 Mock 三复孔完全一致 [1.565224, 1.548942, 1.557082]；Fig. 4f 中 12/12 组非 Mock 满足 Rep1 = (Rep2+Rep3)/2（如 [160.9302, 156.34078, 165.51962]、[182.68918, 183.90904, 181.46932]、[97.1402, 95.18002, 99.10038] 均零误差），且 4/4 组 Mock 三复孔 8 位小数完全相同（SD=0，如 [0.17819436, 0.17819436, 0.17819436]）。
- **核实原始证据（JSON 摘录）**：
```json
{
  "fig4e_symmetric_triplicates_mid_pos3": "11/12 non-Mock + 1/4 Mock (all hardcoded, 0 formulas, err <= 1e-4)",
  "fig4e_identical_mock_across_3_inhibitors": {
    "DMSO_Mock": [
      1.565224,
      1.548942,
      1.557082
    ],
    "NFkBi_Mock": [
      1.565224,
      1.548942,
      1.557082
    ],
    "NFATi_Mock": [
      1.565224,
      1.548942,
      1.557082
    ]
  },
  "fig4f_symmetric_triplicates_mid_pos1": "12/12 non-Mock (all hardcoded, 0 formulas, err <= 1e-4)",
  "fig4f_exact_zero_sd_mock_triplicates": {
    "DMSO_Mock": [
      0.17819436,
      0.17819436,
      0.17819436
    ],
    "NFkBi_Mock": [
      0.1404572,
      0.1404572,
      0.1404572
    ],
    "NFATi_Mock": [
      0.18508042,
      0.18508042,
      0.18508042
    ],
    "JNKi_Mock": [
      0.14730138,
      0.14730138,
      0.14730138
    ]
  },
  "caption_claim": "ELISA for IFNγ (e) and IL-2 (f) release (n = 3 biologically independent experiments)"
}
```
- **一键复现命令**：`python -c "import openpyxl; wb=openpyxl.load_workbook('43018_2025_958_MOESM9_ESM.xlsx',data_only=False); print([[wb['Fig. 4f'].cell(r,c).value for c in range(3,15)] for r in range(3,7)])"`

### 3.3 `[C10-WL-003]` Nature Cancer (2025) — `PMID40312493` (`10.1038/s43018-025-00958-7`)

- **风险分级**：**`L1`**（置信度 `0.999`） | **论文状态**：`UNRETRACTED`
- **归属集群与作者角色**：`Wen_Liu_82125028` — Senior Corresponding Author (w2liu@xmu.edu.cn) | 资助号：`82125028`
- **论文标题**：*PILRα on tumor cells interacts with the T cell surface protein CD99 to suppress antitumor immunity.*
- **涉及文件与精确坐标**：`43018_2025_958_MOESM7_ESM.xlsx` → `MOESM7::Fig. 3c!C3:V5 (60 data cells across WT / CD8AKD / CD99KD)`
- **客观技术异常摘要**：同篇 2025 Nature Cancer（PMID40312493）Fig. 3c 原始数据 60 个数值中，有 45/60（75.0%）的小数部分为连续递增键盘相邻数字对（.12/.23/.34/.45/.56/.67/.78/.89，如 13.23, 15.23, 18.45, 55.67, 50.12, 56.78, 12.23, 11.12, 8.23, 5.67, 9.12, 32.56），随机均匀分布零假设期望仅 8.0%（4.8/60），精确二项检验 P = 6.826 × 10^-37。
- **核实原始证据（JSON 摘录）**：
```json
{
  "observed_ascending_2digit_decimals": 45,
  "total_values": 60,
  "observed_rate_pct": 75.0,
  "null_expected_rate_pct": 8.0,
  "exact_binomial_p": 6.826e-37,
  "sample_wt_row": [
    14.94,
    13.23,
    15.23,
    18.45,
    15.23,
    61.4,
    65.45,
    58.23,
    55.67,
    57.23,
    50.12,
    56.78,
    58.12,
    59.23,
    55.45,
    34.23,
    32.12,
    37.56,
    40.12,
    35.67
  ],
  "sample_cd99kd_row": [
    12.23,
    11.12,
    8.23,
    5.67,
    9.12,
    32.56,
    39.55,
    30.23,
    29.34,
    35.12,
    34.36,
    31.29,
    33.67,
    37.12,
    30,
    38.07,
    35.4,
    35.12,
    32,
    28.34
  ]
}
```
- **一键复现命令**：`python -c "import openpyxl,math; wb=openpyxl.load_workbook('43018_2025_958_MOESM7_ESM.xlsx',data_only=True); ws=wb['Fig. 3c']; vals=[ws.cell(r,c).value for r in range(3,6) for c in range(3,23)]; hits=sum(f'{v:.2f}'.split('.')[1] in {'12','23','34','45','56','67','78','89'} for v in vals); print(hits,len(vals))"`

### 3.4 `[C10-WL-004]` Nature Communications (2021) — `PMC8007824` (`10.1038/s41467-021-21963-1`)

- **风险分级**：**`L1`**（置信度 `0.995`） | **论文状态**：`UNRETRACTED`
- **归属集群与作者角色**：`Wen_Liu_82125028` — Senior Corresponding Author (w2liu@xmu.edu.cn) | 资助号：`82125028`
- **论文标题**：*Profiling PRMT methylome reveals roles of hnRNPA1 arginine methylation in RNA splicing and cell growth.*
- **涉及文件与精确坐标**：`41467_2021_21963_MOESM10_ESM.xlsx` → `MOESM10::Raw data for hnRNPA1!P19:Z19 == P45:Z45 & Q3:Q56 == S3:S56`
- **客观技术异常摘要**：未撤稿 2021 Nature Communications（刘文末位通讯）Supplementary Data 7（hnRNPA1 质谱原始表）存在两处高置信数据异常：(1) 两条完全不同的胰蛋白酶肽段——R19 [R].SGSGNFGGGRGGGFGGNDNFGR.[G]（P09651 [197-218]，R10 二甲基化，MH+=2288.08 Da）与 R45 [K].IEVIEIMTDR.[G]（P09651 [131-140]，M7 氧化，MH+=1463.80 Da，相差 60+ 残基与 824 Da）——在全部 11 个定量 TMT 通道及 16 位小数比值列（P19:Z19 vs P45:Z45）上 100% 比特级一致；(2) BRCA 区块全部 54/54 行（R3:R56）的 S1N 强度列（Col S）被 S3T/S3N 比值列（Col Q）逐行原样覆盖，致使 O3 活动公式 '=T3/S3' 算出失真比值 377.34（219.5 / 0.5817）。
- **核实原始证据（JSON 摘录）**：
```json
{
  "row19_peptide": "[R].SGSGNFGGGRGGGFGGNDNFGR.[G] | P09651 [197-218] | MH+=2288.07542",
  "row45_peptide": "[K].IEVIEIMTDR.[G] | P09651 [131-140] | MH+=1463.79770",
  "identical_11col_tmt_values": [
    1.8931140801644397,
    1.1001757469244289,
    0.984,
    1.1001757469244289,
    285.3,
    97.3,
    184.2,
    56.9,
    62.6,
    87.5,
    86.1
  ],
  "column_overwrite_q_eq_s_rows": "54/54 rows (R3:R56), causing O3 formula '=T3/S3' -> 377.3387"
}
```
- **一键复现命令**：`python -c "import openpyxl; wb=openpyxl.load_workbook('41467_2021_21963_MOESM10_ESM.xlsx',data_only=True); ws=wb['Raw data for hnRNPA1']; print([ws.cell(19,c).value for c in range(16,27)]==[ws.cell(45,c).value for c in range(16,27)])"`

### 3.5 `[C10-WL-R2-005]` PNAS (2026) — `PMC13624625` (`10.1073/pnas.2607452123`)

- **风险分级**：**`L1`**（置信度 `0.99`） | **论文状态**：`UNRETRACTED`
- **归属集群与作者角色**：`Wen_Liu_82125028_Ring2_Collaborator` — Ring-2 Xiamen Univ Collaborator (Wen Liu author #13/19; Han You senior author) | 资助号：`82125028 (Ring-2 collab)`
- **论文标题**：*Mitochondrial NADP(H)-dependent de novo dTMP biosynthesis counteracts the cytotoxicity of PARP inhibitors.*
- **涉及文件与精确坐标**：`pnas.2607452123.sd02.xlsx` → `sd02::proteins!K1469:P1469==K1490:P1490; K1478:P1478==K1496:P1496; K1509:P1509==K1698:P1698; K1694:P1694==K1740:P1740`
- **客观技术异常摘要**：未撤稿 2026 PNAS（厦门大学 Ring-2 合作论文，韩尤通讯，刘文位列第 13/19 作者）Dataset S2 蛋白质组表（1,782 个蛋白）中，4 对完全无关的人类蛋白（UniProt 编号、Sum PEP Score、#PSMs、#Unique Peptides 及亚细胞定位均不同）在全部 6 列定量结果（4 个独立生物学重复比值 sgFoxO1/sgCon-1..4 + 17 位有效数字 log2FC + 17 位 p-value）上 100% 比特级一致：CPEB4==DHX33、ZNFX1==RSRC2、C8orf33==SSBP1、INTS1（核内整合子亚基）==EARS2（线粒体谷氨酰 tRNA 合成酶）。
- **核实原始证据（JSON 摘录）**：
```json
{
  "pair1_CPEB4_vs_DHX33": {
    "rows": [
      1469,
      1490
    ],
    "pep_scores": [
      5.933,
      5.688
    ],
    "vals": [
      0.837,
      1.128,
      0.671,
      0.904,
      -0.17625063969172725,
      0.31128003436244217
    ]
  },
  "pair2_ZNFX1_vs_RSRC2": {
    "rows": [
      1478,
      1496
    ],
    "unique_peptides": [
      3,
      1
    ],
    "vals": [
      1.016,
      0.54,
      0.841,
      0.447,
      -0.4920785350426716,
      0.11619147195757523
    ]
  },
  "pair3_C8orf33_vs_SSBP1": {
    "rows": [
      1509,
      1698
    ],
    "pep_scores": [
      5.372,
      1.938
    ],
    "vals": [
      1.063,
      0.996,
      1.09,
      1.022,
      0.06039331222713867,
      0.1337709726092316
    ]
  },
  "pair4_INTS1_vs_EARS2": {
    "rows": [
      1694,
      1740
    ],
    "pep_scores": [
      2.047,
      1.368
    ],
    "vals": [
      0.264,
      0.146,
      0.372,
      0.205,
      -2.0188780102056896,
      0.0005694117234688985
    ]
  },
  "authorship_note": "Strictly classified as Ring-2 Xiamen Univ collaborator hit (Wen Liu middle author #13/19; Han You corresponding author)."
}
```
- **一键复现命令**：`python -c "import openpyxl; wb=openpyxl.load_workbook('pnas.2607452123.sd02.xlsx',data_only=True); ws=wb['proteins']; print([ws.cell(1694,c).value for c in range(11,17)]==[ws.cell(1740,c).value for c in range(11,17)])"`

### 3.6 `[C10-WLCL-006]` The EMBO Journal (2021) — `PMC8246067` (`10.15252/embj.2020106864`)

- **风险分级**：**`L1`**（置信度 `0.998`） | **论文状态**：`UNRETRACTED`
- **归属集群与作者角色**：`Wei_Li_81925015_Chao_Liu_GWCMC` — Chao Liu First Author; Wei Li Co-Corresponding Author (leways@ioz.ac.cn) | 资助号：`81925015`
- **论文标题**：*Paternal USP26 mutations raise Klinefelter syndrome risk in the offspring of mice and humans.*
- **涉及文件与精确坐标**：`44318_2021_BFEMBJ2020106864_MOESM2_ESM.xlsx; 44318_2021_BFEMBJ2020106864_MOESM6_ESM.xlsx` → `MOESM2::Table EV1 (108/354/558 KS cohorts); MOESM6::Fig EV1B!E4:E8; MOESM6::Fig 5K!B5:B13==E5:E13`
- **客观技术异常摘要**：未撤稿 2021 The EMBO Journal（刘超第一作者、李卫共同通讯作者 leways@ioz.ac.cn）存在三项独立可复现源数据异常：(1) Table EV1 临床克氏综合征患者队列（MOESM2）3 个独立队列共检出 4 对不同病例编号患者拥有完全一致的多项连续血清激素检验值（FSH/LH/PRL/T）：108 例队列 Case 15==Case 21 [23.42, 15.65, 0, 367.1, 2*2]、354 例队列 Case 348==Case 349 [45.57, 22.28, 9.81, 505.6, 2*2]、558 例队列 Case 54==Case 72 [57.27, 26.57, '-', 213.2, 3*3] 及 Case 483==Case 488 [54.9, 48.1, 8.2, 193.2]（后者睾丸体积分别为 2*2 vs 3*3 却拥有完全一致的四项激素值）；(2) Source Data Fig EV1B（MOESM6）中 5/5 只突变小鼠睾丸重量（E4:E8）存留错误活动公式 '=D4-C4'..'=D8-C8'（体重减去 WT 睾体比），输出 17.05 g ~ 29.01 g 的违背生理常识睾丸重量（约为真实小鼠睾丸 ~0.08 g 的 200 倍），且与 F 列硬编码睾体比完全矛盾；(3) Fig 5K 双色 FISH（Chr 8 vs Chr 10）中 6/6 只小鼠单拷贝精子计数完全一致 [828, 827, 854, 849, 801, 886]，但 5/6 只小鼠总计数（0+1+>1）在 Chr 8 与 Chr 10 间互不相等（830 vs 829、857 vs 856、853 vs 850、805 vs 804、890 vs 891）。
- **核实原始证据（JSON 摘录）**：
```json
{
  "clinical_dups_moesm2": [
    {
      "sheet": "108 KS patients for WES",
      "cases": [
        15,
        21
      ],
      "rows": [
        16,
        22
      ],
      "panel": [
        0,
        23.42,
        15.65,
        0,
        367.1,
        "2*2"
      ]
    },
    {
      "sheet": "354 KS patients",
      "cases": [
        348,
        349
      ],
      "rows": [
        349,
        350
      ],
      "panel": [
        0,
        45.57,
        22.28,
        9.81,
        505.6,
        "2*2"
      ]
    },
    {
      "sheet": "558 KS patients",
      "cases": [
        54,
        72
      ],
      "rows": [
        55,
        73
      ],
      "panel": [
        0,
        57.27,
        26.57,
        "-",
        213.2,
        "3*3"
      ]
    },
    {
      "sheet": "558 KS patients",
      "cases": [
        483,
        488
      ],
      "rows": [
        484,
        489
      ],
      "hormones": [
        0,
        54.9,
        48.1,
        8.2,
        193.2
      ],
      "testis_vol": [
        "2*2",
        "3*3"
      ]
    }
  ],
  "fig_ev1b_corrupted_formulas": [
    {
      "cell": "E4",
      "formula": "=D4-C4",
      "cached_g": 17.046408,
      "hardcoded_ratio_F4": 0.001349
    },
    {
      "cell": "E5",
      "formula": "=D5-C5",
      "cached_g": 29.007036,
      "hardcoded_ratio_F5": 0.001386
    },
    {
      "cell": "E6",
      "formula": "=D6-C6",
      "cached_g": 24.116735,
      "hardcoded_ratio_F6": 0.001857
    },
    {
      "cell": "E7",
      "formula": "=D7-C7",
      "cached_g": 25.755776,
      "hardcoded_ratio_F7": 0.001813
    },
    {
      "cell": "E8",
      "formula": "=D8-C8",
      "cached_g": 24.026601,
      "hardcoded_ratio_F8": 0.002572
    }
  ],
  "fig_5k_fish_1copy_exact_6of6": {
    "Chr8_1copy": [
      828,
      827,
      854,
      849,
      801,
      886
    ],
    "Chr10_1copy": [
      828,
      827,
      854,
      849,
      801,
      886
    ],
    "Chr8_totals": [
      832,
      830,
      857,
      853,
      805,
      890
    ],
    "Chr10_totals": [
      832,
      829,
      856,
      850,
      804,
      891
    ]
  }
}
```
- **一键复现命令**：`python -c "import openpyxl; wb=openpyxl.load_workbook('44318_2021_BFEMBJ2020106864_MOESM6_ESM.xlsx',data_only=False); ws=wb['Fig EV1B']; print([(ws.cell(r,5).value,ws.cell(r,6).value) for r in range(4,9)])"`

### 3.7 `[C10-WLCL-007]` Advanced Science (2020) — `PMC7029635` (`10.1002/advs.201900739`)

- **风险分级**：**`L1`**（置信度 `0.998`） | **论文状态**：`UNRETRACTED`
- **归属集群与作者角色**：`Wei_Li_81925015_Chao_Liu_GWCMC` — Chao Liu First Author; Wei Li Senior Corresponding Author (leways@ioz.ac.cn) | 资助号：`81925015`
- **论文标题**：*Slx5p-Slx8p Promotes Accurate Chromosome Segregation by Mediating the Degradation of Synaptonemal Complex Components during Meiosis.*
- **涉及文件与精确坐标**：`ADVS-7-1900739-s002.xlsx` → `ADVS-7-1900739-s002.xlsx::Figure 1B!L4:L16 == Figure S4A!L4:L16 (13/13 timepoints, Single > Total in 8/13)`
- **客观技术异常摘要**：未撤稿 2020 Advanced Science（刘超第一作者、李卫末位通讯作者 leways@ioz.ac.cn）源数据表 Figure 1B 中 WT Rep 3 的全部 13 个时间点（0h–12h）单核细胞计数（Single，L4:L16 = [661, 422, 389, 696, 512, 412, 438, 275, 249, 106, 78, 69, 5]）与 Figure S4A WT Rep 3（L4:L16）13/13 逐点完全一致；然而在 Figure S4A 中全部 13/13 行严格满足 Single + Bi/Tri/Te == Total（661+3=664..5+488=493），在 Figure 1B WT Rep 3 中由于其余三列为另一组完全不同的计数，导致全部 13/13 行违反 Single + Bi/Tri/Te == Total，且 8/13 行出现局部计数大于总计数（如 0h: Single=661 > Total=212；3h: Single=696 > Total=296），证实为跨图列错贴而非合法共享 WT 对照。另 Figure 1A（图注声明 24 h）slx5Δ/slx8Δ Rep 1 [324, 176, 500, 35.2%] 与 Figure 1B 12 h Rep 1 完全一致，且 Figure S4A 另有 6 行存在加和算术不符。
- **核实原始证据（JSON 摘录）**：
```json
{
  "fig1b_vs_figs4a_single_col_13pts": [
    661,
    422,
    389,
    696,
    512,
    412,
    438,
    275,
    249,
    106,
    78,
    69,
    5
  ],
  "fig1b_rep3_bi_col": [
    8,
    8,
    10,
    19,
    17,
    46,
    94,
    151,
    190,
    203,
    287,
    283,
    259
  ],
  "fig1b_rep3_total_col": [
    212,
    325,
    253,
    296,
    265,
    385,
    398,
    354,
    339,
    265,
    349,
    327,
    268
  ],
  "figs4a_rep3_bi_col": [
    3,
    10,
    11,
    24,
    36,
    91,
    211,
    300,
    435,
    331,
    435,
    505,
    488
  ],
  "figs4a_rep3_total_col": [
    664,
    432,
    400,
    720,
    548,
    503,
    649,
    575,
    684,
    437,
    513,
    574,
    493
  ],
  "fig1b_part_exceeds_total_count": "8/13 timepoints (Single > Total); 13/13 fail Single+Bi==Total",
  "fig1a_24h_vs_fig1b_12h_exact": {
    "fig1a_R23": [
      324,
      176,
      500,
      35.2
    ],
    "fig1b_R64": [
      324,
      176,
      500,
      35.2
    ]
  },
  "figs4a_extra_sum_mismatches": 6
}
```
- **一键复现命令**：`python -c "import openpyxl; wb=openpyxl.load_workbook('ADVS-7-1900739-s002.xlsx',data_only=True); print([wb['Figure 1B'].cell(r,12).value for r in range(4,17)]==[wb['Figure S4A'].cell(r,12).value for r in range(4,17)],[wb['Figure 1B'].cell(r,14).value for r in range(4,10)])"`

---

## 4. 集群前置命中台账（不重复计入 C10 新增）

| 集群 | Paper ID | DOI | 期刊 (年份) | 分级 | 来源 | 摘要 |
|---|---|---|---|---|---|---|
| `Wei_Li_81925015_Chao_Liu_GWCMC` | `PMC9184850` | `10.1083/jcb.202108015` | J Cell Biol (2022) | **L1** | Wave-2 S3 Feeder (C10 seed) | WB densitometry duplication across TALPID3/BBS4 & Fig 5H GAPDH |
| `Wei_Li_81925015_Chao_Liu_GWCMC` | `PMC8349662` | `10.1111/cpr.13080` | Cell Prolif (2021) | **L2** | Wave-2 S3 Feeder (C10 seed) | Live scaling formula '=G5*0.7184' |
| `Wei_Li_81925015_Chao_Liu_GWCMC` | `PMC12890856` | `10.1073/pnas.2517398123` | PNAS (2026) | **L1** | Agent 2 (independently reproduced in C10 per-workbook re-audit) | 26/26 bit-exact row duplication DMA1 == PSH1 in sd01.xlsx (both Wei Li & Chao Liu corresponding authors, funded by 81925015) |
| `Wen_Liu_82125028` | `PMC10477896` | `10.1002/advs.202206663` | Advanced Science (2023) | **L1** | Wave-2 S3 Feeder (C10 seed) | 106/106 verbatim repressed-as-induced sheet duplication |
| `Wen_Liu_82125028` | `PMC10233356` | `10.1158/1078-0432.ccr-22-3836` | Clin Cancer Res (2023) | **L1** | Agent 3 (cross-modal seed; 2 Excel workbooks audited CLEAN in C10) | OASL -> OAS1 nucleotide primer mismatch |
| `Hongjie_Yao_31925009_HandOff_C12` | `PMC11099042` | `10.1038/s44318-024-00086-5` | EMBO J (2024) | **L1** | Wave-2 S3 Feeder (handed off to Cluster C12) | 4-gene 16-digit bit-exact DESeq2 overwrite |
| `Hongjie_Yao_31925009_HandOff_C12` | `PMC13179957` | `10.1038/s41392-026-02696-3` | STTT (2026) | **L1** | Agent 14 / Cluster C12 escalation (raw xlsx also archived in C10) | 158/233 keyboard runs + 7/7 symmetric ±0.011 OD triplicates (P < 10^-590) |

---

## 5. 零误报（0 FP）人工剔除审计追踪日志

以下自动初筛信号经逐格 `openpyxl` / OOXML 公式与生物学语境人工核查后均判定为良性/技术伪阳，已严格排除出异常名单并归入洁净分母：

| 论文 ID | 所属池 | 自动初筛信号 | 核查结论 | 排除依据 |
|---|---|---|---|---|
| `PMC13842929` | `Wei_Li_81925015` | v1.1 self-match + 80 SEQ6 hits on 47.0123454189358 | `DISMISSED_BENIGN` | Duplicate filename self-comparison fixed (0 real hits); 47.0123454 is a single DESeq2 library-size-normalized count repeated for equal integer raw counts. |
| `PMC13711846` | `Wei_Li_81925015` | SPEM3-KI vs WT 4-col exact + 5 SYMDELTA in TEX50 | `DISMISSED_BENIGN` | Combined Proteome Discoverer search exports identical global Coverage%/#Peptides/#Unique/#PSM across sheets for the same protein; TEX50 col17 is literally Mean(col15, col16). |
| `PMC12203921` | `Wei_Li_81925015` | 646 v1.1 integer peptide count + CCDC13 IP col H offset | `DISMISSED_BENIGN` | Small integer peptide counts {1..8} and sorted descending Intensity column with ~1-unit spacing coincidences. |
| `PMC12890856` | `Wei_Li_81925015` | 124 SYMDELTA in sd02.xlsx (Note: sd01.xlsx DMA1==PSH1 IS confirmed Agent 2 L1) | `SD02_BENIGN_GRID` | sd02.xlsx chromosome axis coordinates are integer multiples of microscope pixel calibration 0.0306435 µm/px. |
| `PMC8900330` | `Wen_Liu_82125028` | 38 v1.1 self-matches in initial run | `DISMISSED_BUGFIX` | Same file discovered via S3 + Springer ESM; deduplicated per-workbook re-audit returned 0 findings. |
| `PMC13068320` | `Wen_Liu_82125028` | KSEA PAK6==PAK5 + Fig1/Fig4 clinical cohort overlap | `DISMISSED_BENIGN` | PAK5/PAK6 paralogs share identical 13 annotated substrates in KSEA database; Fig 1 and Fig 4 plot the same ESCC patient cohort. |
| `PMC8368010` | `Wen_Liu_82125028` | Chinese cause-of-death comments + 66 SYMDELTA in 9,178-row KYSE150 proteomics + MOESM4 subset overlap | `DISMISSED_BENIGN` | Clinical follow-up notes are benign metadata; 66/27,500 3-decimal midpoint ties is below null expectation (~275); Esophagus-specific sheet is a subset of DE proteins sheet. |
| `PMC10924007` | `Wen_Liu_82125028` | edgeR exact logFC/logCPM/PValue ties in MOESM7 | `DISMISSED_BENIGN` | Ultra-low expression genes (logCPM = -0.81 / -1.79) with identical small integer raw read counts deterministically yield identical edgeR outputs. |
| `PMC7253463 / PMC8097366 / PMC7987947 / PMC7069091 / PMC9904288` | `Wen_Liu_82125028` | Copy+jitter / GO shared 2-gene term / nested methylome sheets / CPTAC matched sample counts | `DISMISSED_BENIGN` | Manually inspected in openpyxl: genuine biological differences, deterministic GO gene-set ties, nested subsets, or matched cohort denominators. |
| `PMID40312493 (MOESM11 Fig 5f & MOESM22 EDF 7d)` | `Wen_Liu_82125028` | Fig 5f IL2 -0.14 offset crossing group boundary; EDF 7d linear ratio | `DISMISSED_SUBITEMS` | Fig 5f F8:I8 crosses Control/PILRAKD boundary (2-decimal coincidence); EDF 7d is integer mouse body weight normalized to Day 0 (19.3g / 18.3g). Strictly excluded while retaining ironclad Fig 3c, Fig 4e/4f, Fig 6m, Fig 7f L1 hits. |
| `PMC13478280` | `GWCMC_Ring2 (Wang Q lab, unrelated to Wei Li/Chao Liu)` | Fig 1 vs Fig 5 exact Oil/PTC/dPTC columns | `DISMISSED_SHARED_CTRL` | Unrelated GWCMC toxicology group reusing baseline Oil/PTC/dPTC control cohort in Melatonin rescue panel (minor Fig 5C/5D label swap noted). |

---

## 6. 洁净已审计论文清单（Clean Denominator Audit Trail）

- **`Wei Li / Chao Liu` 洁净论文（13 篇）**：`PMC13711846`, `PMC13842929`, `PMID43020869`, `PMC12203921`, `PMC11670705`, `PMID36723795`, `PMC5286393`, `PMC8047140`, `PMC8065176`, `PMC8465997`, `PMC7314539`, `PMID31040401`, `PMC5634783`。
- **`GWCMC Ring-2` 其他生殖组洁净论文（1 篇）**：`PMC13478280` (*Commun Biol* 2026，王强课题组，Fig 1/Fig 5 共享基础对照组)。
- **`Wen Liu` 洁净论文（23 篇）**：`PMC12920621`, `PMC13068320`, `PMC13187174`, `PMC13287748`, `PMC11874584`, `PMC11907456`, `PMC10924007`, `PMC10183818`, `PMC9904288`, `PMC8821934`, `PMC8900330`, `PMC9605963`, `PMC7778588`, `PMC7987947`, `PMC8097366`, `PMC8368010`, `PMC8542969`, `PMC7069091`, `PMC7253463`, `PMC7404168`, `PMC7005251`, `PMC6208368`, `PMC5665210`。
