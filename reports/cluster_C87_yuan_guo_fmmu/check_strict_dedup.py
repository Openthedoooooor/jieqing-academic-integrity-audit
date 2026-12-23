#!/usr/bin/env python3
"""Check EXACTLY which of the 28 skipped Feifan Guo / Fei Xiao papers were ACTUALLY audited (in harvest/ or verified_hits or summary) vs only in raw discovery portfolios! Also check why Commun Biol PMC9840628 had 0 xlsx."""
import csv
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C87_yuan_guo_fmmu"

# 1. Build STRICTLY AUDITED index (harvest/ dirs, verified_hits CSVs, summary JSONs, manifest records with auditable/xlsx/xml!)
strict_dois, strict_pmcs, strict_pmids = set(), set(), set()
for cdir in sorted(ROOT.glob("cluster_C*")):
    if not cdir.is_dir() or cdir.name == OUT.name:
        continue
    # All hit CSVs
    for p in cdir.glob("*hit*.csv"):
        try:
            with p.open("r", encoding="utf-8-sig", errors="ignore") as f:
                for row in csv.DictReader(f):
                    for k, v in row.items():
                        if not k or not v: continue
                        kl = k.lower()
                        if "doi" in kl and "/" in v: strict_dois.add(v.strip().lower().replace("https://doi.org/", ""))
                        elif "pmc" in kl and v.strip().upper().startswith("PMC"): strict_pmcs.add(v.strip().upper())
                        elif "pmid" in kl and v.strip().isdigit(): strict_pmids.add(v.strip())
        except Exception:
            pass
    # All harvest/ subdirs & files on disk!
    for hsub in [cdir / "harvest", cdir / "papers", cdir / "downloads", cdir / "xlsx", cdir / "source_data"]:
        if not hsub.exists(): continue
        for p in hsub.rglob("*"):
            nm = p.name
            m = re.search(r"(PMC\d{5,9})", nm, re.I)
            if m: strict_pmcs.add(m.group(1).upper())
            m2 = re.search(r"PMID[_-]?(\d{6,9})", nm, re.I)
            if m2: strict_pmids.add(m2.group(1))
    # All audit_results raw_forensics / summary JSONs (actually audited records!)
    for p in list(cdir.glob("*summary*.json")) + list(cdir.glob("audit_results/*raw*.json")):
        if p.stat().st_size > 25_000_000: continue
        try:
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.finditer(r"10\.\d{4,9}/[^\s\"'<>\\,]+", txt):
                strict_dois.add(m.group(0).lower().rstrip(".)];"))
            for m in re.finditer(r"\bPMC\d{5,9}\b", txt):
                strict_pmcs.add(m.group(0).upper())
        except Exception:
            pass

print(f"STRICTLY AUDITED across C1-C86: {len(strict_dois)} DOIs, {len(strict_pmcs)} PMCs, {len(strict_pmids)} PMIDs")

# Check Nature Commun Biol page for PMC9840628 (10.1038/s42003-023-04425-w)
req = urllib.request.Request("https://www.nature.com/articles/s42003-023-04425-w", headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
links = sorted(set(re.findall(r'https?://[^"\'\s<>]+\.(?:xlsx|xls|zip|rar)', html, re.I)))
print(f"\nPMC9840628 (Commun Biol 2023) Nature links ({len(links)}):")
for l in links[:15]:
    print(" ", l)
