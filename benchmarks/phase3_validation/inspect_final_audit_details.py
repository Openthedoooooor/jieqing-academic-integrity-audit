import json
from pathlib import Path
import fitz

BASE = Path("/home/auditor/10T3/paper_audit/benchmarks_real")
REPRO = BASE / "repro_outputs"

print("=== [1] TEXT_CITATION JSON SCHEMA & RETRACTION WATCH HITS ===")
for grp in ["case2_retracted", "case2_clean", "case3_retracted"]:
    d = REPRO / "case2_text_citation" / grp
    if not d.exists():
        continue
    for jf in sorted(d.rglob("*_tc.json")):
        j = json.load(open(jf, encoding="utf-8"))
        if grp == "case2_retracted" and jf.name.startswith("PMC4143922"):
            print("  Full keys of text_citation JSON:", list(j.keys()))
            for k, v in j.items():
                if k not in ("citations", "references"):
                    print(f"    {k}: {str(v)[:240]}")
        # Summarize key flags across all 14 papers
        rw_self = j.get("self_retraction") or j.get("retraction_watch") or j.get("paper_retraction") or j.get("self_status")
        pps = j.get("pps_scan") or j.get("tortured_phrases") or j.get("text_scan")
        cit = j.get("citation_audit") or j.get("citations_summary")
        print(f"  [{grp} {jf.stem}] risk={j.get('overall_risk') or j.get('risk_level')} | self_rw={str(rw_self)[:120]} | pps={str(pps)[:100]}")

print("\n=== [2] PMC10507034 (CASE 4 RETRACTED SPECTRA) PAGE 3 vs PAGE 10 CHECK ===")
pdf_p = BASE / "case4_vector_spectra/retracted/PMC10507034/PMC10507034.pdf"
if pdf_p.exists():
    doc = fitz.open(pdf_p)
    for pno in [2, 9]:  # 0-indexed page 3 and page 10
        if pno < len(doc):
            txt = " ".join(doc[pno].get_text().split())
            print(f"  Page {pno+1} text snippet: {txt[:500]}")
    doc.close()

print("\n=== [3] R1 CASE 3 SEQ_REAGENT EXACT EVIDENCE (ALL 4 RETRACTED + 3 CLEAN) ===")
for pmcid in ["PMC5438171", "PMC11929837", "PMC4664398", "PMC5158319", "PMC12552549", "PMC11614886", "PMC11390108"]:
    p = REPRO / "case3_seq_reagent_r1" / f"{pmcid}_seq_reagent.json"
    if not p.exists():
        continue
    j = json.load(open(p, encoding="utf-8"))
    print(f"\n  [{pmcid}] total_seq={j['summary']['total_sequences']} valid={j['summary']['valid_sequences']} iclac={j['summary']['iclac_cell_line_hits']} findings={j['summary']['total_findings']}")
    for f in j.get("findings", []):
        te = f.get("technical_evidence", {})
        if f["category"] == "iclac_misidentified_cell_line":
            print(f"    [{f['tier']}] ICLAC: matched='{te.get('matched_text')}' canon='{te.get('canonical_name')}' -> contam='{te.get('contaminating_cell_line')}' | ctx={str(te.get('context_snippets', [''])[0])[:110]}")
        else:
            print(f"    [{f['tier']}] {f['category']}: seq={te.get('sequence_dna')} claimed={te.get('claimed_gene')} top_human={te.get('top_human_genes', [])[:3]} | ctx={str(te.get('context_snippet', ''))[:120]}")
