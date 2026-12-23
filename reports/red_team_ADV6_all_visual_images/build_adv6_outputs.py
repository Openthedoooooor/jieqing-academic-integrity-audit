import csv, json, os

OUT_DIR = r'D:\coding\论文审查\reports\red_team_ADV6_all_visual_images'

with open(os.path.join(OUT_DIR, 'visual_39_with_proofs.json'), 'r', encoding='utf-8') as f:
    vis = {r['idx']: r for r in json.load(f)}
with open(os.path.join(OUT_DIR, 'r1_api_verification.json'), 'r', encoding='utf-8') as f:
    api = {r['idx']: r for r in json.load(f)}

# Explicit per-paper adversarial adjudication grounded in visual plate inspection + R1 API notice/caption checks
# Format: idx: (verdict, claimed_panels, caption_verified_panels, reason_cn)
ADJ = {
    1:  ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.11 PI3K / Fig.12 AKT / Fig.14 MMP-2 / Fig.15 MMP-9 (6 overlaps)',
         'Fig.11 PI3K (siLINC+EGFR) vs Fig.12 AKT (NC); Fig.14 MMP-2 (siLINC) vs Fig.15 MMP-9 (siLINC); Fig.12 NC vs BL; Fig.14 BL vs NC',
         '无损PDF证实6处IHC局部重叠；含同蛋白内不同处理组(NC vs BL)重叠(145/146, 80/84内点)，排除单纯连续切片解释，期刊无勘误/撤稿'),
    2:  ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.5D vs Fig.6D (H&E); Fig.5F vs Fig.6F (KM survival)',
         'Fig.5D vs Fig.6D DMOG+Vehicle (1.102x重裁+#重标); Fig.5F DMOG+mKLF4 vs Fig.6F DMOG+Pravastatin KM曲线',
         '虽Fig.5D/6D均为DMOG+Vehicle，但存在1.102倍重裁及#号重标；更关键的是Fig.5F与6F两种完全不同疗法(质粒vs普伐他汀)的KM生存曲线100%阶梯重合'),
    3:  ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.7H (MCF7) vs Fig.7I (BT-474)',
         'Fig.7H (MCF7) vs Fig.7I (BT-474) 全部6条Co-IP/Input WB条带',
         '作者官方MOESM1_ESM.docx原始扫描证实BT-474位于第5-8泳道且条带明显不同，但正式发表Fig.7I误贴了Fig.7H MCF7第1-4泳道'),
    4:  ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.1P Polyplex N/P 10:1 vs 5:1',
         'Fig.1P N/P 10:1 vs 5:1 (eGFP荧光视野)',
         '79.7%视野平移重叠(184/192内点, Raw-NCC=0.940)并伴1.44倍亮度增益及比例尺偏移，图1Q/R却据此宣称****P<0.0001'),
    5:  ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.4G Fenofibrate 0 uM vs 5 uM',
         'Fig.4G Fenofibrate 0 μM vs 5 μM (转置荧光视野)',
         '不同药物浓度组经转置复用同一荧光视野(164/172内点, 误差0.48px, Green-NCC=0.9573)，右侧柱图宣称***差异'),
    6:  ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.7d Surufatinib Last test vs Chemo+Surufatinib Day 0',
         'Fig.7d 第7列第2行 (GPR34a+Surufatinib Last test) vs 第8列第1行 (GPR34a+Chemo+Surufatinib Day 0)',
         '正交胰腺肿瘤超声图像在不同治疗组与不同时间点像素级重合，叠加图肿瘤边界及周围解剖完全一致'),
    7:  ('🟠 QUALIFIED_WEAK_OR_SHARED_CONTROL',
         'Fig.4K NC vs Fig.5H NC mimics',
         'Fig.4K NC vs Fig.5H NC mimics (管形成图像)',
         '两图文字标签均为阴性对照(NC / NC mimics)，存在未披露共享对照可能；但柱图定量(~55 vs ~22 mm/mm², ~48 vs ~180 tubes)矛盾，保守降级为🟠待原始数据核查'),
    8:  ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.2C Scr siRNA (cross-paper vs 2024 MedComm Fig.7F)',
         'Fig.2C Scr siRNA (IOVS 2025) vs Fig.7F M3 OE (MedComm 2024)',
         '跨论文将主动过表达组(M3 OE)荧光视野复用为阴性对照(Scr siRNA)；2025勘误PMC12155654仅修正Fig.1B DAPI，未修复Fig.2C（半修补勘误）'),
    9:  ('🟠 QUALIFIED_WEAK_OR_SHARED_CONTROL',
         'Fig.3G vs Fig.6C (WT on SS)',
         'Fig.3G WT on SS (n=77) vs Fig.6C WT on SS (n=94, 偏黄白平衡)',
         '确为同一线虫明场图像(380内点)并带黄色色偏，但两图标签均为同一条件WT on SS；属未披露同条件代表图复用/批次n不一致，保守降级为🟠'),
    10: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.7F M3 OE (cross-paper vs 2025 IOVS Fig.2C)',
         'Fig.7F M3 OE (MedComm 2024) vs Fig.2C Scr siRNA (IOVS 2025)',
         '跨论文配对确认：约40-50个细胞核EdU/DAPI位置完全重合(Bio-HP-NCC=0.9282, Scale=1.79x)，MedComm本身无勘误'),
    11: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.1I Alp vs Bmp2 qRT-PCR',
         'Fig.1I Alp vs Bmp2 (5/6柱高与误差棒像素一致)',
         '300-DPI无损PDF证实两独立基因柱状图5/6柱完全一致；2025勘误PMC12336448仅修正Fig.6H，未涉及Fig.1I（半修补勘误）'),
    12: ('🟠 QUALIFIED_WEAK_OR_SHARED_CONTROL',
         'Fig.5B vs Fig.6A (Fabp1^dIE Oil Red O)',
         'Fig.5B Fabp1^ΔIE (15周HFD, n=7-8) vs Fig.6A Fabp1^ΔIE Vehicle (16周HFD, n=5)',
         '确为同一Oil Red O视野(317内点, ECC NCC=0.953)，但因两组均属Fabp1^ΔIE HFD无药物干预对照，保守降级为🟠待原始数据核查'),
    13: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.2G vs Fig.3C (4-lane Western blot)',
         'Fig.2G (Spike WT/R685A) vs Fig.3C (siCONTROL/siFURIN)',
         '同一4泳道WB条带及背景污迹跨遗传突变与siRNA敲低复用(248内点, NCC=0.9817)；2025更正PMC12321135仅补基金号，未修正图片'),
    14: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.4C vs Fig.6C (3-ch BODIPY transposed)',
         'Fig.4C (TAM sgRelB+TAM) vs Fig.6C (TAM SN52+TAM) 三通道转置',
         'CRISPR敲除与肽抑制剂两个独立实验组三通道完全转置重合，且两图50 μm比例尺均呈直立放置'),
    15: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.1b (+RTX) vs Fig.7b (+Fer-1) Plasma BUN',
         'Fig.1b (2K1C+HHcy+RTX) vs Fig.7b (2K1C+HHcy+Fer-1)',
         '全部5组30个小鼠散点、柱高与误差棒像素级一致(190/246内点, 误差0.20px)，仅x轴标签RTX改为Fer-1，期刊无勘误'),
    16: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.1b vs Fig.5a (VB lung histology)',
         'Fig.1 VB (Control) vs Fig.5 (anti-IL5/depletion) 肺组织切片',
         '198内点(99.0%)肺泡结构像素级重合；2023勘误10.1038/s41392-023-01698-9仅修Fig.5f与Fig.7e框线，未修复此pair（半修补勘误）'),
    17: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.5D intra-grid (ZO-1 vs ZO-2)',
         'Fig.5D 6×6免疫荧光网格内两处跨蛋白/跨处理组图像克隆',
         '100%像素级重复(Raw-NCC=0.9993)跨越不同目标蛋白及不同药物处理组，期刊无勘误'),
    18: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.1f vs Fig.4i (lung IF)',
         'Fig.1f (MASCp6) vs Fig.4i (MASCp6+saline)',
         '169内点(99%)、约1.2倍裁切放大但两图却标注物理矛盾的相同200 μm比例尺，期刊无勘误'),
    19: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.1e (ChIP) vs Fig.1f (Re-ChIP)',
         'Fig.1e (ChIP) vs Fig.1f (Re-ChIP) 全部12柱与48散点',
         '缩放0.926倍后全部48个随机抖动散点完全重合(465/720内点)；2022勘误PMC9069187仅修Fig.4g Imatinib，未涉及Fig.1e/1f（半修补勘误）'),
    20: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.3A vs Fig.6A-down (KM survival)',
         'Fig.3A (双基因风险模型OS, p=5.64e-14) vs Fig.6A下图 (声称GEPIA2 HCST DFS)',
         '原封不动复制KM曲线及22个风险表计数，仅将Y轴Survival probability改为Survival rate，期刊无勘误'),
    21: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.3B vs Fig.3C (bar chart)',
         'Fig.3B (肝脏面积 % of control) vs Fig.3C (GFP荧光强度 % of control)',
         '300-DPI原始PDF实测5/5柱高及5/5 SD误差棒Δ=0 px(Raw-NCC=0.99024)，两项物理独立指标完全像素级复制，期刊无勘误'),
    22: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.7a Cat vs Dog & Rat vs Rabbit',
         'Fig.7a 猫(深红)与狗(橙色)21个箱线图一致; 大鼠与兔20/20 n数一致',
         '官方Figure 7.xlsx Source Data数学证伪猫/狗分布迥异及兔真实n完全不同，属明确视觉-数据不符，期刊无勘误'),
    23: ('🟠 QUALIFIED_WEAK_OR_SHARED_CONTROL',
         'Fig.6i Day 1 Con vs IgG',
         'Fig.6i Day 1 Col 1 (Con) vs Col 4 (IgG) 单细胞克隆球',
         '虽边缘光环及纹理匹配高(66内点, NCC=0.986)，但属低纹理极小单克隆视野且为Con vs IgG，维持独立复核建议降级为🟠'),
    24: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.6D iNOS (MSCs CM) vs CD206 (PF CM)',
         'Fig.6D 上行iNOS/DAPI (MSCs CM) vs 下行CD206/DAPI (PF CM)',
         '相反M1/M2极化标志物且不同处理组，但DAPI与绿色通道均像素级重合(DAPI NCC=0.9910, Green NCC=0.9802)'),
    25: ('🟠 QUALIFIED_WEAK_OR_SHARED_CONTROL',
         'Fig.3A Ctrl vs Fig.5F Ctrl (TUNEL)',
         'Fig.3A Ctrl vs Fig.5F Ctrl (肝切片TUNEL染色)',
         '确为同一肝组织切片视野且比例尺一致，但两图标签均为Ctrl（同模型对照组），属未披露共享对照可能，保守降级为🟠'),
    26: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.4I (HepG2) vs Supp (SMMC-7721)',
         'Fig.4I HepG2 vs 补图 SMMC-7721 (另含p20G vs p24G等)',
         '跨不同细胞系(HepG2 vs SMMC-7721)复用同一细胞染色视野，叠加图细胞分布逐点一致，期刊无勘误'),
    27: ('🔵 ALREADY_CORRECTED_EOC_OR_RETRACTED',
         'Fig.2b vs Fig.4b (transposed)',
         'Fig.2b (control inhibitor) vs Fig.4b (transwell, 转置)',
         '虽图像转置复用清晰，但期刊已发表勘误10.1038/s41419-019-2096-x (PMID 31719521)明确替换修正Fig. 4，按红队准则归为🔵'),
    28: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.3 FACS C vs D',
         'Fig.3C (Control) vs Fig.3D (pre-NC+anti-NC) FACS散点图',
         'FACS散点云及四个象限百分比(8.9%/16.2%/62.2%/19.7%)100%重合；2019勘误10.1038/s41419-019-1865-x仅修Fig.6H，未修Fig.3（半修补勘误）'),
    29: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.2C shNC vs Fig.6C shTAZ-pEX3-AREG',
         'Fig.2C (A549 shNC) vs Fig.6C (A549 d:shTAZ-pEX3-AREG) Transwell',
         '同一A549迁移视野平移约60%重叠(159内点)且独立贴上两个直立200 μm比例尺，期刊无勘误'),
    30: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.4 vs Fig.5 (3 crystal-violet pairs)',
         'Fig.4 TANs vs TANs+IgG (62°, 224内点); Fig.4 MKN45 vs MKN74 (96内点); Fig.4 TANs+IgG vs Fig.5 TANs+DMSO (25°)',
         '3处跨细胞系/跨处理组结晶紫旋转/平移重叠无可争议；2019更正10.1186/s13046-019-1168-1仅改作者顺序与单位，未修图'),
    31: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.6A PCNA (XAV939 vs LL-37+XAV939)',
         'Fig.6A PCNA行 (XAV939 vs LL-37+XAV939)',
         '局部角落明确重叠(46内点=97.9%, OV-NCC=0.956)；2023勘误PMC10334840仅修正Ki67行，漏修PCNA行（半修补勘误）'),
    32: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.1d (Human AF) vs Fig.3a (Rabbit ATG7-OE)',
         'Fig.1d 人类房颤心房 vs Fig.3a 兔ATG7过表达心房 (ATG7 IHC)',
         '跨物种(人vs兔)复用同一心脏ATG7 IHC切片平移重叠(140内点, NCC=0.8715)，期刊无勘误'),
    33: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.5C (TNF-a) vs Fig.6C (CD36)',
         'Fig.5C (TNF-α, B group) vs Fig.6C (CD36, B group, 1.195x放大)',
         '跨蛋白重染色/缩放复用(45内点)，且Fig.6D图注自身笔误写为"CD36 in Figure 5C"形成佐证，期刊无勘误'),
    34: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.2a (NLRP3 KO+BSA) vs Fig.5c (WT AGEs+NAC)',
         'Fig.2a (NLRP3 KO+BSA, n=5) vs Fig.5c (WT AGEs+NAC, n=6) TUNEL',
         '跨基因型与处理组复用同一胰岛DAPI/TUNEL视野(380内点覆盖100+细胞核)，期刊无勘误'),
    35: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.3C Panel 2 vs Panel 3 (TEM)',
         'Fig.3C 2(Self-assembled) vs 3(Re-dissolved) TEM胶束图像',
         '平移并1.17倍放大同一TEM显微图(169内点, Raw=0.9054)，与正文宣称冻干复溶后独立表征相悖，期刊无勘误'),
    36: ('🟠 QUALIFIED_WEAK_OR_SHARED_CONTROL',
         'Fig.1A (T/H/H-B16F0 control) vs Fig.7D (uninoculated control)',
         'Fig.1A T/H/H-B16F0 control vs Fig.7D uninoculated control (旋转270°)',
         '确为同一肺H&E切片旋转270°(349内点)，虽涉及旋转且名义对照不同(T/H/H-B16F0 vs uninoculated)，仍属control标签范畴，保守标🟠'),
    37: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.1a Control vs T/H/H (rot 180)',
         'Fig.1a Control (左上) vs T/H/H (右上) SA-β-gal染色',
         '对照组与实验组旋转180°复用同一视野(316内点, NCC=0.797)，相邻柱图却宣称Control ~3% vs T/H/H ~6% (*P<0.05)'),
    38: ('🔴 PRIORITY_CONFIRMED_IMAGE_DUP',
         'Fig.1c PEPCK(-)/PEPCK(+)/G6Pase(-) & Fig.2c 11b-HSD1',
         'Fig.1c PEPCK(-), PEPCK(+), G6Pase(-) 及 Fig.2c 11β-HSD1 四向IHC复用',
         '4向平移复用跨越Fasting(-/+)及3种不同蛋白(382内点, 154内点)，期刊无勘误/撤稿'),
    39: ('🔵 ALREADY_CORRECTED_EOC_OR_RETRACTED',
         'Fig.1e vs Fig.5a (旧标签错误)',
         'Fig.1f (Control) vs Fig.5a (Control) 【子图标签已修正: 1e→1f】',
         '原PDF p.3/p.6人工核验确认实为Fig.1f Control(非旧报告所写Fig.1e)与Fig.5a Control重叠；且期刊已于2025-08-15发表EoC (10.1038/s41467-025-62941-1)'),
}

