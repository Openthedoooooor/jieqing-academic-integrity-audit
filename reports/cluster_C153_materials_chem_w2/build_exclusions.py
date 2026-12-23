import csv, glob, json, os, re

ROOT = r"d:\coding\论文审查"
OUT = os.path.join(ROOT, "reports", "cluster_C153_materials_chem_w2", "exclusions.json")

dois = set()
pmids = set()
pmcids = set()
sources = {}

def norm_doi(s):
    if not s:
        return None
    s = str(s).strip().lower()
    s = re.sub(r'^https?://(dx\.)?doi\.org/', '', s)
    s = re.sub(r'^doi:\s*', '', s)
    if s.startswith("10.") and "/" in s:
        return s.rstrip(".,;)")
    return None

def norm_pmid(s):
    if not s:
        return None
    s = str(s).strip()
    m = re.match(r'^(\d{5,9})$', s)
    return m.group(1) if m else None

def norm_pmcid(s):
    if not s:
        return None
    s = str(s).strip().upper()
    if re.match(r'^PMC\d{4,9}$', s):
        return s
    return None

def scan_csv(path, label):
    cnt = 0
    try:
        with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
            reader = csv.DictReader(f)
            for row in reader:
                for k, v in row.items():
                    if not k or not v:
                        continue
                    kl = k.lower()
                    if "doi" in kl:
                        d = norm_doi(v)
                        if d:
                            dois.add(d)
                            cnt += 1
                    elif "pmcid" in kl or "pmc_id" in kl:
                        p = norm_pmcid(v)
                        if p:
                            pmcids.add(p)
                    elif "pmid" in kl:
                        p = norm_pmid(v)
                        if p:
                            pmids.add(p)
    except Exception as e:
        print(f"WARN {path}: {e}")
    sources[label] = cnt

# Master L1 ledger
scan_csv(os.path.join(ROOT, "ledger", "macro_analysis", "live_unique_l1_papers_master.csv"), "master_l1")
# Audit.science
scan_csv(os.path.join(ROOT, "data", "external", "audit_science", "findings_all_dedup.csv"), "audit_science")

# All prior report verified hits
for p in glob.glob(os.path.join(ROOT, "reports", "*", "verified*.csv")):
    scan_csv(p, os.path.basename(os.path.dirname(p)) + "/" + os.path.basename(p))

# M5 denominators_snapshot.json
m5_snap = os.path.join(ROOT, "reports", "method_M5_pdf_vector_materials_chem_w2", "denominators_snapshot.json")
m5_cnt = 0
if os.path.exists(m5_snap):
    text = open(m5_snap, "r", encoding="utf-8", errors="replace").read()
    for m in re.findall(r'10\.\d{4,9}/[^\s"\',;)\]]+', text):
        d = norm_doi(m)
        if d:
            dois.add(d)
            m5_cnt += 1
sources["m5_denominators_snapshot"] = m5_cnt

# Also capture all C149/C150/C151/C152/M5 json files mentioning DOIs
for pat in ["*C149*", "*C150*", "*C152*", "method_M5_*"]:
    for p in glob.glob(os.path.join(ROOT, "reports", pat, "*.json")):
        if "exclusions" in p:
            continue
        text = open(p, "r", encoding="utf-8", errors="replace").read()
        for m in re.findall(r'10\.\d{4,9}/[^\s"\',;)\]]+', text):
            d = norm_doi(m)
            if d:
                dois.add(d)

payload = {
    "doi_count": len(dois),
    "pmid_count": len(pmids),
    "pmcid_count": len(pmcids),
    "dois": sorted(dois),
    "pmids": sorted(pmids),
    "pmcids": sorted(pmcids),
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(payload, f)
print(f"Wrote {OUT}: {len(dois)} DOIs, {len(pmids)} PMIDs, {len(pmcids)} PMCIDs")
