import re, zipfile, json
from collections import Counter, defaultdict
from pathlib import Path
import xml.etree.ElementTree as ET
import urllib.request

BASE = Path.home() / "audit_C158"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}

def read_all_sheets_numeric(xlsx_path):
    sheets = []
    with zipfile.ZipFile(xlsx_path) as z:
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            ss = ["".join(si.itertext()) for si in root]
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rm = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}
        cfiles = [n for n in z.namelist() if "comment" in n.lower() and n.endswith(".xml")]
        core = ""
        if "docProps/core.xml" in z.namelist():
            core = re.sub(r"<[^>]+>", " ", z.read("docProps/core.xml").decode("utf-8", "replace")).strip()
        for sh in wb.findall(".//m:sheet", NS):
            name = sh.attrib.get("name", "")
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
            tgt = rm.get(rid, "").lstrip("/")
            if not tgt.startswith("xl/"): tgt = "xl/" + tgt
            if tgt not in z.namelist(): continue
            sroot = ET.fromstring(z.read(tgt))
            cols = defaultdict(list)  # col -> list of (row, float_val, raw_str, has_f)
            headers = {}
            n_f = 0
            for c in sroot.findall(".//m:sheetData/m:row/m:c", NS):
                ref = c.attrib.get("r", "")
                m = re.match(r"([A-Z]+)(\d+)", ref)
                if not m: continue
                col, rn = m.group(1), int(m.group(2))
                f_el = c.find("m:f", NS)
                has_f = f_el is not None
                if has_f: n_f += 1
                v_el = c.find("m:v", NS)
                if v_el is None or v_el.text is None: continue
                t = c.attrib.get("t", "")
                if t == "s":
                    sval = ss[int(v_el.text)] if int(v_el.text) < len(ss) else ""
                    if rn <= 3 and sval: headers[col] = headers.get(col, "") + " " + sval.strip()
                else:
                    try:
                        fv = float(v_el.text)
                        if rn <= 2 and fv == int(fv): pass
                        cols[col].append((rn, fv, v_el.text, has_f))
                    except ValueError:
                        pass
            sheets.append({"name": name, "cols": cols, "headers": headers, "n_f": n_f})
    return sheets, core, cfiles

def deep_scan_hu():
    p = list(BASE.rglob("41467_2025_64652_MOESM4_ESM.xlsx"))[0]
    sheets, core, cfiles = read_all_sheets_numeric(p)
    print(f"=== QINGXUN HU* DEEP SCAN: {p.name} ===")
    print(f"  Sheets: {len(sheets)} | Comments: {cfiles} | Core: {core[:200]}")

    # 1. Exact within-column contiguous duplicate blocks (>=4 floats, >=4dp)
    print("\n--- [1] WITHIN-COLUMN CONTIGUOUS DUPLICATE BLOCKS (>=4 high-dp floats) ---")
    for sh in sheets:
        for col, vals in sh["cols"].items():
            # skip obvious time/x axes
            hdr = sh["headers"].get(col, "").strip()
            if any(k in hdr.lower() for k in ("time", "min", "sec", "wavelength", "nm", "x", "position", "distance")):
                continue
            hi = [(rn, round(v, 6), hf) for rn, v, rs, hf in vals if abs(v - round(v, 3)) > 1e-6]
            if len(hi) < 8: continue
            seq_map = defaultdict(list)
            for i in range(len(hi) - 3):
                tup = tuple(x[1] for x in hi[i:i+4])
                if len(set(tup)) >= 3:
                    seq_map[tup].append(hi[i][0])
            reported = set()
            for tup, rows in seq_map.items():
                if len(rows) >= 2 and (rows[0], rows[1]) not in reported:
                    # make sure non-overlapping
                    if abs(rows[-1] - rows[0]) >= 4:
                        reported.add((rows[0], rows[1]))
                        print(f"  [{sh['name']}] col {col} ({hdr[:35]}) f={sh['n_f']}: rows {rows} -> {tup}")

    # 2. Check exact value duplicates in Figure s2l col C (full breakdown)
    for sh in sheets:
        if "s2l" in sh["name"].lower():
            print(f"\n--- [2] FULL DUPLICATE AUDIT OF {sh['name']} ---")
            for col in sorted(sh["cols"]):
                vals = sh["cols"][col]
                hdr = sh["headers"].get(col, "").strip()
                cmap = defaultdict(list)
                for rn, fv, rs, hf in vals:
                    cmap[round(fv, 6)].append(rn)
                dups = [(v, rs) for v, rs in cmap.items() if len(rs) >= 2]
                dups.sort(key=lambda x: x[1][0])
                print(f"  Col {col} ({hdr}): total={len(vals)}, duplicated_distinct={len(dups)}, duplicated_cells={sum(len(r) for _,r in dups)}")
                for v, rs in dups[:20]:
                    print(f"    val={v:.6f} at rows {rs}")

    # 3. Cross-column exact constant-offset shift within each sheet (Δ = c != 0 exact to 1e-5, >=5 high-dp pairs)
    print("\n--- [3] CONSTANT-OFFSET SHIFTS (Δ = const != 0 across >=5 high-dp rows) ---")
    for sh in sheets:
        col_items = list(sh["cols"].items())
        for i in range(len(col_items)):
            c1, v1 = col_items[i]
            h1 = sh["headers"].get(c1, "").strip()
            if any(k in h1.lower() for k in ("time", "min", "sec", "wavelength", "nm")): continue
            m1 = {rn: fv for rn, fv, rs, hf in v1 if abs(fv - round(fv, 3)) > 1e-6}
            if len(m1) < 5: continue
            for j in range(i + 1, len(col_items)):
                c2, v2 = col_items[j]
                h2 = sh["headers"].get(c2, "").strip()
                if any(k in h2.lower() for k in ("time", "min", "sec", "wavelength", "nm")): continue
                m2 = {rn: fv for rn, fv, rs, hf in v2 if abs(fv - round(fv, 3)) > 1e-6}
                if len(m2) < 5: continue
                common = sorted(set(m1) & set(m2))
                if len(common) < 5: continue
                diffs = Counter(round(m2[r] - m1[r], 5) for r in common)
                top_d, top_n = diffs.most_common(1)[0]
                if top_n >= 5 and top_d != 0:
                    print(f"  [{sh['name']}] {c1}({h1[:20]}) vs {c2}({h2[:20]}): Δ={top_d:+.5f} in {top_n}/{len(common)} rows (f={sh['n_f']})")

    # 4. Also check live PubMed esummary for 41184229
    print("\n--- [4] LIVE PUBMED ESUMMARY CHECK FOR PMID 41184229 ---")
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=41184229&retmode=json"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ScientificIntegrityAudit/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            d = json.loads(resp.read().decode("utf-8"))
            rec = d["result"]["41184229"]
            print(f"  pubtypes={rec.get('pubtype')} | history_flags={rec.get('recordstatus')} | title={rec.get('title','')[:90]}")
            print(f"  source={rec.get('source')} | pubdate={rec.get('pubdate')} | elocationid={rec.get('elocationid')}")
    except Exception as e:
        print(f"  esummary err: {e}")

