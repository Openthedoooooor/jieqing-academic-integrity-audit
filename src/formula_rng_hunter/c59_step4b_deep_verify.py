#!/usr/bin/env python3
"""
Cluster C59 Step 4B (Part 2): Surgical Cell-by-Cell & Raw-XML Forensic Dissection
1. Deep dive into Formula-Leak Smoking Guns: PMID 37081014, PMID 34225711, PMID 39068220.
2. Inspect EVERY VE hit (reading actual `title`, `summary_zh`, `location`, raw cells & headers) across all remaining candidates.
3. Inspect unprinted high-signal blocks in 39788987, 35931744, 41484054, 41760611.
4. Fast exact-block duplicate check on Hub A/B/C files where VE timed out.
"""
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
S1 = json.loads((BASE / "step1_c59_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((BASE / "step3_c59_sweep_results.json").read_text(encoding="utf-8"))
META = {str(p["pmid"]): p for plist in S1["hub_papers"].values() for p in plist}

BY_PMID = defaultdict(list)
for r in S3["records"]:
    BY_PMID[str(r["pmid"])].append(r)


def get_formulas_for_sheet(xlsx_path: Path, target_sheet=None):
    out = []
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_xml}
        for s in wb_xml.iter():
            if s.tag.endswith("}sheet") or s.tag == "sheet":
                name = s.attrib.get("name", "")
                if target_sheet and name != target_sheet:
                    continue
                rid = next((v for k, v in s.attrib.items() if k.endswith("}id") or k == "r:id"), None)
                if rid and rid in rmap:
                    tgt = rmap[rid].lstrip("/")
                    if not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    if tgt not in zf.namelist():
                        continue
                    data = zf.read(tgt)
                    if b"<f" not in data:
                        continue
                    root = ET.fromstring(data)
                    ns = root.tag.split("}")[0] + "}" if root.tag.startswith("{") else ""
                    for c in root.iter(f"{ns}c"):
                        f_el = c.find(f"{ns}f")
                        if f_el is not None:
                            v_el = c.find(f"{ns}v")
                            out.append((name, c.attrib.get("r", ""), (f_el.text or "").strip(), (v_el.text or "").strip() if v_el is not None else "", dict(f_el.attrib)))
    return out


def dump_block(wb, sh, r1, r2, c1, c2, ro=False):
    if sh not in wb.sheetnames:
        return f"  [missing {sh}]"
    ws = wb[sh]
    lines = []
    if ro:
        for idx, row in enumerate(ws.iter_rows(min_row=max(1, r1), max_row=r2, min_col=max(1, c1), max_col=c2, values_only=True), start=max(1, r1)):
            parts = []
            for off, v in enumerate(row):
                if v is not None:
                    s = f"{v:.6g}" if isinstance(v, float) else str(v).replace("\n", " ")[:28]
                    parts.append(f"{openpyxl.utils.get_column_letter(max(1, c1)+off)}={s}")
            if parts:
                lines.append(f"    R{idx:03d}: " + " | ".join(parts[:16]))
        return "\n".join(lines)
    for r in range(max(1, r1), min(ws.max_row, r2) + 1):
        parts = []
        for c in range(max(1, c1), min(ws.max_column, c2) + 1):
            v = ws.cell(r, c).value
            if v is not None:
                s = f"{v:.6g}" if isinstance(v, float) else str(v).replace("\n", " ")[:28]
                parts.append(f"{openpyxl.utils.get_column_letter(c)}={s}")
        if parts:
            lines.append(f"    R{r:03d}: " + " | ".join(parts[:16]))
    return "\n".join(lines)


print("####################################################################")
print("### SECTION 1: DEEP DISSECTION OF 3 FORMULA-LEAK CANDIDATES")
print("####################################################################")

# 1A: PMID 37081014 (Qing K Wang, Nat Commun 2023)
p37 = BY_PMID["37081014"][0]
fp37 = Path(p37["path"])
print(f"\n=== [1A] PMID 37081014 ({fp37.name}) ===")
f37 = get_formulas_for_sheet(fp37)
print(f"Total formulas in workbook: {len(f37)}")
for sh, cell, ft, vt, fa in f37:
    print(f"  {sh}!{cell:5s} : ={ft:30s} [v={vt}]")
wb = openpyxl.load_workbook(fp37, data_only=True, read_only=True)
print("  --- Figure1 I64:M98 ---")
print(dump_block(wb, "Figure1", 64, 98, 8, 13, ro=True))
print("  --- Figure1 A115:F145 (VE offset/linear check) ---")
print(dump_block(wb, "Figure1", 115, 145, 1, 6, ro=True))
print("  --- Supplementary Figure S3 A70:J98 ---")
print(dump_block(wb, "Supplementary Figure S3", 70, 98, 1, 10, ro=True))
print("  --- Figure 7 A73:F88 ---")
print(dump_block(wb, "Figure 7", 73, 88, 1, 6, ro=True))
wb.close()

# 1B: PMID 34225711 (Kang Ning / Mingyue Cheng, BMC Biol 2021)
p34 = BY_PMID["34225711"][0]
fp34 = Path(p34["path"])
print(f"\n=== [1B] PMID 34225711 ({fp34.name}) ===")
f34 = get_formulas_for_sheet(fp34, "Table S2")
print(f"Total formulas in Table S2: {len(f34)}")
for sh, cell, ft, vt, fa in f34:
    print(f"  {sh}!{cell:5s} : ={ft:24s} [v={vt}]")
wb = openpyxl.load_workbook(fp34, data_only=True, read_only=False)
print("  --- Table S2 R42:R60 C1:C10 ---")
print(dump_block(wb, "Table S2", 42, 60, 1, 10))
print("  --- Table S2 R42:R60 C19:C27 ---")
print(dump_block(wb, "Table S2", 42, 60, 19, 27))
print("  --- Table S5 R1:R50 C1:C18 ---")
print(dump_block(wb, "Table S5", 1, 50, 1, 18))
print("  --- Table S6 R1:R35 C1:C7 ---")
print(dump_block(wb, "Table S6", 1, 35, 1, 7))
wb.close()

# 1C: PMID 39068220 (Huisheng Liu, Nat Commun 2024)
print("\n=== [1C] PMID 39068220 (ALL xlsx files) ===")
for rec in BY_PMID["39068220"]:
    fp = Path(rec["path"])
    fs = get_formulas_for_sheet(fp)
    if fs:
        print(f"  FILE: {fp.name} ({rec['size_kb']} KB) formulas={len(fs)} core={rec.get('docprops')}")
        susp = [x for x in fs if re.search(r"RAND|NORM\.?INV|[\+\-\*\/]\s*0?\.\d+", x[2], re.I)]
        print(f"  Suspicious const/rand formulas: {len(susp)}")
        for x in susp[:35]:
            print(f"    {x[0]}!{x[1]:6s} : ={x[2]:28s} [v={x[3]}] {x[4] if x[4] else ''}")
        # inspect Fig. 1 cols BX:CH (76..86) rows 1..15
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        print("  --- Fig. 1 R1:R12 C75:C88 (BW..CJ) ---")
        print(dump_block(wb, "Fig. 1", 1, 12, 75, 88, ro=True))
        # Also list all distinct formula patterns across the workbook
        pats = defaultdict(int)
        for sh, cell, ft, vt, fa in fs:
            if ft:
                norm = re.sub(r"\d+", "#", ft)
                pats[(sh, norm)] += 1
        print("  Distinct formula templates:")
        for (sh, pat), cnt in sorted(pats.items(), key=lambda kv: -kv[1])[:25]:
            print(f"    {sh:20s} | {cnt:5d}x | ={pat}")
        wb.close()


print("\n####################################################################")
print("### SECTION 2: UNPRINTED HIGH-SIGNAL BLOCKS (39788987, 35931744, 41484054, 41760611)")
print("####################################################################")

# 2A: 39788987 (Cong Ma / Yueguang Rong) Figure5 cols AG:BJ
fp = Path(BY_PMID["39788987"][0]["path"])
print(f"\n=== [2A] PMID 39788987 ({fp.name}) Figure5 cols AF:AR & BF:BL ===")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
print(dump_block(wb, "Figure5", 1, 22, 32, 44, ro=True))
print(dump_block(wb, "Figure5", 1, 15, 58, 65, ro=True))
wb.close()

# 2B: 35931744 (Yuan-Di Zhao) Supplementary Fig. 16-20 rows 30..58 & Fig. 8 W1..W60
fp = Path(BY_PMID["35931744"][0]["path"])
print(f"\n=== [2B] PMID 35931744 ({fp.name}) Supp Fig 16-20 R30:R58 & Fig. 8 W1:W60 ===")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print(dump_block(wb, "Supplementary Fig. 16-20", 30, 56, 1, 15))
print("  --- Fig. 8 cols S:Z rows 1..18 & 45..60 ---")
print(dump_block(wb, "Fig. 8", 1, 18, 19, 26))
print(dump_block(wb, "Fig. 8", 45, 60, 19, 26))
print("  --- Fig. 2 cols BD:BI rows 1..25 ---")
print(dump_block(wb, "Fig. 2", 1, 25, 55, 60))
wb.close()

# 2C: 41484054 (Jin-Xuan Fan / Yuan-Di Zhao) Figure 5 cols X:AJ & Figure 2 cols Q:U & Figure S1-S5 R1:R20
fp = Path(BY_PMID["41484054"][0]["path"])
print(f"\n=== [2C] PMID 41484054 ({fp.name}) Figure 5 cols X:AJ & Fig 2 Q:U & Fig S1-S5 ===")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print("  --- Figure 5 R1:R35 C23:C36 (W..AJ) ---")
print(dump_block(wb, "Figure 5", 1, 35, 23, 36))
print("  --- Figure 2 R1:R25 C17:C22 (Q..V) ---")
print(dump_block(wb, "Figure 2", 1, 25, 17, 22))
print("  --- Figure S1-S5 R1:R22 C1:C14 ---")
print(dump_block(wb, "Figure S1-S5", 1, 22, 1, 14))
wb.close()

# 2D: 41760611 (Jianfeng Liu) Supp Fig,3 Q:S, Sup Fig.16e H:J, Supp Fig.17e W:Z
fp = Path(BY_PMID["41760611"][0]["path"])
print(f"\n=== [2D] PMID 41760611 ({fp.name}) Supp Fig,3 / 16e / 17e ===")
wb = openpyxl.load_workbook(fp, data_only=True, read_only=False)
print("  --- Supp Fig,3 R1:R25 C15:C19 (O..S) ---")
print(dump_block(wb, "Supp Fig,3", 1, 25, 15, 19))
print("  --- Sup Fig.16e R1:R20 C7:C11 (G..K) ---")
print(dump_block(wb, "Sup Fig.16e", 1, 20, 7, 11))
print("  --- Supp Fig.17e R1:R25 C21:C30 (U..AD) ---")
print(dump_block(wb, "Supp Fig.17e", 1, 25, 21, 30))
wb.close()


print("\n####################################################################")
print("### SECTION 3: ALL VE (`excel_forensics`) HITS WITH RAW HEADERS & CELLS")
print("####################################################################")

VE_PMIDS = [
    "40457062",  # Hub A Zheng Liu
    "30026808", "30622273", "31511911", "31676016", "37037946", "37443000",
    "39737995", "41286451", "41402317", "42946700",  # Hub B
    "35017553", "36085351", "37704614", "38499799", "38649411",
    "39468081", "39496914", "39528818", "39747121", "40355468",  # Hub C
]


def parse_rng(rng):
    if "!" not in rng:
        return None
    sh, cpart = rng.rsplit("!", 1)
    m = re.match(r"([A-Z]+)(\d+):([A-Z]+)(\d+)", cpart)
    if not m:
        return None
    return sh, int(m.group(2)), int(m.group(4)), openpyxl.utils.column_index_from_string(m.group(1)), openpyxl.utils.column_index_from_string(m.group(3))


for pmid in VE_PMIDS:
    m = META.get(pmid, {})
    print(f"\n=== VE PMID={pmid} ({m.get('year')} {m.get('journal_iso')}) [{m.get('sublab')}] ===")
    for rec in BY_PMID[pmid]:
        rve = rec.get("ve_hits", [])
        if not rve:
            continue
        fp = Path(rec["path"])
        print(f"  FILE: {fp.name} (total VE={len(rve)})")
        use_ro = rec["size_kb"] > 8000
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=use_ro)
        seen_cat = defaultdict(int)
        for v in rve:
            cat = v.get("category", "")
            seen_cat[cat] += 1
            if seen_cat[cat] > 5:
                continue
            title = v.get("title", "")
            print(f"    [{cat}] {title}")
            # extract ranges from title
            rngs = re.findall(r"([^:\s][^:]*?![A-Z]+\d+:[A-Z]+\d+)", title)
            # fallback split on == or vs
            if not rngs and "!" in title:
                part = title.split(":", 1)[-1]
                rngs = [x.strip() for x in re.split(r"\s+(?:==|vs)\s+", part) if "!" in x]
            for tag, rg in zip(["A", "B"], rngs[:2]):
                pr = parse_rng(rg.strip())
                if not pr or pr[0] not in wb.sheetnames:
                    continue
                sh, r1, r2, c1, c2 = pr
                ws = wb[sh]
                if not use_ro:
                    hrows = sorted(set([1, 2, 3, max(1, r1 - 2), max(1, r1 - 1)]))
                    hdrs = []
                    for hr in hrows:
                        if hr < r1 and hr <= ws.max_row:
                            hv = [ws.cell(hr, c).value for c in range(max(1, c1 - 1), min(ws.max_column, c2 + 1))]
                            if any(x is not None for x in hv):
                                hdrs.append(f"R{hr}:{[str(x).replace(chr(10),' ')[:22] if x is not None else '' for x in hv[:6]]}")
                    vals = [ws.cell(r, c1).value for r in range(r1, min(r2, r1 + 5) + 1)] if c1 == c2 else [ws.cell(r1, c).value for c in range(c1, min(c2, c1 + 5) + 1)]
                    colA = [ws.cell(r, 1).value for r in range(r1, min(r2, r1 + 3) + 1)]
                    print(f"      {tag}={rg.strip()} | hdrs={hdrs[:3]} | colA={colA[:3]} | vals={vals[:6]}")
                else:
                    # read_only mode
                    rows_hdr = list(ws.iter_rows(min_row=1, max_row=min(3, r1), min_col=max(1, c1 - 1), max_col=c2 + 1, values_only=True))
                    rows_dat = list(ws.iter_rows(min_row=r1, max_row=min(r2, r1 + 4), min_col=c1, max_col=min(c2, c1 + 5), values_only=True))
                    print(f"      {tag}={rg.strip()} | ro_hdr={rows_hdr[:2]} | ro_dat={rows_dat[:4]}")
            if cat == "excel_hidden_rows_with_data" and not use_ro:
                loc = v.get("location", {})
                sh = loc.get("sheet", "")
                if sh in wb.sheetnames:
                    ws = wb[sh]
                    hrows = [r for r, d in ws.row_dimensions.items() if d.hidden]
                    print(f"      Hidden rows in {sh}: {hrows[:10]}")
                    for hr in hrows[:3]:
                        print(dump_block(wb, sh, max(1, hr - 1), hr + 1, 1, 10))
        wb.close()
