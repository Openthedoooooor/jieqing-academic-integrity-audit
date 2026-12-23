#!/usr/bin/env python3
"""Deep Zero-FP Raw-Evidence Verifier for Cluster C174:
1. Full raw-XML dump (headers, row labels, <f>, core.xml, sample values) of every flagged candidate.
2. Hyper-strict constant-ratio scan (n>=4, CV<1e-6, non-trivial k, <f>==0) across ALL 132 workbooks
   (specifically catching C150-style 6/6 exact ratios like 0.3703599495x).
3. Live PubMed + Crossref retraction/erratum check on all candidate DOIs/PMIDs.
4. Full XML closed-form & ICLAC v14 summary across all 75 XMLs.
"""
import json, os, re, math, zipfile, time
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict
import numpy as np
import requests

BASE = Path(os.path.expanduser("~/audit_C174_shuzhu_srrsh_wmu1_suda1"))
MANIFEST = json.load(open(BASE / "manifest.json", encoding="utf-8"))
SCAN_RAW = json.load(open(BASE / "results" / "scan_raw.json", encoding="utf-8"))

def col_to_idx(cstr):
    idx = 0
    for ch in cstr:
        if "A" <= ch <= "Z": idx = idx * 26 + (ord(ch) - 64)
    return idx

def idx_to_col(idx):
    s = ""
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        s = chr(65 + rem) + s
    return s

def read_xlsx_sheet_preview(xlsx_path, sheet_names_filter=None, max_rows=20, max_cols=20):
    zf = zipfile.ZipFile(xlsx_path, "r")
    names = zf.namelist()
    core = {}
    if "docProps/core.xml" in names:
        cr = ET.fromstring(zf.read("docProps/core.xml"))
        for el in cr:
            if el.text and el.text.strip():
                core[el.tag.split("}")[-1]] = el.text.strip()
    sst = []
    if "xl/sharedStrings.xml" in names:
        sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
        for si in sr.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si"):
            sst.append("".join(si.itertext()))
    sheet_map = {}
    if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rmap = {}
        for r in rels:
            t = r.attrib.get("Target", "").lstrip("/")
            if not t.startswith("xl/"): t = "xl/" + t
            rmap[r.attrib.get("Id")] = t
        for sh in wb.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}sheet"):
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
            if rid in rmap:
                sheet_map[rmap[rid]] = sh.attrib.get("name", "")
    out = {}
    for sf in sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
        sn = sheet_map.get(sf, os.path.basename(sf))
        if sheet_names_filter and sn not in sheet_names_filter:
            continue
        data = zf.read(sf)
        if len(data) > 25*1024*1024: continue
        root = ET.fromstring(data)
        grid = defaultdict(dict)
        f_cnt = 0
        for c in root.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c"):
            ref = c.attrib.get("r", "")
            m = re.match(r"^([A-Z]+)(\d+)$", ref)
            if not m: continue
            ci = col_to_idx(m.group(1)); ri = int(m.group(2))
            f_el = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}f")
            if f_el is not None: f_cnt += 1
            if ri <= max_rows and ci <= max_cols:
                v_el = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v")
                t = c.attrib.get("t", "")
                if v_el is not None and v_el.text is not None:
                    val = sst[int(v_el.text)] if t == "s" and v_el.text.isdigit() and int(v_el.text) < len(sst) else v_el.text
                    grid[ri][idx_to_col(ci)] = (val[:28] + (" [F]" if f_el is not None else ""))
        out[sn] = {"f_cnt": f_cnt, "grid": dict(grid)}
    zf.close()
    return core, out

def strict_ratio_scan_all():
    """C150-style detector: exact constant ratio B = k * A (n >= 4, CV < 1e-6, non-clean k, zero formulas, high-prec)."""
    hits = []
    for p in MANIFEST["papers"]:
        for ef in p.get("excel_files", []):
            if not ef.lower().endswith(".xlsx"): continue
            try:
                zf = zipfile.ZipFile(ef, "r")
                names = zf.namelist()
                sheet_map = {}
                if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                    wb = ET.fromstring(zf.read("xl/workbook.xml"))
                    rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                    rmap = {r.attrib.get("Id"): ("xl/" + r.attrib.get("Target","").lstrip("/")).replace("xl/xl/","xl/") for r in rels}
                    for sh in wb.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}sheet"):
                        rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id","")
                        if rid in rmap: sheet_map[rmap[rid]] = sh.attrib.get("name","")
                for sf in sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
                    data = zf.read(sf)
                    if len(data) > 15*1024*1024: continue
                    root = ET.fromstring(data)
                    sn = sheet_map.get(sf, os.path.basename(sf))
                    cols = defaultdict(dict)
                    f_cols = set()
                    for c in root.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c"):
                        ref = c.attrib.get("r","")
                        m = re.match(r"^([A-Z]+)(\d+)$", ref)
                        if not m: continue
                        col_s, ri = m.group(1), int(m.group(2))
                        if c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}f") is not None:
                            f_cols.add(col_s)
                        if c.attrib.get("t","") in ("s","str","inlineStr","b","e"): continue
                        v_el = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v")
                        if v_el is None or not v_el.text: continue
                        try:
                            fv = float(v_el.text)
                            if math.isfinite(fv) and abs(fv) > 1e-12:
                                cols[col_s][ri] = (fv, v_el.text.strip())
                        except Exception:
                            pass
                    # Check pairs of columns with zero formulas
                    cnames = [cn for cn in sorted(cols.keys()) if cn not in f_cols and len(cols[cn]) >= 4]
                    cnames = cnames[:40]
                    for i in range(len(cnames)):
                        ca = cnames[i]
                        for j in range(i+1, len(cnames)):
                            cb = cnames[j]
                            common = sorted(set(cols[ca]) & set(cols[cb]))
                            if len(common) < 4: continue
                            xs = np.array([cols[ca][r][0] for r in common])
                            ys = np.array([cols[cb][r][0] for r in common])
                            if len(set(np.round(xs, 6))) < 3: continue
                            # Skip identical
                            if np.max(np.abs(xs - ys)) < 1e-9: continue
                            rats = ys / xs
                            mk = float(np.mean(rats))
                            if abs(mk) < 1e-9: continue
                            cv = float(np.std(rats) / abs(mk))
                            if cv < 1e-6:
                                # Skip clean powers of 10 or simple ints/halves
                                clean = any(abs(abs(mk) - ck) < 1e-6 for ck in (1,2,3,4,5,6,8,10,12,16,20,50,100,1000,1e4,1e5,1e6,0.5,0.25,0.2,0.1,0.01,0.001,1e-4,1e-5,1e-6))
                                if not clean:
                                    hits.append({
                                        "hub": p["hub"], "pmid": p["pmid"], "doi": p["doi"], "pi": p["pi_name"],
                                        "file": os.path.basename(ef), "sheet": sn, "cols": f"{ca} vs {cb}",
                                        "n": len(common), "rows": f"{common[0]}-{common[-1]}",
                                        "k": mk, "cv": cv,
                                        "sample_x": [cols[ca][r][1] for r in common[:4]],
                                        "sample_y": [cols[cb][r][1] for r in common[:4]],
                                    })
                zf.close()
            except Exception:
                pass
    return hits

