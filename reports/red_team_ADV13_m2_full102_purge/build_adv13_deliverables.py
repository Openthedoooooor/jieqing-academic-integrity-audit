#!/usr/bin/env python3
"""Build complete 102/102 ADV-13 M2 adjudication deliverables locally."""
import csv
import json
import os
from collections import Counter

OUT_DIR = r"d:\coding\论文审查\reports\red_team_ADV13_m2_full102_purge"
os.makedirs(OUT_DIR, exist_ok=True)

with open(r"d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv", encoding="utf-8-sig") as f:
    master = [r for r in csv.DictReader(f) if "method_M2_aimed_f1_youden_audit" in r.get("source_streams", "")]

with open(r"d:\coding\论文审查\reports\red_team_ADV8_legacy_wave3_m13_m2\adv8_m2_sample30.csv", encoding="utf-8-sig") as f:
    adv8 = {r["doi"].lower().strip(): r for r in csv.DictReader(f)}

with open(r"d:\coding\论文审查\reports\red_team_ADV7_closedform_statcheck\adv7_verdicts.csv", encoding="utf-8-sig") as f:
    adv7 = {r["doi"].lower().strip(): r for r in csv.DictReader(f) if "method_M2_aimed_f1_youden_audit" in r.get("source_modules", "")}

with open(r"d:\coding\论文审查\reports\method_M2_aimed_f1_youden_audit\verified_new_hits.csv", encoding="utf-8-sig") as f:
    hits_by_doi = {}
    for h in csv.DictReader(f):
        hits_by_doi.setdefault(h["doi"].lower().strip(), []).append(h)

