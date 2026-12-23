import csv
import json
import os
from collections import Counter, defaultdict

OUT_DIR = r'd:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census'
TARGETS = json.load(open(os.path.join(OUT_DIR, 'adv14_targets_enriched.json'), encoding='utf-8'))
EV_LIST = json.load(open(os.path.join(OUT_DIR, 'adv14_r2_evidence.json'), encoding='utf-8'))
EV_BY_DOI = {e['doi'].lower().strip(): e for e in EV_LIST}

# Complete 56/56 hostile red-team verdicts:
# index (1-based) -> (verdict, reason_code, evidence_note_zh)
VERDICTS = {
    1:  ('🔴 PRIORITY_CONFIRMED', 'MULTIGROUP_DUPLICATION_AND_NEGATIVE_HR_CI', 'Table 3 XML核实：low expression HR=0.8 (−0.280–1.880) 含不可能负CI下限；且4组二分法共用2/11 (395/648) 并重复相同HR/CI/I2/P，paper与survival curve数值倒置。'),
    2:  ('❌ RETRACT_CLAIM_FP', 'YES_NO_RATIO_PARSED_AS_K_OVER_N_FP', 'Table 1 XML核实：Smoking Status "94/350 (21.2%)" 实为 Yes/No 计数比 (94+350=444，94/444=21.17%)，四列均精确匹配 (56/401=13.97%, 61/317=19.24%, 211/1162=18.16%)；Drinking Status 同理。正则误将 Yes/No 当作 k/N 分数。'),
    3:  ('🔴 PRIORITY_CONFIRMED', 'ACCURACY_OUTSIDE_SENS_SPEC', 'Table 3 XML核实：Test cohort Clinical 模型 Accuracy=0.61，严格低于 [Sens=0.67, Spec=0.81] 下限 0.06（n=27下精确Accuracy应为21/27=0.778）。'),
    4:  ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'OR_PAIRED_WITH_LOG_BETA_CI', 'Table 2 XML核实：NLR/ESR/Hemoglobin/Albumin 4行将指数化OR与未指数化log-odds(β)的95%CI并列 (如 exp(0.06–0.21)=1.06–1.23 包含1.15)，且Albumin存在排版黏连"−0.040.19–-0.11"。属真实发表格式混淆错误，非造假。'),
    5:  ('🔴 PRIORITY_CONFIRMED', 'CLONE_WITHIN_TABLE_ROW', 'TABLE 4 XML核实：独立生物标志物 NLR 与 SIRI 的 Tertile 2/3 共24/24个3位小数 OR 与 95%CI 完全逐字克隆（仅 Model 1 T3 P值从 0.001** 改为 <0.001***）。'),
    6:  ('🔴 PRIORITY_CONFIRMED', 'EXP_BETA_SIGN_FLIP_AND_YOUDEN_ERROR', 'TABLE 5 XML核实：APACHE II (B=0.061, HR=0.941=exp(-0.061)) 与 GDF-15 (B=1.021, HR=0.360=exp(-1.021)) 符号相反；TABLE 3 GDF-15 Youden=0.569 vs 精确 0.626。'),
    7:  ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'SINGLE_COPY_PASTE_PVAL_AND_CI_TYPO', 'Table 1 XML核实：Zinc Q3 Model 2 打印 0.68 (0.53–0.88), P=0.121*（复制了上一行Q2的0.121且仍带显著星号）；Iron Q4 Model 3 打印 1.06 (0.20–1.42)（疑为typo）。'),
    8:  ('🔴 PRIORITY_CONFIRMED', 'CLONE_WITHIN_TABLE_ROW', 'Table 3 XML核实：RoB 2 high risk 与 Control type 两行全部4列后验统计量逐位相同 (0.008 (−0.186 to 0.206), −0.02, 101.05, 0.30/0.3 (0.17 to 0.43))，小数位差异表明人工抄录/粘贴。'),
    9:  ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'SYSTEMATIC_FIND_REPLACE_TYPESETTING_ERROR', 'Tables 5/7/9/10 XML核实：所有尾部".00"数值均精确放大10倍 (1000.00%, 370.00%, 40.00, 20.00, 140.00, 30.00, 00.00)，属典型排版/查找替换脚本错误，非人为造假。'),
    10: ('🔴 PRIORITY_CONFIRMED', 'MR_EXP_BETA_SIGN_FLIP_9_OF_20', 'Table 3 XML核实：9/20 行 MR 结果出现正 β 搭配 OR=exp(−β)<1（如 Leucine MR Egger β=0.063, OR=0.939；Isoleucine MR Egger β=0.047, OR=0.954），因果方向与 β 符号相反。'),
    11: ('🔴 PRIORITY_CONFIRMED', 'F1_EXCEEDS_MAX_P_R', 'Table 5 XML核实：LSTM Physical Frailty 报告 Acc=50.00%, P=25.00%, R=50.00%, F1=54.16%（违反 F1<=max(P,R)=50.00%，且54.16%恰好等于同表TST Concern About Falling 的 F1=54.16%）。'),
    12: ('🔴 PRIORITY_CONFIRMED', 'MR_MEDIATION_STRUCTURAL_CONTRADICTION', 'Table 3 XML核实：R05 Smoking->MV-Age->COVID-19 将总效应C (2.289, β=0.828) 逐字复制为直接效应B，且中介β=-0.1对应OR=0.940(应为0.905)；R06 A*B=-0.00806误报为-0.001；R04比例-1.45%误报14.528%；R07比例23.77%误报7.826%。'),
    13: ('🔴 PRIORITY_CONFIRMED', 'COUNT_PCT_MISMATCH_AND_COLUMN_SWAP', 'Table 1 XML核实：Validation Refractory(n=28) 骨髓受累 18(82.60%) vs 64.29%；Training Refractory(n=70) B症状 38+16=54≠70；BCL-2 Training 两列(28人 vs 70人)数值互换。'),
    14: ('🔴 PRIORITY_CONFIRMED', 'EXP_BETA_SIGN_FLIP_AND_MISMATCH', 'Table 2 XML核实：4行符号翻转/倒数矛盾 (smoking -0.293 vs 1.341; PONV 0.780 vs 0.458; dexamethasone -0.78 vs 2.182; morphine 0.916 vs 0.400)；Table 3 β=2.061 对应 OR=9.515 (精确 7.854)。'),
    15: ('🔴 PRIORITY_CONFIRMED', 'CLONE_WITHIN_TABLE_ROW_AND_OUTSIDE_UI', 'Table 2 XML核实：Pakistan 与 the Philippines 全7列14个数字逐位相同；North Africa and the Middle East 与 France 全7列14个数字逐位相同；Argentina DALYs 8,463.6 远低于自身95%UI下限 57,775.1。'),
    16: ('🔴 PRIORITY_CONFIRMED', 'EXP_BETA_AND_OR_OUTSIDE_CI', 'Table 3 XML核实：FPG 行 β=0.89 (exp=2.435 位于1.61–3.67内), Wald=17.69 (p=2.6e-5), P=0.015*, OR=1.12 严格低于自身95%CI下限 1.61。'),
    17: ('🔴 PRIORITY_CONFIRMED', 'EXP_BETA_MISMATCH_TWO_TABLES', 'Table 2 XML核实：B=-0.682 vs OR=0.564 (exp=-0.682=0.506)；Table 4 XML核实：B=-0.150 vs OR=0.561 (exp=-0.150=0.861，偏离53.4%)。'),
    18: ('🔴 PRIORITY_CONFIRMED', 'EST_OUTSIDE_CI_AND_ROW_COPY_ERROR', 'Table 2 XML核实：Female AAPC=1.1271 (−1.1590, −1.1018)；Table 3 Middle SDI 2021 Prevalence CI(7,137.20, 9,521.15)复制自下一行High-middle SDI；High-middle SDI AAPC=−0.5768 (−0.0683, −0.4575) 越界且倒置；15–19岁 16,704.52 低于下限 20,852.32。'),
    19: ('🔴 PRIORITY_CONFIRMED', 'EST_OUTSIDE_UI_AND_INVERTED_UI', 'Table 1 XML核实：并非正则去负号！Global Incidence %change=60.85 (57.02, 60.46) 越界；Male DALYs=−14.88 (−11.84, −13.55) 越界且倒置；Mongolia 两列倒置；Tajikistan DALYs=−8.63 (−7.42, −5.12) 越界。'),
    20: ('🔴 PRIORITY_CONFIRMED', 'CLONE_WITHIN_TABLE_ROW', 'TABLE 1 XML核实：HAP 与 APM 两个独立风险因素跨越 Both/Female/Male × 5国共 45/45 个4位小数 AAPC 与 95%CI 逐位完全相同。'),
    21: ('🔴 PRIORITY_CONFIRMED', 'CI_P_DECISION_FLIP', 'Table 2 XML核实：T2 Model 3 HR=1.2 (0.97, 1.49), P<.001；由95%CI反推双侧Wald P=0.096（不显著），将跨1的CI报告为 P<.001。'),
    22: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'SUPPLEMENTARY_PDF_UNVERIFIED_IN_XML', '经EuropePMC检索补获 PMCID=PMC12081751；主文JATS XML不含 0.9392/0.7103/0.987（原claim位于Supplementary Information PDF Fig S5 p16）。无法仅凭主文XML证伪，保守保留待人工核PDF。'),
    23: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'LIKELY_SINGLE_DIGIT_CI_TYPO', 'Table 2 XML核实：>1.2 g/L Model 1 OR=1.35 (0.55–1.82), P=0.013（严重不对称，疑为 1.05 误印为 0.55）；Model 2/3 正常 (1.41 [1.05–1.89], 1.44 [1.05–1.99])。'),
    24: ('🔴 PRIORITY_CONFIRMED', 'STATCHECK_Z_P_DECISION_FLIP', '主文XML核实：原文明确写明 "AUC of Kep (Z=1.340; P<0.05), indicating a significant discriminatory ability (AUC=0.602)"；精确双侧 p=0.180 (单侧0.090，χ²(1) p=0.247)，属决定性翻转错误。'),
    25: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'DROPPED_ZERO_PVAL_TYPO', 'Table 2 XML核实：SIRI Q2 Unadjusted OR=1.20 (1.05, 1.37), P=0.1（精确Wald P=0.007，疑似漏印0写成0.1而非0.01）。'),
    26: ('🔴 PRIORITY_CONFIRMED', 'EAPC_ASDR_DIRECTION_CONTRADICTION', 'Table 1 XML核实：虽全表95%UI统一采用(上限–下限)顺序属排版习惯，但4个地区 ASDR 下降11%–26% 的同时 EAPC 95%CI 却严格为正（SE Asia 0.31→0.23, EAPC +0.61[0.54–0.68]；Central Asia 0.06→0.05, +0.80；Central Europe 0.09→0.08, +0.68；Caribbean 0.07→0.06, +1.29）。'),
    27: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'LIKELY_MISSING_LEADING_DIGIT_IN_Z', '主文XML核实：原文 "(6.2 ± 1.7 (Z = 0.643, P = 0.008)"；Z=0.643对应p=0.520，但疑似漏印首位"2" (Z=2.643精确p=0.0082)。'),
    28: ('🔴 PRIORITY_CONFIRMED', 'YOUDEN_MISMATCH_PANEL', 'Table 2 XML核实：Healthy-Benign 组3项Youden与Sens+Spec−1不符 (MAR-AA 0.301 vs 0.277; AAR-AA 0.287 vs 0.232; MAR-ADP 0.206 vs 0.139)，而其他三组均精确吻合。'),
    29: ('🔴 PRIORITY_CONFIRMED', 'MID_TABLE_DENOMINATOR_SWITCH', 'Table 1 XML核实：POD(n=32)列在合并症行突然改用总样本N=130作分母 (9/130=6.9%, 11/130=8.5%, 19/130=14.6%)，且Hypertension 24(24.7%)连130分母亦不符(24/130=18.5%, 24/32=75.0%)。'),
    30: ('❌ RETRACT_CLAIM_FP', 'KRUSKAL_WALLIS_CHI2_LABELED_AS_Z_FP', '主文XML核实：4组间比较原文标注 "(Z = 7.015, p = 0.071)" 和 "(Z = 3.558, p = 0.313)"。按 Kruskal-Wallis χ²(df=3) 重算：chi2.sf(7.015,3)=0.07142，chi2.sf(3.558,3)=0.31332，与报道p值精确到小数点后3位！属作者将χ²误标为Z。'),
    31: ('🔴 PRIORITY_CONFIRMED', 'COUNT_SUM_AND_PCT_CONTRADICTION', 'Table 1 XML核实：Healthy(n=157) Male 52(49%) + Female 102(51%)，计数和154≠157且精确百分比应为33.8%/66.2% (All列119+217=336≠339)。'),
    32: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'SPEC_COLUMN_IS_1_MINUS_SPEC_SPSS_MISREAD', 'Table 4 XML核实：全部8行 Youden = Sens − Spec（即作者将SPSS ROC表的 1−Specificity 误抄为 Specificity 列）。属真实发表统计误读，但非造假。'),
    33: ('🔴 PRIORITY_CONFIRMED', 'EXPLICIT_K_OVER_N_PCT_MISMATCH', 'Table 1 XML核实：单元格内直接写明的 k/N (p%) 存在多处严重矛盾 (14/29[42.3%] vs 48.3%; 9/29[38.1%] vs 31.0%; 8/29[19.0%] vs 27.6%; 32/63[44.4%] vs 50.8%; 13/34[26.3%] vs 38.2%)。'),
    34: ('🔴 PRIORITY_CONFIRMED', 'ACCURACY_OUTSIDE_SENS_SPEC_COPY_ERROR', 'Table 5 XML核实：12 months ≥30% 行报告 Accuracy=94.4 (84.6–98.8) [70/103] (精确70/103=68.0%，而94.4(84.6–98.8)逐字复制自上一行NPV=94.4(84.6–98.8)[51/54])。'),
    35: ('🔴 PRIORITY_CONFIRMED', 'ACCURACY_OUTSIDE_SENS_SPEC', 'Table 3 XML核实：ResNet50 CT Original Validation 行 AUC=0.667, ACC=0.667, SEN=0.538, SPE=0.538，ACC严格超出[0.538, 0.538]达0.129。'),
    36: ('🔴 PRIORITY_CONFIRMED', 'COUNT_SUM_AND_PCT_CONTRADICTION', 'Table 2 XML核实：Male 22+30=52≠49且30(67.5%) vs 75.0%；Sepsis 27(84.3%=27/32 vs 77.1%)、7(16.2%=7/43 vs 17.5%)，分组人数从32/43改为35/40后未更新百分比。'),
    37: ('🔴 PRIORITY_CONFIRMED', 'YOUDEN_MISMATCH_4_ROWS', 'Table 4 XML核实：4行严重Youden矛盾 (Male MCHC 1.00+0.86-1=0.86报0.09；Male RDW-CV 0.57+1.00-1=0.57报0.06；Female RET# 0.42+0.58-1=0.00报0.49；Female RBC 0.23+0.99-1=0.22报0.01)。'),
    38: ('🔴 PRIORITY_CONFIRMED', 'OR_OUTSIDE_95CI', 'Table 3 XML核实：3行表中2行OR严重越出95%CI (SBP OR=0.644 [0.807~0.955]; BA diameter OR=11.042 [0.000~0.586])。'),
    39: ('🔴 PRIORITY_CONFIRMED', 'SYSTEMIC_BETA_SE_OR_CI_MISMATCH', 'Tables 5 & 7 XML核实：多行 B/SE/P/OR/95%CI 全面不自洽（如 CS delivery B=0.38, SE=0.03, P=0.02, OR=1.43[1.10–2.83]，真实z=12.7；BMI≥25 P=0.72 而CI 1.19–1.84排除1）。'),
    40: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'BETA_10X_DECIMAL_TYPO', 'Table 2 XML核实：Age(β=-0.13, OR=0.987=exp(-0.013))与MRM(β=-0.26, OR=0.974=exp(-0.026))两处β小数位左移一位，OR与CI自洽。'),
    41: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'SINGLE_ROW_COLUMN_SHIFT_TYPO', 'Table 4 XML核实：Gamma-GT OS行 "0.148 (0.995, 1.030) | 1.030" 为单行排版错位（p=0.148移入HR列，CI上限1.030移入p列）。'),
    42: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'YOUDEN_OMITTED_MINUS_ONE', 'Table 2 XML核实：全部6行均计算为 Youden = Sens + Spec（漏减1，如1.43/1.40, 1.54/1.61）。属公式疏忽。'),
    43: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'SPEC_COLUMN_IS_1_MINUS_SPEC_SPSS_MISREAD', 'Table 3 XML核实：全部13行均为 Youden = Sens − Spec（将 1−Specificity 误标为 Specificity，与#32相同模式）。'),
    44: ('🔴 PRIORITY_CONFIRMED', 'ALL_ROWS_MATHEMATICALLY_BROKEN', 'Table 4 XML核实：全部5行 β/Wald/P/OR/95%CI 全面错乱（如 Stent diameter β=0.061, OR=2.067[0.032–1.102]；LDL β=-0.232, OR=0.768[1.228–3.337]；ET-1 β=0.007, P=0.000, OR=1.502[0.042–0.212]）。'),
    45: ('🔴 PRIORITY_CONFIRMED', 'ACCURACY_OUTSIDE_SENS_SPEC', 'Table 2 XML核实：CXR Position 2 (Sens=83.72%, Spec=83.72%, Acc=71.25%，数学不可能！) 与 Position 3 (Sens=38.18%, Spec=72.38%, Acc=88.18%，越界15.80pp)。'),
    46: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'YOUDEN_OMITTED_MINUS_ONE', 'Table 4 XML核实：全部3行均计算为 Youden = Sens + Spec（漏减1：1.666, 1.502, 1.289）。'),
    47: ('🔵 ALREADY_CORRECTED_OR_RETRACTED', 'LIVE_ERRATUM_EXISTS', 'Crossref 与 PubMed 双重核实已发布正式勘误 Erratum：doi:10.1016/j.iliver.2025.100157 (PMID: 41623676, 2025-04/06)。'),
    48: ('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 'SINGLE_ROW_COLUMN_SHIFT_TYPO', 'Table 5 XML核实：uric acid 行 "OR=0.338 | 0.999–1.003 | P=1.001" 属单行错位（p=0.338与OR=1.001互换，与#41同模式）。'),
    49: ('🔴 PRIORITY_CONFIRMED', 'EXP_BETA_MISMATCH_3_ROWS', 'Table 2 XML核实：SLN M1(β=1.342, OR=2.740 vs exp=3.827)、M2(β=1.376, OR=2.786 vs exp=3.959)、CEA M2(β=0.898, OR=2.128 vs exp=2.455)，CI几何均值与OR吻合而与β不符。'),
    50: ('🔴 PRIORITY_CONFIRMED', 'HR_OUTSIDE_CI_AND_PERSON_YEARS_CORRUPTION', 'Table 3 XML核实：Age≥80 AdjHR=0.18[0.23–0.36]；Cerebral hemisphere AdjHR=1.10[0.12–1.01]；Yes总人年1,512(分项和151,281)；Ischemic stroke No人年1.94。'),
    51: ('🔴 PRIORITY_CONFIRMED', 'COUNT_SUM_AND_PCT_CONTRADICTION', 'Table 2 XML核实：Early BMI≥24 46/85(65.1%, 和111%)；Advanced G1 123/140(54.7% vs 87.9%)；G2/G3 17/140(45.3% vs 12.1%)；Serous 108+34=142≠140；LN 76+31=107≠140。'),
    52: ('🔴 PRIORITY_CONFIRMED', 'OR_OUTSIDE_95CI_TWO_MODELS', 'Table 2 XML核实：d-Dimer 单因素 1.941(1.23–1.892) 与多因素 1.276(1.034–1.133) 两个OR均严格超出各自95%CI。'),
    53: ('🔴 PRIORITY_CONFIRMED', 'STATCHECK_Z_P_DECISION_FLIP', '主文XML核实：ΔKrans (Z=0.841, P=0.037)，无论是双侧Z(p=0.400)还是χ²(df=1, p=0.359)均无法得到0.037；ΔADC (Z=5.133, P=0.029，双侧Z p=2.85e-7，χ²(1) p=0.0235)。'),
    54: ('🔴 PRIORITY_CONFIRMED', 'HR_OUTSIDE_95CI_4_ROWS', 'Table 4 XML核实：单因素Cox 9行中有4行HR严格越出95%CI (TNM 3.343[2.009–2.163]; Invasion depth 0.001[2.321–4.125]; Distant met 3.877[1.491–3.462]; miR-210 2.879[1.340–2.714])。'),
    55: ('🔴 PRIORITY_CONFIRMED', 'EXP_BETA_AND_OR_OUTSIDE_CI', 'Table 2 XML核实：HDL-C β=0.434, OR=1.716(exp=1.543)；LDL-C β=0.986, OR=2.551(exp=2.680)；TG/HDL-C OR=1.40(1.085–1.087)越界0.313。'),
    56: ('🔴 PRIORITY_CONFIRMED', 'EXPLICIT_K_OVER_N_PCT_MISMATCH', 'Table I XML核实：Male 86/518(22.1%) vs 16.6%(抄自Poor diff 22.1%)；Ulceration Yes 68/296(17.2%) vs 23.0%；Mucosa 29/375(8.73%) vs 7.73%；且Age 45–59/60–74计数与比率列分子分母矛盾。'),
}

