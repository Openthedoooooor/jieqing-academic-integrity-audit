import csv
import json
import os
import re
from pathlib import Path

BASE = Path(r"d:\coding\论文审查")
OUT_DIR = BASE / "reports" / "cluster_C155_geo_gsa_trilogy_4ag" / "data"
OUT_DIR.mkdir(parents=True, exist_ok=True)

pmids = set()
pmcids = set()
dois = set()

def norm_pmid(v):
    s = str(v or "").strip()
    m = re.search(r"(\d{6,9})", s)
    return m.group(1) if m else ""

def norm_pmcid(v):
    s = str(v or "").strip().upper()
    m = re.search(r"(PMC\d+)", s)
    return m.group(1) if m else ""

def norm_doi(v):
    s = str(v or "").strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s if s.startswith("10.") else ""

def ingest_csv(path: Path):
    if not path.exists():
        return 0
    cnt = 0
    with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cnt += 1
            for k, v in row.items():
                kl = (k or "").lower()
                if "pmid" in kl:
                    p = norm_pmid(v)
                    if p: pmids.add(p)
                elif "pmcid" in kl or "pmc_id" in kl:
                    pm = norm_pmcid(v)
                    if pm: pmcids.add(pm)
                elif "doi" in kl:
                    d = norm_doi(v)
                    if d: dois.add(d)
    return cnt

sources = {}
for p in [
    BASE / "ledger" / "macro_analysis" / "live_unique_l1_papers_master.csv",
    BASE / "reports" / "cluster_C144_global_omics_c109r1" / "verified_new_hits.csv",
    BASE / "reports" / "cluster_C144_global_omics_c109r1" / "international_control_hits_c144.csv",
    BASE / "reports" / "cluster_C144_global_omics_c109r1" / "_exclusion_tmp.json",
]:
    if p.suffix == ".csv":
        sources[str(p.name)] = ingest_csv(p)
    elif p.suffix == ".json" and p.exists():
        data = json.loads(p.read_text(encoding="utf-8", errors="replace"))
        if isinstance(data, dict):
            for x in data.get("pmids", []):
                px = norm_pmid(x)
                if px: pmids.add(px)
            for x in data.get("pmcids", []):
                px = norm_pmcid(x)
                if px: pmcids.add(px)
            for x in data.get("dois", []):
                dx = norm_doi(x)
                if dx: dois.add(dx)
        sources[str(p.name)] = "json_merged"

# Also scan all verified_new_hits.csv and verified*.csv under reports/
for p in (BASE / "reports").glob("*/verified*.csv"):
    sources[f"{p.parent.name}/{p.name}"] = ingest_csv(p)

out = {
    "pmids": sorted(pmids),
    "pmcids": sorted(pmcids),
    "dois": sorted(dois),
    "counts": {
        "pmids": len(pmids),
        "pmcids": len(pmcids),
        "dois": len(dois),
    },
    "sources_count": len(sources),
}
out_path = OUT_DIR / "exclusion_c155.json"
out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
print(f"Wrote {out_path}: {out['counts']} from {len(sources)} sources")
