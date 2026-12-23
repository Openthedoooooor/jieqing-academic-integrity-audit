#!/usr/bin/env python3
"""
Method Wave M19 - Step 2:
Symmetric oligonucleotide extractor across ALL 3 regions (CHINA, US_EU, ROW):
  - JATS XML <table-wrap>
  - JATS XML Methods inline text
  - Publisher ESM .xlsx / .docx (stdlib zipfile fallback + openpyxl)
  - Publisher ESM .pdf (pdftotext -layout)
Selects exact randomized quotas of papers containing >= 2 testable
qPCR / shRNA / siRNA oligonucleotide sequences:
  CHINA = 250, US_EU = 250, ROW = 100
Capped at 6 threads on R1.
"""
import concurrent.futures
import json
import os
import random
import re
import subprocess
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

BASE = Path.home() / "audit_M19_global_blast_rct"
POOL_PATH = BASE / "candidate_pool_m19.json"
ESM_DIR = BASE / "esm"
RES_DIR = BASE / "results"
ESM_DIR.mkdir(parents=True, exist_ok=True)
RES_DIR.mkdir(parents=True, exist_ok=True)

OUT_COHORT = BASE / "cohort_manifest_m19.json"
OUT_OLIGOS = RES_DIR / "extracted_oligos_m19.jsonl"
OUT_STATS = RES_DIR / "extraction_stats_m19.json"

FINAL_TARGETS = {"CHINA": 250, "US_EU": 250, "ROW": 100}
TESTABLE_ASSAYS = {"qPCR", "shRNA", "siRNA"}
HEADERS = {"User-Agent": "Mozilla/5.0 ScientificIntegrityAuditM19/1.0"}

SPECIAL_ASSAY_RE = re.compile(
    r"\b(chip|chromatin\s+immunoprecip|promoter|bisulfite|methylation|\bmsp\b|\busp\b|"
    r"mutagenesis|point\s+mutation|clone|cloning|subclon|vector|plasmid|construct|"
    r"overexpress|restriction|luciferase\s+reporter|pgl3|pmir|pcdna|lentivir.*insert|"
    r"genotyp|tail\s+dna|gdna|knockout\s+check|sanger|sequencing\s+primer|"
    r"circrna|circ[-_]|back[- ]?splice|divergent|mir[-_]\d|microrna|stem[- ]?loop|"
    r"u6\s+forward|fish\s+probe|emsa|rip[- ]?qpcr|cut&tag|cut&run|atac|crispr\s+edit|"
    r"off[- ]?target|indel|hdr|ssodn|template)\b",
    re.I,
)
SGRNA_RE = re.compile(r"\b(sgrna|grna|guide\s*rna|crispr|cas9|spcas9|lenti[- ]?crispr)\b", re.I)
SHRNA_RE = re.compile(r"\b(shrna|sh[-_ ]|short\s+hairpin)\b", re.I)
SIRNA_RE = re.compile(r"\b(sirna|si[-_ ]|small\s+interfering|aso\b|antisense)\b", re.I)
QPCR_RE = re.compile(r"\b(qpcr|rt[- ]?qpcr|rt[- ]?pcr|qrt[- ]?pcr|real[- ]?time|pcr|sybr|primer)\b", re.I)
DNA_TOKEN_RE = re.compile(r"(?<![A-Za-z])(?:5['’′]\s*[-–]?\s*)?([ACGTUacgtu]{18,28})(?:\s*[-–]?\s*3['’′])?(?![A-Za-z])")


