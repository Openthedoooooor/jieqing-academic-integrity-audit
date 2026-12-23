import json
import sqlite3
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit")
OUT = BASE / "cluster_C8_4errata_labs"
OUT.mkdir(parents=True, exist_ok=True)

TARGET_GRANTS = {"82125018", "82225019", "32025023"}

# 1. Inspect jieqing_pis.json
pis_path = BASE / "cohort_jieqing/jieqing_pis.json"
pis = json.load(open(pis_path, encoding="utf-8"))
print("=== JIEQING_PIS.JSON RECORDS ===")
if isinstance(pis, list):
    matched_pis = [p for p in pis if str(p.get("grant_id") or p.get("project_id") or p.get("id") or "") in TARGET_GRANTS
                   or any(g in str(p) for g in TARGET_GRANTS)]
elif isinstance(pis, dict):
    matched_pis = [v for k, v in pis.items() if str(k) in TARGET_GRANTS or any(g in str(v) for g in TARGET_GRANTS)]
for mp in matched_pis:
    print(json.dumps(mp, ensure_ascii=False, indent=2)[:800])

# 2. Inspect jieqing_papers.jsonl
papers_by_grant = {g: [] for g in TARGET_GRANTS}
jp_path = BASE / "cohort_jieqing/jieqing_papers.jsonl"
with open(jp_path, encoding="utf-8") as f:
    for line in f:
        if not any(g in line for g in TARGET_GRANTS):
            continue
        rec = json.loads(line)
        gid = str(rec.get("grant_id") or rec.get("pi_grant_id") or rec.get("project_id") or "")
        for g in TARGET_GRANTS:
            if g == gid or g in str(rec):
                papers_by_grant[g].append(rec)
                break

print("\n=== JIEQING_PAPERS.JSONL COUNTS & ERRATA/RETRACTION FIELDS ===")
for g, lst in sorted(papers_by_grant.items()):
    errata_papers = [p for p in lst if p.get("erratum_pmids") or p.get("has_erratum") or p.get("errata") or "errat" in str(p).lower() or "retract" in str(p).lower()]
    print(f"Grant {g}: total={len(lst)}, with_errata_or_retract_mention={len(errata_papers)}")
    if lst:
        print("  sample keys:", list(lst[0].keys()))
    for p in errata_papers[:15]:
        print(f"  [FLAGGED] pmid={p.get('pmid')} pmcid={p.get('pmcid')} doi={p.get('doi')} year={p.get('year')} "
              f"errata={p.get('erratum_pmids') or p.get('errata') or p.get('comments_corrections')} "
              f"retract={p.get('is_retracted') or p.get('retraction_pmids')} title={str(p.get('title',''))[:80]}")

# 3. Inspect sweep_text_jieqing & wave1_manifest & cohort_sourcedata for existing files/errata
print("\n=== EXISTING FILES IN sweep_text_jieqing / wave1_papers ===")
st_dir = BASE / "sweep_text_jieqing"
if st_dir.exists():
    print("sweep_text_jieqing files:", [x.name for x in sorted(st_dir.iterdir())][:20])

w1_dir = BASE / "cohort_jieqing/wave1_papers"
existing_local_files = {}
if w1_dir.exists():
    all_target_pmids = {str(p.get("pmid")) for lst in papers_by_grant.values() for p in lst if p.get("pmid")}
    all_target_pmcs = {str(p.get("pmcid")) for lst in papers_by_grant.values() for p in lst if p.get("pmcid")}
    for sub in w1_dir.iterdir():
        if sub.name in all_target_pmids or sub.name in all_target_pmcs or any(g in sub.name for g in TARGET_GRANTS):
            existing_local_files[str(sub)] = [f.name for f in sub.rglob("*") if f.is_file()]
print(f"Matched existing wave1_papers dirs: {len(existing_local_files)}")
for k, v in list(existing_local_files.items())[:15]:
    print(" ", k, "->", v[:8])

# 4. Check Retraction Watch SQLite for all 3 PIs (by author name + institution or DOI)
rw_db = BASE / "text_citation/data/retraction_watch.sqlite"
conn = sqlite3.connect(f"file:{rw_db}?mode=ro", uri=True)
conn.row_factory = sqlite3.Row
print("\n=== RETRACTION WATCH SQLITE MATCHES ===")
for label, sql, params in [
    ("Yanan Du", "SELECT title, journal, original_doi, retraction_doi, retraction_date_iso, retraction_nature, reason, institution FROM retractions WHERE LOWER(author) LIKE '%yanan du%' OR LOWER(author) LIKE '%du, yanan%'", ()),
    ("Yang Yu (PKU)", "SELECT title, journal, original_doi, retraction_doi, retraction_date_iso, retraction_nature, reason, institution FROM retractions WHERE (LOWER(author) LIKE '%yang yu%' OR LOWER(author) LIKE '%yu, yang%') AND (LOWER(institution) LIKE '%peking%' OR LOWER(institution) LIKE '%beijing%' OR LOWER(institution) LIKE '%third hospital%')", ()),
    ("Dali Li (ECNU)", "SELECT title, journal, original_doi, retraction_doi, retraction_date_iso, retraction_nature, reason, institution FROM retractions WHERE (LOWER(author) LIKE '%dali li%' OR LOWER(author) LIKE '%li, dali%') AND (LOWER(institution) LIKE '%east china normal%' OR LOWER(institution) LIKE '%shanghai%')", ()),
]:
    rows = conn.execute(sql, params).fetchall()
    print(f"  {label}: {len(rows)} RW rows")
    for r in rows[:10]:
        print("   ", dict(r))
conn.close()

with open(OUT / "seed_cohort_snapshot.json", "w", encoding="utf-8") as f:
    json.dump({"pis": matched_pis, "papers_by_grant": papers_by_grant, "existing_wave1": existing_local_files}, f, indent=2, ensure_ascii=False)
print("\nSaved seed_cohort_snapshot.json")
