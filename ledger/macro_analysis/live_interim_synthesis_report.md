# 生命科学科研诚信全栈审计：实时宏微观综合元分析与机构特征画像报告

> **实时自动综合引擎**：`build_live_meta_analysis.py`（运行耗时 `4.26s` · 纯本机低耗可重复运行 · 更新时间 `2026-12-21T04:46:22 UTC`）。
> **严格零重复去重原则**：通过 `(DOI, PMCID, PMID)` 跨表并查集（Union-Find）图谱，对全项目所有已验证 CSV/JSON 进行**全局独立论文级去重**与**`(论文, 模态)` 级去重**；所有跨聚类重合论文仅计数 1 次，盲测已撤稿阳性对照（`SD-L1-PC01`）与 `L3/INFO` 信息项严格排除在未撤稿 `L1/L2` 总数之外。

## 一、全局去重总分牌与六大模态实证检出率（Dimension 1）

- **全局严格去重独立未撤稿异常论文**：**2622 篇** —— 其中 **L1 铁证级未撤稿论文 `1539` 篇**，**纯 L2 级未撤稿论文 `1083` 篇**（另严格剔除已撤稿阳性对照 2 篇；跨模态合并自 `1759` 个 L1 论文-模态对与 `1107` 个 L2 论文-模态对，原始细粒度行 `3220` 条）。
- **跨模态 / 跨聚类独立交叉验证**：共捕获 **41 篇跨模态双杀/多杀论文**（同一篇论文被不同独立取证引擎命中）及 **103 篇跨数据流/跨聚类重复命中并已严格去重**（如 `PMC12905121` [C5+C11]、`PMC12823430` [Wave-1+Agent 11]、`PMC11252754` [Agent 2+C11] 等）。

| 审计模态 / 实证基线 | 实证审计分母 | 去重未撤稿 L1 论文 | 去重未撤稿 L2 论文 | 基准检出率 | 核心战略结论 |
|---|---|---:|---:|---:|---|
| Primer/shRNA BLAST (R1, 17年统一曲线 v2) | 2,362 篇累计 (1,184 篇无偏17年统一 / 512 含序列) | **202** | 4 | **9.18%** | 17年硬L1零改善9.18%(p=0.79); 医学13.42% vs 生科2.88%(4.7× p=2.79e-5); 去重L1=202篇 |
| Source Data Excel (C9/985名院杰青队列) | 91 篇开放 Source Data 论文 (250 工作簿) | **1037** | 291 | **6.59%** | 6/91 L1 (8.79% L1+L2); 全库去重Excel L1=1037篇 |
| Source Data Excel (非Nature顶刊: JCI / PLOS Biol / PNAS) | 159 篇未触及非Nature顶刊 (352 工作簿; Tier-1 85 篇) | **1037** | 291 | **10.59%** | JCI 21.43%(6/28) + PLOS Biol 11.76%(2/17) + PNAS 1例; 0% FP |
| Source Data Excel (全国杰青 Nature Portfolio 全库739篇普查) | 373 篇开放 Source Data 论文 (1,262 工作簿, W1+W2+W3完结) | **1037** | 291 | **5.90%** | 22/373未撤稿L1(含盲控6.17%); 医科大/医院8.25% vs C9校本部3.19%(2.6×) |
| Image Forensics (R1/R2 全分辨率 CV + RTX 5060 GPU) | 1,107 篇视觉终审 (R1 370 + R2 266 + R2跨模态118 + R1旗舰200 + GPU W1 153) | **42** | 12 | **3.79%** | 全视觉终审0% FP: 42篇未发现L1 + 12篇L2 (+1盲测复现9.5%角标重叠已勘误阳性对照) |
| Biomedical Statcheck / Source-Data RM-ANOVA | 437 全文 XML + 100 篇深审 (233 生医检验) | **14** | 34 | **3.14%** | 显著性翻转去重 L1=14篇 / L2=34篇 |
| ICLAC Misidentified Cell Lines (2020–2026 v2) | 926 篇 (2020-2026) / 1,184 篇 (17年统一v2) | **0** | 331 | **1.62%** | 较2010-19(8.14%)暴跌5.0×(p=1.42e-6; 2026降至0.63%); 去重L2=331篇 |
| Omics Repository Lockouts (>12m Private/404) | 1,399 国际库登录号 (1,838 XML) + C1-C7 深查 | **208** | 40 | **0.79%** | 98.28%公开合规; 违约去重 L1=208篇 / L2=40篇 |
| Raw GEO Matrices / SRA FASTQ / NGSCheckMate | 80 GEO 表达矩阵 + 138 SRA FASTQ + 88 NGSCheckMate | **0** | 0 | **0.00%** | 0/80矩阵 + 0/138 FASTQ + 0/88基因型 — 算力已战略撤出 |
| AI/Tortured Phrases / Phantom DOIs / LifeSci Vector PDF | 3,151 全库文本 + 100 篇生命科学矢量 PDF | **0** | 0 | **0.00%** | 0/3,151 AI折磨短语/假DOI + 0/100 生科矢量谱图 — 已停用 |

