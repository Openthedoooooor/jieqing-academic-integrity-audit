#!/usr/bin/env python3
"""R2 script: Download raw PMC JATS XML for M13 (30) and M2 (30), check live PubMed status,
parse all tables with proper colspan/rowspan expansion, and dump exact claimed tables
plus Methods/Results context for hostile red-team manual inspection."""

import json
import os
import re
import time
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/adv8_work")
with open(os.path.join(BASE, "adv8_targets_input.json"), "r", encoding="utf-8") as f:
    DATA = json.load(f)

UA = {"User-Agent": "Mozilla/5.0 (compatible; AcademicIntegrityAudit/1.0)"}

def fetch_url(url, timeout=30, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as e:
            if i == retries - 1:
                return None
            time.sleep(1.5 * (i + 1))
    return None

def download_pmc_xml(pmcid, out_dir):
    path = os.path.join(out_dir, f"{pmcid}.xml")
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return path, "cached"
    # Try NCBI E-utilities efetch
    pmc_num = pmcid.replace("PMC", "")
    url1 = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_num}&retmode=xml"
    raw = fetch_url(url1, timeout=30, retries=2)
    if raw and b"<article" in raw[:5000] or (raw and b"<table-wrap" in raw):
        with open(path, "wb") as f:
            f.write(raw)
        return path, "ncbi"
    # Fallback: EuropePMC fullTextXML
    url2 = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    raw = fetch_url(url2, timeout=30, retries=2)
    if raw and (b"<article" in raw[:5000] or b"<table-wrap" in raw):
        with open(path, "wb") as f:
            f.write(raw)
        return path, "epmc"
    return None, "failed"

def elem_text(el):
    if el is None:
        return ""
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()

def parse_html_table(tbl):
    """Expand rowspan/colspan into a clean 2D list of strings."""
    rows = []
    # Keep track of active rowspans: (col_idx) -> (remaining_rows, text)
    span_map = {}
    for tr in tbl.findall(".//tr"):
        row = []
        col = 0
        cells = [c for c in tr if c.tag in ("td", "th")]
        c_idx = 0
        while c_idx < len(cells) or col in span_map:
            if col in span_map:
                rem, txt = span_map[col]
                row.append(txt)
                if rem <= 1:
                    del span_map[col]
                else:
                    span_map[col] = (rem - 1, txt)
                col += 1
                continue
            if c_idx >= len(cells):
                break
            cell = cells[c_idx]
            c_idx += 1
            txt = elem_text(cell)
            try:
                cs = int(cell.attrib.get("colspan", "1") or "1")
            except ValueError:
                cs = 1
            try:
                rs = int(cell.attrib.get("rowspan", "1") or "1")
            except ValueError:
                rs = 1
            cs = max(1, min(cs, 30))
            rs = max(1, min(rs, 30))
            for k in range(cs):
                row.append(txt)
                if rs > 1:
                    span_map[col + k] = (rs - 1, txt)
            col += cs
        if any(x.strip() for x in row):
            rows.append(row)
    return rows

