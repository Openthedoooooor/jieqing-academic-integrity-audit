#!/usr/bin/env python3
"""
Cluster C90 Step 4f: Final 12-second surgical micro-checks to eliminate EVERY remaining ambiguity.
"""
import json
import re
import subprocess
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C90_libai_cas_ion_ahmu")
S1 = json.loads((OUT_DIR / "step1_c90_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_c90_sweep_results.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
PMAP = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}
WB_MAP = {(w["pmid"], w["file"]): Path(w["path"]) for w in S3["workbooks"]}

def find_wb(pmid, substr):
    for (pm, fn), p in WB_MAP.items():
        if pm == pmid and substr in fn:
            return p
    return None

def fetch_text(url):
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", "15", "-A", "Mozilla/5.0", url], capture_output=True, text=True)
    return re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", r.stdout, flags=re.S))

def raw_cells(path, sheet_name, refs):
    out = {}
    with zipfile.ZipFile(path) as zf:
        wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_xml}
        target = None
        for sh in wb_xml.iter():
            if sh.tag.endswith("}sheet") and sh.attrib.get("name", "").strip() == sheet_name.strip():
                rid = next((v for k, v in sh.attrib.items() if k.endswith("}id")), None)
                t = rmap[rid].lstrip("/")
                target = t if t.startswith("xl/") else "xl/" + t
                break
        root = ET.fromstring(zf.read(target))
        w = set(refs)
        for c in root.iter():
            if c.tag.endswith("}c") and c.attrib.get("r") in w:
                f = next((ch.text for ch in c if ch.tag.endswith("}f")), None)
                v = next((ch.text for ch in c if ch.tag.endswith("}v")), None)
                out[c.attrib["r"]] = (f, v)
        dp = ""
        if "docProps/core.xml" in zf.namelist():
            dp = zf.read("docProps/core.xml").decode("utf-8", errors="ignore")
    return out, dp

print("=== 1. AUTHOR CORRECTION FULL TEXTS ===")
for label, url in [
    ("41339550 (Nature 2026 Zhen Liu*)", "https://www.nature.com/articles/s41586-026-10700-7"),
    ("40114026 (Nat Metab 2025 Zhe Zhang*)", "https://www.nature.com/articles/s42255-026-01700-y"),
]:
    txt = fetch_text(url)
    pos = txt.lower().find("correction to:")
    if pos < 0:
        pos = txt.lower().find("in the version")
    print(f"  [{label}]:", txt[max(0, pos):max(0, pos)+900] if pos >= 0 else txt[:500])

print("\n=== 2. 41981336 (Nat Neurosci 2026 Min-Hua Luo*) RAW XML + LEGEND ===")
wbp = find_wb("41981336", "MOESM2")
rc, dp = raw_cells(wbp, "Fig3", ["M28","M29","M30","M88","O4","O5","O6","O64","L28","N4"])
print("  RAW:", rc)
print("  docProps:", re.findall(r"<[^:>]*:?(?:creator|lastModifiedBy|created|modified)[^>]*>[^<]+<", dp))
t4198 = fetch_text("https://doi.org/10.1038/s41593-026-02254-8")
m = re.search(r"gD-pHluorin.{0,400}", t4198)
print("  HTML gD-pHluorin:", m.group(0)[:350] if m else "")

print("\n=== 3. 38514666 (Pingping Li*) Fig 1j FULL CAPTION ===")
x3851 = (XML_DIR / f"{PMAP['38514666']['pmcid']}.xml").read_text(encoding="utf-8", errors="ignore")
mf = re.search(r'<fig[^>]*id="Fig1"[^>]*>.*?</fig>', x3851, re.S)
if mf:
    cap = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", mf.group(0)))
    print("  Fig1 tail:", cap[750:1800])

print("\n=== 4. 38332012 (USTC Li Bai*) Fig 8q FULL CAPTION ===")
x3833 = (XML_DIR / f"{PMAP['38332012']['pmcid']}.xml").read_text(encoding="utf-8", errors="ignore")
mf = re.search(r'<fig[^>]*id="Fig8"[^>]*>.*?</fig>', x3833, re.S)
if mf:
    cap = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", mf.group(0)))
    idx = cap.find(" q ")
    print("  Fig8 around q:", cap[max(0, idx-250):idx+350])

print("\n=== 5. 40835610 (Jiu-Lin Du*) Fig 5h FULL EXPLANATION ===")
x4083 = (XML_DIR / f"{PMAP['40835610']['pmcid']}.xml").read_text(encoding="utf-8", errors="ignore")
mf = re.search(r'<fig[^>]*id="Fig5"[^>]*>.*?</fig>', x4083, re.S)
if mf:
    cap = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", mf.group(0)))
    print("  Fig5 legend:", cap[-700:])
