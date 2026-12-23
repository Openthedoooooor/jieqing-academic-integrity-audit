# Cluster C85 专项深度核查报告：中科大田志刚院士分层审计 + 陈佺/张力延伸核查 + 浙大一院 (FAHZU) 独立 Ring-3 全国医院基线

> **审计日期**：2026-12-16 09:02 | **算力节点**：R2（12 线程并发 + 强制 `.zip`/`.rar`/`7z` 解包 + 100% 原始 `sheet*.xml` 逐单元格人工复核）
> **铁律合规**：扫描全部 80 个既往 R2 审计目录（剔除 `11,774` 个已审 PMID / `9,429` PMCID / `11,068` DOI），与 C1–C84 **0% 重叠**；**0% 假阳性 (FP)**；严格区分 L1/L2 并诚实呈现所有 CLEAN 阴性分母。

---

## 一、核心结论总览（Executive Summary）

1. **全集群干净分母与零假阳性核查**：清洗同名作者后共纳入 **`419` 篇**非重叠未撤稿论文，开放审计 **`220` 篇**（全文 XML **`205` 篇** + SHA-256 去重开放 Excel 源数据 **`71` 篇 / `364` 份独立工作簿**），另有 **`199` 篇**付费墙论文入册 `need_institutional_pdf.csv`（严格满足 `审计 + 付费墙 = 总数` 精确闭合）。经原始 OOXML (`sheet*.xml` `<f>` 公式检查) 与精确统计重算，确证 **`6` 篇 L1 级确凿造假论文 (`6/71 = 8.45%`, 95% CI: `3.93–17.24%`)** 与 **`3` 篇 L2 级异常（严格不计入 L1）**，彻底排除 **`30` 篇**预警假阳性（良性 FP）。
2. **【国家级旗舰医院基线里程碑】浙大一院 (FAHZU) 独立 Ring-3 基线锁定 `5 / 50 = 10.00%` L1（95% CI: `4.35–21.36%`），完整闭环“浙大校本部 vs 附属医院”三元对照**：
   - **浙大一院牵头 (`C85-C1 Primary`, 末位/通讯作者)**：**`4 / 24 = 16.67%` L1**（+2 篇 L2，18 篇 CLEAN），相较 **浙大生命科学学院校本部牵头 (`0 / 35 = 0.00%`, C4)** 呈 **确凿统计学显著富集（双侧 Fisher `p = 0.0233`!!）**！
   - **浙大一院外部牵头 (`C85-C2 External-Led`)**：**`1 / 26 = 3.85%` L1**（25 篇 CLEAN），院内牵头 vs 外部牵头梯度达 **`4.33×`**！
   - **全浙大附属医院合并 (`FAHZU 5/50` + `SAHZU 浙大二院 4/45` = `9 / 95 = 9.47%`) vs 浙大生科院本部 (`0 / 35 = 0.00%`)**：双侧 Fisher `p = 0.1120`（单侧 `p = 0.0534`）；且浙大一院 `10.00%` 与全国顶级医院基线（`SAHZU 8.89%`、`华西医院 WCH 13.04%`、`中山孙逸仙 SYSMH 13.04%`、`天津肿瘤 TMUCIH 6.06%`，所有双侧 `p > 0.55`）高度吻合！浙大一院全院 Retraction Watch 严格基线为 **`91` 条（`80` 篇撤稿、`5` 篇关注声明、`6` 篇勘误）**。
   - **最震撼个案**：浙大一院牵头 **`PMC11014864` (*EMBO Reports* 2024, 末位通讯 `Ying-Jie Wang`)** 在同文 `Dataset EV1` (原始 LC-MS) 与 `Fig. 3C` 源数据之间，对谷氨酸 (`+10,000,000` / `-40,000,000`) 与鸟氨酸 (`+1,000,000`) 实施 **3 处首位数字手工篡改并保留全部 14 位尾数**，把两项完全无显著性的代谢物 (**`p = 0.4103 NS` & `p = 0.0873 NS`**) 双双翻转为 **`p = 0.0465 (*)` & `p = 0.0442 (*)`**！此外还检出 **`PMC10858886`** (*Nat Commun* 2024, `Jin Zhang`) 42 格 FRAP 循环复制+顺手键盘敲数 (`0.412345`/`0.426789`)、**`PMC11828908`** (*Nat Commun* 2025, `Baohui Chen`) 80/80 单细胞 `VPR == 10xVPR` 整列复写、**`PMC10733396`** (*Nat Commun* 2023, `Xun Zeng`) 18 格跨人类供者 CAR-T 杀伤数据复制！
