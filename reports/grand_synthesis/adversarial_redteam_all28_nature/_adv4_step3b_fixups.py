#!/usr/bin/env python3
import json, math, re, urllib.request, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import sys

BASE = Path.home() / "adv4_nature28"
DL = BASE / "downloads"
sys.path.insert(0, str(BASE))
from _adv4_step3_surgical import load_wb, find_file, dump_range, col_to_idx, idx_to_col

def wb_sum(wb):
    return {"total_f": sum(max(0, v["formula_count"]) for v in wb.values()), "sheets": {k: v["formula_count"] for k, v in wb.items()}}

def fetch_corr_simple(doi):
    # Try Crossref / EuropePMC / Nature with curl-like UA
    urls = [
        f"https://www.nature.com/articles/{doi.split('/')[-1]}",
        f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:{doi}&format=json&resultType=core",
    ]
    out = {}
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"})
            txt = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="replace")
            if "europepmc" in u:
                j = json.loads(txt)
                rl = j.get("resultList", {}).get("result", [])
                if rl:
                    out["epmc_title"] = rl[0].get("title", "")
                    out["epmc_abstract"] = rl[0].get("abstractText", "")[:1000]
            else:
                # Look for dc.description or meta description or c-article-body
                m = re.search(r'<div[^>]*id="[^"]*content[^"]*"[^>]*>(.*?)</div>', txt, re.S)
                pos = txt.find("This article has been corrected")
                if pos == -1: pos = txt.find("In the version of the article initially published")
                if pos == -1: pos = txt.find("In this Article,")
                if pos == -1: pos = txt.find("Correction to:")
                if pos >= 0:
                    snip = re.sub(r"<[^>]+>", " ", txt[pos:pos+1600])
                    out["nature_text"] = re.sub(r"\s+", " ", snip).strip()[:1000]
                else:
                    out["nature_len"] = len(txt)
        except Exception as e:
            out[u[:20]] = f"ERR:{e}"
    return out

out = {"corrections": {}, "fixups": {}}

for k, d in [("01","10.1038/s41586-026-10700-7"),("04","10.1038/s41586-026-10945-2"),("07","10.1038/s41586-025-08714-8"),("08","10.1038/s41586-025-08693-w"),("24","10.1038/s41586-021-03384-8")]:
    res = fetch_corr_simple(d)
    out["corrections"][k] = {"doi": d, **res}
    print(f"[CORR {k}] {d}: {json.dumps(res, ensure_ascii=False)[:400]}")