# 65 freshly raw-XML/HTML adjudicated verdicts from R2 fetch in ADV-13
NEW_65 = {
    "10.1080/07853890.2026.2654291": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 4 多行(UE/AP/VP radiomics)跨队列 Acc 严格超出 [Sens,Spec] 达 0.05–0.07；非 CV 折均。"),
    "10.1186/s12902-026-02340-9": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 2 验证集 XGBoost F1=0.74>max(P=0.72,R=0.70)、LR F1=0.73>max(0.72,0.70)，非折均。"),
    "10.1186/s12876-026-04909-z": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "HTML_T4 Radiomics Val F1=0.760>max(P=0.692,R=0.647)、Clinical Train F1=0.772>max(0.711,0.676)。"),
    "10.1186/s12879-026-13769-7": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 2 Validation(n=214) 全部 8/8 行 F1 严重超出 max(PPV,Sens)（如 DT 0.871 vs 0.717/0.743），而 Train/Test 16 行均闭合。"),
    "10.1186/s12880-026-02394-0": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 4 Validation Clinical Acc=0.74<[0.85,0.90](-0.11) 且 Training Radscore Acc=0.90>[0.730,0.856]。"),
    "10.1186/s12911-026-03433-0": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 4 Test(n=52) GBDT Acc=0.731>[0.621,0.667](+0.064) 且 RF Acc=0.712>[0.638,0.704]。"),
    "10.1016/j.clinsp.2026.100933": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 Multi-omics RF 行 Acc=0.950/PPV=0.905/F1=0.895 与 Metabolomics RF 混淆且 F1>HM(0.810,0.905)=0.855。"),
    "10.1096/fba.2026-00164": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "TABLE 4 LightGBM Acc=0.762 严格高于 [Spec=0.522,Sens=0.549] 达 +0.213。"),
    "10.3389/fendo.2026.1871923": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 External validation 6/7 模型 Acc 严格越界（如 LightGBM 0.833>[0.719,0.747]）。"),
    "10.3389/fonc.2026.1750773": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 Test(n=74) Perinodular Acc=0.865>[0.769,0.813](+0.052) 且 Combined 0.892>[0.808,0.854]。"),
    "10.3389/fonc.2026.1763280": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 测试集(n=52) 多行 F1 违反 HM(P,R)（Transformer F1=86.21 vs P=87.5/R=72.88；ResNet50 80 vs 90/96.30）。"),
    "10.21037/gs-2026-0241": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 Test(n=38) MRI+pathology 3 行 Acc 越界（Bayes 72.1<[77.8,78.6]；LR 78.8>[71.4,77.8]）。"),
    "10.1186/s13048-026-02061-6": ("❌ RETRACT_CLAIM_FP", "MULTICLASS_MERGED_CELL_FP", "Table 6 原始 XML colspan=2 将 Precision 合并跨至 Sensitivity 列导致解析列错位；实际 KNN Val 2×0.271×0.731/1.002=0.395≈0.396 精确闭合。"),
    "10.21037/tp-2026-0587": ("🟠 QUALIFIED_M2", "CV_FOLD_AVERAGING_FP", "Methods 声明训练与测试集均采用 5 折交叉验证，但 Table 2 全部 4/4 行 F-score 偏高于 HM(P,R)，不排除 CV 折均或宏平均差异。"),
    "10.1002/wjo2.70109": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 2 Training Clear rhinorrhea 混淆矩阵 TP=426,FN=180,FP=142,TN=212(n=960!=919) 且与报告 Sens/Spec 矛盾达 0.112。"),
    "10.1186/s12885-025-13549-7": ("🟠 QUALIFIED_M2", "SINGLE_ROW_TYPO_OR_AMBIGUOUS", "Table 3 共 20 行中 17 行 F1 精确吻合 HM(PPV,Sen)，仅 Test SVM 行 F1=0.667 疑误抄自上方 Test LR/NB 行。"),
    "10.1186/s12880-025-01705-1": ("❌ RETRACT_CLAIM_FP", "BENIGN_TIE_OR_SATURATION_FP", "Table 1 重复的 4 行均为同一 Raw 基线对照组(Ref)在不同预处理分组下的重复展示。"),
    "10.1186/s12880-025-01711-3": ("🟠 QUALIFIED_M2", "SINGLE_ROW_TYPO_OR_AMBIGUOUS", "Table 2 共 42 组指标，仅 Margin 3 mm XGBoost Test 行 Acc=0.903 越界（疑为单格笔误，其余行闭合）。"),
    "10.1186/s12880-025-01960-2": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 5 External test ViT Acc=66.4%<[Sens=75.0%,Spec=82.5%](-8.6pp) 且 Radiomics Acc=64.9%<[69.2%,69.3%]。"),
    "10.1186/s12886-025-04382-4": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 6 LR test set 同时出现 Acc=0.939>[0.667,0.912] 且 F1=0.771>max(P=0.75,R=0.667)。"),
    "10.1186/s12889-025-23858-y": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 4 D1 LR Acc=0.93 严格高于 [Sens=0.68,Spec=0.79](+0.14)。"),
    "10.2147/cia.s528442": ("🟠 QUALIFIED_M2", "SINGLE_ROW_TYPO_OR_AMBIGUOUS", "Table 2 共 7 行中 6 行 F1 精确吻合 HM(PPV,Sens)，仅 MLP F1=0.86（疑似 0.76 单数字笔误）。"),
    "10.1007/s10238-025-01873-y": ("❌ RETRACT_CLAIM_FP", "BENIGN_TIE_OR_SATURATION_FP", "HTML_T3 中 MLP 与 NN 9/9 指标（含 AUC=0.8837、Brier=0.1355）完全一致，系同一种神经网络模型的重复别名行。"),
    "10.2174/0115734056399950251003114150": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 4 验证集 SGD Acc=0.850>[Spec=0.790,Sens=0.800] 且 F1=0.820>0.800。"),
    "10.3389/frai.2025.1595101": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 2 Val 与 Test 多行(LR/SVM/XGBoost) Acc 严格越界（如 Val LR 91.36>[77.97,88.42]；Test LR 90.13>[79.49,83.04]）。"),
    "10.3389/fmed.2025.1510357": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "TABLE 3 Test Model E F1=0.86>max(P=0.78,R=0.38)(+0.349 vs HM) 且 Train Fusion Model F1=0.99>max(0.98,0.98)。"),
    "10.3389/fmed.2025.1564446": ("🟠 QUALIFIED_M2", "SINGLE_ROW_TYPO_OR_AMBIGUOUS", "Table 1 Valsalva DenseNet-121 Train 与 Table 3 另一汇总表复用同一 5 指标向量，未排除跨表复用。"),
    "10.3389/fmed.2025.1603472": ("🟠 QUALIFIED_M2", "CV_FOLD_AVERAGING_FP", "Methods 声明全队列(n=670)进行 5 折交叉验证并取折均指标，虽 HTML_T4 报 171/201=85.07%，审慎降级为 🟠。"),
    "10.3389/fonc.2025.1485393": ("🟠 QUALIFIED_M2", "CV_FOLD_AVERAGING_FP", "Methods 声明 5 折交叉验证取均值且为三分类任务（Table 3 仅 2 行）。"),
    "10.3389/fonc.2025.1595406": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 4 Training(n=246) 多模型 Acc 严格越界（LR 82.9>[70.4,75.4]；SVM 85.4<[87.7,91.0]；RF 95.5<[98.9,100]；LightGBM 78.5<[92.6,93.0]）。"),
    "10.3389/fonc.2025.1603672": ("🟠 QUALIFIED_M2", "SINGLE_ROW_TYPO_OR_AMBIGUOUS", "Table 2 测试集(n=70) 5 模型离散预测完全一致(0.714/0.667/0.739)，但 RF 与 XGBoost 亦共享 AUC=0.778 及训练集 AUC=0.808，待复核。"),
    "10.3389/fphys.2025.1694781": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "TABLE 4(原 ADV-8 缺 XML，本次获取) 4/8 行 F1 严重超出 max(P,R)（KNN Test F1=0.772>max(0.669,0.695)；RF Train 0.889>max(0.846,0.864)）。"),
    "10.3389/fpsyt.2025.1557659": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 1 系统性错乱：LR F1=1.000、KNN Brier=1.247(>1.0)、SVM Brier=1.148(>1.0)、RF Kappa=0.923(与 Acc=0.782 矛盾)。"),
    "10.1016/j.iliver.2025.100165": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 5 中 AP-PVP 与 PVP-HBP 两个不同双期组合共 10×10=100 格指标 100% 逐位重复（疑似整块复制粘贴错误）。"),
    "10.2147/idr.s489201": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 2 全部 8/8 行 Youden 指数均与 Sens+Spec-1 矛盾（NLR 0.201 vs -0.154；CALLY 0.428 vs 0.287；NAR 0.271 vs 0.016）。"),
    "10.1097/js9.0000000000003422": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3(原 ADV-7 缺 XML，本次获取) Test(n=47) Rad model Acc=0.359<[0.667,0.700](-0.308)，其余 5 行闭合。"),
    "10.1097/md.0000000000042252": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 RF Acc=0.72>[0.36,0.60](+0.12) 且 DT Acc=0.72>[0.60,0.64](+0.08)。"),
    "10.1007/s00234-025-03551-y": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 T2WI/T2FLAIR/Three sequence 多行 Acc 严格越界（T2WI LR 0.63<[0.73,0.86]；SVM 0.72<[0.86,0.91]）。"),
    "10.21037/qims-2025-1132": ("❌ RETRACT_CLAIM_FP", "BENIGN_TIE_OR_SATURATION_FP", "Table 1 验证集(n=51) KNN 与 XGBoost 离散预测恰好同为 TP=17/TN=24，但 AUC 95%CI 不同(0.784–0.962 vs 0.778–0.968)且训练集不同。"),
    "10.1038/s41598-025-02534-6": ("❌ RETRACT_CLAIM_FP", "BENIGN_TIE_OR_SATURATION_FP", "Table 2 极小样本(train n=36, test n=10) 天花板饱和重合（LR/SVM/RF/ET/XGB 均仅错 1 例阳性），属良性离散饱和。"),
    "10.1038/s41598-025-21854-1": ("❌ RETRACT_CLAIM_FP", "PVALUE_OR_REVIEW_TABLE_FP", "Table 1 解析器误将第 3 行卡方统计量 χ2值(6.63, 13.62, 0.53...) 当作诊断指标。"),
    "10.1038/s41598-025-89907-z": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 6 Rad-score Val/Ext 及 Combined Ext 共 3 行 Acc 严格低于 [Sens,Spec] 达 0.161（Ext: 63.41% vs [79.52%,80%]）。"),
    "10.1186/s12880-024-01317-1": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 Train CEUS Reading F1=75.5%>max(60.6%,60.6%) 且 Test CEUS Radiomics F1=83.7%>HM(85.7%,78.3%)=81.8%。"),
    "10.1186/s12880-024-01413-2": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 Combined Validation(n=109) Acc=88.1% 严格高于 [Spec=76.1%,Sens=79.4%](+0.087)。"),
    "10.1007/s12672-024-01601-0": ("🟠 QUALIFIED_M2", "SINGLE_ROW_TYPO_OR_AMBIGUOUS", "Table 2 共 18 行中 16/18 行 F1 精确吻合 HM(PPV,Sens)，仅末尾 Radiologist Test F1=0.682 误抄上方 Train 行。"),
    "10.1016/j.heliyon.2024.e41127": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 External validation(n=186) 全部 4/4 行 Acc 均严格高于 [Spec,Sens]（RF 0.72>[0.47,0.66]）。"),
    "10.21037/jgo-24-516": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 2 Validation XGBoost(0.808<[0.815,0.849]) 与 MLP(0.758<[0.800,0.837]) Acc 严格越界。"),
    "10.1111/os.14219": ("🟠 QUALIFIED_M2", "SINGLE_ROW_TYPO_OR_AMBIGUOUS", "TABLE 3 共 6 行中 5/6 行 Youden 精确闭合，仅 CRP cutoff 10.0 行报 0.515（正确 0.471，疑似笔误）。"),
    "10.21037/qims-24-15": ("🟠 QUALIFIED_M2", "SINGLE_ROW_TYPO_OR_AMBIGUOUS", "Table 3 共 15 行中 14/15 行 Youden 精确闭合，仅 Model 1 报 0.543 vs 0.630（疑似 Sens 0.769 单格笔误）。"),
    "10.1177/15330338241288751": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 全部 5/6 行 Acc 严格低于 [SPE,SEN]（如 Peri-Tumor Test 0.716<[0.766,0.863]）。"),
    "10.21037/tau-23-656": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 4(原 ADV-8 缺 XML，本次获取) Val(n=39) Clinical model Acc=0.744<[0.800,0.897](-0.056)。"),
    "10.21037/tcr-23-1324": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 2 Training PTV+3~+6(0.721<[0.7701,0.819]) 与 PTV0~+3(0.7725<[0.782,0.8492]) 两行严格越界。"),
    "10.1016/j.isci.2024.110493": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "HTML_T4 多行严重越界：eGFR Val Acc=1.000>[0.413,0.857]、KF2vs3 Radiomics 0.830<[0.840,0.864]。"),
    "10.1186/s12887-023-04432-0": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 2 Validation XGBoost(0.68<[0.72,0.81]) 与 LightGBM(0.69<[0.72,0.76]) Acc 严格越界。"),
    "10.3389/fcvm.2023.1173769": ("❌ RETRACT_CLAIM_FP", "CV_FOLD_AVERAGING_FP", "Table 2 全部指标为 5×5 重复分层交叉验证 mean±SD，折均 F1 合法偏离 HM(mean P, mean R)。"),
    "10.3389/fmed.2023.1221602": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "HTML_T2 Train & Internal Val 多行 F1 严重超出 max(P,R)（如 Internal Val LR 0.79 vs P=0.63/R=0.64）。"),
    "10.3389/fonc.2023.1118351": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 1 多行 Acc 严格越界（如 PA vs WT LR 0.88>[0.83,0.84]；WT vs BCA RF 0.94>[0.83,0.90]）。"),
    "10.3389/fonc.2023.1154327": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "HTML_T6 训练集 M7 Acc=0.780<[Spe=0.837,Sen=0.875](-0.057) 且 M9 Acc=0.830<[0.837,0.854]。"),
    "10.2147/idr.s417663": ("🟠 QUALIFIED_M2", "SINGLE_ROW_TYPO_OR_AMBIGUOUS", "Table 3 共 8 行中 7/8 行 F1 精确闭合，仅 Ext test EfficientNet-B3 报 91.5%（疑误抄下方 MVITV2 91.5%）。"),
    "10.1177/15330338231181260": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "HTML_T4 Nomogram Train(n=60) Acc=0.917>[0.857,0.869] 且 Radiomics Test(n=27) Acc=0.815<[0.833,0.889]。"),
    "10.4240/wjgs.v15.i10.2201": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 4 训练集 Decision tree Acc=0.951>[0.833,0.862] 且 Random forest Acc=0.951<[1.000,1.000]。"),
    "10.1186/s12957-023-03184-6": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 全部 3/4 行 Acc 严格越界（SUV/liver 0.946>[0.722,0.830]；CTU 0.784>[0.711,0.742]；Stage 0.659<[0.703,0.918]）。"),
    "10.1002/cai2.22": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 4 全部 8/8 行 F1 严格高于 max(P,R)（如 KNN F1=0.747 vs P=0.738/R=0.403，超 HM +0.226）。"),
    "10.3389/fonc.2022.766243": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 2 DLS Acc=83.7%<[Spec=88.7%,Sens=92.5%](-5.0pp)，其余 4 行闭合。"),
    "10.3389/fonc.2022.841678": ("🔴 PRIORITY_CONFIRMED_M2", "NONE", "Table 3 Training(n=74) Nomogram Acc=0.766<[Sens=0.811,Spec=0.889](-0.045)。"),
}