assert len(VERDICTS) == len(TARGETS) == 56, f'Expected 56, got {len(VERDICTS)} vs {len(TARGETS)}'

rows_out = []
purge_dois = []
by_bucket = defaultdict(Counter)
by_stream = defaultdict(Counter)
overall = Counter()

for i, t in enumerate(TARGETS, 1):
    verdict, reason_code, note_zh = VERDICTS[i]
    ev = EV_BY_DOI.get(t['doi'].lower().strip(), {})
    h = t['orig_hits'][0] if t.get('orig_hits') else {}
    orig_rule = h.get('primary_rule') or h.get('check_type') or h.get('subtypes') or h.get('detector') or ''
    b = t['stream_bucket']
    ss = t['source_streams'].split(';')[0].strip()
    overall[verdict] += 1
    by_bucket[b][verdict] += 1
    by_stream[ss][verdict] += 1
    if verdict == '❌ RETRACT_CLAIM_FP':
        purge_dois.append(t['doi'])
    rows_out.append({
        'idx': i,
        'paper_uid': t['paper_uid'],
        'doi': t['doi'],
        'pmcid': ev.get('pmcid') or t['pmcid'] or ('PMC12081751' if i == 22 else ''),
        'pmid': ev.get('pmid') or t['pmid'],
        'pub_year': t['pub_year'],
        'journal': t['journal'],
        'stream_bucket': b,
        'source_streams': t['source_streams'],
        'orig_rule': orig_rule,
        'live_status': ev.get('live_status', 'CLEAN'),
        'verdict': verdict,
        'reason_code': reason_code,
        'xml_evidence_note_zh': note_zh,
        'title': ev.get('xml_ev', {}).get('article_title') or t['title'],
    })

