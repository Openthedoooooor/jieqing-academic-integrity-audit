#!/usr/bin/env python3
"""
Cluster C165 Deep Zero-FP Verification Gate:
Inspects raw OOXML headers, cell values, formulas, core.xml, figure captions,
and live PubMed esummary retraction/errata status for every top candidate.
"""

import json
import re
import time
import urllib.parse
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import requests

# Reuse OOXML parser from 02_scan_c165
import importlib.util
spec = importlib.util.spec_from_file_location("s2", Path.home() / "audit_C165" / "02_scan_c165.py")
s2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s2)

BASE_DIR = Path.home() / "audit_C165"
XML_DIR = BASE_DIR / "xmls"
RES_DIR = BASE_DIR / "results"


def pubmed_status(pmids):
    """Batch live PubMed esummary check for retraction/erratum status."""
    out = {}
    pmids = [p for p in dict.fromkeys(pmids) if p]
    for i in range(0, len(pmids), 40):
        batch = pmids[i : i + 40]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={','.join(batch)}&retmode=json"
        try:
            r = requests.get(url, timeout=30)
            if r.status_code != 200:
                continue
            res = r.json().get("result", {})
            for pmid in batch:
                item = res.get(pmid, {})
                pt = item.get("pubtype", [])
                refs = item.get("references", [])
                retract = [x for x in refs if "retract" in str(x.get("reftype", "")).lower()]
                errata = [x for x in refs if "errat" in str(x.get("reftype", "")).lower() or "corrigend" in str(x.get("reftype", "")).lower()]
                eoc = [x for x in refs if "concern" in str(x.get("reftype", "")).lower()]
                if retract or any("retracted" in str(t).lower() for t in pt):
                    st = f"RETRACTED({len(retract)})"
                elif eoc:
                    st = f"EOC({len(eoc)})"
                elif errata:
                    st = f"UNRETRACTED_ERRATA({len(errata)})"
                else:
                    st = "UNRETRACTED_0_ERRATA"
                out[pmid] = {"status": st, "pubtype": pt, "errata": errata[:3], "retract": retract[:2]}
        except Exception as e:
            print(f"[WARN] pubmed_status error: {e}")
        time.sleep(0.4)
    return out


def get_col_preview(wb_path, sheet_name, cols, r_start=1, r_end=22):
    wb = s2.parse_xlsx_ooxml(wb_path)
    sh = wb["sheets"].get(sheet_name)
    if not sh:
        return None
    cells = sh["cells"]
    lines = []
    # Header rows 1..3
    for r in range(r_start, min(r_end + 1, r_start + 25)):
        vals = []
        any_hit = False
        for c in cols:
            it = cells.get((r, c))
            if it is not None:
                v, raw, f = it
                any_hit = True
                f_tag = f" [f={f}]" if f else ""
                s = str(v)[:32] if not isinstance(v, float) else (raw if raw else f"{v:.8g}")
                vals.append(f"{c}{r}={s}{f_tag}")
        if any_hit:
            lines.append(" | ".join(vals))
    return {"formula_count": sh["formula_count"], "numeric_count": sh["numeric_count"], "core": wb["core"], "preview": lines}