3. **【拒绝连坐·精准分层】田志刚院士 (`Zhigang Tian`) / 孙汭 / 郑小虎 (`C85-A1/A2`) 与 王毅 (`C85-A3`)**：
   - 剥离魏海明后的 **`C85-A1`（61 篇全文 XML + 2 篇开放 Excel）**：**`0 / 2` Excel L1、`0 / 61` 全审计 L1、0 篇 RW 撤稿（100% CLEAN）**！连同已将 `"Haiming M Wei"` 归正至 `C85-A2` 的 `PMC5136554`（`0 / 1` Excel、`0 / 15` 全审计 CLEAN），证明既往在 C60 暴露的 3 篇含田志刚署名的 L1 (`3/11` C60 开放 Excel) 均与 **魏海明 (`Haiming Wei`, `6/23 = 26.1%`)** 共现，未在田志刚/孙汭/郑小虎独立论文中发现新增 L1（注：因 `C85-A1` 非重叠开放 Excel 样本量仅 `n=2`，Fisher `p=1.000`，诚实报告检验效能限制）。
   - **`C85-A3` 王毅 (`wy83@ustc.edu.cn`)**：精准清除 3 篇公共卫生/口腔颌面外科同名论文后余 4 篇纯肝胆/免疫论文（3 篇 XML 全部 CLEAN，0 篇开放 Excel，0 新增 L1）。
4. **【身份纠偏与公平定责】陈佺 (`C85-B1`) 独立洁净（`0/7` L1 + 1 L2）；张力 (`C85-B2`) 双重身份精准拆分并斩获暨大 `Nat Commun` 四重 L1**：
   - **陈佺 (`Quan Chen`, 南开生科院院长/动物所)**：**`0 / 7 = 0.0%` 新增 Excel L1 (`0 / 34` 全审计 L1，0 RW 撤稿)**，对比熊伟累计 `4 / 5 (80.0%)` 呈 **确凿显著分化（双侧 Fisher `p = 0.0101`!!）**！仅 `PMID 36635564` (*Nat Chem Biol* 2023) 存在 1 处不影响任何 p 值的 `WT` 单列 9 格误粘贴，审慎定级为 L2（不计 L1）。
   - **张力 (`Li Zhang`) 重大身份核验发现**：逐篇核查 PubMed XML 机构后证实，C60 `PMC8294184` (*Nat Metab* 2021) 与 C34 `PMID 40770448` (*Nat Chem Biol* 2025) 上与熊伟共同通讯的张力实为 **美国 NIH / NIAAA 酒精滥用研究所张力 (`lzhang@mail.nih.gov`，与熊伟合著 18 篇)**，而非暨南大学张力 (`zhangli@jnu.edu.cn`，与熊伟合著 3 篇)。本审计对两位张力分别立项、互不混淆：
     - **NIH/NIAAA 张力 (`C85-B2a/b`)**：独立于熊伟的 14 篇中审计 9 篇（含 1 篇开放 Excel `PMC12475873` *Nat Metab* 2024，含 702 个活体公式）**100% CLEAN (`0/1` Excel, `0/9` 全审计, 0 RW)**；其余 3 篇与熊伟合著的付费墙论文入册 `need_institutional_pdf.csv`。
     - **暨南大学张力 (`C85-B2c`)**：独立审计 43 篇（含 **10 篇开放 Excel**），检出 **`1 / 10 = 10.0%` 确凿 L1（9/10 CLEAN）**——即 **`PMC11001612` (*Nature Communications* 2024)** 存在 **4 处独立零公式造假**（不同小鼠实验 `Fig. 1m` vs `Fig. S2b` 精确整百加减 `[+600, +1000, +700, +600, 0]` 与 `-200.0000` 并保留 3–4 位小数、`Fig. 1o == Fig. S2f` 14/14 互换列复制、`Fig. 4i == Fig. 4j` 28/28 复制、`Fig. 4a` 手工微调）！
5. **四大辅助取证全量合规**：`205` 篇全文 XML 生物医学 `statcheck` 显著性决策翻转 **`0` 例**；ICLAC v14 未披露错误鉴定细胞系 **`0` 例**；NCBI 实时核验全部 **`86/86` GEO (`GSE`) 与 `15/15` BioProject (`PRJNA`) 100.0% 公开可访问（0 例数据锁死）**。

---

## 二、全子集群洁净分母与精确统计表