def clean_seq(raw):
    if not raw:
        return ""
    s = str(raw).strip()
    s = re.sub(r"5['’′]?\s*[-–—]?\s*", "", s, flags=re.I)
    s = re.sub(r"\s*[-–—]?\s*3['’′]?", "", s, flags=re.I)
    s = re.sub(r"^(?:f|r|fwd|rev|forward|reverse|sense|antisense|target)\s*[:=]\s*", "", s, flags=re.I)
    s = re.sub(r"(\(?d?t\)?\s*){2}$", "", s, flags=re.I)
    s = re.sub(r"[^A-Za-z]", "", s)
    s = s.upper().replace("U", "T")
    if not (18 <= len(s) <= 30):
        return ""
    if not re.match(r"^[ACGT]+$", s):
        return ""
    if len(set(s)) < 3:
        return ""
    if re.search(r"(A{7,}|T{7,}|G{7,}|C{7,})", s):
        return ""
    return s


def is_likely_oligo_cell(val):
    return bool(clean_seq(val))


def detect_species(text, default_sp="unknown"):
    if not text:
        return default_sp
    t = text.lower()
    has_h = bool(re.search(r"\b(human|homo\s+sapiens|hsa[-_])\b", t))
    has_m = bool(re.search(r"\b(mouse|mice|murine|mus\s+musculus|mmu[-_])\b", t))
    has_r = bool(re.search(r"\b(rat|rattus\s+norvegicus|rno[-_])\b", t))
    if re.search(r"\bh[-_]?[A-Z]{2,}[A-Z0-9]*\b", text) and not has_m:
        has_h = True
    if re.search(r"\bm[-_]?[A-Z][a-z]{2,}[a-z0-9]*\b", text) and not has_h:
        has_m = True
    if has_h and not has_m and not has_r:
        return "human"
    if has_m and not has_h and not has_r:
        return "mouse"
    if has_r and not has_h and not has_m:
        return "rat"
    if has_h and has_m:
        return "both"
    return default_sp


def detect_assay(context, gene_label=""):
    c = f"{context} {gene_label}"
    if SGRNA_RE.search(c):
        return "sgRNA"
    if SPECIAL_ASSAY_RE.search(c):
        cl = c.lower()
        if "chip" in cl or "chromatin" in cl:
            return "ChIP"
        if "bisulfite" in cl or "methylation" in cl or "msp" in cl or "usp" in cl:
            return "bisulfite"
        if "circ" in cl or "back-splice" in cl or "backsplic" in cl:
            return "circRNA"
        if "mutagen" in cl or "point mut" in cl:
            return "mutagenesis"
        if "clon" in cl or "vector" in cl or "plasmid" in cl or "subclon" in cl or "restriction" in cl:
            return "cloning"
        if "mir-" in cl or "microrna" in cl or "stem-loop" in cl:
            return "miRNA"
        return "genomic_other"
    if SHRNA_RE.search(gene_label) or (SHRNA_RE.search(context) and not QPCR_RE.search(gene_label)):
        return "shRNA"
    if SIRNA_RE.search(gene_label) or (SIRNA_RE.search(context) and not QPCR_RE.search(gene_label)):
        return "siRNA"
    return "qPCR"