def main():
    excel_raw = json.loads((RES_DIR / "excel_scan_raw.json").read_text(encoding="utf-8"))
    xml_raw = json.loads((RES_DIR / "xml_scan_raw.json").read_text(encoding="utf-8"))

    # 1. Print full list of Excel candidates with score >= 75
    print("=== ALL EXCEL CANDIDATES (score >= 75) ===")
    high = []
    for r in excel_raw:
        top = sorted(r["findings"], key=lambda x: x["score"], reverse=True)
        # Filter out pure D12_fractional_tail_null_scored noise
        non_tail = [f for f in top if f["detector"] != "D12_fractional_tail_null_scored"]
        if non_tail and non_tail[0]["score"] >= 75:
            high.append((r, non_tail))
            print(f"[{r['hub_id']}] {r['pmcid']} PMID={r['pmid']} ({r['year']} {r['journal']}) PI={r['last_author']} | top={non_tail[0]['score']} n={len(non_tail)}")
            for f in non_tail[:6]:
                print(f"   * {f['detector']} [{f['workbook']} :: {f['sheet']}] {f['detail'][:150]}")

    # 2. Live PubMed status check for all high Excel + all ICLAC T1
    pmids = [r["pmid"] for r, _ in high] + [x["pmid"] for x in xml_raw if x["iclac_t1"]]
    pm_st = pubmed_status(pmids)

    # 3. Deep raw cell preview for each high Excel candidate
    print("\n\n=== DEEP RAW-DATA VERIFICATION DUMP ===")
    dump = []
    for r, non_tail in high:
        wb_lookup = {w["file"]: w["path"] for w in r["workbooks"]}
        st = pm_st.get(r["pmid"], {"status": "UNKNOWN"})
        print(f"\n--- [{r['hub_id']}] {r['pmcid']} | PMID {r['pmid']} | DOI {r['doi']} | {r['year']} {r['journal']} ---")
        print(f"    Title: {r['title']}")
        print(f"    PI: {r['last_author']} ({r['pi_role']}) | PubMed: {st['status']}")
        item = {"paper": {k: r[k] for k in ("hub_id","arm","pmcid","pmid","doi","year","journal","last_author","pi_role","title")}, "pubmed_status": st, "inspections": []}
        shown = 0
        for f in non_tail:
            if shown >= 3:
                break
            wp = wb_lookup.get(f["workbook"])
            if not wp:
                continue
            det = f["detector"]
            sh = f["sheet"]
            det_str = f["detail"]
            print(f"    Finding: {det} | {f['workbook']} :: {sh} | {det_str}")
            print(f"    Core XML: {f.get('core', {})}")
            if " <-> " in sh:
                s1, s2n = sh.split(" <-> ", 1)
                m = re.findall(r"\('([^']+)', '([A-Z]+)', (\d+), (\d+), \d+\)", det_str)
                if len(m) >= 2:
                    p1 = get_col_preview(wp, m[0][0], [m[0][1]], 1, min(18, int(m[0][3])))
                    p2 = get_col_preview(wp, m[1][0], [m[1][1]], 1, min(18, int(m[1][3])))
                    print(f"    [{m[0][0]} col {m[0][1]} f={p1['formula_count'] if p1 else '?'}]:")
                    for ln in (p1["preview"] if p1 else [])[:10]:
                        print(f"       {ln}")
                    print(f"    [{m[1][0]} col {m[1][1]} f={p2['formula_count'] if p2 else '?'}]:")
                    for ln in (p2["preview"] if p2 else [])[:10]:
                        print(f"       {ln}")
                    item["inspections"].append({"finding": f, "p1": p1, "p2": p2})
                    shown += 1
                    continue
            # Single-sheet column pair extraction
            cm = re.search(r"([A-Z]{1,3})\s*(?:vs|-|/)\s*([A-Z]{1,3})", det_str)
            cols = [cm.group(1), cm.group(2)] if cm else []
            if not cols:
                cm2 = re.findall(r"\b([A-Z]{1,2})\b", det_str)
                cols = [c for c in cm2 if c not in ("CV", "SD", "ID", "VS")][:3]
            if cols:
                # Try rows near start + row mentioned in detail
                rm = re.search(r"r(\d+)", det_str)
                rs = 1
                pv = get_col_preview(wp, sh, cols, 1, 20)
                if pv:
                    print(f"    Preview {sh} cols={cols} (sheet f={pv['formula_count']}, n={pv['numeric_count']}):")
                    for ln in pv["preview"][:14]:
                        print(f"       {ln}")
                item["inspections"].append({"finding": f, "preview": pv})
                shown += 1
        dump.append(item)

    # 4. ICLAC T1 verification dump
    print("\n\n=== ICLAC TABLE-1 DEEP VERIFICATION ===")
    ic_dump = []
    for x in xml_raw:
        if not x["iclac_t1"]:
            continue
        st = pm_st.get(x["pmid"], {"status": "UNKNOWN"})
        print(f"  [{x['hub_id']}] {x['pmcid']} PMID={x['pmid']} DOI={x['doi']} ({x['year']} {x['journal']}) PI={x['last_author']} | STR={x['str_claim']} | PubMed={st['status']}")
        for h in x["iclac_t1"]:
            print(f"     - {h['cell_line']} (match='{h['match']}', contam={h['contaminant']}): ...{h['context']}...")
        ic_dump.append({"paper": {k: x[k] for k in ("hub_id","arm","pmcid","pmid","doi","year","journal","last_author","title","str_claim")}, "pubmed_status": st, "hits": x["iclac_t1"]})

    (RES_DIR / "deep_verify_c165.json").write_text(json.dumps({"excel": dump, "iclac": ic_dump, "pubmed_status": pm_st}, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n[SAVED] results/deep_verify_c165.json")


if __name__ == "__main__":
    main()
