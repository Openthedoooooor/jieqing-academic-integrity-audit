#!/usr/bin/env python3
"""
Cluster C59 Step 4B (Part 1): Exhaustive Raw-Cell & Raw-XML Inspection of ALL 35 Candidate Papers
(+ check any timeout/error files so zero workbooks are missed!).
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


def list_all_formulas_xml(xlsx_path: Path):
    out = []
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
            rels_xml = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_xml}
            sheets = []
            for s in wb_xml.iter():
                if s.tag.endswith("}sheet") or s.tag == "sheet":
                    name = s.attrib.get("name", "")
                    state = s.attrib.get("state", "visible")
                    rid = next((v for k, v in s.attrib.items() if k.endswith("}id") or k == "r:id"), None)
                    if rid and rid in rmap:
                        tgt = rmap[rid].lstrip("/")
                        if not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt
                        sheets.append((name, state, tgt))
            for sname, state, tgt in sheets:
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
                        ftxt = (f_el.text or "").strip()
                        fattr = dict(f_el.attrib)
                        vtxt = (v_el.text or "").strip() if v_el is not None else ""
                        if ftxt or fattr:
                            out.append((sname, c.attrib.get("r", ""), ftxt, vtxt, fattr))
            return out
    except Exception as e:
        return [("ERR", "", str(e), "", {})]


def dump_sheet_block(wb, sheet_name, r1, r2, c1, c2, ro=False):
    if sheet_name not in wb.sheetnames:
        return f"  [Sheet {sheet_name!r} not found; avail={wb.sheetnames[:10]}]"
    ws = wb[sheet_name]
    lines = []
    if ro:
        for idx, row in enumerate(ws.iter_rows(min_row=max(1, r1), max_row=r2, min_col=max(1, c1), max_col=c2, values_only=True), start=max(1, r1)):
            row_vals = []
            for offset, v in enumerate(row):
                if v is not None:
                    s = repr(v) if isinstance(v, (int, float)) else str(v).replace("\n", " ")[:30]
                    col_l = openpyxl.utils.get_column_letter(max(1, c1) + offset)
                    row_vals.append(f"{col_l}={s}")
            if row_vals:
                lines.append(f"    R{idx:03d}: " + " | ".join(row_vals[:14]))
        return "\n".join(lines)
    for r in range(max(1, r1), min(ws.max_row, r2) + 1):
        row_vals = []
        for c in range(max(1, c1), min(ws.max_column, c2) + 1):
            v = ws.cell(r, c).value
            if v is not None:
                s = repr(v) if isinstance(v, (int, float)) else str(v).replace("\n", " ")[:30]
                col_l = openpyxl.utils.get_column_letter(c)
                row_vals.append(f"{col_l}={s}")
        if row_vals:
            lines.append(f"    R{r:03d}: " + " | ".join(row_vals[:14]))
    return "\n".join(lines)


def parse_range(rng_str):
    if "!" not in rng_str:
        return None
    sh, cells = rng_str.rsplit("!", 1)
    m = re.match(r"([A-Z]+)(\d+):([A-Z]+)(\d+)", cells)
    if not m:
        return None
    return sh, int(m.group(2)), int(m.group(4)), openpyxl.utils.column_index_from_string(m.group(1)), openpyxl.utils.column_index_from_string(m.group(3))


def inspect_ve_pair(wb, desc):
    m = re.search(r":\s+([^:]+![A-Z]+\d+:[A-Z]+\d+)\s+(?:==|vs)\s+([^:]+![A-Z]+\d+:[A-Z]+\d+)", desc)
    if not m:
        return f"  [unparsed VE] {desc}"
    p1, p2 = parse_range(m.group(1).strip()), parse_range(m.group(2).strip())
    if not p1 or not p2:
        return f"  [unparsed rng] {desc}"
    lines = [f"    PAIR: {m.group(1).strip()}  <-->  {m.group(2).strip()}"]
    for tag, (sh, r1, r2, c1, c2) in [("A", p1), ("B", p2)]:
        if sh not in wb.sheetnames:
            lines.append(f"      {tag}: sheet {sh!r} missing")
            continue
        ws = wb[sh]
        hdrs = []
        for hr in sorted(set([1, 2, 3, max(1, r1 - 2), max(1, r1 - 1)])):
            if hr < r1 and hr <= ws.max_row:
                hv = [ws.cell(hr, c).value for c in range(max(1, c1 - 1), min(ws.max_column, c2 + 1))]
                if any(x is not None for x in hv):
                    hdrs.append(f"R{hr}:{[str(x).replace(chr(10),' ')[:26] if x is not None else '' for x in hv[:8]]}")
        left = [ws.cell(r, max(1, c1 - 1)).value for r in range(r1, min(r2, r1 + 4) + 1)]
        left0 = [ws.cell(r, 1).value for r in range(r1, min(r2, r1 + 4) + 1)] if c1 > 2 else []
        vals = [ws.cell(r, c1).value for r in range(r1, min(r2, r1 + 6) + 1)] if c1 == c2 else [ws.cell(r1, c).value for c in range(c1, min(c2, c1 + 6) + 1)]
        lines.append(f"      {tag} ({sh} R{r1}..{r2} C{c1}..{c2}) hdrs={hdrs[:3]}")
        lines.append(f"         colA={left0[:4]} prevCol={left[:4]} vals={vals[:7]}")
    return "\n".join(lines)


print("=== CHECKING ANY ERRORS / TIMEOUTS IN STEP 3 ===")
errs = [r for r in S3["records"] if r.get("frh_err") or r.get("ve_err") or r.get("c59_err")]
print(f"Total records with any engine timeout/err: {len(errs)} / {len(S3['records'])}")
for r in errs:
    print(f"  {r['hub']} PMID={r['pmid']} {r['file']} ({r['size_kb']}KB): frh={r.get('frh_err')} | ve={r.get('ve_err')} | c59={r.get('c59_err')}")
    if r.get("frh_err"):
        fp = Path(r["path"])
        forms = list_all_formulas_xml(fp)
        susp = [f for f in forms if re.search(r"RAND|NORM\.?INV|[\+\-\*\/]\s*0?\.\d+", f[2], re.I)]
        print(f"    -> Direct XML formula rescue: total_formulas={len(forms)}, susp_const_or_rand={len(susp)}")
        for s in susp[:10]:
            print(f"       SUSP: {s[0]}!{s[1]} ={s[2]} [v={s[3]}]")
        # Also check comments & external links & hidden sheets
        try:
            with zipfile.ZipFile(fp, "r") as zf:
                names = zf.namelist()
                cmts = [n for n in names if "comment" in n.lower()]
                ext = [n for n in names if "externallink" in n.lower()]
                wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
                hsh = [s.attrib.get("name") for s in wb_xml.iter() if (s.tag.endswith("}sheet") or s.tag == "sheet") and s.attrib.get("state") in ("hidden", "veryHidden")]
                if cmts or ext or hsh:
                    print(f"    -> XML artifacts: comments={cmts}, extLinks={ext}, hiddenSheets={hsh}")
        except Exception as e:
            print(f"    -> XML zip err: {e}")

by_pmid = defaultdict(list)
for rec in S3["records"]:
    by_pmid[(rec["hub"], str(rec["pmid"]))].append(rec)

for (hub, pmid), recs in sorted(by_pmid.items()):
    l1s = [f for r in recs for f in r.get("frh_l1", [])]
    l2s = [f for r in recs for f in r.get("frh_l2", [])]
    c59s = [(r["file"], k, it) for r in recs for k in ("d1_mean_sem_lock", "d2_rounded_affine", "d3_permuted_shift", "d4_clinical_arith_lockstep") for it in r.get("c59", {}).get(k, [])]
    ves = [h for r in recs for h in r.get("ve_hits", [])]
    if not (l1s or l2s or c59s or ves):
        continue

    m = META.get(pmid, {})
    print("\n" + "=" * 88)
    print(f"[{hub}] PMID={pmid} ({m.get('year')} {m.get('journal_iso')}) Sublab={m.get('sublab')}")
    print(f"  DOI: {m.get('doi')} | Title: {m.get('title','')[:115]}")
    raw_auths = m.get("authors", [])
    auths = [a if isinstance(a, str) else (a.get("name") or f"{a.get('fore','')} {a.get('last','')}".strip() or str(a)) for a in raw_auths]
    print(f"  Authors ({len(auths)}): {', '.join(auths[:6])} ... {', '.join(auths[-3:])}" if len(auths) > 9 else f"  Authors: {', '.join(auths)}")
    print(f"  Counts: FRH_L1={len(l1s)} FRH_L2={len(l2s)} C59={len(c59s)} VE={len(ves)}")

    for rec in recs:
        rl1 = rec.get("frh_l1", [])
        rl2 = rec.get("frh_l2", [])
        rc59 = [(k, it) for k in ("d1_mean_sem_lock", "d2_rounded_affine", "d3_permuted_shift", "d4_clinical_arith_lockstep") for it in rec.get("c59", {}).get(k, [])]
        rve = rec.get("ve_hits", [])
        if not (rl1 or rl2 or rc59 or rve):
            continue
        fp = Path(rec["path"])
        print(f"  --- FILE: {fp.name} ({rec['size_kb']} KB) | formulas={rec.get('formula_count')} | core={rec.get('docprops')} ---")
        if fp.suffix.lower() not in (".xlsx", ".xlsm"):
            print("    [non-xlsx]")
            continue

        # Dump raw XML formulas if F2 or override
        if any(f.get("detector", "").startswith("F2") for f in rl1 + rl2) or any(v.get("category") == "excel_hardcoded_override" for v in rve):
            forms = list_all_formulas_xml(fp)
            print(f"    Raw XML formulas total={len(forms)}, showing up to 35:")
            for sh, cell, ftxt, vtxt, fattr in forms[:35]:
                print(f"      {sh}!{cell}: ={ftxt}  [v={vtxt}] {fattr if fattr else ''}")

        use_ro = rec["size_kb"] > 8000
        try:
            wb = openpyxl.load_workbook(fp, data_only=True, read_only=use_ro)
        except Exception as e:
            print(f"    [openpyxl load err: {e}]")
            continue

        # 1) FRH L1
        seen = {}
        for f in rl1:
            d = f.get("detector", "")
            seen[d] = seen.get(d, 0) + 1
            if seen[d] > 3:
                continue
            print(f"    [FRH_L1 {d}] sheet={f.get('sheet')} loc={f.get('location')} :: {f.get('summary','')[:190]}")
            sh = f.get("sheet", "")
            loc = f.get("location", "")
            if sh in wb.sheetnames:
                ws = wb[sh]
                print(f"      Sheet {sh!r} dims={ws.max_row}x{ws.max_column}")
                print(dump_sheet_block(wb, sh, 1, 4, 1, 14, ro=use_ro))
                rm = re.findall(r"Row_(\d+)|rows (\d+):(\d+)|[A-Z]+(\d+)", loc)
                nums = [int(x) for tup in rm for x in tup if x]
                if nums:
                    r0 = min(nums)
                    print(f"      Around R{r0}:")
                    print(dump_sheet_block(wb, sh, max(1, r0 - 1), r0 + 5, 1, 14, ro=use_ro))

        # 2) FRH L2
        seen2 = {}
        for f in rl2:
            d = f.get("detector", "")
            seen2[d] = seen2.get(d, 0) + 1
            if seen2[d] > 2:
                continue
            print(f"    [FRH_L2 {d}] sheet={f.get('sheet')} loc={f.get('location')} :: {f.get('summary','')[:190]}")

        # 3) C59
        for k, it in rc59[:3]:
            print(f"    [C59 {k}] {it}")
            pair = str(it.get("pair", ""))
            sh = pair.split("!")[0] if "!" in pair else ""
            if sh in wb.sheetnames:
                ws = wb[sh]
                print(f"      Sheet {sh!r} dims={ws.max_row}x{ws.max_column}")
                print(dump_sheet_block(wb, sh, 1, 6, 1, 12, ro=use_ro))
                rm = re.findall(r"!R(\d+)|!C(\d+)", pair)
                rnums = [int(a) for a, b in rm if a]
                cnums = [int(b) for a, b in rm if b]
                if rnums:
                    for rn in rnums[:2]:
                        print(dump_sheet_block(wb, sh, max(1, rn - 1), rn + 1, 1, 14, ro=use_ro))
                if cnums:
                    print(dump_sheet_block(wb, sh, 1, 14, max(1, min(cnums) - 1), max(cnums) + 1, ro=use_ro))

        # 4) VE
        seen_ve = {}
        for v in rve:
            cat = v.get("category", "")
            seen_ve[cat] = seen_ve.get(cat, 0) + 1
            if seen_ve[cat] > 3:
                continue
            desc = v.get("summary", "")
            print(f"    [VE {cat}] {desc[:190]}")
            if "!" in desc and ("==" in desc or " vs " in desc):
                print(inspect_ve_pair(wb, desc))
            elif cat == "excel_hidden_rows_with_data":
                sh = desc.split("::")[-1].strip()
                if sh in wb.sheetnames:
                    ws = wb[sh]
                    hrows = [r for r, dim in ws.row_dimensions.items() if dim.hidden]
                    print(f"      Hidden rows in {sh}: {hrows[:10]}")
                    for hr in hrows[:3]:
                        print(dump_sheet_block(wb, sh, max(1, hr - 1), hr + 1, 1, min(12, ws.max_column)))
            elif cat == "excel_hardcoded_override":
                print(f"      Override detail: {v}")
        wb.close()
