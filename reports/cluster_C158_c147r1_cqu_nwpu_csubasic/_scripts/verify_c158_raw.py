import json, re, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

BASE = Path.home() / "audit_C158"

def dump_xlsx_sheet(xlsx_path, sheet_substr, row_lo=1, row_hi=120, col_hi=15):
    p = Path(xlsx_path)
    if not p.exists():
        # search
        hits = list(BASE.rglob(p.name))
        if not hits:
            print(f"  [NOT FOUND] {xlsx_path}")
            return
        p = hits[0]
    with zipfile.ZipFile(p) as z:
        print(f"  FILE: {p.name} ({p.stat().st_size} bytes)")
        if "docProps/core.xml" in z.namelist():
            core = z.read("docProps/core.xml").decode("utf-8", "replace")
            print(f"  CORE: {re.sub(r'<[^>]+>', ' ', core).strip()[:300]}")
        # comments
        cfiles = [n for n in z.namelist() if "comment" in n.lower() and n.endswith(".xml")]
        if cfiles:
            print(f"  COMMENTS: {cfiles}")
        # shared strings
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root:
                ss.append("".join(si.itertext()))
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
              "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rid_map = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}
        for sh in wb.findall(".//m:sheet", ns):
            name = sh.attrib.get("name", "")
            if sheet_substr.lower() not in name.lower():
                continue
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
            tgt = rid_map.get(rid, "").lstrip("/")
            if not tgt.startswith("xl/"):
                tgt = "xl/" + tgt
            if tgt not in z.namelist():
                continue
            print(f"  --- SHEET: {name} ({tgt}) ---")
            sroot = ET.fromstring(z.read(tgt))
            n_f = 0
            rows = {}
            for c in sroot.findall(".//m:sheetData/m:row/m:c", ns):
                ref = c.attrib.get("r", "")
                m = re.match(r"([A-Z]+)(\d+)", ref)
                if not m: continue
                col, rn = m.group(1), int(m.group(2))
                f_el = c.find("m:f", ns)
                if f_el is not None: n_f += 1
                if not (row_lo <= rn <= row_hi): continue
                v_el = c.find("m:v", ns)
                t = c.attrib.get("t", "")
                val = ""
                if v_el is not None and v_el.text is not None:
                    if t == "s":
                        val = ss[int(v_el.text)] if int(v_el.text) < len(ss) else v_el.text
                    else:
                        val = v_el.text
                if f_el is not None and f_el.text:
                    val = f"={f_el.text}[{val}]"
                rows.setdefault(rn, []).append((col, val))
            print(f"  Total formula cells in sheet: {n_f}")
            for rn in sorted(rows):
                line = " | ".join(f"{c}:{v}" for c, v in rows[rn][:col_hi] if v != "")
                if line:
                    print(f"    R{rn}: {line[:220]}")

print("========== 1. QINGXUN HU* PMC12583496 (Nat Commun 2025) ==========")
dump_xlsx_sheet("41467_2025_64652_MOESM4_ESM.xlsx", "s2l", 1, 95, 10)
xml_hu = BASE / "xml/PMC12583496.xml"
if xml_hu.exists():
    txt = xml_hu.read_text("utf-8", "replace")
    for m in re.finditer(r"s2l|Cyto-cpYFP", txt, re.I):
        print("  XML:", re.sub(r"<[^>]+>", " ", txt[max(0,m.start()-100):m.end()+200])[:280])

print("\n========== 2. ZHIMING LU* PMC12188080 (fraction_pct_mismatch) ==========")
xml_lu = BASE / "xml/PMC12188080.xml"
if xml_lu.exists():
    txt = xml_lu.read_text("utf-8", "replace")
    for m in re.finditer(r"260\s*/\s*989|989.*6\.1%", txt):
        print("  XML:", re.sub(r"<[^>]+>", " ", txt[max(0,m.start()-200):m.end()+250]))
    # also find table rows containing 989 and 423 and 566
    for m in re.finditer(r"<tr[^>]*>.*?989.*?</tr>", txt, re.S):
        s = re.sub(r"<[^>]+>", " | ", m.group(0))
        if "423" in s and "566" in s and ("6.1" in s or "2.6" in s or "8.7" in s):
            print("  ROW:", re.sub(r"\s+", " ", s)[:300])