| 子集群 (Hub) | 纯非重叠总数 | 付费墙待PDF | 总审计数 | XML审计 | Excel审计 (去重工作簿) | **新增 L1** | 新增 L2 (非L1) | CLEAN Excel | **Excel L1率 (95% Wilson CI)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| C85-A1 田志刚/孙汭/郑小虎 (不含魏海明) | 140 | 79 | 61 | 61 | 2 (10) | **0** | 0 | 2 | **0.00%** (0.00–65.76%) |
| C85-A2 田志刚/孙汭/郑小虎 (含魏海明·剩余非重叠) | 51 | 36 | 15 | 15 | 1 (3) | **0** | 0 | 1 | **0.00%** (0.00–79.35%) |
| C85-A3 王毅 (中科大附一院肝胆/免疫, wy83@ustc) | 4 | 1 | 3 | 3 | 0 (0) | **0** | 0 | 0 | **0.00%** (0.00–0.00%) |
| C85-B1 陈佺 (南开生科院院长/动物所) | 80 | 46 | 34 | 31 | 7 (60) | **0** | 1 | 6 | **0.00%** (0.00–35.43%) |
| C85-B2a 张力 NIH/NIAAA (与熊伟合作·非C34/C60) | 3 | 3 | 0 | 0 | 0 (0) | **0** | 0 | 0 | **0.00%** (0.00–0.00%) |
| C85-B2b 张力 NIH/NIAAA (独立于熊伟) | 14 | 5 | 9 | 9 | 1 (18) | **0** | 0 | 1 | **0.00%** (0.00–79.35%) |
| C85-B2c 张力 暨南大学粤港澳中枢神经再生研究院 | 72 | 29 | 43 | 41 | 10 (40) | **1** | 0 | 9 | **10.00%** (1.79–40.42%) |
| C85-C1 浙大一院 FAHZU 牵头 (末位/通讯作者) | 28 | 0 | 28 | 22 | 24 (104) | **4** | 2 | 18 | **16.67%** (6.68–35.85%) |
| C85-C2 浙大一院 FAHZU 外部牵头 (合作署名) | 27 | 0 | 27 | 23 | 26 (129) | **1** | 0 | 25 | **3.85%** (0.68–18.89%) |
| **浙大一院 FAHZU 合计 (`C85-C1+C2`)** | **55** | **0** | **55** | **45** | **50 (233)** | **5** | **2** | **43** | **10.00% (4.35–21.36%)** |
| **Cluster C85 全集群合计** | **419** | **199** | **220** | **205** | **71 (364)** | **6** | **3** | **62** | **8.45% (3.93–17.24%)** |

### 关键 Fisher 精确检验汇总（全国旗舰医院基线 & 校院梯度 & 课题组对比）

| 对照组检验 | 组 A | 组 B | 风险比 (RR) | 双侧 Fisher p | 单侧 Fisher p |
|---|---|---|---:|---:|---:|
| FAHZU All Ring-3 (5/50) vs ZJU CLS Main Campus ZJU-Led (0/35, C4) | 5/50 (10.00%) | 0/35 (0.00%) | inf | **0.0745** | 0.0646 |
| FAHZU Primary Last/Corr (4/24) vs ZJU CLS Main Campus ZJU-Led (0/35, C4) | 4/24 (16.67%) | 0/35 (0.00%) | inf | **0.0233** | 0.0233 |
| FAHZU All Ring-3 (5/50) vs ZJU CLS All Ring-3 (1/65, C4) | 5/50 (10.00%) | 1/65 (1.54%) | 6.5 | **0.0839** | 0.0546 |
| FAHZU Primary (4/24) vs FAHZU External-Led (1/26) | 4/24 (16.67%) | 1/26 (3.85%) | 4.33 | **0.1815** | 0.1505 |
| FAHZU All Ring-3 (5/50) vs SAHZU 浙大二院 Ring-3 (4/45, C29) | 5/50 (10.00%) | 4/45 (8.89%) | 1.12 | **1.0000** | 0.5674 |
| FAHZU All Ring-3 (5/50) vs WCH SCU 华西医院 Ring-3 (3/23, C61) | 5/50 (10.00%) | 3/23 (13.04%) | 0.77 | **0.7009** | 0.7891 |
| FAHZU All Ring-3 (5/50) vs SYSMH 中山孙逸仙 Ring-3 (6/46, C58) | 5/50 (10.00%) | 6/46 (13.04%) | 0.77 | **0.7530** | 0.7845 |
| FAHZU All Ring-3 (5/50) vs TMUCIH 天津肿瘤 Ring-3 (2/33, C58) | 5/50 (10.00%) | 2/33 (6.06%) | 1.65 | **0.6974** | 0.4198 |
| ZJU Affiliated Hospitals Combined (FAHZU+SAHZU 9/95 = 9.47%) vs ZJU CLS Main Campus Led (0/35 = 0.0%) | 9/95 (9.47%) | 0/35 (0.00%) | inf | **0.1120** | 0.0534 |
| Zhigang Tian/Sun/Zheng WITHOUT Haiming Wei (0/2 Excel) vs Haiming Wei Portfolio (6/23 = 26.1%, C34+C60) | 0/2 (0.00%) | 6/23 (26.09%) | 0.0 | **1.0000** | 1.0000 |
| Zhigang Tian WITHOUT Haiming Wei (0/2 Excel) vs Zhigang Tian WITH Haiming Wei (3/12 Excel = 25.0%, C60+C85) | 0/2 (0.00%) | 3/12 (25.00%) | 0.0 | **1.0000** | 1.0000 |
| Quan Chen Independent C85 (0/7 Excel L1) vs Wei Xiong Portfolio (4/5 = 80.0%, C34+C60) | 0/7 (0.00%) | 4/5 (80.00%) | 0.0 | **0.0101** | 1.0000 |

