import csv, json, os, re
from pathlib import Path

ROOT = Path(r"d:\coding\论文审查")
OUT_DIR = ROOT / "reports" / "cluster_C167_chem_top4_r1"
OUT_DIR.mkdir(parents=True, exist_ok=True)
(OUT_DIR / "evidence").mkdir(exist_ok=True)

dois = set()
pmids = set()
pmcids = set()

def add_id(doi="", pmid="", pmcid=""):
    d = str(doi or "").strip().lower()
    if d.startswith("https://doi.org/"):
        d = d[16:]
    elif d.startswith("http://doi.org/"):
        d = d[15:]
    elif d.startswith("doi:"):
        d = d[4:].strip()
    if d and d.startswith("10."):
        dois.add(d)
    p = re.sub(r"\D+", "", str(pmid or ""))
    if p:
        pmids.add(p)
    pm = str(pmcid or "").strip().upper()
    if pm.startswith("PMC") and pm[3:].isdigit():
        pmcids.add(pm)

def scan_csv(path):
    count = 0
    try:
        with open(path, "r", encoding="utf-8-sig", errors="ignore", newline="") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                return 0
            fmap = {k.lower().strip(): k for k in reader.fieldnames if k}
            doi_cols = [v for k, v in fmap.items() if "doi" in k]
            pmid_cols = [v for k, v in fmap.items() if "pmid" in k]
            pmcid_cols = [v for k, v in fmap.items() if "pmcid" in k or k == "pmc"]
            for row in reader:
                count += 1
                for c in doi_cols:
                    add_id(doi=row.get(c, ""))
                for c in pmid_cols:
                    add_id(pmid=row.get(c, ""))
                for c in pmcid_cols:
                    add_id(pmcid=row.get(c, ""))
    except Exception as e:
        print(f"WARN {path}: {e}")
    return count

sources = []
fixed = [
    ROOT / "ledger" / "macro_analysis" / "live_unique_l1_papers_master.csv",
    ROOT / "data" / "external" / "audit_science" / "findings_all_dedup.csv",
    ROOT / "reports" / "cluster_C153_materials_chem_w2" / "verified_new_hits.csv",
]
for p in fixed:
    if p.exists():
        n = scan_csv(p)
        sources.append({"file": str(p), "rows": n})

# Also scan all verified*.csv and C92/C153/M5 csvs in reports/
reports_dir = ROOT / "reports"
for p in reports_dir.rglob("*.csv"):
    name_l = p.name.lower()
    parent_l = str(p.parent).lower()
    if (
        "cluster_c167" in parent_l
    ):
        continue
    if (
        name_l.startswith("verified")
        or "c92" in parent_l
        or "c153" in parent_l
        or "m5" in parent_l
        or "nankai" in parent_l
        or "ustc" in parent_l
        or "zju" in parent_l
        or "fudan" in parent_l
    ):
        n = scan_csv(p)
        sources.append({"file": str(p), "rows": n})

out = {
    "doi_count": len(dois),
    "pmid_count": len(pmids),
    "pmcid_count": len(pmcids),
    "source_files": len(sources),
    "dois": sorted(dois),
    "pmids": sorted(pmids),
    "pmcids": sorted(pmcids),
}
out_path = OUT_DIR / "exclusions_C167.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(f"WROTE {out_path}: {len(dois)} DOIs, {len(pmids)} PMIDs, {len(pmcids)} PMCIDs from {len(sources)} files")