def parse_table_rows(rows, caption="", source_channel="PMC_XML", paper_species="unknown", pmcid=""):
    if not rows or len(rows) < 2:
        return []
    table_species = detect_species(caption, paper_species)
    hdr_idx = -1
    col_gene = col_fwd = col_rev = col_seq = col_sp = col_type = None
    for ri in range(min(4, len(rows))):
        r_low = [c.lower().strip() for c in rows[ri]]
        joined = " ".join(r_low)
        if any(k in joined for k in ("forward", "reverse", "sequence", "primer", "target", "shrna", "sirna", "sgrna", "sense", "5'-", "5′")):
            cf = cr = cs = cg = csp = ct = None
            for ci, cell in enumerate(r_low):
                if cf is None and re.search(r"\b(forward|fwd|sense|^f$|^f\s|f\s*primer|primer\s*f|5'?\s*f)\b", cell):
                    cf = ci
                elif cr is None and re.search(r"\b(reverse|rev|antisense|^r$|^r\s|r\s*primer|primer\s*r|3'?\s*r)\b", cell):
                    cr = ci
                elif cs is None and re.search(r"(sequence|seq\b|target|oligo|shrna|sirna|sgrna)", cell) and "forward" not in cell and "reverse" not in cell:
                    cs = ci
                elif cg is None and re.search(r"\b(gene|name|target\s*gene|symbol|primer\s*name|id|label|description)\b", cell):
                    cg = ci
                elif csp is None and re.search(r"\b(species|organism|host)\b", cell):
                    csp = ci
                elif ct is None and re.search(r"\b(type|assay|application|direction|orientation|strand)\b", cell):
                    ct = ci
            if cf is not None or cr is not None or cs is not None:
                hdr_idx = ri
                col_gene = cg if cg is not None else 0
                col_fwd, col_rev, col_seq, col_sp, col_type = cf, cr, cs, csp, ct
                break

    records = []
    start = hdr_idx + 1 if hdr_idx >= 0 else 0
    last_gene = ""
    current_species = table_species
    current_section = caption
    pending_f = None

    for ri in range(start, len(rows)):
        row = [c.strip() for c in rows[ri]]
        if not any(row):
            continue
        non_empty = [c for c in row if c]
        if len(non_empty) == 1 or (len(non_empty) == 2 and not any(is_likely_oligo_cell(c) for c in row)):
            banner = " ".join(non_empty)
            if not any(is_likely_oligo_cell(c) for c in row):
                sp_b = detect_species(banner, "")
                if sp_b in ("human", "mouse", "rat"):
                    current_species = sp_b
                if any(k in banner.lower() for k in ("primer", "shrna", "sirna", "sgrna", "chip", "bisulfite", "circ", "clon", "mutagen", "qpcr", "human", "mouse")):
                    current_section = f"{caption} | {banner}"
                continue

        if col_fwd is not None and col_rev is not None:
            g = row[col_gene] if col_gene < len(row) else ""
            if g:
                last_gene = g
            else:
                g = last_gene
            f_seq = clean_seq(row[col_fwd] if col_fwd < len(row) else "")
            r_seq = clean_seq(row[col_rev] if col_rev < len(row) else "")
            if f_seq or r_seq:
                sp = detect_species(row[col_sp] if (col_sp is not None and col_sp < len(row)) else "", "")
                if not sp or sp == "unknown":
                    sp = detect_species(g, current_species)
                t_val = row[col_type] if (col_type is not None and col_type < len(row)) else ""
                assay = detect_assay(f"{current_section} {t_val}", g)
                records.append({
                    "pmcid": pmcid, "gene_raw": g[:80], "species": sp, "assay_type": assay,
                    "fwd_seq": f_seq, "rev_seq": r_seq, "target_seq": "",
                    "source_channel": source_channel, "caption": current_section[:180],
                })
                continue

        if col_seq is not None and col_seq < len(row):
            s_seq = clean_seq(row[col_seq])
            if s_seq:
                g = row[col_gene] if col_gene < len(row) else ""
                if g:
                    last_gene = g
                else:
                    g = last_gene
                t_val = row[col_type] if (col_type is not None and col_type < len(row)) else ""
                sp = detect_species(row[col_sp] if (col_sp is not None and col_sp < len(row)) else "", "")
                if not sp or sp == "unknown":
                    sp = detect_species(g, current_species)
                assay = detect_assay(f"{current_section} {t_val}", g)
                gl = f"{g} {t_val}".lower()
                is_f = bool(re.search(r"(\bforward\b|\bfwd\b|[-_\s]f$|[-_\s]f\d*$|sense\b)", gl)) and "antisense" not in gl
                is_r = bool(re.search(r"(\breverse\b|\brev\b|[-_\s]r$|[-_\s]r\d*$|antisense\b)", gl))
                if assay == "qPCR" and is_f:
                    pending_f = (re.sub(r"[-_\s]*(forward|fwd|sense|f)$", "", g, flags=re.I).strip(), s_seq, sp, assay)
                    continue
                elif assay == "qPCR" and is_r and pending_f is not None:
                    pg, pf_seq, psp, passay = pending_f
                    records.append({
                        "pmcid": pmcid, "gene_raw": (pg or g)[:80], "species": psp or sp, "assay_type": passay,
                        "fwd_seq": pf_seq, "rev_seq": s_seq, "target_seq": "",
                        "source_channel": source_channel, "caption": current_section[:180],
                    })
                    pending_f = None
                    continue
                else:
                    records.append({
                        "pmcid": pmcid, "gene_raw": g[:80], "species": sp, "assay_type": assay,
                        "fwd_seq": "", "rev_seq": "", "target_seq": s_seq,
                        "source_channel": source_channel, "caption": current_section[:180],
                    })
                    continue

        oligos = [(ci, clean_seq(c)) for ci, c in enumerate(row) if clean_seq(c)]
        if oligos:
            g = row[0] if not clean_seq(row[0]) else last_gene
            if g and not clean_seq(g):
                last_gene = g
            sp = detect_species(g, current_species)
            assay = detect_assay(current_section, g)
            if len(oligos) >= 2 and oligos[0][0] != oligos[1][0]:
                records.append({
                    "pmcid": pmcid, "gene_raw": g[:80], "species": sp, "assay_type": assay,
                    "fwd_seq": oligos[0][1], "rev_seq": oligos[1][1], "target_seq": "",
                    "source_channel": source_channel, "caption": current_section[:180],
                })
            elif len(oligos) == 1:
                records.append({
                    "pmcid": pmcid, "gene_raw": g[:80], "species": sp, "assay_type": assay,
                    "fwd_seq": "", "rev_seq": "", "target_seq": oligos[0][1],
                    "source_channel": source_channel, "caption": current_section[:180],
                })
    return records


