#!/usr/bin/env python3
import csv
import glob
import json
import os
import re

DOIS, PMIDS, PMCIDS = set(), set(), set()


def norm_doi(x):
    if not x:
        return ""
    x = str(x).strip().lower()
    x = re.sub(r"^https?://(dx\.)?doi\.org/", "", x)
    return x.strip(" .;,)(")


def norm_pmid(x):
    if not x:
        return ""
    m = re.search(r"(\d{6,9})", str(x))
    return m.group(1) if m else ""


def norm_pmc(x):
    if not x:
        return ""
    m = re.search(r"(PMC\d{5,9})", str(x), re.I)
    return m.group(1).upper() if m else ""


def main():
    base = r"d:\coding\论文审查"
    patterns = [
        os.path.join(base, "ledger", "macro_analysis", "live_unique_l1_papers_master.csv"),
        os.path.join(base, "data", "external", "audit_science", "findings_all_dedup.csv"),
        os.path.join(base, "reports", "**", "verified*.csv"),
        os.path.join(base, "reports", "**", "intl_control_hits*.csv"),
    ]
    files = []
    for p in patterns:
        files.extend(glob.glob(p, recursive=True))
    files = sorted(set(files))

    for f in files:
        try:
            with open(f, "r", encoding="utf-8-sig", errors="replace") as fh:
                reader = csv.DictReader(fh)
                for row in reader:
                    for k, v in row.items():
                        if not k or not v:
                            continue
                        kl = k.lower()
                        if "doi" in kl:
                            d = norm_doi(v)
                            if d and "/" in d and d.startswith("10."):
                                DOIS.add(d)
                        elif "pmcid" in kl or "pmc_id" in kl or kl == "pmc":
                            p = norm_pmc(v)
                            if p:
                                PMCIDS.add(p)
                        elif "pmid" in kl:
                            p = norm_pmid(v)
                            if p:
                                PMIDS.add(p)
                        else:
                            if "10." in v and "/" in v:
                                for m in re.findall(r"10\.\d{4,9}/[^\s,;\"<>)]+", v):
                                    d = norm_doi(m)
                                    if d:
                                        DOIS.add(d)
                            for m in re.findall(r"PMC\d{6,9}", v, re.I):
                                PMCIDS.add(m.upper())
        except Exception:
            pass

    # Also merge JSON exclusion sets from C166 & M11 if present
    for jf in [
        os.path.join(base, "reports", "cluster_C166_c157r1_gqchen_tcmhosps", "exclusion_set_C166.json"),
        os.path.join(base, "reports", "method_M11_tcm_clinical_netpharm", "exclusions_local_m11.json"),
    ]:
        if os.path.exists(jf):
            try:
                data = json.load(open(jf, "r", encoding="utf-8"))
                for d in data.get("dois", []):
                    dn = norm_doi(d)
                    if dn:
                        DOIS.add(dn)
                for p in data.get("pmids", []):
                    pn = norm_pmid(p)
                    if pn:
                        PMIDS.add(pn)
                for c in data.get("pmcids", []):
                    cn = norm_pmc(c)
                    if cn:
                        PMCIDS.add(cn)
            except Exception:
                pass

    out_dir = os.path.join(base, "reports", "cluster_C172_tcm_big4")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "exclusion_set_C172_local.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(
            {
                "source_files": len(files),
                "dois": sorted(DOIS),
                "pmids": sorted(PMIDS),
                "pmcids": sorted(PMCIDS),
            },
            fh,
        )
    print(f"Saved {out_path}")
    print(f"  source_files={len(files)}, dois={len(DOIS)}, pmids={len(PMIDS)}, pmcids={len(PMCIDS)}")


if __name__ == "__main__":
    main()
