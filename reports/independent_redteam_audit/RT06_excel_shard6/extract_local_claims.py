import json
import os
import re

BASE = r"d:\coding\论文审查\reports"
INDEX_PATH = os.path.join(BASE, "independent_redteam_audit", "RT06_excel_shard6", "local_report_index.json")
MANIFEST_PATH = os.path.join(BASE, "independent_redteam_audit", "manifests", "unflagged_excel_shard_6.json")
OUT_PATH = os.path.join(BASE, "independent_redteam_audit", "RT06_excel_shard6", "claims_extracted.json")

with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
    manifest = json.load(f)
with open(INDEX_PATH, "r", encoding="utf-8") as f:
    index = json.load(f)

# Pre-skip huge aggregated files when extracting snippets so we get originating cluster prose first
def priority_score(rel):
    rl = rel.lower()
    if "master" in rl or "grand" in rl or "consolidated" in rl or "summary" in rl or "shard" in rl:
        return 10
    if rl.endswith(".md"):
        return 0
    if rl.endswith(".json"):
        return 1
    if rl.endswith(".txt"):
        return 2
    if rl.endswith(".csv") or rl.endswith(".tsv"):
        return 3
    return 5

file_cache = {}
def read_text(rel):
    if rel not in file_cache:
        p = os.path.join(BASE, rel)
        try:
            if os.path.getsize(p) > 8_000_000:
                file_cache[rel] = ""
            else:
                with open(p, "r", encoding="utf-8", errors="ignore") as f:
                    file_cache[rel] = f.read()
        except Exception:
            file_cache[rel] = ""
    return file_cache[rel]

extracted = {}
for m in manifest:
    doi = m["doi"]
    art = doi.split("s41467-")[1] if "s41467-" in doi else doi
    pmid = m.get("pmid", "")
    pmcid = m.get("pmcid", "")
    hits = sorted(index.get(doi, {}).get("hits", []), key=priority_score)
    snippets = []
    moesm_refs = set()
    for rel in hits[:8]:
        txt = read_text(rel)
        if not txt:
            continue
        # find all occurrences of art, pmcid, or pmid
        pats = [art]
        if pmcid:
            pats.append(pmcid)
        if pmid and len(pmid) >= 7:
            pats.append(pmid)
        found_pos = []
        for pat in pats:
            idx = txt.find(pat)
            if idx != -1:
                found_pos.append(idx)
                break
        if not found_pos:
            continue
        idx = found_pos[0]
        start = max(0, idx - 300)
        end = min(len(txt), idx + 1800)
        snip = txt[start:end]
        for mo in re.findall(r"41467_\d{4}_\d+_MOESM\d+_ESM\.(?:xlsx|xls|zip)", snip, re.I):
            moesm_refs.add(mo)
        snippets.append({"file": rel, "snippet": snip})
        if len(snippets) >= 4:
            break
    extracted[doi] = {
        "doi": doi,
        "art": art,
        "pmid": pmid,
        "pmcid": pmcid,
        "manifest_notice": m.get("journal_notice_status", ""),
        "manifest_evidence": m.get("evidence_brief", ""),
        "manifest_mechanisms": m.get("excel_mechanisms", ""),
        "manifest_institution": m.get("institution", ""),
        "manifest_pi": m.get("pi_or_corresponding", ""),
        "source_streams": m.get("source_streams", ""),
        "moesm_refs": sorted(moesm_refs),
        "n_hits_total": index.get(doi, {}).get("n_hits", 0),
        "snippets": snippets,
    }

with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(extracted, f, ensure_ascii=False, indent=1)

print(f"Wrote {len(extracted)} DOIs to {OUT_PATH} ({os.path.getsize(OUT_PATH)//1024} KB)")