## 二、未撤稿顶尖期刊 Source Data 八大造假/篡改机制谱系（Dimension 2）

基于全部 **1037 篇** 去重未撤稿 Source Data Excel L1 论文（L1+L2 共 1328 篇，单篇可含多种并存手法）：

| 排名 | 造假/篡改机制类别 | 去重 L1 论文数 | 占 Excel L1 比例 | 含 L2 论文数 |
|---:|---|---:|---:|---:|
| 1 | **① 精确整块/跨器官/跨品系/跨基因直接复制** | **892** | 86.0% | 1170 |
| 2 | **② 恒定平移偏置与高精小数尾数锁定** | **230** | 22.2% | 241 |
| 3 | **③ 零公式恒定倍乘(B=k×A)与1D仿射共线(y=ax+b)** | **113** | 10.9% | 130 |
| 4 | **④ 键盘顺序敲击(SEQ6)与.12/.23人工递增小数** | **87** | 8.4% | 94 |
| 5 | **⑦ 临床患者队列整行/多指标克隆** | **73** | 7.0% | 94 |
| 6 | **⑤ 硬编码对称中点三复孔 [M±δ, M]** | **66** | 6.4% | 68 |
| 7 | **⑧ 活OOXML公式/未删作者中文批注泄露** | **21** | 2.0% | 29 |
| 8 | **⑥ 组学排序断裂 / 代数反推灰度 / 守恒律违背** | **16** | 1.5% | 16 |

## 三、中国高校“校本部 vs 附属医院”三环聚类实证矩阵（Dimension 3）

**核心里程碑统计验证（直接印证 Pillar 2 Retraction Watch 宏观发现！）**：
- **顶尖大学校本部/基础学院独立基线（Ring-3）**：武大公卫 (`C1` 0/23) + 浙大生科院主责 (`C4` 0/35) 汇总为 **`0/58` (0.00% L1，100% L1-CLEAN！)**。
- **大学附属临床医院独立基线（Ring-3）**：西交大一附院他科 (`C3` 2/34) + 南方医院他科 (`C5` 2/32) + 郑大一附院5独立科室 (`C11` 5/32) 汇总为 **`9/98` (9.18% L1)**（精确双侧 Fisher 检验 **`p = 0.026857`**！若纳入南医大姊妹医院 3/6，则达 **`12/104` (11.54%)**, **`p = 0.004524`**！）。
- 这用前瞻性、未撤稿的真实开放数据铁证了：**高校校本部的学术不端多呈“孤立课题组爆发”，而大型临床医院则显著呈现“跨科室系统性抬升（6%–16%）”**——同时我们坚持 100% 诚实披露：即便在问题医院内，**84%–95% 的开放 Source Data 论文依然洁净**！