# 1. adv14_all_adjudicated.csv
csv_path = os.path.join(OUT_DIR, 'adv14_all_adjudicated.csv')
with open(csv_path, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows_out[0].keys()))
    w.writeheader()
    w.writerows(rows_out)

# 2. adv14_purge_dois.json
purge_path = os.path.join(OUT_DIR, 'adv14_purge_dois.json')
with open(purge_path, 'w', encoding='utf-8') as f:
    json.dump({
        'count': len(purge_dois),
        'dois': purge_dois,
        'details': [
            {
                'doi': r['doi'],
                'pmcid': r['pmcid'],
                'stream_bucket': r['stream_bucket'],
                'reason_code': r['reason_code'],
                'note': r['xml_evidence_note_zh'],
            }
            for r in rows_out if r['verdict'] == '❌ RETRACT_CLAIM_FP'
        ],
    }, f, ensure_ascii=False, indent=2)

# 3. adv14_summary.json
summary = {
    'audit_id': 'ADV-14',
    'scope': '100% full census of remaining Closed-Form / Statistical L1 papers excluding M13 (ADV-12, 127), M2 (ADV-13, 102), ADV-7 (19 Closed-Form + 14 Statcheck incl. all 12 M8), M34 (0 overlap)',
    'total_adjudicated': len(rows_out),
    'xml_fetched_count': 56,
    'live_status_flagged_count': 1,
    'overall_verdicts': dict(overall),
    'by_bucket': {k: dict(v) for k, v in sorted(by_bucket.items())},
    'by_stream': {k: dict(v) for k, v in sorted(by_stream.items())},
    'purge_dois_count': len(purge_dois),
    'purge_dois': purge_dois,
}
sum_path = os.path.join(OUT_DIR, 'adv14_summary.json')
with open(sum_path, 'w', encoding='utf-8') as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

