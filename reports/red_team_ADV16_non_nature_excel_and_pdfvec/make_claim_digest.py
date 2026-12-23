import json, os, re

BASE = r"d:\coding\论文审查\reports\red_team_ADV16_non_nature_excel_and_pdfvec"
manifest = json.load(open(os.path.join(BASE, "adv16_manifest.json"), encoding="utf-8"))
rec = json.load(open(os.path.join(BASE, "adv16_local_claim_recovery.json"), encoding="utf-8"))

# Also filter out noisy ledger-copy files
def score_ref(ref):
    f = ref["file"].lower()
    s = ref["snip"]
    score = 0
    if "verified" in f: score += 20
    if "report" in f or f.endswith(".md"): score += 10
    if "cluster_" in f: score += 15
    if "sweep_" in f: score += 10
    if "red_team_" in f: score -= 5
    # reward quantitative evidence words
    for kw in ("fig", "sheet", "xlsx", "xls", "zip", "formula", "<f>", "exact", "offset", "midpoint", "curve", "vector", "polyline", "pdf", "patient", "clone", "ratio", "decimal", "col ", "row "):
        if kw in s.lower():
            score += 3
    if len(re.findall(r"[\u4e00-\u9fff]", s)) > 20:
        score += 5
    # penalize pure manifest/doi lists
    if "master" in f or "manifest" in f or "top100" in f:
        score -= 10
    return score

lines = []
digest = {}
for p in manifest["papers"]:
    idx = p["idx"]
    doi = p["doi"].lower()
    refs = sorted(rec.get(doi, []), key=score_ref, reverse=True)
    brief = (p.get("evidence_brief") or "").strip()
    top_refs = refs[:4]
    digest[str(idx)] = {
        "doi": p["doi"],
        "pub_group": p["pub_group"],
        "journal": p["journal"],
        "year": p["pub_year"],
        "excel_mechanisms": p["excel_mechanisms"],
        "master_brief": brief,
        "top_refs": top_refs,
    }
    lines.append(f"\n=== [{idx:2d}] {p['pub_group']} | {p['pub_year']} | {p['journal']} | {p['doi']} | mech={p['excel_mechanisms']} ===")
    if brief:
        lines.append(f"  MASTER: {brief[:400]}")
    for r in top_refs[:2]:
        lines.append(f"  REF({r['file']}): {r['snip'][:420]}")

with open(os.path.join(BASE, "adv16_claim_digest.json"), "w", encoding="utf-8") as f:
    json.dump(digest, f, ensure_ascii=False, indent=2)
with open(os.path.join(BASE, "adv16_claim_digest.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("Wrote adv16_claim_digest.json & .txt")
