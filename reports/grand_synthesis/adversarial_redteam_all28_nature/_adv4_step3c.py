#!/usr/bin/env python3
import json, sys
from pathlib import Path

BASE = Path.home() / "adv4_nature28"
DL = BASE / "downloads"
sys.path.insert(0, str(BASE))
from _adv4_step3_surgical import load_wb, find_file, dump_range, col_to_idx

def wb_sum(wb):
    return sum(max(0, v["formula_count"]) for v in wb.values())

# #01: check all rows of Extended Data Fig. 2j for duplicates
p = find_file(DL / "01_41339550", "MOESM38")
wb, core = load_wb(p)
sn = [k for k in wb if "2j" in k.lower()][0]
cells = wb[sn]["cells"]
print("[#01] core:", core)
print("[#01] wb_f=", wb_sum(wb), "sh_f=", wb[sn]["formula_count"])
for r in range(3, 18):
    vals = [cells.get((ci, r), (None,None,None,None))[0] for ci in range(2, 8)]
    lab = (cells.get((1, r), (None,None,None,None))[3] or "")
    if lab:
        # check duplicates within B:G
        from collections import Counter
        cnt = Counter(v for v in vals if v is not None)
        dups = {k:v for k,v in cnt.items() if v > 1}
        if dups:
            print(f"  R{r} {lab}: dups={dups} | vals={[str(x)[:10] for x in vals]}")

# Check cross-gene repeats in col C (D13 rep2)
colC = [(r, cells.get((1,r),(None,None,None,None))[3], cells.get((3,r),(None,))[0]) for r in range(3, 18)]
print("  Col C (D13 rep2):", [(r, l, str(v)[:10]) for r,l,v in colC if l])

# #08: MOESM9 3d male four limbs vs 3d female four limbs
p = find_file(DL / "08_39695227", "MOESM9")
wb, core = load_wb(p)
mc = wb["3d male four limbs"]["cells"]
fc = wb["3d female four limbs"]["cells"]
fset = {fc.get((ci, r), (None,None))[1] for r in range(1, 100) for ci in (1,2) if fc.get((ci, r), (None,None))[1] is not None}
mb = [mc.get((2, r), (None,None))[1] for r in range(47, 59)]
mb_in_f = sum(1 for x in mb if x in fset)
m_all = [mc.get((ci, r), (None,None))[1] for r in range(42, 77) for ci in (1,2) if mc.get((ci, r), (None,None))[1] is not None]
in_f = sum(1 for x in m_all if x in fset)
print(f"\n[#08] wb_f={wb_sum(wb)} 3d_male_four_limbs B47:58_in_female={mb_in_f}/12 R42:76_in_female={in_f}/{len(m_all)}")
print("  hdr_m:", dump_range(mc, "A", "C", 1, 2))
print("  hdr_f:", dump_range(fc, "A", "C", 1, 2))

# #11: MOESM3 zip Table 4 CoTACIT
all11 = sorted((DL / "11_40011786").rglob("*.xlsx"))
p11 = [x for x in all11 if "4" in x.name and ("table" in x.name.lower() or "suppl" in x.name.lower())]
print("\n[#11] files:", [x.name for x in all11 if "table" in x.name.lower()])
if p11:
    wb11, c11 = load_wb(p11[0])
    print("  sheets:", list(wb11.keys()), "wb_f=", wb_sum(wb11))
    sn11 = [k for k in wb11 if "cotacit" in k.lower()][0]
    cells = wb11[sn11]["cells"]
    print("  hdr:", dump_range(cells, "A", "L", 1, 2))
    wrong_k = sum(1 for r in range(2, 600) if cells.get((11, r)) and cells.get((11, r))[2] and "E" in str(cells.get((11, r))[2]) and "D" in str(cells.get((11, r))[2]))
    print(f"  [{sn11}] sh_f={wb11[sn11]['formula_count']} wrong_K_refs_DE={wrong_k}")
    for r in range(2, 6):
        print(f"    K{r}={cells.get((11,r))}")

# #13-#18 from step3 json
s3 = json.loads((BASE / "step3_surgical_verification.json").read_text(encoding="utf-8"))
for k in ("13","14","15","16","17","18"):
    print(f"\n[#{k}]", json.dumps(s3["papers"].get(k), ensure_ascii=False)[:800])

# #13 check exact SI Fig 3/9 inside 13_40049228
all13 = sorted((DL / "13_40049228").rglob("*.xlsx"))
print("\n[#13] xlsx:", [x.name for x in all13])
p13_3 = [x for x in all13 if "3" in x.name and "si" in x.name.lower()]
p13_9 = [x for x in all13 if "9" in x.name and "si" in x.name.lower()]
if p13_3:
    wb3, c3 = load_wb(p13_3[0])
    print("  SI Fig 3:", p13_3[0].name, "wb_f=", wb_sum(wb3), "sheets=", list(wb3.keys()))
    if "b" in wb3:
        cb = wb3["b"]["cells"]
        r12 = [cb.get((ci, 12), (None,))[0] for ci in range(3, 13)]
        r13 = [cb.get((ci, 13), (None,))[0] for ci in range(3, 13)]
        print("    b R12==R13:", sum(1 for a,b in zip(r12,r13) if a==b and a is not None), "/10 hdr:", cb.get((1,12)), cb.get((2,12)), cb.get((2,13)))
    if "d" in wb3:
        cd = wb3["d"]["cells"]
        ag = [cd.get((ci, r), (None,))[0] for ci in range(col_to_idx("AG"), col_to_idx("AL")+1) for r in range(9, 15)]
        aq = [cd.get((ci, r), (None,))[0] for ci in range(col_to_idx("AQ"), col_to_idx("AV")+1) for r in range(9, 15)]
        print("    d AG==AQ:", sum(1 for a,b in zip(ag,aq) if a==b and a is not None), "/", len(ag))

# #16 check non-xlsx files & ESM links
s1 = json.loads((BASE / "step1_bib_and_downloads.json").read_text(encoding="utf-8"))
for item in s1:
    if item["idx"] == 16:
        print("\n[#16] ALL ESM LINKS:", item["esm_link_count"])
        for u in item["esm_all_links"]:
            print(" ", u)
