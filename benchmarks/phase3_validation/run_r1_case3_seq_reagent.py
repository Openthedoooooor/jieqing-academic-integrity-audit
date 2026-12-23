import json
import re
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path

# Runs on R1: converts Case 3 JATS XMLs to clean plain text (preserving table rows) and runs audit_seq_reagent.py
WORK = Path("/tmp/phase3_seq_bench")
OUT = WORK / "results"
OUT.mkdir(parents=True, exist_ok=True)

PY = "/home/auditor/data4/paper_audit/seq_reagent/venv/bin/python3"
CLI = "/home/auditor/data4/paper_audit/seq_reagent/audit_seq_reagent.py"
DB = "/home/auditor/data4/paper_audit/blast_db"

PAPERS = [
    ("retracted", "PMC5438171", "10.1371/journal.pone.0177843"),
    ("retracted", "PMC11929837", "10.1038/s41598-025-94968-1"),
    ("retracted", "PMC4664398", "10.1371/journal.pone.0143659"),
    ("retracted", "PMC5158319", "10.1371/journal.pone.0167857"),
    ("clean", "PMC12552549", "10.1038/s41467-025-64475-y"),
    ("clean", "PMC11614886", "10.1038/s41467-024-54788-9"),
    ("clean", "PMC11390108", "10.7554/eLife.89486"),
]


def xml_to_clean_txt(xml_path: Path, txt_path: Path):
    raw = xml_path.read_text(encoding="utf-8", errors="ignore")
    # Preserve table rows as tab-separated lines and paragraphs as newlines so primer extractors see gene + sequence together!
    raw = re.sub(r'</tr\s*>', '\n', raw)
    raw = re.sub(r'</t[dh]\s*>', '\t', raw)
    raw = re.sub(r'</(?:p|sec|title|caption|list-item)\s*>', '\n', raw)
    text = re.sub(r'<[^>]+>', ' ', raw)
    # Collapse horizontal spaces but preserve tabs and newlines
    lines = []
    for line in text.splitlines():
        cols = [" ".join(c.split()) for c in line.split("\t")]
        line_clean = "\t".join(cols).strip()
        if line_clean:
            lines.append(line_clean)
    txt_path.write_text("\n".join(lines), encoding="utf-8")


summary = {"retracted": {}, "clean": {}}

for group, pmcid, doi in PAPERS:
    xml_p = WORK / f"{pmcid}.xml"
    if not xml_p.exists():
        print(f"MISSING {xml_p}")
        continue
    txt_p = WORK / f"{pmcid}.txt"
    xml_to_clean_txt(xml_p, txt_p)
    out_j = OUT / f"{pmcid}_seq_reagent.json"
    out_h = OUT / f"{pmcid}_seq_reagent.html"
    t0 = time.time()
    cmd = [
        PY, CLI,
        "--input", str(txt_p),
        "--paper-id", pmcid,
        "--doi", doi,
        "--pmcid", pmcid,
        "--db-dir", DB,
        "--threads", "8",
        "--no-register",
        "--out-json", str(out_j),
        "--out-html", str(out_h),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    dt = round(time.time() - t0, 2)
    if out_j.exists():
        j = json.load(open(out_j, encoding="utf-8"))
        findings = j.get("findings", [])
        tiers = {t: sum(1 for f in findings if f.get("tier") == t) for t in ("L1", "L2", "L3")}
        cats = {}
        for f in findings:
            c = f.get("category") or f.get("type") or "unknown"
            cats[c] = cats.get(c, 0) + 1
        rec = {
            "doi": doi,
            "elapsed_sec": dt,
            "summary": j.get("summary"),
            "overall_risk": j.get("overall_risk") or j.get("summary", {}).get("overall_risk"),
            "total_findings": len(findings),
            "tiers": tiers,
            "categories": cats,
            "sample_findings": [
                {"tier": f.get("tier"), "category": f.get("category"), "title": f.get("title") or f.get("summary")}
                for f in findings[:10]
            ],
        }
        summary[group][pmcid] = rec
        print(f"[{group.upper()} {pmcid}] {dt}s | findings={len(findings)} tiers={tiers} cats={cats}")
        for sf in rec["sample_findings"][:5]:
            print("   ->", sf)
    else:
        print(f"[{group.upper()} {pmcid}] FAILED rc={proc.returncode} err={proc.stderr[:300]}")

with open(OUT / "case3_r1_seq_reagent_summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)
print("\nSaved R1 Case 3 Seek & Blastn + ICLAC v14 summary!")
