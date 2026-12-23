#!/usr/bin/env python3
import json, os, re, zipfile, xml.etree.ElementTree as ET
BASE = os.path.expanduser("~/audit_C160")
manifest = json.load(open(os.path.join(BASE, "harvest_manifest.json")))
rec_map = {r["pmcid"]: r for grp in (manifest["arm1"], manifest["arm2"]) for recs in grp.values() for r in recs}

r = rec_map["PMC13153273"]
print("PMC13153273:", r["pmid"], r["doi"], r["year"], r["journal"], r["last_author"], "|", r["title"])
for wp in r["sup_downloaded"]:
    if wp.endswith(".xlsx"):
        with zipfile.ZipFile(wp) as zf:
            if "docProps/core.xml" in zf.namelist():
                print("core.xml:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", zf.read("docProps/core.xml").decode("utf-8","ignore"))).strip())
            sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            ss = ["".join(si.itertext()).strip() for si in sr]
            wr = ET.fromstring(zf.read("xl/workbook.xml"))
            rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            rmap = {rel.get("Id",""): rel.get("Target","").lstrip("/") for rel in rr}
            for sh in wr.iter():
                if (sh.tag.endswith("}sheet") or sh.tag == "sheet") and "S19" in sh.get("name",""):
                    rid = next((v for k,v in sh.attrib.items() if k.endswith("id")), "")
                    tgt = rmap.get(rid,"")
                    if not tgt.startswith("xl/"): tgt = "xl/" + tgt
                    sroot = ET.fromstring(zf.read(tgt))
                    rows = {}
                    for c_el in sroot.iter():
                        if not (c_el.tag.endswith("}c") or c_el.tag == "c"): continue
                        ref = c_el.get("r","")
                        m = re.match(r"([A-Z]+)(\d+)", ref)
                        if not m: continue
                        co, ri = m.group(1), int(m.group(2))
                        ct = c_el.get("t","")
                        v_el = next((ch.text for ch in c_el if ch.tag.split("}")[-1]=="v" and ch.text is not None), "")
                        val = ss[int(v_el)] if (ct=="s" and v_el.isdigit() and int(v_el)<len(ss)) else v_el
                        rows.setdefault(ri, {})[co] = val
                    # Count exact and near-exact (<=5e-6) midpoints across all numeric triplets in Fig.S19
                    ex, near, tot = 0, 0, 0
                    ex_list = []
                    for ri in sorted(rows):
                        if ri < 4: continue
                        for grp_c in [("B","C","D"),("E","F","G"),("J","K","L"),("M","N","O"),("R","S","T"),("U","V","W")]:
                            try:
                                v = [float(rows[ri][c]) for c in grp_c]
                                vs = sorted(v)
                                if vs[2] - vs[0] > 1e-4:
                                    tot += 1
                                    d = abs((vs[0]+vs[2])/2.0 - vs[1])
                                    if d < 1e-7:
                                        ex += 1
                                        ex_list.append((ri, grp_c, v))
                                    elif d <= 1e-5:
                                        near += 1
                            except Exception:
                                pass
                    print(f"Fig.S19 triplet stats: total={tot}, exact_mid(d<1e-7)={ex}, near_mid(d<=1e-5)={near}")
                    for item in ex_list:
                        print("  EXACT:", item)
