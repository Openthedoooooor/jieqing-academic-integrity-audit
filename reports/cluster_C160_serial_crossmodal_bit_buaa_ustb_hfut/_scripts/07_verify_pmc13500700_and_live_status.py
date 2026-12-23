#!/usr/bin/env python3
import json, os, re, urllib.request, urllib.parse, zipfile, xml.etree.ElementTree as ET
import numpy as np

BASE = os.path.expanduser("~/audit_C160")
manifest = json.load(open(os.path.join(BASE, "harvest_manifest.json")))
rec_map = {r["pmcid"]: r for grp in (manifest["arm1"], manifest["arm2"]) for recs in grp.values() for r in recs}

print("=== 1. PMC13500700 (BIT Shoujun Zheng) FULL EVIDENCE ===")
r = rec_map["PMC13500700"]
print(f"DOI: {r['doi']} | PMID: {r['pmid']} | Title: {r['title']}")
tree = ET.parse(r["xml_path"])
root = tree.getroot()
# Print Figure 1 caption
for fig in root.findall(".//fig"):
    lbl = "".join(fig.find("label").itertext()).strip() if fig.find("label") is not None else ""
    if "1" == lbl.replace("Fig.", "").replace("Figure", "").strip():
        cap = re.sub(r"\s+", " ", "".join(fig.find("caption").itertext())).strip() if fig.find("caption") is not None else ""
        print(f"FIG 1 CAPTION: {cap[:1200]}")

# Check core.xml & ratio stats across all rows of Fig.1f&g-SHG spectra
pdir = os.path.join(BASE, "unpacked", f"{r['hub_id']}_PMC13500700")
for root_d, _, fs in os.walk(pdir):
    for fn in sorted(fs):
        if fn == "Figure_1.xlsx":
            fp = os.path.join(root_d, fn)
            with zipfile.ZipFile(fp) as zf:
                if "docProps/core.xml" in zf.namelist():
                    c = re.sub(r"<[^>]+>", " ", zf.read("docProps/core.xml").decode("utf-8","ignore"))
                    print("core.xml:", re.sub(r"\s+", " ", c).strip())
                # Count exact zero-formula cells in Fig.1f&g-SHG spectra
                sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                ss = ["".join(si.itertext()).strip() for si in sr]
                wr = ET.fromstring(zf.read("xl/workbook.xml"))
                rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                rmap = {rel.get("Id",""): rel.get("Target","").lstrip("/") for rel in rr}
                for sh in wr.iter():
                    if (sh.tag.endswith("}sheet") or sh.tag == "sheet") and "1f&g" in sh.get("name",""):
                        rid = next((v for k,v in sh.attrib.items() if k.endswith("id")), "")
                        tgt = rmap.get(rid,"")
                        if not tgt.startswith("xl/"): tgt = "xl/" + tgt
                        sroot = ET.fromstring(zf.read(tgt))
                        fmls = 0
                        cols = {"E": {}, "F": {}, "G": {}, "H": {}, "I": {}}
                        for c_el in sroot.iter():
                            if not (c_el.tag.endswith("}c") or c_el.tag == "c"): continue
                            ref = c_el.get("r","")
                            m = re.match(r"([A-Z]+)(\d+)", ref)
                            if not m: continue
                            co, ri = m.group(1), int(m.group(2))
                            f_el = next((ch.text for ch in c_el if ch.tag.split("}")[-1]=="f" and ch.text), "")
                            v_el = next((ch.text for ch in c_el if ch.tag.split("}")[-1]=="v" and ch.text is not None), "")
                            if f_el: fmls += 1
                            if co in cols and ri >= 4:
                                try: cols[co][ri] = float(v_el)
                                except Exception: pass
                        print(f"Sheet '{sh.get('name')}': live_formulas={fmls}, row_counts={ {k:len(v) for k,v in cols.items()} }")
                        # Pairwise correlations on rows where both != 0
                        keys = ["E","F","G","H","I"]
                        for i in range(len(keys)):
                            for j in range(i+1, len(keys)):
                                a, b = keys[i], keys[j]
                                common = sorted(set(cols[a]) & set(cols[b]))
                                xa = np.array([cols[a][k] for k in common])
                                xb = np.array([cols[b][k] for k in common])
                                if len(xa) > 10:
                                    rv = np.corrcoef(xa, xb)[0,1]
                                    if abs(rv) > 0.99 or (a=="H" and b=="I"):
                                        print(f"  PAIR {a} vs {b}: n={len(xa)} r={rv:.10f}")
                        # Check pre-peak noise floor rows 4..200 for H vs I
                        noise_h = [cols["H"][k] for k in range(4, 200) if k in cols["H"] and abs(cols["H"][k]) > 1e-6]
                        noise_i = [cols["I"][k] for k in range(4, 200) if k in cols["H"] and k in cols["I"] and abs(cols["H"][k]) > 1e-6]
                        if noise_h:
                            rn = np.corrcoef(noise_h, noise_i)[0,1]
                            rats = np.array(noise_i)/np.array(noise_h)
                            print(f"  NOISE FLOOR (R4..R199, n={len(noise_h)}): r={rn:.10f}, ratio mean={rats.mean():.8f}, std={rats.std():.2e}")

print("\n=== 2. PMC13153273 (HFUT Lei Zheng) Fig.S19 FULL CHECK ===")
r2 = rec_map["PMC13153273"]
for wp in r2["sup_downloaded"]:
    if wp.endswith(".xlsx"):
        with zipfile.ZipFile(wp) as zf:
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
                        if ri > 15: continue
                        ct = c_el.get("t","")
                        v_el = next((ch.text for ch in c_el if ch.tag.split("}")[-1]=="v" and ch.text is not None), "")
                        val = ss[int(v_el)] if (ct=="s" and v_el.isdigit() and int(v_el)<len(ss)) else v_el
                        rows.setdefault(ri, {})[co] = val[:12]
                    for ri in sorted(rows)[:8]:
                        print(f"  R{ri}: {rows[ri]}")

print("\n=== 3. LIVE PUBMED & CROSSREF RETRACTION / ERRATA CHECK ===")
CHECK_IDS = ["PMC13500700", "PMC6521490", "PMC7071687", "PMC7881658", "PMC8024739", "PMC8586678", "PMC9178847", "PMC9569201"]
for pid in CHECK_IDS:
    rec = rec_map.get(pid)
    if not rec: continue
    doi = rec["doi"]
    pmid = rec["pmid"]
    cr_status = "OK"
    if doi:
        try:
            url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
            req = urllib.request.Request(url, headers={"User-Agent": "ScientificIntegrityAudit/2.0 (mailto:audit@example.org)"})
            with urllib.request.urlopen(req, timeout=12) as resp:
                msg = json.loads(resp.read().decode("utf-8","ignore")).get("message", {})
                upd = msg.get("updated-by") or []
                rel = msg.get("relation") or {}
                cr_status = f"updated_by={len(upd)} ({[u.get('type') for u in upd]}) rel={list(rel.keys())}"
        except Exception as e:
            cr_status = f"ERR:{e}"
    print(f"  {pid} | PMID={pmid} | DOI={doi} | {cr_status}")