def extract_jats_tables(root, pmcid, paper_species):
    recs = []
    for tw in root.findall(".//table-wrap"):
        cap_parts = []
        lbl = tw.find("label")
        if lbl is not None:
            cap_parts.append(" ".join("".join(lbl.itertext()).split()))
        cap = tw.find("caption")
        if cap is not None:
            cap_parts.append(" ".join("".join(cap.itertext()).split()))
        caption = " ".join(cap_parts)
        for tbl in tw.findall(".//table"):
            rows = []
            span_map = {}
            for ri, tr in enumerate(tbl.findall(".//tr")):
                row = []
                ci = 0
                for cell in tr:
                    if cell.tag not in ("th", "td"):
                        continue
                    while (ri, ci) in span_map:
                        row.append(span_map[(ri, ci)])
                        ci += 1
                    txt = " ".join("".join(cell.itertext()).split())
                    cs = int(cell.attrib.get("colspan", "1") or "1")
                    rs = int(cell.attrib.get("rowspan", "1") or "1")
                    for r_off in range(rs):
                        for c_off in range(cs):
                            if r_off == 0:
                                row.append(txt)
                            else:
                                span_map[(ri + r_off, ci + c_off)] = txt
                    ci += cs
                while (ri, ci) in span_map:
                    row.append(span_map[(ri, ci)])
                    ci += 1
                if row:
                    rows.append(row)
            if rows and re.search(r"[ACGTUacgtu]{18,}", " ".join(" ".join(r) for r in rows)):
                recs.extend(parse_table_rows(rows, caption=caption, source_channel="PMC_XML", paper_species=paper_species, pmcid=pmcid))
    return recs


