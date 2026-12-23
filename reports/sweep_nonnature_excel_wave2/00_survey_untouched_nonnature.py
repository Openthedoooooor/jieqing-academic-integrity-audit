#!/usr/bin/env python3
"""Read-only survey of untouched non-Nature flagship Jieqing papers with PMCID/DOI,
excluding all retracted/flagged papers and all PMCIDs already audited in existing sweep directories."""

import json, re, sqlite3
from collections import Counter
from pathlib import Path

ROOT = Path("/home/auditor/10T3/paper_audit")

# 1. Load Retraction Watch DOIs/PMIDs
rw_dois, rw_pmids = set(), set()
rw_db = ROOT / "text_citation/data/retraction_watch.sqlite"
if rw_db.exists():
    con = sqlite3.connect(str(rw_db))
    cur = con.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [r[0] for r in cur.fetchall()]
    print("RW tables:", tables)
    for tbl in tables:
        cur.execute(f"PRAGMA table_info({tbl})")
        cols = [r[1] for r in cur.fetchall()]
        print(f"  {tbl} cols:", cols[:15])
        doi_cols = [c for c in cols if "doi" in c.lower()]
        pmid_cols = [c for c in cols if "pmid" in c.lower() or "pubmed" in c.lower()]
        if doi_cols or pmid_cols:
            sel = ", ".join(doi_cols + pmid_cols)
            for row in cur.execute(f"SELECT {sel} FROM {tbl}"):
                for i, v in enumerate(row):
                    if not v:
                        continue
                    s = str(v).strip().lower()
                    if i < len(doi_cols):
                        rw_dois.add(s)
                    else:
                        rw_pmids.add(re.sub(r"\D", "", s))
    con.close()
print(f"Retraction Watch loaded: {len(rw_dois)} DOIs, {len(rw_pmids)} PMIDs")

# 2. Collect ALL already-audited PMCIDs from existing sweep directories
audited_by_dir = {}
PMC_RE = re.compile(r"\bPMC\d+\b")

for dname in [
    "sweep_stat_vector_jieqing",
    "hunt_unflagged_oa_supp",
    "s3_fast_feeder",
    "s3_fast_feeder_wave2",
    "cohort_sourcedata",
]:
    d = ROOT / dname
    found = set()
    if not d.exists():
        continue
    # Scan xlsx/subdirs and json/csv filenames (fast!)
    for p in d.rglob("*"):
        m = PMC_RE.findall(p.name)
        found.update(m)
        if p.is_file() and p.name in (
            "harvest_manifest.json",
            "s3_xlsx_audit_report.json",
            "s3_wave2_audit_report.json",
            "stage2_excel_raw.json",
            "unflagged_supp_audit_summary.json",
        ):
            try:
                txt = p.read_text(encoding="utf-8", errors="ignore")
                found.update(PMC_RE.findall(txt))
            except Exception:
                pass
    audited_by_dir[dname] = found
    print(f"Already audited in {dname:28s}: {len(found)} PMCIDs")

all_audited = set().union(*audited_by_dir.values()) if audited_by_dir else set()
print(f"Total union already-audited PMCIDs: {len(all_audited)}")

# Also inspect s3_catalog.json & s3_wave2_catalog.json (already discovered S3 xlsx!)
for cname in ["s3_fast_feeder/s3_catalog.json", "s3_fast_feeder_wave2/s3_wave2_catalog.json"]:
    cp = ROOT / cname
    if cp.exists():
        data = json.loads(cp.read_text(encoding="utf-8"))
        print(f"\nCatalog {cname}: type={type(data).__name__}, len={len(data)}")
        if isinstance(data, dict):
            print("  keys:", list(data.keys())[:10])
            for k, v in list(data.items())[:3]:
                if isinstance(v, (dict, list)):
                    print(f"   {k}: {type(v).__name__} len={len(v)}")

# 3. Analyze jieqing_papers.jsonl for untouched UNFLAGGED non-Nature papers!
NATURE_MAIN_RE = re.compile(
    r"^(?:nature|nature communications|nature [a-z ]+|nat commun|nat [a-z]+|communications biology|scientific reports|signal transduction and targeted therapy|cell research|bone research)$",
    re.I,
)
TARGET_NON_NATURE_RE = re.compile(
    r"(?:proceedings of the national academy of sciences|pnas|science advances|sci adv|"
    r"elife|cell reports|cell rep|cell discovery|cell discov|embo|plos biology|plos biol|"
    r"journal of clinical investigation|j clin invest|nucleic acids research|nucleic acids res|"
    r"cell death\s*(?:&|and)\s*disease|cell death dis|oncogene|molecular cancer|mol cancer|"
    r"developmental cell|molecular cell|cell stem cell|cell metabolism|immunity|neuron|"
    r"current biology|curr biol|genome biology|genome biol|genome research|genome res|"
    r"journal of experimental medicine|j exp med|journal of cell biology|j cell biol|"
    r"science signaling|sci signal|science translational medicine|sci transl med|"
    r"advanced science|adv sci|national science review|natl sci rev|protein\s*(?:&|and)\s*cell|"
    r"plant cell|plant physiology|plant physiol|new phytologist|molecular plant|mol plant|"
    r"plos genetics|plos pathogens|plos comput|bmc biology|cancer research|cancer cell|"
    r"autophagy|hepatology|gastroenterology|circulation|blood|cancer discovery|science$)",
    re.I,
)

total_jq = 0
unflagged_pmc = 0
untouched_nonnature = []
journal_cnt = Counter()
journal_all_untouched = Counter()

with open(ROOT / "cohort_jieqing/jieqing_papers.jsonl", encoding="utf-8") as fh:
    for line in fh:
        if not line.strip():
            continue
        p = json.loads(line)
        total_jq += 1
        pmcid = (p.get("pmcid") or "").strip()
        if not pmcid.startswith("PMC"):
            continue
        doi = (p.get("doi") or "").strip().lower()
        pmid = str(p.get("pmid") or "").strip()
        if p.get("is_retracted") or p.get("is_erratum") or p.get("is_eoc"):
            continue
        if doi in rw_dois or pmid in rw_pmids:
            continue
        unflagged_pmc += 1
        if pmcid in all_audited:
            continue
        j = (p.get("journal") or "").strip()
        # Exclude Nature-main / Nature Communications / Nature sub-journals (keeping Cell Death & Disease, Oncogene, Cell Discovery if desired!)
        is_nature_excl = bool(re.match(r"^nature(?:\s|$|:)", j, re.I))
        if is_nature_excl:
            continue
        journal_all_untouched[j] += 1
        if TARGET_NON_NATURE_RE.search(j):
            untouched_nonnature.append(p)
            journal_cnt[j] += 1

print(f"\nJieqing JSONL total={total_jq}, unflagged w/ PMCID={unflagged_pmc}")
print(f"Untouched unflagged non-Nature-main papers (target flagship list): {len(untouched_nonnature)}")
print("Top 30 journals in untouched target non-Nature flagship pool:")
for j, c in journal_cnt.most_common(30):
    print(f"  {c:4d} | {j}")
print("\nTop 20 ALL untouched unflagged non-Nature-main journals:")
for j, c in journal_all_untouched.most_common(20):
    print(f"  {c:4d} | {j}")
