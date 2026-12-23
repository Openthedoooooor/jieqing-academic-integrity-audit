#!/usr/bin/env python3
"""Unified CLI for Phase 2 Primer, Nucleotide Sequence & Cell Line Forensic Audit.

Orchestrates:
  1. Multi-format extraction (PDF / DOCX / XLSX / CSV / TXT) -> extract_sequences.py
  2. Local R1 Seek & Blastn + HGNC/MGI alias resolution + In-Silico PCR +
     Cross-paper SQLite sequence fingerprint tracking -> verify_primers_blast.py
  3. Local ICLAC Register misidentified cell line scanning -> cell_line_scanner.py
  4. Standardized JSON output (conforming to finding_schema.json) + Chinese HTML report.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import shlex
import sys
from dataclasses import asdict
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from cell_line_scanner import CellLineHit, ICLACScanner
from extract_sequences import ExtractedSequence, extract_from_inputs
from gene_alias_db import GeneAliasDB
from verify_primers_blast import (
    DEFAULT_BLASTN,
    DEFAULT_DB_DIR,
    PrimerPairVerification,
    SequenceVerification,
    verify_sequences,
)


def _make_finding_id(paper_id: str, category: str, unique_key: str) -> str:
    raw = f"{paper_id}|{category}|{unique_key}".encode("utf-8")
    return "SEQ-" + hashlib.sha256(raw).hexdigest()[:12].upper()


def _build_findings(
    paper_meta: Dict[str, Any],
    verifications: Sequence[SequenceVerification],
    pairs: Sequence[PrimerPairVerification],
    cell_hits: Sequence[CellLineHit],
    artifact_paths: List[str],
    repro_command: str,
) -> List[Dict[str, Any]]:
    """Convert raw audit results into finding_schema.json-compliant Finding objects."""
    now = datetime.now(timezone.utc).isoformat()
    paper_id = paper_meta["paper_id"]
    findings: List[Dict[str, Any]] = []

    def base_finding(
        engine: str,
        tier: str,
        category: str,
        confidence: float,
        summary_zh: str,
        location: Dict[str, Any],
        technical_evidence: Dict[str, Any],
        unique_key: str,
    ) -> Dict[str, Any]:
        return {
            "finding_id": _make_finding_id(paper_id, category, unique_key),
            "paper_id": paper_id,
            "doi": paper_meta.get("doi"),
            "pmcid": paper_meta.get("pmcid"),
            "pmid": paper_meta.get("pmid"),
            "paper_title": paper_meta.get("paper_title", ""),
            "journal": paper_meta.get("journal", ""),
            "year": paper_meta.get("year"),
            "corresponding_author": paper_meta.get("corresponding_author"),
            "modality": "seq_reagent",
            "engine": engine,
            "tier": tier,
            "category": category,
            "confidence": round(float(confidence), 4),
            "summary_zh": summary_zh,
            "location": location,
            "technical_evidence": technical_evidence,
            "artifact_paths": artifact_paths,
            "repro_command": repro_command,
            "created_at": now,
            "review": {
                "reviewer_1": None,
                "reviewer_1_verdict": "pending",
                "reviewer_2": None,
                "reviewer_2_verdict": "pending",
                "notes": "",
            },
        }

    # 1. Sequence-level L1 anomalies
    for v in verifications:
        if v.tier in ("L1", "L2") and v.category:
            findings.append(
                base_finding(
                    engine="seq_reagent.seek_blastn:v1.0",
                    tier=v.tier,
                    category=v.category,
                    confidence=v.confidence,
                    summary_zh=v.summary_zh,
                    location=v.location or {"file": os.path.basename(v.source_file)},
                    technical_evidence={
                        "seq_id": v.seq_id,
                        "sequence_dna": v.sequence_dna,
                        "length": v.length,
                        "role": v.role,
                        "is_negative_control": v.is_negative_control,
                        "claimed_gene": v.claimed_gene,
                        "claimed_gene_raw": v.claimed_gene_raw,
                        "claimed_species": v.claimed_species,
                        "verdict": v.verdict,
                        "match_reason": v.match_reason,
                        "top_human_genes": v.top_human_genes,
                        "top_mouse_genes": v.top_mouse_genes,
                        "best_human_hit": v.best_human_hit,
                        "best_mouse_hit": v.best_mouse_hit,
                        "context_snippet": v.context_snippet,
                    },
                    unique_key=f"{v.seq_id}|{v.sequence_dna}|{v.verdict}",
                )
            )

        # 2. Cross-paper identical sequence fingerprint tracking (L2)
        if v.cross_paper_matches:
            # Emit L2 if erroneous/anomalous OR conflicting gene name OR non-housekeeping identical reuse
            significant = [
                cm for cm in v.cross_paper_matches
                if cm.get("either_anomalous") or cm.get("gene_conflict") or not cm.get("is_housekeeping")
            ]
            if significant:
                other_papers = sorted({cm["paper_id"] for cm in significant})
                any_anom = any(cm.get("either_anomalous") for cm in significant)
                any_conflict = any(cm.get("gene_conflict") for cm in significant)
                reason_bits = []
                if any_anom:
                    reason_bits.append("含异常/错误序列跨论文重复使用")
                if any_conflict:
                    reason_bits.append("不同论文声明为不同目标基因")
                if not reason_bits:
                    reason_bits.append("非内参基因序列跨论文完全一致")
                conf = 0.94 if (any_anom or any_conflict) else 0.78
                summary_zh = (
                    f"跨论文序列指纹命中（{'；'.join(reason_bits)}）：序列 `{v.sequence_dna}`"
                    f"（本文声明 `{v.claimed_gene or '未标注'}`，判定 `{v.verdict}`）与指纹库中 "
                    f"{len(other_papers)} 篇其他文献（{', '.join(other_papers[:5])}）的已扫描序列完全一致。"
                )
                findings.append(
                    base_finding(
                        engine="seq_reagent.fingerprint_tracker:v1.0",
                        tier="L2",
                        category="primer_cross_paper_reuse",
                        confidence=conf,
                        summary_zh=summary_zh,
                        location={
                            **(v.location or {"file": os.path.basename(v.source_file)}),
                            "paired_paper_id": other_papers[0],
                        },
                        technical_evidence={
                            "seq_id": v.seq_id,
                            "sequence_dna": v.sequence_dna,
                            "claimed_gene": v.claimed_gene,
                            "current_verdict": v.verdict,
                            "any_anomalous": any_anom,
                            "any_gene_conflict": any_conflict,
                            "matched_papers": significant[:10],
                        },
                        unique_key=f"cross|{v.sequence_dna}|{','.join(other_papers[:3])}",
                    )
                )

    # 3. Primer-pair in-silico PCR anomalies
    for p in pairs:
        if p.tier in ("L1", "L2") and p.category:
            findings.append(
                base_finding(
                    engine="seq_reagent.insilico_pcr:v1.0",
                    tier=p.tier,
                    category=p.category,
                    confidence=p.confidence,
                    summary_zh=p.summary_zh,
                    location={"file": p.pair_group.split("::")[0], "figure_or_table": p.pair_group},
                    technical_evidence={
                        "pair_group": p.pair_group,
                        "claimed_gene": p.claimed_gene,
                        "claimed_species": p.claimed_species,
                        "forward_seq_id": p.forward_seq_id,
                        "reverse_seq_id": p.reverse_seq_id,
                        "forward_seq": p.forward_seq,
                        "reverse_seq": p.reverse_seq,
                        "verdict": p.verdict,
                        "species_checked": p.species_checked,
                        "amplicon_lengths": p.amplicon_lengths,
                        "matched_transcripts": p.matched_transcripts,
                    },
                    unique_key=f"pair|{p.forward_seq}|{p.reverse_seq}|{p.verdict}",
                )
            )

    # 4. ICLAC misidentified cell lines
    for ch in cell_hits:
        findings.append(
            base_finding(
                engine="seq_reagent.iclac_cell_line:v1.0",
                tier=ch.tier,
                category="iclac_misidentified_cell_line",
                confidence=ch.confidence,
                summary_zh=ch.summary_zh,
                location={"file": os.path.basename(ch.source_file)},
                technical_evidence={
                    "canonical_name": ch.canonical_name,
                    "matched_text": ch.matched_text,
                    "registration_id": ch.registration_id,
                    "iclac_table": ch.iclac_table,
                    "cellosaurus_ac": ch.cellosaurus_ac,
                    "claimed_species": ch.claimed_species,
                    "claimed_cell_type": ch.claimed_cell_type,
                    "contaminating_cell_line": ch.contaminating_cell_line,
                    "actual_species": ch.actual_species,
                    "actual_cell_type": ch.actual_cell_type,
                    "contaminant_cellosaurus_ac": ch.contaminant_cellosaurus_ac,
                    "pubmed_id": ch.pubmed_id,
                    "occurrence_count": ch.occurrence_count,
                    "has_cell_context": ch.has_cell_context,
                    "disclosed_by_author": ch.disclosed_by_author,
                    "context_snippets": ch.context_snippets,
                },
                unique_key=f"iclac|{ch.registration_id}|{os.path.basename(ch.source_file)}",
            )
        )

    tier_order = {"L1": 0, "L2": 1, "L3": 2}
    findings.sort(key=lambda x: (tier_order.get(x["tier"], 9), -x["confidence"], x["category"]))
    return findings


def render_html_report(report: Dict[str, Any]) -> str:
    """Render a clean, self-contained Chinese HTML forensic audit report."""
    esc = html.escape
    meta = report["paper_meta"]
    summary = report["summary"]
    timing = report["timing"]
    findings = report["findings"]
    vers = report["sequence_verifications"]
    pairs = report["primer_pair_checks"]
    cell_hits = report["cell_line_hits"]

    def tier_badge(t: Optional[str]) -> str:
        if t == "L1":
            return '<span class="badge badge-l1">L1 高确定性异常</span>'
        if t == "L2":
            return '<span class="badge badge-l2">L2 中高度警示</span>'
        if t == "L3":
            return '<span class="badge badge-l3">L3 风险提示</span>'
        return '<span class="badge badge-ok">通过 / 正常</span>'

    def verdict_badge(verdict: str) -> str:
        if verdict in ("VALID", "VALID_NC", "VALID_AMPLICON"):
            return f'<span class="badge badge-ok">{esc(verdict)}</span>'
        if verdict in ("WRONG_GENE", "SPECIES_MISMATCH", "NC_TARGETS_REAL_GENE", "NO_MATCH_NONSENSE", "SAME_STRAND_PAIR", "INVALID_AMPLICON", "NON_AMPLIFYING_PAIR", "WRONG_GENE_AMPLICON", "SPECIES_MISMATCH_AMPLICON"):
            return f'<span class="badge badge-l1">{esc(verdict)}</span>'
        if verdict in ("SWAPPED_FR_LABELS",):
            return f'<span class="badge badge-l2">{esc(verdict)}</span>'
        return f'<span class="badge badge-neutral">{esc(verdict)}</span>'

    # Findings HTML rows
    finding_cards = []
    for f in findings:
        ev = f.get("technical_evidence", {})
        ev_preview = json.dumps(ev, ensure_ascii=False, indent=2)
        finding_cards.append(
            f"""
            <div class="finding-card finding-{esc(f['tier'].lower())}">
              <div class="finding-header">
                <div>{tier_badge(f['tier'])} <strong>{esc(f['category'])}</strong>
                <span class="mono muted">[{esc(f['finding_id'])}]</span></div>
                <div class="muted">引擎：{esc(f['engine'])} · 置信度：{f['confidence']:.2f}</div>
              </div>
              <p class="finding-summary">{esc(f['summary_zh'])}</p>
              <details>
                <summary>查看机器可验证技术证据（JSON）</summary>
                <pre class="code-box">{esc(ev_preview)}</pre>
              </details>
            </div>
            """
        )
    findings_html = "\n".join(finding_cards) if finding_cards else '<div class="empty-ok">未检出 L1/L2/L3 异常，所有可核验核酸序列与细胞系均未发现明显技术矛盾。</div>'

    # Sequence table rows
    seq_rows = []
    for v in vers:
        bh = v.get("best_human_hit")
        bm = v.get("best_mouse_hit")
        hit_h_str = f"{bh['gene_symbol']} ({bh['pident']:.0f}%, {bh['align_len']}/{bh['qlen']}, mm={bh['effective_mismatches']})" if bh else "—"
        hit_m_str = f"{bm['gene_symbol']} ({bm['pident']:.0f}%, {bm['align_len']}/{bm['qlen']}, mm={bm['effective_mismatches']})" if bm else "—"
        seq_rows.append(
            f"""
            <tr>
              <td class="mono">{esc(v['seq_id'])}</td>
              <td><strong>{esc(v.get('claimed_gene') or '—')}</strong><br><span class="muted small">{esc(v.get('claimed_species') or '未注明')} · {esc(v.get('role') or '')}</span></td>
              <td class="mono seq-cell">{esc(v['sequence_dna'])}<br><span class="muted small">{v['length']} nt</span></td>
              <td>{verdict_badge(v['verdict'])}</td>
              <td class="small">{esc(hit_h_str)}</td>
              <td class="small">{esc(hit_m_str)}</td>
              <td class="small">{esc(v.get('summary_zh') or '')}</td>
            </tr>
            """
        )
    seq_table_html = "\n".join(seq_rows) if seq_rows else '<tr><td colspan="7" class="muted center">未在输入文件中提取到 15–70 nt 核酸序列。</td></tr>'

    # Primer pair rows
    pair_rows = []
    for p in pairs:
        amp_str = f"{p['min_amplicon_bp']}–{p['max_amplicon_bp']} bp" if p.get("min_amplicon_bp") is not None else "—"
        tx_str = p["matched_transcripts"][0]["transcript_id"] if p.get("matched_transcripts") else "—"
        pair_rows.append(
            f"""
            <tr>
              <td><strong>{esc(p.get('claimed_gene') or '—')}</strong><br><span class="muted small">{esc(p.get('species_checked') or '—')}</span></td>
              <td class="mono small">F: {esc(p['forward_seq'])}<br>R: {esc(p['reverse_seq'])}</td>
              <td>{verdict_badge(p['verdict'])}</td>
              <td class="mono">{esc(amp_str)}</td>
              <td class="mono small">{esc(tx_str)}</td>
              <td class="small">{esc(p.get('summary_zh') or '')}</td>
            </tr>
            """
        )
    pair_table_html = "\n".join(pair_rows) if pair_rows else '<tr><td colspan="6" class="muted center">未识别到成对的正/反向引物。</td></tr>'

    # ICLAC cell line rows
    cell_rows = []
    for c in cell_hits:
        snip = c["context_snippets"][0] if c.get("context_snippets") else ""
        cell_rows.append(
            f"""
            <tr>
              <td>{tier_badge(c['tier'])}</td>
              <td><strong>{esc(c['canonical_name'])}</strong><br><span class="muted small">文中：{esc(c['matched_text'])} ({c['occurrence_count']}次)<br>{esc(c['registration_id'])} · {esc(c['cellosaurus_ac'])}</span></td>
              <td class="small">{esc(c['claimed_species'])}<br>{esc(c['claimed_cell_type'])}</td>
              <td class="small"><strong>{esc(c['contaminating_cell_line'])}</strong><br>{esc(c['actual_cell_type'])}</td>
              <td class="small">{'是（已披露）' if c['disclosed_by_author'] else '否（未见说明）'}</td>
              <td class="small">{esc(snip)}</td>
            </tr>
            """
        )
    cell_table_html = "\n".join(cell_rows) if cell_rows else '<tr><td colspan="6" class="muted center">未检出 ICLAC 登记的误认或交叉污染细胞系。</td></tr>'

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>核酸序列与细胞系法医核验报告 - {esc(meta['paper_id'])}</title>
<style>
  :root {{
    --bg: #f8fafc; --card: #ffffff; --border: #e2e8f0; --text: #0f172a; --muted: #64748b;
    --l1: #dc2626; --l1-bg: #fef2f2; --l2: #d97706; --l2-bg: #fffbeb;
    --l3: #475569; --l3-bg: #f1f5f9; --ok: #059669; --ok-bg: #ecfdf5;
    --accent: #2563eb;
  }}
  * {{ box-sizing: border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif; background: var(--bg); color: var(--text); margin: 0; padding: 24px; line-height: 1.6; }}
  .container {{ max-width: 1280px; margin: 0 auto; }}
  header {{ background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 100%); color: #fff; padding: 26px 32px; border-radius: 12px; margin-bottom: 20px; }}
  header h1 {{ margin: 0 0 6px 0; font-size: 22px; font-weight: 700; }}
  header .meta {{ font-size: 13px; color: #cbd5e1; }}
  .notice {{ background: #eff6ff; border-left: 4px solid var(--accent); padding: 12px 16px; border-radius: 6px; font-size: 13px; color: #1e3a8a; margin-bottom: 20px; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 14px; margin-bottom: 22px; }}
  .kpi {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 16px; text-align: center; }}
  .kpi .num {{ font-size: 28px; font-weight: 800; line-height: 1.2; }}
  .kpi .label {{ font-size: 12px; color: var(--muted); margin-top: 4px; }}
  .kpi-l1 .num {{ color: var(--l1); }}
  .kpi-l2 .num {{ color: var(--l2); }}
  .kpi-ok .num {{ color: var(--ok); }}
  section {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 20px 24px; margin-bottom: 20px; }}
  section h2 {{ margin: 0 0 14px 0; font-size: 17px; border-bottom: 1px solid var(--border); padding-bottom: 8px; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 11px; font-weight: 700; white-space: nowrap; }}
  .badge-l1 {{ background: var(--l1-bg); color: var(--l1); border: 1px solid #fecaca; }}
  .badge-l2 {{ background: var(--l2-bg); color: var(--l2); border: 1px solid #fde68a; }}
  .badge-l3 {{ background: var(--l3-bg); color: var(--l3); border: 1px solid #cbd5e1; }}
  .badge-ok {{ background: var(--ok-bg); color: var(--ok); border: 1px solid #a7f3d0; }}
  .badge-neutral {{ background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }}
  .finding-card {{ border: 1px solid var(--border); border-left-width: 5px; border-radius: 8px; padding: 14px 16px; margin-bottom: 12px; }}
  .finding-l1 {{ border-left-color: var(--l1); background: #fffafa; }}
  .finding-l2 {{ border-left-color: var(--l2); background: #fffdf7; }}
  .finding-l3 {{ border-left-color: var(--l3); background: #f8fafc; }}
  .finding-header {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 6px; }}
  .finding-summary {{ margin: 6px 0 8px 0; font-size: 14px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
  th, td {{ border-bottom: 1px solid var(--border); padding: 9px 10px; text-align: left; vertical-align: top; }}
  th {{ background: #f8fafc; font-weight: 700; color: #334155; }}
  tr:hover td {{ background: #f8fafc; }}
  .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
  .seq-cell {{ word-break: break-all; max-width: 240px; font-size: 12px; }}
  .small {{ font-size: 12px; }}
  .muted {{ color: var(--muted); }}
  .center {{ text-align: center; }}
  .code-box {{ background: #0f172a; color: #e2e8f0; padding: 12px; border-radius: 6px; overflow-x: auto; font-size: 12px; margin-top: 8px; }}
  .empty-ok {{ background: var(--ok-bg); color: var(--ok); padding: 14px 16px; border-radius: 8px; font-weight: 600; }}
  details summary {{ cursor: pointer; font-size: 12px; color: var(--accent); }}
</style>
</head>
<body>
<div class="container">
  <header>
    <h1>核酸序列（Seek &amp; Blastn）与细胞系（ICLAC）自动化法医核验报告</h1>
    <div class="meta">
      文献标识：<strong>{esc(meta['paper_id'])}</strong>
      {(' · DOI: ' + esc(meta['doi'])) if meta.get('doi') else ''}
      · 推断主物种：{esc(summary.get('corpus_species') or '自动检测')}
      · 生成时间（UTC）：{esc(report['generated_at'])}
    </div>
  </header>

  <div class="notice">
    <strong>客观合规声明：</strong>本报告由本地 Seek &amp; Blastn（R1 GRCh38 + GRCm39 全转录组 BLAST 库、HGNC/MGI 官方别名表）及 ICLAC v14 登记库自动生成，仅陈述<strong>可复现的客观分子序列比对事实与细胞系登记信息</strong>，不对作者主观意图做任何定性。所有 L1/L2 告警均须经独立人工复核确认。
  </div>

  <div class="kpi-grid">
    <div class="kpi"><div class="num">{summary['total_sequences']}</div><div class="label">提取核酸序列数</div></div>
    <div class="kpi kpi-ok"><div class="num">{summary['valid_sequences']}</div><div class="label">验证通过序列</div></div>
    <div class="kpi kpi-l1"><div class="num">{summary['l1_findings']}</div><div class="label">L1 高确定性异常</div></div>
    <div class="kpi kpi-l2"><div class="num">{summary['l2_findings']}</div><div class="label">L2 中高度警示</div></div>
    <div class="kpi"><div class="num">{summary['iclac_cell_line_hits']}</div><div class="label">ICLAC 误认细胞系</div></div>
    <div class="kpi"><div class="num">{timing['total_blast_sec']:.2f}s</div><div class="label">R1 本地 BLAST 总耗时</div></div>
  </div>

  <section>
    <h2>一、分级异常发现清单（L1 / L2 / L3）</h2>
    {findings_html}
  </section>

  <section>
    <h2>二、单条引物 / siRNA / shRNA / sgRNA 本地 BLAST 核验明细</h2>
    <div style="overflow-x:auto;">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>声明靶标 / 物种 / 类型</th>
            <th>5'→3' 序列 (DNA)</th>
            <th>核验判定</th>
            <th>人源 GRCh38 最佳命中</th>
            <th>鼠源 GRCm39 最佳命中</th>
            <th>核验说明</th>
          </tr>
        </thead>
        <tbody>{seq_table_html}</tbody>
      </table>
    </div>
  </section>

  <section>
    <h2>三、电子 PCR（In-Silico PCR）正反向引物配对核验</h2>
    <div style="overflow-x:auto;">
      <table>
        <thead>
          <tr>
            <th>声明基因 / 物种</th>
            <th>正 / 反向引物序列</th>
            <th>配对判定</th>
            <th>预期扩增子长度</th>
            <th>代表转录本</th>
            <th>核验说明</th>
          </tr>
        </thead>
        <tbody>{pair_table_html}</tbody>
      </table>
    </div>
  </section>

  <section>
    <h2>四、ICLAC 误认与交叉污染细胞系核查</h2>
    <div style="overflow-x:auto;">
      <table>
        <thead>
          <tr>
            <th>级别</th>
            <th>细胞系名称 / 登记号</th>
            <th>常被宣称来源</th>
            <th>实际污染来源</th>
            <th>作者披露</th>
            <th>原文语境摘录</th>
          </tr>
        </thead>
        <tbody>{cell_table_html}</tbody>
      </table>
    </div>
  </section>

  <section>
    <h2>五、数据库与独立复现命令</h2>
    <div class="small muted">
      BLAST 数据库目录：<span class="mono">{esc(report['db_info']['db_dir'])}</span> ·
      ICLAC 来源：<span class="mono">{esc(report['db_info']['iclac_source'])}</span> ·
      线程数：{timing['threads']}（Human BLAST {timing['human_blast_sec']:.3f}s + Mouse BLAST {timing['mouse_blast_sec']:.3f}s）
    </div>
    <pre class="code-box">{esc(report['repro_command'])}</pre>
  </section>
</div>
</body>
</html>
"""


