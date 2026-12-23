import json
import subprocess
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/benchmarks_real")
REPRO = BASE / "repro_outputs"
TC_PY = "/home/auditor/10T3/paper_audit/text_citation/venv/bin/python"
TC_CLI = "/home/auditor/10T3/paper_audit/text_citation/src/audit_text_citation.py"

dl234 = json.load(open(BASE / "discovery/downloaded_cases_2_3c_4.json", encoding="utf-8"))
dl3ret = json.load(open(BASE / "discovery/downloaded_case3_retracted.json", encoding="utf-8"))

print("=== [1] RUNNING audit_text_citation.py paper ON CASE 2 (5 RET + 5 CLEAN) & CASE 3 RET (4) ===")
tc_results = {"case2_retracted": {}, "case2_clean": {}, "case3_retracted": {}}

jobs = []
for item in dl234["case2_retracted"][:5]:
    jobs.append(("case2_retracted", item["pmcid"], item.get("doi", ""), BASE / "case2_image_duplication/retracted" / item["pmcid"] / f"{item['pmcid']}.xml"))
for item in dl234["case2_clean"][:5]:
    jobs.append(("case2_clean", item["pmcid"], item.get("doi", ""), BASE / "case2_image_duplication/clean_controls" / item["pmcid"] / f"{item['pmcid']}.xml"))
for item in dl3ret[:4]:
    jobs.append(("case3_retracted", item["pmcid"], item.get("doi", ""), BASE / "case3_primer_omics/retracted" / item["pmcid"] / f"{item['pmcid']}.xml"))

for group, pmcid, doi, xml_p in jobs:
    if not xml_p.exists():
        continue
    out_d = REPRO / "case2_text_citation" / group / pmcid
    out_d.mkdir(parents=True, exist_ok=True)
    out_j = out_d / f"{pmcid}_tc.json"
    cmd = [TC_PY, TC_CLI, "paper", "--input", str(xml_p), "--doi", doi, "--skip-citation-api", "--out", str(out_j)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    if out_j.exists():
        tj = json.load(open(out_j, encoding="utf-8"))
        findings = tj.get("findings", [])
        tiers = {t: sum(1 for f in findings if f.get("tier") == t) for t in ("L1", "L2", "L3")}
        cats = {}
        for f in findings:
            c = f.get("category") or f.get("code") or f.get("rule_id") or "other"
            cats[c] = cats.get(c, 0) + 1
        rec = {
            "doi": doi,
            "summary": tj.get("summary"),
            "risk_level": tj.get("risk_level") or tj.get("overall_risk") or (tj.get("summary") or {}).get("risk_level"),
            "findings_count": len(findings),
            "tiers": tiers,
            "categories": cats,
            "top_findings": [(f.get("tier"), f.get("category") or f.get("code"), (f.get("title") or f.get("message") or "")[:120]) for f in findings[:4]],
        }
        tc_results[group][pmcid] = rec
        print(f"  [{group} {pmcid}] findings={len(findings)} tiers={tiers} cats={cats}")
    else:
        print(f"  [{group} {pmcid}] FAILED rc={proc.returncode} err={proc.stderr[:200]}")

with open(REPRO / "text_citation_benchmark_summary.json", "w", encoding="utf-8") as f:
    json.dump(tc_results, f, indent=2, ensure_ascii=False)

print("\n=== [2] INSPECTING CASE 3 OMICS_R2 MODULE RESULTS ===")
for pmcid in ["PMC12552549", "PMC11614886", "PMC11390108"]:
    p = REPRO / "case3_omics" / pmcid / f"{pmcid}_omics.json"
    if p.exists():
        j = json.load(open(p, encoding="utf-8"))
        mr = j.get("module_results", {})
        acc = mr.get("accession_auditor", {})
        print(f"  [{pmcid}] executed={j.get('executed_modules')} | risk={j.get('summary',{}).get('risk_tier')} | acc_keys={list(acc.keys()) if isinstance(acc, dict) else type(acc)}")
        if isinstance(acc, dict):
            print("    acc_summary:", json.dumps(acc.get("summary") or acc.get("stats") or {k: acc[k] for k in list(acc.keys())[:4]}, ensure_ascii=False)[:350])

print("\n=== [3] INSPECTING CASE 4 PDF_VECTOR_SPECTRA ROOT CAUSE (RETRACTED vs CLEAN FP) ===")
for label in ["retracted_PMC10507034", "clean_PMC12868849", "clean_PMC12855986"]:
    p = REPRO / "case4_vector_spectra" / label / f"{label}_audit.json"
    if p.exists():
        j = json.load(open(p, encoding="utf-8"))
        fs = j.get("findings", [])
        print(f"\n  [{label}] total={len(fs)} summary={j.get('summary',{}).get('counts_by_category')}")
        for f in fs[:5]:
            print(f"    {f.get('tier')} | {f.get('category')} | {f.get('title')} | ev={str(f.get('evidence'))[:220]}")

print("\n=== [4] INSPECTING R1 CASE 3 SEQ_REAGENT EXACT DETAILS (RETRACTED vs CLEAN FP) ===")
r1_dir = REPRO / "case3_seq_reagent_r1"
for pmcid in ["PMC5438171", "PMC11929837", "PMC4664398", "PMC5158319", "PMC12552549", "PMC11614886", "PMC11390108"]:
    p = r1_dir / f"{pmcid}_seq_reagent.json"
    if p.exists():
        j = json.load(open(p, encoding="utf-8"))
        fs = j.get("findings", [])
        print(f"\n  [{pmcid}] summary={j.get('summary')} | n_findings={len(fs)}")
        for f in fs[:6]:
            print(f"    {f.get('tier')} | {f.get('category')} | msg={(f.get('message') or f.get('description') or f.get('detail') or str(f))[:260]}")