def map_adv8_fp_cause(s):
    s = (s or "").strip()
    mapping = {
        "NONE": "NONE",
        "p_values_parsed_as_metrics": "PVALUE_OR_REVIEW_TABLE_FP",
        "cited_literature": "PVALUE_OR_REVIEW_TABLE_FP",
        "ablation_duplicate_config": "BENIGN_TIE_OR_SATURATION_FP",
        "f1_formula_misuse_sens_spec": "HM_SENS_SPEC_FORMULA_MISUSE",
        "segmentation_metric_definition": "SEGMENTATION_METRIC_DEFINITION",
        "copy_paste_cell_typo": "SINGLE_ROW_TYPO_OR_AMBIGUOUS",
        "single_row_typo": "SINGLE_ROW_TYPO_OR_AMBIGUOUS",
        "single_digit_typo": "SINGLE_ROW_TYPO_OR_AMBIGUOUS",
        "clinical_cutoff_collision": "SINGLE_ROW_TYPO_OR_AMBIGUOUS",
        "discrete_prediction_collision": "SINGLE_ROW_TYPO_OR_AMBIGUOUS",
        "small_n_ceiling_collision": "BENIGN_TIE_OR_SATURATION_FP",
    }
    return mapping.get(s, s or "SINGLE_ROW_TYPO_OR_AMBIGUOUS")

