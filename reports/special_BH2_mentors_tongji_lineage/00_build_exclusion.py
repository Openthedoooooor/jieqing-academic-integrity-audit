import csv, json, glob, os, re

ROOT = r"d:\coding\论文审查"
OUT = os.path.join(ROOT, "reports", "special_BH2_mentors_tongji_lineage", "excl_local_bh2.json")

pmids, dois, pmcids = set(), set(), set()

def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d

def norm_pmid(p):
    if not p:
        return ""
    m = re.search(r"\d{5,9}", str(p))
    return m.group(0) if m else ""

def norm_pmcid(p):
    if not p:
        return ""
    m = re.search(r"PMC\d+", str(p), re.I)
    return m.group(0).upper() if m else ""

# 1. Master L1 CSV
master = os.path.join(ROOT, "ledger", "macro_analysis", "live_unique_l1_papers_master.csv")
if os.path.exists(master):
    with open(master, "r", encoding="utf-8-sig", errors="replace") as f:
        r = csv.DictReader(f)
        for row in r:
            for k, v in row.items():
                kl = (k or "").lower()
                if "pmid" in kl and v:
                    x = norm_pmid(v)
                    if x: pmids.add(x)
                elif "doi" in kl and v:
                    x = norm_doi(v)
                    if x and "/" in x: dois.add(x)
                elif "pmc" in kl and v:
                    x = norm_pmcid(v)
                    if x: pmcids.add(x)

# 2. All verified*.csv and intl_control*.csv across reports/
for pat in ["verified*.csv", "*control*.csv", "*hits*.csv"]:
    for path in glob.glob(os.path.join(ROOT, "reports", "**", pat), recursive=True):
        try:
            with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
                r = csv.DictReader(f)
                for row in r:
                    for k, v in row.items():
                        kl = (k or "").lower()
                        if kl in ("pmid", "paper_pmid") and v:
                            x = norm_pmid(v)
                            if x: pmids.add(x)
                        elif kl in ("doi", "paper_doi") and v:
                            x = norm_doi(v)
                            if x and "/" in x: dois.add(x)
                        elif kl in ("pmcid", "pmc_id") and v:
                            x = norm_pmcid(v)
                            if x: pmcids.add(x)
        except Exception:
            pass

# 3. C107, C131, C145, C148 manifests and summaries
for cdir in ["cluster_C107_pku_basic_ccmu_cams_amu", "cluster_C131_bohuang_amu_tju_dmu",
             "cluster_C145_cas_keyinsts_new", "cluster_C148_c131r12_zhuoweihu_sypu"]:
    base = os.path.join(ROOT, "reports", cdir)
    if not os.path.isdir(base):
        continue
    for path in glob.glob(os.path.join(base, "*.json")):
        try:
            txt = open(path, "r", encoding="utf-8", errors="replace").read()
            for m in re.findall(r'"pmid"\s*:\s*"?(\d{5,9})"?', txt, re.I):
                pmids.add(m)
            for m in re.findall(r'"doi"\s*:\s*"(10\.\d{4,9}/[^"]+)"', txt, re.I):
                dois.add(norm_doi(m))
            for m in re.findall(r'(PMC\d{6,9})', txt, re.I):
                pmcids.add(m.upper())
        except Exception:
            pass

out = {
    "pmids": sorted(pmids),
    "dois": sorted(dois),
    "pmcids": sorted(pmcids),
}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f)
print(f"Wrote {OUT}: pmids={len(pmids)}, dois={len(dois)}, pmcids={len(pmcids)}")