print("\n========== 3. NWPU PMC13544226 (ICLAC WISH check) ==========")
xml_wish = BASE / "xml/PMC13544226.xml"
if xml_wish.exists():
    txt = xml_wish.read_text("utf-8", "replace")
    for m in re.finditer(r"\bWISH\b", txt):
        print("  XML:", re.sub(r"<[^>]+>", " ", txt[max(0,m.start()-120):m.end()+150]))

print("\n========== 4. NWPU Haitao Zhao PMC13243650 (Fig 3e) ==========")
dump_xlsx_sheet("0_Source_data_main_figures.xlsx", "3e", 1, 20, 12)

print("\n========== 5. CQU Haibo Wu PMC13253848 (fig S10) ==========")
dump_xlsx_sheet("0_Source_data_for_graphs.xlsx", "S10", 1, 25, 10)
# also print col AS specifically
p_wu = list(BASE.rglob("0_Source_data_for_graphs.xlsx"))
if p_wu:
    with zipfile.ZipFile(p_wu[0]) as z:
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rm = {r.attrib["Id"]: r.attrib["Target"] for r in rels}
        for sh in wb.findall(".//m:sheet", ns):
            if "S10" in sh.attrib.get("name", ""):
                tgt = "xl/" + rm[sh.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]].lstrip("/").replace("xl/","")
                sr = ET.fromstring(z.read(tgt))
                ss = ["".join(si.itertext()) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))] if "xl/sharedStrings.xml" in z.namelist() else []
                vals = []
                for c in sr.findall(".//m:sheetData/m:row/m:c", ns):
                    rref = c.attrib.get("r","")
                    if rref.startswith("AS") or rref.startswith("AR") or rref.startswith("AT"):
                        v = c.find("m:v", ns)
                        if v is not None and v.text:
                            val = ss[int(v.text)] if c.attrib.get("t")=="s" else v.text
                            vals.append(f"{rref}={val}")
                print("  fig S10 AR/AS/AT:", " | ".join(vals[:35]))

print("\n========== 6. CSU Basic Shixiang Wang PMC11439031 (Fig 4f vs 4g) ==========")
dump_xlsx_sheet("42003_2024_6891_MOESM4_ESM.xlsx", "Fig4f", 1, 15, 10)
dump_xlsx_sheet("42003_2024_6891_MOESM4_ESM.xlsx", "Fig4g", 1, 15, 10)
xml_csu = BASE / "xml/PMC11439031.xml"
if xml_csu.exists():
    txt = xml_csu.read_text("utf-8", "replace")
    for m in re.finditer(r"Fig\.\s*4|Figure\s*4", txt):
        sn = re.sub(r"<[^>]+>", " ", txt[max(0,m.start()-30):m.end()+260])
        if "f" in sn.lower() and "g" in sn.lower():
            print("  XML:", re.sub(r"\s+", " ", sn)[:260])
            break

print("\n========== 7. CHECK 4 LARGE TIMED-OUT EXCELS (fast metadata + sheet names) ==========")
for name in ["41467_2026_71734_MOESM3_ESM.xlsx", "41467_2025_62803_MOESM20_ESM.xlsx", "41467_2025_58025_MOESM3_ESM.xlsx", "42003_2025_7538_MOESM4_ESM.xlsx"]:
    hits = list(BASE.rglob(name))
    if hits:
        p = hits[0]
        with zipfile.ZipFile(p) as z:
            wb = ET.fromstring(z.read("xl/workbook.xml"))
            ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
            sheets = [s.attrib.get("name","") for s in wb.findall(".//m:sheet", ns)]
            cfiles = [n for n in z.namelist() if "comment" in n.lower()]
            print(f"  {name} ({p.stat().st_size//1024}KB): {len(sheets)} sheets {sheets[:12]} | comments={cfiles}")