def map_adv7_fp_cause(reason):
    r = reason or ""
    if "MULTICLASS_MERGED_CELL_FP" in r:
        return "MULTICLASS_MERGED_CELL_FP"
    if "BENIGN_IDENTICAL_FEATURE_TIE_FP" in r or "DISCRETE_SATURATION_COLLISION_FP" in r:
        return "BENIGN_TIE_OR_SATURATION_FP"
    if "CV_FOLD_AVERAGING" in r or "折均" in r:
        return "CV_FOLD_AVERAGING_FP"
    return "SINGLE_ROW_TYPO_OR_AMBIGUOUS"

rows_out = []
seen = set()
source_counts = Counter()

for m in master:
    doi = m["doi"].strip()
    dl = doi.lower()
    assert dl not in seen, f"Duplicate DOI: {doi}"
    seen.add(dl)
    hs = hits_by_doi.get(dl, [])
    rule_type = hs[0]["top_detector"] if hs else "UNKNOWN"

    # Prefer explicit NEW_65 (includes the 3 retries that ADV-7/ADV-8 missed XML for!)
    if dl in NEW_65:
        verdict, fp_cause, reason_cn = NEW_65[dl]
        source_counts["ADV13_FRESH_R2_XML"] += 1
    elif dl in adv8 and adv8[dl]["adv8_verdict"] != "PENDING_EXTERNAL_ASSET":
        a8 = adv8[dl]
        v8 = a8["adv8_verdict"]
        if v8 == "PRIORITY_INVESTIGATION":
            verdict = "🔴 PRIORITY_CONFIRMED_M2"
            fp_cause = "NONE"
        elif v8 == "QUALIFIED_ALTERNATIVE_POSSIBLE":
            verdict = "🟠 QUALIFIED_M2"
            fp_cause = map_adv8_fp_cause(a8["fp_root_cause"])
        elif v8 == "RETRACT_CLAIM_FP":
            verdict = "❌ RETRACT_CLAIM_FP"
            fp_cause = map_adv8_fp_cause(a8["fp_root_cause"])
        else:
            raise ValueError(f"Unexpected ADV8 verdict: {v8} for {doi}")
        reason_cn = f"[ADV-8继承] {a8['evidence_summary']}"
        source_counts["ADV8_CARRIED_OVER"] += 1
    elif dl in adv7 and adv7[dl]["xml_verification_status"] == "XML_VERIFIED":
        a7 = adv7[dl]
        v7 = a7["adv7_verdict"]
        if "PRIORITY_CONFIRMED" in v7:
            verdict = "🔴 PRIORITY_CONFIRMED_M2"
            fp_cause = "NONE"
        elif "QUALIFIED" in v7:
            verdict = "🟠 QUALIFIED_M2"
            fp_cause = map_adv7_fp_cause(a7["adv7_forensic_reason_zh"])
        elif "RETRACT_CLAIM_FP" in v7:
            verdict = "❌ RETRACT_CLAIM_FP"
            fp_cause = map_adv7_fp_cause(a7["adv7_forensic_reason_zh"])
        else:
            raise ValueError(f"Unexpected ADV7 verdict: {v7} for {doi}")
        reason_cn = f"[ADV-7继承] {a7['adv7_forensic_reason_zh']}"
        source_counts["ADV7_CARRIED_OVER"] += 1
    else:
        raise ValueError(f"Missing adjudication for {doi} ({m['pmcid']})")

    rows_out.append({
        "doi": doi,
        "pmcid": m["pmcid"],
        "pmid": m["pmid"],
        "rule_type": rule_type,
        "verdict": verdict,
        "fp_cause": fp_cause,
        "reason_cn": reason_cn,
    })

