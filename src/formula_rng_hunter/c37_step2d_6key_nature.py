#!/usr/bin/env python3
"""5-second direct check for 6 recent Nature/STTT/CellDeathDis papers in Labs 1, 2, 3 via curl + Crossref/EuropePMC."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"

TARGETS = [
    ("Lab1_QiubaiLi_AnbinHuang", "41290616", "10.1038/s41392-025-02487-2", "41392_2025_2487"),
    ("Lab2_PingLiu", "37500635", "10.1038/s41467-023-40286-x", "41467_2023_40286"),
    ("Lab2_PingLiu", "33033264", "10.1038/s41467-020-18893-9", "41467_2020_18893"),
    ("Lab3_NingWu", "39375351", "10.1038/s41467-024-53060-4", "41467_2024_53060"),
    ("Lab3_NingWu", "39168979", "10.1038/s41419-024-06992-0", "41419_2024_6992"),
    ("Lab3_NingWu", "33469162", "10.1038/s41423-020-00600-9", "41423_2020_600"),
]

rescued_total = 0
for lab, pmid, doi, pref in TARGETS:
    doi_enc = quote(doi, safe="")
    base = f"https://static-content.springer.com/esm/art%3A{doi_enc}/MediaObjects/"
    pdir = XLSX_ROOT / lab / f"{pmid}_{doi.replace('/', '_')}"
    found = []
    # Check MOESM1..10 using curl -sI (fast HEAD via curl)
    for k in range(1, 11):
        u = f"{base}{pref}_MOESM{k}_ESM.xlsx"
        cp = subprocess.run(["curl", "-sI", "--max-time", "6", "-A", UA, u], capture_output=True, text=True)
        status_line = cp.stdout.splitlines()[0] if cp.stdout else "ERR"
        if " 200" in status_line:
            pdir.mkdir(parents=True, exist_ok=True)
            dest = pdir / f"{pref}_MOESM{k}_ESM.xlsx"
            subprocess.run(["curl", "-sSL", "--max-time", "25", "-A", UA, "-o", str(dest), u], capture_output=True)
            if dest.exists() and dest.stat().st_size > 500 and dest.read_bytes()[:2] == b"PK":
                found.append(dest.name)
                rescued_total += 1
            else:
                dest.unlink(missing_ok=True)
        elif k == 1 and "ERR" in status_line:
            print(f"  CDN ERR on {pmid}: {cp.stderr[:80]}")
            break
    print(f"  {lab:26s} PMID={pmid} ({doi}): rescued {len(found)} -> {found}")

if rescued_total > 0:
    # Refresh step2_harvest_manifest.json final_disk_by_pmid!
    s2_path = OUT_DIR / "step2_harvest_manifest.json"
    S2 = json.loads(s2_path.read_text(encoding="utf-8"))
    S1 = json.loads((OUT_DIR / "step1_4labs_enumerated.json").read_text(encoding="utf-8"))
    disk_by_pmid = {}
    lab_disk = {}
    for lab in ("Lab1_QiubaiLi_AnbinHuang", "Lab2_PingLiu", "Lab3_NingWu", "Lab4_BiFengLiu_PengChen_YuXue"):
        ldir = XLSX_ROOT / lab
        pdirs = [d for d in sorted(ldir.glob("*")) if d.is_dir() and list(d.glob("*.xls*"))] if ldir.exists() else []
        xcnt = 0
        for d in pdirs:
            pm = d.name.split("_", 1)[0]
            fs = sorted(str(x) for x in d.glob("*.xls*"))
            disk_by_pmid[pm] = {"lab": lab, "files": fs}
            xcnt += len(fs)
        lab_disk[lab] = {"papers_with_xlsx": len(pdirs), "total_xlsx": xcnt}
    S2["final_disk_by_lab"] = lab_disk
    S2["final_disk_by_pmid"] = disk_by_pmid
    s2_path.write_text(json.dumps(S2, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Updated step2_harvest_manifest.json! New counts:", lab_disk)