# 4. ADV14_REPORT.md
def fmt_c(c):
    return (
        f"🔴 {c.get('🔴 PRIORITY_CONFIRMED', 0)} | "
        f"🟠 {c.get('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS', 0)} | "
        f"🔵 {c.get('🔵 ALREADY_CORRECTED_OR_RETRACTED', 0)} | "
        f"❌ {c.get('❌ RETRACT_CLAIM_FP', 0)}"
    )

md = [
    '# ADV-14 剩余 Closed-Form / 统计类 L1 论文 100% 全量 XML 终审报告',
    '',
    '## 一、审计范围与零重复校验',
    '- 总账本 `live_unique_l1_papers_master.csv` 共含 **304** 篇 `Closed-Form Clinical / ML Table Math` 论文与 **14** 篇 `Biomedical Statcheck / Recomputed Stats` 论文：',
    '  - `Biomedical Statcheck` **14/14**（含全部 **12/12** 篇 `M8` 跨论文碰撞）已由 `ADV-7` 完结；',
    '  - `method_M13_regression_closure` **127** 篇已由 `ADV-12` 完结；',
    '  - `method_M2_aimed_f1_youden_audit` **102** 篇（含 1 篇 `M1;M2` 重叠）正由 `ADV-13` 完结；',
    '  - 其余 **19** 篇已在 `adv7_verdicts.csv` 完结（与 `M34` 0 重叠）；',
    '  - **本次 ADV-14 全量覆盖剩余 56/56 篇唯一论文（100% 获取 R2 JATS XML，100% 完成 Crossref + PubMed 在线状态核验）。**',
    '',
    '## 二、总裁决结果（N = 56）',
    '',
    f'- **🔴 PRIORITY_CONFIRMED（确凿严重错误）**：**{overall["🔴 PRIORITY_CONFIRMED"]}** 篇（{overall["🔴 PRIORITY_CONFIRMED"]/56*100:.1f}%）',
    f'- **🟠 QUALIFIED_MINOR_OR_AMBIGUOUS（轻微/格式/排版/待补核PDF）**：**{overall["🟠 QUALIFIED_MINOR_OR_AMBIGUOUS"]}** 篇（{overall["🟠 QUALIFIED_MINOR_OR_AMBIGUOUS"]/56*100:.1f}%）',
    f'- **🔵 ALREADY_CORRECTED_OR_RETRACTED（已正式勘误）**：**{overall["🔵 ALREADY_CORRECTED_OR_RETRACTED"]}** 篇（{overall["🔵 ALREADY_CORRECTED_OR_RETRACTED"]/56*100:.1f}%）',
    f'- **❌ RETRACT_CLAIM_FP（确认误报，须剔除）**：**{overall["❌ RETRACT_CLAIM_FP"]}** 篇（{overall["❌ RETRACT_CLAIM_FP"]/56*100:.1f}%）',
    '',
    '## 三、分流统计（按 `stream_bucket`）',
    '',
    '| 流分组 | 总数 | 🔴 确凿 | 🟠 轻微/待核 | 🔵 已勘误 | ❌ 误报剔除 |',
    '|---|---:|---:|---:|---:|---:|',
]
for b in ['M9', 'M1', 'M29', 'M6', 'M18', 'other']:
    c = by_bucket.get(b, Counter())
    tot = sum(c.values())
    md.append(f"| `{b}` | {tot} | {c.get('🔴 PRIORITY_CONFIRMED',0)} | {c.get('🟠 QUALIFIED_MINOR_OR_AMBIGUOUS',0)} | {c.get('🔵 ALREADY_CORRECTED_OR_RETRACTED',0)} | {c.get('❌ RETRACT_CLAIM_FP',0)} |")

