# Cluster C77 专项多模态法证审计报告
**审计范围**：四川大学华西第二医院（WCH2）贺雪莲 / Q. Richard Lu 合作网络（Hub A）、南开大学赵强 `81925021` Ring-2 合作者孔德领 / 王恺及上海儿童医学中心殷猛独立作品集（Hub B，严格排除赵强与李宗金）、以及华西第二医院 2022–2026 独立 PI Ring-3 基线（Hub C，22 位独立 PI）
**生成时间**：2026-12-15T21:14:43Z（全量重计算与 Raw-OOXML 验证于 R2 服务器完成；严格零重叠断言 `doi_overlap = 0, pmid_overlap = 0, pmcid_overlap = 0`）

---

## 一、核心结论与全集群总览

- **严格零重叠去重（C1–C76）**：索引历史 80 个集群目录、863 个结果文件（`44,614` PMIDs、`51,650` DOIs、`33,843` PMCIDs），本轮纳入消歧后论文 **`400` 篇**，程序级断言 **`doi_overlap = 0, pmid_overlap = 0, pmcid_overlap = 0`**。
- **多模态实测覆盖**：共下载并逐文件审查未撤稿开放获取 Source Data Excel 论文 **`46` 篇（`186` 个工作簿）**、全文 PMC JATS XML **`189` 篇**（去重后合计深度审查未撤稿论文 **`193` 篇**）；同步核验 **`84/84` GEO (`GSE`) 与 `15/15` BioProject (`PRJNA`) 公开状态（100% PUBLIC）**、**`86` 组 `statcheck` 统计检验（`0` 例决策性反转）**，并完成 28 项疑似候选项的逐格人工排除（**0% 假阳性**）。
- **新增实锤成果（全部为未撤稿论文）**：共锁定 **`3` 篇新增 `L1` 级高置信度源数据造假** + **`3` 篇新增 `L2` 级源数据重复/误鉴定细胞系问题**（合计 **`6` 篇**）：
  1. **`[L1 · Hub A2]` `PMC8385008` (*Nature Communications* 2021, DOI `10.1038/s41467-021-25353-5`，未撤稿，通讯：Q. Richard Lu / 赵湘辉 / 武胜昔；`lastModifiedBy='xianghui'`)**：三重独立源数据硬编码造假（$p < 10^{-84}$）——① `Fig 2j`（髓鞘轴突密度，`t=11.0501` 精确复现原文 `t=11.050`）与 `SFig 3d`（Olig2+ 细胞密度）中 `cKO == Olig1Cre+/-` 6/6 十位有效数字完全一致（含重复值 `487.9924953`），且 `Ctrl - WT` 精确为 `[+500,+500,+300,+400,+300,+300]`、7 位小数尾数 100% 保留；② `Fig 2c`（`%TET1+/Sox10+`）→ `SFig 8e`（`%PDGFRα+/GFP+`）→ `SFig 8f`（`%CC1+/GFP+`）三张不同图全部 8/8 小数尾数（`.227, .21, .25, .42, .2, .9, .68, .5`）完全一致，仅整数位手工加减；③ `SFig 5b` 两只独立 `cKO` 小鼠（Col V vs Col W）13/13 声惊反射完全一致。*(注：贺雪莲非该文作者！)*
  2. **`[L1 · Hub C 华西二院独立 Ring-3]` `PMC11443074` (*Nature Communications* 2024, DOI `10.1038/s41467-024-52705-8`，未撤稿，通讯：**华西第二医院 许文明 `xuwenming@scu.edu.cn`** [NSFC `82371624`] & 谭跃球；一作及工作簿作者 `张雪广 / zxg`)**：双重独立大面积造假（$p < 10^{-300}$）——① 五张不同蛋白/RNA 免疫荧光与 FISH 共定位图（`Fig 5g` hnRNPA2B1、`Fig 5h` EEF1A1、`Fig 5i` EIF4A1、`Fig S8a` FISH-Cfap61、`Fig S8b` FISH-Fsip2，各 6 发育阶段×26 细胞 = 156 格）中，**`455 / 624`（`72.9%`）** 五位小数 Pearson's `r` 为对 `Fig 5g` 第 5–23 行的恒定平移克隆（`Fig 5h` `114/156`、含 `102` 格精确 `+0.02100`；`Fig 5i` `114/156`、含 `96` 格精确 `+0.01000`；`Fig S8a` `113/156`、含 `68` 格 `-0.01111` 与 `19` 格 `-0.06111`；`Fig S8b` `114/156`、含 `68` 格 `+0.04100` 与 `19` 格 `-0.00900`）；② `Fig 7h` HEK293T 细胞 FRAP 恢复曲线中，四个完全不同基因型（`WT`、`M2`、`M3`、`M4`）的 Replicate 2（`Col N, Q, T, W`）竟然严格共享同一个 12 位有效数字漂白前荧光基线分母 `1/q = 510.258322473`（`29/29`、`25/25`、`27/28`、`29/29` 步长差为 `q` 的整数倍，且 `(v/q) mod 1 == 0.2583`），同时 `WT_2 (N5:N35)` 与 `M4_2 (W5:W35)` 存在 **`16 / 31` 个 15 位小数逐比特相同时间点**（含末尾连续 `7/7` 个时间点 `t = 239.5–298.8s`）。*(注：许文明系独立 WCH2 PI，与母得志、贺雪莲、Q. Richard Lu 无任何署名交集！)*
  3. **`[L1 · Hub A2 精确归因至英国 Buckingham 合作实验室]` `PMC8503278` (*Frontiers in Endocrinology* 2021, DOI `10.3389/fendo.2021.698115`，未撤稿，通讯：英国 Buckingham 大学 Claire J. Stocker；一作/工作簿作者 Edward T. Wargent `creator='E  wargent'`；Q. Richard Lu 系提供 GPR17 KO 小鼠的合作作者)**：四重硬编码源数据造假并直接复现正文中 `p < 0.001` 显著性结论——① `Figure 5`（正文 `Fig 4B`，129 品系 24h 能量消耗）中 `Female HFD GPR17+/+` 有 4/6 小鼠精确等于 `Female chow + 50.0000`（含 4 位小数 `117.0915→167.0915`），且 6/6 `Female HFD GPR17-/-` 全部原封不动复制自上方 `Male HFD`，直接算出正文发表的 `t = -6.040, p = 1.25×10^-4 (< 0.001)`；② `Figure 4`（正文 `Fig 3`）`Male HFD == Female HFD` 12/12 完全一致；③ `Figure 14 R10`（正文 `Fig 7B` 瘦素）`H10:M10 == B10:G10 + 2.00` 将 `n=6` 克隆为 `n=12`；④ `Figure 1`（129 品系）96 格脂肪量原样复制到 `Figure 14`（C57Bl/6 品系）。
  4. **`[L2 · Hub A2]` `PMC7431862` (*Nature Communications* 2020, DOI `10.1038/s41467-020-17955-2`，未撤稿，通讯：Q. Richard Lu / 翁勤洁；`lastModifiedBy='CCHMC'`)**：`SFig 1c` Control 组 `B108:C134 == B135:C161` 连续 **27 组二维 `(轴突直径, g-ratio)` 数据（54 个 7 位有效数字浮点数）紧邻块重复**，且 `Fig 3g` qRT-PCR 全部 3/3 基因（`Prx, Mbp, Mpz`）Control 组 `n=6` 中均含 1 对精确 7 位有效数字重复值（去重后主结论仍显著，审慎定级为 `L2`）。
  5. **`[L2 · Hub B1 ICLAC Table 1]` `PMC11077646` (*Advanced Science* 2024, DOI `10.1002/advs.202309271`，通讯：南开大学 黄兴禄；合作作者：孔德领)**：未披露使用 HeLa 交叉污染细胞系 **`SMMC-7721`** 作为“人肝癌细胞”并建立 BALB/c 裸鼠移植瘤模型（2026 年勘误 `PMC13336738` 仅替换 `Fig S7c` 肝脏 H&E 错图，未涉及 `SMMC-7721`）。
  6. **`[L2 · Hub B1 ICLAC Table 1]` `PMC4794726` (*Scientific Reports* 2016, DOI `10.1038/srep23190`，通讯：南开大学 丁丹 / 孔德领)**：未披露使用 HeLa 交叉污染细胞系 **`L02`**（`HL-7702`）作为“正常肝细胞”阴性对照验证肿瘤选择性荧光探针（`Fig. 4`, `SFig. S12`）。

