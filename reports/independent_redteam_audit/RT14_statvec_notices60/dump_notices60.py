import json

d = json.load(open(r"d:\coding\论文审查\reports\independent_redteam_audit\RT14_statvec_notices60\notices_60_fetched.json", encoding="utf-8"))
out = []
for i, p in enumerate(d, 1):
    out.append(f"### [{i:02d}] {p['doi']} | {p['journal']} ({p['pub_year']}) | PMID={p['pmid']} | status={p['current_status']} | verdict={p['current_verdict']} | mod={p['l1_modalities']}")
    eb = (p.get("evidence_brief") or "").replace("\n", " ")[:400]
    out.append(f"  CLAIM: {eb}")
    texts = [n for n in p["notices"] if n.get("text")]
    refs = [n for n in p["notices"] if not n.get("text")]
    if refs:
        out.append("  REFS: " + "; ".join(f"{r.get('src')}:{r.get('ref_type') or r.get('type')}:{r.get('notice_doi') or r.get('notice_pmid')}:{r.get('title','')[:60]}" for r in refs[:4]))
    if texts:
        for t in texts[:2]:
            nt = (t.get("text") or "").replace("\n", " ")[:550]
            out.append(f"  NOTICE [{t.get('date','')}] {t.get('notice_doi','') or t.get('notice_pmid','')} | {t.get('title','')}: {nt}")
    else:
        out.append("  NOTICE_TEXT: NONE_FETCHED")
    out.append("")
open(r"d:\coding\论文审查\reports\independent_redteam_audit\RT14_statvec_notices60\notices60_digest.txt", "w", encoding="utf-8").write("\n".join(out))
print("WROTE", len(d), "papers,", len(out), "lines | with_text=", sum(1 for p in d if any(n.get("text") for n in p["notices"])))