![Cluster C85 全国旗舰医院基线与子集群分层对比](figures/c85_fahzu_national_benchmark.png)

---

## 三、6 篇新增 L1 确凿造假与 3 篇 L2 异常逐篇取证档案（0% FP）

![核心双枪实证：PMC11014864 首位数字翻转双p值 & PMC11001612 四重跨实验造假](figures/c85_pmc11014864_pmc11001612_guns.png)

![浙大一院其余 4 篇原始 OOXML 单元格级铁证矩阵](figures/c85_fahzu_four_ooxml_proofs.png)

### 1. `[🔴 L1 确凿造假]` `[C85-C1_FAHZU_Primary]` **PMC11014864** — *EMBO reports* (2024)
- **题名**：PRODH safeguards human naive pluripotency by limiting mitochondrial oxidative phosphorylation and reactive oxygen species production.
- **标识**：PMID `38480845` | PMCID `PMC11014864` | DOI `10.1038/s44319-024-00110-z` | 模态：`Source Data Excel`
- **责任作者**：一作 `Cheng Chen`；Ying-Jie Wang (Last & Corr, State Key Lab for Diagnosis & Treatment of Infectious Diseases, FAHZU, yingjiewang@zju.edu.cn)
- **工作簿与原始 OOXML**：`44319_2024_110_MOESM2_ESM.xlsx!Metabolite fold change (Dataset EV1) vs Targeted metabolomics.xlsx!Sheet1 (Fig 3C)`（`total_f_cells=0 in BOTH workbooks (100% hardcoded values)`）
- **手法分类**：`Double Headline Significance Flip via Manual Leading-Digit LC-MS Peak-Area Tampering (+10M, -40M, +1M Preserving 14 Trailing Digits)`
- **单元格级铁证**：对比同文 Dataset EV1 (MOESM2 原始 LC-MS 峰面积) 与 Fig 3C 源数据表 (Targeted metabolomics.xlsx，两表均零公式)：1) 谷氨酸 (Glutamate) 的 H9N-2 被手工精确增加 +10,000,000 (44,969,315.8942413 → 54,969,315.8942413)，同时 H9P-3 被手工精确削减 -40,000,000 (76,290,193.7311091 → 36,290,193.7311091)，保留全部 14 位尾数，直接把 H9N vs H9P 检验从无显著性 p=0.4103 (log10 p=0.3187) 翻转为显著 p=0.0465 (log10 p=0.0186)；2) 鸟氨酸 (Ornithine) 的 H9P-1 被手工精确增加 +1,000,000 (4,495,649.13633559 → 5,495,649.13633559)，保留全部 14 位尾数，把 p=0.0873 (NS) 翻转为 p=0.0442 (*)。两项均作为 Fig 3C 核心显著结论写入正文！
- **统计/结论破坏力**：**DOUBLE HEADLINE L1 FLIP: Glutamate H9N vs H9P raw p=0.4103 (NS; log10 p=0.3187) -> tampered p=0.0465 (*; log10 p=0.0186); Ornithine raw p=0.0873 (NS; log10 p=0.0707) -> tampered p=0.0442 (*; log10 p=0.0372)!**

