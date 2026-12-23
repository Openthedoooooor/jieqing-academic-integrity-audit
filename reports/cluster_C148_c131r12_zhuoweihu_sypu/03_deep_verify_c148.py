#!/usr/bin/env python3
"""
Cluster C148 Deep Raw-Evidence Zero-FP Verification Gate.
Inspects exact cell coordinates, headers, values, <f> formula status, core.xml metadata,
PMC XML context for ICLAC / closed-form hits, and live PubMed/Crossref retraction/errata status.
"""
import json, os, re, urllib.request
import openpyxl

BASE = os.path.expanduser("~/audit_C148")
man = json.load(open(os.path.join(BASE, "harvest_manifest.json"), encoding="utf-8"))
res = json.load(open(os.path.join(BASE, "forensic_results_raw.json"), encoding="utf-8"))

# Build lookup pmid -> paper meta
pmeta = {}
for h in man["hubs"]:
    for p in h["papers"]:
        pmeta[str(p["pmid"])] = p

def check_live_status(pmid, doi):
    out = {"retracted": False, "erratum": False, "crossref_updates": []}
    try:
        u = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id={pmid}"
        d = json.loads(urllib.request.urlopen(u, timeout=12).read().decode("utf-8", "ignore"))
        rec = d.get("result", {}).get(str(pmid), {})
        pt = " | ".join(rec.get("pubtype", [])).lower()
        if "retract" in pt:
            out["retracted"] = True
        if "erratum" in pt:
            out["erratum"] = True
        refs = rec.get("references", [])
        for r in refs:
            rt = (r.get("reftype") or "").lower()
            if "retract" in rt:
                out["retracted"] = True
            if "erratum" in rt or "corrigendum" in rt:
                out["erratum"] = True
    except Exception:
        pass
    if doi:
        try:
            u = f"https://api.crossref.org/works/{doi}"
            req = urllib.request.Request(u, headers={"User-Agent": "IntegrityAudit/1.0"})
            d = json.loads(urllib.request.urlopen(req, timeout=12).read().decode("utf-8", "ignore"))
            msg = d.get("message", {})
            for upd in msg.get("updated-by", []):
                out["crossref_updates"].append({"type": upd.get("type"), "label": upd.get("label"), "doi": upd.get("DOI")})
                if "retract" in str(upd.get("type", "")).lower():
                    out["retracted"] = True
                if "errat" in str(upd.get("type", "")).lower() or "corrig" in str(upd.get("type", "")).lower():
                    out["erratum"] = True
        except Exception:
            pass
    return out

