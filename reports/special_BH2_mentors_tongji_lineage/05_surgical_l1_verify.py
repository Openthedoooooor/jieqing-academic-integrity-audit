#!/usr/bin/env python3
"""
Step 5 (Surgical 0% FP Gate):
1. Dump exact surrounding context (headers, row labels, sibling cells) of
   PMID 33432230 (MOESM18 figure 5h & MOESM10 Figure 6g) to confirm or reject
   manual keyboard-walk / +600 tail-locked fabrication.
2. Compute EXACT binomial null test for any_position_midpoint across
   PMID 37919525 (12 WBs), PMID 39261719 (8 WBs), PMID 31871320, and PMID 31110292
   (count total eligible 2-dp triplicates vs exact midpoints, and check dp=3+!).
"""
import math, os, re, zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from scipy.stats import binom

WORK = os.path.expanduser("~/audit_BH2_mentors_tongji")
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"

def col_to_idx(s):
    i = 0
    for ch in s:
        if "A" <= ch <= "Z": i = i * 26 + ord(ch) - ord("A") + 1
    return i - 1

def idx_to_col(c):
    s = ""
    c += 1
    while c > 0:
        c, rem = divmod(c - 1, 26)
        s = chr(65 + rem) + s
    return s

def parse_ref(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref or "")
    return (int(m.group(2)) - 1, col_to_idx(m.group(1))) if m else (None, None)

def load_wb(path):
    sheets = []
    with zipfile.ZipFile(path, "r") as zf:
        names = set(zf.namelist())
        sst = []
        if "xl/sharedStrings.xml" in names:
            for si in ET.fromstring(zf.read("xl/sharedStrings.xml")).findall(f"{{{NS}}}si"):
                sst.append("".join(t.text or "" for t in si.iter() if t.tag.endswith("}t")))
        smap = {}
        if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
            rels = {}
            for rel in ET.fromstring(zf.read("xl/_rels/workbook.xml.rels")):
                rid = rel.attrib.get("Id"); tgt = rel.attrib.get("Target","").lstrip("/")
                if tgt and not tgt.startswith("xl/"): tgt = "xl/" + tgt
                if rid: rels[rid] = tgt
            for sh in ET.fromstring(zf.read("xl/workbook.xml")).findall(f".//{{{NS}}}sheet"):
                rid = next((v for k, v in sh.attrib.items() if k.endswith("id")), "")
                if rid in rels: smap[rels[rid]] = sh.attrib.get("name","")
        for sp in sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
            sname = smap.get(sp, os.path.basename(sp))
            nums, txts, forms = {}, {}, {}
            for c in ET.fromstring(zf.read(sp)).iter(f"{{{NS}}}c"):
                r, col = parse_ref(c.attrib.get("r",""))
                if r is None: continue
                fe = c.find(f"{{{NS}}}f")
                if fe is not None and fe.text: forms[(r,col)] = fe.text
                ve = c.find(f"{{{NS}}}v")
                if ve is None or ve.text is None: continue
                raw = ve.text.strip(); t = c.attrib.get("t","")
                if t == "s":
                    try: txts[(r,col)] = sst[int(raw)]
                    except: pass
                elif t in ("str","inlineStr","b","e"): txts[(r,col)] = raw
                else:
                    try:
                        fv = float(raw)
                        if math.isfinite(fv): nums[(r,col)] = (fv, raw)
                    except: pass
            sheets.append((sname, nums, txts, forms))
    return sheets

