#!/usr/bin/env python3
"""Quick 5-second pass: ALL 36 Hub B lockout DA verification + remaining 3 XML checks."""
import json, os, re, glob
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C82_lifeomics_zju_omics_w2")
MANIFEST = json.loads((BASE / "c82_phase2_harvest_manifest.json").read_text())
HUBB = json.loads((BASE / "c82_phase1_hubB_omics_w2.json").read_text())

def _as_path(x):
    if isinstance(x, str): return x
    if isinstance(x, dict): return x.get("path") or x.get("local_path") or x.get("file") or ""
    return ""

def find_xml(pmid):
    pmid = str(pmid)
    for p in MANIFEST.get("papers", []):
        if str(p.get("pmid")) == pmid:
            xf = _as_path(p.get("xml_path") or p.get("xml_file") or "")
            if xf and os.path.exists(xf): return xf
    for f in glob.glob(str(BASE / "**" / f"*{pmid}*.xml"), recursive=True):
        return f
    return None

def xml_snip(pmid, kws, w=380):
    xf = find_xml(pmid)
    if not xf: print(f"  [XML] missing {pmid}"); return
    plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", Path(xf).read_text(errors="ignore")))
    for kw in kws:
        ms = [m.start() for m in re.finditer(re.escape(kw), plain, re.I)]
        print(f"  [{pmid} XML '{kw}' n={len(ms)}]")
        for i in ms[:3]:
            print("    ->", plain[max(0, i-120):min(len(plain), i+w)])

print("=== A. Extra XML legends for confirmed L1s ===")
# 41004574 (Rong-Hua Yin Sci Adv 2025): check Fig S1A, Fig 5E, corresp authors
xml_snip("41004574", ["Fig. S1", "S1A", "5E", "Yin", "corresp"], 300)
xf41 = find_xml("41004574")
if xf41:
    raw = Path(xf41).read_text(errors="ignore")
    for m in re.finditer(r"<corresp[^>]*>.*?</corresp>", raw, re.S):
        print("  41004574 CORR:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0))).strip())

# 39762312 (Ying Jiang Nat Commun 2025): check corresp authors & Fig 3e vs Supp Fig 3h
xf39 = find_xml("39762312")
if xf39:
    raw = Path(xf39).read_text(errors="ignore")
    for m in re.finditer(r"<corresp[^>]*>.*?</corresp>", raw, re.S):
        print("  39762312 CORR:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0))).strip())

# 39548107 (Xu Nat Commun 2024): check Fig 3g, Supplementary Fig 3, 6, 14
xml_snip("39548107", ["Fig. 3g", "Supplementary Fig. 3", "Supplementary Fig. 6", "Supplementary Fig. 14", "Orlistat"], 350)

# 38714706: fig S2!E72:E84 == F72:F84
for f in glob.glob(str(BASE / "**" / "*38714706*" / "**" / "*.xlsx"), recursive=True):
    wb = openpyxl.load_workbook(f, read_only=False, data_only=True)
    ws = wb["fig S2"]
    print("\n=== B. 38714706 fig S2 R65:R86 C1:C8 ===")
    for r in range(65, min(86, ws.max_row)+1):
        vals = [f"{openpyxl.utils.get_column_letter(c)}:{ws.cell(r,c).value}" for c in range(1, 9) if ws.cell(r,c).value is not None]
        if vals: print(f"  R{r:03d}: " + " | ".join(vals))
    wb.close()

# 38877020: check Supplementary Fig. 8g vs 8i
for f in glob.glob(str(BASE / "**" / "*38877020*" / "**" / "*Supplementary_Fig._8*.xlsx"), recursive=True):
    wb = openpyxl.load_workbook(f, read_only=False, data_only=True)
    print("\n=== C. 38877020 Supp Fig 8g vs 8i ===")
    for sn in ["Supplementary Fig. 8g", "Supplementary Fig. 8i"]:
        if sn in wb.sheetnames:
            ws = wb[sn]
            for r in range(24, min(32, ws.max_row)+1):
                vals = [f"{openpyxl.utils.get_column_letter(c)}:{ws.cell(r,c).value}" for c in range(1, 10) if ws.cell(r,c).value is not None]
                if vals: print(f"  [{sn}] R{r:03d}: " + " | ".join(vals))
    wb.close()

# ALL 36 HUB B LOCKOUT PAPERS
print("\n=== D. ALL 36 HUB B LOCKOUT PAPERS DATA AVAILABILITY AUDIT ===")
print("HUBB keys:", list(HUBB.keys()))
hubb_by_pmid = {}
for k, v in HUBB.items():
    if isinstance(v, list) and v and isinstance(v[0], dict) and "pmid" in v[0]:
        print(f"  HUBB[{k}]: len={len(v)}, sample_keys={list(v[0].keys())[:10]}")
        for item in v:
            hubb_by_pmid[str(item["pmid"])] = item

lock_list = [p for p in MANIFEST.get("papers", []) if p.get("hub") == "Hub_B_Omics_Lockout_W2"]
print(f"Total Hub_B_Omics_Lockout_W2 in MANIFEST: {len(lock_list)}")
for idx, p in enumerate(lock_list, 1):
    pmid = str(p.get("pmid"))
    hp = hubb_by_pmid.get(pmid, {})
    accs = p.get("lockout_accessions") or hp.get("lockout_accessions") or hp.get("hard_lockouts") or []
    xf = find_xml(pmid)
    print(f"\n[{idx:02d}] PMID={pmid} doi={p.get('doi')} yr={p.get('pub_year')} j={p.get('journal')} mo={hp.get('months_since_pub')} xlsx={len(p.get('xlsx_files', []))} accs={accs}")
    if xf:
        raw = Path(xf).read_text(errors="ignore")
        plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw))
        corrs = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0))).strip() for m in re.finditer(r"<corresp[^>]*>.*?</corresp>", raw, re.S)]
        print("  CORR:", corrs[:3])
        m = re.search(r"Data availability.{0,1200}", plain, re.I)
        if m:
            print("  DA:", m.group(0)[:750])
        else:
            for a in accs:
                aid = a.get("accession") if isinstance(a, dict) else str(a)
                m2 = re.search(r".{0,150}" + re.escape(aid) + r".{0,250}", plain, re.I)
                if m2:
                    print(f"  CTX[{aid}]:", m2.group(0))
        mirrors = sorted(set(re.findall(r"\b(?:ST\d{6}|MSV\d{9}|OEP\d{6}|OMIX\d{6}|CRA\d{6}|HRA\d{6}|GSE\d{5,7}|PXD\d{6}|PRJNA\d{5,8}|MTBLS\d{3,6}|zenodo\.\d+|10\.6084/m9\.figshare\.\d+)\b", plain, re.I)))
        print("  ALL_IDS:", mirrors[:20])
