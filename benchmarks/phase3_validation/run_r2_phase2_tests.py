import hashlib
import json
import subprocess
from pathlib import Path
import fitz
import requests

BASE = Path("/home/auditor/10T3/paper_audit/benchmarks_real")
REPRO = BASE / "repro_outputs"
REPRO.mkdir(parents=True, exist_ok=True)

# 1. Also grab PMC10507034 (Scientific Reports Retracted Spectra - 10.1038/s41598-023-42756-0) for Case 4!
cands = json.load(open(BASE / "discovery/verified_candidates.json", encoding="utf-8"))
dl234 = json.load(open(BASE / "discovery/downloaded_cases_2_3c_4.json", encoding="utf-8"))
for item in cands["case4_retracted"]:
    if item["pmcid"] == "PMC10507034":
        d = BASE / "case4_vector_spectra/retracted/PMC10507034"
        d.mkdir(parents=True, exist_ok=True)
        pdf_p = d / "PMC10507034.pdf"
        if not pdf_p.exists():
            r = requests.get(item["pdf_url"], headers={"User-Agent": "Mozilla/5.0"}, timeout=60)
            if r.status_code == 200 and r.content.startswith(b"%PDF"):
                pdf_p.write_bytes(r.content)
        xml_p = d / "PMC10507034.xml"
        if not xml_p.exists():
            rx = requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": "10507034"}, timeout=40)
            if rx.status_code == 200 and "<article" in rx.text:
                xml_p.write_text(rx.text, encoding="utf-8")
        if pdf_p.exists():
            doc = fitz.open(pdf_p)
            vd = sum(len(doc[i].get_drawings()) for i in range(len(doc)))
            vi = sum(sum(len(dr.get("items", [])) for dr in doc[i].get_drawings()) for i in range(len(doc)))
            imgs = sum(len(doc[i].get_images()) for i in range(len(doc)))
            pgs = len(doc)
            doc.close()
            rec = dict(item)
            rec["files"] = {
                "pdf": {"path": str(pdf_p), "size_bytes": pdf_p.stat().st_size, "sha256": hashlib.sha256(pdf_p.read_bytes()).hexdigest(), "url": item["pdf_url"]},
                "xml": {"path": str(xml_p), "size_bytes": xml_p.stat().st_size, "sha256": hashlib.sha256(xml_p.read_bytes()).hexdigest(), "url": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10507034"} if xml_p.exists() else None,
            }
            rec["pdf_stats"] = {"pages": pgs, "vector_drawings": vd, "vector_path_items": vi, "embedded_images_total": imgs}
            if not any(x["pmcid"] == "PMC10507034" for x in dl234["case4_retracted"]):
                dl234["case4_retracted"].append(rec)
                with open(BASE / "discovery/downloaded_cases_2_3c_4.json", "w", encoding="utf-8") as f:
                    json.dump(dl234, f, indent=2, ensure_ascii=False)
            print(f"[C4 RET SciRep] PMC10507034: {pdf_p.stat().st_size} B | pages={pgs} | vector_drawings={vd} | path_items={vi} | imgs={imgs}")

# 2. Run Phase 2 vector_excel (PDF Vector Spectra) on Case 4 PDFs!
print("\n=== [TEST A] Phase 2 audit_vector_excel.py on Case 4 Real Vector PDF Spectra ===")
VE_PY = "/home/auditor/10T3/paper_audit/vector_excel/venv/bin/python"
VE_CLI = "/home/auditor/10T3/paper_audit/vector_excel/audit_vector_excel.py"

c4_results = {}
c4_targets = [
    ("retracted_PMC10507034", BASE / "case4_vector_spectra/retracted/PMC10507034/PMC10507034.pdf"),
    ("retracted_PMC10069790", BASE / "case4_vector_spectra/retracted/PMC10069790/PMC10069790.pdf"),
    ("retracted_PMC7428194", BASE / "case4_vector_spectra/retracted/PMC7428194/PMC7428194.pdf"),
    ("clean_PMC12868849", BASE / "case4_vector_spectra/clean_controls/PMC12868849/PMC12868849.pdf"),
    ("clean_PMC12855986", BASE / "case4_vector_spectra/clean_controls/PMC12855986/PMC12855986.pdf"),
]
for label, pdf_path in c4_targets:
    if not pdf_path.exists():
        continue
    out_d = REPRO / "case4_vector_spectra" / label
    out_d.mkdir(parents=True, exist_ok=True)
    cmd = [VE_PY, VE_CLI, "--paper-id", label, "--pdf", str(pdf_path), "--out-dir", str(out_d)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    print(f"  [{label}] rc={proc.returncode}")
    if proc.returncode == 0:
        try:
            j = json.loads(proc.stdout)
            c4_results[label] = j["summary"]
            print("   summary:", json.dumps(j["summary"]))
        except Exception:
            print("   stdout:", proc.stdout[:300])
    else:
        print("   stderr:", proc.stderr[:300])

# 3. Run Phase 2 omics_r2 on Case 3 Clean Controls (XML with GEO accessions)!
print("\n=== [TEST B] Phase 2 audit_omics.py on Case 3 Clean GEO Controls ===")
OM_PY = "/home/auditor/10T3/paper_audit/omics_r2/venv/bin/python"
OM_CLI = "/home/auditor/10T3/paper_audit/omics_r2/audit_omics.py"

omics_results = {}
for item in dl234["case3_clean"][:3]:
    pmcid = item["pmcid"]
    xml_p = BASE / f"case3_primer_omics/clean_controls/{pmcid}/{pmcid}.xml"
    if not xml_p.exists():
        continue
    out_d = REPRO / "case3_omics" / pmcid
    out_d.mkdir(parents=True, exist_ok=True)
    out_j = out_d / f"{pmcid}_omics.json"
    out_h = out_d / f"{pmcid}_omics.html"
    cmd = [OM_PY, OM_CLI, "--paper-id", pmcid, "--text-file", str(xml_p), "--out-json", str(out_j), "--out-html", str(out_h)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    print(f"  [{pmcid}] rc={proc.returncode}")
    if out_j.exists():
        oj = json.load(open(out_j, encoding="utf-8"))
        omics_results[pmcid] = {
            "overall_risk": oj.get("overall_risk") or oj.get("risk_level") or oj.get("summary", {}).get("overall_risk"),
            "accessions_found": oj.get("accession_audit", {}).get("accessions_found") or oj.get("extracted_accessions"),
            "summary": oj.get("summary"),
            "keys": list(oj.keys()),
        }
        print("   omics summary:", json.dumps(omics_results[pmcid], ensure_ascii=False)[:400])
    else:
        print("   stderr:", proc.stderr[:300])

# 4. Run Phase 2 text_citation on Case 2 Retracted (5) vs Case 2 Clean Controls (5)!
print("\n=== [TEST C] Phase 2 audit_text_citation.py on Case 2 Retracted (5) vs Clean (5) ===")
TC_PY = "/home/auditor/10T3/paper_audit/text_citation/venv/bin/python"
TC_CLI = "/home/auditor/10T3/paper_audit/text_citation/src/audit_text_citation.py"
# First check `paper --help`
hproc = subprocess.run([TC_PY, TC_CLI, "paper", "--help"], capture_output=True, text=True)
print("text_citation paper --help:", hproc.stdout[:500])

tc_results = {"retracted": {}, "clean": {}}
for group, lst, subdir in [
    ("retracted", dl234["case2_retracted"], "case2_image_duplication/retracted"),
    ("clean", dl234["case2_clean"], "case2_image_duplication/clean_controls"),
]:
    for item in lst[:5]:
        pmcid = item["pmcid"]
        xml_p = BASE / subdir / pmcid / f"{pmcid}.xml"
        if not xml_p.exists():
            continue
        out_d = REPRO / "case2_text_citation" / group / pmcid
        out_d.mkdir(parents=True, exist_ok=True)
        out_j = out_d / f"{pmcid}_tc.json"
        # Use --no-online / fast flags if available, or standard CLI
        cmd = [TC_PY, TC_CLI, "paper", str(xml_p), "--out-json", str(out_j)]
        if "--no-verify" in hproc.stdout:
            pass
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            if out_j.exists():
                tj = json.load(open(out_j, encoding="utf-8"))
                tc_results[group][pmcid] = {
                    "doi": item.get("doi"),
                    "summary": tj.get("summary"),
                    "self_retracted": tj.get("self_retraction") or tj.get("retraction_status") or tj.get("paper_metadata", {}).get("retraction_watch"),
                    "findings_count": len(tj.get("findings", [])),
                    "tiers": {t: sum(1 for f in tj.get("findings", []) if f.get("tier") == t) for t in ("L1", "L2", "L3")},
                }
                print(f"  [{group.upper()} {pmcid}] findings={tc_results[group][pmcid]['findings_count']} tiers={tc_results[group][pmcid]['tiers']}")
            else:
                print(f"  [{group.upper()} {pmcid}] rc={proc.returncode} err={proc.stderr[:220]} out={proc.stdout[:220]}")
        except Exception as e:
            print(f"  [{group.upper()} {pmcid}] exc={e}")

with open(REPRO / "r2_phase2_live_repro_summary.json", "w", encoding="utf-8") as f:
    json.dump({"case4_vector_spectra": c4_results, "case3_omics": omics_results, "case2_text_citation": tc_results}, f, indent=2, ensure_ascii=False)
print("\nSaved R2 Phase 2 live reproduction summary!")