md += [
    '',
    '## 四、分原始流明细（`source_streams`）',
    '',
    '| 原始流 | 总数 | 裁决分布 |',
    '|---|---:|---|',
]
for ss, c in sorted(by_stream.items()):
    md.append(f"| `{ss}` | {sum(c.values())} | {fmt_c(c)} |")

md += [
    '',
    '## 五、须从总账本剔除的误报（❌ RETRACT_CLAIM_FP，共 2 篇）',
    '',
    '1. **`10.1186/s12877-026-07560-1` (PMC13217956, `M1`)** — `YES_NO_RATIO_PARSED_AS_K_OVER_N_FP`：Table 1 中 Smoking Status `94/350 (21.2%)` 实为 **Yes/No 计数比**（`94+350=444=N`，`94/444=21.17%`），全部4列及 Drinking Status 均精确无误。原正则误把 `Yes/No` 当作 `k/N` 分数。',
    '2. **`10.3389/fmed.2024.1418967` (PMC11288905, `M11/other`)** — `KRUSKAL_WALLIS_CHI2_LABELED_AS_Z_FP`：4组间比较原文写 `(Z = 7.015, p = 0.071)` 与 `(Z = 3.558, p = 0.313)`。按 **Kruskal-Wallis χ²(df=3)** 重算：`chi2.sf(7.015, 3) = 0.07142`，`chi2.sf(3.558, 3) = 0.31332`，与报道 p 值精确吻合到小数点后3位！属作者将 χ² 误标为 Z。',
    '',
    '## 六、已正式勘误（🔵，共 1 篇）',
    '- **`10.1016/j.iliver.2022.10.004` (PMC12212652, `M7/other`)**：Crossref 与 PubMed 双重核实已发布正式勘误 Erratum `10.1016/j.iliver.2025.100157`（PMID `41623676`）。',
    '',
    '## 七、关键 🟠 归因模式说明（真实错误但属轻微/排版/待补核，避免过度定性）',
    '- **SPSS `1−Specificity` 误读为 `Specificity`**（`#32`, `#43`）：全表出现 `Youden = Sens − Spec`。',
    '- **Youden 漏减 1**（`#42`, `#46`）：全表报告 `Sens + Spec > 1.0`。',
    '- **单行排版列错位**（`#41`, `#48`）：`HR/OR` 与 `P` 列互换导致 `p > 1.0`。',
    '- **系统性查找替换 10× 排版 bug**（`#9`）：4 张表尾部 `.00` 全被放大 10 倍（`1000.00%`, `370.00%`, `40.00`）。',
    '- **OR 搭配未指数化 log-odds β CI**（`#4`）：`exp(lower, upper)` 包含报告 `OR`。',
    '- **轻微单细胞笔误/小数点左移/漏位**（`#7`, `#23`, `#25`, `#27`, `#40`）。',
    '- **补充材料 PDF 待人工核验**（`#22` `10.1038/s41467-025-59664-8` / `PMC12081751`）：主文 XML 不含相关数字，保留待查 Supplementary Information Fig S5 p16。',
    '',
    '## 八、产出文件',
    f'- `{csv_path}`',
    f'- `{purge_path}`',
    f'- `{sum_path}`',
    f'- `{os.path.join(OUT_DIR, "ADV14_REPORT.md")}`',
]
md_path = os.path.join(OUT_DIR, 'ADV14_REPORT.md')
with open(md_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(md) + '\n')

print('=== ADV-14 FINAL SUMMARY ===')
print('Overall:', dict(overall))
for b in ['M9', 'M1', 'M29', 'M6', 'M18', 'other']:
    print(f'  {b:5s}: {fmt_c(by_bucket.get(b, Counter()))} (n={sum(by_bucket.get(b, Counter()).values())})')
print('Purge DOIs:', purge_dois)
print('Wrote all 4 deliverables to:', OUT_DIR)