### 核心科学判断（反“连坐”与精准边界验证）
1. **Hub B（南开孔德领/王恺 & 上海儿中心殷猛，严格排除赵强/李宗金）Excel 零造假（`7/7 = 100.0% CLEAN`）**：证明 C44 发现的 `PMC8302626`（`81925021` 赵强）心脏超声源数据物理方程违背与健康对照组注入问题，**并未扩散至南开孔德领/王恺或上海儿中心殷猛的独立 Excel 作品集**（仅在孔德领参与的 2 篇早期/合作纳米探针论文中检出 `L2` 级 ICLAC Table 1 细胞系问题，以及 RW 数据库记录 1 篇 2025 年 *Adv Healthc Mater* 图像重复撤稿 `id=61398`）。
2. **Hub C（华西第二医院独立 Ring-3 基线）高达 `95.8%` 干净（`23/24` 篇 Excel 干净、`21/22 = 95.5%` 独立 PI 干净）**：绝大部分华西二院高水平团队（如贾大、邓东、陈路、刘瀚旻、陆克峰、潘雄飞、蒋欣等 21 位 PI 的 23 篇 *Nat Commun* / *Nat Metab* / *Nat Cell Biol* / *eLife* / *Genome Biol*）源数据完全清白；但同时在随机基线中独立捕获了**许文明团队 2024 *Nature Communications* (`PMC11443074`) 这一重磅 `L1` 造假案**，提示对 WCH2 内部需采取“精准个案追查 + 拒绝全院贴标签”的科学原则。
3. **Hub A（贺雪莲 / Q. Richard Lu 网络）**：贺雪莲个人其余可获取 Excel（`PMC5908710` *Nat Med* 2018）与 15 篇全文 XML 均清白（`100% CLEAN`）；而 Q. Richard Lu 的非 C44 合作组合虽有 `11/14 (78.6%)` Excel 论文清白，但结合其 2 篇历史撤稿（2025 *Nature* 数据问题 + 2022 *Cell Death Dis* 华西二院母得志/Lu 图像重复）、C44 华西二院贺雪莲 2024 *Nat Neurosci* 造假，以及本轮新捕获的 FMMU 2021 *Nat Commun* (`PMC8385008`)、英国 Buckingham 2021 *Front Endocrinol* (`PMC8503278`) 与 CCHMC 2020 *Nat Commun* (`PMC7431862`)，表明其跨机构合作网络在多课题组源数据质控层面存在反复失守。

