import json, zipfile, re, xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path.home() / "adv9_nature_flagships"
FETCH = {x["adv9_id"]: x for x in json.loads((BASE / "work" / "adv9_fetch_results.json").read_text())}

def dump_sheet_cells(path, sname_pat):
    with zipfile.ZipFile(path) as zf:
        sst = ["".join(si.itertext()) for si in ET.fromstring(zf.read("xl/sharedStrings.xml")).findall("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si")] if "xl/sharedStrings.xml" in zf.namelist() else []
        wbr = ET.fromstring(zf.read("xl/workbook.xml"))
        rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        mp = {rel.attrib["Id"]: ("xl/"+rel.attrib["Target"].lstrip("/") if not rel.attrib["Target"].lstrip("/").startswith("xl/") else rel.attrib["Target"].lstrip("/")) for rel in rr}
        for sh in wbr.iter():
            if sh.tag.endswith("}sheet") and re.search(sname_pat, sh.attrib.get("name",""), re.I):
                tgt = mp.get(sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id",""))
                if not tgt or tgt not in zf.namelist(): continue
                root = ET.fromstring(zf.read(tgt))
                cs = {}
                for c in root.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c"):
                    m = re.match(r"^([A-Z]+)(\d+)$", c.attrib.get("r",""))
                    if not m: continue
                    vel = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v")
                    if vel is None or vel.text is None: continue
                    val = sst[int(vel.text)] if c.attrib.get("t")=="s" else vel.text
                    cs[(int(m.group(2)), m.group(1))] = val
                yield sh.attrib["name"], cs

f24 = next(Path(FETCH["ADV9-24"]["data_dir"]).rglob("*MOESM3*.xlsx"))
for sn, cs in dump_sheet_cells(f24, r"Extended Data Fig\.7"):
    print("ADV9-24", sn, "R157-182:")
    for r in range(157, 183):
        row = [cs.get((r, col), "") for col in "BCDEFGHIJKL"]
        if any(row): print(" ", r, row[:10])

for f30 in sorted(Path(FETCH["ADV9-30"]["data_dir"]).rglob("*.xlsx")):
    for sn, cs in dump_sheet_cells(f30, r".*"):
        nums = {}
        for (r, col), v in cs.items():
            try: nums[(r, col)] = float(v)
            except: pass
        for c1 in "CDEF":
            for c2 in "GHIJ":
                hits = sum(1 for r in range(1, 25) if (r,c1) in nums and (r,c2) in nums and abs(nums[(r,c2)] - (0.4*nums[(r,c1)] - 1.078)) < 1e-3)
                if hits >= 4:
                    print("ADV9-30", f30.name, sn, f"{c2}==0.4*{c1}-1.078", hits)