wb4083 = openpyxl.load_workbook(find_wb("40835610", "MOESM18"), data_only=True, read_only=True)
ws5 = wb4083["Fig5"]
for r_idx, row in enumerate(ws5.iter_rows(min_row=1, max_row=15, min_col=17, max_col=45, values_only=True), 1):
    nz = [(c, round(v,2) if isinstance(v,float) else str(v)[:18]) for c, v in enumerate(row, 17) if v is not None]
    if nz:
        print(f"  Fig5 R{r_idx}: {nz[:12]} ... (total {len(nz)} non-empty)")
wb4083.close()

print("\n=== 6. 42660953 (Haishan Yao*) Fig 4 Sliding-Window & Supp 9 R250==R251 ===")
wb4266 = openpyxl.load_workbook(find_wb("42660953", "MOESM4"), data_only=True, read_only=True)
ws4 = wb4266["Figure 4"]
r144_rows = [list(r)[:4] for r in ws4.iter_rows(min_row=144, max_row=270, max_col=4, values_only=True)]
wb4266.close()
for i, r in enumerate(r144_rows, 144):
    if r[1] and (isinstance(r[1], str) and ("ΔF" in r[1] or "Time" in r[1] or "Fig" in r[1])):
        print(f"  Fig4 R{i}: {r[:3]}")
wb4266 = openpyxl.load_workbook(find_wb("42660953", "MOESM4"), data_only=True, read_only=True)
ws9 = wb4266["Supplement 9"]
s9_tot = sum(1 for r in ws9.iter_rows(min_row=1, max_row=400, min_col=7, max_col=8, values_only=True) if r[0] is not None)
wb4266.close()
print("  Supp 9 Col G non-empty rows:", s9_tot)

print("\n=== 7. 41387403 (Zhixing Chen/Liangyi Chen) R values + Liangyi Chen pos + 42711296 corr affils + 38461326 Fig1/4k ===")
x4138 = (XML_DIR / f"{PMAP['41387403']['pmcid']}.xml").read_text(encoding="utf-8", errors="ignore")
print("  41387403 authors:", [(i, a["full_name"]) for i, a in enumerate(PMAP["41387403"]["authors"], 1) if "Chen" in a["full_name"]])
print("  39003281 authors:", [(i, a["full_name"]) for i, a in enumerate(PMAP["39003281"]["authors"], 1) if "Chen" in a["full_name"] or i in (1, 15)])
print("  32989318 authors:", [(i, a["full_name"]) for i, a in enumerate(PMAP["32989318"]["authors"], 1) if "Chen" in a["full_name"] or i in (1, 24)])
# 42711296 last 3 corr authors' affiliations from PMC XML
x4271 = (XML_DIR / f"{PMAP['42711296']['pmcid']}.xml").read_text(encoding="utf-8", errors="ignore")
affs = {m.group(1): re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(2))).strip() for m in re.finditer(r'<aff[^>]*id="([^"]+)"[^>]*>(.*?)</aff>', x4271, re.S)}
print("  42711296 all <aff>:", {k: v[:110] for k, v in affs.items()})
for idx, m in enumerate(re.finditer(r'<contrib[^>]*contrib-type="author"[^>]*>(.*?)</contrib>', x4271, re.S), 1):
    if idx >= 13:
        sn = re.search(r"<surname>([^<]+)</surname>", m.group(1))
        rids = re.findall(r'rid="([^"]+)"', m.group(1))
        print(f"    au#{idx} {sn.group(1) if sn else ''}: rids={rids} -> {[affs.get(r,'')[:75] for r in rids if r in affs]}")
# 38461326 Fig 1 & Fig 4k captions from Nature HTML
t3846 = fetch_text("https://doi.org/10.1038/s42003-024-05986-0")
for kw in ("Fig. 1:", "Fig. 4:", "4k"):
    pos = t3846.find(kw)
    if pos >= 0:
        print(f"  38461326 [{kw}]:", t3846[max(0,pos-30):pos+320])

print("\n=== 8. STEP 1 ERRATA KEYS & COUNT ===")
print("  S1 top keys:", list(S1.keys()))
for hub, st in S1.get("hub_stats", {}).items():
    print(f"  {hub}: {st}")
sample_p = next(iter(PMAP.values()))
print("  sample paper keys:", list(sample_p.keys()))
err_list = []
for hub, plist in S1["hub_papers"].items():
    for p in plist:
        for k, v in p.items():
            if "err" in k.lower() and v:
                err_list.append((hub, p["pmid"], p["year"], p["journal_iso"], k, v))
print(f"  Errata entries found ({len(err_list)}):")
for e in err_list[:20]:
    print("   ", e)

print("\n=== STEP 4F DONE ===")