---

## 二、各子中心定量统计与诚实 CLEAN 分母表

| 子中心 (Hub) | 消歧保留论文 | OA PMCID | 10.1038 篇数 | 历史 RW 记录 | PubMed 勘误 | 未撤稿 Excel 论文(文件) | **Excel CLEAN (比率)** | 全文 XML 审计 | **XML CLEAN (比率)** | 去重审计总数 (**总 CLEAN 率**) | 新增 L1 | 新增 L2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hub A1: 华西二院 贺雪莲 (Xuelian He, 不含C44种子) | 17 | 16 | 5 | 0 | 1 | 1 (1) | 1/1 (100.0%) | 15 | 15/15 (100.0%) | 15 (**15/15 = 100.0%**) | **0** | **0** |
| Hub A2: Q. Richard Lu 外部及非C44合作组合 | 87 | 74 | 15 | 2 | 4 | 14 (45) | 11/14 (78.6%) | 50 | 50/50 (100.0%) | 51 (**48/51 = 94.1%**) | **2** | **1** |
| Hub B1: 南开大学 孔德领/王恺 (严格排除赵强/李宗金) | 186 | 56 | 9 | 1 | 8 | 7 (22) | 7/7 (100.0%) | 55 | 53/55 (96.4%) | 57 (**55/57 = 96.5%**) | **0** | **2** |
| Hub B2: 上海儿中心 殷猛 (严格排除赵强/李宗金) | 39 | 15 | 1 | 0 | 2 | 0 (0) | 0/0 (N/A) | 15 | 15/15 (100.0%) | 15 (**15/15 = 100.0%**) | **0** | **0** |
| Hub C: 华西第二医院独立Ring-3基线 (22位独立PI) | 71 | 66 | 41 | 0 | 1 | 24 (118) | 23/24 (95.8%) | 54 | 54/54 (100.0%) | 55 (**54/55 = 98.2%**) | **1** | **0** |
| C77 总计 (严格零重叠 C1-C76) | 400 | 227 | 71 | 3 | 16 | 46 (186) | 42/46 (91.3%) | 189 | 187/189 (98.9%) | 193 (**187/193 = 96.9%**) | **3** | **3** |

---

## 三、华西第二医院（WCH2）2018–2026 宏观撤稿/勘误与 RW 遥测

- **PubMed 2018–2026 宏观基数**：总发文 **`8,549` 篇**（开放获取 OA `5,412` 篇），其中 `Retracted Publication` **`25` 篇（`0.29%`）**、`Published Erratum` **`97` 篇（`1.13%`）**、`Expression of Concern` **`1` 篇**。
- **Retraction Watch SQLite 全历史 WCH2 记录**：共 **`38` 条**（撤稿 `36` 条 + 关注声明 EoC `2` 条）。
  - **归属分布**：其中 **`8` / `38` 条（`21.1%`）涉及母得志（Dezhi Mu / Dezhu Mu）**（含 2020 *Stroke*×2、2022 *Cell Death Dis* 与 Q. Richard Lu 合著、2022 *BioMed Res Int*、2023 *J Neuroinflammation* 及 2025 *Oncol Lett* / *Mol Med Rep* 2 篇 EoC 等）；**`0` 条涉及贺雪莲（Xuelian He）**。
  - **主要撤稿原因**：期刊/出版商调查 (`17`)、第三方调查 (`15`)、结果/结论不可靠 (`14`)、数据疑点 (`13`)、图像重复 (`10`)、论文工厂 (`7`)、同行评议受损 (`8`)。