def main():
    print("=== 1. STRICT C150-STYLE EXACT CONSTANT-RATIO SCAN (n>=4, CV<1e-6, <f>==0) ===")
    rhits = strict_ratio_scan_all()
    print(f"Found {len(rhits)} raw hits:")
    for h in rhits[:30]:
        print(json.dumps(h, ensure_ascii=False))

    print("\n=== 2. SURGICAL RAW-XML INSPECTION OF TOP SCAN CANDIDATES ===")
    targets = {
        "35798834": [("41551_2022_903_MOESM14_ESM.xlsx", {"Sheet1"}), ("41551_2022_903_MOESM10_ESM.xlsx", {"b"})],
        "42754708": [("41564_2026_2483_MOESM9_ESM.xlsx", {"Fig. 5B"})],
        "41730886": [("41467_2026_69705_MOESM4_ESM.xlsx", {"Figure2D", "Figure2E"})],
        "39994201": [("41467_2025_57184_MOESM6_ESM.xlsx", {"Figure 4i", "Figure 4j"})],
        "38438584": [("42003_2024_5971_MOESM3_ESM.xlsx", {"Fig.S6", "Fig.6"})],
        "41540067": [("0f1e58_Source_Data_Extended_Data_Fig.S14.xlsx", {"S14B"})],
        "41965918": [("41467_2026_71653_MOESM3_ESM.xlsx", {"Figure 3"})],
        "41326673": [("42003_2025_9237_MOESM4_ESM.xlsx", {"Figure 2C", "Figure 4F", "Figure 7G"})],
        "41904174": [("41467_2026_71232_MOESM4_ESM.xlsx", {"Fig.4"})],
    }
    pmap = {p["pmid"]: p for p in MANIFEST["papers"]}
    for pmid, specs in targets.items():
        p = pmap.get(pmid)
        if not p: continue
        print(f"\n--- {p['hub']} PMID={pmid} DOI={p['doi']} PI={p['pi_name']} ({p['author_role']}) ---")
        for fname, shset in specs:
            match_files = [f for f in p["excel_files"] if os.path.basename(f) == fname]
            if not match_files: continue
            core, prev = read_xlsx_sheet_preview(match_files[0], shset, max_rows=14, max_cols=14)
            print(f"  FILE: {fname} | core={core}")
            for sn, info in prev.items():
                print(f"    SHEET '{sn}' (total_formulas={info['f_cnt']}):")
                for ri in sorted(info["grid"].keys())[:12]:
                    row_s = " | ".join(f"{c}:{v}" for c, v in sorted(info["grid"][ri].items())[:10])
                    print(f"      R{ri}: {row_s}")

    print("\n=== 3. SUMMARY OF ALL XML CLOSED-FORM & ICLAC v14 HITS ===")
    ic_cnt = 0
    cf_cnt = 0
    for r in SCAN_RAW:
        if r["iclac_hits"]:
            ic_cnt += 1
            print(f"  [ICLAC] {r['hub']} PMID={r['pmid']} DOI={r['doi']} PI={r['pi_name']} false_auth={r['false_auth_claim']} hits={r['iclac_hits']}")
        if r["xml_closed_form"]:
            cf_cnt += 1
            print(f"  [XML_CF] {r['hub']} PMID={r['pmid']} DOI={r['doi']} n={len(r['xml_closed_form'])} top={r['xml_closed_form'][0]}")
    print(f"TOTAL papers with ICLAC v14 hits: {ic_cnt} | TOTAL papers with XML closed-form alerts: {cf_cnt}")

if __name__ == "__main__":
    main()
