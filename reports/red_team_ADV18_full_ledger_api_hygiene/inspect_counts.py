import csv
import glob
import json
import os
import re
from collections import Counter

MASTER_CSV = r"d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv"
REPORTS_DIR = r"d:\coding\论文审查\reports"
OUT_DIR = r"d:\coding\论文审查\reports\red_team_ADV18_full_ledger_api_hygiene"
os.makedirs(OUT_DIR, exist_ok=True)

with open(MASTER_CSV, encoding="utf-8-sig", errors="replace") as f:
    rows = list(csv.DictReader(f))

print(f"MASTER TOTAL ROWS: {len(rows)}")
mod_counts = Counter(r.get("l1_modalities", "") for r in rows)
print("=== l1_modalities counts ===")
for k, v in mod_counts.most_common(30):
    print(f"  {v:4d}  {k}")

def norm_doi(d):
    if not d:
        return ""
    d = d.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    d = d.replace("doi:", "").strip()
    d = d.rstrip(".,;)")
    return d

def is_pure_omics(r):
    mod = (r.get("l1_modalities") or "").strip().lower()
    # Check exact pure omics single-modality label
    parts = [p.strip() for p in re.split(r"[;,|]", mod) if p.strip()]
    if not parts:
        return False
    return all("omics" in p for p in parts)

pure_omics_rows = [r for r in rows if is_pure_omics(r)]
print(f"\nPURE OMICS ROWS (all l1_modalities contain 'omics'): {len(pure_omics_rows)}")
for k, v in Counter(r.get("l1_modalities", "") for r in pure_omics_rows).most_common(20):
    print(f"  {v:4d}  {k}")

def extract_dois_from_file(path):
    dois = set()
    try:
        if path.endswith(".csv"):
            with open(path, encoding="utf-8-sig", errors="replace") as f:
                rd = csv.DictReader(f)
                for row in rd:
                    for k, v in row.items():
                        if k and "doi" in k.lower() and v:
                            for m in re.findall(r"10\.\d{4,9}/[^\s,;\"'<>]+", v):
                                dois.add(norm_doi(m))
        elif path.endswith(".json"):
            with open(path, encoding="utf-8", errors="replace") as f:
                txt = f.read()
            for m in re.findall(r"10\.\d{4,9}/[^\s,;\"'<>]+", txt):
                dois.add(norm_doi(m))
    except Exception as e:
        print(f"ERR {path}: {e}")
    return dois

# Collect checked DOIs strictly from ADV-5..17 output verdict/adjudicated/bib_lock files
checked_by_adv = {}
all_checked = set()
for d in sorted(glob.glob(os.path.join(REPORTS_DIR, "red_team_ADV*"))):
    name = os.path.basename(d)
    if name.startswith("red_team_ADV18"):
        continue
    d_set = set()
    files = []
    for pat in [
        "*verdicts*.csv",
        "*adjudicated*.csv",
        "*bib_lock*.json",
        "*manifest*.csv",
        "*sample*.csv",
        "*all12*.csv",
        "*target_110*.csv",
    ]:
        for fp in sorted(glob.glob(os.path.join(d, pat))):
            if fp in files:
                continue
            files.append(fp)
            s = extract_dois_from_file(fp)
            d_set |= s
            print(f"  {name}/{os.path.basename(fp)}: {len(s)} DOIs")
    checked_by_adv[name] = d_set
    all_checked |= d_set

master_dois = {norm_doi(r.get("doi", "")) for r in rows if norm_doi(r.get("doi", ""))}
pure_dois = {norm_doi(r.get("doi", "")) for r in pure_omics_rows if norm_doi(r.get("doi", ""))}
rows_no_doi = [r for r in rows if not norm_doi(r.get("doi", ""))]

print(f"\nMASTER unique DOIs: {len(master_dois)} | rows without DOI: {len(rows_no_doi)}")
print(f"ADV-5..17 unique DOIs (in manifests/verdicts): {len(all_checked)}")
print(f"ADV-5..17 overlap with MASTER: {len(all_checked & master_dois)}")
print(f"PURE OMICS unique DOIs: {len(pure_dois)}")
print(f"MASTER - PURE_OMICS: {len(master_dois - pure_dois)}")
print(f"MASTER - PURE_OMICS - ADV(5..17): {len(master_dois - pure_dois - all_checked)}")

rem_rows = [r for r in rows if not is_pure_omics(r) and norm_doi(r.get("doi", "")) not in all_checked]
print(f"REMAINING ROWS (non-pure-omics, not in ADV-5..17): {len(rem_rows)}")
print("=== Remaining rows top journals ===")
for k, v in Counter(r.get("journal", "") for r in rem_rows).most_common(15):
    print(f"  {v:4d}  {k}")
print("=== Remaining rows l1_modalities ===")
for k, v in Counter(r.get("l1_modalities", "") for r in rem_rows).most_common(15):
    print(f"  {v:4d}  {k}")
