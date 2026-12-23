#!/usr/bin/env python3
"""
Unified Multi-Modal Paper Data Integrity Audit Report Generator.

Merges standardized findings (JSON / JSONL) produced by all 5 detection modules:
  - image_gpu       (image_forensics)
  - vector_excel    (vector_spectra, excel_stats)
  - seq_reagent     (seq_reagent)
  - omics_forensics (omics_forensics)
  - text_citation   (text_citation)

Validates findings against `finding_schema.json` and renders:
  1. Self-contained interactive Chinese HTML Audit Dashboard (dark/light toggle,
     tier/modality/search filters, evidence tables, copyable repro commands,
     and browser-persistent dual-reviewer sign-off with JSON export).
  2. Clean GitHub-Flavored Markdown summary (`audit_summary.md`) for archiving.
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import json
import mimetypes
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

from jinja2 import Environment, BaseLoader, select_autoescape

SCHEMA_PATH = Path(__file__).resolve().parent / "finding_schema.json"

REQUIRED_FIELDS = (
    "paper_id",
    "doi",
    "modality",
    "engine",
    "tier",
    "category",
    "confidence",
    "summary_zh",
    "technical_evidence",
    "artifact_paths",
    "repro_command",
)

VALID_MODALITIES = {
    "image_forensics": "图像与实验照片",
    "vector_spectra": "PDF 矢量图谱与曲线",
    "excel_stats": "Source Data 与统计数值",
    "seq_reagent": "核酸序列与试剂细胞系",
    "omics_forensics": "高通量测序与多组学",
    "text_citation": "文本、引文与 AI 痕迹",
}

VALID_TIERS = {
    "L1": {"label": "L1 高确定性客观异常", "order": 0},
    "L2": {"label": "L2 中高度可疑（待查原始数据）", "order": 1},
    "L3": {"label": "L3 风险预警 / 优先级信号", "order": 2},
}


def compute_finding_id(finding: Dict[str, Any]) -> str:
    """Compute a stable deterministic ID for deduplication."""
    key_obj = {
        "paper_id": finding.get("paper_id"),
        "modality": finding.get("modality"),
        "engine": finding.get("engine"),
        "category": finding.get("category"),
        "location": finding.get("location"),
        "summary_zh": finding.get("summary_zh"),
    }
    raw = json.dumps(key_obj, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return "F-" + hashlib.sha256(raw).hexdigest()[:12].upper()


def validate_finding(raw: Dict[str, Any]) -> Tuple[Dict[str, Any], List[str]]:
    """Validate and normalize a single finding dict against schema rules."""
    errors: List[str] = []
    if not isinstance(raw, dict):
        return {}, ["Finding entry is not a JSON object"]

    for field in REQUIRED_FIELDS:
        if field not in raw:
            errors.append(f"Missing required field: {field}")

    modality = raw.get("modality")
    if modality not in VALID_MODALITIES:
        errors.append(f"Invalid modality {modality!r}; expected one of {sorted(VALID_MODALITIES)}")

    tier = raw.get("tier")
    if tier not in VALID_TIERS:
        errors.append(f"Invalid tier {tier!r}; expected L1/L2/L3")

    conf = raw.get("confidence")
    if not isinstance(conf, (int, float)) or not (0.0 <= float(conf) <= 1.0):
        errors.append(f"Invalid confidence {conf!r}; expected float in [0.0, 1.0]")

    if not isinstance(raw.get("technical_evidence"), dict):
        errors.append("technical_evidence must be a JSON object")

    if not isinstance(raw.get("artifact_paths"), list):
        errors.append("artifact_paths must be a list of strings")

    if errors:
        return raw, errors

    normalized = dict(raw)
    normalized["confidence"] = round(float(conf), 4)
    normalized.setdefault("finding_id", compute_finding_id(normalized))
    normalized.setdefault("pmcid", None)
    normalized.setdefault("pmid", None)
    normalized.setdefault("paper_title", "")
    normalized.setdefault("journal", "")
    normalized.setdefault("year", None)
    normalized.setdefault("corresponding_author", None)
    normalized.setdefault("location", {})
    normalized.setdefault(
        "created_at",
        dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    )
    normalized.setdefault(
        "review",
        {
            "reviewer_1": None,
            "reviewer_1_verdict": "pending",
            "reviewer_2": None,
            "reviewer_2_verdict": "pending",
            "notes": "",
        },
    )
    return normalized, []


def load_findings_from_paths(paths: Iterable[Path], strict: bool = False) -> Tuple[List[Dict[str, Any]], List[str]]:
    """Load findings from .json (object, list, or {findings: [...]}) or .jsonl files."""
    findings: List[Dict[str, Any]] = []
    warnings: List[str] = []
    seen_ids = set()

    for p in paths:
        if not p.exists():
            warnings.append(f"Input path does not exist: {p}")
            continue
        text = p.read_text(encoding="utf-8").strip()
        if not text:
            continue

        raw_items: List[Any] = []
        if p.suffix.lower() == ".jsonl":
            for lineno, line in enumerate(text.splitlines(), 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    raw_items.append(json.loads(line))
                except json.JSONDecodeError as exc:
                    msg = f"{p}:{lineno} JSON decode error: {exc}"
                    if strict:
                        raise ValueError(msg) from exc
                    warnings.append(msg)
        else:
            data = json.loads(text)
            if isinstance(data, list):
                raw_items.extend(data)
            elif isinstance(data, dict) and isinstance(data.get("findings"), list):
                raw_items.extend(data["findings"])
            elif isinstance(data, dict):
                raw_items.append(data)
            else:
                warnings.append(f"{p}: unsupported top-level JSON structure")

        for idx, item in enumerate(raw_items):
            norm, errs = validate_finding(item)
            if errs:
                msg = f"{p}[{idx}] validation errors: {'; '.join(errs)}"
                if strict:
                    raise ValueError(msg)
                warnings.append(msg)
                continue
            fid = norm["finding_id"]
            if fid in seen_ids:
                continue
            seen_ids.add(fid)
            findings.append(norm)

    findings.sort(
        key=lambda f: (
            VALID_TIERS[f["tier"]]["order"],
            -float(f["confidence"]),
            str(f.get("paper_id", "")),
            str(f.get("modality", "")),
        )
    )
    return findings, warnings


def _maybe_embed_image(path_str: str, max_bytes: int = 1_500_000) -> Optional[str]:
    """Return data URI if path points to an existing small image file."""
    try:
        p = Path(path_str)
        if not p.is_file():
            return None
        mime, _ = mimetypes.guess_type(str(p))
        if not mime or not mime.startswith("image/"):
            return None
        size = p.stat().st_size
        if size == 0 or size > max_bytes:
            return None
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        return f"data:{mime};base64,{b64}"
    except OSError:
        return None


def summarize_findings(
    findings: List[Dict[str, Any]],
    papers_meta: Optional[Dict[str, Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Compute dashboard summary statistics and paper-level grouping."""
    papers_meta = papers_meta or {}
    tier_counts = Counter(f["tier"] for f in findings)
    modality_counts = Counter(f["modality"] for f in findings)
    engine_counts = Counter(f["engine"] for f in findings)

    paper_groups: Dict[str, Dict[str, Any]] = {}
    for pid, meta in papers_meta.items():
        paper_groups[pid] = {
            "paper_id": pid,
            "doi": meta.get("doi"),
            "pmcid": meta.get("pmcid"),
            "title": meta.get("title", ""),
            "journal": meta.get("journal", ""),
            "year": meta.get("year"),
            "corresponding_author": meta.get("corresponding_author"),
            "findings": [],
            "tier_counts": Counter(),
        }

    for f in findings:
        pid = f["paper_id"]
        if pid not in paper_groups:
            paper_groups[pid] = {
                "paper_id": pid,
                "doi": f.get("doi"),
                "pmcid": f.get("pmcid"),
                "title": f.get("paper_title", ""),
                "journal": f.get("journal", ""),
                "year": f.get("year"),
                "corresponding_author": f.get("corresponding_author"),
                "findings": [],
                "tier_counts": Counter(),
            }
        grp = paper_groups[pid]
        if not grp["title"] and f.get("paper_title"):
            grp["title"] = f["paper_title"]
        if not grp["doi"] and f.get("doi"):
            grp["doi"] = f["doi"]
        if not grp["journal"] and f.get("journal"):
            grp["journal"] = f["journal"]
        if not grp["year"] and f.get("year"):
            grp["year"] = f["year"]
        grp["findings"].append(f)
        grp["tier_counts"][f["tier"]] += 1

    sorted_papers = sorted(
        paper_groups.values(),
        key=lambda g: (
            -g["tier_counts"]["L1"],
            -g["tier_counts"]["L2"],
            -g["tier_counts"]["L3"],
            g["paper_id"],
        ),
    )

    clean_papers = sum(1 for g in sorted_papers if not g["findings"])
    flagged_papers = len(sorted_papers) - clean_papers

    return {
        "total_papers": len(sorted_papers),
        "flagged_papers": flagged_papers,
        "clean_papers": clean_papers,
        "total_findings": len(findings),
        "tier_counts": {t: tier_counts.get(t, 0) for t in ("L1", "L2", "L3")},
        "modality_counts": {m: modality_counts.get(m, 0) for m in VALID_MODALITIES},
        "engine_counts": dict(engine_counts.most_common()),
        "papers": sorted_papers,
    }


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{ report_title }}</title>
<style>
  :root {
    --bg: #f5f7fb;
    --surface: #ffffff;
    --surface-2: #f0f4fa;
    --border: #dce3ee;
    --text: #162033;
    --muted: #5a677d;
    --accent: #2457c5;
    --l1-bg: #fdecec; --l1-fg: #b42318; --l1-bd: #f5b5b0;
    --l2-bg: #fff4e5; --l2-fg: #b54708; --l2-bd: #f7ce97;
    --l3-bg: #eaf2ff; --l3-fg: #1d4ed8; --l3-bd: #bfd6ff;
    --ok-bg: #ecfdf3; --ok-fg: #067647; --ok-bd: #a6f4c5;
    --code-bg: #0f172a; --code-fg: #e2e8f0;
    --shadow: 0 2px 10px rgba(15, 23, 42, 0.06);
  }
  [data-theme="dark"] {
    --bg: #0b1120;
    --surface: #131c31;
    --surface-2: #1b2640;
    --border: #2a3959;
    --text: #e6edf8;
    --muted: #9aa8c4;
    --accent: #60a5fa;
    --l1-bg: #3b1219; --l1-fg: #fda4af; --l1-bd: #7f1d1d;
    --l2-bg: #3a230a; --l2-fg: #fcd34d; --l2-bd: #854d0e;
    --l3-bg: #12264a; --l3-fg: #93c5fd; --l3-bd: #1e40af;
    --ok-bg: #0b2e22; --ok-fg: #6ee7b7; --ok-bd: #065f46;
    --code-bg: #060a14; --code-fg: #cbd5e1;
    --shadow: 0 4px 16px rgba(0, 0, 0, 0.35);
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
    background: var(--bg); color: var(--text); line-height: 1.6;
  }
  .container { max-width: 1360px; margin: 0 auto; padding: 20px 24px 60px; }
  header {
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
    background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
    padding: 18px 22px; box-shadow: var(--shadow); margin-bottom: 18px;
  }
  header h1 { margin: 0; font-size: 1.45rem; letter-spacing: -0.01em; }
  .meta-line { font-size: 0.85rem; color: var(--muted); margin-top: 4px; }
  .header-actions { display: flex; gap: 10px; flex-wrap: wrap; }
  button, .btn {
    cursor: pointer; border: 1px solid var(--border); background: var(--surface-2); color: var(--text);
    padding: 7px 13px; border-radius: 8px; font-size: 0.86rem; font-weight: 500; transition: all 0.15s;
  }
  button:hover { border-color: var(--accent); color: var(--accent); }
  .btn-primary { background: var(--accent); color: #fff; border-color: var(--accent); }
  .btn-primary:hover { opacity: 0.9; color: #fff; }
  .notice {
    background: var(--l3-bg); border: 1px solid var(--l3-bd); color: var(--l3-fg);
    border-radius: 10px; padding: 12px 16px; font-size: 0.9rem; margin-bottom: 18px;
  }
  .kpi-grid {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 12px; margin-bottom: 18px;
  }
  .kpi-card {
    background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
    padding: 14px 16px; box-shadow: var(--shadow);
  }
  .kpi-label { font-size: 0.8rem; color: var(--muted); }
  .kpi-val { font-size: 1.75rem; font-weight: 700; margin-top: 4px; }
  .kpi-l1 .kpi-val { color: var(--l1-fg); }
  .kpi-l2 .kpi-val { color: var(--l2-fg); }
  .kpi-l3 .kpi-val { color: var(--l3-fg); }
  .kpi-ok .kpi-val { color: var(--ok-fg); }
  .modality-bar {
    display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px;
  }
  .mod-pill {
    background: var(--surface); border: 1px solid var(--border); border-radius: 999px;
    padding: 5px 12px; font-size: 0.82rem; display: flex; align-items: center; gap: 6px;
  }
  .mod-pill strong { color: var(--accent); }
  .filters {
    display: flex; flex-wrap: wrap; gap: 10px; align-items: center;
    background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
    padding: 12px 16px; margin-bottom: 18px; box-shadow: var(--shadow);
  }
  .filters select, .filters input {
    background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
    border-radius: 8px; padding: 7px 10px; font-size: 0.88rem;
  }
  .filters input[type="search"] { flex: 1; min-width: 220px; }
  .paper-section {
    background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
    margin-bottom: 16px; box-shadow: var(--shadow); overflow: hidden;
  }
  .paper-header {
    padding: 14px 18px; background: var(--surface-2); border-bottom: 1px solid var(--border);
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  }
  .paper-title { font-weight: 700; font-size: 1.02rem; }
  .paper-sub { font-size: 0.83rem; color: var(--muted); }
  .paper-badges { display: flex; gap: 6px; flex-wrap: wrap; }
  .badge {
    display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 0.78rem;
    font-weight: 600; border: 1px solid transparent;
  }
  .badge-L1 { background: var(--l1-bg); color: var(--l1-fg); border-color: var(--l1-bd); }
  .badge-L2 { background: var(--l2-bg); color: var(--l2-fg); border-color: var(--l2-bd); }
  .badge-L3 { background: var(--l3-bg); color: var(--l3-fg); border-color: var(--l3-bd); }
  .badge-ok { background: var(--ok-bg); color: var(--ok-fg); border-color: var(--ok-bd); }
  .badge-mod { background: var(--surface); color: var(--text); border-color: var(--border); }
  .finding-list { padding: 14px 18px; display: flex; flex-direction: column; gap: 12px; }
  .finding-card {
    border: 1px solid var(--border); border-radius: 11px; padding: 14px 16px;
    background: var(--surface);
  }
  .finding-top {
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px;
    margin-bottom: 8px;
  }
  .finding-tags { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
  .conf-wrap { display: flex; align-items: center; gap: 8px; font-size: 0.82rem; color: var(--muted); }
  .conf-bar { width: 88px; height: 8px; background: var(--surface-2); border-radius: 999px; overflow: hidden; border: 1px solid var(--border); }
  .conf-fill { height: 100%; background: var(--accent); }
  .summary-zh { font-size: 0.96rem; margin: 6px 0 10px; }
  .meta-grid {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 10px; margin-bottom: 10px;
  }
  .box {
    background: var(--surface-2); border: 1px solid var(--border); border-radius: 8px;
    padding: 10px 12px; font-size: 0.84rem;
  }
  .box-title { font-weight: 600; font-size: 0.8rem; color: var(--muted); margin-bottom: 6px; text-transform: uppercase; }
  .kv-table { width: 100%; border-collapse: collapse; font-size: 0.82rem; }
  .kv-table td { padding: 3px 6px; border-bottom: 1px dashed var(--border); vertical-align: top; word-break: break-word; }
  .kv-table td:first-child { color: var(--muted); width: 38%; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
  pre.repro {
    background: var(--code-bg); color: var(--code-fg); padding: 9px 12px; border-radius: 8px;
    font-size: 0.8rem; overflow-x: auto; margin: 6px 0 0; position: relative;
  }
  .repro-row { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-top: 6px; }
  .artifact-gallery { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 8px; }
  .artifact-gallery img { max-height: 220px; border-radius: 8px; border: 1px solid var(--border); }
  .review-box {
    margin-top: 10px; padding-top: 10px; border-top: 1px dashed var(--border);
    display: flex; flex-wrap: wrap; gap: 10px; align-items: center; font-size: 0.83rem;
  }
  .review-box select, .review-box input {
    background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
    border-radius: 6px; padding: 5px 8px; font-size: 0.82rem;
  }
  .review-box input[type="text"] { flex: 1; min-width: 180px; }
  .empty-state { text-align: center; padding: 36px; color: var(--muted); }
  footer { margin-top: 28px; text-align: center; font-size: 0.82rem; color: var(--muted); }
</style>
</head>
<body>
<div class="container">
  <header>
    <div>
      <h1>{{ report_title }}</h1>
      <div class="meta-line">生成时间（UTC）：{{ generated_at }} · 报告编号：{{ report_id }} · 校验规范：finding_schema.v1</div>
    </div>
    <div class="header-actions">
      <button type="button" onclick="toggleTheme()">切换深色/浅色主题</button>
      <button type="button" class="btn-primary" onclick="exportReviewDecisions()">导出双人复核签核 JSON</button>
    </div>
  </header>

  <div class="notice">
    <strong>合规与中立声明：</strong>本看板汇总多模态自动化检测引擎输出的<strong>客观、可复现技术异常与数据不一致（Anomalies &amp; Discrepancies）</strong>，不代表对作者主观意图的定性判断。所有 <strong>L1 / L2</strong> 告警均须经<strong>双人独立复核</strong>并核验原始数据与可复现命令后方可采信；<strong>L3</strong> 仅作为队列优先级排序参考信号。
  </div>

  <div class="kpi-grid">
    <div class="kpi-card"><div class="kpi-label">纳入审查论文数</div><div class="kpi-val">{{ summary.total_papers }}</div></div>
    <div class="kpi-card kpi-l1"><div class="kpi-label">L1 高确定性客观异常</div><div class="kpi-val">{{ summary.tier_counts.L1 }}</div></div>
    <div class="kpi-card kpi-l2"><div class="kpi-label">L2 中高度可疑（待查原数）</div><div class="kpi-val">{{ summary.tier_counts.L2 }}</div></div>
    <div class="kpi-card kpi-l3"><div class="kpi-label">L3 风险预警 / 排序信号</div><div class="kpi-val">{{ summary.tier_counts.L3 }}</div></div>
    <div class="kpi-card kpi-ok"><div class="kpi-label">无异常论文数</div><div class="kpi-val">{{ summary.clean_papers }}</div></div>
  </div>

  <div class="modality-bar">
    {% for mod_key, mod_label in modality_labels.items() %}
    <span class="mod-pill">{{ mod_label }} <strong>{{ summary.modality_counts[mod_key] }}</strong></span>
    {% endfor %}
  </div>

  <div class="filters">
    <select id="filterTier" onchange="applyFilters()">
      <option value="ALL">全部证据等级 (L1/L2/L3)</option>
      <option value="L1">仅 L1 高确定性异常</option>
      <option value="L2">仅 L2 待核查原始数据</option>
      <option value="L3">仅 L3 风险预警信号</option>
    </select>
    <select id="filterModality" onchange="applyFilters()">
      <option value="ALL">全部模态</option>
      {% for mod_key, mod_label in modality_labels.items() %}
      <option value="{{ mod_key }}">{{ mod_label }} ({{ mod_key }})</option>
      {% endfor %}
    </select>
    <select id="filterVerdict" onchange="applyFilters()">
      <option value="ALL">全部复核状态</option>
      <option value="pending">待双人复核</option>
      <option value="confirmed">已确认异常</option>
      <option value="needs_raw_data">需进一步核验原数</option>
      <option value="false_positive">判定误报</option>
    </select>
    <input type="search" id="filterQuery" placeholder="检索 DOI、PMCID、论文标题、异常类别、引擎或摘要..." oninput="applyFilters()">
    <span id="visibleCount" style="font-size:0.84rem;color:var(--muted);"></span>
  </div>

  <div id="papersContainer">
  {% for paper in summary.papers %}
    <section class="paper-section" data-paper-id="{{ paper.paper_id }}">
      <div class="paper-header">
        <div>
          <div class="paper-title">{{ paper.title or paper.paper_id }}</div>
          <div class="paper-sub">
            ID: <code>{{ paper.paper_id }}</code>
            {% if paper.doi %} · DOI: <a href="https://doi.org/{{ paper.doi }}" target="_blank" rel="noopener">{{ paper.doi }}</a>{% endif %}
            {% if paper.pmcid %} · {{ paper.pmcid }}{% endif %}
            {% if paper.journal %} · {{ paper.journal }}{% endif %}
            {% if paper.year %} ({{ paper.year }}){% endif %}
            {% if paper.corresponding_author %} · 通讯/课题组: {{ paper.corresponding_author }}{% endif %}
          </div>
        </div>
        <div class="paper-badges">
          {% if paper.tier_counts.L1 %}<span class="badge badge-L1">L1: {{ paper.tier_counts.L1 }}</span>{% endif %}
          {% if paper.tier_counts.L2 %}<span class="badge badge-L2">L2: {{ paper.tier_counts.L2 }}</span>{% endif %}
          {% if paper.tier_counts.L3 %}<span class="badge badge-L3">L3: {{ paper.tier_counts.L3 }}</span>{% endif %}
          {% if not paper.findings %}<span class="badge badge-ok">未检出自动化异常</span>{% endif %}
        </div>
      </div>

      <div class="finding-list">
      {% if not paper.findings %}
        <div class="meta-line">所有已运行检测模块未在该论文中触发告警。</div>
      {% endif %}
      {% for f in paper.findings %}
        <article class="finding-card"
          data-fid="{{ f.finding_id }}"
          data-tier="{{ f.tier }}"
          data-modality="{{ f.modality }}"
          data-search="{{ (paper.paper_id ~ ' ' ~ (paper.doi or '') ~ ' ' ~ (paper.title or '') ~ ' ' ~ f.category ~ ' ' ~ f.engine ~ ' ' ~ f.summary_zh) | lower }}">
          <div class="finding-top">
            <div class="finding-tags">
              <span class="badge badge-{{ f.tier }}">{{ f.tier }}</span>
              <span class="badge badge-mod">{{ modality_labels[f.modality] }}</span>
              <span class="badge badge-mod">{{ f.category }}</span>
              <code style="font-size:0.78rem;color:var(--muted);">{{ f.finding_id }} · {{ f.engine }}</code>
            </div>
            <div class="conf-wrap">
              <span>置信度 {{ "%.1f"|format(f.confidence * 100) }}%</span>
              <div class="conf-bar"><div class="conf-fill" style="width: {{ (f.confidence * 100)|round|int }}%;"></div></div>
            </div>
          </div>

          <div class="summary-zh">{{ f.summary_zh }}</div>

          <div class="meta-grid">
            <div class="box">
              <div class="box-title">定位与元数据 (Location)</div>
              <table class="kv-table">
                {% if f.location %}
                  {% for k, v in f.location.items() %}
                    {% if v is not none and v != '' %}
                    <tr><td>{{ k }}</td><td>{{ v }}</td></tr>
                    {% endif %}
                  {% endfor %}
                {% else %}
                  <tr><td>file</td><td>{{ paper.paper_id }}</td></tr>
                {% endif %}
              </table>
            </div>
            <div class="box">
              <div class="box-title">客观量化证据 (Technical Evidence)</div>
              <table class="kv-table">
                {% for k, v in f.technical_evidence.items() %}
                <tr><td>{{ k }}</td><td>{{ v }}</td></tr>
                {% endfor %}
              </table>
            </div>
          </div>

          {% if f.artifact_paths %}
          <div class="box" style="margin-bottom:8px;">
            <div class="box-title">证据产物路径 (Artifacts)</div>
            <ul style="margin:4px 0 0 18px;padding:0;font-size:0.82rem;">
              {% for ap in f.artifact_paths %}
              <li><code>{{ ap }}</code></li>
              {% endfor %}
            </ul>
            {% if embedded_images.get(f.finding_id) %}
            <div class="artifact-gallery">
              {% for data_uri in embedded_images[f.finding_id] %}
              <img src="{{ data_uri }}" alt="evidence artifact">
              {% endfor %}
            </div>
            {% endif %}
          </div>
          {% endif %}

          <div class="repro-row">
            <span class="box-title" style="margin:0;">独立复现命令 (Repro Command)</span>
            <button type="button" onclick="copyText(this, {{ f.repro_command | tojson }})">复制命令</button>
          </div>
          <pre class="repro"><code>{{ f.repro_command }}</code></pre>

          <div class="review-box" data-review-fid="{{ f.finding_id }}">
            <strong>双人复核签核：</strong>
            <label>复核员 A:
              <select class="rev-r1" onchange="saveReview('{{ f.finding_id }}')">
                <option value="pending" {% if f.review.reviewer_1_verdict == 'pending' %}selected{% endif %}>待复核</option>
                <option value="confirmed" {% if f.review.reviewer_1_verdict == 'confirmed' %}selected{% endif %}>确认异常</option>
                <option value="needs_raw_data" {% if f.review.reviewer_1_verdict == 'needs_raw_data' %}selected{% endif %}>待核原数</option>
                <option value="false_positive" {% if f.review.reviewer_1_verdict == 'false_positive' %}selected{% endif %}>误报</option>
              </select>
            </label>
            <label>复核员 B:
              <select class="rev-r2" onchange="saveReview('{{ f.finding_id }}')">
                <option value="pending" {% if f.review.reviewer_2_verdict == 'pending' %}selected{% endif %}>待复核</option>
                <option value="confirmed" {% if f.review.reviewer_2_verdict == 'confirmed' %}selected{% endif %}>确认异常</option>
                <option value="needs_raw_data" {% if f.review.reviewer_2_verdict == 'needs_raw_data' %}selected{% endif %}>待核原数</option>
                <option value="false_positive" {% if f.review.reviewer_2_verdict == 'false_positive' %}selected{% endif %}>误报</option>
              </select>
            </label>
            <input type="text" class="rev-notes" placeholder="复核备注 / 原始数据核验记录..." value="{{ f.review.notes or '' }}" oninput="saveReview('{{ f.finding_id }}')">
          </div>
        </article>
      {% endfor %}
      </div>
    </section>
  {% endfor %}
  </div>

  <div id="emptyState" class="empty-state" style="display:none;">当前筛选条件下无匹配发现项。</div>
  <footer>Paper Data Integrity Audit System · Unified Multi-Modal Dashboard · Local/R1/R2 Collaborative Architecture</footer>
</div>

<script>
const REPORT_KEY = "paper_audit_reviews_{{ report_id }}";
function toggleTheme() {
  const html = document.documentElement;
  const next = html.getAttribute("data-theme") === "dark" ? "light" : "dark";
  html.setAttribute("data-theme", next);
  try { localStorage.setItem("paper_audit_theme", next); } catch(e) {}
}
function copyText(btn, text) {
  if (navigator.clipboard) {
    navigator.clipboard.writeText(text).then(() => {
      const old = btn.textContent; btn.textContent = "已复制";
      setTimeout(() => { btn.textContent = old; }, 1200);
    });
  }
}
function loadAllReviews() {
  try { return JSON.parse(localStorage.getItem(REPORT_KEY) || "{}"); } catch(e) { return {}; }
}
function saveReview(fid) {
  const box = document.querySelector(`[data-review-fid="${fid}"]`);
  if (!box) return;
  const store = loadAllReviews();
  store[fid] = {
    reviewer_1_verdict: box.querySelector(".rev-r1").value,
    reviewer_2_verdict: box.querySelector(".rev-r2").value,
    notes: box.querySelector(".rev-notes").value,
    updated_at: new Date().toISOString()
  };
  try { localStorage.setItem(REPORT_KEY, JSON.stringify(store)); } catch(e) {}
  applyFilters();
}
function restoreReviews() {
  try {
    const savedTheme = localStorage.getItem("paper_audit_theme");
    if (savedTheme) document.documentElement.setAttribute("data-theme", savedTheme);
  } catch(e) {}
  const store = loadAllReviews();
  for (const [fid, val] of Object.entries(store)) {
    const box = document.querySelector(`[data-review-fid="${fid}"]`);
    if (!box) continue;
    if (val.reviewer_1_verdict) box.querySelector(".rev-r1").value = val.reviewer_1_verdict;
    if (val.reviewer_2_verdict) box.querySelector(".rev-r2").value = val.reviewer_2_verdict;
    if (typeof val.notes === "string") box.querySelector(".rev-notes").value = val.notes;
  }
}
function exportReviewDecisions() {
  const payload = {
    report_id: "{{ report_id }}",
    exported_at: new Date().toISOString(),
    decisions: {}
  };
  document.querySelectorAll("[data-review-fid]").forEach(box => {
    const fid = box.getAttribute("data-review-fid");
    payload.decisions[fid] = {
      reviewer_1_verdict: box.querySelector(".rev-r1").value,
      reviewer_2_verdict: box.querySelector(".rev-r2").value,
      notes: box.querySelector(".rev-notes").value
    };
  });
  const blob = new Blob([JSON.stringify(payload, null, 2)], {type: "application/json"});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "review_decisions_{{ report_id }}.json";
  a.click();
}
function applyFilters() {
  const tier = document.getElementById("filterTier").value;
  const mod = document.getElementById("filterModality").value;
  const verdict = document.getElementById("filterVerdict").value;
  const q = document.getElementById("filterQuery").value.trim().toLowerCase();
  let visibleCards = 0;
  document.querySelectorAll(".paper-section").forEach(sec => {
    const cards = sec.querySelectorAll(".finding-card");
    if (cards.length === 0) {
      const showClean = (tier === "ALL" && mod === "ALL" && verdict === "ALL" && !q);
      sec.style.display = showClean ? "" : "none";
      return;
    }
    let anyVisible = false;
    cards.forEach(card => {
      const cTier = card.getAttribute("data-tier");
      const cMod = card.getAttribute("data-modality");
      const cSearch = card.getAttribute("data-search") || "";
      const r1 = card.querySelector(".rev-r1")?.value || "pending";
      const r2 = card.querySelector(".rev-r2")?.value || "pending";
      let ok = true;
      if (tier !== "ALL" && cTier !== tier) ok = false;
      if (mod !== "ALL" && cMod !== mod) ok = false;
      if (verdict !== "ALL" && r1 !== verdict && r2 !== verdict) ok = false;
      if (q && !cSearch.includes(q)) ok = false;
      card.style.display = ok ? "" : "none";
      if (ok) { anyVisible = true; visibleCards++; }
    });
    sec.style.display = anyVisible ? "" : "none";
  });
  document.getElementById("visibleCount").textContent = `当前显示 ${visibleCards} 条异常项`;
  document.getElementById("emptyState").style.display = (visibleCards === 0 && document.querySelectorAll(".finding-card").length > 0) ? "" : "none";
}
restoreReviews();
applyFilters();
</script>
</body>
</html>
"""


def render_html_report(
    findings: List[Dict[str, Any]],
    report_title: str = "多模态学术论文数据完整性审查综合报告",
    papers_meta: Optional[Dict[str, Dict[str, Any]]] = None,
    embed_images: bool = False,
) -> str:
    """Render unified findings to a self-contained interactive Chinese HTML dashboard."""
    summary = summarize_findings(findings, papers_meta=papers_meta)
    now_utc = dt.datetime.now(dt.timezone.utc)
    generated_at = now_utc.strftime("%Y-%m-%d %H:%M:%S UTC")
    report_id = "AUDIT-" + hashlib.sha256(
        f"{report_title}-{len(findings)}-{now_utc.strftime('%Y%m%d')}".encode("utf-8")
    ).hexdigest()[:10].upper()

    embedded_images: Dict[str, List[str]] = defaultdict(list)
    if embed_images:
        for f in findings:
            for ap in f.get("artifact_paths", []):
                uri = _maybe_embed_image(ap)
                if uri:
                    embedded_images[f["finding_id"]].append(uri)

    env = Environment(loader=BaseLoader(), autoescape=select_autoescape(["html", "xml"]))
    tmpl = env.from_string(HTML_TEMPLATE)
    return tmpl.render(
        report_title=report_title,
        generated_at=generated_at,
        report_id=report_id,
        summary=summary,
        modality_labels=VALID_MODALITIES,
        embedded_images=dict(embedded_images),
    )


def render_markdown_report(
    findings: List[Dict[str, Any]],
    report_title: str = "多模态学术论文数据完整性审查综合报告",
    papers_meta: Optional[Dict[str, Dict[str, Any]]] = None,
) -> str:
    """Render unified findings into a clean Markdown audit summary for dual-reviewer sign-off."""
    summary = summarize_findings(findings, papers_meta=papers_meta)
    generated_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    lines: List[str] = [
        f"# {report_title}",
        "",
        f"- **生成时间**：`{generated_at}`",
        f"- **审查论文总数**：`{summary['total_papers']}`（触发告警 `{summary['flagged_papers']}` 篇，无异常 `{summary['clean_papers']}` 篇）",
        f"- **异常发现总计**：`{summary['total_findings']}`（**L1**: `{summary['tier_counts']['L1']}` · **L2**: `{summary['tier_counts']['L2']}` · **L3**: `{summary['tier_counts']['L3']}`）",
        "",
        "> **合规声明**：本报告仅记录多模态自动化检测引擎输出的客观、可复现技术异常/数据不一致，不构成主观意图定性；所有 L1/L2 告警均须经双人独立复核并核对原始数据。",
        "",
        "## 一、分模态统计总览",
        "",
        "| 模态代码 | 中文名称 | 发现数量 |",
        "| :--- | :--- | :---: |",
    ]
    for m_key, m_label in VALID_MODALITIES.items():
        lines.append(f"| `{m_key}` | {m_label} | {summary['modality_counts'][m_key]} |")

    lines.extend(["", "## 二、逐篇论文审查明细", ""])
    for paper in summary["papers"]:
        doi_txt = f"https://doi.org/{paper['doi']}" if paper.get("doi") else "N/A"
        lines.append(f"### {paper['paper_id']} — {paper.get('title') or '(无标题元数据)'}")
        lines.append(
            f"- **DOI**: {doi_txt} | **PMCID**: `{paper.get('pmcid') or 'N/A'}` | "
            f"**期刊/年份**: {paper.get('journal') or 'N/A'} ({paper.get('year') or 'N/A'})"
        )
        if not paper["findings"]:
            lines.append("- **结论**：已运行模块未检出自动化异常。")
            lines.append("")
            continue
        lines.append("")
        lines.append("| 编号 | 等级 | 模态 | 类别 | 置信度 | 客观技术异常摘要 |")
        lines.append("| :--- | :---: | :--- | :--- | :---: | :--- |")
        for f in paper["findings"]:
            summ_clean = str(f["summary_zh"]).replace("\n", " ").replace("|", "\\|")
            lines.append(
                f"| `{f['finding_id']}` | **{f['tier']}** | `{f['modality']}` | `{f['category']}` | "
                f"{f['confidence']*100:.1f}% | {summ_clean} |"
            )
        lines.append("")
        for f in paper["findings"]:
            if f["tier"] in ("L1", "L2"):
                lines.append(f"#### [{f['tier']}] {f['finding_id']} (`{f['category']}` / `{f['engine']}`)")
                lines.append(f"- **技术证据**：`{json.dumps(f['technical_evidence'], ensure_ascii=False)}`")
                if f.get("artifact_paths"):
                    lines.append(f"- **证据文件**：{', '.join(f'`{p}`' for p in f['artifact_paths'])}")
                lines.append(f"- **复现命令**：`{f['repro_command']}`")
                lines.append("- **双人复核签核**：[ ] 复核员 A 确认  [ ] 复核员 B 确认  [ ] 原始数据已核对")
                lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Unified Multi-Modal Paper Audit Report Generator")
    parser.add_argument("--inputs", nargs="+", required=True, help="Input JSON/JSONL finding files or directories")
    parser.add_argument("--papers-meta", type=str, default=None, help="Optional JSON mapping paper_id -> metadata")
    parser.add_argument("--out-html", type=str, required=True, help="Output HTML dashboard path")
    parser.add_argument("--out-md", type=str, default=None, help="Optional output Markdown summary path")
    parser.add_argument("--out-merged-json", type=str, default=None, help="Optional merged validated findings JSON path")
    parser.add_argument("--title", type=str, default="多模态学术论文数据完整性审查综合报告", help="Report title")
    parser.add_argument("--embed-images", action="store_true", help="Embed local artifact PNG/JPG images as data URIs")
    parser.add_argument("--strict", action="store_true", help="Fail immediately on any invalid finding entry")
    args = parser.parse_args()

    resolved_paths: List[Path] = []
    for raw_in in args.inputs:
        p = Path(raw_in)
        if p.is_dir():
            resolved_paths.extend(sorted(p.glob("*.json")))
            resolved_paths.extend(sorted(p.glob("*.jsonl")))
        else:
            resolved_paths.append(p)

    findings, warnings = load_findings_from_paths(resolved_paths, strict=args.strict)
    for w in warnings:
        print(f"[WARN] {w}")

    papers_meta: Dict[str, Dict[str, Any]] = {}
    if args.papers_meta and Path(args.papers_meta).exists():
        papers_meta = json.loads(Path(args.papers_meta).read_text(encoding="utf-8"))

    html_str = render_html_report(
        findings,
        report_title=args.title,
        papers_meta=papers_meta,
        embed_images=args.embed_images,
    )
    out_html = Path(args.out_html)
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(html_str, encoding="utf-8")
    print(f"[OK] Wrote HTML dashboard ({len(html_str)} bytes, {len(findings)} findings) -> {out_html}")

    if args.out_md:
        md_str = render_markdown_report(findings, report_title=args.title, papers_meta=papers_meta)
        out_md = Path(args.out_md)
        out_md.parent.mkdir(parents=True, exist_ok=True)
        out_md.write_text(md_str, encoding="utf-8")
        print(f"[OK] Wrote Markdown summary ({len(md_str)} bytes) -> {out_md}")

    if args.out_merged_json:
        out_json = Path(args.out_merged_json)
        out_json.parent.mkdir(parents=True, exist_ok=True)
        out_json.write_text(json.dumps(findings, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] Wrote merged validated JSON -> {out_json}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