assert len(rows_out) == 102, f"Expected 102, got {len(rows_out)}"

# Sort: PRIORITY -> QUALIFIED -> RETRACT, then by rule_type
v_order = {"🔴 PRIORITY_CONFIRMED_M2": 0, "🟠 QUALIFIED_M2": 1, "❌ RETRACT_CLAIM_FP": 2}
rows_out.sort(key=lambda r: (v_order[r["verdict"]], r["rule_type"], r["doi"]))

csv_path = os.path.join(OUT_DIR, "m2_all102_adjudicated.csv")
with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["doi", "pmcid", "pmid", "rule_type", "verdict", "fp_cause", "reason_cn"])
    w.writeheader()
    w.writerows(rows_out)

purge_dois = [r["doi"] for r in rows_out if r["verdict"] == "❌ RETRACT_CLAIM_FP"]
purge_path = os.path.join(OUT_DIR, "m2_purge_dois.json")
with open(purge_path, "w", encoding="utf-8") as f:
    json.dump(purge_dois, f, ensure_ascii=False, indent=2)

verdict_counts = Counter(r["verdict"] for r in rows_out)
fp_cause_counts = Counter(r["fp_cause"] for r in rows_out if r["verdict"] == "❌ RETRACT_CLAIM_FP")
qual_cause_counts = Counter(r["fp_cause"] for r in rows_out if r["verdict"] == "🟠 QUALIFIED_M2")
rule_breakdown = {}
for rt in sorted({r["rule_type"] for r in rows_out}):
    sub = [r for r in rows_out if r["rule_type"] == rt]
    rule_breakdown[rt] = dict(Counter(r["verdict"] for r in sub))