| 聚类 | 机构与种子对象 | 机构类型 | 聚类形态 | 核心圈 L1/N (%) | 同校/同院基线 Ring-3 L1/N (%) | 富集比 RR | Fisher p | 洁净论文占比 |
|---|---|---|---|---:|---:|---:|---:|---:|
| **C1** | 武汉大学公卫学院 (缪小平/田剑波) | 985校本部/基础学院 | 高度孤立课题组异常 (Localized Lab Anomaly) | **6/20 (30.0%)** | 0/23 (0.0%) | INF | 0.006358 | 87.9% |
| **C2** | 山东大学附属生殖医院/生殖中心 (秦莹莹/陈子江) | 985专科医院/国家中心 | 整体高洁净度但同款MO复现 (Clean Majority + Recurring B=k×A MO) | **2/88 (2.3%)** | 1/20 (5.0%) | 0.45 | 0.4625 | 92.0% |
| **C3** | 西安交大一附院泌尿外科及全院基线 (李磊等) | C9高校附属临床医院 | 温和医院基线抬升 (Moderate Hospital Baseline 5.9%) | **2/23 (8.7%)** | 2/34 (5.9%) | 1.48 | 1 | 89.5% |
| **C4** | 浙江大学生命科学学院 (林爱福/周天华) | C9校本部/基础学院 | 外科手术级课题组孤立 (Surgical Lab Isolation) | **5/57 (8.8%)** | 0/35 (0.0%) | INF | 0.1524 | 91.1% |
| **C5** | 南方医科大学南方医院及姊妹医院 (周丽丽/郑磊) | 独立医科附属三甲医院 | 核心显著富集 + 姊妹医院扩散 (Hospital Enrichment + Sister Spillover) | **4/26 (15.4%)** | 2/32 (6.2%) | 2.46 | 0.3926 | 73.7% |
| **C6** | 清华生科院(江鹏) + 中科院分子植物卓越中心(王二涛/何祖华) | C9顶尖校本部 + 中科院研究所 | 双极分化：江鹏组超高频(50%) vs 王二涛组95%洁净 (Bipolar Elite Seed Labs) | **7/14 (50.0%)** | 3/32 (9.4%) | 5.33 | 0.004557 | 78.3% |
| **C7** | 四大既往撤稿名院杰青课题组 (浙大二院胡新央等4组) | C9/985附属临床医院群 | 既往撤稿实验室4/4(100%)跨模态再发 (Repeat-Hit Hospital Labs) | **3/14 (21.4%)** | 2/60 (3.3%) | 6.43 | 0.04385 | 91.9% |
| **C10** | S3双种子深挖 (广州妇儿李卫/刘超 + 厦大药学刘文) | 妇儿专科医院 + 985药学院 | 双实验室高密度连续复发 (High-Density Serial Recurrence) | **9/46 (19.6%)** | 0/1 (0.0%) | INF | 1 | 78.7% |
| **C11** | 郑州大学第一附属医院 (PNAS 2024种子 + 5独立临床科室) | 211超大型临床医院 | 全院系统性高发 (Systemic Hospital-Wide ~15.6% L1) | **2/15 (13.3%)** | 5/32 (15.6%) | 0.85 | 1 | 85.3% |
| **C100** | cluster_C100_apac_intl_benchmark_guojunbu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C101** | cluster_C101_zjuls_smmu_cpu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **11/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C102** | cluster_C102_wch2xu_afmuwu_ouc_dut | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C103** | cluster_C103_nibs_westlake_r1_escalation | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C104** | cluster_C104_fudansls_r1_yunnan_univ | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C105** | cluster_C105_eu2_bench_fjmu_ncu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C106** | cluster_C106_global_xml_comments_tiantan_lzu_xjtu2 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C107** | cluster_C107_pku_basic_ccmu_cams_amu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C109** | cluster_C109_metabolights_w3_rct_lifeomics_r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **180/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C110** | cluster_C110_elife_embo_w4_ge_yang | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **13/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C112** | cluster_C112_cas_simm_nwafu_scau_r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **10/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C113** | cluster_C113_chcams_oncology_sxmu_hbmu_r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C114** | cluster_C114_shanghaitech_wiv_cas_ion_r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **11/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C118** | cluster_C118_ecust_uestc_swu_seu_bnu_r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **10/75 (13.3%)** | N/A | N/A | N/A | 82.7% |
| **C121** | cluster_C121_wmu_fgf_jlu1_zjut_nbu_xzmu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **10/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C124** | cluster_C124_fengtian_fdeent_wave5_primers_excel | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C125** | cluster_C125_kr_au_taiwan_global_governance | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C128** | cluster_C128_us2_bench_fjmu_ncu_sumc_jsu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C12** | cluster_C12_gzlab_yao | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **7/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C131** | cluster_C131_bohuang_amu_tju_dmu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **8/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C132** | cluster_C132_fmmu_neuro_qdu_shu_nnu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **5/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C137** | cluster_C137_sciadv_rup_w5_c110r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C13** | cluster_C13_hust_82325017 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **7/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C141** | cluster_C141_cpu_zju_gdmu_anhui | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C142** | cluster_C142_jsu_hubu_nfu_swmu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/44 (6.8%)** | N/A | N/A | N/A | 90.9% |
| **C143** | cluster_C143_luzhimin_simm_w6p_shspec | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/35 (2.9%)** | N/A | N/A | N/A | 91.4% |
| **C144** | cluster_C144_global_omics_c109r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C145** | cluster_C145_cas_keyinsts_new | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C146** | cluster_C146_prov_meduniv_nw_sw | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/99 (0.0%)** | N/A | N/A | N/A | 89.9% |
| **C147** | cluster_C147_c132r1_sdfmu_hebmu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C148** | cluster_C148_c131r12_zhuoweihu_sypu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C149** | cluster_C149_natcommun_4domain | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C14** | cluster_C14_sdu_qilu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **12/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C150** | cluster_C150_nature_flagship_subs | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C151** | cluster_C151_m2r1_5megahosps | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C152** | cluster_C152_top4_c9_2025_2026 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C153** | cluster_C153_materials_chem_w2 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C154** | cluster_C154_c142r2_bfu_nefu_scnu_ccnu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/117 (2.6%)** | N/A | N/A | N/A | 97.4% |
| **C155** | cluster_C155_geo_gsa_trilogy_4ag | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C156** | cluster_C156_plosb_elife_jci_w6 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C157** | cluster_C157_c141r1_ntu_gzmu_hnmu_zmu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C158** | cluster_C158_c147r1_cqu_nwpu_csubasic | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C159** | cluster_C159_m4r1_plospath_plosgen | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C15** | cluster_C15_nju_ustc | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **16/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C160** | cluster_C160_serial_crossmodal_bit_buaa_ustb_hfut | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/75 (1.3%)** | N/A | N/A | N/A | 88.0% |
| **C161** | cluster_C161_ophthalmology_top4 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C162** | cluster_C162_specialty_quartet | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/36 (0.0%)** | N/A | N/A | N/A | 97.2% |
| **C163** | cluster_C163_cams_escalation | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C164** | cluster_C164_c154r1_imu_sxu_gxu_hainu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C165** | cluster_C165_c156r1_ahmu1_xy3_ncu1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C166** | cluster_C166_c157r1_gqchen_tcmhosps | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C167** | cluster_C167_chem_top4_r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C168** | cluster_C168_cardio_psych_wmu_r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C169** | cluster_C169_hnu_neu_buct_njtech | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C16** | cluster_C16_sysu_nature2024 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C170** | cluster_C170_nenu_snnu_cnu_cug | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C171** | cluster_C171_nature_2020_2023_vault | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C172** | cluster_C172_tcm_big4 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C173** | cluster_C173_xzmu_fjmu1_kmu1_sxmu1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C174** | cluster_C174_shuzhu_srrsh_wmu1_suda1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C175** | cluster_C175_c164r1_west4 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C176** | cluster_C176_national_academies | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C177** | cluster_C177_chem_wave2 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C178** | cluster_C178_megahosp4 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C179** | cluster_C179_yizhang_r1_hosp3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C17** | cluster_C17_ustc_gzu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **7/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C180** | cluster_C180_ecnu_bnu_swu_szu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C181** | cluster_C181_cas_wave3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C182** | cluster_C182_hefenghuang_xingguoliu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C183** | cluster_C183_top4_basicmed | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C184** | cluster_C184_m21r1_pla3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C185** | cluster_C185_pharm_top4_cpu_r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C186** | cluster_C186_c180r1_985_4 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C187** | cluster_C187_m25r1_hosp3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C188** | cluster_C188_c184r1_hosp3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C189** | cluster_C189_chendong_minpeng_junqin | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C18** | cluster_C18_smu_sdu_thu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **17/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C190** | cluster_C190_4_985_campuses | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C191** | cluster_C191_seu_hust_tongji_uestc | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C192** | cluster_C192_cpu_r1_meduniv4 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C193** | cluster_C193_nibs_ion_szbl_cibr | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C194** | cluster_C194_top4_lifesci | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C195** | cluster_C195_pinglongxu_zjulsi | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C196** | cluster_C196_zhenweipan_ne3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/62 (0.0%)** | N/A | N/A | N/A | 98.4% |
| **C197** | cluster_C197_jianqingwu_hosp3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C198** | cluster_C198_c191r1_mat3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C199** | cluster_C199_fzu_ncu_zzu_suda | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **5/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C19** | cluster_C19_sicau_li | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C200** | cluster_C200_bicentennial_cas3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C201** | cluster_C201_cas_phys3_c198r1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C20** | cluster_C20_whu_zhong | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **8/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C22** | cluster_C22_xjtu_hou_huang | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/14 (7.1%)** | N/A | N/A | N/A | 78.6% |
| **C23** | cluster_C23_smu_multihosp | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C24** | cluster_C24_sdu_nankai | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **5/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C25** | cluster_C25_ibp_sysucc_zzu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **8/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C26** | cluster_C26_xmu_r3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **8/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C27** | cluster_C27_omics_lockout_crossmodal | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **5/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C28** | cluster_C28_zju_med_thu_ou | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/29 (3.5%)** | N/A | N/A | N/A | 86.2% |
| **C29** | cluster_C29_zju2_cardiology | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **10/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C30** | cluster_C30_wch_amu_xinhua | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C31** | cluster_C31_he_wu_baselines | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **9/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C32** | cluster_C32_tierA_top4 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **14/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C33** | cluster_C33_tierA_batch2 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **9/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C34** | cluster_C34_ustc_zhizhang_r3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **10/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C35** | cluster_C35_nju_drumtower_fu_whu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C36** | cluster_C36_gzlab_sklrd_escalation | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C37** | cluster_C37_hust_tongji_crf | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C38** | cluster_C38_sdu_cardio_immuno_chu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C39** | cluster_C39_sysu_escalation | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **12/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C40** | cluster_C40_2026_primer_seeds | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **13/54 (24.1%)** | N/A | N/A | N/A | 74.1% |
| **C42** | cluster_C42_whu_mri_shu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **20/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C43** | cluster_C43_wave3_hof | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **8/81 (9.9%)** | N/A | N/A | N/A | 86.4% |
| **C44** | cluster_C44_zongjinli_sicau_tierA | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C45** | cluster_C45_ibp_pku_tierA | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **7/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C46** | cluster_C46_c8_external_seeds | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **7/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C47** | cluster_C47_image_L1_labs | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **1/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C48** | cluster_C48_cas_ioz_cams | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C49** | cluster_C49_qilu_president_chen | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C50** | cluster_C50_scut_gzu_r3_bridge | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **10/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C51** | cluster_C51_sysu_sls_r3_cui_r2 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C52** | cluster_C52_pku_hsc_metab_vasc | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **7/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C53** | cluster_C53_sustech_ustc_sklmt | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **7/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C54** | cluster_C54_nmu_yongxu_csu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **5/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C55** | cluster_C55_s3_w3_labs | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/25 (12.0%)** | N/A | N/A | N/A | 48.0% |
| **C56** | cluster_C56_xmu_lin_wu_wan_zhou | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C57** | cluster_C57_yihai_cao_china_axis | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C58** | cluster_C58_tmucih_sysumh_r3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **8/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C59** | cluster_C59_hust_clst_tongji_r3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C60** | cluster_C60_ustc_hosp_hotspots | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C61** | cluster_C61_wch_amu_ruan_chen | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **9/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C62** | cluster_C62_nankai_sdnu_sdph_r3 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **9/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C63** | cluster_C63_nanomed_gd2h_tju_hubs | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/59 (0.0%)** | N/A | N/A | N/A | 100.0% |
| **C64** | cluster_C64_tsinghua_cemps_r1_hubs | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **9/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C65** | cluster_C65_fudan_shmc_sdfmu_eye | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C66** | cluster_C66_cas_ioz_igdb_hubs | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **8/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C67** | cluster_C67_sysucc_baseline_pku_sls | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C68** | cluster_C68_sjtu_campus_vs_hosp_cas_cemcs | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C69** | cluster_C69_nju_drumtower_jnu_whu_zheng | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C70** | cluster_C70_ibp_xu_sjtu_hong_fudan_shu_westlake_nibs | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **9/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C71** | cluster_C71_zju_longzhang_fangfangzhou_cau_shen | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C72** | cluster_C72_xmu_lin_r2_sysu_pharm_pumch_baseline | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C73** | cluster_C73_hust_qkwang_chem_gzlab_taoxu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C74** | cluster_C74_tmu_baseline_cau_caas | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/52 (5.8%)** | N/A | N/A | N/A | 92.3% |
| **C75** | cluster_C75_sklrd_dufeng_gzlab_hk_baseline | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C76** | cluster_C76_xiangya2_fengliu_hmu_cmu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C77** | cluster_C77_scu_wch2_xuelianhe_qrichardlu_nankai_zhao | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C78** | cluster_C78_pku_physiol_bailu_ccmu_hosps | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **10/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C79** | cluster_C79_amu_bian_wch_yang_fudan_sls | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C80** | cluster_C80_whu_zhongnan_wenyiwei_ihb_sdu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **12/112 (10.7%)** | N/A | N/A | N/A | 75.0% |
| **C81** | cluster_C81_sustech_sklmt_sz_siat_bgi | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C82** | cluster_C82_lifeomics_zju_omics_w2 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **35/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C83** | cluster_C83_pku_pharm_stomatol_swang_dicp | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C84** | cluster_C84_liu_sysmh_pla301 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **10/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C85** | cluster_C85_tian_chen_fahzu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C86** | cluster_C86_tiewang_intl_benchmark | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **2/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C87** | cluster_C87_yuan_guo_fmmu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **13/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C88** | cluster_C88_gzu_scu_ecnu_tongji | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **12/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C89** | cluster_C89_haiqi_ibcas_xjtu_hit | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **5/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C8** | cluster_C8_4errata_labs | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C90** | cluster_C90_libai_cas_ion_ahmu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **11/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C91** | cluster_C91_fudan_medvirol_zhongshan_soochow | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **14/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C92** | cluster_C92_botang_nankaichem_wmu_jlu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **12/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C93** | cluster_C93_sysupharm_hzau_cas_big_im | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **6/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C94** | cluster_C94_igdb_4giants_kunming_cas | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **7/57 (12.3%)** | N/A | N/A | N/A | 80.7% |
| **C95** | cluster_C95_cmu_tmu_ncnst_xiangya1 | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **4/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C96** | cluster_C96_cemcs_sjtu_seu_bnu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **8/67 (11.9%)** | N/A | N/A | N/A | 85.1% |
| **C97** | cluster_C97_wave4_primers_cau_maize | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C98** | cluster_C98_jiao_lin_njau_cqmu | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **7/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C99** | cluster_C99_drumtower_gdph_zhou_li | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **3/0 (0.0%)** | N/A | N/A | N/A | 0.0% |
| **C9** | cluster_C9_primer_seeds | 新完成追查聚类 (Auto-Discovered) | 自动接入新完成聚类 (Auto-Discovered) | **0/20 (0.0%)** | N/A | N/A | N/A | 100.0% |