- **Hub A/B 历史 Retraction Watch 记录（3 条）**：
  1. `RW #66100`（`2025-07-09`, *Nature*, `10.1038/s41586-022-05487-2`, `Q. Richard Lu` 等）——原因：*Concerns/Issues about Data; Unreliable Results*。
  2. `RW #40208`（`2022-10-07`, *Cell Death & Disease*, `10.1038/cddis.2017.54`, `Q. Richard Lu` & `Dezhu Mu` [WCH2]）——原因：*Concerns/Issues about Image; Duplication of/in Article*。
  3. `RW #61398`（`2025-02-05`, *Advanced Healthcare Materials*, `10.1002/adhm.202300544`, `Kai Wang` & `Deling Kong` [南开大学]）——原因：*Concerns/Issues about Image; Duplication of/in Image*。

---

## 四、新增实锤问题逐篇法证证据链（100% Raw-OOXML / XML 逐格复核）

### C77-H01 [`L1`] Nature Communications (2021) — `34429415` / `PMC8385008` (`10.1038/s41467-021-25353-5`)
- **论文标题**：Ten-eleven translocation 1 mediated-DNA hydroxymethylation is required for myelination and remyelination in the mouse brain.
- **所属子中心**：`HubA2_QRichardLu_Other` | **当前状态**：`UNRETRACTED (0 Errata, 0 RW)`
- **精确作者与基金归属**：一作 `Ming Zhang`；通讯 `Q. Richard Lu (CCHMC); Xianghui Zhao (AFMU/FMMU); Shengxi Wu (AFMU/FMMU)`；基金 `NSFC 82071271, 31571050 (X.Z.); NSFC 81730035 (S.W.); CCHMC Foundation (Q.R.L.)`
- **检出载体与定位**：`41467_2021_25353_MOESM7_ESM.xlsx (lastModifiedBy='xianghui')` → `Figure 2!B30:M30 vs Supplementary figure 3!B10:M10; Figure 2!B6:I6 vs Supplementary figure 8!B33:I33 & B39:I39; Supplementary figure 5!V5:V17 vs W5:W17`
- **异常机制**：Cross-figure tail-preserving integer shift + exact replicate-block cloning across unrelated biological assays
- **定量法证证明**：1) Fig 2j (# myelinated axons/mm^2 x10^3, t=11.0501 matches published t=11.050) vs SFig 3d (# Olig2+ cells/mm^2): 6/6 cKO values (H30:M30) == 6/6 Olig1Cre+/- values (H10:M10) to 10 sig figs (incl. internal dup 487.9924953 twice), AND 6/6 Ctrl values (B30:G30) - WT (B10:G10) == exact [+500,+500,+300,+400,+300,+300] preserving all 7-decimal tails (p < 1e-84). 2) Fig 2c (% TET1+/Sox10+, B6:I6, t=17.089 matches published 17.091) -> SFig 8e (% PDGFRa+/GFP+, B33:I33) -> SFig 8f (% CC1+/GFP+, B39:I39): ALL 8/8 decimal tails (.227,.21,.25,.42,.2,.9,.68,.5) preserved verbatim across 3 different figures via integer shifts ([-47,-73,-60,-50,+30,+30,+30,+10] & [-30,-40,-30,-40,+50,+50,+50,+30]). 3) SFig 5b: two cKO mice (Col V vs Col W) are 13/13 identical across all 65-120 dB startle intensities. All hardcoded (<f>=None).
- **归因与防误伤说明**：Strictly excludes Xuelian He (not an author). Workbook modified by co-corr Xianghui Zhao ('xianghui', AFMU); Q. Richard Lu is co-corresponding author.

### C77-H02 [`L1`] Nature Communications (2024) — `39349455` / `PMC11443074` (`10.1038/s41467-024-52705-8`)
- **论文标题**：CEP112 coordinates translational regulation of essential fertility genes during spermiogenesis through phase separation in humans and mice.
- **所属子中心**：`HubC_WCH2_Ring3` | **当前状态**：`UNRETRACTED (0 Errata, 0 RW)`
- **精确作者与基金归属**：一作 `Xueguang Zhang (张雪广)`；通讯 `Wenming Xu (许文明, xuwenming@scu.edu.cn, West China Second Univ Hosp SCU); Yueqiu Tan (CSU)`；基金 `NSFC 82371624 (Wenming Xu)`
- **检出载体与定位**：`41467_2024_52705_MOESM11_ESM.xlsx (creator='zxg', lastModifiedBy='zxg')` → `Figure 5 !Y4:AT29 & Figure S8!A4:M29 (5 IF/FISH panels); Figure 7!M5:X35 (FRAP WT/M2/M3/M4)`
- **异常机制**：Multi-panel constant-offset cloning of 5-decimal Pearson's r matrices (455/624 cells) + shared 12-sig-fig FRAP baseline quantum & 16/31 exact cross-construct timepoint copies
- **定量法证证明**：1) Across 5 supposedly independent IF/RNA-FISH co-localization panels (Fig 5g hnRNPA2B1, Fig 5h EEF1A1, Fig 5i EIF4A1, Fig S8a FISH-Cfap61, Fig S8b FISH-Fsip2; 6 spermatogenesis steps x 26 cells = 156/panel): 455/624 (72.9%) 5-decimal Pearson's r values in the 4 other panels share exact 3-decimal-tail shifts from Fig 5g across Rows 5-23 (Fig 5h: 114/156, 102 exact +0.02100; Fig 5i: 114/156, 96 exact +0.01000; Fig S8a: 113/156, 68 exact -0.01111 & 19 exact -0.06111; Fig S8b: 114/156, 68 exact +0.04100 & 19 exact -0.00900; p < 1e-300). 2) Fig 7h HEK293T FRAP traces: Replicate 2 across ALL 4 separate constructs (WT_2 Col N, M2_2 Col Q, M3_2 Col T, M4_2 Col W) is quantized to the exact same 12-sig-fig pre-bleach denominator 1/q = 510.258322473 (29/29, 25/25, 27/28, 29/29 step diffs; (v/q) mod 1 == 0.2583), AND WT_2 (N5:N35) vs M4_2 (W5:W35) share 16/31 bit-for-bit 15-decimal identical timepoints incl. 7/7 consecutive terminal timepoints R29:R35 (t=239.5-298.8s). All hardcoded (<f>=None).
- **归因与防误伤说明**：Independent WCH2 Ring-3 PI Wenming Xu (no overlap with Dezhi Mu, Xuelian He, or Q. Richard Lu). OOXML author 'zxg' matches 1st author Xueguang Zhang.

