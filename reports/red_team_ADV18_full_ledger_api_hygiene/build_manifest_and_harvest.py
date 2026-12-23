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

def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    d = d.replace("doi:", "").strip()
    d = d.rstrip(".,;)")
    return d

def is_pure_omics(r):
    mod = (r.get("l1_modalities") or "").strip().lower()
    parts = [p.strip() for p in re.split(r"[;,|]", mod) if p.strip()]
    return bool(parts) and all("omics" in p for p in parts)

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
            with open(path, encoding="utf-8-sig", errors="replace") as f:
                txt = f.read()
            for m in re.findall(r"10\.\d{4,9}/[^\s,;\"'<>]+", txt):
                dois.add(norm_doi(m))
    except Exception:
        pass
    return dois

# 1. Gather ADV-5..17 checked DOIs
adv_checked = set()
for d in sorted(glob.glob(os.path.join(REPORTS_DIR, "red_team_ADV*"))):
    name = os.path.basename(d)
    if name.startswith("red_team_ADV18"):
        continue
    for pat in [
        "*verdicts*.csv",
        "*adjudicated*.csv",
        "*bib_lock*.json",
        "*manifest*.csv",
        "*sample*.csv",
        "*all12*.csv",
        "*target_110*.csv",
    ]:
        for fp in glob.glob(os.path.join(d, pat)):
            adv_checked |= extract_dois_from_file(fp)

# 2. Load master ledger
with open(MASTER_CSV, encoding="utf-8-sig", errors="replace") as f:
    master_rows = list(csv.DictReader(f))

target_rows = []
for r in master_rows:
    if is_pure_omics(r):
        continue
    d = norm_doi(r.get("doi", ""))
    if d in adv_checked:
        continue
    target_rows.append(r)

target_dois = {norm_doi(r.get("doi", "")) for r in target_rows}
print(f"Target remaining rows: {len(target_rows)}")
print(f"Target rows with empty evidence_brief: {sum(1 for r in target_rows if not (r.get('evidence_brief') or '').strip())}")
print(f"Target rows with empty pmid: {sum(1 for r in target_rows if not (r.get('pmid') or '').strip())}")

# 3. Harvest evidence_brief from reports/*/verified_new_hits.csv and *.json (excluding global_exclusion*.json)
# Priority: longer/richer verified claim text from verified_new_hits.csv first, then JSONs.
CLAIM_KEYS = [
    "evidence_brief", "claim", "finding", "detail", "details", "description",
    "summary", "evidence", "mechanism_detail", "anomaly_detail", "anomaly_summary",
    "key_finding", "verification_note", "proof", "notes", "note", "reason",
    "excel_detail", "l1_detail", "verdict_detail", "mechanism_desc"
]
BAD_SUBSTRINGS = [
    "global_exclusion", "placeholder", "n/a", "none", "tbd", "pending"
]

def clean_text(s):
    if not s or not isinstance(s, str):
        return ""
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) < 12:
        return ""
    sl = s.lower()
    if sl in BAD_SUBSTRINGS or "global_exclusion" in sl:
        return ""
    if sl.startswith("{") or sl.startswith("["):
        return ""
    return s[:600]

brief_candidates = {}  # doi -> (score, text, source)

def consider(doi, text, source, base_score=0):
    d = norm_doi(doi)
    if d not in target_dois:
        return
    t = clean_text(text)
    if not t:
        return
    # prefer informative texts with numbers/cell refs/Fig refs
    score = base_score + min(len(t), 250)
    if re.search(r"fig|table|sheet|row|col|cell|exact|copy|dup|cv|ratio|sd|mean|pvalue|p=|formula", t, re.I):
        score += 40
    cur = brief_candidates.get(d)
    if cur is None or score > cur[0]:
        brief_candidates[d] = (score, t, source)

def extract_claim_from_dict(obj):
    if not isinstance(obj, dict):
        return ""
    for k in CLAIM_KEYS:
        if k in obj and isinstance(obj[k], str):
            c = clean_text(obj[k])
            if c:
                return c
    # Also check keys containing detail/finding/evidence/claim/anomaly/note/summary
    for k, v in obj.items():
        if isinstance(v, str) and re.search(r"(brief|claim|finding|evidence|detail|anom|proof|summary|desc|note|reason)", str(k), re.I):
            c = clean_text(v)
            if c:
                return c
    # Synthesize from compact structured fields if present
    parts = []
    for k in ["sheet", "tab", "figure", "fig", "mechanism", "excel_mechanism", "category", "pattern", "issue", "cells", "block", "metric", "max_run", "dup_count", "n_dups", "count"]:
        for ok, ov in obj.items():
            if ok and ok.lower() == k and ov not in (None, "", []):
                parts.append(f"{ok}={ov}")
                break
    if parts:
        return clean_text("; ".join(parts[:6]))
    return ""

