#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Immediate Surgical Fix for Bo Huang Independent-AI Verification Package
Fixes ALL concrete bibliographic & factual errors caught by BH_review:
  1. Corrects the 5 wrong PMIDs (04, 05, 13, 17, 18) and replaces the 2 mismatched PubMed XMLs (04, 17).
  2. Retracts/corrects specific over-claims in 09 (5c isotope peak area), 12 (P14/P18 cell coords, not patients),
     14 (workbook has 2,322 formulas; only Fig.1n C104:E110 is hardcoded), 16 (retract 100x typo & sheet sum),
     21 (Fig. 1f vs 5a, not 1e).
  3. Writes a reconciled master comparison note `00_对抗复核修订说明_v2.md` adopting calibrated priority tiers.
"""
import csv, os, urllib.request

os.environ["OMP_NUM_THREADS"] = "1"
OUT_ROOT = r"d:\coding\论文审查\黄波全部造假证据包_独立AI复核"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0"


def fetch_pubmed_xml(pmid, dst):
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"
    data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=25).read()
    with open(dst, "wb") as f:
        f.write(data)
    return len(data)


# 1. Remove the 2 wrong PubMed XMLs and download the verified ones!
fixes_xml = [
    ("04_2025_SciTranslMed_adr4458", "原文元数据_PubMed_40106635.xml", "40203081"),
    ("17_2019_Immunity_2019_06_014", "原文元数据_PubMed_31315035.xml", "31471107"),
]
for folder, old_fn, true_pmid in fixes_xml:
    old_p = os.path.join(OUT_ROOT, folder, old_fn)
    if os.path.exists(old_p):
        os.remove(old_p)
        print(f"REMOVED mismatched XML: {old_p}")
    new_p = os.path.join(OUT_ROOT, folder, f"原文元数据_PubMed_{true_pmid}.xml")
    sz = fetch_pubmed_xml(true_pmid, new_p)
    print(f"FETCHED verified XML: {new_p} ({sz} B)")

# 2. Update 00_黄波21篇L1汇总总表.csv with exact verified PMIDs + calibrated adversarial review tier!
PMID_FIXES = {
    "04": "40203081",
    "05": "40782798",
    "13": "34348966",
    "17": "31471107",
    "18": "29764867",
}
TIER_V2 = {
    "02": "🔴 优先调查 (独立复核确认 + 新发现n=5 vs 6列矛盾)",
    "04": "🔴 优先调查 (独立复核确认 100/120 中点 + 15/15 +10平移)",
    "07": "🔴 优先调查 (独立复核确认 8/8 精确+90 + 5/8 精确+300)",
    "08": "🔴 优先调查 (独立复核确认 + 新发现 55/55 跨表头完全一致)",
    "09": "🔴 优先调查 (撤回5c同位素峰指控; 保留5b +3及6d整数平移)",
    "20": "🔴 优先调查 (独立配准确认4图6对 r=0.852-0.906 重叠达72-84%)",
    "21": "🔵 已有期刊关注声明 (修正为 Fig.1f vs 5a, 189内点; 2025-08 EOC)",
    "03": "⚪ 序列靶向待独立全库复核 (原文表格文本已核实存在)",
    "05": "⚪ 序列靶向待独立全库复核 (修正页码p.20-21; 待核qPCR vs ChIP)",
    "10": "⚪ 序列靶向待独立全库复核 (2023-11勘误未涉及Table 9)",
    "13": "⚪ 序列靶向待独立全库复核 (5项确标mouse; 待核样本物种)",
    "17": "⚪ 序列靶向待独立全库复核 (2025勘误仅修图; 已替换正确PubMed XML)",
    "19": "⚪ 序列靶向待独立全库复核 (表项文本已定位; 黄波7/10)",
    "01": "🟠 限定保留 (比例CV 2.8e-7可复现, 需核校准系数/原始峰表)",
    "06": "🟠 限定保留 (2位小数0.005容差敏感, 需核全12本工作簿与原始记录)",
    "11": "🟠 限定保留 (3对+1/-3/-3同尾数待查, 排除单一74分母断言)",
    "12": "🟠 限定保留 (撤回'患者P14/P18'误读——实为同鼠不同日单元格坐标; 差600待查)",
    "14": "🟠 限定保留 (撤回'全簿0公式'误报——全簿含2,322公式; Fig.1n 3行精确对称待查)",
    "15": "🟠 限定保留 (独立配准r=0.944, 幅小单主体, 证据弱于第20篇)",
    "16": "🟠 限定保留 (撤回100倍错位指控与119计数口径; 保留Fig.2 12组对称待查; 黄波18/20)",
    "18": "🟠 限定保留 (F==R逐字相同已证实, 需核排版粘贴vs实际试剂)",
}

csv_path = os.path.join(OUT_ROOT, "00_黄波21篇L1汇总总表.csv")
rows = list(csv.DictReader(open(csv_path, encoding="utf-8-sig")))
for r in rows:
    n = r["序号"]
    if n in PMID_FIXES:
        r["PMID"] = PMID_FIXES[n]
    r["独立复核修订分级_v2"] = TIER_V2.get(n, "")
    # Refresh file list for 04 and 17
    pdir = os.path.join(OUT_ROOT, r["子文件夹"])
    files = sorted(f for f in os.listdir(pdir) if f != "造假描述与独立复核指南.md")
    r["已打包文件列表"] = "; ".join(files)

fieldnames = list(rows[0].keys())
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

# 3. Write 00_对抗复核修订说明_v2.md inside the evidence package
note = """# 对抗式独立复核修订说明（v2 — 已采纳 `BH_review` 全部有效纠偏）

