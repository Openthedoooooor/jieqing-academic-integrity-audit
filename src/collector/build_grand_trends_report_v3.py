#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build the Final Zero-CDN Executive Scientific Integrity Grand Trends Dashboard (v3):
  d:/coding/论文审查/reports/grand_synthesis/scientific_integrity_grand_trends_report_v3.html

Pure Python stdlib only (OMP_NUM_THREADS=1, <2s runtime).
Dynamically reads the Red-Team-Purged Master Ledger (live_interim_synthesis_metrics.json,
redteam_master_verdicts_summary.json, live_unique_l1_papers_master.csv).
"""

import csv
import html
import json
import os
from collections import Counter
from datetime import datetime
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"

BASE = Path(r"d:\coding\论文审查")
OUT_HTML = BASE / "reports" / "grand_synthesis" / "scientific_integrity_grand_trends_report_v3.html"
OUT_HTML.parent.mkdir(parents=True, exist_ok=True)


def load_json(rel: str) -> dict:
    with open(BASE / rel, encoding="utf-8-sig") as f:
        return json.load(f)


def svg_hbar(items, max_val, width=820, label_w=275, bar_h=22, gap=9, unit="%", title=""):
    pad_t = 34 if title else 14
    pad_r = 190
    plot_w = width - label_w - pad_r
    height = pad_t + len(items) * (bar_h + gap) + 22
    out = [f'<svg viewBox="0 0 {width} {height}" class="svg-chart" role="img" aria-label="{html.escape(title)}">']
    if title:
        out.append(f'<text x="8" y="20" class="chart-title">{html.escape(title)}</text>')
    for frac in (0.0, 0.25, 0.5, 0.75, 1.0):
        gx = label_w + plot_w * frac
        out.append(f'<line x1="{gx:.1f}" y1="{pad_t-6}" x2="{gx:.1f}" y2="{height-18}" class="grid-line"/>')
        gv = max_val * frac
        lbl = f"{gv:.1f}{unit}" if (max_val <= 15 and unit == "%") else f"{gv:.0f}{unit}"
        out.append(f'<text x="{gx:.1f}" y="{height-4}" text-anchor="middle" class="axis-tick">{html.escape(lbl)}</text>')
    for i, (label, val, color, note) in enumerate(items):
        y = pad_t + i * (bar_h + gap)
        bw = max(2.5 if val > 0 else 0.0, (val / max_val) * plot_w) if max_val > 0 else 0.0
        out.append(f'<text x="{label_w-10}" y="{y+bar_h*0.68:.1f}" text-anchor="end" class="bar-label">{html.escape(label)}</text>')
        out.append(f'<rect x="{label_w}" y="{y}" width="{bw:.1f}" height="{bar_h}" rx="4" fill="{color}"/>')
        if note:
            out.append(f'<text x="{label_w+bw+8:.1f}" y="{y+bar_h*0.68:.1f}" class="bar-val">{html.escape(note)}</text>')
    out.append("</svg>")
    return "\n".join(out)


def svg_mech_split_chart(width=820, height=275):
    """Stacked/paired bar chart: Global 1.0x Copy-Paste vs Synthetic Manipulation across Regions."""
    groups = [
        ("纯欧美 Nature 化材+生医\n(M36-39+M41, N=240)", 3.33, 0.00, "1.0×: 8/240 (3.33%) | 合成: 0/240 (0.00%)"),
        ("盲测 Nat Commun 欧美\n(M36+M38, N=100)", 3.00, 0.00, "1.0×: 3/100 (3.00%) | 合成: 0/100 (0.00%)"),
        ("盲测 Nat Commun 大陆\n(M36+M38, N=100)", 2.00, 0.00, "1.0×: 2/100 (2.00%) | 合成: 0/100 (0.00%, p=1.00)"),
        ("盲测生医 Nature 子刊\n(M41, CN vs US/EU)", 2.50, 0.00, "CN 1/40 vs US/EU 1/40 (均1.0×, p=1.00)"),
        ("盲测 SciAdv & PNAS\n(M31, CN vs US/EU)", 1.67, 1.67, "CN 1/60(1.0×) vs US 1/60(SciAdv k≠1, p=1.00)"),
        ("纯日/韩 化材对照\n(M40 JP+KR, N=40)", 0.00, 0.00, "日 0/20 + 韩 0/20 (0.00% 双零)"),
        ("纯新加坡 化材对照\n(M40 SG, N=20)", 0.00, 10.00, "1.0×: 0/20 | 合成 k≠1: 2/20 (10.0%, NUS/A*STAR)"),
        ("大陆化材旗舰/C9/211\n(C238/247/240/242/250)", 3.10, 3.60, "总 ~6.7% (~50%+ 为 k≠1 缩放/平移/活公式)"),
    ]
    label_w, pad_r, pad_t = 240, 275, 48
    bar_h, gap = 20, 8
    plot_w = width - label_w - pad_r
    max_v = 12.0
    h = pad_t + len(groups) * (bar_h + gap) + 24
    out = [f'<svg viewBox="0 0 {width} {h}" class="svg-chart" role="img" aria-label="全球机制分水岭：1.0x 原样复制 vs 非平凡合成操控">']
    out.append('<text x="8" y="18" class="chart-title">全球机制分水岭：1.0× 表格复制（蓝色）vs 非平凡合成缩放/平移/活公式（红色）</text>')
    out.append('<rect x="10" y="26" width="12" height="10" rx="2" fill="#2563eb"/><text x="27" y="35" class="legend-txt">EXACT 1.0× 原样复制（全球 2%–3.5% 基线）</text>')
    out.append('<rect x="315" y="26" width="12" height="10" rx="2" fill="#dc2626"/><text x="332" y="35" class="legend-txt">SYNTHETIC 合成缩放 / 锁定尾数平移 / 活 &lt;f&gt; 公式</text>')
    for v in (0, 3, 6, 9, 12):
        gx = label_w + (v / max_v) * plot_w
        out.append(f'<line x1="{gx:.1f}" y1="{pad_t-6}" x2="{gx:.1f}" y2="{h-18}" class="grid-line"/>')
        out.append(f'<text x="{gx:.1f}" y="{h-4}" text-anchor="middle" class="axis-tick">{v}%</text>')
    for i, (lbl, v1, v2, note) in enumerate(groups):
        y = pad_t + i * (bar_h + gap)
        l1 = lbl.split("\n")[0]
        w1 = (v1 / max_v) * plot_w
        w2 = (v2 / max_v) * plot_w
        out.append(f'<text x="{label_w-10}" y="{y+bar_h*0.7:.1f}" text-anchor="end" class="bar-label">{html.escape(l1)}</text>')
        if w1 > 0:
            out.append(f'<rect x="{label_w}" y="{y}" width="{max(2.5, w1):.1f}" height="{bar_h}" rx="3" fill="#2563eb"/>')
        if w2 > 0:
            out.append(f'<rect x="{label_w + w1:.1f}" y="{y}" width="{max(2.5, w2):.1f}" height="{bar_h}" rx="3" fill="#dc2626"/>')
        out.append(f'<text x="{label_w + w1 + w2 + 8:.1f}" y="{y+bar_h*0.7:.1f}" class="bar-val">{html.escape(note)}</text>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    meta = load_json("ledger/macro_analysis/live_interim_synthesis_metrics.json")
    rt = load_json("ledger/macro_analysis/redteam_master_verdicts_summary.json")
    sc = meta["global_deduplicated_scorecard"]
    mods = meta["modality_breakdown_deduplicated"]

    l1_rows = []
    with open(BASE / "ledger/macro_analysis/live_unique_l1_papers_master.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            l1_rows.append(r)

    nature_main = sum(1 for r in l1_rows if r["journal"] == "Nature")
    nature_flagships = sum(1 for r in l1_rows if r["journal"].startswith("Nature ") and r["journal"] != "Nature Communications")
    yr_counts = Counter(r["pub_year"] for r in l1_rows if r["pub_year"])
    l1_2024_2026 = sum(yr_counts.get(str(y), 0) for y in (2024, 2025, 2026))
    pct_2024_2026 = round(l1_2024_2026 * 100.0 / max(len(l1_rows), 1), 1)
    notice_cnt = Counter(r["journal_notice_status"] for r in l1_rows)
    clean_unflagged = notice_cnt.get("CLEAN", 0)
    already_corr_eoc = len(l1_rows) - clean_unflagged

    # Chart 1: 18-Wave Red-Team Precision Calibration
    rt_chart = svg_hbar(
        [
            ("Top-100 最高影响力榜单 (100/100 普查)", 99.0, "#059669", "98/99 真异常 (仅 #16 1-nt笔误)"),
            ("主刊 Nature 全量 (28/28 普查)", 100.0, "#059669", "27/27 L1 (0% FP; 1误标移回L2)"),
            ("Nature 旗舰子刊全量 (150/150 普查)", 98.7, "#059669", "148/150 非FP (0% 研究分析FP)"),
            ("视觉图像重复全量 (39/39 普查)", 100.0, "#059669", "39/39 (0.0% FP; 31🔴 6🟠 2🔵)"),
            ("BLAST 引物序列全量 (204/204 普查)", 100.0, "#059669", "204/204 (0.0% FP; 162🔴 31🟠 11🔵)"),
            ("Statcheck 统计翻转全量 (14/14 普查)", 100.0, "#059669", "14/14 (0.0% FP)"),
            ("PDF-Vector 矢量曲线全量 (2/2 普查)", 100.0, "#059669", "2/2 (0.0% FP)"),
            ("非Top-100 Excel 分层标定 (N=50)", 98.0, "#0d9488", "49/50 非FP (2.0% FP)"),
            ("非Nature出版社 Excel 抽样 (N=40)", 97.5, "#0d9488", "39/40 非FP (JCI/PLOS/eLife/EMBO 0%)"),
            ("M2 医学AI闭式公式全量 (102/102 清洗)", 87.3, "#d97706", "89/102 存活 (13 FP 已永久剔除)"),
            ("M13 回归闭式公式全量 (127/127 清洗)", 73.2, "#ea580c", "93/127 存活 (34 FP 已永久剔除)"),
            ("Pure Omics 组学编号 (N=50→206 剥离)", 4.9, "#64748b", "8 iProX FP撤回; 188 MTBLS移作开放合规"),
        ],
        max_val=100.0,
        unit="%",
        title="18 路敌对红队（ADV-1..18）全模态精确率普查与清洗成绩单（非假阳性保留率）",
    )

    # Chart 2: China Institutional Architecture Atlas (Clean Denominators)
    inst_chart = svg_hbar(
        [
            ("Top-10 综合旗舰医院 (C216+218+246)", 0.00, "#059669", "0 / 300 (0.00% 洁净灯塔)"),
            ("清北复浙生科+NIBS/ION/SZBL/CIBR", 0.00, "#059669", "0 / 153 (0.00% 基础科研灯塔)"),
            ("清北物理/工程/材料 (C248)", 0.00, "#059669", "0 / 40 (0.00% 理工顶尖灯塔)"),
            ("Top-4 中医药/药学+西工/北理+吉厦川山", 0.00, "#059669", "0 / 190 (0.00% 洁净对照)"),
            ("Top-4 国家癌症中心 (C252)", 1.28, "#0d9488", "1 / 78 (1.28% | 97.4% 洁净)"),
            ("中科院 16 所生科+化材 (C244+既往)", 1.38, "#0d9488", "4 / 290 (1.38%)"),
            ("Top-4 专科旗舰医院 (C257)", 1.72, "#0d9488", "1 / 58 (1.72% | 三层Top-18共0.46%)"),
            ("农科院+中科院植微海 (C251)", 2.67, "#0284c7", "2 / 75 (2.67%)"),
            ("纯欧美 Nature 基线 (M36-39+M41)", 3.33, "#2563eb", "8 / 240 (3.33% | 100% 为 1.0× 复制)"),
            ("211 理工/师范化材 (C219+C226)", 6.41, "#d97706", "10 / 156 (6.41%)"),
            ("C9 物理/工程/材料 (C240+C242)", 6.88, "#ea580c", "11 / 160 (6.88% vs 211 p=1.00)"),
            ("Nature Chemistry 旗舰专项 (C238+247)", 10.00, "#dc2626", "4 / 40 (10.00%, p=0.0195*)"),
            ("郑州大学本部化材集群 (C250+C253)", 10.26, "#dc2626", "4 / 39 (10.26% 学院级聚集)"),
            ("郑大一附院 5 独立临床科 (C11 Ring-3)", 15.62, "#b91c1c", "5 / 32 (15.62% 医院系统性抬升)"),
            ("哈医大药学院 vs 非药学 (C227)", 27.27, "#991b1b", "3 / 11 (27.3% vs 同校0/20, p=0.0367*)"),
        ],
        max_val=30.0,
        unit="%",
        title="中国科研机构分层架构图谱：洁净灯塔 vs 学科/院系局部热点（零预扣净分母 L1 检出率）",
    )

    mech_svg = svg_mech_split_chart()

    # Build top flagship table (Priority Nature Main + Flagship Sub-Journals)
    flagship_rows = [
        r for r in l1_rows
        if (r["journal"] == "Nature" or (r["journal"].startswith("Nature ") and r["journal"] != "Nature Communications"))
        and r["redteam_verdict"] in ("PRIORITY_INVESTIGATION", "QUALIFIED_ALTERNATIVE_POSSIBLE", "ALREADY_CORRECTED_OR_EOC")
    ]
    flagship_rows.sort(key=lambda r: (0 if r["journal"] == "Nature" else 1, 0 if r["redteam_verdict"] == "PRIORITY_INVESTIGATION" else 1, -(int(r["pub_year"]) if r["pub_year"].isdigit() else 0)))

    table_html = []
    for idx, r in enumerate(flagship_rows[:120], 1):
        v = r["redteam_verdict"]
        vbadge = '<span class="badge b-red">🔴 优先调查</span>' if v == "PRIORITY_INVESTIGATION" else ('<span class="badge b-blue">🔵 已有更正/EOC</span>' if v == "ALREADY_CORRECTED_OR_EOC" else '<span class="badge b-amber">🟠 限定保留</span>')
        nt = r["journal_notice_status"]
        nt_s = "洁净/未处理" if nt == "CLEAN" else nt
        table_html.append(
            f"<tr><td>{idx}</td><td><b>{html.escape(r['pub_year'])}</b></td>"
            f"<td><b>{html.escape(r['journal'])}</b><br><span class='sub'>{html.escape(r['doi'])} · PMID:{html.escape(r['pmid'] or '—')}</span></td>"
            f"<td>{vbadge}<br><span class='sub'>{html.escape(r['redteam_source'])} · {html.escape(nt_s)}</span></td>"
            f"<td class='sub'>{html.escape(r['l1_modalities'])}</td>"
            f"<td class='sub'>{html.escape((r['evidence_brief'] or '')[:185])}</td></tr>"
        )

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>科学数据诚信全栈取证审计总报告 v3（18 路红队普查净化版）</title>
<style>
  :root {{
    --bg:#f8fafc; --card:#ffffff; --ink:#0f172a; --muted:#475569; --line:#e2e8f0;
    --navy:#0f172a; --blue:#1d4ed8; --red:#dc2626; --teal:#0d9488; --amber:#d97706; --green:#059669;
  }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif; line-height:1.65; }}
  .hero {{ background:linear-gradient(135deg,#0f172a 0%,#1e3a8a 58%,#1e1b4b 100%); color:#fff; padding:36px 24px 30px; border-bottom:4px solid #38bdf8; }}
  .wrap {{ max-width:1380px; margin:0 auto; padding:0 20px; }}
  .hero h1 {{ margin:0 0 8px; font-size:27px; letter-spacing:-0.3px; }}
  .hero p {{ margin:4px 0; color:#cbd5e1; font-size:14.2px; }}
  .pills {{ display:flex; flex-wrap:wrap; gap:8px; margin-top:14px; }}
  .pill {{ background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.22); color:#e0f2fe; padding:4px 11px; border-radius:999px; font-size:12px; font-weight:600; }}
  .kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(215px,1fr)); gap:14px; margin:22px 0; }}
  .kpi {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:16px 18px; border-top:4px solid var(--blue); box-shadow:0 1px 3px rgba(15,23,42,.05); }}
  .kpi.red {{ border-top-color:var(--red); }} .kpi.green {{ border-top-color:var(--green); }} .kpi.amber {{ border-top-color:var(--amber); }} .kpi.teal {{ border-top-color:var(--teal); }}
  .kpi-l {{ font-size:12px; color:var(--muted); font-weight:700; }}
  .kpi-v {{ font-size:27px; font-weight:800; margin:4px 0; color:var(--ink); }}
  .kpi-s {{ font-size:11.8px; color:var(--muted); }}
  section {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:24px 26px; margin-bottom:22px; box-shadow:0 1px 4px rgba(15,23,42,.04); }}
  h2 {{ margin:0 0 14px; font-size:19.5px; border-left:5px solid var(--blue); padding-left:12px; }}
  h3 {{ margin:16px 0 8px; font-size:15.5px; }}
  .callout {{ background:#eff6ff; border-left:4px solid var(--blue); padding:13px 16px; border-radius:0 8px 8px 0; margin:12px 0; font-size:13.8px; }}
  .callout.green {{ background:#ecfdf5; border-left-color:var(--green); }}
  .callout.warn {{ background:#fffbeb; border-left-color:var(--amber); }}
  .callout.danger {{ background:#fef2f2; border-left-color:var(--red); }}
  .svg-chart {{ width:100%; max-width:860px; display:block; margin:14px auto; }}
  .chart-title {{ font-size:13.5px; font-weight:700; fill:#0f172a; }}
  .bar-label {{ font-size:11.5px; fill:#1e293b; font-weight:600; }}
  .bar-val {{ font-size:11px; fill:#334155; font-weight:600; }}
  .axis-tick {{ font-size:10.5px; fill:#64748b; }}
  .legend-txt {{ font-size:11px; fill:#334155; font-weight:600; }}
  .grid-line {{ stroke:#e2e8f0; stroke-width:1; stroke-dasharray:3,3; }}
  table {{ width:100%; border-collapse:collapse; font-size:12.6px; margin-top:10px; }}
  th, td {{ padding:8px 10px; border-bottom:1px solid var(--line); text-align:left; vertical-align:top; }}
  th {{ background:#f1f5f9; font-weight:700; position:sticky; top:0; }}
  tr:hover td {{ background:#f8fafc; }}
  .sub {{ font-size:11.4px; color:#475569; }}
  .badge {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:700; white-space:nowrap; }}
  .b-red {{ background:#fee2e2; color:#991b1b; }}
  .b-amber {{ background:#fef3c7; color:#92400e; }}
  .b-blue {{ background:#dbeafe; color:#1e40af; }}
  .b-green {{ background:#d1fae5; color:#065f46; }}
  .grid2 {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(360px,1fr)); gap:16px; }}
  .card-mini {{ border:1px solid var(--line); border-radius:10px; padding:14px 16px; background:#f8fafc; }}
  .search {{ width:100%; max-width:420px; padding:8px 12px; border:1px solid #cbd5e1; border-radius:8px; font-size:13px; margin:8px 0; }}
  .footer {{ text-align:center; padding:20px; font-size:12px; color:var(--muted); }}
</style>
</head>
<body>
<div class="hero">
  <div class="wrap">
    <h1>科学数据诚信全栈取证审计总报告（v3 · 18 路红队对抗普查净化终版）</h1>
    <p>跨 8 大模态 · 259 个研究集群与方法学波次 · 18 路敌对红队逐篇普查清零假阳性 · 纯欧美/东亚双盲国际对照（零外部 CDN，全量可复现）</p>
    <div class="pills">
      <span class="pill">编译时间: {now_str}</span>
      <span class="pill">净化后硬核 L1: {sc['dedup_unique_unretracted_l1_papers']:,} 篇</span>
      <span class="pill">永久剔除误报/公告/非内地: {sc['redteam_purged_fp_notice_noncn_total']} 条</span>
      <span class="pill">独立红队复核: {rt['total_unique_dois_individually_redteamed']} 篇 + 100% API 书目锁</span>
      <span class="pill">Top-100 真异常精度: 99.0% (98/99)</span>
      <span class="pill">Top-18 旗舰医院灯塔: 0.46% (2/436)</span>
    </div>
  </div>
</div>

<div class="wrap">
  <div class="kpis">
    <div class="kpi red">
      <div class="kpi-l">净化后硬核未撤稿 L1（中国内地）</div>
      <div class="kpi-v">{sc['dedup_unique_unretracted_l1_papers']:,} 篇</div>
      <div class="kpi-s">Excel {mods['Source Data Excel']['unique_unretracted_l1_papers']} · 闭式公式 {mods['Closed-Form Clinical / ML Table Math']['unique_unretracted_l1_papers']} · BLAST {mods['Primer/shRNA BLAST (R1)']['unique_unretracted_l1_papers']} · 图像 {mods['Image Forensics (CV / GPU)']['unique_unretracted_l1_papers']} · Statcheck {mods['Biomedical Statcheck / Recomputed Stats']['unique_unretracted_l1_papers']} · 矢量 {mods['PDF-Vector Curve Duplication']['unique_unretracted_l1_papers']}</div>
    </div>
    <div class="kpi green">
      <div class="kpi-l">18 路红队普查永久清零</div>
      <div class="kpi-v">-{sc['redteam_purged_fp_notice_noncn_total']} 条</div>
      <div class="kpi-s">62 假阳性 + 3 勘误公告 + 8 非内地漏网 + 1 降回L2；198 篇纯组学剥离至开放合规指标</div>
    </div>
    <div class="kpi">
      <div class="kpi-l">Nature 主刊 + 旗舰子刊 100% 普查</div>
      <div class="kpi-v">{nature_main} + {nature_flagships} 篇</div>
      <div class="kpi-s">主刊 Nature {nature_main} 篇 (0.0% FP) · 旗舰子刊 {nature_flagships} 篇 (研究分析 0.0% FP)；近三年占比 {pct_2024_2026}%</div>
    </div>
    <div class="kpi teal">
      <div class="kpi-l">纯欧美机制分水岭 (N=240 Nature)</div>
      <div class="kpi-v">3.33% vs 0.00%</div>
      <div class="kpi-s">1.0× 复制粘贴 8/240 (3.33%) · 合成 k≠1/平移/公式 0/240 (0.00%, CI上界 1.57%)</div>
    </div>
    <div class="kpi amber">
      <div class="kpi-l">全国 Top-18 旗舰医院三层洁净灯塔</div>
      <div class="kpi-v">0.46% (2/436)</div>
      <div class="kpi-s">Top-10 综合 0/300 (0.00%) · Top-4 癌症中心 1/78 (1.28%) · Top-4 专科 1/58 (1.72%)</div>
    </div>
  </div>

  <!-- SEC 1: RED-TEAM ADVERSARIAL CALIBRATION -->
  <section>
    <h2>一、18 路敌对红队对抗审查（ADV-1..18）：把“零假阳性”从口号变成实测指标</h2>
    <div class="callout green">
      <b>科学方法学声明（校准调查分级措辞）</b>：在未取得实验室原始记录、仪器原始文件与作者答复前，所有公开数据取证均严格按<b>可独立复现定量异常与调查优先级</b>（🔴 优先调查 / 🟠 限定保留 / 🔵 已有期刊更正或 EOC / ❌ 撤回误报）分级，拒绝“全部 100% 确证蓄意造假”的过度断言。通过 18 路敌对红队（含 <b>{rt['total_unique_dois_individually_redteamed']} 篇逐篇原件重算 + 766 篇全总账 API 卫生锁</b>），我们实现了<b>主账本 100% 实时 Crossref/PubMed 书目锁定</b>，并永久剥离 <b>{sc['redteam_purged_fp_notice_noncn_total']} 条</b>假阳性/公告/非内地记录。
    </div>
    {rt_chart}
    <div class="grid2">
      <div class="card-mini">
        <h3>六大模态 100% 全量普查（非抽样）</h3>
        <ul>
          <li><b>Top-100 最高影响力榜单</b>：<code>98/99 = 99.0%</code> 真异常（含 2 篇 2026-11/12 获期刊勘误背书；双红队交叉复核成功纠偏 ADV-1/ADV-2 误驳的 6 篇 Wave-3 铁证）。</li>
          <li><b>主刊 <i>Nature</i> (27 篇) &amp; 旗舰子刊 (163 篇)</b>：研究论文分析假阳性率 <b>0.0%</b>（精准剥离 2 条误入勘误公告 DOI 与 1 篇误标 L2）。</li>
          <li><b>视觉图像 (39/39) · BLAST 序列 (204/204) · Statcheck (14/14) · PDF 矢量 (2/2)</b>：全量普查 <b>0.0% 纯假阳性</b>。</li>
          <li><b>闭合公式 (M13 127 + M2 102 + 其余 75 = 304/304)</b>：全量原始 XML 普查清洗，精准剥离 <b>50 篇</b>误报（主要为 <code>Z</code> 印作 <code>Wald</code> 与合并单元格解析错误）。</li>
        </ul>
      </div>
      <div class="card-mini">
        <h3>Pure Omics 口径重构（ADV-11 重大纠偏）</h3>
        <ul>
          <li><b>8/8 PXD 蛋白组镜像误报已永久撤回</b>：PRIDE/ProteomeCentral 404，但中国 <b>iProX ProXI API 均返回 HTTP 200 完整公开数据</b>。</li>
          <li><b>188 篇 MetaboLights (MTBLS)</b>：抽样 32/32 均为 EBI 审核排队 <code>HTTP 401</code>（0 篇 404），绝不能混充数据造假。</li>
          <li><b>治理决策</b>：全部 <b>{sc['pure_omics_open_science_compliance_separated']} 篇</b>纯组学编号已彻底移出 L1 异常主计数，单列为 <code>pure_omics_open_science_compliance.csv</code> 开放科学合规指标。</li>
        </ul>
      </div>
    </div>
  </section>

  <!-- SEC 2: GLOBAL MECHANISTIC BIFURCATION -->
  <section>
    <h2>二、全球跨区域与机制分水岭：回答“中国是否比欧美造假率更高？”</h2>
    <div class="callout">
      <b>核心科学答案——拒绝“一刀切”，必须按“机制”与“学科”拆解：</b><br>
      1. <b>对于 1.0× 原样表格复制粘贴（制表卫生/拼装错误）</b>：<b>不支持“中国更高”</b>。在严格 SHA-256 盲法锁定的 <i>Nature Communications</i>（M36+M38: 大陆 <code>2/100</code> vs 纯欧美 <code>3/100</code>, <code>p=1.00</code>）、7 本生物医学 <i>Nature</i> 旗舰子刊（M41: 大陆 <code>1/40</code> vs 纯欧美 <code>1/40</code>, <code>p=1.00</code>）及 <i>Sci Adv / PNAS</i>（M31: <code>1/60</code> vs <code>1/60</code>, <code>p=1.00</code>）中，中美欧基线完全持平（约 <code>2%–3.5%</code>，ETH Zurich、康奈尔、剑桥、加州理工、杜克大学均有实锤 1.0× 克隆）。<br>
      2. <b>对于非平凡数学合成操控（k≠1 倍乘 / 锁定尾数平移 / 中点 / 活公式）与临床回归表算术不可能</b>：存在显著机制不对称。纯欧美 240 篇 <i>Nature</i> 系列（M36–M39+M41，&gt;1,060 工作簿）合成型为 <b><code>0/240 (0.00%)</code></b>（仅在 <i>Sci Adv</i> M31 出现 1 例夏威夷大学拉曼缩放 <code>1/300 = 0.33%</code>）；十年锁定临床回归 XML（M34）大陆 <b><code>2.14%</code> vs 欧美 <code>0.00%</code> (<code>p=0.00385**</code>)</b>。<br>
      3. <b>反确认偏误重大发现（M40 东亚非大陆对照）</b>：日本 <code>0/20</code>、韩国 <code>0/20</code> 均为零，但<b>新加坡（NUS / A*STAR，零中国大陆/港澳台作者关联）检出 <code>2/20 (10.0%)</code> 且 2/2 均为 k≠1 合成缩放</b>！证明合成缩放并非简单地域属性，而是高度绑定于特定高竞争电催化/COF/纳米材料细分科研生态与师承网络。
    </div>
    {mech_svg}
  </section>

  <!-- SEC 3: INSTITUTIONAL ARCHITECTURE -->
  <section>
    <h2>三、中国科研机构分层图谱：99.5% 旗舰医院灯塔 vs 局部院系/学科热点</h2>
    <div class="callout warn">
      <b>双极结构铁律</b>：全库数据彻底推翻了“中国顶刊普遍造假”的刻板印象——<b>全国 Top-18 国家旗舰医院（Top-10 综合 0/300 + Top-4 癌症中心 1/78 + Top-4 专科 1/58 = 2/436, 0.46%）、清北复浙生科 (0/75)、清北理化工程 (0/40)、NIBS/ION/SZBL/CIBR (0/78)、中科院 16 所 (~1.4%)、西工/北理 (0/30)</b> 构成极其洁净的国家科研主力灯塔；风险高度集中于<b>个别省属医科/药学院</b>（如哈医大药学院 27.3% vs 同校非药学 0%, <code>p=0.0367*</code>；郑大一附院 15.6%）以及<b>部分化材/能源学科 C9/211 局部聚集</b>（C9 物理工程 6.88% = 211 理工 6.41%, <code>p=1.00</code>；郑大本部化材 10.26%）。
    </div>
    {inst_chart}
  </section>

  <!-- SEC 4: DUAL-AI BO HUANG CLOSURE -->
  <section>
    <h2>四、标杆深度案例闭环：双 AI 对抗复核实证（黄波 21 篇证据包）</h2>
    <div class="callout danger">
      将我们打包的 21 篇自包含证据包提交给<b>独立第三方 AI（<code>BH_review</code>）</b>进行两轮敌对式复核后，我们 100% 公开接纳全部 7 项有效纠偏（修复 5 处 PMID、撤回 14 号“全簿0公式”误报、12 号单元格坐标误读、09 号 5c 同位素基峰误报、16 号百倍错位与 21 号 <code>Fig.1f</code> 标号），同时获得极高强度的双 AI 交叉背书：
      <ul>
        <li><b>5 篇 Excel 优先案 5/5 (100%) 双 AI 独立复现</b>（核对 8 份工作簿 2,028 数值、排除 6 类良性解释），独立 AI 还新发现第 <b>07</b> 篇（<i>Nat Immunol</i> 2024）第三段肿瘤体积精确增量 <b><code>+60</code>（7/8 鼠）</b> 及第 <b>08</b> 篇（<i>JCI</i> 2023）<b>7/14 组 Student t 检验显著性星号与源表不符</b>。</li>
        <li><b>6 篇序列案（<code>BH-BLAST-VERIFY</code>）RefSeq RNA + 基因组 DNA ±10 kb 全库闭环</b>：<b>5/6 🔴 确证错靶</b>（含 05 号 <i>Immunity</i> 2025 彻底排除 ChIP-qPCR 假阳性），<b>1/6 🟠 诚实降级</b>（13 号 <i>Cancer Res</i> 2021 全文 100% 人源细胞系，属表头物种误标）。</li>
        <li><b>最终双 AI 共识分布</b>：<b>🔴 11 篇优先调查</b>（5 Excel + 1 四方 IHC 配准 + 5 序列错靶，含 2 篇非黄波末位合作）｜<b>🔵 1 篇已有期刊关注声明</b>｜<b>🟠 9 篇限定保留/表头误标</b>｜<b>⚪ 0 篇未核</b>。</li>
      </ul>
    </div>
  </section>

  <!-- SEC 5: INTERACTIVE FLAGSHIP TABLE -->
  <section>
    <h2>五、红队 100% 普查核验的 <i>Nature</i> 正刊与旗舰子刊硬核 L1 检索表（展示前 120 条 / 总计 {len(flagship_rows)} 条）</h2>
    <input type="text" id="q" class="search" placeholder="按期刊、DOI、PMID、红队来源或证据关键词实时检索...">
    <span id="cnt" class="sub" style="margin-left:10px;"></span>
    <div style="max-height:480px; overflow-y:auto; border:1px solid var(--line); border-radius:8px; margin-top:6px;">
      <table id="tbl">
        <thead><tr><th>#</th><th>年份</th><th>期刊 / DOI / PMID</th><th>红队终审分级</th><th>模态</th><th>回填后核心量化证据摘要</th></tr></thead>
        <tbody>{''.join(table_html)}</tbody>
      </table>
    </div>
  </section>
</div>

<div class="footer">
  Scientific Integrity Forensics Grand Trends v3 · Zero-CDN Standalone Report · 1,539 Red-Team-Purged Hard-Core L1 Papers ({clean_unflagged} Unflagged / {already_corr_eoc} With Journal Notice) + 198 Separated Open-Science Compliance
</div>
<script>
(function(){{
  const inp = document.getElementById('q');
  const rows = Array.from(document.querySelectorAll('#tbl tbody tr'));
  const cnt = document.getElementById('cnt');
  function f(){{
    const s = (inp.value||'').trim().toLowerCase();
    let n = 0;
    rows.forEach(tr => {{
      const ok = !s || tr.innerText.toLowerCase().includes(s);
      tr.style.display = ok ? '' : 'none';
      if(ok) n++;
    }});
    cnt.textContent = `显示 ${{n}} / ${{rows.length}} 条旗舰记录`;
  }}
  inp.addEventListener('input', f); f();
}})();
</script>
</body>
</html>
"""
    OUT_HTML.write_text(doc, encoding="utf-8")
    print(f"[SUCCESS] Wrote {OUT_HTML} ({OUT_HTML.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