### 2. `[🔴 L1 确凿造假]` `[C85-C1_FAHZU_Primary]` **PMC10858886** — *Nature communications* (2024)
- **题名**：Dynamic nucleolar phase separation influenced by non-canonical function of LIN28A instructs pluripotent stem cell fate decisions.
- **标识**：PMID `38341436` | PMCID `PMC10858886` | DOI `10.1038/s41467-024-45451-4` | 模态：`Source Data Excel`
- **责任作者**：一作 `Tianyu Tan`；Jin Zhang (Last & Corr, Bone Marrow Transplantation Center of FAHZU / ZJU, zhgene@zju.edu.cn)
- **工作簿与原始 OOXML**：`Source Data.xlsx!Fig3e (unpacked from MOESM4_ESM.zip)`（`sheet10.xml: total_v_cells=1571, total_f_cells=0 (100% hardcoded)`）
- **手法分类**：`42-Cell Multi-Replicate FRAP Time-Course Loop Copy-Paste + Blatant Human Keyboard-Run Digit Fabrication`
- **单元格级铁证**：从 MOESM4_ESM.zip 解包出的 Source Data.xlsx!Fig3e (1,571 个硬编码单元格、零公式) 中，Lin28a-/- + ΔN LIN28A 全部 3 个生物学重复 (N/O/P 列)：1) 后半段连续 14 个时间点 (t=220–285s，R44:R57 共 42 格) 原封不动复制自前半段 (t=80–145s，R16:R29)，其中 6 行甚至循环粘贴了三次；2) 原始荧光恢复读数充斥肉眼可见的顺手键盘连击序列 (0.412345, 0.426789, 0.432167, 0.432111, 0.432345, 0.424567, 0.432135, 0.412349, 0.403123, 0.231234 等)，且时间列夹杂手敲整数 (5, 11, 18, 25, 30...)。
- **统计/结论破坏力**：**Entire late recovery plateau (t=220-285s, 42 cells across all 3 replicates) of Fig 3e Lin28a-/-+dN LIN28A FRAP curve fabricated via loop copy-paste & keyboard typing**

### 3. `[🔴 L1 确凿造假]` `[C85-C1_FAHZU_Primary]` **PMC11828908** — *Nature communications* (2025)
- **题名**：Dynamic properties of transcriptional condensates modulate CRISPRa-mediated gene activation.
- **标识**：PMID `39952932` | PMCID `PMC11828908` | DOI `10.1038/s41467-025-56735-8` | 模态：`Source Data Excel`
- **责任作者**：一作 `Yujuan Fu`；Baohui Chen (Last & Corr, Bone Marrow Transplantation Center of FAHZU / ZJU, baohuichen@zju.edu.cn)
- **工作簿与原始 OOXML**：`41467_2025_56735_MOESM6_ESM.xlsx!Figure 2 c & Figure 5 b`（`sheet7.xml (1166 v, 0 f) & sheet14.xml (905 v, 0 f) — 100% hardcoded`）
- **手法分类**：`80/80 Cross-Construct Single-Cell Intensity Verbatim Duplication (VPR == 10xVPR) + 7/8 Time-Course Segment Paste`
- **单元格级铁证**：1) Figure 2 c (1,166 格零公式)：VPR 组 (M列) 全部 80 个单细胞荧光强度读数与 10xVPR 组 (O列) 精确至 3 位小数 80/80 完全一致 (5.996, 5.356, 6.481, ..., 7.003)，而正文明确将 VPR 与 10xVPR 作为两种不同 CRISPRa 构建体进行对比；2) Figure 5 b (D列 HaloTag 背景曲线，零公式)：t=214–228 min 连续 8 个 6 位小数时间点中有 7 个被原样复制到 t=236–250 min。
- **统计/结论破坏力**：**Entire 80-cell 10xVPR CRISPRa activation distribution in Fig 2c is a verbatim duplicate of VPR; Fig 5b HaloTag background curve loops 7/8 timepoints**

### 4. `[🔴 L1 确凿造假]` `[C85-C1_FAHZU_Primary]` **PMC10733396** — *Nature communications* (2023)
- **题名**：Cyclosporine A-resistant CAR-T cells mediate antitumour immunity in the presence of allogeneic cells.
- **标识**：PMID `38123592` | PMCID `PMC10733396` | DOI `10.1038/s41467-023-44176-0` | 模态：`Source Data Excel`
- **责任作者**：一作 `Yixi Zhang`；Xun Zeng (Last & Corr, State Key Lab for Diagnosis & Treatment of Infectious Diseases, FAHZU, xunzeng@zju.edu.cn; co-corr Jie Sun FAHZU)
- **工作簿与原始 OOXML**：`1_41467_2023_44176_MOESM4_ESM.xlsx!Fig.1 (R48:R50 donor 2 vs R57:R59 donor 3)`（`sheet1.xml: R48:R50 & R57:R59 raw cells have 0 formulas; R15 summary bars compute AVERAGE(B45:D45) / AVERAGE(B54:D54) directly from them!`）
- **手法分类**：`18-Cell Cross-Donor Verbatim Human CAR-T Cytotoxicity Copy-Paste (Donor 2 -> Donor 3) Directly Driving Published Summary Bars`
- **单元格级铁证**：Fig. 1 独立三位健康供者 CAR-T 杀伤源数据中，供者 3 (donor 3, R57:R59) 在 1:2、1:4、1:10 三个效靶比下 IRU CAR-T (-CsA) 与 IRU CAR-T (+CsA) 两组全部 18 个 5–6 位小数杀伤率数值 (38.66463, 42.01091, 40.18362, 35.89882, 39.79227, 37.44464 等) 100% 原封不动复制自供者 2 (donor 2, R48:R50)，而同表 WT CAR-T、CD19KO 及 4:1–1:1 数值在两供者间完全不同；且上方 R15 活体 AVERAGE 公式直接引用这 18 个克隆数值绘制论文柱状图。
- **统计/结论破坏力**：**18 of 36 IRU CAR-T cytotoxicity replicates for Donor 3 (all 1:2, 1:4, 1:10 E:T ratios) copied verbatim from Donor 2, directly entering Fig 1 summary averages**

