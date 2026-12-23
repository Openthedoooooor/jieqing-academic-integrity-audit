#!/usr/bin/env python3
"""
ADV-4 Step 3: Surgical Cell-by-Cell Hostile Verification of ALL 28 Main-Journal Nature L1 Papers.
Directly reads raw OOXML XMLs (sheet*.xml, sharedStrings.xml, workbook.xml, docProps/core.xml) on R2
to verify:
  - Exact workbook_total_formulas vs target_sheet_formulas vs target_range_formulas
  - Verbatim row/column headers alongside exact cell coordinates
  - Exact raw XML numeric strings & formula strings
  - Full text of all 5 live Author Corrections from Nature/PubMed
  - File inventory check (including .xls, .zip, etc.) for every paper
"""
import json, math, re, urllib.request, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path.home() / "adv4_nature28"
DL = BASE / "downloads"
UA = "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"
M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

def col_to_idx(s):
    v = 0
    for ch in s:
        if ch.isalpha():
            v = v * 26 + (ord(ch.upper()) - ord('A') + 1)
    return v

def split_ref(ref):
    m = re.match(r"([A-Za-z]+)(\d+)", ref)
    return (col_to_idx(m.group(1)), int(m.group(2))) if m else (0, 0)

def idx_to_col(n):
    s = ""
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

def load_wb(path):
    """Returns dict: {sheet_name: {'cells': {(col,row): (raw, fval, f_txt, sval)}, 'formula_count': int}} and core dict."""
    out = {}
    core = {}
    with zipfile.ZipFile(path, "r") as zf:
        if "docProps/core.xml" in zf.namelist():
            cr = ET.fromstring(zf.read("docProps/core.xml"))
            for el in cr:
                if el.text and el.text.strip():
                    core[el.tag.split("}")[-1]] = el.text.strip()
        ss = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sr.findall(f"{M}si"):
                ss.append("".join(si.itertext()))
        rels = {}
        rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        for rel in rr:
            rid = rel.attrib.get("Id")
            tgt = rel.attrib.get("Target", "").lstrip("/")
            if tgt and not tgt.startswith("xl/"):
                tgt = "xl/" + tgt
            if rid:
                rels[rid] = tgt
        wr = ET.fromstring(zf.read("xl/workbook.xml"))
        for sh in wr.findall(f".//{M}sheet"):
            name = sh.attrib.get("name", "")
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
            tgt = rels.get(rid, "")
            if tgt not in zf.namelist():
                continue
            data = zf.read(tgt)
            if len(data) > 50_000_000:
                out[name] = {"cells": {}, "formula_count": -1, "note": "too_large"}
                continue
            root = ET.fromstring(data)
            sd = root.find(f"{M}sheetData")
            cells = {}
            fc = 0
            if sd is not None:
                for row_el in sd:
                    for c in row_el:
                        ref = c.attrib.get("r", "")
                        col, rnum = split_ref(ref)
                        if not col or not rnum:
                            continue
                        t = c.attrib.get("t", "")
                        fe = c.find(f"{M}f")
                        ve = c.find(f"{M}v")
                        ie = c.find(f"{M}is")
                        ft = (fe.text or "") if fe is not None else None
                        if fe is not None:
                            fc += 1
                            if ft == "":
                                ft = "<shared_f>"
                        raw = ve.text if (ve is not None and ve.text is not None) else None
                        fv = None
                        sv = None
                        if t == "s" and raw is not None:
                            try: sv = ss[int(raw)]
                            except: sv = raw
                        elif t == "inlineStr" and ie is not None:
                            sv = "".join(ie.itertext())
                        elif t == "str":
                            sv = raw
                        elif raw is not None:
                            try: fv = float(raw)
                            except: sv = raw
                        cells[(col, rnum)] = (raw, fv, ft, sv)
            out[name] = {"cells": cells, "formula_count": fc}
    return out, core

def find_file(idx_dir, substr):
    for p in sorted(idx_dir.rglob("*.xlsx")):
        if substr.lower() in p.name.lower():
            return p
    return None

def get_val(cells, col_s, row):
    c = cells.get((col_to_idx(col_s), row))
    if not c: return None
    return c

def dump_range(cells, c1, c2, r1, r2):
    rows = []
    for r in range(r1, r2 + 1):
        vals = []
        for ci in range(col_to_idx(c1), col_to_idx(c2) + 1):
            cell = cells.get((ci, r))
            if not cell:
                vals.append("")
            else:
                raw, fv, ft, sv = cell
                if ft:
                    vals.append(f"{raw}[f={ft}]")
                elif sv is not None:
                    vals.append(str(sv)[:35])
                else:
                    vals.append(str(raw) if raw is not None else "")
        rows.append((r, vals))
    return rows

def fetch_correction_text(doi):
    url = f"https://www.nature.com/articles/{doi.split('/')[-1]}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="replace")
        # Extract article body text loosely
        m = re.search(r'<div[^>]*class="[^"]*c-article-body[^"]*"[^>]*>(.*?)</div>', html, re.S)
        if m:
            txt = re.sub(r"<[^>]+>", " ", m.group(1))
            return re.sub(r"\s+", " ", txt).strip()[:1500]
        m2 = re.search(r'<meta[^>]*name="dc\.description"[^>]*content="([^"]+)"', html)
        if m2:
            return m2.group(1)[:1000]
        # fallback: paragraph after Correction
        txt = re.sub(r"<(script|style).*?</\1>", " ", html, flags=re.S)
        txt = re.sub(r"<[^>]+>", " ", txt)
        txt = re.sub(r"\s+", " ", txt)
        pos = txt.lower().find("correction to:")
        if pos >= 0:
            return txt[pos:pos+1500]
        return txt[:800]
    except Exception as e:
        return f"ERR:{e}"