def extract_xml_info(xml_path):
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
    except Exception as e:
        return {"error": str(e), "tables": [], "methods_hints": []}

    tables = []
    for tw in root.findall(".//table-wrap"):
        label = elem_text(tw.find("label"))
        caption = elem_text(tw.find("caption"))
        foot = elem_text(tw.find("table-wrap-foot"))
        tbl_el = tw.find(".//table")
        if tbl_el is not None:
            grid = parse_html_table(tbl_el)
        else:
            grid = []
        # Detect thead rows count
        thead = tbl_el.find("thead") if tbl_el is not None else None
        n_head = len(thead.findall("tr")) if thead is not None else 0
        tables.append({
            "id": tw.attrib.get("id", ""),
            "label": label,
            "caption": caption[:600],
            "foot": foot[:600],
            "n_head": n_head,
            "n_rows": len(grid),
            "grid": grid,
        })

    # Extract key context snippets from full text
    full_text = re.sub(r"\s+", " ", "".join(root.itertext()))
    patterns = [
        r"(?:\d+[- ]fold|cross[- ]validation|leave[- ]one[- ]out|bootstrap(?:ped|ping)?|macro[- ]?(?:average|F1|avg)|micro[- ]?(?:average|F1|avg)|weighted[- ]?(?:average|F1|avg)|multi[- ]?class|\d+[- ]class|one[- ]vs[- ]rest|overall accuracy|balanced accuracy|mean\s*[±\+\-]\s*SD|averaged across|average of \d+)",
        r"(?:univariable|univariate|multivariable|multivariate|adjusted OR|aOR|adjusted HR|aHR|regression|logistic|Cox|log[- ]?odds|beta|coefficient|Wald|likelihood ratio|IQR|interquartile|median)",
    ]
    hints_m2 = list(dict.fromkeys(m.group(0) for m in re.finditer(patterns[0], full_text, re.I)))[:25]
    # Also grab 2 short sentences mentioning cross-validation or macro/micro or F1
    cv_sents = []
    for m in re.finditer(r"[^.]*(?:\d+[- ]fold|cross[- ]validation|macro|micro|weighted|multiclass|multi[- ]class|averaged over|mean\s*±)[^.]*\.", full_text, re.I):
        s = m.group(0).strip()
        if 30 <= len(s) <= 320 and s not in cv_sents:
            cv_sents.append(s)
        if len(cv_sents) >= 6:
            break
    # Check for retraction/corrigendum/erratum notice inside XML
    pub_types = [elem_text(el) for el in root.findall(".//article-categories//subject")][:5]
    return {
        "tables": tables,
        "hints_m2": hints_m2,
        "cv_sents": cv_sents,
        "pub_types": pub_types,
    }

def check_pubmed_status(pmids):
    out = {}
    pmids = [str(p).strip() for p in pmids if str(p).strip()]
    for i in range(0, len(pmids), 50):
        chunk = pmids[i:i+50]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={','.join(chunk)}&retmode=json"
        raw = fetch_url(url, timeout=30)
        if not raw:
            continue
        try:
            d = json.loads(raw.decode("utf-8", errors="ignore")).get("result", {})
            for p in chunk:
                rec = d.get(p, {})
                ptypes = rec.get("pubtype", [])
                refs = rec.get("references", [])
                retracted = any("retract" in str(t).lower() for t in ptypes) or any("retraction" in str(r.get("reftype","")).lower() for r in refs)
                erratum = any("erratum" in str(r.get("reftype","")).lower() or "corrigend" in str(r.get("reftype","")).lower() for r in refs)
                out[p] = {"retracted": retracted, "erratum": erratum, "title": rec.get("title", "")[:120], "pubtype": ptypes}
        except Exception:
            pass
    return out

def norm_tbl_label(s):
    m = re.search(r"table\s*s?\s*(\d+)", str(s), re.I)
    if m:
        prefix = "s" if re.search(r"table\s*s\s*\d+", str(s), re.I) else ""
        return f"{prefix}{m.group(1)}"
    return ""

