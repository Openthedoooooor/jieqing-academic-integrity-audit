#!/usr/bin/env python3
"""
Blind Raw Evidence Dumper (M19):
For every blind_id in blind_shortlist_m19.json, locate the exact raw sequence(s)
inside the paper's XML / ESM .docx / .xlsx / .pdf, plus the paper's abstract/methods
species summary (scrubbing country/city/university/author/journal names!).
Prints ZERO region, country, author, journal, DOI, or PMCID!
"""
import json
import os
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

BASE = Path.home() / "audit_M19_global_blast_rct"
SHORTLIST = json.load(open(BASE / "results" / "blind_shortlist_m19.json", encoding="utf-8"))
UNBLIND = json.load(open(BASE / "results" / "unblind_key_m19.json", encoding="utf-8"))
COHORT = {c["pmcid"]: c for c in json.load(open(BASE / "cohort_manifest_m19.json", encoding="utf-8"))}
ESM_DIR = BASE / "esm"


def get_species_context(xml_path):
    try:
        root = ET.parse(xml_path).getroot()
    except Exception:
        return "xml_err"
    txt = ""
    for ab in root.findall(".//abstract"):
        txt += " " + " ".join(ab.itertext())
    for sec in root.findall(".//body//sec")[:6]:
        txt += " " + " ".join(sec.itertext())[:2500]
    tl = txt.lower()
    counts = {}
    for k, pat in [
        ("human", r"\b(human|homo\s+sapiens|patients|hepg2|hela|a549|mcf-?7|hek293|hct116|jurkat|thp-?1|panc-?1|u87|u251|lncap|c4-2b|sw480)\b"),
        ("mouse", r"\b(mouse|mice|murine|mus\s+musculus|c57bl|balb/c|raw264|nih3t3|b16|4t1|mc38|llc|c2c12|3t3-l1|bmdm)\b"),
        ("rat", r"\b(rat|rats|rattus\s+norvegicus|sprague[- ]dawley|wistar|pc12|h9c2|nrk)\b"),
        ("non_hm_sp", r"\b(zebrafish|drosophila|pig|porcine|sus\s+scrofa|bovine|cattle|chicken|rabbit|dog|canine|sheep|goat|monkey|macaque|daphnia|d\.\s*magna|arabidopsis|rice|wheat|maize|yeast|saccharomyces|e\.\s*coli|staphylococcus|streptococcus|virus|hiv|kshv|sars-cov|influenza|hbv|hcv)\b"),
    ]:
        counts[k] = len(re.findall(pat, tl))
    return counts


def find_seq_context_xml(xml_path, seqs, label=""):
    try:
        raw = Path(xml_path).read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return []
    hits = []
    # Parse table rows
    try:
        root = ET.fromstring(raw)
        for tw in root.findall(".//table-wrap"):
            cap = " ".join("".join(c.itertext()) for c in tw.findall("caption"))
            lbl = " ".join("".join(c.itertext()) for c in tw.findall("label"))
            for tr in tw.findall(".//tr"):
                rt = " | ".join(" ".join("".join(td.itertext()).split()) for td in tr if td.tag in ("th", "td"))
                rt_up = re.sub(r"[^ACGTU]", "", rt.upper()).replace("U", "T")
                if any(s in rt_up for s in seqs if s):
                    # Also grab header row
                    hits.append(f"XML_TBL [{lbl} {cap[:60]}]: {rt[:240]}")
        if not hits:
            for p in root.findall(".//p"):
                pt = " ".join("".join(p.itertext()).split())
                pt_up = re.sub(r"[^ACGTU]", "", pt.upper()).replace("U", "T")
                if any(s in pt_up for s in seqs if s):
                    hits.append(f"XML_TXT: {pt[:260]}")
    except Exception:
        pass
    return hits[:4]


def find_seq_context_esm(pmcid, seqs):
    hits = []
    for p in sorted(ESM_DIR.glob(f"{pmcid}__*")):
        pl = p.name.lower()
        if pl.endswith(".docx"):
            try:
                with zipfile.ZipFile(p) as z:
                    root = ET.fromstring(z.read("word/document.xml"))
                ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
                for tr in root.findall(".//w:tr", ns):
                    cells = [" ".join("".join(t.text or "" for t in tc.findall(".//w:t", ns)).split()) for tc in tr.findall("w:tc", ns)]
                    rt = " | ".join(cells)
                    rt_up = re.sub(r"[^ACGTU]", "", rt.upper()).replace("U", "T")
                    if any(s in rt_up for s in seqs if s):
                        hits.append(f"DOCX: {rt[:240]}")
            except Exception:
                pass
        elif pl.endswith(".xlsx"):
            try:
                import openpyxl
                wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
                for sn in wb.sheetnames:
                    ws = wb[sn]
                    for r in ws.iter_rows(values_only=True):
                        rt = " | ".join("" if c is None else str(c).strip() for c in r[:12])
                        rt_up = re.sub(r"[^ACGTU]", "", rt.upper()).replace("U", "T")
                        if any(s in rt_up for s in seqs if s):
                            hits.append(f"XLSX[{sn}]: {rt[:240]}")
                            if len(hits) >= 4:
                                break
                wb.close()
            except Exception:
                pass
        elif pl.endswith(".pdf"):
            try:
                res = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True, timeout=15, errors="ignore")
                for ln in (res.stdout or "").splitlines():
                    ln_up = re.sub(r"[^ACGTU]", "", ln.upper()).replace("U", "T")
                    if any(s in ln_up for s in seqs if s):
                        hits.append(f"PDF: {ln.strip()[:240]}")
                        if len(hits) >= 4:
                            break
            except Exception:
                pass
        if len(hits) >= 4:
            break
    return hits[:4]


def main():
    out = []
    for c in SHORTLIST:
        bid = c["blind_id"]
        meta = UNBLIND[bid]
        pmcid = meta["pmcid"]
        xp = COHORT[pmcid]["xml_path"]
        seqs = [s for s in (c.get("fwd_seq", ""), c.get("rev_seq", ""), c.get("target_seq", "")) if s]
        sp_ctx = get_species_context(xp)
        raw_hits = find_seq_context_xml(xp, seqs)
        if not raw_hits:
            raw_hits = find_seq_context_esm(pmcid, seqs)
        # Count exact occurrences of fwd_seq in raw hits for F==R check
        out.append({
            "blind_id": bid,
            "defect_type": c["defect_type"],
            "source_channel": c["source_channel"],
            "species_claimed": c["species"],
            "species_counts": sp_ctx,
            "gene_raw": c["gene_raw"],
            "fwd_seq": c.get("fwd_seq", ""),
            "rev_seq": c.get("rev_seq", ""),
            "target_seq": c.get("target_seq", ""),
            "evidence": c["evidence"],
            "caption": c["caption"],
            "raw_rows": raw_hits,
        })
    (BASE / "results" / "blind_raw_evidence_m19.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved blind_raw_evidence_m19.json ({len(out)} records)")


if __name__ == "__main__":
    main()
