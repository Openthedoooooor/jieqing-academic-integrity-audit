#!/usr/bin/env python3
"""Quick check: (1) verify statcheck dict keys & all 14 NHST records;
(2) check if any Part-1 papers with 0 xlsx have .zip/.csv/.tsv Source Data on AWS S3."""

import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
S3_BUCKET = "https://pmc-oa-opendata.s3.amazonaws.com"

# 1. Inspect statcheck keys & raw results directly from stat_forensics
import sys
sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
import stat_forensics as sf

p1 = json.loads((BASE / "metadata/part1_harvest_manifest.json").read_text(encoding="utf-8"))
print("=== 1. STATCHECK RAW KEY CHECK ===")
tot_nhst = 0
for r in p1:
    xp = r.get("xml_path") or ""
    if not xp or not Path(xp).exists():
        continue
    raw = Path(xp).read_text(encoding="utf-8", errors="ignore")
    try:
        root = ET.fromstring(raw)
        txt = "\n".join(" ".join(t.strip() for t in el.itertext() if t and t.strip()) for tag in ("abstract", "body") for el in root.findall(f".//{tag}"))
    except Exception:
        txt = raw
    hits = sf.run_statcheck(txt, alpha=0.05)
    if hits:
        tot_nhst += len(hits)
        print(f"  [{r['lab_id']}] {r['pmcid']} ({r['journal']} {r['year']}) -> {len(hits)} stats")
        for h in hits:
            print("    ", h)
print(f"Total NHST stats across 86 XMLs: {tot_nhst}")

# 2. Check S3 .zip files for Part-1 papers that had 0 xlsx
print("\n=== 2. CHECKING PART-1 S3 .ZIP SOURCE DATA ARCHIVES ===")
zip_cands = []
for r in p1:
    if r["xlsx_files"] or not r["pmcid"]:
        continue
    url = f"{S3_BUCKET}/?list-type=2&prefix={r['pmcid']}."
    res = subprocess.run(["curl", "-sS", "--max-time", "12", url], capture_output=True, text=True)
    if "<ListBucketResult" not in res.stdout:
        continue
    root = ET.fromstring(res.stdout)
    ns = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
    zips = []
    for c in root.findall("s3:Contents", ns):
        k = c.findtext("s3:Key", "", ns)
        sz = int(c.findtext("s3:Size", "0", ns) or 0)
        if k.lower().endswith(".zip") and sz <= 60 * 1024 * 1024:
            zips.append((k, sz))
    if zips:
        zip_cands.append((r["lab_id"], r["pmcid"], r["journal"], r["year"], zips))
        print(f"  [{r['lab_id']}] {r['pmcid']} ({r['journal']} {r['year']}): {zips}")
print(f"Total Part-1 papers with S3 .zip archives: {len(zip_cands)}")
