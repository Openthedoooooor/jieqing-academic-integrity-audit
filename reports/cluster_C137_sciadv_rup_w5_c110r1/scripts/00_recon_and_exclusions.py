#!/usr/bin/env python3
"""
Step 0 (C137): Recon R2 forensic tools, ICLAC v14, RW SQLite, and harvest an EXHAUSTIVE
global exclusion index of ALL PMCIDs, PMIDs, and DOIs across EVERY prior audit directory
under /home/auditor/10T3/paper_audit/ (C1..C136 + all sweeps) so Cluster C137 has 0.00% overlap!
"""
import os, re, json, glob, csv, sqlite3
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = ROOT / "cluster_C137_sciadv_rup_w5_c110r1"
META = BASE / "metadata"
for d in ["metadata", "results", "scripts", "xlsx_arm1a_sciadv", "xlsx_arm1b_rup", "xlsx_arm1c_ctrl", "xlsx_arm2_hubs", "pmc_xml_arm2"]:
    (BASE / d).mkdir(parents=True, exist_ok=True)

pmc_re = re.compile(r"\bPMC\d{6,9}\b", re.I)
doi_re = re.compile(r"\b10\.\d{4,9}/[^\s\"',;<>\]\)]+", re.I)

excl_pmc, excl_pmid, excl_doi = set(), set(), set()
scanned_dirs = 0
scanned_files = 0

# 1. Start with C110's already-comprehensive global_exclusions.json if available
c110_excl = ROOT / "cluster_C110_elife_embo_w4_ge_yang" / "metadata" / "global_exclusions.json"
if c110_excl.exists():
    d = json.load(open(c110_excl))
    excl_pmc.update(str(x).upper() for x in d.get("pmcids", []))
    excl_pmid.update(str(x) for x in d.get("pmids", []))
    excl_doi.update(str(x).lower().strip().rstrip(".") for x in d.get("dois", []))
    print(f"Loaded C110 base exclusions: {len(excl_pmc)} PMCIDs, {len(excl_pmid)} PMIDs, {len(excl_doi)} DOIs", flush=True)

# 2. Scan ALL directories under ROOT (excluding C137 itself and giant binary/venv dirs)
skip_top = {"cluster_C137_sciadv_rup_w5_c110r1", "vector_excel", "omics_r2", "text_citation", "venv", ".cache"}
for entry in sorted(ROOT.iterdir()):
    if not entry.is_dir() or entry.name in skip_top:
        continue
    scanned_dirs += 1
    # Check subdirectory names (often PMCxxxxxxx / PMID_xxxxxxx) up to depth 3
    for sub in entry.glob("*"):
        if sub.is_dir():
            m = pmc_re.search(sub.name)
            if m: excl_pmc.add(m.group(0).upper())
            if sub.name.startswith("PMID_") and sub.name[5:].isdigit():
                excl_pmid.add(sub.name[5:])
            # Depth 2 (e.g. xlsx_arm1_elife/PMC...)
            if any(k in sub.name.lower() for k in ["xlsx", "pmc", "xml", "supp", "arm", "hub", "data"]):
                for s2 in sub.glob("*"):
                    m2 = pmc_re.search(s2.name)
                    if m2: excl_pmc.add(m2.group(0).upper())
                    if s2.name.startswith("PMID_") and s2.name[5:].isdigit():
                        excl_pmid.add(s2.name[5:])
                    if s2.is_dir() and not m2:
                        for s3 in s2.glob("*"):
                            m3 = pmc_re.search(s3.name)
                            if m3: excl_pmc.add(m3.group(0).upper())
                            if s3.name.startswith("PMID_") and s3.name[5:].isdigit():
                                excl_pmid.add(s3.name[5:])
    # Scan lightweight metadata/results CSV & JSON files (<= 15 MB)
    for pat in ["*.csv", "*.json", "results/*.csv", "results/*.json", "metadata/*.csv", "metadata/*.json"]:
        for fp in entry.glob(pat):
            if not fp.is_file() or fp.stat().st_size > 15_000_000:
                continue
            if any(bad in fp.name.lower() for bad in ["raw_excel_audit", "global_exclusions"]):
                continue
            scanned_files += 1
            try:
                txt = fp.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for m in pmc_re.findall(txt):
                excl_pmc.add(m.upper())
            for m in doi_re.findall(txt):
                d_clean = m.lower().rstrip(".,;:\"')]} ")
                if len(d_clean) >= 8:
                    excl_doi.add(d_clean)
            if fp.suffix.lower() == ".csv":
                try:
                    for row in csv.DictReader(txt.splitlines()):
                        for k, v in row.items():
                            if not k or not v: continue
                            kl = k.lower()
                            if "pmid" in kl and str(v).strip().isdigit():
                                excl_pmid.add(str(v).strip())
                            elif "pmcid" in kl or "paper_id" in kl:
                                vv = str(v).strip()
                                if vv.upper().startswith("PMC"): excl_pmc.add(vv.upper())
                                elif vv.startswith("PMID_") and vv[5:].isdigit(): excl_pmid.add(vv[5:])
                except Exception:
                    pass
            elif fp.suffix.lower() == ".json":
                for pm in re.findall(r'"pmid"\s*:\s*"?(\d{7,9})"?', txt):
                    excl_pmid.add(pm)

out_excl = {
    "scanned_dirs": scanned_dirs,
    "scanned_files": scanned_files,
    "n_pmcids": len(excl_pmc),
    "n_pmids": len(excl_pmid),
    "n_dois": len(excl_doi),
    "pmcids": sorted(excl_pmc),
    "pmids": sorted(excl_pmid),
    "dois": sorted(excl_doi),
}
json.dump(out_excl, open(META / "global_exclusions.json", "w"), indent=1)

# 3. Recon existing R2 tool modules (excel_forensics, formula_rng_hunter, iclac, statcheck)
tools_found = {}
for name, pat in [
    ("excel_forensics", "**/excel_forensics*.py"),
    ("formula_rng_hunter", "**/excel_formula_rng_hunter*.py"),
    ("iclac", "**/*iclac*"),
    ("statcheck", "**/*statcheck*.py"),
    ("libreoffice", None),
]:
    if pat:
        hits = []
        for top in sorted(ROOT.iterdir()):
            if top.is_dir() and top.name != "cluster_C137_sciadv_rup_w5_c110r1":
                for p in top.glob(pat.replace("**/", "")):
                    hits.append(str(p))
                for p in top.glob("*/*" + pat.split("/")[-1]):
                    hits.append(str(p))
        tools_found[name] = sorted(set(hits))[:8]

# Check RW DB & libreoffice / 7z / unrar / unzip
import shutil
bins = {b: shutil.which(b) for b in ["soffice", "libreoffice", "7z", "unrar", "unzip"]}
rw_path = ROOT / "text_citation" / "data" / "retraction_watch.sqlite"
rw_cnt = 0
if rw_path.exists():
    conn = sqlite3.connect(str(rw_path))
    rw_cnt = conn.execute("SELECT count(*) FROM retractions").fetchone()[0]
    conn.close()

recon = {
    "scanned_dirs": scanned_dirs, "scanned_files": scanned_files,
    "n_excl_pmcids": len(excl_pmc), "n_excl_pmids": len(excl_pmid), "n_excl_dois": len(excl_doi),
    "rw_db": str(rw_path), "rw_rows": rw_cnt,
    "tools_found": tools_found, "bins": bins,
}
json.dump(recon, open(META / "r2_recon.json", "w"), indent=2)
print(json.dumps(recon, indent=2))