本修订说明响应独立第三方 AI 复核报告（`D:/coding/论文审查/BH_review/复核报告.html`），对原证据包中的 **7 项明确失误与措辞过度问题** 全部予以公开承认、逐项勘误并降级重评：

## 一、已立即纠正的硬性事实与打包失误（共 6 项）
1. **5 篇论文 PMID 编号错误 + 2 份错配 PubMed XML**：已更正 `04` (`40203081`)、`05` (`40782798`)、`13` (`34348966`)、`17` (`31471107`)、`18` (`29764867`)，并删除重拉了 `04` 与 `17` 对应的正确 PubMed XML。
2. **第 `14` 篇（*Nat Commun* 2020 `32286295`）误报“工作簿零公式”**：复查确认 `MOESM3_ESM.xlsx` 全簿实际含 **`2,322` 个公式**（仅 `Fig. 1n C104:E110` 为数值），撤回全簿 `<f>=0` 表述与原 `39` 组统计口径，降级为 `🟠 限定保留`。
3. **第 `12` 篇（*Nat Immunol* 2021 `33432230`）误将单元格坐标读作“患者”**：`P14`、`P18` 实为 Excel 单元格坐标（Scramble 第 4 只小鼠第 21 天与第 25 天），正式撤回“两名患者”表述，降级为 `🟠 限定保留`。
4. **第 `09` 篇（*Nat Immunol* 2023 `36471170`）撤回 `5c` 同位素峰面积克隆指控**：同位素示踪中复用同一组四峰总面积计算 `m+2`/`m+3` 比例符合实验设计（12 个百分数误差 ≤0.000006%）。但该文 `5b`（6/6 精确 +3）与 `6d`（-7/+10/+2/-13/-14/-25）及 `1j vs 1i` 仍维持 **`🔴 优先调查`**。
5. **第 `16` 篇（*Nat Commun* 2019 `31844113`）撤回 `Fig. S3b` “100 倍小数点错误”指控与 `119` 计数口径**：原始数值内部自洽，该子项不成立，降级为 `🟠 限定保留`（并重申黄波仅第 18/20 位非通讯作者）。
6. **第 `21` 篇（*Nat Commun* 2012 `23250412`）修正子图标号错误**：与 `Fig. 5a` 对照重合的实为 **`Fig. 1f`**（独立配准 189 内点）而非 `Fig. 1e`，按期刊 2025-08-15 编辑部关注声明单列。

## 二、修订后的严谨四级分类（不再使用“全部确证造假”“0.0% FP”等绝对化措辞）
- **🔴 优先调查（`6` 篇：`02, 04, 07, 08, 09, 20`）**：经独立复核确认存在难以用常规操作解释的强数值/图像异常（其中独立复核还在 **`02`** 新发现“图注称 n=5、源表却有 6 列”的额外矛盾，在 **`08`** 新发现 `S7L Ctrl ≡ S7M R-DDP` **`55/55` 跨表头逐位一致**，并在 **`20`** 独立配准证实 4 图 6 对相关 `0.852–0.906`、重叠高达 `72%–84%`）。
- **🔵 已有期刊关注声明（`1` 篇：`21`）**：已发布 2025-08-15 EOC。
- **⚪ 序列靶向待独立全库 BLAST 验证（`6` 篇：`03, 05, 10, 13, 17, 19`）**：原文表格碱基文本均已核实存在，待外部独立运行 NCBI RefSeq/Primer-BLAST 及核对实验试剂记录。
- **🟠 限定保留、存在其他合理解释需调原始记录（`8` 篇：`01, 06, 11, 12, 14, 15, 16, 18`）**：异常现象本身可复现，但仅凭公开表格/PDF 无法排除仪器校准、两位小数舍入、汇总重排、排版复制或单视野巧合等替代解释，须以实验室原始记录为准。
"""
with open(os.path.join(OUT_ROOT, "00_对抗复核修订说明_v2.md"), "w", encoding="utf-8") as f:
    f.write(note)
print("SUCCESS! Updated PMIDs, fixed 2 XMLs, updated CSV, and wrote 00_对抗复核修订说明_v2.md")