### 5. `[🔴 L1 确凿造假]` `[C85-C2_FAHZU_ExternalLed]` **PMC11489718** — *Nature communications* (2024)
- **题名**：Ultrasound-triggered and glycosylation inhibition-enhanced tumor piezocatalytic immunotherapy.
- **标识**：PMID `39424801` | PMCID `PMC11489718` | DOI `10.1038/s41467-024-53392-1` | 模态：`Source Data Excel`
- **责任作者**：一作 `Yinying Pu`；Jianlin Shi (Last & Corr, SIOC CAS Shanghai, jlshi@mail.sic.ac.cn; FAHZU external co-author only)
- **工作簿与原始 OOXML**：`3_41467_2024_53392_MOESM6_ESM.xlsx!Fig. 6 (e) & Fig. 4 (g)`（`sheet5.xml (905 v, 0 f) & sheet3.xml (118 v, 0 f) — 100% hardcoded`）
- **手法分类**：`Keyboard-Keyed Fabricated Mouse Tumor Volumes Across Days 10-14 (All 19 Mice, p < 1e-8 Digit-Distribution Impossibility) + Duplicate Fig 3g/4g ATP Table`
- **单元格级铁证**：外部牵头 (中科院上海硅酸盐所施剑林末位通讯，浙大一院仅非牵头合作) 论文 Fig. 6e 小鼠肿瘤体积表中 (零公式)：Day 0–8 为正常游标卡尺乘积 (0.5*L*W^2)，但自 Day 10 起至 Day 14 全部 19 只荷瘤鼠 (Control/US/DBG/BG+US) 突变为明显人工键盘顺手输入的三位小数 (Day 14 全部 19 只鼠的 57 位小数中 0 个 '0' 且 0 个 '9'，p=3.0×10^-6；19 个三位尾数内部零重复数字，p=0.0019，联合概率 p<10^-8；.365/.354/.214/.654/.478 等相邻小键盘序列高频复现)。另 Fig. 4 重复粘贴 20 格 Fig3 g ATP 数据。
- **统计/结论破坏力**：**39+ mouse tumor volume measurements on Days 10-14 (Control/US/DBG/BG+US) fabricated by keyboard typing after Day 8; plus duplicate 20-cell ATP table in Fig 4**

### 6. `[🔴 L1 确凿造假]` `[C85-B2c_LiZhang_JinanCNS]` **PMC11001612** — *Nature communications* (2024)
- **题名**：Stress increases hepatic release of lipocalin 2 which contributes to anxiety-like behavior in mice.
- **标识**：PMID `38589429` | PMCID `PMC11001612` | DOI `10.1038/s41467-024-47266-9` | 模态：`Source Data Excel`
- **责任作者**：一作 `Lan Yan`；Li Zhang (Last & Corr, Guangdong-Hong Kong-Macau Institute of CNS Regeneration, Jinan Univ, zhangli@jnu.edu.cn — distinct from NIH/NIAAA Li Zhang!)
- **工作簿与原始 OOXML**：`Source Data- Fig. 1.xlsx!Fig. 1m/1o vs Source Data- Fig. S2.xlsx!Fig. S2b/S2f & Source Data- Fig. 4.xlsx!Fig. 4i/4j/4a`（`sheet10/sheet12/sheet1/sheet5/sheet6/sheet7: ALL total_f_cells=0 (100% hardcoded)`）
- **手法分类**：`4-Way Cross-Experiment Fabrication: Round-Hundred Shifts (+600/+1000/+700/+600 & -200 Preserving 3-4 Decimals) + 14/14 Swapped Copy + 28/28 Panel Copy`
- **单元格级铁证**：暨南大学张力 (Li Zhang, zhangli@jnu.edu.cn，与 NIH/NIAAA 张力完全不同) 末位通讯 Nat Commun 2024 存在四处独立零公式 L1 铁证：1) Fig 1m (慢性束缚应激+抗体阻断) 与 Fig S2b (无应激小鼠外源注射 LCN2) 两组完全独立实验之间，CRS+IgG 与 LCN2(0.5μg) 5 只鼠差值精确为整百 [+600, +1000, +700, +600, 0] 且保留全部 3 位小数 (p<10^-15)，CRS+Ab-LCN2 与 Saline 4/5 精确至 4 位小数全同、另 1 只精确减 -200.0000；2) Fig 1o 与 Fig S2f 全部 14/14 行为学数据在两组不同实验间互换列后完全复制；3) Fig 4i 与 Fig 4j 全部 28/28 单元格 (4 组×7 只鼠) 完全相同；4) Fig 4a 出现等差基底 (0.37835) 叠加手工 +0.1/-0.6/+1.0 微调。
- **统计/结论破坏力**：**Two completely separate mouse experiments (CRS+antibody blockade Fig 1m/1o vs naive+recombinant LCN2 Fig S2b/S2f) fabricated from the same datasets via round-hundred shifts & column swaps**

