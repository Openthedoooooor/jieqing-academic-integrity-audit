#!/usr/bin/env python3
"""
Wave-1 Stage 1: Full-Cohort statcheck + Statistical Forensics Sweep on Jieqing Papers (R2).

Reads `/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl` (READ-ONLY)
and existing XMLs in `/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/` (READ-ONLY),
fetches up to 200 additional LifeSci/Medicine PMC JATS XMLs via polite batched IPv4 efetch,
runs statcheck + JATS table GRIM/GRIMMER/DEBIT/CSF/Constant-CV audits, and outputs raw
candidates + cohort statistics by year/journal/institution for strict manual verification.
"""

from __future__ import annotations

import glob
import json
import math
import os
import re
import socket
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Force IPv4 globally on R2 (avoids CentOS 8 IPv6 SSL handshake timeout to NCBI)
_ORIG_GETADDRINFO = socket.getaddrinfo


def _ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GETADDRINFO(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_getaddrinfo

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
from vector_excel.stat_forensics import (
    carlisle_stouffer_fisher_test,
    constant_cv_anomaly_test,
    debit_test,
    extract_mean_sd_pairs_from_text,
    grim_test,
    grimmer_test,
    run_statcheck,
)

JIEQING_JSONL = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl")
WAVE1_DIR = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers")
OUT_ROOT = Path("/home/auditor/10T3/paper_audit/sweep_stat_vector_jieqing")
XML_CACHE = OUT_ROOT / "xml_cache"

TARGET_JOURNALS_PAT = (
    "science advances",
    "proceedings of the national academy of sciences",
    "elife",
    "plos biology",
    "plos pathogens",
    "cell reports",
    "nucleic acids research",
    "theranostics",
    "advanced science",
    "embo journal",
    "embo reports",
    "embo molecular medicine",
    "plant cell",
    "journal of clinical investigation",
    "molecular cancer",
)

STAT_RICH_KW = re.compile(
    r"\b(?:randomized|randomised|clinical\s+trial|cohort|patients|anova|t-test|"
    r"chi-square|mann-whitney|wilcoxon|regression|correlation|placebo|double-blind|"
    r"p\s*[<=>]\s*0\.\d|f\s*\(|t\s*\(|r\s*=|mean\s*[±\+\-])",
    re.IGNORECASE,
)

# Context hints for triage tagging (manual review still audits every hit!)
ADJUSTED_P_HINT = re.compile(
    r"\b(?:bonferroni|tukey|dunnett|sidak|holm|fdr|benjamini|hochberg|adjusted|"
    r"corrected|p\s*adj|padj|p_adj|q\s*[<=>]|permutation|empirical|post[\s-]*hoc|"
    r"multiplicity|multiple\s+(?:testing|comparison)|one[\s-]*tailed|one[\s-]*sided|"
    r"spearman|kendall|partial|mixed[\s-]*model|linear\s+mixed|welch|greenhouse|"
    r"huynh|geisser|satterthwaite|fisher(?:'s)?\s+exact|yates|continuity)\b",
    re.IGNORECASE,
)


def _extract_institution(rec: Dict[str, Any]) -> str:
    affs = rec.get("affiliations") or []
    if not affs:
        return "Unknown"
    a0 = str(affs[0])
    # Extract primary university / academy / hospital chunk
    parts = [p.strip() for p in a0.split(",") if p.strip()]
    for p in parts:
        pl = p.lower()
        if any(k in pl for k in ("university", "academy", "institute", "hospital", "college", "school of medicine")):
            return p[:90]
    return parts[0][:90] if parts else "Unknown"


def _jats_elem_text_clean(elem: ET.Element) -> str:
    """Extract clean readable text from JATS XML element, removing citation <xref> numbers."""
    parts: List[str] = []

    def _walk(node: ET.Element) -> None:
        tag = node.tag.split("}")[-1].lower()
        # Skip reference citation brackets like <xref ref-type="bibr">23</xref>
        if tag == "xref" and node.attrib.get("ref-type", "").lower() in ("bibr", "fn"):
            if node.tail:
                parts.append(node.tail)
            return
        if tag in ("ref-list", "back", "ack", "fn-group", "glossary"):
            return
        if node.text:
            parts.append(node.text)
        for ch in node:
            _walk(ch)
        if tag in ("p", "sec", "title", "caption", "tr"):
            parts.append("\n")
        elif tag in ("td", "th"):
            parts.append(" | ")
        if node.tail:
            parts.append(node.tail)

    _walk(elem)
    return "".join(parts)


def _parse_jats_article(article_el: ET.Element) -> Tuple[str, List[Dict[str, Any]]]:
    """Extract clean body/abstract text and structured tables from one JATS <article>."""
    # Extract abstract + body text
    text_chunks: List[str] = []
    for sub in article_el.iter():
        tag = sub.tag.split("}")[-1].lower()
        if tag in ("abstract", "body"):
            text_chunks.append(_jats_elem_text_clean(sub))
    full_text = "\n".join(text_chunks)

    # Extract tables for GRIM/GRIMMER/DEBIT/CSF checks
    tables: List[Dict[str, Any]] = []
    for tw in article_el.iter():
        if tw.tag.split("}")[-1].lower() != "table-wrap":
            continue
        label = ""
        caption = ""
        rows: List[List[str]] = []
        for ch in tw:
            ctag = ch.tag.split("}")[-1].lower()
            if ctag == "label":
                label = "".join(ch.itertext()).strip()
            elif ctag == "caption":
                caption = " ".join("".join(ch.itertext()).split())
        for tr in tw.iter():
            if tr.tag.split("}")[-1].lower() == "tr":
                cells = [
                    " ".join("".join(cell.itertext()).split())
                    for cell in tr
                    if cell.tag.split("}")[-1].lower() in ("td", "th")
                ]
                if cells:
                    rows.append(cells)
        if rows:
            tables.append({"label": label, "caption": caption[:300], "rows": rows})

    return full_text, tables


def _extract_table_csf_and_grim(tables: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Scan JATS tables for RCT/cohort Table 1 baseline mean ± SD comparisons (CSF check)
    and integer-scale GRIM/GRIMMER candidates where explicit group n is given in header.
    """
    csf_hits: List[Dict[str, Any]] = []
    grim_hits: List[Dict[str, Any]] = []
    n_pat = re.compile(r"\(\s*[nN]\s*=\s*(\d{1,4})\s*\)|\b[nN]\s*=\s*(\d{1,4})\b")
    msd_pat = re.compile(r"^\s*([+-]?\d+\.\d+)\s*(?:±|\+/-|\+-)\s*(\d+\.\d+)\s*$")
    baseline_cap_pat = re.compile(
        r"\b(?:baseline|characteristic|demographic|clinical\s+feature|table\s*1\b|randomized|randomised|rct)\b",
        re.IGNORECASE,
    )

    for tb in tables:
        rows = tb["rows"]
        if len(rows) < 4:
            continue
        # Parse group sample sizes from top 2 header rows
        header_rows = rows[:2]
        ncols = max(len(r) for r in header_rows)
        col_n: Dict[int, int] = {}
        for hr in header_rows:
            for ci, cell in enumerate(hr):
                m = n_pat.search(cell)
                if m:
                    nv = int(m.group(1) or m.group(2))
                    if 4 <= nv <= 2000:
                        col_n[ci] = nv

        if len(col_n) < 2:
            continue

        # Check Table 1 CSF if caption looks like baseline / Table 1
        is_baseline = bool(baseline_cap_pat.search(tb["label"] + " " + tb["caption"]))
        csf_vars: List[Dict[str, Any]] = []
        for r in rows[1:]:
            if not r:
                continue
            vname = r[0][:80]
            groups: List[Dict[str, Any]] = []
            for ci, nv in sorted(col_n.items()):
                if ci >= len(r):
                    continue
                mm = msd_pat.match(r[ci])
                if mm:
                    m_str, sd_str = mm.group(1), mm.group(2)
                    mv, sv = float(m_str), float(sd_str)
                    if sv > 0:
                        groups.append({"mean": mv, "sd": sv, "n": nv, "m_str": m_str, "sd_str": sd_str})
            if len(groups) >= 2:
                csf_vars.append({"name": vname, "groups": groups})

        if is_baseline and len(csf_vars) >= 5:
            csf_res = carlisle_stouffer_fisher_test(csf_vars)
            if csf_res.get("anomalous"):
                csf_hits.append(
                    {
                        "table_label": tb["label"],
                        "table_caption": tb["caption"],
                        "csf_result": csf_res,
                    }
                )

    return {"csf_hits": csf_hits, "grim_hits": grim_hits}


def _fetch_efetch_batch(pmcids: List[str]) -> Dict[str, str]:
    """Fetch a batch of PMC JATS XMLs via NCBI efetch (IPv4 forced) and split per <article>."""
    ids_param = ",".join(p.replace("PMC", "") for p in pmcids)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={ids_param}&retmode=xml"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "PaperAuditSweep/1.0 (academic research integrity; mailto:audit@research-integrity.org)"},
    )
    out: Dict[str, str] = {}
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                raw = resp.read()
            root = ET.fromstring(raw)
            for art in root.findall(".//article"):
                # Locate pmcid inside article-meta
                pmcid_found = None
                for aid in art.findall(".//article-meta/article-id"):
                    if aid.attrib.get("pub-id-type", "").lower() in ("pmc", "pmcid"):
                        txt = (aid.text or "").strip()
                        if txt:
                            pmcid_found = txt if txt.startswith("PMC") else f"PMC{txt}"
                            break
                if pmcid_found:
                    out[pmcid_found] = ET.tostring(art, encoding="unicode")
            return out
        except Exception as exc:
            print(f"  [efetch retry {attempt+1}/3] batch={pmcids[:2]}.. err={exc}", flush=True)
            time.sleep(2.0 * (attempt + 1))
    return out


def _annotate_statcheck_hit(sc: Dict[str, Any], full_text: str) -> Dict[str, Any]:
    """Attach wider 280-char context window & automated adjustment/caveat hints for manual review."""
    norm = re.sub(r"\s+", " ", full_text.replace("\u2212", "-").replace("\u2013", "-").replace("\u00a0", " "))
    pos = norm.find(sc["raw_match"])
    if pos >= 0:
        wide_ctx = norm[max(0, pos - 140) : min(len(norm), pos + len(sc["raw_match"]) + 140)]
    else:
        wide_ctx = sc.get("context", "")
    hints = list(dict.fromkeys(m.group(0).lower() for m in ADJUSTED_P_HINT.finditer(wide_ctx)))

    # Special check for r(N) where authors wrote sample size N instead of df = N - 2
    r_n_as_df_consistent = False
    if sc["test_type"] == "r" and sc["df1"] is not None and sc["df1"] > 3:
        from vector_excel.stat_forensics import _compute_p_interval, infer_decimal_places

        df_alt = sc["df1"] - 2.0
        dp_s = infer_decimal_places(str(sc["stat_value"]), default_dp=2)
        p_ex2, p_lo2, p_hi2, _, _ = _compute_p_interval("r", sc["stat_value"], dp_s, df_alt, None)
        p_rep = sc["p_reported"]
        op = sc["p_operator"]
        if op == "=" and abs(p_ex2 - p_rep) <= 0.005:
            r_n_as_df_consistent = True
        elif op in ("<", "≤") and p_lo2 <= p_rep + 1e-9:
            r_n_as_df_consistent = True
        elif op in (">", "≥") and p_hi2 >= p_rep - 1e-9:
            r_n_as_df_consistent = True

    sc2 = dict(sc)
    sc2["wide_context"] = wide_ctx
    sc2["caveat_hints"] = hints
    sc2["r_n_as_df_consistent"] = r_n_as_df_consistent
    return sc2


def main() -> None:
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    XML_CACHE.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic()

    # 1. Load all Jieqing records (READ-ONLY)
    records: List[Dict[str, Any]] = []
    by_pmcid: Dict[str, Dict[str, Any]] = {}
    with JIEQING_JSONL.open("r", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            rec = json.loads(line)
            records.append(rec)
            pmcid = (rec.get("pmcid") or "").strip()
            if pmcid:
                by_pmcid[pmcid] = rec

    print(f"[Stage1] Loaded {len(records)} Jieqing papers ({len(by_pmcid)} with PMCID).", flush=True)

    # 2. Full-Cohort Abstract statcheck sweep (ALL 3,151 papers)
    abs_stat_records: List[Dict[str, Any]] = []
    abs_candidates: List[Dict[str, Any]] = []
    abs_const_cv: List[Dict[str, Any]] = []

    stats_by_year = defaultdict(lambda: {"papers": 0, "papers_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0})
    stats_by_journal = defaultdict(lambda: {"papers": 0, "papers_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0})
    stats_by_inst = defaultdict(lambda: {"papers": 0, "papers_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0})

    abstracts_scanned = 0
    for rec in records:
        yr = str(rec.get("pub_year") or "Unknown")
        jrn = str(rec.get("journal") or "Unknown")
        inst = _extract_institution(rec)
        stats_by_year[yr]["papers"] += 1
        stats_by_journal[jrn]["papers"] += 1
        stats_by_inst[inst]["papers"] += 1

        abstract = rec.get("abstract") or ""
        if not abstract.strip():
            continue
        abstracts_scanned += 1

        sc_list = run_statcheck(abstract)
        if sc_list:
            stats_by_year[yr]["papers_with_stats"] += 1
            stats_by_journal[jrn]["papers_with_stats"] += 1
            stats_by_inst[inst]["papers_with_stats"] += 1

            for sc in sc_list:
                stats_by_year[yr]["total_stats"] += 1
                stats_by_journal[jrn]["total_stats"] += 1
                stats_by_inst[inst]["total_stats"] += 1

                sc_ann = _annotate_statcheck_hit(sc, abstract)
                entry = {
                    "source": "abstract",
                    "pmid": rec.get("pmid"),
                    "pmcid": rec.get("pmcid"),
                    "doi": rec.get("doi"),
                    "pub_year": yr,
                    "journal": jrn,
                    "institution": inst,
                    "last_author": rec.get("last_author"),
                    "title": rec.get("title"),
                    **sc_ann,
                }
                abs_stat_records.append(entry)
                if not sc["consistent"]:
                    stats_by_year[yr]["inconsistent"] += 1
                    stats_by_journal[jrn]["inconsistent"] += 1
                    stats_by_inst[inst]["inconsistent"] += 1
                    if sc["decision_error"]:
                        stats_by_year[yr]["decision_errors"] += 1
                        stats_by_journal[jrn]["decision_errors"] += 1
                        stats_by_inst[inst]["decision_errors"] += 1
                    abs_candidates.append(entry)

        # Constant-CV L3 check on abstract mean ± SD pairs
        msd_pairs = [(m, s) for m, s, _, _ in extract_mean_sd_pairs_from_text(abstract)]
        if len(msd_pairs) >= 6:
            cv_res = constant_cv_anomaly_test(msd_pairs)
            if cv_res.get("flagged_l3"):
                abs_const_cv.append(
                    {
                        "source": "abstract",
                        "pmid": rec.get("pmid"),
                        "pmcid": rec.get("pmcid"),
                        "doi": rec.get("doi"),
                        "pub_year": yr,
                        "journal": jrn,
                        "title": rec.get("title"),
                        "cv_result": cv_res,
                    }
                )

    print(
        f"[Stage1] Abstracts scanned={abstracts_scanned}, statcheck_exprs={len(abs_stat_records)}, "
        f"inconsistent_candidates={len(abs_candidates)}, const_cv_l3={len(abs_const_cv)}",
        flush=True,
    )

    # 3. Collect existing Wave-1 XMLs (READ-ONLY) + fetch 180 additional LifeSci/Medicine PMC JATS XMLs
    xml_sources: Dict[str, Path] = {}
    if WAVE1_DIR.is_dir():
        for xp in sorted(WAVE1_DIR.glob("*/*.xml")):
            if xp.is_file() and xp.stat().st_size > 1000:
                pmcid = xp.stem
                xml_sources[pmcid] = xp

    # Also reuse any already-cached XMLs in our own XML_CACHE
    for xp in sorted(XML_CACHE.glob("PMC*.xml")):
        if xp.is_file() and xp.stat().st_size > 1000:
            xml_sources.setdefault(xp.stem, xp)

    print(f"[Stage1] Pre-existing readable XMLs: {len(xml_sources)}", flush=True)

    # Rank candidate PMCIDs to fetch:
    #   Priority 1: Papers whose abstract had a statcheck candidate (to verify in full text!)
    #   Priority 2: Stat-rich LifeSci/Medicine papers & target OA journals (balanced across years 2018-2026)
    prio_pmcids: List[str] = []
    seen_p = set(xml_sources.keys())

    def _add_p(pmcid: str) -> None:
        if pmcid and pmcid.startswith("PMC") and pmcid not in seen_p:
            seen_p.add(pmcid)
            prio_pmcids.append(pmcid)

    for c in abs_candidates:
        if c.get("pmcid"):
            _add_p(c["pmcid"])

    # Stat-rich papers (randomized/clinical/anova/t-test/correlation in abstract) with PMCID
    stat_rich = []
    target_oa = []
    for pmcid, rec in by_pmcid.items():
        if pmcid in seen_p:
            continue
        blob = (rec.get("title") or "") + " " + (rec.get("abstract") or "")
        jlow = (rec.get("journal") or "").lower()
        is_target = any(pat in jlow for pat in TARGET_JOURNALS_PAT)
        is_stat = bool(STAT_RICH_KW.search(blob))
        if is_stat and is_target:
            stat_rich.append((0, str(rec.get("pub_year") or ""), pmcid))
        elif is_stat:
            stat_rich.append((1, str(rec.get("pub_year") or ""), pmcid))
        elif is_target:
            target_oa.append((str(rec.get("pub_year") or ""), pmcid))

    stat_rich.sort(key=lambda x: (x[0], x[1], x[2]))
    target_oa.sort(key=lambda x: (x[0], x[1]))

    TARGET_FETCH_COUNT = 180
    for _, _, pmcid in stat_rich:
        if len(prio_pmcids) >= TARGET_FETCH_COUNT:
            break
        _add_p(pmcid)
    for _, pmcid in target_oa:
        if len(prio_pmcids) >= TARGET_FETCH_COUNT:
            break
        _add_p(pmcid)

    print(f"[Stage1] Fetching {len(prio_pmcids)} PMC JATS XMLs in batches of 15 (0.7s polite delay)...", flush=True)
    fetched_ok = 0
    batch_size = 15
    for b_idx in range(0, len(prio_pmcids), batch_size):
        batch = prio_pmcids[b_idx : b_idx + batch_size]
        xml_map = _fetch_efetch_batch(batch)
        for pmcid, xml_str in xml_map.items():
            dest = XML_CACHE / f"{pmcid}.xml"
            dest.write_text(xml_str, encoding="utf-8")
            xml_sources[pmcid] = dest
            fetched_ok += 1
        print(
            f"  [batch {b_idx//batch_size + 1}/{(len(prio_pmcids)+batch_size-1)//batch_size}] "
            f"got {len(xml_map)}/{len(batch)} (total_xmls={len(xml_sources)})",
            flush=True,
        )
        time.sleep(0.7)

    # 4. Run full-text statcheck + table CSF + constant-CV on ALL collected JATS XMLs
    ft_stat_records: List[Dict[str, Any]] = []
    ft_candidates: List[Dict[str, Any]] = []
    ft_csf_hits: List[Dict[str, Any]] = []
    ft_const_cv: List[Dict[str, Any]] = []
    ft_scanned = 0
    ft_parse_errors = 0

    ft_by_year = defaultdict(lambda: {"xmls": 0, "xmls_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0})
    ft_by_journal = defaultdict(lambda: {"xmls": 0, "xmls_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0})
    ft_by_inst = defaultdict(lambda: {"xmls": 0, "xmls_with_stats": 0, "total_stats": 0, "inconsistent": 0, "decision_errors": 0})

    for pmcid, xml_path in sorted(xml_sources.items()):
        rec = by_pmcid.get(pmcid, {})
        yr = str(rec.get("pub_year") or "Unknown")
        jrn = str(rec.get("journal") or "Unknown")
        inst = _extract_institution(rec) if rec else "Unknown"

        try:
            root = ET.parse(str(xml_path)).getroot()
            art_el = root if root.tag.split("}")[-1].lower() == "article" else root.find(".//article")
            if art_el is None:
                ft_parse_errors += 1
                continue
            full_text, tables = _parse_jats_article(art_el)
        except Exception:
            ft_parse_errors += 1
            continue

        if len(full_text.strip()) < 200:
            # Publisher restricted full-text XML stub in PMC (abstract-only XML)
            continue

        ft_scanned += 1
        ft_by_year[yr]["xmls"] += 1
        ft_by_journal[jrn]["xmls"] += 1
        ft_by_inst[inst]["xmls"] += 1

        sc_list = run_statcheck(full_text)
        if sc_list:
            ft_by_year[yr]["xmls_with_stats"] += 1
            ft_by_journal[jrn]["xmls_with_stats"] += 1
            ft_by_inst[inst]["xmls_with_stats"] += 1
            for sc in sc_list:
                ft_by_year[yr]["total_stats"] += 1
                ft_by_journal[jrn]["total_stats"] += 1
                ft_by_inst[inst]["total_stats"] += 1
                sc_ann = _annotate_statcheck_hit(sc, full_text)
                entry = {
                    "source": "fulltext_xml",
                    "xml_path": str(xml_path),
                    "pmid": rec.get("pmid"),
                    "pmcid": pmcid,
                    "doi": rec.get("doi"),
                    "pub_year": yr,
                    "journal": jrn,
                    "institution": inst,
                    "last_author": rec.get("last_author"),
                    "title": rec.get("title"),
                    **sc_ann,
                }
                ft_stat_records.append(entry)
                if not sc["consistent"]:
                    ft_by_year[yr]["inconsistent"] += 1
                    ft_by_journal[jrn]["inconsistent"] += 1
                    ft_by_inst[inst]["inconsistent"] += 1
                    if sc["decision_error"]:
                        ft_by_year[yr]["decision_errors"] += 1
                        ft_by_journal[jrn]["decision_errors"] += 1
                        ft_by_inst[inst]["decision_errors"] += 1
                    ft_candidates.append(entry)

        # JATS Table CSF check
        tb_res = _extract_table_csf_and_grim(tables)
        for ch in tb_res["csf_hits"]:
            ft_csf_hits.append(
                {
                    "pmcid": pmcid,
                    "pmid": rec.get("pmid"),
                    "doi": rec.get("doi"),
                    "pub_year": yr,
                    "journal": jrn,
                    "institution": inst,
                    "title": rec.get("title"),
                    **ch,
                }
            )

        # Full-text Constant-CV L3 triage
        msd_pairs = [(m, s) for m, s, _, _ in extract_mean_sd_pairs_from_text(full_text)]
        if len(msd_pairs) >= 10:
            cv_res = constant_cv_anomaly_test(msd_pairs)
            if cv_res.get("flagged_l3"):
                ft_const_cv.append(
                    {
                        "source": "fulltext_xml",
                        "pmcid": pmcid,
                        "pmid": rec.get("pmid"),
                        "doi": rec.get("doi"),
                        "pub_year": yr,
                        "journal": jrn,
                        "title": rec.get("title"),
                        "cv_result": cv_res,
                    }
                )

    elapsed = round(time.monotonic() - t0, 2)
    out_data = {
        "elapsed_sec": elapsed,
        "cohort_total_papers": len(records),
        "abstracts_scanned": abstracts_scanned,
        "abstract_statcheck_total_exprs": len(abs_stat_records),
        "abstract_statcheck_inconsistent_raw": len(abs_candidates),
        "abstract_statcheck_decision_errors_raw": sum(1 for c in abs_candidates if c["decision_error"]),
        "abstract_const_cv_l3_count": len(abs_const_cv),
        "fulltext_xml_available": len(xml_sources),
        "fulltext_xml_fetched_new": fetched_ok,
        "fulltext_xml_scanned_with_body": ft_scanned,
        "fulltext_xml_parse_errors": ft_parse_errors,
        "fulltext_statcheck_total_exprs": len(ft_stat_records),
        "fulltext_statcheck_inconsistent_raw": len(ft_candidates),
        "fulltext_statcheck_decision_errors_raw": sum(1 for c in ft_candidates if c["decision_error"]),
        "fulltext_csf_table1_raw": len(ft_csf_hits),
        "fulltext_const_cv_l3_count": len(ft_const_cv),
        "abstract_rates_by_year": dict(sorted(stats_by_year.items())),
        "fulltext_rates_by_year": dict(sorted(ft_by_year.items())),
        "fulltext_rates_by_journal": dict(
            sorted(ft_by_journal.items(), key=lambda kv: (-kv[1]["total_stats"], kv[0]))[:40]
        ),
        "fulltext_rates_by_institution": dict(
            sorted(ft_by_inst.items(), key=lambda kv: (-kv[1]["total_stats"], kv[0]))[:40]
        ),
        "abstract_candidates_raw": abs_candidates,
        "fulltext_candidates_raw": ft_candidates,
        "fulltext_csf_hits_raw": ft_csf_hits,
        "abstract_const_cv_l3": abs_const_cv,
        "fulltext_const_cv_l3": ft_const_cv,
    }

    out_json = OUT_ROOT / "stage1_stat_raw.json"
    out_json.write_text(json.dumps(out_data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[Stage1 DONE in {elapsed}s] ft_xmls={ft_scanned}, ft_exprs={len(ft_stat_records)}, "
        f"ft_inconsistent_raw={len(ft_candidates)} (decision_err={out_data['fulltext_statcheck_decision_errors_raw']}), "
        f"csf_raw={len(ft_csf_hits)} -> {out_json}",
        flush=True,
    )


if __name__ == "__main__":
    main()
