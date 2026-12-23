#!/usr/bin/env python3
"""Build local exclusion shield for BH-3 from master ledger, C107, C131, C145, C148, and all verified*.csv."""
import csv
import json
import os
import re
from pathlib import Path

ROOT = Path(r"d:\coding\论文审查")
OUT = ROOT / "reports" / "special_BH3_disciples_labs" / "bh3_local_exclusion.json"

pmids = set()
dois = set()
pmcids = set()

def norm_doi(s):
    if not s:
        return ""
    s = str(s).strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s.strip()

def norm_pmid(s):
    if not s:
        return ""
    m = re.search(r"\b(\d{6,9})\b", str(s))
    return m.group(1) if m else ""

def norm_pmcid(s):
    if not s:
        return ""
    m = re.search(r"(PMC\d{5,9})", str(s), re.I)
    return m.group(1).upper() if m else ""

def add_from_csv(path):
    cnt = 0
    try:
        with open(path, "r", encoding="utf-8-sig", errors="ignore") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cnt += 1
                for k, v in row.items():
                    if not k or not v:
                        continue
                    kl = k.lower()
                    if "pmid" in kl and "pmcid" not in kl:
                        p = norm_pmid(v)
                        if p: pmids.add(p)
                    elif "pmcid" in kl:
                        c = norm_pmcid(v)
                        if c: pmcids.add(c)
                    elif "doi" in kl:
                        d = norm_doi(v)
                        if d and d.startswith("10."): dois.add(d)
    except Exception:
        pass
    return cnt

# 1. Master ledger
master_csv = ROOT / "ledger" / "macro_analysis" / "live_unique_l1_papers_master.csv"
n_master = add_from_csv(master_csv) if master_csv.exists() else 0

# 2. Specific required clusters (summary JSONs + all CSVs)
specific_clusters = [
    "cluster_C107_pku_basic_ccmu_cams_amu",
    "cluster_C131_bohuang_amu_tju_dmu",
    "cluster_C145_cas_keyinsts_new",
    "cluster_C148_c131r12_zhuoweihu_sypu",
]
c_stats = {}
for cname in specific_clusters:
    cdir = ROOT / "reports" / cname
    if not cdir.exists():
        continue
    before_p, before_d = len(pmids), len(dois)
    for fp in cdir.rglob("*"):
        if fp.suffix.lower() == ".csv":
            add_from_csv(fp)
        elif fp.suffix.lower() == ".json" and "exclusion" not in fp.name.lower():
            try:
                txt = fp.read_text(encoding="utf-8", errors="ignore")
                for m in re.findall(r'"pmid"\s*:\s*"?(\d{6,9})"?', txt):
                    pmids.add(m)
                for m in re.findall(r'"pmcid"\s*:\s*"(PMC\d{5,9})"', txt, re.I):
                    pmcids.add(m.upper())
                for m in re.findall(r'"doi"\s*:\s*"(10\.[^"\s]+)"', txt, re.I):
                    dois.add(norm_doi(m))
            except Exception:
                pass
    c_stats[cname] = {"added_pmids": len(pmids) - before_p, "added_dois": len(dois) - before_d}

# 3. Also pull all verified*.csv across reports/
n_vcsv = 0
for fp in (ROOT / "reports").rglob("verified*.csv"):
    add_from_csv(fp)
    n_vcsv += 1

# 4. Known Bo Huang 6 L1 seeds explicitly recorded
bo_huang_l1_seeds = {
    "36471170": "10.1038/s41590-022-01365-1",  # 2023 Nat Immunol (+3/+1.5/+1.4 shifts)
    "38263463": "10.1038/s41590-023-01738-0",  # 2024 Nat Immunol (+90/+300 shifts)
    "35292781": "10.1038/s41556-022-00857-4",  # 2022 NCB (+1/-3/-3 shifts)
    "32286295": "10.1038/s41467-020-15636-8",  # 2020 Nat Commun (39 midpoints)
    "31844113": "10.1038/s41467-019-13700-6",  # 2019 Nat Commun (119 midpoints, last=Zhuo-Wei Hu)
}
for p, d in bo_huang_l1_seeds.items():
    pmids.add(p)
    dois.add(norm_doi(d))

out_data = {
    "source_master_rows": n_master,
    "verified_csv_files": n_vcsv,
    "specific_clusters": c_stats,
    "bo_huang_known_l1_pmids": list(bo_huang_l1_seeds.keys()),
    "pmids": sorted(pmids),
    "dois": sorted(dois),
    "pmcids": sorted(pmcids),
}
OUT.write_text(json.dumps(out_data, indent=2), encoding="utf-8")
print(f"Saved {OUT}: {len(pmids)} PMIDs, {len(dois)} DOIs, {len(pmcids)} PMCIDs (master_rows={n_master}, vcsvs={n_vcsv})")
print("Specific clusters added:", c_stats)