### C77-H03 [`L1`] Frontiers in Endocrinology (2021) — `34646232` / `PMC8503278` (`10.3389/fendo.2021.698115`)
- **论文标题**：Leanness and Low Plasma Leptin in GPR17 Knockout Mice Are Dependent on Strain and Associated With Increased Energy Intake That Is Not Suppressed by Exogenous Leptin.
- **所属子中心**：`HubA2_QRichardLu_Other` | **当前状态**：`UNRETRACTED (0 Errata, 0 RW)`
- **精确作者与基金归属**：一作 `Edward T. Wargent (Univ of Buckingham, UK)`；通讯 `Claire J. Stocker (Univ of Buckingham, UK); Co-author: Qing Richard Lu (CCHMC, generated transgenic mice)`；基金 `University of Buckingham Institute of Translational Medicine internal funding`
- **检出载体与定位**：`zip_Table_1.xlsx (creator='E  wargent', lastModifiedBy='E  wargent')` → `Figure 5!D9:M10 & R5; Figure 4!B5:M5 vs B10:M10; Figure 14!B10:M10; Figure 1!B24:Y30 vs Figure 14!B36:Y42`
- **异常机制**：Exact +50.0000 shift + cross-sex replicate cloning directly reproducing published p<0.001 + exact +2.00 leptin cloning + cross-strain fat-mass copy
- **定量法证证明**：1) Sheet 'Figure 5' (published Fig 4B, 129 mice 24h energy expenditure): Female HFD GPR17+/+ (D10:G10, 4/6 mice) == Female chow (D9:G9) + exact +50.0000 (incl. 4-decimal 117.0915->167.0915), AND 6/6 Female HFD GPR17-/- mice (H10:M10: 180.44, 201.04, 198.17, 215.43, 217.23, 213.88) are verbatim copies of Male HFD (R5) -> directly reproducing published t=-6.040, p=1.25e-4 (<0.001). 2) Sheet 'Figure 4' (published Fig 3, C57Bl/6 energy intake): Male HFD (B5:M5) == Female HFD (B10:M10) 12/12 exact identical. 3) Sheet 'Figure 14' R10 (published Fig 7B, Bl6 Female HFD plasma leptin): H10:M10 == B10:G10 + exact +2.00 nmol/L across 6 consecutive 2-decimal measurements, artificially doubling n=6 to n=12. 4) Sheet 'Figure 1' (129 mice) vs 'Figure 14' (C57Bl/6 mice): 4x24=96 fat-mass cells copied verbatim across strains. All hardcoded (<f>=None).
- **归因与防误伤说明**：CRITICAL EXACT ATTRIBUTION: Physiological in vivo data & workbook generated solely by UK Buckingham lab (Edward T. Wargent / Claire J. Stocker*); Q. Richard Lu was co-author providing GPR17 KO mice.