def extract_methods_inline(root, pmcid, paper_species):
    recs = []
    for p in root.findall(".//sec//p"):
        txt = " ".join("".join(p.itertext()).split())
        if len(txt) < 30 or not re.search(r"[ACGTUacgtu]{18,}", txt):
            continue
        for m in re.finditer(
            r"([A-Za-z][A-Za-z0-9\-_]{1,18})\s*[:\(,;\s]{1,6}(?:forward|fwd|F)\s*[:=\s\-]{0,5}5['’′]?\s*[-–]?\s*([ACGTUacgtu]{18,28})\s*[-–]?\s*3['’′]?\s*[,;\s]{1,8}(?:and\s+)?(?:reverse|rev|R)\s*[:=\s\-]{0,5}5['’′]?\s*[-–]?\s*([ACGTUacgtu]{18,28})",
            txt, re.I,
        ):
            g, f_raw, r_raw = m.group(1), m.group(2), m.group(3)
            if g.lower() in ("primer", "primers", "sequence", "the", "were", "was", "are", "used", "using", "human", "mouse"):
                continue
            fs, rs = clean_seq(f_raw), clean_seq(r_raw)
            if fs and rs:
                recs.append({
                    "pmcid": pmcid, "gene_raw": g[:80], "species": detect_species(txt[:200], paper_species),
                    "assay_type": detect_assay(txt[:200], g), "fwd_seq": fs, "rev_seq": rs, "target_seq": "",
                    "source_channel": "PMC_XML_TEXT", "caption": "Methods inline",
                })
        for m in re.finditer(
            r"\b((?:si|sh)[-_]?[A-Za-z][A-Za-z0-9\-_]{1,16})\s*[:=\(]{1,4}\s*(?:sense\s*[:=]?\s*)?5['’′]?\s*[-–]?\s*([ACGTUacgtu]{18,25})",
            txt, re.I,
        ):
            g, t_raw = m.group(1), m.group(2)
            ts = clean_seq(t_raw)
            if ts:
                recs.append({
                    "pmcid": pmcid, "gene_raw": g[:80], "species": paper_species,
                    "assay_type": "shRNA" if g.lower().startswith("sh") else "siRNA",
                    "fwd_seq": "", "rev_seq": "", "target_seq": ts,
                    "source_channel": "PMC_XML_TEXT", "caption": "Methods inline",
                })
    return recs


def parse_docx_tables(path, pmcid, paper_species):
    recs = []
    try:
        with zipfile.ZipFile(path, "r") as z:
            if "word/document.xml" not in z.namelist():
                return []
            root = ET.fromstring(z.read("word/document.xml"))
    except Exception:
        return []
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    body = root.find("w:body", ns)
    if body is None:
        return []
    last_para = ""
    for child in body:
        tag = child.tag.split("}")[-1]
        if tag == "p":
            txt = " ".join("".join(t.text or "" for t in child.findall(".//w:t", ns)).split())
            if txt:
                last_para = txt[:200]
        elif tag == "tbl":
            rows = []
            for tr in child.findall("w:tr", ns):
                row = [" ".join("".join(t.text or "" for t in tc.findall(".//w:t", ns)).split()) for tc in tr.findall("w:tc", ns)]
                if any(row):
                    rows.append(row)
            if rows and re.search(r"[ACGTUacgtu]{18,}", " ".join(" ".join(r) for r in rows)):
                recs.extend(parse_table_rows(rows, caption=last_para, source_channel="ESM_docx", paper_species=paper_species, pmcid=pmcid))
    return recs