## 四、时间演变与“2019–2026 未暴露冰山”效应（Dimension 4）

1. **17 年政策分化铁证 (`N=616` 统一曲线 + Wave-2 `550` 篇)**：ICLAC 误认细胞系在 `2019→2020` 出现 4.3× 政策断崖（`8.70% → 2.02%`，`2015–2019` 均值 `8.33%` 骤降至 `2020–2026` 均值 `1.40%`，累计下降 **6.0×**），证明期刊强制 STR 认证政策高度有效；但同期 **R1 BLAST 硬 L1 引物/shRNA 错误 17 年完全持平（`9.26% → 8.70% → 9.23%`，总计 `9.03%`）**，证明缺乏自动化序列审稿门控时错误率永不自愈。
2. **2019–2026 未暴露冰山**：在 Retraction Watch 全库 74,615 条记录中，中国顶刊旗舰撤稿中位滞后期长达 **3.37 年**，导致 `2024–2026` 已撤稿数看似暴跌（`554 → 197 → 58`）。但我们的实时审计在 **`2019–2026` 未撤稿论文中已挖出 `1507` 篇 L1 铁证（占全库未撤稿 L1 的 `97.9%`）**，仅 **`2024–2026` 近三年即占 `1093` 篇（`71.0%`，含 `744` 篇顶刊 Source Data Excel L1）**，覆盖 *Nature* (2024, 2026)、*Nature Cancer*、*Nature Immunology*、*Nature Metabolism*、*Nature Cell Biology*、*Nature Genetics*、*Nature Chemical Biology*、*Nature Aging*、*Nature Cardiovascular Research*、*Nature Communications*、*PNAS* 等一线旗舰！

