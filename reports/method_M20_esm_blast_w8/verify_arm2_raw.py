#!/usr/bin/env python3
"""Deep Zero-FP raw OOXML verification of all 5 Arm 2 Excel-bearing papers."""
import io
import json
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

BASE = Path.home() / "audit_M20_esm_blast_w8" / "arm2_excel"
HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:audit@example.org)"}

def fetch(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=45) as r:
        return r.read()

def sheet_name_map(zf):
    mapping = {}
    if "xl/workbook.xml" not in zf.namelist() or "xl/_rels/workbook.xml.rels" not in zf.namelist():
        return mapping
    wb = ET.fromstring(zf.read("xl/workbook.xml"))
    rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    rid_to_target = {}
    for rel in rels:
        rid = rel.attrib.get("Id", "")
        tgt = rel.attrib.get("Target", "").lstrip("/")
        if not tgt.startswith("xl/"):
            tgt = "xl/" + tgt
        rid_to_target[rid] = tgt
    for sh in wb.iter():
        if sh.tag.endswith("}sheet"):
            name = sh.attrib.get("name", "")
            rid = ""
            for k, v in sh.attrib.items():
                if k.endswith("}id") or k == "id":
                    rid = v
            if rid in rid_to_target:
                mapping[rid_to_target[rid]] = name
    return mapping

def shared_strings(zf):
    ss = []
    if "xl/sharedStrings.xml" not in zf.namelist():
        return ss
    root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
    ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    for si in root.findall("s:si", ns):
        ss.append("".join(t.text or "" for t in si.findall(".//s:t", ns)))
    return ss

def dump_sheet_preview(zf, sheet_path, ss, max_rows=10, max_cols=12):
    if sheet_path not in zf.namelist():
        return []
    root = ET.fromstring(zf.read(sheet_path))
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    rows = []
    for row_el in root.iter(f"{ns}row"):
        rnum = int(row_el.attrib.get("r", "0"))
        if rnum > max_rows:
            break
        cells = []
        for c in row_el.findall(f"{ns}c"):
            ref = c.attrib.get("r", "")
            t = c.attrib.get("t", "")
            v = c.find(f"{ns}v")
            f = c.find(f"{ns}f")
            txt = ""
            if v is not None and v.text is not None:
                if t == "s" and v.text.isdigit() and int(v.text) < len(ss):
                    txt = ss[int(v.text)]
                else:
                    txt = v.text
            if f is not None and f.text:
                txt = f"{txt} [f:{f.text}]"
            cells.append(f"{ref}={txt[:24]}")
            if len(cells) >= max_cols:
                break
        if cells:
            rows.append(" | ".join(cells))
    return rows

def main():
    cands = json.loads((BASE / "arm2_candidates.json").read_text(encoding="utf-8"))
    summary = json.loads((BASE / "arm2_summary.json").read_text(encoding="utf-8"))

    # Focus on the 5 Excel-bearing papers
    targets = ["PMC11217276", "PMC10412572", "PMC8324474", "PMC12780002", "PMC11847941"]
    paper_map = {}
    for lab in summary:
        for p in lab["papers"]:
            if p["pmcid"] in targets:
                paper_map[p["pmcid"]] = (lab["lab_id"], lab["pi_name"], p)

    # Check live PubMed retraction/errata status for all 5
    pmids = [paper_map[t][2]["pmid"] for t in targets if t in paper_map and paper_map[t][2]["pmid"]]
    if pmids:
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={','.join(pmids)}&retmode=json"
        es = json.loads(fetch(url))
        print("=== LIVE PUBMED STATUS ===")
        for pid in pmids:
            rec = es.get("result", {}).get(pid, {})
            print(f"  PMID {pid} | pubtype={rec.get('pubtype')} | refs={[(r.get('refsource'), r.get('pmid')) for r in rec.get('references', []) if any(k in str(r.get('reftype','')).lower() for k in ('retract','errat','corrig','update','expression'))]}")

    # Inspect EXACT_COL_CLONE sheets for PMC11217276, PMC10412572, PMC8324474
    for pmcid in ["PMC11217276", "PMC10412572", "PMC8324474"]:
        if pmcid not in paper_map:
            continue
        lid, pi, p = paper_map[pmcid]
        print(f"\n================ {pmcid} ({lid} / {pi}) DOI={p['doi']} ================")
        clones = [x for x in cands if x["pmcid"] == pmcid and x["detector"] == "EXACT_COL_CLONE"]
        # Collect unique workbook labels & sheet pairs
        pairs_by_wb = {}
        for x in clones:
            wb = x["wb"].split("/", 1)[-1]
            pairs_by_wb.setdefault(wb, set()).add(x["sheet"])
        for u in p["supp_urls"]:
            fn = Path(urllib.parse.urlparse(u).path).name
            if not fn.endswith(".xlsx") and not fn.endswith(".zip"):
                continue
            print(f"  Fetching {fn}...")
            try:
                blob = fetch(u)
                if blob[:4] != b"PK\x03\x04":
                    print(f"    skip non-zip stub ({len(blob)} bytes)")
                    continue
            except Exception as e:
                print(f"    err: {e}")
                continue
            wbs = []
            if fn.endswith(".xlsx"):
                wbs = [(fn, blob)]
            elif fn.endswith(".zip"):
                with zipfile.ZipFile(io.BytesIO(blob)) as zf_outer:
                    for m in zf_outer.namelist():
                        if m.lower().endswith(".xlsx"):
                            wbs.append((f"{fn}::{m}", zf_outer.read(m)))
            for wlabel, wbytes in wbs:
                if wlabel not in pairs_by_wb:
                    continue
                with zipfile.ZipFile(io.BytesIO(wbytes)) as zf:
                    smap = sheet_name_map(zf)
                    ss = shared_strings(zf)
                    seen_sp = set()
                    for sp in sorted(pairs_by_wb[wlabel]):
                        # format: xl/worksheets/sheet125.xml:C == xl/worksheets/sheet69.xml:C
                        m = re.match(r"(xl/worksheets/sheet\d+\.xml):[A-Z]+ == (xl/worksheets/sheet\d+\.xml):[A-Z]+", sp)
                        if not m:
                            continue
                        s1, s2 = m.group(1), m.group(2)
                        key = tuple(sorted((s1, s2)))
                        if key in seen_sp:
                            continue
                        seen_sp.add(key)
                        n1, n2 = smap.get(s1, s1), smap.get(s2, s2)
                        print(f"\n  [CLONE PAIR] {wlabel}: {s1} ('{n1}') <==> {s2} ('{n2}')")
                        print(f"    --- {n1} ---")
                        for line in dump_sheet_preview(zf, s1, ss, max_rows=8, max_cols=10):
                            print("      ", line)
                        print(f"    --- {n2} ---")
                        for line in dump_sheet_preview(zf, s2, ss, max_rows=8, max_cols=10):
                            print("      ", line)

    # Also check PMC12780002 & PMC11847941 sheet names + sample values
    for pmcid in ["PMC12780002", "PMC11847941"]:
        lid, pi, p = paper_map[pmcid]
        print(f"\n================ {pmcid} ({lid} / {pi}) DOI={p['doi']} ================")
        my_cands = [x for x in cands if x["pmcid"] == pmcid]
        print(f"  total alerts={len(my_cands)}")
        for x in my_cands[:10]:
            print(f"    {x['detector']} | {x['wb'][:45]} | {x['sheet']} | {x['detail'][:110]}")

if __name__ == "__main__":
    main()
