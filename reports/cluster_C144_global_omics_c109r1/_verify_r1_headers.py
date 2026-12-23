#!/usr/bin/env python3
"""Zero-FP header & formula inspection of C109 Ring-1 candidate anomalies."""
import json
from pathlib import Path
import openpyxl

WORK = Path.home() / "audit_C144"
cands = json.loads((WORK / "c109_ring1_candidates.json").read_text(encoding="utf-8"))

print(f"Total candidate papers: {len(cands)}")
for c in cands:
    pdir = WORK / "c109_r1_files" / c["hub_id"] / c["pmcid"]
    # Filter to potentially real numeric anomalies (skip pure count=1,2,3 or p-value=0)
    interesting = []
    for a in c["anomalies"]:
        det = a["detector"]
        if det in ("EXACT_COL_CLONE", "CONST_OFFSET_COL", "EXACT_ROW_CLONE", "EXACT_MIDPOINT_COL"):
            if a.get("max_dp", 0) >= 3 or (det == "CONST_OFFSET_COL" and abs(a.get("offset", 0)) > 1e-6 and a.get("max_dp", 0) >= 1):
                # skip tiny p-value difference = 0
                if det == "CONST_OFFSET_COL" and abs(a.get("offset", 0)) < 1e-6:
                    continue
                interesting.append(a)
        elif det == "SUSPICIOUS_FORMULA":
            interesting.append(a)
    if not interesting:
        continue
    print(f"\n=== [{c['hub_id']}] PMID={c['pmid']} {c['pmcid']} ({c['pub_year']}) role={c['author_role']} pis={c['matched_pis']} ===")
    shown = 0
    for a in interesting:
        if shown >= 5:
            break
        wb_path = pdir / a["wb"]
        if not wb_path.exists():
            continue
        try:
            wb = openpyxl.load_workbook(wb_path, data_only=True, read_only=True)
            ws = wb[a["sheet"]]
            headers = []
            for r_i, row in enumerate(ws.iter_rows(values_only=True)):
                if r_i < 2:
                    headers.append([str(x)[:25] if x is not None else "" for x in row[:20]])
                else:
                    break
            wb.close()
        except Exception as e:
            headers = [[f"ERR:{e}"]]
        print(f"  {a['detector']} | {a['wb']}::{a['sheet']} | max_dp={a.get('max_dp')} off={a.get('offset')} n={a.get('n_match')}")
        if "c1" in a and "c2" in a:
            h0 = headers[0] if headers else []
            n1 = h0[a["c1"]-1] if a["c1"]-1 < len(h0) else "?"
            n2 = h0[a["c2"]-1] if a["c2"]-1 < len(h0) else "?"
            nm = h0[a["c_mid"]-1] if ("c_mid" in a and a["c_mid"]-1 < len(h0)) else ""
            print(f"     cols: c{a['c1']}='{n1}' vs c{a['c2']}='{n2}' mid='{nm}' | sample_a={a.get('sample_a', a.get('sample_triplet'))[:3]}")
        elif "r1" in a:
            print(f"     rows: r{a['r1']} vs r{a['r2']} | hdr={headers[0][:8]} | sample={a.get('sample_a')[:4]}")
        shown += 1