def dump_wb_context(w):
    p = w["path"]
    print("\n" + "=" * 90)
    pm = pmeta.get(str(w["pmid"]), {})
    print(f"WB: {w['wb']} | HUB: {w['hub_id']} | PMID: {w['pmid']} | DOI: {pm.get('doi')} | YEAR: {pm.get('year')} | JOURNAL: {pm.get('journal')}")
    print(f"PI: {pm.get('target_pi')} | ROLE: {pm.get('author_role')} | SCORE: {w['score']}")
    print(f"TITLE: {pm.get('title','')[:140]}")
    print(f"CORE.XML: {w['meta']}")
    st = check_live_status(w["pmid"], pm.get("doi", ""))
    print(f"LIVE STATUS: {st}")

    wb_v = openpyxl.load_workbook(p, data_only=True, read_only=True)
    wb_f = openpyxl.load_workbook(p, data_only=False, read_only=True)
    print(f"SHEETS ({len(wb_v.sheetnames)}): {wb_v.sheetnames[:15]}")

    def peek_sheet(sname, r1, r2, c1, c2):
        ws_v = wb_v[sname]
        ws_f = wb_f[sname]
        rv = list(ws_v.iter_rows(min_row=max(1, r1), max_row=r2, min_col=max(1, c1), max_col=c2, values_only=True))
        rf = list(ws_f.iter_rows(min_row=max(1, r1), max_row=r2, min_col=max(1, c1), max_col=c2, values_only=True))
        for i, row in enumerate(rv):
            rn = max(1, r1) + i
            frow = rf[i] if i < len(rf) else []
            has_f = any(isinstance(x, str) and x.startswith("=") for x in frow)
            disp = [round(x, 6) if isinstance(x, float) else x for x in row]
            if any(x is not None for x in disp):
                print(f"  R{rn:3d} {'[F]' if has_f else '   '}: {disp[:12]}")

    if w["any_position_midpoints"]:
        print(f"--- any_position_midpoints ({len(w['any_position_midpoints'])}) ---")
        by_sh = {}
        for m in w["any_position_midpoints"]:
            by_sh.setdefault(m["sheet"], []).append(m)
        for sh, items in by_sh.items():
            print(f"  Sheet '{sh}': {len(items)} hits; samples:")
            for it in items[:5]:
                print(f"    Row {it['row']} cols {it['cols']} triple={it['triple']}")
            # Peek header + first hit row
            if sh in wb_v.sheetnames:
                peek_sheet(sh, 1, 2, items[0]["cols"][0], items[0]["cols"][1])
                peek_sheet(sh, items[0]["row"] - 1, items[0]["row"] + 1, max(1, items[0]["cols"][0] - 1), items[0]["cols"][1])

    if w["kb_ascending_dec2"]:
        print(f"--- kb_ascending_dec2 ---")
        for it in w["kb_ascending_dec2"]:
            print(f"  {it}")
            peek_sheet(it["sheet"], 1, 10, 1, 10)

    if w["decimal_tail_locks"]:
        print(f"--- decimal_tail_locks ---")
        for it in w["decimal_tail_locks"]:
            print(f"  {it}")
            peek_sheet(it["sheet"], 1, 18, it["cols"][0], it["cols"][1])

    if w["fractional_tail_pool"]:
        print(f"--- fractional_tail_pool ---")
        for it in w["fractional_tail_pool"]:
            print(f"  {it}")
            peek_sheet(it["sheet"], 1, 12, 1, 10)

    if w["const_ratio_affine"]:
        print(f"--- const_ratio_affine ---")
        for it in w["const_ratio_affine"]:
            print(f"  {it}")
            peek_sheet(it["sheet"], 1, 12, it["cols"][0], it["cols"][1])

    if w["cloned_blocks"]:
        print(f"--- cloned_blocks ({len(w['cloned_blocks'])}) ---")
        for it in w["cloned_blocks"][:4]:
            print(f"  sample={it['sample']} locs={it['locs']}")
            sh0, c0, r0 = it["locs"][0]
            peek_sheet(sh0, max(1, r0 - 1), r0 + 5, c0, c0)

    wb_v.close()
    wb_f.close()

for w in res["flagged_workbooks"]:
    dump_wb_context(w)

# Dump ICLAC context
for x in res["iclac_papers"]:
    pm = pmeta.get(str(x["pmid"]), {})
    print("\n" + "=" * 90)
    print(f"ICLAC XML | HUB: {x['hub_id']} | PMID: {x['pmid']} | DOI: {pm.get('doi')} | YEAR: {pm.get('year')} | JOURNAL: {pm.get('journal')}")
    print(f"PI: {pm.get('target_pi')} | ROLE: {pm.get('author_role')}")
    print(f"LIVE STATUS: {check_live_status(x['pmid'], pm.get('doi',''))}")
    print(json.dumps(x["iclac_hits"], indent=2))

# Dump Closed-form context
for x in res["closed_form_papers"]:
    pm = pmeta.get(str(x["pmid"]), {})
    print("\n" + "=" * 90)
    print(f"CLOSED-FORM XML | HUB: {x['hub_id']} | PMID: {x['pmid']} | DOI: {pm.get('doi')} | YEAR: {pm.get('year')} | JOURNAL: {pm.get('journal')}")
    print(f"PI: {pm.get('target_pi')} | ROLE: {pm.get('author_role')}")
    print(f"LIVE STATUS: {check_live_status(x['pmid'], pm.get('doi',''))}")
    print(json.dumps(x["closed_form_hits"], indent=2))
    xp = pm.get("xml_path", "")
    if xp and os.path.exists(xp):
        plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", open(xp, encoding="utf-8", errors="ignore").read()))
        m = re.search(r"0\.52[^.]{0,120}", plain)
        if m:
            s0 = max(0, m.start() - 150)
            s1 = min(len(plain), m.end() + 150)
            print("CONTEXT:", plain[s0:s1])