assert set(ADJ.keys()) == set(range(1, 40)), 'Missing idx!'

rows = []
counts = {}
for idx in range(1, 40):
    v = vis[idx]
    a = api[idx]
    verdict, claimed, verified, reason = ADJ[idx]
    counts[verdict] = counts.get(verdict, 0) + 1
    proof_exists = bool(v.get('matched_imgs')) and all(os.path.exists(p) for p in v['matched_imgs'][:1])
    rows.append({
        'idx': idx,
        'doi': v['doi'],
        'pmid': a.get('resolved_pmid') or v.get('pmid') or '',
        'journal': v['journal'],
        'year': v['pub_year'] or a.get('cr_year') or '',
        'verdict': verdict,
        'biblio_status': a.get('biblio_status', 'UNKNOWN'),
        'claimed_panels': claimed,
        'caption_verified_panels': verified,
        'proof_jpg_exists': 'YES' if proof_exists else 'NO',
        'reason_cn': reason,
    })

csv_path = os.path.join(OUT_DIR, 'adv6_verdicts.csv')
with open(csv_path, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

n_red = counts.get('🔴 PRIORITY_CONFIRMED_IMAGE_DUP', 0)
n_org = counts.get('🟠 QUALIFIED_WEAK_OR_SHARED_CONTROL', 0)
n_blu = counts.get('🔵 ALREADY_CORRECTED_EOC_OR_RETRACTED', 0)
n_fp  = counts.get('❌ RETRACT_CLAIM_FP', 0)

summary = {
    'total_visual_l1_audited': len(rows),
    'counts_by_verdict': {
        'PRIORITY_CONFIRMED_IMAGE_DUP': n_red,
        'QUALIFIED_WEAK_OR_SHARED_CONTROL': n_org,
        'ALREADY_CORRECTED_EOC_OR_RETRACTED': n_blu,
        'RETRACT_CLAIM_FP': n_fp,
    },
    'active_survival_rate_pct': round(100.0 * (n_red + n_org) / len(rows), 1),
    'strict_priority_rate_pct': round(100.0 * n_red / len(rows), 1),
    'false_positive_rate_pct': round(100.0 * n_fp / len(rows), 1),
    'retract_claim_fp_dois': [r['doi'] for r in rows if r['verdict'].startswith('❌')],
    'already_corrected_or_eoc_dois': [r['doi'] for r in rows if r['verdict'].startswith('🔵')],
    'qualified_downgraded_dois': [r['doi'] for r in rows if r['verdict'].startswith('🟠')],
    'subpanel_label_fixes': [
        {
            'idx': 39,
            'doi': '10.1038/ncomms2282',
            'pmid': '23250412',
            'old_label': 'Fig. 1e vs Fig. 5a',
            'corrected_label': 'Fig. 1f Control vs Fig. 5a Control',
            'evidence': 'Direct visual check of original PDF p.3 (23250412_p03.jpg) vs p.6 (23250412_p06.jpg)',
        }
    ],
    'half_patched_errata_kept_red': [
        {'idx': 8,  'doi': '10.1167/iovs.66.4.26',        'erratum': 'PMC12155654 (fixed Fig.1B DAPI only; missed Fig.2C cross-paper dup)'},
        {'idx': 11, 'doi': '10.1111/cpr.13474',           'erratum': 'PMC12336448 (fixed Fig.6H only; missed Fig.1I Alp vs Bmp2)'},
        {'idx': 13, 'doi': '10.1371/journal.ppat.1011789','erratum': 'PMC12321135 (Funding statement only; missed Fig.2G vs Fig.3C WB)'},
        {'idx': 16, 'doi': '10.1038/s41392-023-01634-x',  'erratum': '10.1038/s41392-023-01698-9 (fixed Fig.5f/7e only; missed Fig.1 VB vs Fig.5)'},
        {'idx': 19, 'doi': '10.1002/advs.202101957',      'erratum': 'PMC9069187 (fixed Fig.4g Imatinib only; missed Fig.1e vs Fig.1f)'},
        {'idx': 28, 'doi': '10.1038/s41419-019-1631-0',   'erratum': '10.1038/s41419-019-1865-x (fixed Fig.6H only; missed Fig.3C/3D FACS)'},
        {'idx': 30, 'doi': '10.1186/s13046-018-1003-0',   'erratum': '10.1186/s13046-019-1168-1 (author order/affiliation only; missed Fig.4/5)'},
        {'idx': 31, 'doi': '10.7150/thno.30726',          'erratum': 'PMC10334840 (fixed Fig.6A Ki67 only; missed Fig.6A PCNA)'},
    ],
}

json_path = os.path.join(OUT_DIR, 'adv6_summary.json')
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

# Write concise executive Chinese Markdown report
md = []
md.append('# Red-Team ADV-6：全部 39 篇视觉图像重复 L1 论文对抗性红队复核报告\n')
md.append('> **数据源**：`ledger/macro_analysis/live_unique_l1_papers_master.csv`（筛选 `l1_modalities` 含 `Image Forensics (CV / GPU)`，共 **39 篇**；**39/39 全部具备本地证据图**）')
md.append('> **核查手段**：R1 实时 Crossref + PubMed E-utilities + PMC XML + 出版社勘误全文核验 **+** 全部 39 篇本地拼版证据图逐张人工/视觉复核 **+** 关键页原版 PDF 交叉检验（`23250412_p03.jpg` / `p06.jpg`）。\n')
md.append('## 一、核心裁决汇总\n')
md.append('| 裁决等级 | 篇数 | 占比 | 含义 |')
md.append('|---|---:|---:|---|')
md.append(f'| 🔴 `PRIORITY_CONFIRMED_IMAGE_DUP` | **{n_red}** | {100*n_red/39:.1f}% | 跨实验条件/处理组/物种/蛋白/相反标志物明确重叠，标签核验准确且未被对应勘误/撤稿修复（含 8 篇「半修补勘误」） |')
md.append(f'| 🟠 `QUALIFIED_WEAK_OR_SHARED_CONTROL` | **{n_org}** | {100*n_org/39:.1f}% | 视觉重合真实存在，但属极小单克隆视野或同名对照（`NC`/`WT on SS`/`Ctrl`/`control`）复用，保守降级待原始高分图核查 |')
md.append(f'| 🔵 `ALREADY_CORRECTED_EOC_OR_RETRACTED` | **{n_blu}** | {100*n_blu/39:.1f}% | 期刊已发表针对性更正或编辑部关注声明（EoC），移出新发现未处理计数 |')
md.append(f'| ❌ `RETRACT_CLAIM_FP` | **{n_fp}** | {100*n_fp/39:.1f}% | 假阳性（未发现任何同视野多通道荧光、显式披露共享对照、合法放大插图或视觉匹配失败） |')
md.append(f'| **合计 / 未处理存活率** | **39** | **94.9%** | `🔴+🟠 = 37/39 (94.9%)`；严格 `🔴 = 31/39 (79.5%)`；真假阳性率 `0/39 (0.0%)` |\n')

md.append('## 二、关键红队拦截与标签修正清单\n')
md.append('### 1. ❌ 撤销假阳性（`RETRACT_CLAIM_FP`）：**0 篇**\n')
md.append('全部 39 篇证据图均经逐张目视核验，**无一例**为同视野多通道荧光误报、显式披露共享对照、合法局部放大插图或视觉失配。\n')

md.append('### 2. 🔵 已有期刊正式处理（`ALREADY_CORRECTED_EOC_OR_RETRACTED`）：**2 篇**\n')
md.append('- **`#27` `10.1038/s41419-019-1437-0`**（*Cell Death Dis* 2019, PMID `30792382`）：期刊于 2019-11-12 发表勘误 `10.1038/s41419-019-2096-x`（PMID `31719521`），明确替换修正了 **Figure 4**（与本发现 `Fig. 2b vs Fig. 4b` 重叠直接相关），保守归为 `🔵`。')
md.append('- **`#39` `10.1038/ncomms2282`**（*Nat Commun* 2012, PMID `23250412`）：期刊已于 2025-08-15 发表 **Editorial Expression of Concern**（`10.1038/s41467-025-62941-1`, PMID `40817264`）。**同时抓获 1 处子图标签错误**（见下）。\n')

md.append('### 3. 🏷️ 子图标签修正：**1 篇**\n')
md.append('- **`#39` `10.1038/ncomms2282`**（PMID `23250412`）：旧证据图文件名及横幅误写为 `Fig. 1e vs Fig. 5a`。经核查原版 PDF 第 3 页（`23250412_p03.jpg`）与第 6 页（`23250412_p06.jpg`），实为 **`Fig. 1f Control` vs `Fig. 5a Control`**。\n')

md.append('### 4. 🟠 保守降级（`QUALIFIED_WEAK_OR_SHARED_CONTROL`）：**6 篇**\n')
for r in rows:
    if r['verdict'].startswith('🟠'):
        md.append(f"- **`#{r['idx']:02d}` `{r['doi']}`**（*{r['journal']}* {r['year']}, PMID `{r['pmid']}`）：{r['caption_verified_panels']} — {r['reason_cn']}")

md.append('\n### 5. 📌 核验确认的 8 篇「半修补/无关勘误」（保留 🔴）\n')
for h in summary['half_patched_errata_kept_red']:
    md.append(f"- **`#{h['idx']:02d}` `{h['doi']}`**：`{h['erratum']}`")

md.append('\n## 三、全部 39 篇视觉图像 L1 逐篇裁决总表\n')
md.append('| # | DOI | PMID | 期刊 | 年份 | 期刊状态 | 裁决 | 核验后图号 | 证据图 | 核心依据 |')
md.append('|---:|---|---|---|---:|---|---|---|---|---|')
for r in rows:
    short_v = r['verdict'].split()[0]
    md.append(f"| {r['idx']} | `{r['doi']}` | `{r['pmid']}` | {r['journal'][:22]} | {r['year']} | {r['biblio_status']} | {short_v} | {r['caption_verified_panels']} | {r['proof_jpg_exists']} | {r['reason_cn']} |")

md_path = os.path.join(OUT_DIR, 'ADV6_REPORT.md')
with open(md_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(md) + '\n')

print('WROTE:', csv_path, json_path, md_path)
print('COUNTS:', json.dumps(summary['counts_by_verdict'], ensure_ascii=False))
print('SURVIVAL RATE:', summary['active_survival_rate_pct'], '% | STRICT RED:', summary['strict_priority_rate_pct'], '% | FP:', summary['false_positive_rate_pct'], '%')
