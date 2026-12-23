#!/usr/bin/env python3
"""
00_recon_r2_tools_and_exclusions.py
1) Check available archive/xls tools on R2 (zipfile, xlrd, soffice, 7z, unrar, py7zr, rarfile)
2) Build exhaustive global exclusion index (PMCIDs, PMIDs, DOIs) across ALL existing
   /home/auditor/10T3/paper_audit/ directories (including C41/Wave-3 & all other clusters!)
   so Cluster C110 has STRICT 0% overlap with the entire fleet.
"""
import os, re, json, shutil, sqlite3
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = ROOT / "cluster_C110_elife_embo_w4_ge_yang"
for sub in ["scripts", "metadata", "results", "logs", "xlsx_arm1_elife", "xlsx_arm1_embo",
            "xlsx_arm1_intl_ctrl", "xlsx_arm2_hubs", "pmc_xml_arm2", "cache_pubmed_xml", "cache_pmc_xml"]:
    (BASE / sub).mkdir(parents=True, exist_ok=True)

# 1) Tool capability probe
tools = {}
for cmd in ["unzip", "7z", "7za", "unrar", "rar", "soffice", "libreoffice", "curl", "python3"]:
    tools[cmd] = shutil.which(cmd)
for mod in ["openpyxl", "xlrd", "pandas", "scipy", "rarfile", "py7zr", "bs4", "lxml"]:
    try:
        __import__(mod)
        tools[f"py:{mod}"] = True
    except Exception:
        tools[f"py:{mod}"] = False
print("TOOLS:", json.dumps(tools, indent=2))

# 2) Scan ALL existing cluster/sweep/cohort dirs for already-audited PMCIDs & PMIDs!
pmc_re = re.compile(r'\bPMC\d{6,9}\b')
pmid_re = re.compile(r'\bPMID[_:]?(\d{7,9})\b')

excl_pmcids = set()
excl_pmids = set()
excl_dois = set()
scanned_dirs = 0

for d in sorted(ROOT.iterdir()):
    if not d.is_dir() or d.name == BASE.name:
        continue
    # Skip massive raw venv / biotools / cache dirs
    if d.name in ("venv", "omics_r2", "vector_excel", "formula_rng_hunter", "cohort_jieqing"):
        continue
    scanned_dirs += 1
    # Scan directory names up to depth 4 for PMC* / PMID_* folders (fast!)
    for p in d.rglob("*"):
        name = p.name
        if name.startswith("PMC") and name[3:].isdigit():
            excl_pmcids.add(name)
        elif name.startswith("PMID_") and name[5:].isdigit():
            excl_pmids.add(name[5:])
        # Only parse small summary/manifest/verified json/csv files (< 20 MB)
        if p.is_file() and p.suffix.lower() in (".csv", ".json") and p.stat().st_size < 20_000_000:
            nl = name.lower()
            if any(k in nl for k in ["verified", "hit", "manifest", "audit", "summary", "pmid", "pmcid", "queue", "result"]):
                try:
                    txt = p.read_text(encoding="utf-8", errors="ignore")
                    for m in pmc_re.findall(txt):
                        excl_pmcids.add(m)
                    for m in pmid_re.findall(txt):
                        excl_pmids.add(m)
                    # Also extract bare numeric PMIDs from verified csvs if pmid column exists
                    if p.suffix.lower() == ".csv" and "pmid" in txt[:500].lower():
                        for m in re.findall(r'(?:^|,)(\d{7,8})(?:,|$)', txt):
                            excl_pmids.add(m)
                    for m in re.findall(r'10\.\d{4,5}/[^\s",\'<>]+', txt):
                        excl_dois.add(m.lower().rstrip("."))
                except Exception:
                    pass

# Add explicit C41/Wave-3 Arm-2 seeds & check if any existing clusters already cover Baoxue Ge / Qifeng Yang / Daifeng Cheng / Bin Li
seed_pmids = {"41073667", "42640714", "41628229", "38167862"}
seed_pmcids = {"PMC13668642", "PMC12875582", "PMC10761945"}
excl_pmids |= seed_pmids
excl_pmcids |= seed_pmcids

# Also check if any existing cluster dir names mention ge / yang / cheng / binli / elife / embo
related_dirs = [d.name for d in sorted(ROOT.iterdir()) if d.is_dir() and any(k in d.name.lower() for k in ["ge", "yang", "cheng", "lu", "bin", "elife", "embo", "qilu", "tongji", "scau", "sjt"])]
print(f"Scanned {scanned_dirs} R2 audit dirs.")
print(f"Potentially related existing dirs: {related_dirs}")
print(f"Global exclusion counts: PMCIDs={len(excl_pmcids)}, PMIDs={len(excl_pmids)}, DOIs={len(excl_dois)}")

# Check Retraction Watch sqlite table & count
rw_db = ROOT / "retraction_watch.sqlite"
rw_info = {}
if rw_db.exists():
    con = sqlite3.connect(f"file:{rw_db}?mode=ro", uri=True)
    cur = con.cursor()
    tbl = cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchone()[0]
    cnt = cur.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()[0]
    cols = [r[1] for r in cur.execute(f"PRAGMA table_info({tbl})").fetchall()]
    rw_info = {"table": tbl, "rows": cnt, "cols": cols}
    con.close()
print("RW DB:", rw_info)

out = {
    "tools": tools,
    "scanned_dirs": scanned_dirs,
    "related_dirs": related_dirs,
    "n_excl_pmcids": len(excl_pmcids),
    "n_excl_pmids": len(excl_pmids),
    "n_excl_dois": len(excl_dois),
    "rw_info": rw_info,
    "excl_pmcids": sorted(excl_pmcids),
    "excl_pmids": sorted(excl_pmids),
    "excl_dois": sorted(excl_dois),
}
(BASE / "metadata" / "global_exclusions.json").write_text(json.dumps(out), encoding="utf-8")
print("Saved global_exclusions.json cleanly!")