def parse_xlsx_tables(path, pmcid, paper_species):
    recs = []
    try:
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for sname in wb.sheetnames:
            ws = wb[sname]
            rows = []
            for i, r in enumerate(ws.iter_rows(values_only=True)):
                if i > 1500:
                    break
                row = ["" if c is None else str(c).strip() for c in r[:20]]
                if any(row):
                    rows.append(row)
            if rows and re.search(r"[ACGTUacgtu]{18,}", " ".join(" ".join(r) for r in rows[:200])):
                recs.extend(parse_table_rows(rows, caption=sname, source_channel="ESM_xlsx", paper_species=paper_species, pmcid=pmcid))
        wb.close()
        return recs
    except Exception:
        pass
    try:
        with zipfile.ZipFile(path, "r") as z:
            sst = []
            if "xl/sharedStrings.xml" in z.namelist():
                sr = ET.fromstring(z.read("xl/sharedStrings.xml"))
                ns_t = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t"
                for si in sr.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si"):
                    sst.append("".join(t.text or "" for t in si.iter(ns_t)))
            ns_s = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
            for name in sorted(z.namelist()):
                if not re.match(r"xl/worksheets/sheet\d+\.xml$", name):
                    continue
                wr = ET.fromstring(z.read(name))
                rows = []
                for row_el in wr.findall(f".//{ns_s}row")[:1500]:
                    row = []
                    for c_el in row_el.findall(f"{ns_s}c")[:20]:
                        t = c_el.attrib.get("t", "")
                        v_el = c_el.find(f"{ns_s}v")
                        val = ""
                        if v_el is not None and v_el.text is not None:
                            val = sst[int(v_el.text)] if (t == "s" and int(v_el.text) < len(sst)) else v_el.text
                        elif t == "inlineStr":
                            is_el = c_el.find(f"{ns_s}is")
                            if is_el is not None:
                                val = "".join(tt.text or "" for tt in is_el.iter(f"{ns_s}t"))
                        row.append(val.strip())
                    if any(row):
                        rows.append(row)
                if rows and re.search(r"[ACGTUacgtu]{18,}", " ".join(" ".join(r) for r in rows[:200])):
                    recs.extend(parse_table_rows(rows, caption=os.path.basename(name), source_channel="ESM_xlsx", paper_species=paper_species, pmcid=pmcid))
    except Exception:
        pass
    return recs


def parse_pdf_layout(path, pmcid, paper_species):
    recs = []
    try:
        res = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True, timeout=20, errors="ignore")
        txt = res.stdout or ""
    except Exception:
        return []
    if not re.search(r"[ACGTUacgtu]{18,}", txt):
        return []
    current_caption = "ESM PDF"
    current_species = paper_species
    for line in txt.splitlines():
        ls = line.strip()
        if not ls:
            continue
        if re.search(r"\b(table\s+s?\d|primer|shrna|sirna|chip|bisulfite|circrna|cloning|mutagenesis)\b", ls, re.I) and not DNA_TOKEN_RE.search(ls):
            current_caption = ls[:180]
            sp = detect_species(ls, "")
            if sp in ("human", "mouse", "rat"):
                current_species = sp
            continue
        tokens = [clean_seq(m.group(1)) for m in DNA_TOKEN_RE.finditer(ls)]
        tokens = [t for t in tokens if t]
        if not tokens:
            continue
        # Extract leading gene label before first sequence
        first_m = DNA_TOKEN_RE.search(ls)
        prefix = ls[:first_m.start()].strip() if first_m else ""
        parts = re.split(r"\s{2,}|\t", prefix)
        gene = parts[0].strip() if parts else ""
        if not gene:
            gene = prefix.split()[0] if prefix.split() else ""
        if len(gene) > 40 or gene.lower() in ("forward", "reverse", "fwd", "rev", "primer", "sequence", "sense", "antisense"):
            continue
        sp = detect_species(prefix, current_species)
        assay = detect_assay(current_caption, gene)
        if len(tokens) >= 2:
            recs.append({
                "pmcid": pmcid, "gene_raw": gene[:80], "species": sp, "assay_type": assay,
                "fwd_seq": tokens[0], "rev_seq": tokens[1], "target_seq": "",
                "source_channel": "ESM_pdf_layout", "caption": current_caption[:180],
            })
        elif len(tokens) == 1:
            recs.append({
                "pmcid": pmcid, "gene_raw": gene[:80], "species": sp, "assay_type": assay,
                "fwd_seq": "", "rev_seq": "", "target_seq": tokens[0],
                "source_channel": "ESM_pdf_layout", "caption": current_caption[:180],
            })
    return recs