n_red = verdict_counts["🔴 PRIORITY_CONFIRMED_M2"]
n_org = verdict_counts["🟠 QUALIFIED_M2"]
n_fp = verdict_counts["❌ RETRACT_CLAIM_FP"]

summary = {
    "stream": "method_M2_aimed_f1_youden_audit",
    "total_papers": len(rows_out),
    "xml_verified_count": len(rows_out),
    "xml_verification_rate": 1.0,
    "verdict_counts": {
        "PRIORITY_CONFIRMED_M2": n_red,
        "QUALIFIED_M2": n_org,
        "RETRACT_CLAIM_FP": n_fp,
    },
    "real_anomaly_precision_pct": round((n_red + n_org) / len(rows_out) * 100, 2),
    "strict_priority_rate_pct": round(n_red / len(rows_out) * 100, 2),
    "false_positive_rate_pct": round(n_fp / len(rows_out) * 100, 2),
    "adjudication_sources": dict(source_counts),
    "fp_taxonomy": dict(fp_cause_counts),
    "qualified_taxonomy": dict(qual_cause_counts),
    "by_rule_type": rule_breakdown,
    "purge_dois_count": len(purge_dois),
}
sum_path = os.path.join(OUT_DIR, "m2_summary.json")
with open(sum_path, "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

# Write concise Chinese executive report
md = [
    "# Red-Team ADV-13：`method_M2_aimed_f1_youden_audit` 全量 102/102 独立裁定与 FP 清洗报告",
    "",
    "## 1. 总体裁定结论（102/102，100.0% 原始 XML/HTML 核验）",
    "",
    "| 裁定等级 | 篇数 | 占比 | 定义 |",
    "|---|---:|---:|---|",
    f"| 🔴 `PRIORITY_CONFIRMED_M2` | **{n_red}** | {n_red/102*100:.1f}% | 原始 XML/HTML 实锤单队列闭式数学不可能或跨组合大块数据复制粘贴 |",
    f"| 🟠 `QUALIFIED_M2` | **{n_org}** | {n_org/102*100:.1f}% | 存在真实偏差但属公式误用（`F1=HM(Sens,Spec)`）、单格笔误、CV 折均存疑或像素分割定义差异 |",
    f"| ❌ `RETRACT_CLAIM_FP` | **{n_fp}** | {n_fp/102*100:.1f}% | 确证误报（需从 `retracted_fp_exclusions.json` 清洗剔除） |",
    f"| **合计** | **102** | **100.0%** | 真实异常准确率（🔴+🟠）= **{(n_red+n_org)/102*100:.1f}%**；确证误报率 = **{n_fp/102*100:.1f}%** |",
    "",
    f"- **核验来源复用（零重复劳动）**：继承 ADV-8 已核验 **{source_counts['ADV8_CARRIED_OVER']}** 篇 + ADV-7 已核验 **{source_counts['ADV7_CARRIED_OVER']}** 篇 + 本次 R2 新抓原始 XML/HTML 全量核验 **{source_counts['ADV13_FRESH_R2_XML']}** 篇（含补齐此前 ADV-8/ADV-7 缺失 XML 的全部 3 篇：`PMC12852002`、`PMC11228685`、`PMC12825770`，均已确证为 🔴）。",
    "",
    "## 2. 确证误报（❌ `RETRACT_CLAIM_FP`）分类与剔除清单（共 " + str(n_fp) + " 篇）",
    "",
    "| FP 根因分类 | 篇数 |",
    "|---|---:|",
]
for k, v in sorted(fp_cause_counts.items(), key=lambda x: -x[1]):
    md.append(f"| `{k}` | {v} |")

md += [
    "",
    "| # | DOI | PMCID | 规则类型 | FP 根因 | 关键证据 |",
    "|---:|---|---|---|---|---|",
]
for i, r in enumerate([x for x in rows_out if x["verdict"] == "❌ RETRACT_CLAIM_FP"], 1):
    md.append(f"| {i} | `{r['doi']}` | {r['pmcid']} | `{r['rule_type']}` | `{r['fp_cause']}` | {r['reason_cn']} |")

md += [
    "",
    "## 3. 分规则类型表现",
    "",
    "| 规则类型 (`top_detector`) | 🔴 PRIORITY | 🟠 QUALIFIED | ❌ FP | 合计 |",
    "|---|---:|---:|---:|---:|",
]
for rt, cnts in sorted(rule_breakdown.items()):
    cr = cnts.get("🔴 PRIORITY_CONFIRMED_M2", 0)
    co = cnts.get("🟠 QUALIFIED_M2", 0)
    cf = cnts.get("❌ RETRACT_CLAIM_FP", 0)
    md.append(f"| `{rt}` | {cr} | {co} | {cf} | {cr+co+cf} |")

md += [
    "",
    "## 4. 交付物路径",
    "",
    "- `m2_all102_adjudicated.csv`（102 篇全量逐篇裁定表）",
    "- `m2_purge_dois.json`（待剔除的全部 `" + str(n_fp) + "` 个 FP DOI 清单）",
    "- `m2_summary.json`（结构化汇总指标与 FP 分类）",
    "- `ADV13_REPORT.md`（本报告）",
]
rep_path = os.path.join(OUT_DIR, "ADV13_REPORT.md")
with open(rep_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md) + "\n")

print(json.dumps(summary, ensure_ascii=False, indent=2))
print("Wrote:", csv_path, purge_path, sum_path, rep_path)
