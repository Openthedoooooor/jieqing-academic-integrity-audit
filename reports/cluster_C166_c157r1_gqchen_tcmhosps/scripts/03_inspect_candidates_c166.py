#!/usr/bin/env python3
"""
Cluster C166 Candidate Dumper + Live PubMed esummary Retraction/Errata Check.
"""
import collections
import json
import os
import time
import urllib.parse
import urllib.request

BASE = os.path.expanduser("~/audit_C166")
RES = os.path.join(BASE, "results")

ledger = json.load(open(os.path.join(RES, "paper_ledger.json"), encoding="utf-8"))
cands = json.load(open(os.path.join(RES, "scan_candidates.json"), encoding="utf-8"))

# 1. Exact per-hub denominators
print("=== PER-HUB DENOMINATORS ===")
hub_stats = collections.OrderedDict()
for r in ledger:
    h = r["hub_id"]
    if h not in hub_stats:
        hub_stats[h] = {
            "papers_scanned": 0, "xml_ok": 0, "open_xlsx_papers": 0,
            "workbooks_scanned": 0, "archives_unpacked": 0, "nested_xlsx_rescued": 0,
            "cand_excel": 0, "cand_xml": 0, "cand_iclac": 0,
        }
    s = hub_stats[h]
    s["papers_scanned"] += 1
    if r.get("xml_ok"): s["xml_ok"] += 1
    if r.get("workbooks_scanned", 0) > 0: s["open_xlsx_papers"] += 1
    s["workbooks_scanned"] += r.get("workbooks_scanned", 0)
    s["archives_unpacked"] += r.get("archives_unpacked", 0)
    s["nested_xlsx_rescued"] += r.get("nested_xlsx_rescued", 0)
    if r.get("excel_findings"): s["cand_excel"] += 1
    if r.get("xml_stat_findings"): s["cand_xml"] += 1
    if r.get("iclac_hits"): s["cand_iclac"] += 1

for h, s in hub_stats.items():
    print(f"  {h}: {json.dumps(s)}")

# 2. Live PubMed esummary retraction/errata check on ALL 28 candidate PMIDs
pmids = sorted({str(r["pmid"]) for r in cands if r.get("pmid")})
status_map = {}
if pmids:
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(pmids)
    req = urllib.request.Request(url, headers={"User-Agent": "ScientificIntegrityAudit/C166"})
    d = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore"))
    res = d.get("result", {})
    for pid in pmids:
        item = res.get(pid, {})
        pubtypes = item.get("pubtype", [])
        refs = item.get("references", [])
        errata = [rf for rf in refs if any(k in rf.get("reftype", "").lower() for k in ["erratum", "retract", "expression of concern", "update in", "correction"])]
        status_map[pid] = {
            "pubtypes": pubtypes,
            "retracted": any("retract" in pt.lower() for pt in pubtypes) or any("retract" in rf.get("reftype", "").lower() for rf in errata),
            "errata": errata,
            "pubdate": item.get("pubdate", ""),
            "fulljournalname": item.get("fulljournalname", ""),
        }

with open(os.path.join(RES, "pubmed_status_map.json"), "w", encoding="utf-8") as f:
    json.dump(status_map, f, indent=2, ensure_ascii=False)

# 3. Print ALL Excel candidates
print("\n=== EXCEL CANDIDATES (16 papers) ===")
for r in sorted([x for x in cands if x["excel_findings"]], key=lambda x: (x["hub_id"], x["pmcid"])):
    st = status_map.get(str(r["pmid"]), {})
    print(f"\n[{r['hub_id']}] {r['pmcid']} | PMID={r['pmid']} | DOI={r['doi']} | {r['year']} | {r['journal']}")
    print(f"  PI={r['matched_pi']} | role={r['matched_role']} | wb={r['workbooks_scanned']} | rescued_zip={r['nested_xlsx_rescued']}")
    print(f"  STATUS: retracted={st.get('retracted')} | errata={st.get('errata')}")
    print(f"  TITLE: {r['title'][:140]}")
    for i, fnd in enumerate(r["excel_findings"][:12]):
        det = fnd.get("detector", "")
        wb = fnd.get("workbook", "")
        sh = fnd.get("sheet", "")
        fc = fnd.get("formula_count", "")
        meta = fnd.get("core_meta", {})
        if isinstance(meta, dict):
            meta_s = f"creator={meta.get('creator','')} modBy={meta.get('lastModifiedBy','')} created={meta.get('created','')} mod={meta.get('modified','')}"
        else:
            meta_s = str(meta)[:80]
        print(f"    ({i+1}) [{det}] {wb} :: {sh} | <f>={fc} | {fnd.get('detail','')[:220]}")
        if i == 0:
            print(f"        meta: {meta_s}")
    if len(r["excel_findings"]) > 12:
        print(f"    ... (+{len(r['excel_findings'])-12} more)")

# 4. Print ALL XML-stat candidates
print("\n=== XML-STAT CANDIDATES (7 papers) ===")
for r in sorted([x for x in cands if x["xml_stat_findings"]], key=lambda x: (x["hub_id"], x["pmcid"])):
    st = status_map.get(str(r["pmid"]), {})
    rc = collections.Counter(f.get("rule", f.get("detector", "?")) for f in r["xml_stat_findings"])
    print(f"\n[{r['hub_id']}] {r['pmcid']} | PMID={r['pmid']} | DOI={r['doi']} | {r['year']} | {r['journal']} | retracted={st.get('retracted')} | errata={len(st.get('errata',[]))}")
    print(f"  PI={r['matched_pi']} | role={r['matched_role']} | counts={dict(rc)}")
    for i, fnd in enumerate(r["xml_stat_findings"][:5]):
        print(f"    ({i+1}) {json.dumps(fnd, ensure_ascii=False)[:240]}")

# 5. Print ALL ICLAC candidates
print("\n=== ICLAC CANDIDATES (5 papers) ===")
for r in sorted([x for x in cands if x["iclac_hits"]], key=lambda x: (x["hub_id"], x["pmcid"])):
    st = status_map.get(str(r["pmid"]), {})
    print(f"\n[{r['hub_id']}] {r['pmcid']} | PMID={r['pmid']} | DOI={r['doi']} | {r['year']} | {r['journal']} | retracted={st.get('retracted')} | errata={len(st.get('errata',[]))}")
    print(f"  PI={r['matched_pi']} | role={r['matched_role']}")
    print(f"  TITLE: {r['title'][:140]}")
    for i, h in enumerate(r["iclac_hits"][:5]):
        print(f"    ({i+1}) {json.dumps(h, ensure_ascii=False)[:260]}")