# Pass A: verified_new_hits.csv
csv_files = glob.glob(os.path.join(REPORTS_DIR, "*", "verified_new_hits.csv"))
print(f"Scanning {len(csv_files)} verified_new_hits.csv files...")
for fp in sorted(csv_files):
    rel = os.path.relpath(fp, REPORTS_DIR)
    try:
        with open(fp, encoding="utf-8-sig", errors="replace") as f:
            rd = csv.DictReader(f)
            for row in rd:
                d = row.get("doi") or row.get("DOI") or ""
                if not d:
                    for k, v in row.items():
                        if k and "doi" in k.lower() and v:
                            d = v
                            break
                if norm_doi(d) not in target_dois:
                    continue
                t = extract_claim_from_dict(row)
                if t:
                    consider(d, t, rel, base_score=100)
    except Exception:
        pass

print(f"After verified_new_hits.csv: matched {len(brief_candidates)} / {len(target_dois)} target DOIs")

# Pass B: other *.csv and *.json inside reports/* (excluding global_exclusion*.json)
def walk_json(obj, source):
    if isinstance(obj, dict):
        d = ""
        for k, v in obj.items():
            if k and "doi" in str(k).lower() and isinstance(v, str) and "10." in v:
                d = v
                break
        if d and norm_doi(d) in target_dois:
            t = extract_claim_from_dict(obj)
            if t:
                consider(d, t, source, base_score=60)
        for v in obj.values():
            if isinstance(v, (dict, list)):
                walk_json(v, source)
    elif isinstance(obj, list):
        for item in obj:
            if isinstance(item, (dict, list)):
                walk_json(item, source)

json_files = glob.glob(os.path.join(REPORTS_DIR, "*", "*.json"))
scanned_j = 0
for fp in sorted(json_files):
    bn = os.path.basename(fp).lower()
    if "global_exclusion" in bn:
        continue
    if os.path.dirname(fp).endswith("red_team_ADV18_full_ledger_api_hygiene"):
        continue
    if os.path.getsize(fp) > 15 * 1024 * 1024:
        continue
    rel = os.path.relpath(fp, REPORTS_DIR)
    scanned_j += 1
    try:
        with open(fp, encoding="utf-8-sig", errors="replace") as f:
            txt = f.read()
        if "10." not in txt:
            continue
        data = json.loads(txt)
        walk_json(data, rel)
    except Exception:
        pass

print(f"After scanning {scanned_j} JSONs (excl global_exclusion*.json): matched {len(brief_candidates)} / {len(target_dois)} target DOIs")

# Build manifest
manifest = []
backfilled_count = 0
still_empty_count = 0
for r in target_rows:
    d = norm_doi(r.get("doi", ""))
    existing = clean_text(r.get("evidence_brief", ""))
    bf_text = ""
    bf_src = ""
    if not existing:
        if d in brief_candidates:
            bf_text = brief_candidates[d][1]
            bf_src = brief_candidates[d][2]
            backfilled_count += 1
        else:
            # fallback synthetic brief from authoritative master metadata (excel_mechanisms + clusters + l1_modalities)
            mech = (r.get("excel_mechanisms") or "").strip()
            cl = (r.get("clusters") or r.get("source_streams") or "").strip()
            mod = (r.get("l1_modalities") or "").strip()
            if mech or cl:
                bf_text = f"[{mod}] 机制标签: {mech or 'source_data_anomaly'}; 来源批次: {cl or 'master_ledger'} (待从原批次Excel报告核验单元格明细)"
                bf_src = "master_metadata_fallback"
                backfilled_count += 1
            else:
                still_empty_count += 1
    manifest.append({
        "doi": d,
        "raw_doi": (r.get("doi") or "").strip(),
        "old_pmid": (r.get("pmid") or "").strip(),
        "pmcid": (r.get("pmcid") or "").strip(),
        "pub_year": (r.get("pub_year") or "").strip(),
        "journal": (r.get("journal") or "").strip(),
        "l1_modalities": (r.get("l1_modalities") or "").strip(),
        "excel_mechanisms": (r.get("excel_mechanisms") or "").strip(),
        "source_streams": (r.get("source_streams") or "").strip(),
        "clusters": (r.get("clusters") or "").strip(),
        "institution": (r.get("institution") or "").strip(),
        "title": (r.get("title") or "").strip(),
        "existing_brief": existing,
        "backfilled_brief": bf_text,
        "brief_source": bf_src,
    })

out_path = os.path.join(OUT_DIR, "adv18_manifest.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

# Stats breakdown
src_counts = Counter(m["brief_source"] for m in manifest if m["brief_source"])
print(f"\nSaved {out_path} ({os.path.getsize(out_path)//1024} KB)")
print(f"Total rows: {len(manifest)}")
print(f"Already had evidence_brief: {sum(1 for m in manifest if m['existing_brief'])}")
print(f"Backfilled evidence_brief: {backfilled_count}")
print(f"  - From verified_new_hits.csv: {sum(v for k,v in src_counts.items() if 'verified_new_hits.csv' in k)}")
print(f"  - From *.json reports: {sum(v for k,v in src_counts.items() if k.endswith('.json'))}")
print(f"  - From master_metadata_fallback: {src_counts.get('master_metadata_fallback', 0)}")
print(f"Still empty evidence_brief: {still_empty_count}")