def extract_supp_hrefs(root):
    hrefs = []
    xlink = "{http://www.w3.org/1999/xlink}href"
    for sm in root.findall(".//supplementary-material"):
        h = sm.attrib.get(xlink) or sm.attrib.get("href") or ""
        if h:
            hrefs.append(h)
        for m in sm.findall(".//media"):
            mh = m.attrib.get(xlink) or m.attrib.get("href") or ""
            if mh:
                hrefs.append(mh)
    return list(dict.fromkeys(hrefs))


def download_supp_file(paper, href):
    pmcid = paper["pmcid"]
    doi = paper.get("doi", "")
    fn = os.path.basename(urllib.parse.urlparse(href).path)
    if not fn or not any(fn.lower().endswith(ext) for ext in (".docx", ".xlsx", ".pdf")):
        return None
    out_path = ESM_DIR / f"{pmcid}__{fn}"
    if out_path.exists() and out_path.stat().st_size > 300:
        return out_path
    urls = []
    if href.startswith("http"):
        urls.append(href)
    if "MOESM" in fn and doi:
        doi_enc = urllib.parse.quote(doi, safe="")
        urls.append(f"https://static-content.springer.com/esm/art%3A{doi_enc}/MediaObjects/{fn}")
    pmc_num = pmcid.replace("PMC", "")
    urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmc_num}/bin/{fn}")

    for u in urls:
        try:
            req = urllib.request.Request(u, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = resp.read(20 * 1024 * 1024)
                if len(data) < 300:
                    continue
                if fn.lower().endswith((".docx", ".xlsx")) and data[:4] != b"PK\x03\x04":
                    continue
                if fn.lower().endswith(".pdf") and data[:4] != b"%PDF":
                    continue
                out_path.write_bytes(data)
                return out_path
        except Exception:
            continue
    return None


def infer_paper_species(root):
    txt = ""
    for ab in root.findall(".//abstract"):
        txt += " " + " ".join(ab.itertext())
    for sec in root.findall(".//body//sec")[:8]:
        txt += " " + " ".join(sec.itertext())[:4000]
    tl = txt.lower()
    h = len(re.findall(r"\b(human|homo\s+sapiens|patients|hepg2|hela|a549|mcf-?7|hek293|hct116|jurkat|thp-?1|panc-?1|u87|u251)\b", tl))
    m = len(re.findall(r"\b(mouse|mice|murine|mus\s+musculus|c57bl|balb/c|raw264|nih3t3|b16|4t1|mc38|llc)\b", tl))
    if h >= 3 and m == 0:
        return "human"
    if m >= 3 and h == 0:
        return "mouse"
    if h >= 2 * max(m, 1):
        return "human"
    if m >= 2 * max(h, 1):
        return "mouse"
    return "both" if (h > 0 and m > 0) else "unknown"


def process_one(paper):
    pmcid = paper["pmcid"]
    xp = paper.get("xml_path", "")
    if not xp or not os.path.exists(xp):
        return paper, [], {"esm_dl": 0, "esm_ok": 0}
    try:
        root = ET.parse(xp).getroot()
    except Exception:
        return paper, [], {"esm_dl": 0, "esm_ok": 0}
    paper_species = infer_paper_species(root)
    recs = []
    recs.extend(extract_jats_tables(root, pmcid, paper_species))
    recs.extend(extract_methods_inline(root, pmcid, paper_species))

    # Download & parse ESM .xlsx / .docx / .pdf symmetrically (up to 4 files per paper)
    hrefs = [h for h in extract_supp_hrefs(root) if any(h.lower().endswith(ext) for ext in (".xlsx", ".docx", ".pdf"))]
    # Prioritize xlsx/docx first, then pdf
    hrefs.sort(key=lambda x: 0 if x.lower().endswith((".xlsx", ".docx")) else 1)
    esm_dl = esm_ok = 0
    for h in hrefs[:4]:
        esm_dl += 1
        p = download_supp_file(paper, h)
        if p is not None:
            esm_ok += 1
            pl = str(p).lower()
            if pl.endswith(".docx"):
                recs.extend(parse_docx_tables(p, pmcid, paper_species))
            elif pl.endswith(".xlsx"):
                recs.extend(parse_xlsx_tables(p, pmcid, paper_species))
            elif pl.endswith(".pdf"):
                recs.extend(parse_pdf_layout(p, pmcid, paper_species))

    # Deduplicate inside paper
    seen = set()
    dedup = []
    for r in recs:
        k = (r["gene_raw"].strip().upper(), r["fwd_seq"], r["rev_seq"], r["target_seq"])
        if k in seen:
            continue
        seen.add(k)
        r["region"] = paper["region"]
        r["country"] = paper["country"]
        r["year"] = paper["year"]
        r["journal"] = paper["journal"]
        r["doi"] = paper["doi"]
        r["pmid"] = paper["pmid"]
        r["last_author"] = paper["last_author"]
        r["paper_species"] = paper_species
        dedup.append(r)
    return paper, dedup, {"esm_dl": esm_dl, "esm_ok": esm_ok, "paper_species": paper_species}


def main():
    pool = json.load(open(POOL_PATH, encoding="utf-8"))
    rng = random.Random(20261221)

    cohort = []
    all_oligos = []
    region_stats = {}
    t0 = time.time()

    for reg in ("CHINA", "US_EU", "ROW"):
        cands = list(pool.get(reg, []))
        rng.shuffle(cands)
        target = FINAL_TARGETS[reg]
        accepted = 0
        scanned = 0
        esm_dl = esm_ok = 0
        by_channel = {}
        by_assay = {}

        # Process in chunks of 36 so we stop promptly once target is reached
        idx = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            while accepted < target and idx < len(cands):
                chunk = cands[idx:idx + 36]
                idx += 36
                futs = [ex.submit(process_one, p) for p in chunk]
                for fut in concurrent.futures.as_completed(futs):
                    paper, recs, st = fut.result()
                    scanned += 1
                    esm_dl += st["esm_dl"]
                    esm_ok += st["esm_ok"]
                    testable = [r for r in recs if r["assay_type"] in TESTABLE_ASSAYS]
                    n_oligos = sum((1 if r["fwd_seq"] else 0) + (1 if r["rev_seq"] else 0) + (1 if r["target_seq"] else 0) for r in testable)
                    if n_oligos >= 2 and accepted < target:
                        accepted += 1
                        p_copy = dict(paper)
                        p_copy["paper_species"] = st.get("paper_species", "unknown")
                        p_copy["n_units_extracted"] = len(recs)
                        p_copy["n_testable_units"] = len(testable)
                        p_copy["n_testable_oligos"] = n_oligos
                        cohort.append(p_copy)
                        all_oligos.extend(recs)
                        for r in recs:
                            by_channel[r["source_channel"]] = by_channel.get(r["source_channel"], 0) + 1
                            by_assay[r["assay_type"]] = by_assay.get(r["assay_type"], 0) + 1
                print(f"  [{reg}] accepted={accepted}/{target} scanned={scanned}/{len(cands)} esm={esm_ok}/{esm_dl} ({time.time()-t0:.1f}s)", flush=True)

        region_stats[reg] = {
            "target": target,
            "accepted": accepted,
            "scanned": scanned,
            "hit_rate_pct": round(100.0 * accepted / max(scanned, 1), 2),
            "esm_dl": esm_dl,
            "esm_ok": esm_ok,
            "units_by_channel": by_channel,
            "units_by_assay": by_assay,
        }

    OUT_COHORT.write_text(json.dumps(cohort, indent=1), encoding="utf-8")
    with open(OUT_OLIGOS, "w", encoding="utf-8") as f:
        for r in all_oligos:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    OUT_STATS.write_text(json.dumps({"region_stats": region_stats, "total_cohort_papers": len(cohort), "total_units": len(all_oligos)}, indent=2), encoding="utf-8")
    print("\nDONE M19 EXTRACTION:", json.dumps(region_stats, indent=2), flush=True)


if __name__ == "__main__":
    main()
