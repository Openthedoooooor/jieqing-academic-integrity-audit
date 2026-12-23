#!/usr/bin/env python3
"""Deep raw-OOXML zero-FP verification of top C160 Excel candidates."""
import json, os, re, zipfile, xml.etree.ElementTree as ET
from collections import defaultdict

BASE = os.path.expanduser("~/audit_C160")
res = json.load(open(os.path.join(BASE, "results", "forensic_results.json")))
manifest = json.load(open(os.path.join(BASE, "harvest_manifest.json")))

TARGETS = [
    "PMC13518916",  # HFUT Yan Wang - 117 any_position_midpoint
    "PMC13153273",  # HFUT Lei Zheng - 4 any_position_midpoint
    "PMC12949119",  # BUAA Guang-Sheng Wang - 10 any_position_midpoint (.xls)
    "PMC13369909",  # BIT Guoyuan Yang - 24/25 kb_ascending_dec2
    "PMC12847956",  # BIT Qian Cheng - 280/751 kb_ascending_dec2
    "PMC13389370",  # BUAA Haining Chen - 52/213 kb_ascending_dec2 + constant_offset
    "PMC13500700",  # BIT Shoujun Zheng - SHG H vs I ratio 0.474765 n=1920
    "PMC13013593",  # USTB Jianzhuang Jiang - +45000 offset
    "PMC12909971",  # BIT Lili Huang - Fig S2c vs 1f COL1A1/TIMP-1
    "PMC12993077",  # BUAA Jianmei Huang - row_cohort_duplication
    "PMC13458723",  # BIT Daining Fang - exact_column_clone
    "PMC12936271",  # BUAA Lu Qiu - affine
]

rec_map = {}
for grp in (manifest["arm1"], manifest["arm2"]):
    for hid, recs in grp.items():
        for r in recs:
            rec_map[r["pmcid"]] = r

res_map = {r["pmcid"]: r for r in res}

def col_to_idx(c):
    v = 0
    for ch in c: v = v*26 + (ord(ch)-64)
    return v

def peek_xlsx(path, sheet_filter=None, max_rows=10):
    print(f"    FILE: {os.path.basename(path)} ({os.path.getsize(path)} bytes)")
    if path.lower().endswith(".xls"):
        import xlrd
        wb = xlrd.open_workbook(path)
        for sh in wb.sheets()[:6]:
            print(f"      SHEET '{sh.name}' ({sh.nrows}x{sh.ncols})")
            for r in range(min(sh.nrows, 6)):
                vals = [str(sh.cell_value(r, c))[:18] for c in range(min(sh.ncols, 10))]
                print(f"        R{r+1}: {vals}")
        return
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        # docProps
        if "docProps/core.xml" in names:
            txt = re.sub(r"<[^>]+>", " ", zf.read("docProps/core.xml").decode("utf-8","ignore"))
            txt = re.sub(r"\s+", " ", txt).strip()
            print(f"      core.xml: {txt[:180]}")
        # sharedStrings
        ss = []
        if "xl/sharedStrings.xml" in names:
            sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            ss = ["".join(si.itertext()).strip()[:40] for si in sr]
        # sheet name map
        snames = {}
        if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
            wr = ET.fromstring(zf.read("xl/workbook.xml"))
            rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            rmap = {rel.get("Id",""): rel.get("Target","").lstrip("/") for rel in rr}
            for sh in wr.iter():
                if sh.tag.endswith("}sheet") or sh.tag == "sheet":
                    rid = next((v for k,v in sh.attrib.items() if k.endswith("id")), "")
                    tgt = rmap.get(rid, "")
                    if tgt and not tgt.startswith("xl/"): tgt = "xl/" + tgt
                    if tgt: snames[tgt] = sh.get("name","")
        sxmls = sorted([n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n, re.I)])
        print(f"      Sheets ({len(sxmls)}): {[snames.get(s,s) for s in sxmls[:12]]}")
        for sx in sxmls[:8]:
            sn = snames.get(sx, sx)
            if sheet_filter and not any(sf.lower() in sn.lower() for sf in sheet_filter):
                continue
            raw = zf.read(sx)
            if len(raw) > 15_000_000:
                print(f"      SHEET '{sn}' (huge {len(raw)}B, skipped)")
                continue
            root = ET.fromstring(raw)
            rows = defaultdict(list)
            fml_cnt = 0
            for c_el in root.iter():
                if not (c_el.tag.endswith("}c") or c_el.tag == "c"): continue
                ref = c_el.get("r","")
                m = re.match(r"([A-Z]+)(\d+)", ref)
                if not m: continue
                ri = int(m.group(2))
                if ri > max_rows: continue
                ct = c_el.get("t","")
                f_el = next((ch.text for ch in c_el if ch.tag.split("}")[-1]=="f" and ch.text), "")
                v_el = next((ch.text for ch in c_el if ch.tag.split("}")[-1]=="v" and ch.text is not None), "")
                if f_el: fml_cnt += 1
                val = ss[int(v_el)] if (ct=="s" and v_el.isdigit() and int(v_el)<len(ss)) else v_el
                rows[ri].append(f"{m.group(1)}={val[:18]}" + (f"[f={f_el[:12]}]" if f_el else ""))
            print(f"      SHEET '{sn}' (fmls_in_top={fml_cnt}):")
            for ri in sorted(rows.keys())[:max_rows]:
                print(f"        R{ri}: " + " | ".join(rows[ri][:12]))

for pmcid in TARGETS:
    r = res_map.get(pmcid)
    rec = rec_map.get(pmcid)
    if not r or not rec: continue
    print(f"\n==================== {pmcid} [{r['hub_id']}] ====================")
    print(f"  {r['year']} {r['journal']} | DOI: {r['doi']} | PI: {r['author']}")
    print(f"  Title: {rec['title']}")
    print(f"  Total cells={r['total_num_cells']} formulas={r['total_formulas']} WBs={r['workbooks_scanned']}")
    # Gather unpacked or downloaded paths
    pdir = os.path.join(BASE, "unpacked", f"{r['hub_id']}_{pmcid}")
    files = list(rec.get("sup_downloaded", []))
    if os.path.isdir(pdir):
        for root, _, fs in os.walk(pdir):
            for fn in fs:
                if fn.lower().endswith((".xlsx",".xls")):
                    files.append(os.path.join(root, fn))
    wbs = [f for f in files if f.lower().endswith((".xlsx",".xls"))]
    for wp in wbs[:3]:
        try:
            peek_xlsx(wp, max_rows=8)
        except Exception as e:
            print(f"    ERR peeking {wp}: {e}")