def run_audit(
    inputs: Sequence[str],
    paper_id: str,
    doi: Optional[str] = None,
    pmcid: Optional[str] = None,
    pmid: Optional[str] = None,
    paper_title: str = "",
    journal: str = "",
    year: Optional[int] = None,
    corresponding_author: Optional[str] = None,
    forced_species: str = "auto",
    db_dir: str = DEFAULT_DB_DIR,
    blastn_bin: str = DEFAULT_BLASTN,
    threads: int = 16,
    fingerprint_db: Optional[str] = None,
    register_fingerprints: bool = True,
    out_json: Optional[str] = None,
    out_html: Optional[str] = None,
) -> Dict[str, Any]:
    """Execute end-to-end Sequence, Primer BLAST & ICLAC Cell Line Audit."""
    gene_db_path = os.path.join(db_dir, "gene_aliases.sqlite")
    iclac_json_path = os.path.join(db_dir, "iclac_register.json")
    if fingerprint_db is None:
        fingerprint_db = os.path.join(db_dir, "primer_fingerprints.sqlite")

    gene_db = GeneAliasDB(gene_db_path)
    scanner = ICLACScanner(iclac_json_path)

    try:
        sequences, file_texts, corpus_species = extract_from_inputs(inputs, gene_db=gene_db)

        if forced_species in ("human", "mouse"):
            corpus_species = forced_species
            for s in sequences:
                if s.species_source != "label":
                    s.claimed_species = forced_species
                    s.species_source = "forced_cli"

        verifications, pair_checks, timing = verify_sequences(
            sequences=sequences,
            gene_db=gene_db,
            db_dir=db_dir,
            blastn_bin=blastn_bin,
            threads=threads,
            paper_id=paper_id,
            doi=doi,
            fingerprint_db_path=fingerprint_db,
            register_fingerprints=register_fingerprints,
        )

        cell_hits = scanner.scan_file_texts(file_texts)
    finally:
        gene_db.close()

    artifact_paths = [p for p in [out_json, out_html] if p]
    repro_cmd = (
        f"/home/auditor/data4/paper_audit/seq_reagent/venv/bin/python3 "
        f"/home/auditor/data4/paper_audit/seq_reagent/audit_seq_reagent.py "
        f"--paper-id {shlex.quote(paper_id)} "
        f"--db-dir {shlex.quote(db_dir)} "
        f"--threads {threads} "
        + " ".join(f"--input {shlex.quote(os.path.abspath(p))}" for p in inputs)
    )

    paper_meta = {
        "paper_id": paper_id,
        "doi": doi,
        "pmcid": pmcid,
        "pmid": pmid,
        "paper_title": paper_title,
        "journal": journal,
        "year": year,
        "corresponding_author": corresponding_author,
        "files_scanned": [os.path.abspath(p) for p in file_texts.keys()],
    }

    findings = _build_findings(
        paper_meta=paper_meta,
        verifications=verifications,
        pairs=pair_checks,
        cell_hits=cell_hits,
        artifact_paths=artifact_paths,
        repro_command=repro_cmd,
    )

    l1_cnt = sum(1 for f in findings if f["tier"] == "L1")
    l2_cnt = sum(1 for f in findings if f["tier"] == "L2")
    l3_cnt = sum(1 for f in findings if f["tier"] == "L3")
    valid_cnt = sum(1 for v in verifications if v.verdict in ("VALID", "VALID_NC"))

    report: Dict[str, Any] = {
        "schema_version": "finding_schema.v1",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "paper_meta": paper_meta,
        "summary": {
            "corpus_species": corpus_species,
            "total_sequences": len(verifications),
            "valid_sequences": valid_cnt,
            "total_primer_pairs": len(pair_checks),
            "valid_primer_pairs": sum(1 for p in pair_checks if p.verdict == "VALID_AMPLICON"),
            "iclac_cell_line_hits": len(cell_hits),
            "total_findings": len(findings),
            "l1_findings": l1_cnt,
            "l2_findings": l2_cnt,
            "l3_findings": l3_cnt,
        },
        "timing": timing,
        "db_info": {
            "db_dir": db_dir,
            "human_db": os.path.join(db_dir, "human_transcripts"),
            "mouse_db": os.path.join(db_dir, "mouse_transcripts"),
            "gene_alias_db": gene_db_path,
            "iclac_source": scanner.source_file,
            "fingerprint_db": fingerprint_db,
        },
        "repro_command": repro_cmd,
        "findings": findings,
        "sequence_verifications": [asdict(v) for v in verifications],
        "primer_pair_checks": [asdict(p) for p in pair_checks],
        "cell_line_hits": [asdict(c) for c in cell_hits],
    }

    if out_json:
        os.makedirs(os.path.dirname(os.path.abspath(out_json)), exist_ok=True)
        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

    if out_html:
        os.makedirs(os.path.dirname(os.path.abspath(out_html)), exist_ok=True)
        html_str = render_html_report(report)
        with open(out_html, "w", encoding="utf-8") as f:
            f.write(html_str)

    return report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Unified Seek & Blastn + In-Silico PCR + ICLAC Cell Line Forensic Audit CLI."
    )
    parser.add_argument(
        "--input", "-i",
        action="append",
        required=True,
        help="Input file (PDF/DOCX/XLSX/CSV/TXT) or directory. May be passed multiple times.",
    )
    parser.add_argument("--paper-id", required=True, help="Canonical paper identifier.")
    parser.add_argument("--doi", default=None)
    parser.add_argument("--pmcid", default=None)
    parser.add_argument("--pmid", default=None)
    parser.add_argument("--title", default="")
    parser.add_argument("--journal", default="")
    parser.add_argument("--year", type=int, default=None)
    parser.add_argument("--author", default=None)
    parser.add_argument("--species", choices=["auto", "human", "mouse"], default="auto")
    parser.add_argument("--db-dir", default=DEFAULT_DB_DIR)
    parser.add_argument("--blastn", default=DEFAULT_BLASTN)
    parser.add_argument("--threads", type=int, default=16)
    parser.add_argument("--fingerprint-db", default=None)
    parser.add_argument("--no-register", action="store_true", help="Do not write to cross-paper fingerprint DB.")
    parser.add_argument("--out-json", default=None, help="Output path for structured JSON report.")
    parser.add_argument("--out-html", default=None, help="Output path for Chinese HTML report.")
    args = parser.parse_args()

    report = run_audit(
        inputs=args.input,
        paper_id=args.paper_id,
        doi=args.doi,
        pmcid=args.pmcid,
        pmid=args.pmid,
        paper_title=args.title,
        journal=args.journal,
        year=args.year,
        corresponding_author=args.author,
        forced_species=args.species,
        db_dir=args.db_dir,
        blastn_bin=args.blastn,
        threads=args.threads,
        fingerprint_db=args.fingerprint_db,
        register_fingerprints=not args.no_register,
        out_json=args.out_json,
        out_html=args.out_html,
    )

    s = report["summary"]
    t = report["timing"]
    print(
        f"[audit_seq_reagent] paper={args.paper_id} | seqs={s['total_sequences']} "
        f"(valid={s['valid_sequences']}) | pairs={s['total_primer_pairs']} "
        f"(valid={s['valid_primer_pairs']}) | L1={s['l1_findings']} L2={s['l2_findings']} "
        f"L3={s['l3_findings']} | ICLAC={s['iclac_cell_line_hits']} | "
        f"BLAST={t['total_blast_sec']:.2f}s"
    )
    if args.out_json:
        print(f"  JSON report -> {args.out_json}")
    if args.out_html:
        print(f"  HTML report -> {args.out_html}")
    if not args.out_json and not args.out_html:
        print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