def dump_33432230():
    print("================ SURGICAL DUMP: PMID 33432230 ================")
    for fn in ["41590_2020_850_MOESM18_ESM.xlsx", "41590_2020_850_MOESM10_ESM.xlsx", "41590_2020_850_MOESM12_ESM.xlsx"]:
        fp = os.path.join(WORK, "xlsx", "ke_tang_r", "33432230", fn)
        if not os.path.exists(fp): continue
        print(f"\n--- {fn} ---")
        for sname, nums, txts, forms in load_wb(fp):
            if "5h" in sname.lower() or "6g" in sname.lower() or "1h" in sname.lower():
                print(f"Sheet '{sname}' (nums={len(nums)}, forms={len(forms)})")
                # Print header rows 0-3 and interesting cells
                for r in range(0, 22):
                    row_items = []
                    for c in range(0, 26):
                        if (r,c) in txts: row_items.append(f"{idx_to_col(c)}{r+1}:'{txts[(r,c)][:16]}'")
                        elif (r,c) in nums:
                            raw = nums[(r,c)][1]
                            if len(raw) >= 5 or r <= 2:
                                row_items.append(f"{idx_to_col(c)}{r+1}:{raw[:12]}")
                    if row_items and (r <= 2 or r in (8,9,10,11,13,14,17)):
                        print(f"  R{r+1:2d}: " + " | ".join(row_items[:12]))
            # Check exact +600 or integer shift in sheet
            vals_by_pos = sorted((r, c, v, raw) for (r,c), (v, raw) in nums.items() if re.search(r"\.(54321|65432|321|654|4321)", raw))
            if vals_by_pos:
                print(f"  [KB-TAIL in '{sname}'] {[(idx_to_col(c)+str(r+1), raw) for r,c,v,raw in vals_by_pos[:12]]}")

def midpoint_null_test(hub, pmid, label):
    print(f"\n================ MIDPOINT NULL TEST: {label} (PMID {pmid}) ================")
    base = os.path.join(WORK, "xlsx", hub, pmid)
    tot_tri = 0
    tot_mid = 0
    tot_mid_3dp = 0
    tot_tri_3dp = 0
    for dp_dir, _, fns in os.walk(base):
        for fn in sorted(fns):
            if not fn.lower().endswith(".xlsx"): continue
            fp = os.path.join(dp_dir, fn)
            for sname, nums, txts, forms in load_wb(fp):
                rows = defaultdict(list)
                for (r,c), (v, raw) in nums.items():
                    if (r,c) in forms: continue
                    rows[r].append((c, v, raw))
                for r in rows:
                    rows[r].sort()
                    lst = rows[r]
                    for i in range(len(lst)-2):
                        p0,v0,r0 = lst[i]; p1,v1,r1 = lst[i+1]; p2,v2,r2 = lst[i+2]
                        if p1 != p0+1 or p2 != p1+1: continue
                        if v0 == v1 or v1 == v2 or v0 == v2: continue
                        sv = sorted([v0, v1, v2])
                        span = sv[2] - sv[0]
                        if span < 0.02 or span > 50: continue
                        # Check if all 2-dp integers in scaled space
                        tot_tri += 1
                        is_mid = abs((sv[1]-sv[0]) - (sv[2]-sv[1])) <= 1e-9
                        if is_mid: tot_mid += 1
                        # Check if 3+ decimal places
                        def has3(s):
                            if "e" in s.lower() or "." not in s: return False
                            return len(s.split(".")[1].rstrip("0")) >= 3
                        if has3(r0) and has3(r1) and has3(r2):
                            tot_tri_3dp += 1
                            if is_mid: tot_mid_3dp += 1
    # Expected midpoint rate on discrete 2-dp numbers depends on mean SD; typical uniform null ~ 1/(span*50)
    rate = tot_mid / tot_tri if tot_tri else 0
    print(f"  Row-triplets (all 2+dp): {tot_mid}/{tot_tri} ({rate*100:.2f}%) | 3+dp exact midpoints: {tot_mid_3dp}/{tot_tri_3dp}")
    # Also compute binomial p vs generous 2% random-rounding baseline for 2dp
    if tot_tri > 0:
        p_2pct = float(binom.sf(tot_mid - 1, tot_tri, 0.02))
        print(f"  Binomial p (vs generous 2.0% 2dp-rounding null) = {p_2pct:.2e}")

def main():
    dump_33432230()
    midpoint_null_test("ke_tang_r", "37919525", "Nat Immunol 2023")
    midpoint_null_test("ke_tang_r", "39261719", "Nat Cell Biol 2024")
    midpoint_null_test("ke_tang_r", "31871320", "Nat Cell Biol 2020")
    midpoint_null_test("ke_tang_r", "31110292", "Nat Biomed Eng 2019")

if __name__ == "__main__":
    main()