# #01: MOESM38 exact sheet 2j
p = find_file(DL / "01_41339550", "MOESM38")
wb, core = load_wb(p)
sn = [k for k in wb if "2j" in k.lower()][0]
cells = wb[sn]["cells"]
hdrs = dump_range(cells, "A", "K", 1, 5)
rows = dump_range(cells, "A", "K", 1, 20)
out["fixups"]["01"] = {"wb": wb_sum(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "hdrs": hdrs, "rows": rows[:15]}
print(f"\n[#01] {sn} wb_f={wb_sum(wb)['total_f']} sh_f={wb[sn]['formula_count']}")
for r in rows[:8]: print(" ", r)

# #02: MOESM21 exact sheet ExFig8l
p = find_file(DL / "02_41781621", "MOESM21")
wb, core = load_wb(p)
sn = [k for k in wb if "8l" in k.lower()][0]
cells = wb[sn]["cells"]
hdrs = dump_range(cells, "A", "L", 1, 4)
rows = dump_range(cells, "A", "K", 12, 27)
out["fixups"]["02"] = {"wb": wb_sum(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "hdrs": hdrs, "rows": rows}
print(f"\n[#02] {sn} wb_f={wb_sum(wb)['total_f']} sh_f={wb[sn]['formula_count']}")
for r in hdrs[:3]: print("  HDR:", r)
for r in rows:
    if r[0] in (14,17,18,20,21,22,26): print(" ", r)

# #03: exact affine regressions on R106:R111
p = find_file(DL / "03_41951742", "MOESM5")
wb, _ = load_wb(p)
sn = [k for k in wb if "6" in k][0]
cells = wb[sn]["cells"]
def pearson(xs, ys):
    mx = sum(xs)/len(xs); my = sum(ys)/len(ys)
    sx = math.sqrt(sum((x-mx)**2 for x in xs)); sy = math.sqrt(sum((y-my)**2 for y in ys))
    if sx == 0 or sy == 0: return 0, 0, 0, 0
    r = sum((x-mx)*(y-my) for x,y in zip(xs,ys)) / (sx*sy)
    b = r * sy / sx; a = my - b * mx
    merr = max(abs(y - (a + b*x)) for x,y in zip(xs,ys))
    return r, b, a, merr
cyts = {r: [cells.get((ci, r), (None,))[1] for ci in range(2, 22)] for r in range(106, 112)}
pairs = []
for r1 in range(106, 112):
    for r2 in range(r1+1, 112):
        xs = cyts[r1]; ys = cyts[r2]
        # test first 5 (Sham) or full subsets with linear fit
        r_all, b_all, a_all, me_all = pearson(xs, ys)
        r_5, b_5, a_5, me_5 = pearson(xs[:5], ys[:5])
        if abs(r_5) > 0.99999:
            # count how many of 20 mice satisfy y = a + b*x within 1e-4
            n_fit = sum(1 for x,y in zip(xs,ys) if abs(y - (a_5 + b_5*x)) < 1e-4)
            pairs.append({"pair": f"R{r1}({cells.get((1,r1),(None,))[3]}) vs R{r2}({cells.get((1,r2),(None,))[3]})", "n_fit_20": n_fit, "r_all": round(r_all,7), "r_5": round(r_5,9), "slope": round(b_5,6), "intercept": round(a_5,6), "max_err_5": me_5})
out["fixups"]["03"] = {"pairs": pairs}
print("\n[#03] Affine pairs:", pairs)

# #06: MOESM5 exact sheet Extended Data Fig 2
p = find_file(DL / "06_42236938", "MOESM5")
wb, core = load_wb(p)
print("\n[#06] sheets:", list(wb.keys()))
sn = [k for k in wb if "extended" in k.lower() and "2" in k][0]
cells = wb[sn]["cells"]
ad = [cells.get((col_to_idx("AD"), r), (None,))[0] for r in range(4, 10)]
ae = [cells.get((col_to_idx("AE"), r), (None,))[0] for r in range(4, 10)]
eq = sum(1 for a,b in zip(ad,ae) if a==b and a is not None)
out["fixups"]["06"] = {"wb": wb_sum(wb), "sheet": sn, "sh_f": wb[sn]["formula_count"], "eq_AD_AE": f"{eq}/6", "hdrs": dump_range(cells, "AC", "AF", 1, 3), "rhdrs": dump_range(cells, "A", "B", 4, 9), "ad": ad, "ae": ae}
print(f"[#06] {sn} sh_f={wb[sn]['formula_count']} AD4:9==AE4:9={eq}/6 hdrs={out['fixups']['06']['hdrs']} ad={ad[:3]}")

# #08: MOESM9 list sheets and check male vs female
p = find_file(DL / "08_39695227", "MOESM9")
wb, core = load_wb(p)
print("\n[#08] sheets:", list(wb.keys()))
sn_m = [k for k in wb if "3d" in k.lower() and "male" in k.lower() and "female" not in k.lower() and "four" in k.lower()]
sn_f = [k for k in wb if "3d" in k.lower() and "female" in k.lower() and "four" in k.lower()]
if sn_m and sn_f:
    mc = wb[sn_m[0]]["cells"]; fc = wb[sn_f[0]]["cells"]
    fset = {fc.get((ci, r), (None,))[1] for r in range(1, 100) for ci in (1,2) if fc.get((ci, r), (None,))[1] is not None}
    mb = [mc.get((2, r), (None,))[1] for r in range(47, 59)]
    mb_in_f = sum(1 for x in mb if x in fset)
    m_all = [mc.get((ci, r), (None,))[1] for r in range(42, 77) for ci in (1,2) if mc.get((ci, r), (None,))[1] is not None]
    in_f = sum(1 for x in m_all if x in fset)
    out["fixups"]["08"] = {"wb": wb_sum(wb), "sn_m": sn_m[0], "sn_f": sn_f[0], "B47_58_in_f": f"{mb_in_f}/12", "R42_76_in_f": f"{in_f}/{len(m_all)}", "hdr_m": dump_range(mc, "A", "C", 1, 2), "hdr_f": dump_range(fc, "A", "C", 1, 2)}
    print(f"[#08] {sn_m[0]} vs {sn_f[0]} B47:58_in_f={mb_in_f}/12 R42:76_in_f={in_f}/{len(m_all)}")

# #11: list files inside 11_40011786
all11 = sorted((DL / "11_40011786").rglob("*.xlsx"))
print("\n[#11] xlsx:", [str(x.relative_to(DL / "11_40011786")) for x in all11])
p11 = [x for x in all11 if "4" in x.name and ("table" in x.name.lower() or "suppl" in x.name.lower())]
if p11:
    wb11, c11 = load_wb(p11[0])
    print("[#11] sheets:", list(wb11.keys()), "wb_f=", wb_sum(wb11)["total_f"])
    sn11 = [k for k in wb11 if "cotacit" in k.lower()][0]
    cells = wb11[sn11]["cells"]
    hdrs = dump_range(cells, "A", "L", 1, 2)
    wrong_k = sum(1 for r in range(2, 600) if cells.get((11, r)) and cells.get((11, r))[2] and "E" in str(cells.get((11, r))[2]) and "D" in str(cells.get((11, r))[2]))
    out["fixups"]["11"] = {"file": p11[0].name, "wb": wb_sum(wb11), "sheet": sn11, "sh_f": wb11[sn11]["formula_count"], "hdrs": hdrs, "wrong_K": wrong_k, "sample_K": [(r, cells.get((11,r))) for r in range(2,6)]}
    print(f"[#11] {p11[0].name} [{sn11}] wrong_K={wrong_k} hdr={hdrs[0]}")

# #13-#18 from step3 json
s3 = json.loads((BASE / "step3_surgical_verification.json").read_text(encoding="utf-8"))
for k in ("13","14","15","16","17","18"):
    print(f"\n[#{k}]", json.dumps(s3["papers"].get(k), ensure_ascii=False)[:600])

# #16 check non-xlsx files & ESM links
s1 = json.loads((BASE / "step1_bib_and_downloads.json").read_text(encoding="utf-8"))
for item in s1:
    if item["idx"] in (16, 19, 26):
        print(f"\n[ESM LINKS #{item['idx']}] count={item['esm_link_count']}")
        for u in item["esm_all_links"][:15]:
            print(" ", u)

# #13 check exact SI Fig 3/9 inside 13_40049228
all13 = sorted((DL / "13_40049228").rglob("*"))
print("\n[#13] files:", [str(x.relative_to(DL / "13_40049228")) for x in all13 if x.is_file()][:25])

(BASE / "step3b_fixups.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("\nDONE step3b_fixups.json")