def run_batch(items, out_dir, name):
    xml_results = {}
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(download_pmc_xml, it["pmcid"], out_dir): it["pmcid"] for it in items}
        for fut in as_completed(futs):
            pmcid = futs[fut]
            xml_results[pmcid] = fut.result()
    pmids = [it["pmid"] for it in items if it.get("pmid")]
    status = check_pubmed_status(pmids)

    extracted = []
    ok = 0
    for it in items:
        pmcid = it["pmcid"]
        path, src = xml_results.get(pmcid, (None, "missing"))
        info = extract_xml_info(path) if path else {"error": "download_failed", "tables": [], "hints_m2": [], "cv_sents": []}
        if path:
            ok += 1
        rec = dict(it)
        rec["xml_source"] = src
        rec["pubmed_live"] = status.get(str(it.get("pmid", "")), {})
        rec["n_tables"] = len(info.get("tables", []))
        rec["tables"] = info.get("tables", [])
        rec["hints_m2"] = info.get("hints_m2", [])
        rec["cv_sents"] = info.get("cv_sents", [])
        rec["xml_error"] = info.get("error", "")
        extracted.append(rec)

    print(f"[{name}] Downloaded/parsed: {ok}/{len(items)}")
    out_json = os.path.join(BASE, f"{name}_extracted.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(extracted, f, ensure_ascii=False)
    return extracted

def write_m13_digest(extracted):
    lines = []
    for i, it in enumerate(extracted, 1):
        lines.append("=" * 90)
        lines.append(f"M13 #{i} | {it['pmcid']} | PMID={it['pmid']} | DOI={it['doi']} | {it['journal']} ({it['pub_year']}) | stratum={it['stratum']}")
        lines.append(f"LIVE={it['pubmed_live']} | XML={it['xml_source']} | n_tables={it['n_tables']} | n_broken={it['n_broken_rows']} | max_ratio={it['max_ratio']} | checks={it['checks']}")
        lines.append(f"CLAIM SUMMARY: {it['summary_zh_or_en']}")
        # Find mentioned table labels in summary
        mentioned = set(norm_tbl_label(m.group(0)) for m in re.finditer(r"table\s*s?\s*\d+", it["summary_zh_or_en"], re.I))
        matched_tables = [t for t in it["tables"] if norm_tbl_label(t["label"]) in mentioned]
        if not matched_tables:
            matched_tables = [t for t in it["tables"] if re.search(r"\b(OR|HR|aOR|aHR|Wald|SE|95%\s*CI|β|beta)\b", " ".join(" ".join(r) for r in t["grid"][:3]), re.I)][:2]
        for t in matched_tables[:3]:
            lines.append(f"--- TABLE: {t['label']} | CAPTION: {t['caption'][:300]}")
            if t["foot"]:
                lines.append(f"    FOOT: {t['foot'][:250]}")
            lines.append(f"    [thead={t['n_head']}, total_rows={t['n_rows']}]")
            for r_idx, row in enumerate(t["grid"][:45]):
                lines.append(f"    R{r_idx:02d}: " + " | ".join(c[:45] for c in row[:14]))
            if len(t["grid"]) > 45:
                lines.append(f"    ... ({len(t['grid'])-45} more rows)")
    p = os.path.join(BASE, "m13_digest.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {p} ({os.path.getsize(p)} bytes)")

def write_m2_digest(extracted):
    lines = []
    for i, it in enumerate(extracted, 1):
        lines.append("=" * 90)
        lines.append(f"M2 #{i} | {it['pmcid']} | PMID={it['pmid']} | DOI={it['doi']} | {it['journal']} ({it['pub_year']}) | detector={it['top_detector']} | all={it['detectors']}")
        lines.append(f"LIVE={it['pubmed_live']} | XML={it['xml_source']} | n_tables={it['n_tables']} | n_events={it['n_events']}")
        lines.append(f"CLAIM TABLE={it['table_label']} | ROW={it['row_label']} | obs={it['observed']} exp={it['expected']} diff={it['diff']}")
        lines.append(f"CLAIM SUMMARY: {it['summary_en']}")
        if it["hints_m2"]:
            lines.append(f"TEXT HINTS (CV/macro/micro/multiclass): {', '.join(it['hints_m2'][:15])}")
        for s in it["cv_sents"][:3]:
            lines.append(f"  CTX: {s}")
        mentioned = set([norm_tbl_label(it["table_label"])])
        matched_tables = [t for t in it["tables"] if norm_tbl_label(t["label"]) in mentioned and norm_tbl_label(t["label"])]
        if not matched_tables:
            matched_tables = [t for t in it["tables"] if re.search(r"\b(sens|spec|acc|f1|auc|ppv|npv|youden)\b", " ".join(" ".join(r) for r in t["grid"][:3]), re.I)][:2]
        for t in matched_tables[:2]:
            lines.append(f"--- TABLE: {t['label']} | CAPTION: {t['caption'][:300]}")
            if t["foot"]:
                lines.append(f"    FOOT: {t['foot'][:250]}")
            lines.append(f"    [thead={t['n_head']}, total_rows={t['n_rows']}]")
            for r_idx, row in enumerate(t["grid"][:35]):
                lines.append(f"    R{r_idx:02d}: " + " | ".join(c[:45] for c in row[:14]))
            if len(t["grid"]) > 35:
                lines.append(f"    ... ({len(t['grid'])-35} more rows)")
    p = os.path.join(BASE, "m2_digest.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {p} ({os.path.getsize(p)} bytes)")

if __name__ == "__main__":
    m13_ext = run_batch(DATA["m13_sample"], os.path.join(BASE, "m13_xml"), "m13")
    m2_ext = run_batch(DATA["m2_sample"], os.path.join(BASE, "m2_xml"), "m2")
    write_m13_digest(m13_ext)
    write_m2_digest(m2_ext)