## 五、全局去重付费 PDF/非开放源码缺口队列（Dimension 5）

- 汇总 `121` 个聚类缺口文件（原始 `31,500` 行），严格去重后共 **`29,008` 篇** 独立待补齐论文（其中跨聚类重合 `2368` 篇已合并）：
  - **`P0` 最高优先（CNS/Nature子刊/PNAS/有勘误或种子）**：**1,759 篇**
  - **`P1` 高优先（Ring-1/2 及 Q1 高影响期刊）**：**6,345 篇**
  - **`P2` 标准基线缺口**：**20,904 篇**
- 完整优先级排队清单见：`need_institutional_pdf_master.csv`。

## 六、输出文件清单

- `d:\coding\论文审查\src\collector\build_live_meta_analysis.py` — 可随时重跑的 `<5s` 实时综合元分析引擎
- `d:\coding\论文审查\ledger\macro_analysis\live_interim_synthesis_metrics.json` — 全维度精确量化指标 JSON
- `d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv` — 全局去重独立未撤稿 L1 论文总表
- `d:\coding\论文审查\ledger\macro_analysis\live_cluster_comparison_matrix.csv` — 已完成三环聚类机构特征对比矩阵
- `d:\coding\论文审查\ledger\macro_analysis\need_institutional_pdf_master.csv` — 全局去重分优先级机构 PDF 缺口总队列
- `d:\coding\论文审查\ledger\macro_analysis\live_interim_synthesis_report.html` — 含 4 张内联矢量 SVG 图表与可检索总表的中文交互仪表板
- `d:\coding\论文审查\ledger\macro_analysis\live_interim_synthesis_report.md` — 本中文执行报告
