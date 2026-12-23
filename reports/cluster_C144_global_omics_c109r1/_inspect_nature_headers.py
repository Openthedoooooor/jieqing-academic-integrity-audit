import json
from pathlib import Path
import openpyxl

WORK = Path.home() / "audit_C144"
d = json.loads((WORK / "c109_ring1_nature_results.json").read_text(encoding="utf-8"))
for h in d["hits"]:
    pdir = WORK / "c109_r1_nature_sd" / h["hub_id"] / h["pmid"]
    print(f"\n=== [{h['hub_id']}] PMID={h['pmid']} DOI={h['doi']} ({h['pub_year']}) ===")
    seen_wb_sh = set()
    for a in h["anoms"]:
        key = (a["wb"], a["sheet"])
        if key in seen_wb_sh:
            continue
        seen_wb_sh.add(key)
        wp = pdir / a["wb"]
        if not wp.exists():
            continue
        try:
            wb = openpyxl.load_workbook(wp, data_only=False, read_only=True)
            ws = wb[a["sheet"]]
            rows = []
            for ri, r in enumerate(ws.iter_rows(values_only=True)):
                if ri < 4:
                    rows.append([str(x)[:22] if x is not None else "" for x in r[:12]])
                else:
                    break
            wb.close()
        except Exception as e:
            rows = [[str(e)]]
        print(f"  {a['detector']} | {a['wb']}::{a['sheet']} | n={a.get('n')} dp={a.get('max_dp')} | c1={a.get('c1')} c2={a.get('c2')} sample={str(a.get('sample', a.get('sample_a')))[:80]}")
        for ri, row in enumerate(rows[:3]):
            print(f"     R{ri+1}: {row}")
