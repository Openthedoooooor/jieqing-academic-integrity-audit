#!/usr/bin/env python3
import json, re, subprocess, sys
from pathlib import Path

work = Path("/home/auditor/audit_C169_hnu_neu_buct_njtech")
d, p, c = set(), set(), set()

def norm_doi(s):
    s = str(s).strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s.strip(" .,;")

sources = [
    work / "excl.json",
    Path("/home/auditor/audit_C161_ophthalmology_top4/global_exclusions.json"),
    Path("/home/auditor/audit_C161_ophthalmology_top4/local_extra_exclusions.json"),
    Path("/home/auditor/audit_C168_cardio_psych/local_extra_exclusions.json"),
]
for fn in sources:
    if not fn.exists():
        continue
    try:
        j = json.loads(fn.read_text(encoding="utf-8", errors="ignore"))
        if isinstance(j, dict):
            for x in j.get("dois", []):
                nd = norm_doi(x)
                if nd and "/" in nd:
                    d.add(nd)
            for x in j.get("pmids", []):
                sp = re.sub(r"\D", "", str(x))
                if sp:
                    p.add(sp)
            for x in j.get("pmcids", []):
                mc = str(x).strip().upper()
                if not mc.startswith("PMC") and mc.isdigit():
                    mc = "PMC" + mc
                if re.match(r"^PMC\d+$", mc):
                    c.add(mc)
        print(f"MERGED {fn.name}: running dois={len(d)} pmids={len(p)} pmcids={len(c)}", flush=True)
    except Exception as e:
        print(f"SKIP {fn}: {e}", flush=True)

out = {"dois": sorted(d), "pmids": sorted(p), "pmcids": sorted(c)}
(work / "excl.json").write_text(json.dumps(out), encoding="utf-8")
print(f"FINAL excl.json: {len(d)} dois, {len(p)} pmids, {len(c)} pmcids", flush=True)

for m in ["openpyxl", "xlrd", "scipy", "numpy", "requests", "fitz", "PIL"]:
    try:
        __import__(m)
        print(f"LIB {m}: OK", flush=True)
    except Exception as e:
        print(f"LIB {m}: MISS ({e})", flush=True)
