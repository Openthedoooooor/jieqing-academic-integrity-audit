#!/usr/bin/env python3
"""
Cluster C139 Step 0: Collect ALL prior PMIDs and DOIs from local reports/ (C1..C138+)
so C139 achieves strict 0% overlap across the entire project.
"""
import json
import re
from pathlib import Path

REPORTS_DIR = Path(r"d:\coding\论文审查\reports")
OUT_LOCAL = Path(r"C:\Users\<USER>\.gemini\antigravity\brain\4c4a4ec6-9507-4f93-b3e6-b2cc68e2d4a5\scratch\c139_local_exclusions.json")

pmid_re = re.compile(r"\b(?:PMID[:\s]*|\"pmid\":\s*\"?)(\d{7,8})\b", re.I)
csv_pmid_re = re.compile(r"(?:^|,)(\d{8})(?:,|$)", re.M)
doi_re = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>),;\]}]+)", re.I)

pmids = set()
dois = set()
files_scanned = 0

for fp in REPORTS_DIR.rglob("*"):
    if not fp.is_file():
        continue
    if "cluster_C139" in str(fp):
        continue
    if fp.suffix.lower() not in (".json", ".csv", ".md", ".txt", ".tsv"):
        continue
    if fp.stat().st_size > 25 * 1024 * 1024:
        continue
    files_scanned += 1
    try:
        txt = fp.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        continue
    for m in pmid_re.findall(txt):
        pmids.add(m)
    if fp.suffix.lower() == ".csv":
        for m in csv_pmid_re.findall(txt):
            pmids.add(m)
    for d in doi_re.findall(txt):
        d = d.rstrip(".,;:")
        dois.add(d.lower())

OUT_LOCAL.parent.mkdir(parents=True, exist_ok=True)
OUT_LOCAL.write_text(json.dumps({
    "files_scanned": files_scanned,
    "pmids": sorted(pmids),
    "dois": sorted(dois),
}, indent=2), encoding="utf-8")
print(f"C139 Step 0 local exclusions complete: {files_scanned} files -> {len(pmids)} PMIDs, {len(dois)} DOIs -> {OUT_LOCAL}")