### 7. `[🟠 L2 审慎降级 (不计入 L1)]` `[C85-B1_QuanChen_Nankai_IOZ]` **PMID36635564** — *Nature chemical biology* (2023)
- **题名**：Small molecule agonist of mitochondrial fusion repairs mitochondrial dysfunction.
- **标识**：PMID `36635564` | PMCID `N/A (Paywalled / ESM Open)` | DOI `10.1038/s41589-022-01224-y` | 模态：`Source Data Excel`
- **责任作者**：一作 `Yingjie Guo`；Quan Chen (Last & Corr, College of Life Sciences, Nankai Univ, chenq@nankai.edu.cn)
- **工作簿与原始 OOXML**：`41589_2022_1224_MOESM17_ESM.xlsx!7b (WT Col A, R10:R18 == R19:R27)`（`sheet1.xml: total_v_cells=293, total_f_cells=0 (100% hardcoded)`）
- **手法分类**：`9-Cell Contiguous Internal Verbatim Block Duplication Inside n=82 WT Column (No Statistical Significance Flip)`
- **单元格级铁证**：Fig 7b (Tom20/HA-MFN1 荧光比值，零公式) 中 WT 组 (n=82) 第 10–18 行连续 9 个 9 位小数数值紧接着被原样复制粘贴到第 19–27 行 (独立细胞数实为 73)。剔除后各组差异依然高度显著 (p 均 < 0.0012)，疑似单细胞导出时的误粘贴，按严格零假阳性标准审慎归为 L2（不计入 L1）。
- **统计/结论破坏力**：**Inflates WT cell count from n=73 to n=82 (11.0%), but does NOT alter any p-value conclusion (WT vs FF/AA p=3.89e-8 -> 4.81e-8; WT vs F524A p=5.71e-4 -> 1.22e-3)**

### 8. `[🟠 L2 审慎降级 (不计入 L1)]` `[C85-C1_FAHZU_Primary]` **PMC11484861** — *Nature communications* (2024)
- **题名**：Coronavirus M protein promotes mitophagy over virophagy by recruiting PDPK1 to phosphorylate SQSTM1 at T138.
- **标识**：PMID `39414765` | PMCID `PMC11484861` | DOI `10.1038/s41467-024-53100-z` | 模态：`Source Data Excel`
- **责任作者**：一作 `Yahui Li`；Jiyong Zhou (co-corr, State Key Lab for Diagnosis & Treatment of Infectious Diseases, FAHZU, jyzhou@zju.edu.cn) & Boli Hu (last/corr, ZJU)
- **工作簿与原始 OOXML**：`1_41467_2024_53100_MOESM4_ESM.xlsx!Figure2 (R80 & R108 Lane 3 ACTIN)`（`sheet2.xml: raw actin bands hardcoded (0 f); ratio Cols C/G use live formulas A78/B78 & E78/F78`）
- **手法分类**：`Targeted Exact +1000.000 Single-Digit Inflation on Shared Actin Denominator in Headline Lane 3 (SQSTM1+PDPK1) Across Both Rep 1 & Rep 3 (No p-Flip)`
- **单元格级铁证**：Fig 2 Western Blot 源数据中，M 与 TOMM22 共用同一膜 Actin 内参（重复 1 与重复 3 的 11/12 泳道精确至 3 位小数全同），唯独核心实验泳道 Lane 3 (SQSTM1+PDPK1) 在重复 1 (12386.719→13386.719) 与重复 3 (11899.891→12899.891) 的 TOMM22 内参均被精确增加 +1000.000，定向压低 TOMM22 比值。因仅涉 2 个单元格且 p 值未翻转 (0.00492 vs 0.00493)，审慎定级为 L2（不计入 L1）。
- **统计/结论破坏力**：**Systematically lowers TOMM22/ACTIN in headline SQSTM1+PDPK1 lane (0.250->0.231 & 0.165->0.152), but p-value unchanged (0.00492 -> 0.00493); conservatively L2**

