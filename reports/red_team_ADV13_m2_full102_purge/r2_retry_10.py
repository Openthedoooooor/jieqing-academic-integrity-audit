#!/usr/bin/env python3
"""Retry the 10 failed PMC fetches on R2 using curl + EuropePMC + NCBI OA + Frontiers/BMC direct XML/HTML."""
import json, os, re, subprocess, time
import xml.etree.ElementTree as ET
from r2_adv13_verify_65 import parse_xml_file, parse_html_file, auto_audit_table, norm_tbl_label

BASE = os.path.expanduser("~/adv13_work")
XML_DIR = os.path.join(BASE, "xml")

with open(os.path.join(BASE, "remaining_65_targets.json"), "r", encoding="utf-8") as f:
    TARGETS = {x["pmcid"]: x for x in json.load(f)}

FAILS = [
    "PMC13435572", "PMC13097796", "PMC13158070", "PMC12220082", "PMC12542241",
    "PMC12267015", "PMC12116352", "PMC12825770", "PMC10151709", "PMC9253273",
]

def curl_get(url, out_path, max_time=45):
    cmd = ["curl", "-sSL", "--max-time", str(max_time), "-A", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36", url, "-o", out_path]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode == 0 and os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        return True
    return False

out_lines = []
for pmcid in FAILS:
    item = TARGETS[pmcid]
    pmc_num = pmcid.replace("PMC", "")
    got = None
    src = "none"
    tmp_xml = os.path.join(XML_DIR, f"{pmcid}_retry.xml")
    tmp_html = os.path.join(XML_DIR, f"{pmcid}_retry.html")
    # 1. EuropePMC
    if curl_get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", tmp_xml):
        with open(tmp_xml, "rb") as f:
            head = f.read(8000)
        if b"<article" in head or b"<table-wrap" in head:
            got, src = tmp_xml, "epmc_xml"
    # 2. NCBI efetch
    if not got and curl_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_num}&retmode=xml", tmp_xml):
        with open(tmp_xml, "rb") as f:
            head = f.read(8000)
        if (b"<article" in head or b"<table-wrap" in head) and b"<error>" not in head[:500]:
            got, src = tmp_xml, "ncbi_xml"
    # 3. PMC HTML
    if not got and curl_get(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/", tmp_html):
        with open(tmp_html, "rb") as f:
            raw = f.read()
        if b"<table" in raw.lower() and len(raw) > 8000:
            got, src = tmp_html, "pmc_html"
    # 4. EuropePMC HTML
    if not got and curl_get(f"https://europepmc.org/article/PMC/{pmcid}", tmp_html):
        with open(tmp_html, "rb") as f:
            raw = f.read()
        if b"<table" in raw.lower() and len(raw) > 8000:
            got, src = tmp_html, "epmc_html"
    # 5. Direct DOI redirect (Frontiers / BMC / Springer)
    if not got and item["doi"].startswith(("10.1186/", "10.3389/")):
        if curl_get(f"https://doi.org/{item['doi']}", tmp_html, max_time=45):
            with open(tmp_html, "rb") as f:
                raw = f.read()
            if b"<table" in raw.lower() and len(raw) > 8000:
                got, src = tmp_html, "publisher_html"

    out_lines.append("=" * 90)
    out_lines.append(f"RETRY | {pmcid} | {item['doi']} | {item['pub_year']} | {item['journal']} | src={src}")
    for h in item["hits"][:3]:
        out_lines.append(f"  CLAIM: [{h['top_detector']}] {h['table_label']} | row={h['row_label']} | obs={h['observed']} exp={h['expected']} diff={h['diff']} | {h['summary_en'][:150]}")
    if not got:
        out_lines.append("  STILL_UNAVAILABLE")
        print(f"{pmcid}: STILL_UNAVAILABLE", flush=True)
        continue
    parsed = parse_xml_file(got) if got.endswith(".xml") else parse_html_file(got)
    print(f"{pmcid}: OK ({src}), tables={len(parsed['tables'])}", flush=True)
    for hint in parsed["hints"][:6]:
        out_lines.append("  HINT: " + hint[:240])
    claimed = {norm_tbl_label(h.get("table_label","")) for h in item["hits"] if h.get("table_label")}
    matched = [t for t in parsed["tables"] if t["norm_label"] in claimed or not claimed]
    if not matched:
        matched = [t for t in parsed["tables"] if len(auto_audit_table(t).get("cols_found", {})) >= 2][:3]
    for t in matched[:3]:
        out_lines.append(f"  --- TABLE: {t['label']} | rows={t['n_rows']} ---")
        if t["caption"]:
            out_lines.append("  CAP: " + t["caption"][:240])
        if t["foot"]:
            out_lines.append("  FOOT: " + t["foot"][:260])
        if t["tbody_rowspans"]:
            out_lines.append("  TBODY_ROWSPANS: " + "; ".join(t["tbody_rowspans"][:6]))
        for r_i, row in enumerate(t["grid"][:28]):
            out_lines.append(f"    R{r_i:02d}: " + " | ".join(c[:40] for c in row[:12]))
    time.sleep(0.5)

out_path = os.path.join(BASE, "adv13_retry10_digest.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(out_lines))
print(f"Saved: {out_path} ({os.path.getsize(out_path)} bytes)")