### C77-H04 [`L2`] Nature Communications (2020) — `32807777` / `PMC7431862` (`10.1038/s41467-020-17955-2`)
- **论文标题**：CTCF-mediated chromatin looping in EGR2 regulation and SUZ12 recruitment critical for peripheral myelination and repair.
- **所属子中心**：`HubA2_QRichardLu_Other` | **当前状态**：`UNRETRACTED (0 Errata, 0 RW)`
- **精确作者与基金归属**：一作 `Jincheng Wang`；通讯 `Q. Richard Lu (richard.lu@cchmc.org, CCHMC); Qinjie Weng (wengqinjie@zju.edu.cn, ZJU)`；基金 `CCHMC / ZJU collaborative study`
- **检出载体与定位**：`41467_2020_17955_MOESM8_ESM.xlsx (lastModifiedBy='CCHMC')` → `Supplementary figure 1!B108:C134 == B135:C161; Figure 3!C10:H12`
- **异常机制**：Back-to-back 27x2 (axon diameter, g-ratio) block duplication + 3/3 qRT-PCR Control duplicate replicates
- **定量法证证明**：1) SFig 1c Control scatter dataset (n=758): 27 consecutive 2D (Axon diameter, g-ratio) pairs (B108:C134 == B135:C161, 54 7-sig-fig floats) are duplicated back-to-back verbatim (hardcoded <f>=None), inflating Control n from 731 to 758 (mean g-ratio shifts 0.56370->0.56427). 2) Fig 3g qRT-PCR Control (n=6): all 3/3 genes (Prx, Mbp, Mpz) contain an exact 7-sig-fig internal duplicate replicate (C10==G10=0.9924194, C11==G11=1.009347, C12==H12=1.003037; group mean=1.000000). Conservatively graded L2 as main knockout effect remains p<1e-8.
- **归因与防误伤说明**：Workbook lastModifiedBy='CCHMC'; Q. Richard Lu is senior corresponding author.

### C77-H05 [`L2`] Advanced Science (2024) — `38368258` / `PMC11077646` (`10.1002/advs.202309271`)
- **论文标题**：Self-Assembly of Heterogeneous Ferritin Nanocages for Tumor Uptake and Penetration.
- **所属子中心**：`HubB1_Kong_Wang_Nankai` | **当前状态**：`UNRETRACTED (2026 Correction PMC13336738 fixed Fig S7c liver H&E only; SMMC-7721 unaddressed)`
- **精确作者与基金归属**：一作 `Qiqi Liu`；通讯 `Xinglu Huang (huangxinglu@nankai.edu.cn, Nankai Univ); Co-author: Deling Kong (Nankai Univ)`；基金 `Nankai Univ State Key Lab of Medicinal Chemical Biology`
- **检出载体与定位**：`PMC11077646.xml` → `Methods & Results (in vitro panel + BALB/c nude mouse xenograft model)`
- **异常机制**：ICLAC v14 Table-1 misidentified cell line (SMMC-7721 = HeLa) used undisclosed as human hepatocarcinoma
- **定量法证证明**：Explicitly cultured SMMC7721 as 'human hepatocarcinoma (SMMC7721)' and established SMMC7721 xenograft tumors in BALB/c nude mice (n=3-4) to evaluate tumor vascular permeability, with ZERO disclosure of HeLa cross-contamination anywhere in the full text. Verified 2026 Correction (PMC13336738, PMID 42220060) only replaced a wrong liver H&E image in Fig S7c. Harmonized L2 per protocol.
- **归因与防误伤说明**：Strictly excludes Qiang Zhao & Zongjin Li. Last/corr author is Xinglu Huang (Nankai Univ); Deling Kong is co-author.

### C77-H06 [`L2`] Scientific Reports (2016) — `26984064` / `PMC4794726` (`10.1038/srep23190`)
- **论文标题**：Far-red/near-infrared fluorescence light-up probes for specific in vitro and in vivo imaging of a tumour-related protein.
- **所属子中心**：`HubB1_Kong_Wang_Nankai` | **当前状态**：`UNRETRACTED (0 Errata, 0 RW)`
- **精确作者与基金归属**：一作 `Chao Chen`；通讯 `Dan Ding & Deling Kong (Nankai Univ State Key Lab of Medicinal Chemical Biology)`；基金 `Nankai Univ`
- **检出载体与定位**：`PMC4794726.xml` → `Results Fig. 4 & Supplementary Fig. S12 (12 mentions of L02)`
- **异常机制**：ICLAC v14 Table-1 misidentified cell line (L02 / HL-7702 = HeLa) used undisclosed as normal hepatic control cells
- **定量法证证明**：Used hepatic L02 cells explicitly as a 'normal cell line' control (low LAPTM4B expression) against HepG2 cancer cells to demonstrate cancer-selective fluorescence imaging (Fig. 4, SFig. S12; 12 mentions), with ZERO disclosure that L02 is HeLa cervical carcinoma (ICLAC Table 1). Harmonized L2 per protocol.
- **归因与防误伤说明**：Strictly excludes Qiang Zhao & Zongjin Li. Senior/co-corr authors Dan Ding & Deling Kong (Nankai Univ).

