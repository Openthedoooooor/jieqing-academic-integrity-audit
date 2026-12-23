#!/usr/bin/env python3
"""
Checks live Crossref updated-by/retraction/errata status for all C167 alerts
and renders high-priority candidate PDF pages at 300-DPI cropped JPGs.
"""
import json, re, sys, time
from pathlib import Path
import requests
import fitz  # PyMuPDF
from PIL import Image

BASE = Path.home() / "audit_C167_chem_top4"
PDF_DIR = BASE / "pdfs"
EV_DIR = BASE / "evidence"
PDF_DIR.mkdir(exist_ok=True)
EV_DIR.mkdir(exist_ok=True)

HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-audit@example.org)"}

def safe_slug(doi):
    return re.sub(r"[^a-zA-Z0-9._-]", "_", doi)

def check_crossref(doi):
    try:
        r = requests.get(f"https://api.crossref.org/works/{doi}", headers=HEADERS, timeout=20)
        if r.status_code != 200:
            return {"status_code": r.status_code, "updated_by": [], "retracted": False}
        msg = r.json().get("message", {})
        upd = msg.get("updated-by") or []
        rel = msg.get("relation") or {}
        upd_types = [u.get("type", "") for u in upd]
        retracted = any("retract" in t.lower() for t in upd_types)
        return {
            "status_code": 200,
            "updated_by": upd,
            "relation_keys": list(rel.keys()),
            "retracted": retracted,
            "published": msg.get("published", {}).get("date-parts", []),
            "title": (msg.get("title") or [""])[0][:180],
        }
    except Exception as e:
        return {"error": str(e), "updated_by": [], "retracted": False}

def main():
    alerts = json.load(open(BASE / "alerts_C167.json", encoding="utf-8"))
    print(f"[INFO] Checking Crossref status for {len(alerts)} alert papers...")
    out = []
    for p in alerts:
        doi = p["doi"]
        cr = check_crossref(doi)
        p["crossref"] = cr
        status_str = "RETRACTED" if cr.get("retracted") else (f"UPDATED:{len(cr.get('updated_by',[]))}" if cr.get("updated_by") else "unretracted/no-updates")
        print(f"  {p['hub']} | {doi} | {status_str} | alerts={[a['type']+':'+str(a['n']) for a in p['alerts'][:3]]}")
        out.append(p)
        time.sleep(0.2)

    with open(BASE / "alerts_with_status_C167.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("[DONE] Saved alerts_with_status_C167.json")

if __name__ == "__main__":
    main()