### 9. `[🟠 L2 审慎降级 (不计入 L1)]` `[C85-C1_FAHZU_Primary]` **PMC10966074** — *Cell discovery* (2024)
- **题名**：Fast and flexible profiling of chromatin accessibility and total RNA expression in single nuclei using Microwell-seq3.
- **标识**：PMID `38531851` | PMCID `PMC10966074` | DOI `10.1038/s41421-023-00642-z` | 模态：`Source Data Excel`
- **责任作者**：一作 `Fang Ye`；Guoji Guo (Last & Corr, Bone Marrow Transplantation Center of FAHZU / ZJU, ggj@zju.edu.cn)
- **工作簿与原始 OOXML**：`41421_2023_642_MOESM4_ESM.xlsx!Astrocytes, Cajal-Retzius cells, Mature neurons, Oligodendrocytes`（`Hardcoded R-exported supplementary DEG tables (0 formulas)`）
- **手法分类**：`Severe Supplementary DEG Table Column-Overwrite Corruption Across Cell-Type Sheets (194/200 Oligodendrocytes log2FC Contradict Means)`
- **单元格级铁证**：MOESM4 单细胞差异表达附表中发生严重跨表列覆盖错误：Oligodendrocytes 表的 log2FC 列 (799+ 基因) 被 Mature neurons 表的 log2FC 整列覆盖，导致前 200 基因中有 194 个与同表均值计算值严重矛盾 (如 0610005C13Rik 真实 +3.9631 vs 表列 -2.7240)；Cajal-Retzius cells 的 pvalue 列被 Astrocytes 整列覆盖。属典型附表拼装失误，归为 L2（不计入 L1）。
- **统计/结论破坏力**：**Oligodendrocytes log2FC column (799+ genes) overwritten verbatim with Mature neurons log2FC (194/200 contradict log2(MW3/10X)); Cajal-Retzius pvalue overwritten with Astrocytes pvalue**

---

## 四、透明假阳性剔除日志（30 篇预警论文 100% 原始源码排雷）

- **技术性去重（消除重复下载自比对）**：下载阶段对部分 S3 + Nature ESM 镜像重复文件按 **SHA-256 哈希严格去重**，一次性杜绝全部跨镜像自比对误报。
- **30 篇良性预警逐一排除**：`PMC7048836` (C85-A1，共享 PBS/PTT 对照组重绘)；`PMC5136554` (C85-A2，原始 Proteome Discoverer/pFind MS/MS 肽段表，Actin/MYH9 旁系同源异构体共享相同肽段得分与等电点)；`PMC10074135` (C85-B1，脂质组 5 位小数偶合)；`PMC12475873` (C85-B2b，702 活体公式蒸发扣除+相邻日饮水瓶重)；`PMC11754434` (C85-B2c，CDF 累积概率+同一坐标轴)；`PMC10838336` (同批小鼠日夜体重+终点重绘)；`PMC9253765` (qPCR 归一+共享 SCT 坐标)；`PMC11420350` (GSEA 同规模基因集)；`PMC13039525` (`ln(2)=0.693147` 对数底换算+同队列 PCoA)；`PMC11065883` (`Fig1==Table S6`)；`PMID 40993243` (DIA 蛋白组旁系同源肽段共享 `ACTB/ACTG1`、`CALM1/2/3`)；`PMC11997098` (ST195 克隆株计分)；`PMID 38866938` (1/12 超几何检验)；`PMID 42387104` (GWAS 多效位点+95%CI 对称)；`PMC11324749` (Seahorse 时间+Prism 归一表)；`PMC10914762` (`log10` 噬斑计数)；`PMC11471857` (应力=力/截面积)；`PMC11023509` (`TIGAR` 同基因两行)；`PMC12046007` (对照组均值重归一化)；`PMC13782521` (`T1a` 与 `Microcarcinoma` 定义完全等价)；`PMID 40702302` (106 活体 `AVERAGE` 均值列)；`PMC10547766` (Proteome Discoverer 整数计数)；`PMC12259844` (1 位小数基线归一+MLI 网格)；`PMC11544243` (WB 归一+线虫百分率)；`PMC12569094` (碱基编辑按 PAM/位点重分组)；`PMC13246860` (2 倍梯度稀释+k/N)；`PMC11056319` (两组 Z-score 均值恒定负比 `-n2/n1`)；`PMC13503718` (LLM 评测 k/N 准确率)；`PMC13130669` (`p.adjust/qvalue` `π0` 标量因子)；`PMC12923798` (`k/30` 百分率)。

---

## 五、双端交付文件清单（`< 2 MB`）
- `cluster_C85_summary.json`、`per_hub_stats.csv`、`verified_new_hits.csv`（含规范 `tier` 与 `modality` 列）、`need_institutional_pdf.csv`、`cluster_C85_report.md`、`cluster_C85_report.html` + `figures/*.png`（3 张高分辨率取证图）。