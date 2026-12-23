#!/usr/bin/env python3
"""Deep raw-artifact inspection for all 15 M20 surviving candidate papers (0% FP gate)."""
import json
import re
import subprocess
from pathlib import Path

BASE = Path.home() / "audit_M20_esm_blast_w8"
MANIFEST = {m["pmcid"]: m for m in json.loads((BASE / "manifest_m20.json").read_text(encoding="utf-8"))}

TARGETS = [
    ("PMC13639025", ["Eif4e1b", "EIF4EBP1"]),
    ("PMC13601516", ["WTAP", "FTO"]),
    ("PMC13586256", ["Nrf2", "NF2", "NFE2L2"]),
    ("PMC13049746", ["KRT23", "USP35", "ZNF786", "ETS2"]),
    ("PMC12964867", ["RAB7A", "IMMP2L"]),
    ("PMC13796062", ["SPOP", "si-control", "TXNIP", "IWS1"]),
    ("PMC13713549", ["CASP7", "RBM19", "NKAIN3"]),
    ("PMC13247160", ["JAB1", "GAPDH"]),
    ("PMC12888490", ["H2-Q4", "H2-K1"]),
    ("PMC12506269", ["ENO1", "SENP3"]),
    ("PMC12273286", ["KIF4A", "RNASEH2A", "UBE2S", "CDK1", "CDK2", "CDK4"]),
    ("PMC13473583", ["IL12", "Cxcl8", "CXCL12", "CTCCAAACCTTTCCACCCCA"]),
    ("PMC12867762", ["Tbkbp1", "GAAAAGCGACTTGGAGACAGA"]),
    ("PMC12398038", ["NANOG", "ACACTGGCTGAATCCTTCCTCTCC"]),
    ("PMC12382293", ["TNF", "TNFα", "Table 1a"]),
]

def search_docx(path, kws):
    import docx
    d = docx.Document(str(path))
    hits = []
    for ti, t in enumerate(d.tables):
        rows = [[c.text.replace("\n", " ").strip() for c in r.cells] for r in t.rows]
        for ri, r in enumerate(rows):
            joined = " | ".join(r)
            if any(k.lower() in joined.lower() for k in kws):
                # include +-1 context row
                lo = max(0, ri - 1)
                hi = min(len(rows), ri + 2)
                hits.append((f"T{ti}:R{ri}", [" | ".join(x) for x in rows[lo:hi]]))
    return hits

def search_xlsx(path, kws):
    import openpyxl
    wb = openpyxl.load_workbook(str(path), data_only=True, read_only=True)
    hits = []
    for sn in wb.sheetnames:
        ws = wb[sn]
        rows = []
        for r in ws.iter_rows(values_only=True):
            rows.append(" | ".join("" if v is None else str(v).replace("\n", " ")[:40] for v in r[:8]))
        for ri, joined in enumerate(rows):
            if any(k.lower() in joined.lower() for k in kws):
                lo = max(0, ri - 1)
                hi = min(len(rows), ri + 2)
                hits.append((f"{sn}:R{ri+1}", rows[lo:hi]))
    wb.close()
    return hits

def search_pdf(path, kws):
    txt = subprocess.check_output(["pdftotext", "-layout", str(path), "-"], text=True, errors="ignore")
    lines = txt.splitlines()
    hits = []
    for li, line in enumerate(lines):
        if any(k.lower() in line.lower() for k in kws):
            lo = max(0, li - 1)
            hi = min(len(lines), li + 2)
            hits.append((f"L{li+1}", lines[lo:hi]))
    return hits

for pmcid, kws in TARGETS:
    m = MANIFEST.get(pmcid, {})
    print(f"\n==================== {pmcid} ({m.get('year')}, {m.get('journal_key')}, PMID={m.get('pmid')}, DOI={m.get('doi')}) ====================")
    print(f"  Title: {m.get('title','')[:120]}")
    print(f"  PI: {m.get('corresponding_author','')} | Inst: {m.get('institution','')[:100]}")

    # Check extracted jsonl rows for exact sequences of this paper
    jl_hits = []
    for line in (BASE / "results" / "extracted_oligos_m20.jsonl").open(encoding="utf-8"):
        if f'"{pmcid}"' in line:
            r = json.loads(line)
            if any(k.lower() in (str(r.get("gene_raw","")) + " " + str(r.get("fwd_seq","")) + " " + str(r.get("rev_seq","")) + " " + str(r.get("target_seq",""))).lower() for k in kws):
                jl_hits.append(r)
    for r in jl_hits[:12]:
        print(f"  [JSONL] {r.get('source_channel')} | {r.get('assay_type')} | gene='{r.get('gene_raw')}' | sp={r.get('species')} | F={r.get('fwd_seq')} | R={r.get('rev_seq')} | T={r.get('target_seq')} | cap={str(r.get('caption',''))[:55]}")

    # Inspect raw ESM files
    found_files = list((BASE / "esm").glob(f"{pmcid}*")) + list((BASE / "esm_pdf").glob(f"{pmcid}*"))
    for fp in found_files[:4]:
        try:
            if fp.suffix.lower() == ".docx":
                hits = search_docx(fp, kws)
            elif fp.suffix.lower() == ".xlsx":
                hits = search_xlsx(fp, kws)
            elif fp.suffix.lower() == ".pdf":
                hits = search_pdf(fp, kws)
            else:
                hits = []
            if hits:
                print(f"  [RAW {fp.name}] {len(hits)} row matches:")
                for loc, ctx in hits[:6]:
                    print(f"    @{loc}:")
                    for cl in ctx:
                        print(f"      {cl[:150]}")
        except Exception as e:
            print(f"  [RAW ERR {fp.name}] {e}")

    # For PMC_XML_TEXT hits like PMC13796062, also inspect XML text
    if pmcid == "PMC13796062":
        xtxt = (BASE / "downloads" / f"{pmcid}.xml").read_text(encoding="utf-8", errors="ignore")
        plain = re.sub(r"<[^>]+>", " ", xtxt)
        plain = " ".join(plain.split())
        for kw in ["si-SPOP", "si-control", "TXNIP"]:
            idx = plain.lower().find(kw.lower())
            if idx >= 0:
                print(f"  [XML '{kw}'] ...{plain[max(0,idx-60):idx+220]}...")