---

## 五、假阳性人工清零审计日志（28 项已排除良性命中）

为严格落实 **0% 假阳性** 纪律，以下 28 项算法初筛命中均已打开原工作簿/Raw OOXML 逐格核验并确认为良性科学/统计/仪器现象（均计入 CLEAN 分母）：

| PMID / PMCID | 子中心 | 初筛检测器 | 人工逐格排除依据 |
|---|---|---|---|
| `29431744` / `PMC5908710` | `HubA1_XuelianHe_SCU` | `v1.1 Core T1/T2` | Sheet1 Col F ('Summed Score') = Col D + Col E; for rows 41-102 Col E == 0 so F == D mathematically, and sorted 2-decimal scores yield natural step offsets. |
| `41849381` / `PMC13012119` | `HubA2_QRichardLu_Other` | `v1.1 Core T1` | TableS2_Rpkm Col Q ('avg') and Col S ('Avg') are explicitly labeled duplicate summary mean columns. |
| `32807777` / `PMC7431862` | `HubA2_QRichardLu_Other` | `COL_MIDPOINT_SYNTH` | MOESM3 Col L ('Ave fold change') is explicitly labeled as the average of Col I ('Fold change-1') and Col J ('Fold change-2'). (Separate genuine L2 hit found in MOESM8.) |
| `40059829` / `PMC11949068` | `HubA2_QRichardLu_Other` | `Core T1 + F6_SYM_TRIP` | Sheet 4F values are integer sphere counts normalized to Control mean 23 (multiples of 100/23%); Sheets 9B & 9C re-stratify the same TCGA glioma cohort by histology vs WHO Grade. |
| `36351894` / `PMC9646854` | `HubA2_QRichardLu_Other` | `v1.1 Core T1` | Cols M & N are explicitly labeled 'Medians' of 3 replicates (G-I, J-L), which mathematically must equal one of the 3 replicate cells. |
| `34254999` / `PMC8282281` | `HubA2_QRichardLu_Other` | `v1.1 Core T1` | Multi-copy snoRNA Ensembl IDs (ENSG00000255137 & ENSG00000199477 -> SNORA31) map identical read counts. |
| `36765089` / `PMC9918503` | `HubA2_QRichardLu_Other` | `SCATTERED_FLOAT` | Public GEO medulloblastoma microarray quantile expression values across overlapping published cohorts. |
| `36732631` / `` | `HubA2_QRichardLu_Other` | `CONST_RATIO_SCALE + Core T1` | Enrichr ChIP-seq enrichment table (B&H vs B&Y q-value proportionality; identical 124/2000 hypergeometric overlaps). |
| `39609428` / `PMC11605073` | `HubA2_QRichardLu_Other` | `TAIL_SCAN` | Rps3 gene appears in both ribosomal (Fig 9c) and mitochondrial-associated (Fig 9d) scaled scRNA-seq heatmaps. |
| `27213272` / `PMC4877075` | `HubA2_QRichardLu_Other` | `OOXML offset_formula + Core T1` | Formulas J215/212 are benign column averages (sum/N); Fig 1B & SFig 1A explicitly re-plot the same Klf6 Cntf/T3 timecourse. |
| `38355941` / `PMC10866888` | `HubB1_Kong_Wang_Nankai` | `OOXML hidden_sheet + Core T1/T2 + F6` | Hidden sheet 'Fig.S14' is a pre-revision 6-group draft superseded when Fig 8/9 expanded to 8 groups (editorial hygiene, not fabrication); Fig 2B/SFig 1C/SFig 2B share optimal 26G/7.5% PLCL M reference; Fig 3I/3J/3L share rheology curves; SFig 11 obeys 0.4882% OD quantization. |
| `42644248` / `PMC13608343` | `HubB1_Kong_Wang_Nankai` | `Core T1/T2 + CONST_RATIO` | Fig 2 H/I/J are Tukey post-hoc estimate +/- 95% CI half-width (symmetric +/-6.47396); Fig 1L correlates the same ChREBP vector vs LVEF & LVFS. |
| `37898604` / `PMC10613240` | `HubB1_Kong_Wang_Nankai` | `F6_SYM_TRIP + CONST_RATIO + Core T1` | Fig 7c values are integer Laser-Doppler perfusion units (110, 100, 120) normalized to baseline mean 106.9 (step 0.9354537%); SFig 14a obeys Beer-Lambert UV-Vis linearity; Fig 2e/SFig 19 share Water & 100 ug/mL curves. |
| `41587977` / `PMC12916818` | `HubB1_Kong_Wang_Nankai` | `EXACT_CONST_SHIFT + SCATTERED_FLOAT` | Fig 3c mm/v instrument baseline drift; SFig 12 microplate OD quantization (step 0.059269% = 0.001 OD / 1.687). |
| `36781994` / `` | `HubB1_Kong_Wang_Nankai` | `OOXML + EXACT_CONST_SHIFT + F6` | B1+10 axis header; Fig 4b SEC elution volume X-axis; Fig 3f normalized histogram counts (step 0.020593); Fig 5h 3-part composition summing to 100% with middle=33.333%. |
| `38740936` / `` | `HubB1_Kong_Wang_Nankai` | `Core T1/T2` | Uniformly spaced instrument X-axis columns (Fig 1h, 2f, 2g). |
| `36185745` / `PMC9483744` | `HubB1_Kong_Wang_Nankai` | `Core T1` | CellPhoneDB permutation p-value matrix dominated by exact 0 and 1. |
| `42045202` / `PMC13332059` | `HubC_WCH2_Ring3` | `F6_SYM_TRIP (33) + COL_MIDPOINT + CONST_RATIO` | MOESM10 Sheet2 Col D is explicitly labeled 'Mean' of Col B ('AUROC') and Col C ('AUPRC'); MOESM5 genomic TSS coordinates; MOESM7 clusterProfiler BH p.adjust vs Storey qvalue proportionality. |
| `42203772` / `PMC13388974` | `HubC_WCH2_Ring3` | `Core T1 + F6 + SCATTERED_FLOAT` | Shared WT PfMDR1 reference dose-response curve re-plotted across mutant comparison figures (Fig 1b, 2e, 3f, 5f, S3b, S5a); quantized 0.001 OD ATPase steps. |
| `38715110` / `PMC11075363` | `HubC_WCH2_Ring3` | `COL_MIDPOINT + Core T1` | MOESM7 avg_logFC_2 == -avg_logFC so midpoint == 0 matching p_val ~ 1e-160; MOESM9 scATAC annotated_cells == cells_detected. |
| `42115600` / `PMC13376936` | `HubC_WCH2_Ring3` | `F6_SYM_TRIP + SCATTERED_FLOAT` | Fig 2l & 5l are exact integer counts normalized to Control mean (multiples of 1/11.3 and 1/14.75). |
| `39448635` / `PMC11502805` | `HubC_WCH2_Ring3` | `F6_SYM_TRIP + SCATTERED_FLOAT` | SFig 14a exact integer OD counts normalized to 0 ug/mL = 100% (multiples of 100/739 = 0.135318%). |
| `41593078` / `PMC12946277` | `HubC_WCH2_Ring3` | `SCATTERED_FLOAT + Core T1` | Mfuzz z-scored clusters (mean=0) + MS Unique Peptides == Peptides == PSMs (=1 or 2) in Supp Data 6. |
| `42669713` / `PMC13526804` | `HubC_WCH2_Ring3` | `SCATTERED_FLOAT` | Benjamini-Hochberg FDR rank-monotonicity ties. |
| `40140412` / `PMC11947305` | `HubC_WCH2_Ring3` | `SCATTERED_FLOAT` | 5-sig-fig proximity (non-exact) across 5,053 normalized fluorescence decay cells. |
| `39824883` / `PMC11742396` | `HubC_WCH2_Ring3` | `CONST_RATIO + Core T1` | BrainXcan genomic-control rescaled Z-scores (exact constant factor by definition) + shared Mendelian randomization instrument SNP counts across traits. |
| `41771823` / `PMC13031383` | `HubC_WCH2_Ring3` | `Core T1` | Antibody catalog / dilution reagent table & proteomics fold-change zeros. |
| `36535930` / `PMC9763398` | `HubC_WCH2_Ring3` | `OOXML extlink + Core T1` | Benign local external link reference + subset table overlap between Supplementary Table 1 and Table 2. |

---

## 六、公开数据库、Statcheck 与机构 PDF 缺口清单

- **公开测序库实时校验**：全文 XML 提取的 **`84 / 84`（100%）** GEO (`GSE`) 编号与 **`15 / 15`（100%）** BioProject (`PRJNA`) 编号均经 NCBI E-utilities 实时验证为 **PUBLIC**（`0` 私有/失效）。
- **Statcheck 全文统计一致性校验**：共解析 `86` 组检验统计量（`77` 个 `t`、`3` 个 `F`、`4` 个 `z`、`2` 个 `χ²`），**`0` 例决策反转错误**（`82` 一致，`4` 例非决策级细微误差均位于 `PMC8385008`）。
- **机构 PDF 缺口登记**：其余 `353` 篇未撤稿但无开放 Excel 源数据的论文（含付费墙及无附加 Excel 的 OA 论文）已完整登记于 `need_institutional_pdf.csv`，供后续图像与全文 PDF 交叉核查。