#!/usr/bin/env python3
"""Quick <2s local scan of reports/, cohorts/, ledger/ for C1-C108 PMIDs & DOIs."""
import csv, json, os, re
from pathlib import Path

ROOT = Path(r"d:\coding\论文审查")
OUT = Path(r"C:\Users\<USER>\.gemini\antigravity\brain\083f1b72-99dc-4d78-8a84-a2c2ad9cd9f3\scratch\local_exclusions_c109.json")
OUT.parent.mkdir(parents=True, exist_ok=True)

re_doi = re.compile(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+")
re_pmid_kv = re.compile(r'pmid["\'\s:=,]+(\d{7,8})', re.I)

pmids, dois = set(), set()
n_files = 0
for sub in ("reports", "cohorts", "ledger"):
    base = ROOT / sub
    if not base.exists():
        continue
    for dp, dns, fns in os.walk(base):
        if "cluster_C109" in dp:
            continue
        for fn in fns:
            if not fn.endswith((".json", ".csv", ".md", ".tsv")):
                continue
            fl = fn.lower()
            if "exclus" in fl or fl.startswith("prior_") or "all_other_meta" in fl or "jieqing_papers" in fl:
                continue
            fp = Path(dp) / fn
            if fp.stat().st_size > 25_000_000:
                continue
            n_files += 1
            txt = fp.read_text(encoding="utf-8", errors="ignore")
            for m in re_doi.findall(txt):
                d = m.rstrip('.,;)]}"\'>`').lower()
                if len(d) > 8:
                    dois.add(d)
            for m in re_pmid_kv.findall(txt):
                pmids.add(m)
            if fn.endswith(".csv"):
                try:
                    rd = csv.DictReader(txt.splitlines())
                    if rd.fieldnames:
                        pc = [c for c in rd.fieldnames if c and "pmid" in c.lower()]
                        dc = [c for c in rd.fieldnames if c and "doi" in c.lower()]
                        for row in rd:
                            for c in pc:
                                v = (row.get(c) or "").strip()
                                if v.isdigit() and 7 <= len(v) <= 8:
                                    pmids.add(v)
                            for c in dc:
                                v = (row.get(c) or "").strip().lower()
                                if v.startswith("10."):
                                    dois.add(v.rstrip('.,;)]}"\'>`'))
                except Exception:
                    pass

OUT.write_text(json.dumps({
    "n_local_files": n_files,
    "local_pmids": sorted(pmids),
    "local_dois": sorted(dois),
}), encoding="utf-8")
print(f"LOCAL SCAN DONE: files={n_files}, pmids={len(pmids)}, dois={len(dois)}")
