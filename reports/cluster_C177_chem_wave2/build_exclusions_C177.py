import csv, json, re
from pathlib import Path

ROOT = Path(r"d:\coding\论文审查")
OUT_DIR = ROOT / "reports" / "cluster_C177_chem_wave2"
OUT_DIR.mkdir(parents=True, exist_ok=True)
(OUT_DIR / "evidence").mkdir(exist_ok=True)

dois = set()
pmids = set()
pmcids = set()

def add_id(doi="", pmid="", pmcid=""):
    d = str(doi or "").strip().lower()
    for p in ("https://doi.org/", "http://doi.org/", "doi:"):
        if d.startswith(p):
            d = d[len(p):].strip()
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

def scan_text_for_dois(path):
    try:
        txt = path.read_text(encoding="utf-8", errors="ignore")
        found = re.findall(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", txt)
        for d in found:
            d = d.rstrip(".,;:)'\"]}")
            add_id(doi=d)
        return len(found)
    except Exception as e:
        print(f"WARN {path}: {e}")
        return 0

sources = []

# 1. Fixed master files
fixed = [
    ROOT / "ledger" / "macro_analysis" / "live_unique_l1_papers_master.csv",
    ROOT / "data" / "external" / "audit_science" / "findings_all_dedup.csv",
    ROOT / "reports" / "cluster_C153_materials_chem_w2" / "verified_new_hits.csv",
    ROOT / "reports" / "cluster_C167_chem_top4_r1" / "verified_new_hits.csv",
]
for p in fixed:
    if p.exists():
        n = scan_csv(p)
        sources.append({"file": str(p), "rows": n})

# 2. C167 manifest/scan files (exclude ALL C167 manifest DOIs!)
c167_dir = ROOT / "reports" / "cluster_C167_chem_top4_r1"
for name in ["scan_results_C167.json", "fetch_manifest_C167.py", "alerts_C167.json", "exclusions_C167.json"]:
    p = c167_dir / name
    if p.exists():
        if name == "exclusions_C167.json":
            data = json.load(open(p, encoding="utf-8"))
            for x in data.get("dois", []):
                add_id(doi=x)
            for x in data.get("pmids", []):
                add_id(pmid=x)
            for x in data.get("pmcids", []):
                add_id(pmcid=x)
            sources.append({"file": str(p), "rows": len(data.get("dois", []))})
        else:
            n = scan_text_for_dois(p)
            sources.append({"file": str(p), "rows": n})

# 3. All verified*.csv and relevant prior cluster CSVs in reports/
reports_dir = ROOT / "reports"
for p in reports_dir.rglob("*.csv"):
    name_l = p.name.lower()
    parent_l = str(p.parent).lower()
    if "cluster_c177" in parent_l:
        continue
    if (
        name_l.startswith("verified")
        or any(tag in parent_l for tag in ["c92", "c152", "c153", "c167", "m5", "pku", "thu", "tsinghua", "nju", "nanjing", "xmu", "xiamen", "nankai", "ustc", "zju", "fudan"])
    ):
        n = scan_csv(p)
        sources.append({"file": str(p), "rows": n})

# 4. Explicit hardcode of known seed DOIs
for d in [
    "10.1038/s41467-026-73953-w",  # Dongliang Chao seed
    "10.1038/s41467-025-66970-8",  # Tingwei He seed
    "10.1038/s41557-026-02283-7",  # Shu-Hong Yu C153 seed
    "10.1038/s44160-022-00167-5",  # Shu-Hong Yu C167 hit
    "10.1038/s41467-025-63839-8",  # C167 hit
    "10.1038/s41467-026-78320-3",  # C167 hit
    "10.1038/s41467-026-76427-1",  # C167 hit
]:
    add_id(doi=d)

out = {
    "doi_count": len(dois),
    "pmid_count": len(pmids),
    "pmcid_count": len(pmcids),
    "source_files": len(sources),
    "dois": sorted(dois),
    "pmids": sorted(pmids),
    "pmcids": sorted(pmcids),
}
out_path = OUT_DIR / "exclusions_C177.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(f"WROTE {out_path}: {len(dois)} DOIs, {len(pmids)} PMIDs, {len(pmcids)} PMCIDs from {len(sources)} files")
