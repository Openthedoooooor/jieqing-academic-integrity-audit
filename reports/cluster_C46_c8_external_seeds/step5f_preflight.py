#!/usr/bin/env python3
"""2-second preflight: verify dedup of all 13 hits against C1-C45, inspect PMC13717252 R4..65, and dump exact omics_compliance schema & per-subcluster stats."""
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds")
raw = json.loads((OUT / "audit_results" / "c46_raw_forensics.json").read_text(encoding="utf-8"))
dedup = json.loads((OUT / "prior_clusters_dedup.json").read_text(encoding="utf-8"))
by_key = {r["key"]: r for r in raw["paper_results"]}

prior_dois = {d.lower() for d in dedup.get("dois", [])}
prior_pmcs = {p.upper() for p in dedup.get("pmcids", [])}
prior_pmids = {str(p) for p in dedup.get("pmids", [])}

HITS13 = [
    "PMC9613917", "PMID_32694659", "PMC8484272", "PMC8697348",
    "PMC11638077", "PMC11399312", "PMC8373378", "PMC9788760", "PMC6994828", "PMC11265467",
    "PMC13717252", "PMC13009470", "PMC13243562",
]

print("=== 1. STRICT DEDUP CHECK AGAINST C1..C45 & TRIGGER SEEDS ===")
for k in HITS13:
    r = by_key.get(k)
    if not r:
        print(f"  MISSING: {k}")
        continue
    d = (r.get("doi") or "").lower()
    pmc = (r.get("pmcid") or "").upper()
    pmid = str(r.get("pmid") or "")
    in_p = (d in prior_dois) or (pmc in prior_pmcs) or (pmid in prior_pmids) or bool(r.get("in_prior_clusters"))
    print(f"  {k:13s} | {r['subcluster']:27s} | DOI={d:30s} | PMID={pmid:9s} | seed={r.get('is_trigger_seed')} | PRIOR_OVERLAP={in_p} | year={r.get('year')} | j={r.get('journal')}")

print("\n=== 2. PMC13717252 (Jun Zhu Cancer Sci 2026) R4..R65 Col L (IFN-g Base) vs Col N (IL-10 Base) ===")
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
xf = next((OUT / "harvest" / "C46_C_PKU_CancerHosp" / "PMC13717252").rglob("*CAS-9999-0-s005*.xlsx"))
with zipfile.ZipFile(xf, "r") as z:
    sst = ["".join(t.text or "" for t in si.findall(".//m:t", NS))
           for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(".//m:si", NS)]
    sh = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    cells = {}
    for c in sh.findall(".//m:c", NS):
        m = re.match(r"^([A-Z]+)(\d+)$", c.attrib.get("r", ""))
        if not m:
            continue
        t = c.attrib.get("t", "")
        vel = c.find("m:v", NS)
        vt = vel.text if vel is not None else None
        if t == "s" and vt and vt.isdigit():
            vt = sst[int(vt)]
        cells[(m.group(1), int(m.group(2)))] = vt
    eq_1_50, tot_1_50 = 0, 0
    eq_51_61, tot_51_61 = 0, 0
    eq_62_plus, tot_62_plus = 0, 0
    for rnum in range(4, 90):
        l = cells.get(("L", rnum))
        n = cells.get(("N", rnum))
        a = cells.get(("A", rnum))
        if not a:
            continue
        if l not in (None, "NA", "") and n not in (None, "NA", ""):
            same = (l == n)
            if rnum <= 53:
                tot_1_50 += 1
                eq_1_50 += int(same)
            elif 54 <= rnum <= 64:
                tot_51_61 += 1
                eq_51_61 += int(same)
            else:
                tot_62_plus += 1
                eq_62_plus += int(same)
    print(f"  Rows 4..53 (Pts 1..50): {eq_1_50}/{tot_1_50} identical")
    print(f"  Rows 54..64 (Pts 51..61): {eq_51_61}/{tot_51_61} identical")
    print(f"  Rows 65+ (Pts 62+): {eq_62_plus}/{tot_62_plus} identical")
    for rnum in [4, 5, 6, 7, 52, 53, 54, 64, 65, 66, 67]:
        print(f"    R{rnum:2d} Pt={cells.get(('A',rnum))}({cells.get(('B',rnum))}): L(IFNg_base)={cells.get(('L',rnum))} | M(IFNg_post)={cells.get(('M',rnum))} | N(IL10_base)={cells.get(('N',rnum))} | O(IL10_post)={cells.get(('O',rnum))}")

print("\n=== 3. EXACT OMICS_COMPLIANCE SCHEMA & COUNTS ===")
for r in raw["paper_results"]:
    if r.get("omics_compliance"):
        print("  Sample omics_compliance:", json.dumps(r["omics_compliance"], ensure_ascii=False)[:300])
        break
sub_counts = {}
for r in raw["paper_results"]:
    if r.get("is_trigger_seed"):
        continue
    om = r.get("omics_compliance") or {}
    # Find status field
    st = om.get("compliance_status") or om.get("verdict") or om.get("status") or om.get("category") or str(list(om.keys()))
    sub_counts.setdefault(r["subcluster"], {})[st] = sub_counts.get(r["subcluster"], {}).get(st, 0) + 1
for sc, d in sorted(sub_counts.items()):
    print(f"  {sc}: {d}")
