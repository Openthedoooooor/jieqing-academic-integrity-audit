import csv
import glob
import json
import os
import re

OUT_DIR = r"d:\coding\论文审查\reports\cluster_C142_jsu_hubu_nfu_swmu"
os.makedirs(OUT_DIR, exist_ok=True)

dois = set()
pmids = set()
pmcids = set()

def norm_doi(s):
    if not s:
        return ""
    s = s.strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s.strip().rstrip(".,;")

def norm_pmid(s):
    if not s:
        return ""
    m = re.search(r"\b(\d{5,9})\b", str(s))
    return m.group(1) if m else ""

def norm_pmcid(s):
    if not s:
        return ""
    m = re.search(r"\b(PMC\d{5,9})\b", str(s), re.I)
    return m.group(1).upper() if m else ""

def harvest_csv(path):
    cnt = 0
    try:
        with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cnt += 1
                for k, v in row.items():
                    kl = (k or "").lower()
                    if not v:
                        continue
                    if "doi" in kl:
                        d = norm_doi(v)
                        if d.startswith("10."):
                            dois.add(d)
                    if "pmid" in kl and "pmcid" not in kl:
                        p = norm_pmid(v)
                        if p:
                            pmids.add(p)
                    if "pmcid" in kl or "pmc_id" in kl or kl == "pmc":
                        c = norm_pmcid(v)
                        if c:
                            pmcids.add(c)
    except Exception as e:
        print(f"WARN {path}: {e}")
    return cnt

files = [
    r"d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv",
]
files += glob.glob(r"d:\coding\论文审查\reports\cluster_C128_*\*.csv")
files += glob.glob(r"d:\coding\论文审查\reports\**\verified*.csv", recursive=True)
files += glob.glob(r"d:\coding\论文审查\reports\**\intl_control*.csv", recursive=True)
files += glob.glob(r"d:\coding\论文审查\reports\**\international_control*.csv", recursive=True)

seen_files = set()
for fp in files:
    ap = os.path.abspath(fp)
    if ap in seen_files or not os.path.isfile(ap):
        continue
    seen_files.add(ap)
    harvest_csv(ap)

# Explicitly ensure C128 seeds are excluded
for d in [
    "10.1038/s41467-021-21133-3",
    "10.1038/s41467-025-67877-0",
    "10.1038/s42003-025-07718-4",
    "10.1038/s41467-024-44753-x",
    "10.1038/s43587-023-00549-0",
]:
    dois.add(d.lower())
for c in ["PMC7865028", "PMC12855196", "PMC11865513", "PMC10781958", "PMC10947366"]:
    pmcids.add(c)

out = {
    "source_files_count": len(seen_files),
    "excluded_dois": sorted(dois),
    "excluded_pmids": sorted(pmids),
    "excluded_pmcids": sorted(pmcids),
}
out_path = os.path.join(OUT_DIR, "excluded_ids.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(f"Files: {len(seen_files)} | DOIs: {len(dois)} | PMIDs: {len(pmids)} | PMCIDs: {len(pmcids)}")