def quick_check_4_timeouts():
    print("\n=== QUICK HIGH-PRECISION CLONE CHECK ON 4 TIMED-OUT WORKBOOKS ===")
    for name in ["41467_2026_71734_MOESM3_ESM.xlsx", "41467_2025_62803_MOESM20_ESM.xlsx", "41467_2025_58025_MOESM3_ESM.xlsx", "42003_2025_7538_MOESM4_ESM.xlsx"]:
        hits = list(BASE.rglob(name))
        if not hits: continue
        p = hits[0]
        sheets, core, cfiles = read_all_sheets_numeric(p)
        hits_found = 0
        # Look for exact 5-dp+ constant-offset shifts or >=5 contiguous non-axis duplicates
        for sh in sheets:
            col_items = list(sh["cols"].items())
            for i in range(len(col_items)):
                c1, v1 = col_items[i]
                h1 = sh["headers"].get(c1, "").strip().lower()
                if any(k in h1 for k in ("time", "min", "sec", "wavelength", "nm", "x", "position", "distance", "2θ", "theta", "freq", "hz", "ppm", "mass", "m/z", "retention", "voltage", "potential")):
                    continue
                m1 = {rn: fv for rn, fv, rs, hf in v1 if abs(fv - round(fv, 4)) > 1e-7}
                if len(m1) < 6: continue
                for j in range(i + 1, len(col_items)):
                    c2, v2 = col_items[j]
                    h2 = sh["headers"].get(c2, "").strip().lower()
                    if any(k in h2 for k in ("time", "min", "sec", "wavelength", "nm", "x", "position", "distance", "2θ", "theta", "freq", "hz", "ppm", "mass", "m/z", "retention", "voltage", "potential")):
                        continue
                    m2 = {rn: fv for rn, fv, rs, hf in v2 if abs(fv - round(fv, 4)) > 1e-7}
                    common = sorted(set(m1) & set(m2))
                    if len(common) < 6: continue
                    # check constant non-zero shift
                    diffs = Counter(round(m2[r] - m1[r], 5) for r in common)
                    top_d, top_n = diffs.most_common(1)[0]
                    if top_n >= 6 and top_d != 0:
                        print(f"  [TIMEOUT-SHIFT] {name} :: {sh['name']} {c1} vs {c2}: Δ={top_d:+.5f} ({top_n}/{len(common)})")
                        hits_found += 1
                    elif top_n >= 6 and top_d == 0:
                        # exact clone
                        vals_sample = [m1[r] for r in common[:4]]
                        if len(set(vals_sample)) >= 3:
                            print(f"  [TIMEOUT-CLONE] {name} :: {sh['name']} {c1}({h1[:15]}) == {c2}({h2[:15]}): {top_n}/{len(common)} exact (e.g. {vals_sample[:3]})")
                            hits_found += 1
        print(f"  -> {name}: {len(sheets)} sheets checked, {hits_found} raw alerts")

if __name__ == "__main__":
    deep_scan_hu()
    quick_check_4_timeouts()