def main():
    report = {"corrections": {}, "file_inventory": {}, "papers": {}}

    # 1. Fetch ALL 5 live Author Corrections
    corrs = {
        "01": "10.1038/s41586-026-10700-7",
        "04": "10.1038/s41586-026-10945-2",
        "07": "10.1038/s41586-025-08714-8",
        "08": "10.1038/s41586-025-08693-w",
        "24": "10.1038/s41586-021-03384-8",
    }
    print("=== LIVE AUTHOR CORRECTIONS ===")
    for k, cdoi in corrs.items():
        txt = fetch_correction_text(cdoi)
        report["corrections"][k] = {"doi": cdoi, "text": txt}
        print(f"[CORR {k}] {cdoi}: {txt[:500]}\n")

    # 2. File inventory check
    for d in sorted(DL.iterdir()):
        if d.is_dir():
            files = [str(p.relative_to(d)) for p in sorted(d.rglob("*")) if p.is_file()]
            report["file_inventory"][d.name] = files

    def wb_summary(wb):
        return {
            "workbook_total_formulas": sum(max(0, v["formula_count"]) for v in wb.values()),
            "sheets": {k: v["formula_count"] for k, v in wb.items()},
        }

    # --- PAPER #01: 41339550 (MOESM38 Extended Data Fig. 2j) ---
    try:
        p = find_file(DL / "01_41339550", "MOESM38")
        wb, core = load_wb(p)
        sn = list(wb.keys())[0]
        # Find sheet matching 2j
        for k in wb:
            if "2j" in k.lower() or "2" in k.lower():
                sn = k; break
        cells = wb[sn]["cells"]
        hdrs = dump_range(cells, "A", "K", 1, 5)
        rows_itga = []
        for r in range(1, 30):
            lab = cells.get((1, r))
            if lab and lab[3] and any(g in str(lab[3]).upper() for g in ("ITGA", "GATA", "TBX", "SOX", "MIXL", "CDX", "NANOG", "POU", "MESP", "BMP")):
                rows_itga.append((r, lab[3], [cells.get((ci, r), (None,))[0] for ci in range(2, 10)]))
        report["papers"]["01"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sheet_formulas": wb[sn]["formula_count"], "hdrs": hdrs, "genes_sample": rows_itga[:12]}
        print("[#01] MOESM38:", p.name, "wb_f=", wb_summary(wb)["workbook_total_formulas"], "sheet=", sn, "sh_f=", wb[sn]["formula_count"])
        print("  hdrs:", hdrs[:3])
        for g in rows_itga[:6]: print(" ", g)
    except Exception as e:
        report["papers"]["01"] = {"err": str(e)}
        print("[#01] ERR:", e)

    # --- PAPER #02: 41781621 (MOESM21 ExFig8l H14:K26) ---
    try:
        p = find_file(DL / "02_41781621", "MOESM21")
        wb, core = load_wb(p)
        sn = [k for k in wb if "8l" in k.lower() or "8" in k.lower()][0]
        cells = wb[sn]["cells"]
        hdrs = dump_range(cells, "A", "L", 1, 5)
        target = dump_range(cells, "A", "K", 12, 27)
        target_f = sum(1 for r in range(14, 27) for ci in range(8, 12) if (cells.get((ci, r)) or (None,None,None))[2])
        report["papers"]["02"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "target_range_formulas": target_f, "hdrs": hdrs, "target": target}
        print(f"[#02] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']} tgt_f={target_f}")
        print("  hdrs:", hdrs[:3])
        for row in target:
            if row[0] in (14,17,18,20,21,22,26): print(" ", row)
    except Exception as e:
        report["papers"]["02"] = {"err": str(e)}; print("[#02] ERR:", e)

    # --- PAPER #03: 41951742 (MOESM5 Extended data Figure 6 R106:R111) ---
    try:
        p = find_file(DL / "03_41951742", "MOESM5")
        wb, core = load_wb(p)
        sn = [k for k in wb if "6" in k][0]
        cells = wb[sn]["cells"]
        rows = dump_range(cells, "A", "J", 104, 113)
        # Check exact affine regression IL-10 vs IL-4
        hdrs_all = dump_range(cells, "A", "U", 104, 105)
        cyt_rows = {}
        for r in range(106, 112):
            lab = cells.get((1, r), (None,None,None,None))[3]
            vals = [cells.get((ci, r), (None,None,None,None))[1] for ci in range(2, 22)]
            cyt_rows[f"R{r}:{lab}"] = vals
        target_f = sum(1 for r in range(106, 112) for ci in range(2, 22) if (cells.get((ci, r)) or (None,None,None))[2])
        report["papers"]["03"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "target_range_formulas": target_f, "hdrs": hdrs_all, "cyt_rows": cyt_rows}
        print(f"[#03] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']} tgt_f={target_f}")
        for k, v in cyt_rows.items(): print(" ", k, v[:6])
    except Exception as e:
        report["papers"]["03"] = {"err": str(e)}; print("[#03] ERR:", e)

    # --- PAPER #04: 41951741 (MOESM16 Fig.4c/4d, MOESM17 Fig.5i, MOESM24 ED Fig.8e/8f) ---
    try:
        p16 = find_file(DL / "04_41951741", "MOESM16")
        p17 = find_file(DL / "04_41951741", "MOESM17")
        p24 = find_file(DL / "04_41951741", "MOESM24")
        wb16, c16 = load_wb(p16)
        sn4c = [k for k in wb16 if "4c" in k.lower()][0]
        cells4c = wb16[sn4c]["cells"]
        d1 = [cells4c.get((4, r), (None,))[1] for r in range(183, 198)]
        d2 = [cells4c.get((4, r), (None,))[1] for r in range(243, 258)]
        n1 = [cells4c.get((14, r), (None,))[1] for r in range(183, 198)]
        n2 = [cells4c.get((14, r), (None,))[1] for r in range(243, 258)]
        match_d = sum(1 for a,b in zip(d1,d2) if a==b and a is not None)
        match_n = sum(1 for a,b in zip(n1,n2) if a==b and a is not None)
        hdr4c = dump_range(cells4c, "A", "P", 1, 3)
        lbl_183 = dump_range(cells4c, "A", "C", 183, 185)
        lbl_243 = dump_range(cells4c, "A", "C", 243, 245)
        wb17, _ = load_wb(p17) if p17 else ({}, {})
        wb24, _ = load_wb(p24) if p24 else ({}, {})
        report["papers"]["04"] = {
            "moesm16": {"file": p16.name, "core": c16, "wb": wb_summary(wb16), "sheet": sn4c, "sh_f": wb16[sn4c]["formula_count"], "hdr": hdr4c, "lbl_183": lbl_183, "lbl_243": lbl_243, "match_D183_D243": f"{match_d}/15", "match_N183_N243": f"{match_n}/15", "d1_sample": d1[:5], "d2_sample": d2[:5]},
            "moesm17_wb": wb_summary(wb17) if p17 else None,
            "moesm24_wb": wb_summary(wb24) if p24 else None,
        }
        print(f"[#04] {p16.name} wb_f={wb_summary(wb16)['workbook_total_formulas']} sheet={sn4c} sh_f={wb16[sn4c]['formula_count']} D183==D243={match_d}/15 N183==N243={match_n}/15")
        print("  hdr4c:", hdr4c[:2], "lbl_183:", lbl_183[0], "lbl_243:", lbl_243[0])
    except Exception as e:
        report["papers"]["04"] = {"err": str(e)}; print("[#04] ERR:", e)

    # --- PAPER #05: 42203875 (MOESM10 sheet 3k E24:E43 == F24:F43) ---
    try:
        p = find_file(DL / "05_42203875", "MOESM10")
        wb, core = load_wb(p)
        sn = [k for k in wb if "3k" in k.lower()][0]
        cells = wb[sn]["cells"]
        e_vals = [cells.get((5, r), (None,))[0] for r in range(24, 44)]
        f_vals = [cells.get((6, r), (None,))[0] for r in range(24, 44)]
        eq = sum(1 for a,b in zip(e_vals, f_vals) if a == b and a is not None)
        tgt_f = sum(1 for r in range(24, 44) for ci in (5,6) if (cells.get((ci, r)) or (None,None,None))[2])
        hdrs = dump_range(cells, "A", "H", 1, 5)
        hdrs2 = dump_range(cells, "A", "H", 22, 25)
        report["papers"]["05"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "tgt_f": tgt_f, "eq_E_F": f"{eq}/20", "hdrs": hdrs, "hdrs22": hdrs2, "e_sample": e_vals[:5], "f_sample": f_vals[:5]}
        print(f"[#05] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']} tgt_f={tgt_f} E24:43==F24:43={eq}/20")
        print("  hdrs22:", hdrs2[:3])
    except Exception as e:
        report["papers"]["05"] = {"err": str(e)}; print("[#05] ERR:", e)

    # --- PAPER #06: 42236938 (MOESM5 Extended Data Fig 2 AD4:AD9 == AE4:AE9) ---
    try:
        p = find_file(DL / "06_42236938", "MOESM5")
        wb, core = load_wb(p)
        sn = [k for k in wb if "fig 2" in k.lower() or "2" in k.lower()][0]
        cells = wb[sn]["cells"]
        ad = [cells.get((col_to_idx("AD"), r), (None,))[0] for r in range(4, 10)]
        ae = [cells.get((col_to_idx("AE"), r), (None,))[0] for r in range(4, 10)]
        eq = sum(1 for a,b in zip(ad, ae) if a == b and a is not None)
        tgt_f = sum(1 for r in range(4, 10) for ci in (col_to_idx("AD"), col_to_idx("AE")) if (cells.get((ci, r)) or (None,None,None))[2])
        hdrs = dump_range(cells, "AC", "AF", 1, 5)
        rhdrs = dump_range(cells, "A", "B", 4, 9)
        report["papers"]["06"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "tgt_f": tgt_f, "eq_AD_AE": f"{eq}/6", "hdrs": hdrs, "rhdrs": rhdrs, "ad": ad, "ae": ae}
        print(f"[#06] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']} tgt_f={tgt_f} AD4:9==AE4:9={eq}/6")
        print("  hdrs:", hdrs[:4], "rhdrs:", rhdrs)
    except Exception as e:
        report["papers"]["06"] = {"err": str(e)}; print("[#06] ERR:", e)

    # --- PAPER #07: 39633051 (MOESM11 Extended Data Fig.2c H8:H12==H30:H34 & H13:H17==H36:H40) ---
    try:
        p = find_file(DL / "07_39633051", "MOESM11")
        wb, core = load_wb(p)
        sn = [k for k in wb if "2c" in k.lower()][0]
        cells = wb[sn]["cells"]
        a = [cells.get((8, r), (None,))[0] for r in range(8, 13)]
        b = [cells.get((8, r), (None,))[0] for r in range(30, 35)]
        c_ = [cells.get((8, r), (None,))[0] for r in range(13, 18)]
        d_ = [cells.get((8, r), (None,))[0] for r in range(36, 41)]
        eq1 = sum(1 for x,y in zip(a,b) if x==y and x is not None)
        eq2 = sum(1 for x,y in zip(c_,d_) if x==y and x is not None)
        hdrs = dump_range(cells, "G", "I", 1, 5)
        report["papers"]["07"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "eq_H8_H30": f"{eq1}/5", "eq_H13_H36": f"{eq2}/5", "hdrs": hdrs, "h35": cells.get((8,35)), "a": a, "b": b}
        print(f"[#07] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']} eq1={eq1}/5 eq2={eq2}/5")
        print("  hdrs:", hdrs[:4], "H35:", cells.get((8,35)))
    except Exception as e:
        report["papers"]["07"] = {"err": str(e)}; print("[#07] ERR:", e)

    # --- PAPER #08: 39695227 (MOESM9 '3d male four limbs' vs '3d female four limbs') ---
    try:
        p = find_file(DL / "08_39695227", "MOESM9")
        wb, core = load_wb(p)
        m_sn = [k for k in wb if "male" in k.lower() and "four" in k.lower()][0]
        f_sn = [k for k in wb if "female" in k.lower() and "four" in k.lower()][0]
        mc = wb[m_sn]["cells"]; fc = wb[f_sn]["cells"]
        hdr_m = dump_range(mc, "A", "D", 1, 3)
        hdr_f = dump_range(fc, "A", "D", 1, 3)
        # Count matches in R42:R76 cols A,B
        mb = [mc.get((2, r), (None,))[1] for r in range(47, 59)]
        fset = {fc.get((ci, r), (None,))[1] for r in range(1, 100) for ci in (1, 2) if fc.get((ci, r), (None,))[1] is not None}
        mb_in_f = sum(1 for x in mb if x in fset)
        m_r42_76 = [mc.get((ci, r), (None,))[1] for r in range(42, 77) for ci in (1, 2) if mc.get((ci, r), (None,))[1] is not None]
        in_f = sum(1 for x in m_r42_76 if x in fset)
        report["papers"]["08"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "m_sn": m_sn, "f_sn": f_sn, "hdr_m": hdr_m, "hdr_f": hdr_f, "B47_58_in_female": f"{mb_in_f}/12", "R42_76_in_female": f"{in_f}/{len(m_r42_76)}", "mb_sample": mb[:6]}
        print(f"[#08] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} B47:58_in_f={mb_in_f}/12 R42:76_in_f={in_f}/{len(m_r42_76)}")
        print("  hdr_m:", hdr_m[:2], "hdr_f:", hdr_f[:2])
    except Exception as e:
        report["papers"]["08"] = {"err": str(e)}; print("[#08] ERR:", e)

    # --- PAPER #09: 39695235 (MOESM20 'ED 8a' R5, R8, R9 B:E vs F:I) ---
    try:
        p = find_file(DL / "09_39695235", "MOESM20")
        wb, core = load_wb(p)
        sn = [k for k in wb if "8a" in k.lower()][0]
        cells = wb[sn]["cells"]
        hdrs = dump_range(cells, "A", "I", 1, 5)
        r5 = dump_range(cells, "A", "I", 5, 5)
        r8 = dump_range(cells, "A", "I", 8, 9)
        eq_count = 0
        for r in (5, 8, 9):
            for off in range(4):
                v1 = cells.get((2 + off, r), (None,))[0]
                v2 = cells.get((6 + off, r), (None,))[0]
                if v1 == v2 and v1 is not None: eq_count += 1
        report["papers"]["09"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "eq_12": f"{eq_count}/12", "hdrs": hdrs, "r5": r5, "r8_9": r8}
        print(f"[#09] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} eq={eq_count}/12")
        print("  hdrs:", hdrs[:4])
    except Exception as e:
        report["papers"]["09"] = {"err": str(e)}; print("[#09] ERR:", e)

    # --- PAPER #10: 39939764 (MOESM12 S2F!P2:P21==V2:V21; S2E!V19:AE19==V20:AE20) ---
    try:
        p = find_file(DL / "10_39939764", "MOESM12")
        wb, core = load_wb(p)
        s2f = wb["S2F"]["cells"]; s2e = wb["S2E"]["cells"]
        pcol = [s2f.get((16, r), (None,))[0] for r in range(2, 22)]
        vcol = [s2f.get((22, r), (None,))[0] for r in range(2, 22)]
        eq_2f = sum(1 for a,b in zip(pcol, vcol) if a==b and a is not None)
        r19 = [s2e.get((ci, 19), (None,))[0] for ci in range(22, 32)]
        r20 = [s2e.get((ci, 20), (None,))[0] for ci in range(22, 32)]
        eq_2e = sum(1 for a,b in zip(r19, r20) if a==b and a is not None)
        hdr_2f_p = s2f.get((16, 1)); hdr_2f_v = s2f.get((22, 1))
        hdr_2e_19 = s2e.get((1, 19)); hdr_2e_20 = s2e.get((1, 20))
        report["papers"]["10"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "s2f_eq": f"{eq_2f}/20", "s2e_eq": f"{eq_2e}/10", "hdr_2f_P": hdr_2f_p, "hdr_2f_V": hdr_2f_v, "hdr_2e_19": hdr_2e_19, "hdr_2e_20": hdr_2e_20, "pcol_sample": pcol[:6], "r19_sample": r19[:6]}
        print(f"[#10] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} S2F_P==V={eq_2f}/20 S2E_R19==R20={eq_2e}/10 hdrP={hdr_2f_p} hdrV={hdr_2f_v}")
    except Exception as e:
        report["papers"]["10"] = {"err": str(e)}; print("[#10] ERR:", e)

    # --- PAPER #11: 40011786 (MOESM3 zip -> Supplementary_Table_4.xlsx CoTACIT Col K formula bug) ---
    try:
        p = find_file(DL / "11_40011786", "Table_4")
        if not p:
            p = find_file(DL / "11_40011786", "Table4")
        wb, core = load_wb(p)
        sn = [k for k in wb if "cotacit" in k.lower()][0]
        cells = wb[sn]["cells"]
        hdrs = dump_range(cells, "A", "M", 1, 3)
        sample_k = [(r, cells.get((11, r))) for r in range(2, 8)]
        wrong_k = sum(1 for r in range(2, 600) if cells.get((11, r)) and cells.get((11, r))[2] and "E" in str(cells.get((11, r))[2]) and "D" in str(cells.get((11, r))[2]))
        report["papers"]["11"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "hdrs": hdrs, "sample_K": sample_k, "wrong_K_count": wrong_k}
        print(f"[#11] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} wrong_K={wrong_k} sample_K={sample_k[:3]}")
    except Exception as e:
        report["papers"]["11"] = {"err": str(e)}; print("[#11] ERR:", e)

    # --- PAPER #12: 40108452 (MOESM11 ED_Fig.7 L2:O92 -> T96:W186) ---
    try:
        p = find_file(DL / "12_40108452", "MOESM11")
        wb, core = load_wb(p)
        sn = [k for k in wb if "7" in k][0]
        cells = wb[sn]["cells"]
        hdr1 = dump_range(cells, "L", "O", 1, 2)
        hdr2 = dump_range(cells, "T", "W", 94, 96)
        deltas = {}
        for off, (c1, c2) in enumerate(zip(["L","M","N","O"], ["T","U","V","W"])):
            ds = []
            for i in range(91):
                v1 = cells.get((col_to_idx(c1), 2 + i), (None,))[1]
                v2 = cells.get((col_to_idx(c2), 96 + i), (None,))[1]
                if v1 is not None and v2 is not None:
                    ds.append(round(v2 - v1, 6))
            deltas[f"{c1}->{c2}"] = {"n": len(ds), "unique": sorted(set(ds))[:5], "n_unique": len(set(ds))}
        report["papers"]["12"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "hdr1": hdr1, "hdr2": hdr2, "deltas": deltas}
        print(f"[#12] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']} deltas={deltas}")
    except Exception as e:
        report["papers"]["12"] = {"err": str(e)}; print("[#12] ERR:", e)

    # --- PAPER #13: 40049228 (SI .zip -> Source_Data_SI_Fig.3.xlsx & SI_Fig.9.xlsx) ---
    try:
        p3 = find_file(DL / "13_40049228", "Fig.3")
        if not p3: p3 = find_file(DL / "13_40049228", "Fig3")
        p9 = find_file(DL / "13_40049228", "Fig.9")
        if not p9: p9 = find_file(DL / "13_40049228", "Fig9")
        res13 = {"p3": str(p3.name) if p3 else None, "p9": str(p9.name) if p9 else None}
        if p3:
            wb3, c3 = load_wb(p3)
            res13["wb3"] = wb_summary(wb3); res13["core3"] = c3
            if "b" in wb3:
                cb = wb3["b"]["cells"]
                r12 = [cb.get((ci, 12), (None,))[0] for ci in range(3, 13)]
                r13 = [cb.get((ci, 13), (None,))[0] for ci in range(3, 13)]
                res13["b_R12_eq_R13"] = f"{sum(1 for a,b in zip(r12,r13) if a==b and a is not None)}/10"
                res13["b_hdrs"] = (cb.get((1,12)), cb.get((2,12)), cb.get((1,13)), cb.get((2,13)))
            if "d" in wb3:
                cd = wb3["d"]["cells"]
                ag = [cd.get((ci, r), (None,))[0] for ci in range(col_to_idx("AG"), col_to_idx("AL")+1) for r in range(9, 15)]
                aq = [cd.get((ci, r), (None,))[0] for ci in range(col_to_idx("AQ"), col_to_idx("AV")+1) for r in range(9, 15)]
                res13["d_AG_eq_AQ"] = f"{sum(1 for a,b in zip(ag,aq) if a==b and a is not None)}/{len(ag)}"
        if p9:
            wb9, c9 = load_wb(p9)
            res13["wb9"] = wb_summary(wb9)
            if "f" in wb9:
                cf = wb9["f"]["cells"]
                h = [cf.get((8, r), (None,))[0] for r in range(10, 18)]
                i_ = [cf.get((9, r), (None,))[0] for r in range(10, 18)]
                res13["f_H_eq_I"] = f"{sum(1 for a,b in zip(h,i_) if a==b and a is not None)}/8"
        report["papers"]["13"] = res13
        print(f"[#13] p3={res13['p3']} p9={res13['p9']} b={res13.get('b_R12_eq_R13')} d={res13.get('d_AG_eq_AQ')} f={res13.get('f_H_eq_I')}")
    except Exception as e:
        report["papers"]["13"] = {"err": str(e)}; print("[#13] ERR:", e)

    # --- PAPER #14: 40562929 (MOESM6 Figure 3a H5:M12 == V5:AA12) ---
    try:
        p = find_file(DL / "14_40562929", "MOESM6")
        wb, core = load_wb(p)
        sn = [k for k in wb if "3a" in k.lower()][0]
        cells = wb[sn]["cells"]
        hdr_h = dump_range(cells, "H", "M", 1, 4)
        hdr_v = dump_range(cells, "V", "AA", 1, 4)
        eq = 0; tot = 0
        for off in range(6):
            for r in range(5, 13):
                v1 = cells.get((col_to_idx("H")+off, r), (None,))[0]
                v2 = cells.get((col_to_idx("V")+off, r), (None,))[0]
                if v1 is not None or v2 is not None:
                    tot += 1
                    if v1 == v2: eq += 1
        report["papers"]["14"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "eq": f"{eq}/{tot}", "hdr_h": hdr_h, "hdr_v": hdr_v}
        print(f"[#14] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} H5:M12==V5:AA12={eq}/{tot}")
        print("  hdr_h:", hdr_h[:3], "hdr_v:", hdr_v[:3])
    except Exception as e:
        report["papers"]["14"] = {"err": str(e)}; print("[#14] ERR:", e)

    # --- PAPER #15: 40993391 (MOESM12 EDF 2b C5:I11 == MOESM19 EDF 11b C6:I12) ---
    try:
        p12 = find_file(DL / "15_40993391", "MOESM12")
        p19 = find_file(DL / "15_40993391", "MOESM19")
        wb12, c12 = load_wb(p12)
        wb19, c19 = load_wb(p19)
        s12 = [k for k in wb12 if "2 b" in k.lower() or "2b" in k.lower() or "2" in k][0]
        s19 = [k for k in wb19 if "11 b" in k.lower() or "11b" in k.lower() or "11" in k][0]
        c_12 = wb12[s12]["cells"]; c_19 = wb19[s19]["cells"]
        eq = 0; tot = 0
        for dr in range(7):
            for dc in range(7):
                v1 = c_12.get((3+dc, 5+dr), (None,))[1]
                v2 = c_19.get((3+dc, 6+dr), (None,))[1]
                if v1 is not None and v2 is not None:
                    tot += 1
                    if v1 == v2: eq += 1
        hdr12 = dump_range(c_12, "A", "I", 1, 5)
        hdr19 = dump_range(c_19, "A", "I", 1, 6)
        report["papers"]["15"] = {"p12": p12.name, "p19": p19.name, "core12": c12, "wb12": wb_summary(wb12), "wb19": wb_summary(wb19), "s12": s12, "s19": s19, "eq_42": f"{eq}/{tot}", "hdr12": hdr12[:4], "hdr19": hdr19[:4]}
        print(f"[#15] {p12.name}[{s12}] vs {p19.name}[{s19}] eq={eq}/{tot} wb12_f={wb_summary(wb12)['workbook_total_formulas']} wb19_f={wb_summary(wb19)['workbook_total_formulas']}")
    except Exception as e:
        report["papers"]["15"] = {"err": str(e)}; print("[#15] ERR:", e)

    # --- PAPER #16: 38961290 (Figure 4a C4:I10 vs C16:I22) ---
    try:
        files16 = sorted((DL / "16_38961290").rglob("*"))
        report["papers"]["16"] = {"files": [f.name for f in files16 if f.is_file()]}
        print("[#16] files:", [f.name for f in files16 if f.is_file()])
    except Exception as e:
        report["papers"]["16"] = {"err": str(e)}

    # --- PAPER #17: 38866052 (MOESM3 Fig.1e & MOESM11 ED Fig.4a) ---
    try:
        p3 = find_file(DL / "17_38866052", "MOESM3")
        p11 = find_file(DL / "17_38866052", "MOESM11")
        wb3, c3 = load_wb(p3); wb11, c11 = load_wb(p11)
        s3 = [k for k in wb3 if "1e" in k.lower()][0]
        s11 = [k for k in wb11 if "4a" in k.lower()][0]
        # dump cols around G in 1e
        gvals = [wb3[s3]["cells"].get((7, r), (None,))[0] for r in range(3, 11)]
        report["papers"]["17"] = {"p3": p3.name, "p11": p11.name, "core3": c3, "wb3": wb_summary(wb3), "wb11": wb_summary(wb11), "s3": s3, "s11": s11, "s3_sh_f": wb3[s3]["formula_count"], "s11_sh_f": wb11[s11]["formula_count"], "s3_hdrs": dump_range(wb3[s3]["cells"], "A", "K", 1, 3), "G3_10": gvals}
        print(f"[#17] {p3.name} wb3_f={wb_summary(wb3)['workbook_total_formulas']} s3={s3} sh_f={wb3[s3]['formula_count']} | {p11.name} wb11_f={wb_summary(wb11)['workbook_total_formulas']} s11={s11} sh_f={wb11[s11]['formula_count']}")
    except Exception as e:
        report["papers"]["17"] = {"err": str(e)}; print("[#17] ERR:", e)

    # --- PAPER #18: 39322678 (MOESM18 Extended Data Fig. 3d) ---
    try:
        p = find_file(DL / "18_39322678", "MOESM18")
        wb, core = load_wb(p)
        sn = [k for k in wb if "3d" in k.lower()][0]
        cells = wb[sn]["cells"]
        rows = dump_range(cells, "A", "J", 1, 26)
        report["papers"]["18"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "rows_1_5": rows[:5], "r15_17": [rows[14], rows[16]], "r16_24": [rows[15], rows[23]]}
        print(f"[#18] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']}")
        print("  r15:", rows[14][:6], "r17:", rows[16][:6])
    except Exception as e:
        report["papers"]["18"] = {"err": str(e)}; print("[#18] ERR:", e)

    # --- PAPER #19: 37704733 (MOESM4 Extended Fig10 D38:G38 == D39:G39) ---
    try:
        p = find_file(DL / "19_37704733", "MOESM4")
        wb, core = load_wb(p)
        sn = [k for k in wb if "10" in k][0]
        cells = wb[sn]["cells"]
        r38 = dump_range(cells, "A", "G", 35, 40)
        v38 = [cells.get((ci, 38), (None,))[0] for ci in range(4, 8)]
        v39 = [cells.get((ci, 39), (None,))[0] for ci in range(4, 8)]
        eq = sum(1 for a,b in zip(v38,v39) if a==b and a is not None)
        report["papers"]["19"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "eq_4": f"{eq}/4", "rows_35_40": r38}
        print(f"[#19] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} D38:G38==D39:G39={eq}/4")
        for r in r38: print(" ", r)
    except Exception as e:
        report["papers"]["19"] = {"err": str(e)}; print("[#19] ERR:", e)

    # --- PAPER #20: 35585240 (MOESM13 Ext. data Fig. 2g Y6='=F6+2', AJ24='=AI24+5', AJ26='=AI26+5') ---
    try:
        p = find_file(DL / "20_35585240", "MOESM13")
        wb, core = load_wb(p)
        sn = [k for k in wb if "2g" in k.lower()][0]
        cells = wb[sn]["cells"]
        y6 = cells.get((col_to_idx("Y"), 6))
        f6 = cells.get((col_to_idx("F"), 6))
        aj24 = cells.get((col_to_idx("AJ"), 24))
        ai24 = cells.get((col_to_idx("AI"), 24))
        aj26 = cells.get((col_to_idx("AJ"), 26))
        ai26 = cells.get((col_to_idx("AI"), 26))
        hdr_y = dump_range(cells, "X", "Z", 1, 4)
        hdr_aj = dump_range(cells, "AI", "AK", 1, 4)
        # All formulas in sheet
        all_f = [(f"{idx_to_col(ci)}{r}", val[2], val[0]) for (ci,r), val in cells.items() if val[2]]
        report["papers"]["20"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "Y6": y6, "F6": f6, "AJ24": aj24, "AI24": ai24, "AJ26": aj26, "AI26": ai26, "all_formulas_in_sheet": all_f[:25], "hdr_y": hdr_y, "hdr_aj": hdr_aj}
        print(f"[#20] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']} Y6={y6} AJ24={aj24} AJ26={aj26}")
    except Exception as e:
        report["papers"]["20"] = {"err": str(e)}; print("[#20] ERR:", e)

    # --- PAPER #21: 35768509 (MOESM7 ED Fig 3b D1:D3 vs E1:E3 vs F1:F3) ---
    try:
        p = find_file(DL / "21_35768509", "MOESM7")
        wb, core = load_wb(p)
        sn = list(wb.keys())[0]
        for k in wb:
            if "3b" in k.lower(): sn = k; break
        cells = wb[sn]["cells"]
        rows = dump_range(cells, "A", "H", 1, 6)
        report["papers"]["21"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "rows": rows}
        print(f"[#21] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']}")
        for r in rows[:4]: print(" ", r)
    except Exception as e:
        report["papers"]["21"] = {"err": str(e)}; print("[#21] ERR:", e)

    # --- PAPER #22: 35922508 (MOESM10 ED Fig.1m vs 1o; MOESM16 ED Fig.7a; MOESM8 Fig.5a) ---
    try:
        p10 = find_file(DL / "22_35922508", "MOESM10")
        p16 = find_file(DL / "22_35922508", "MOESM16")
        wb10, c10 = load_wb(p10); wb16, c16 = load_wb(p16)
        s1m = [k for k in wb10 if "1m" in k.lower()][0]
        s1o = [k for k in wb10 if "1o" in k.lower()][0]
        b_1m = [wb10[s1m]["cells"].get((2, r), (None,))[0] for r in range(4, 13)]
        n_1o = [wb10[s1o]["cells"].get((14, r), (None,))[0] for r in range(4, 14)]
        in_both = sum(1 for x in b_1m if x in n_1o and x is not None)
        s7a = [k for k in wb16 if "7a" in k.lower()][0]
        r7a = dump_range(wb16[s7a]["cells"], "A", "H", 1, 8)
        report["papers"]["22"] = {"p10": p10.name, "p16": p16.name, "wb10": wb_summary(wb10), "wb16": wb_summary(wb16), "s1m": s1m, "s1o": s1o, "b1m_in_n1o": f"{in_both}/9", "b_1m": b_1m, "n_1o": n_1o, "s7a_sample": r7a}
        print(f"[#22] {p10.name} wb10_f={wb_summary(wb10)['workbook_total_formulas']} 1m_in_1o={in_both}/9 | {p16.name} wb16_f={wb_summary(wb16)['workbook_total_formulas']}")
    except Exception as e:
        report["papers"]["22"] = {"err": str(e)}; print("[#22] ERR:", e)

    # --- PAPER #23: 36261549 (MOESM15 sheet 'a' N5:N11 vs O5:O11) ---
    try:
        p = find_file(DL / "23_36261549", "MOESM15")
        wb, core = load_wb(p)
        sn = "a" if "a" in wb else list(wb.keys())[0]
        cells = wb[sn]["cells"]
        rows = dump_range(cells, "A", "Q", 1, 12)
        deltas = []
        for r in range(5, 12):
            v1 = cells.get((col_to_idx("N"), r), (None,))[1]
            v2 = cells.get((col_to_idx("O"), r), (None,))[1]
            if v1 is not None and v2 is not None:
                deltas.append((r, v1, v2, round(v2 - v1, 6)))
        report["papers"]["23"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "deltas": deltas, "hdrs_1_4": rows[:4]}
        print(f"[#23] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']} deltas={deltas}")
    except Exception as e:
        report["papers"]["23"] = {"err": str(e)}; print("[#23] ERR:", e)

    # --- PAPER #24: 33597749 (MOESM17 sheet '4.c' C20:E20 vs D18,C18,E19 etc.) ---
    try:
        p = find_file(DL / "24_33597749", "MOESM17")
        wb, core = load_wb(p)
        sn = [k for k in wb if "4.c" in k.lower() or "4c" in k.lower()][0]
        cells = wb[sn]["cells"]
        rows = dump_range(cells, "A", "M", 15, 22)
        report["papers"]["24"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "rows_15_22": rows}
        print(f"[#24] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']}")
        for r in rows[:6]: print(" ", r)
    except Exception as e:
        report["papers"]["24"] = {"err": str(e)}; print("[#24] ERR:", e)

    # --- PAPER #25: 34819664 (MOESM20 Extended Data Figure 9 B71:E75 == F71:I75) ---
    try:
        p = find_file(DL / "25_34819664", "MOESM20")
        wb, core = load_wb(p)
        sn = [k for k in wb if "9" in k][0]
        cells = wb[sn]["cells"]
        rows = dump_range(cells, "A", "J", 68, 76)
        eq = 0
        for r in range(71, 76):
            for off in range(4):
                if cells.get((2+off, r), (None,))[0] == cells.get((6+off, r), (None,))[0] and cells.get((2+off, r), (None,))[0] is not None:
                    eq += 1
        report["papers"]["25"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "eq_20": f"{eq}/20", "rows": rows}
        print(f"[#25] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} B71:E75==F71:I75={eq}/20")
        for r in rows[:4]: print(" ", r)
    except Exception as e:
        report["papers"]["25"] = {"err": str(e)}; print("[#25] ERR:", e)

    # --- PAPER #26: 30111841 (MOESM3 SI-Table 3 FPKM exact constant-scalar ratios) ---
    try:
        p = find_file(DL / "26_30111841", "MOESM3")
        wb, core = load_wb(p)
        sn = [k for k in wb if "table 3" in k.lower() or "3" in k][0]
        cells = wb[sn]["cells"]
        hdrs = dump_range(cells, "A", "M", 1, 5)
        rows = dump_range(cells, "A", "M", 6, 12)
        report["papers"]["26"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "hdrs": hdrs, "sample_rows": rows}
        print(f"[#26] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} sh_f={wb[sn]['formula_count']}")
        for r in hdrs[:4]: print(" ", r)
        for r in rows[:3]: print(" ", r)
    except Exception as e:
        report["papers"]["26"] = {"err": str(e)}; print("[#26] ERR:", e)

    # --- PAPER #27: 30135584 (MOESM14 extended fig. 5f C6:C11 vs D6:D11 ratio) ---
    try:
        p = find_file(DL / "27_30135584", "MOESM14")
        wb, core = load_wb(p)
        sn = [k for k in wb if "5f" in k.lower()][0]
        cells = wb[sn]["cells"]
        rows = dump_range(cells, "A", "F", 1, 13)
        ratios = []
        for r in range(6, 12):
            v1 = cells.get((3, r), (None,))[1]
            v2 = cells.get((4, r), (None,))[1]
            if v1 and v2: ratios.append(v2 / v1)
        report["papers"]["27"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "rows": rows, "ratios": ratios}
        print(f"[#27] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} ratios={[round(x,12) for x in ratios]}")
    except Exception as e:
        report["papers"]["27"] = {"err": str(e)}; print("[#27] ERR:", e)

    # --- PAPER #28: 28723898 (MOESM12 Sheet1 C9:R9 == T9:AI9) ---
    try:
        p = find_file(DL / "28_28723898", "MOESM12")
        wb, core = load_wb(p)
        sn = list(wb.keys())[0]
        cells = wb[sn]["cells"]
        c_vals = [cells.get((ci, 9), (None,))[0] for ci in range(col_to_idx("C"), col_to_idx("R")+1)]
        t_vals = [cells.get((ci, 9), (None,))[0] for ci in range(col_to_idx("T"), col_to_idx("AI")+1)]
        eq = sum(1 for a,b in zip(c_vals, t_vals) if a==b and a is not None)
        lbl = dump_range(cells, "A", "B", 7, 10)
        report["papers"]["28"] = {"file": p.name, "core": core, "wb": wb_summary(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "eq_16": f"{eq}/16", "lbl": lbl, "c_sample": c_vals[:6], "t_sample": t_vals[:6]}
        print(f"[#28] {p.name} wb_f={wb_summary(wb)['workbook_total_formulas']} sheet={sn} C9:R9==T9:AI9={eq}/16 lbl={lbl}")
    except Exception as e:
        report["papers"]["28"] = {"err": str(e)}; print("[#28] ERR:", e)

    (BASE / "step3_surgical_verification.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE step3_surgical_verification.json")

if __name__ == "__main__":
    main()
