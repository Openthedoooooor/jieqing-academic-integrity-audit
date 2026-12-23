#!/usr/bin/env python3
"""
M10 Step 3: Extract oligonucleotide sequences (qPCR/shRNA/siRNA/sgRNA)
from PMC JATS XML <table-wrap> + Methods text + ESM .docx/.xlsx files.
Pure stdlib for .docx and .xlsx fallback (zero python-docx dependency).
"""
import concurrent.futures
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

BASE = Path.home() / "audit_M10_blast_w7"
MANIFEST_PATH = BASE / "manifest_m10.json"
ESM_DIR = BASE / "esm"
ESM_DIR.mkdir(parents=True, exist_ok=True)
OUT_RECORDS = BASE / "results" / "extracted_oligos_m10.jsonl"
OUT_STATS = BASE / "results" / "extraction_stats_m10.json"
(BASE / "results").mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 ScientificIntegrityAudit/1.0"}

# Sequence regex & cleanup
PURE_DNA_RE = re.compile(r"^[ACGTUacgtu]{18,32}$")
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
NC_RE = re.compile(r"\b(nc|negative\s*control|non[- ]?target(?:ing)?|scrambl\w*|ctrl|control|shctrl|sinc|shnc|sictrl|shnt|sint|si[-_]?nc|sh[-_]?nc|si[-_]?ctrl|sh[-_]?ctrl)\b", re.I)


def clean_seq(raw):
    if not raw:
        return ""
    s = str(raw).strip()
    # Remove 5'-, 3'-, spaces, hyphens, invisible chars, labels
    s = re.sub(r"5['’′]?\s*[-–—]?\s*", "", s, flags=re.I)
    s = re.sub(r"\s*[-–—]?\s*3['’′]?", "", s, flags=re.I)
    s = re.sub(r"^(?:f|r|fwd|rev|forward|reverse|sense|antisense|target)\s*[:=]\s*", "", s, flags=re.I)
    # Remove dTdT or [dT][dT] overhang markers at end
    s = re.sub(r"(\(?d?t\)?\s*){2}$", "", s, flags=re.I)
    s = re.sub(r"[^A-Za-z]", "", s)
    s = s.upper().replace("U", "T")
    # Remove trailing TT overhang if length is 21-23
    if len(s) in (21, 22, 23) and s.endswith("TT"):
        pass  # keep raw-like normalized version; BLAST handles 19-21 nt overlap cleanly
    if not (18 <= len(s) <= 30):
        return ""
    if not re.match(r"^[ACGT]+$", s):
        return ""
    if len(set(s)) < 3:
        return ""
    # Reject trivial repeats
    if re.search(r"(A{7,}|T{7,}|G{7,}|C{7,})", s):
        return ""
    return s


def is_likely_oligo_cell(val):
    if not val:
        return False
    return bool(clean_seq(val))


def detect_species(text, default_sp="unknown"):
    if not text:
        return default_sp
    t = text.lower()
    has_h = bool(re.search(r"\b(human|homo\s+sapiens|hsa[-_]|h(?=[A-Z]{2,}))\b", t))
    has_m = bool(re.search(r"\b(mouse|mice|murine|mus\s+musculus|mmu[-_]|m(?=[A-Z][a-z]{2,}))\b", t))
    has_r = bool(re.search(r"\b(rat|rattus\s+norvegicus|rno[-_])\b", t))
    # More accurate check for gene prefix like hGAPDH / mGapdh
    if re.search(r"\bh[-_]?[A-Z0-9]{2,}\b", text) and not has_m:
        has_h = True
    if re.search(r"\bm[-_]?[A-Z][a-z0-9]{2,}\b", text) and not has_h:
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
        # Distinguish specific non-qPCR types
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
    """
    Given rows = list[list[str]], extract structured oligo records.
    """
    if not rows or len(rows) < 2:
        return []
    table_text = (caption + " " + " ".join(" ".join(r[:4]) for r in rows[:3])).strip()
    table_species = detect_species(caption, paper_species)
    table_assay_ctx = caption

    # Find header row within first 4 rows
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
    # Track last non-empty gene label for multi-row F/R tables
    last_gene = ""
    current_species = table_species
    current_section = table_assay_ctx

    pending_f = None  # (gene, seq, sp, assay, raw_row)

    for ri in range(start, len(rows)):
        row = [c.strip() for c in rows[ri]]
        if not any(row):
            continue
        non_empty = [c for c in row if c]
        # Detect sub-header banner rows (e.g. "Mouse primers", "shRNA sequences", "ChIP primers")
        if len(non_empty) == 1 or (len(non_empty) == 2 and not any(is_likely_oligo_cell(c) for c in row)):
            banner = " ".join(non_empty)
            if not any(is_likely_oligo_cell(c) for c in row):
                sp_b = detect_species(banner, "")
                if sp_b in ("human", "mouse", "rat"):
                    current_species = sp_b
                if any(k in banner.lower() for k in ("primer", "shrna", "sirna", "sgrna", "chip", "bisulfite", "circ", "clon", "mutagen", "qpcr", "human", "mouse")):
                    current_section = f"{caption} | {banner}"
                continue

        # Case A: Explicit Forward & Reverse columns
        if col_fwd is not None and col_rev is not None:
            g = row[col_gene] if col_gene < len(row) else ""
            if g:
                last_gene = g
            else:
                g = last_gene
            f_raw = row[col_fwd] if col_fwd < len(row) else ""
            r_raw = row[col_rev] if col_rev < len(row) else ""
            f_seq = clean_seq(f_raw)
            r_seq = clean_seq(r_raw)
            if f_seq or r_seq:
                sp = detect_species(row[col_sp] if (col_sp is not None and col_sp < len(row)) else "", "")
                if not sp or sp == "unknown":
                    sp = detect_species(g, current_species)
                t_val = row[col_type] if (col_type is not None and col_type < len(row)) else ""
                assay = detect_assay(f"{current_section} {t_val}", g)
                records.append({
                    "pmcid": pmcid,
                    "gene_raw": g[:80],
                    "species": sp,
                    "assay_type": assay,
                    "fwd_seq": f_seq,
                    "rev_seq": r_seq,
                    "target_seq": "",
                    "source_channel": source_channel,
                    "caption": current_section[:180],
                })
                continue

        # Case B: Single Sequence column (could be shRNA/siRNA/sgRNA OR stacked F/R rows)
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
                        "pmcid": pmcid,
                        "gene_raw": (pg or g)[:80],
                        "species": psp or sp,
                        "assay_type": passay,
                        "fwd_seq": pf_seq,
                        "rev_seq": s_seq,
                        "target_seq": "",
                        "source_channel": source_channel,
                        "caption": current_section[:180],
                    })
                    pending_f = None
                    continue
                else:
                    records.append({
                        "pmcid": pmcid,
                        "gene_raw": g[:80],
                        "species": sp,
                        "assay_type": assay,
                        "fwd_seq": "",
                        "rev_seq": "",
                        "target_seq": s_seq,
                        "source_channel": source_channel,
                        "caption": current_section[:180],
                    })
                    continue

        # Case C: Fallback heuristic — find oligo cells directly in row
        oligos = [(ci, clean_seq(c)) for ci, c in enumerate(row) if clean_seq(c)]
        if oligos:
            g = row[0] if not clean_seq(row[0]) else last_gene
            if g and not clean_seq(g):
                last_gene = g
            sp = detect_species(g, current_species)
            assay = detect_assay(current_section, g)
            if len(oligos) >= 2 and oligos[0][0] != oligos[1][0]:
                records.append({
                    "pmcid": pmcid,
                    "gene_raw": g[:80],
                    "species": sp,
                    "assay_type": assay,
                    "fwd_seq": oligos[0][1],
                    "rev_seq": oligos[1][1],
                    "target_seq": "",
                    "source_channel": source_channel,
                    "caption": current_section[:180],
                })
            elif len(oligos) == 1:
                records.append({
                    "pmcid": pmcid,
                    "gene_raw": g[:80],
                    "species": sp,
                    "assay_type": assay,
                    "fwd_seq": "",
                    "rev_seq": "",
                    "target_seq": oligos[0][1],
                    "source_channel": source_channel,
                    "caption": current_section[:180],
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
            # Handle simple rowspan carry-over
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
            if rows:
                # Quick prefilter: only parse tables containing at least one 18-30nt DNA/RNA-like string
                flat = " ".join(" ".join(r) for r in rows)
                if re.search(r"[ACGTUacgtu]{18,}", flat):
                    recs.extend(parse_table_rows(rows, caption=caption, source_channel="PMC_XML", paper_species=paper_species, pmcid=pmcid))
    return recs


def extract_methods_inline(root, pmcid, paper_species):
    recs = []
    # Scan Methods paragraphs for explicit paired forward/reverse or siRNA/shRNA inline declarations
    for p in root.findall(".//sec//p"):
        txt = " ".join("".join(p.itertext()).split())
        if len(txt) < 30 or not re.search(r"[ACGTUacgtu]{18,}", txt):
            continue
        # Pattern: GENE: forward 5'-SEQ-3', reverse 5'-SEQ-3'
        for m in re.finditer(
            r"([A-Za-z][A-Za-z0-9\-_]{1,18})\s*[:\(,;\s]{1,6}(?:forward|fwd|F)\s*[:=\s\-]{0,5}5['’′]?\s*[-–]?\s*([ACGTUacgtu]{18,28})\s*[-–]?\s*3['’′]?\s*[,;\s]{1,8}(?:and\s+)?(?:reverse|rev|R)\s*[:=\s\-]{0,5}5['’′]?\s*[-–]?\s*([ACGTUacgtu]{18,28})",
            txt,
            re.I,
        ):
            g, f_raw, r_raw = m.group(1), m.group(2), m.group(3)
            if g.lower() in ("primer", "primers", "sequence", "the", "were", "was", "are", "used", "using", "human", "mouse"):
                continue
            fs, rs = clean_seq(f_raw), clean_seq(r_raw)
            if fs and rs:
                sp = detect_species(txt[:200], paper_species)
                assay = detect_assay(txt[:200], g)
                recs.append({
                    "pmcid": pmcid,
                    "gene_raw": g[:80],
                    "species": sp,
                    "assay_type": assay,
                    "fwd_seq": fs,
                    "rev_seq": rs,
                    "target_seq": "",
                    "source_channel": "PMC_XML_TEXT",
                    "caption": "Methods inline",
                })
        # Pattern: si-GENE / sh-GENE: 5'-SEQ-3'
        for m in re.finditer(
            r"\b((?:si|sh)[-_]?[A-Za-z][A-Za-z0-9\-_]{1,16})\s*[:=\(]{1,4}\s*(?:sense\s*[:=]?\s*)?5['’′]?\s*[-–]?\s*([ACGTUacgtu]{18,25})",
            txt,
            re.I,
        ):
            g, t_raw = m.group(1), m.group(2)
            ts = clean_seq(t_raw)
            if ts:
                assay = "shRNA" if g.lower().startswith("sh") else "siRNA"
                recs.append({
                    "pmcid": pmcid,
                    "gene_raw": g[:80],
                    "species": paper_species,
                    "assay_type": assay,
                    "fwd_seq": "",
                    "rev_seq": "",
                    "target_seq": ts,
                    "source_channel": "PMC_XML_TEXT",
                    "caption": "Methods inline",
                })
    return recs


def parse_docx_tables(path, pmcid, paper_species):
    recs = []
    try:
        with zipfile.ZipFile(path, "r") as z:
            if "word/document.xml" not in z.namelist():
                return []
            xml_bytes = z.read("word/document.xml")
    except Exception:
        return []
    try:
        root = ET.fromstring(xml_bytes)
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
                row = []
                for tc in tr.findall("w:tc", ns):
                    txt = " ".join("".join(t.text or "" for t in tc.findall(".//w:t", ns)).split())
                    row.append(txt)
                if any(row):
                    rows.append(row)
            if rows:
                flat = " ".join(" ".join(r) for r in rows)
                if re.search(r"[ACGTUacgtu]{18,}", flat):
                    recs.extend(parse_table_rows(rows, caption=last_para, source_channel="ESM_docx", paper_species=paper_species, pmcid=pmcid))
    return recs


def parse_xlsx_tables(path, pmcid, paper_species):
    recs = []
    # Try openpyxl first; fallback to raw zipfile XML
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
            if rows:
                flat = " ".join(" ".join(r) for r in rows[:200])
                if re.search(r"[ACGTUacgtu]{18,}", flat):
                    recs.extend(parse_table_rows(rows, caption=sname, source_channel="ESM_xlsx", paper_species=paper_species, pmcid=pmcid))
        wb.close()
        return recs
    except Exception:
        pass
    # Stdlib fallback for .xlsx
    try:
        with zipfile.ZipFile(path, "r") as z:
            sst = []
            if "xl/sharedStrings.xml" in z.namelist():
                sr = ET.fromstring(z.read("xl/sharedStrings.xml"))
                for si in sr.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si"):
                    sst.append("".join(t.text or "" for t in si.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t")))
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
                            if t == "s":
                                idx = int(v_el.text)
                                val = sst[idx] if idx < len(sst) else ""
                            else:
                                val = v_el.text
                        elif t == "inlineStr":
                            is_el = c_el.find(f"{ns_s}is")
                            if is_el is not None:
                                val = "".join(tt.text or "" for tt in is_el.iter(f"{ns_s}t"))
                        row.append(val.strip())
                    if any(row):
                        rows.append(row)
                if rows:
                    flat = " ".join(" ".join(r) for r in rows[:200])
                    if re.search(r"[ACGTUacgtu]{18,}", flat):
                        recs.extend(parse_table_rows(rows, caption=os.path.basename(name), source_channel="ESM_xlsx", paper_species=paper_species, pmcid=pmcid))
    except Exception:
        pass
    return recs


def download_supp_file(paper, href):
    pmcid = paper["pmcid"]
    doi = paper.get("doi", "")
    fn = os.path.basename(urllib.parse.urlparse(href).path)
    if not fn or not any(fn.lower().endswith(ext) for ext in (".docx", ".xlsx")):
        return None
    out_path = ESM_DIR / f"{pmcid}__{fn}"
    if out_path.exists() and out_path.stat().st_size > 200:
        with open(out_path, "rb") as f:
            if f.read(2) == b"PK":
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
                data = resp.read(25 * 1024 * 1024)
                if len(data) > 200 and data[:4] == b"PK\x03\x04":
                    with open(out_path, "wb") as f:
                        f.write(data)
                    return out_path
        except Exception:
            continue
    return None


def infer_paper_species(root):
    # Count mentions of human/Homo sapiens vs mouse/mice/Mus musculus in abstract + methods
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


def process_paper(paper):
    pmcid = paper["pmcid"]
    xml_path = paper.get("xml_path", "")
    if not xml_path or not os.path.exists(xml_path):
        return pmcid, [], {"esm_dl": 0, "esm_ok": 0}
    try:
        root = ET.parse(xml_path).getroot()
    except Exception:
        return pmcid, [], {"esm_dl": 0, "esm_ok": 0}
    paper_species = infer_paper_species(root)
    recs = []
    recs.extend(extract_jats_tables(root, pmcid, paper_species))
    recs.extend(extract_methods_inline(root, pmcid, paper_species))

    # Download & parse ESM .docx / .xlsx (limit 6 files per paper to stay fast)
    supp = [h for h in paper.get("supp_files", []) if any(h.lower().endswith(ext) for ext in (".docx", ".xlsx"))][:6]
    esm_dl = 0
    esm_ok = 0
    for h in supp:
        esm_dl += 1
        p = download_supp_file(paper, h)
        if p is not None:
            esm_ok += 1
            if str(p).lower().endswith(".docx"):
                recs.extend(parse_docx_tables(p, pmcid, paper_species))
            elif str(p).lower().endswith(".xlsx"):
                recs.extend(parse_xlsx_tables(p, pmcid, paper_species))

    # Deduplicate exact (gene_raw, fwd_seq, rev_seq, target_seq) within paper
    seen = set()
    dedup = []
    for r in recs:
        k = (r["gene_raw"].strip().upper(), r["fwd_seq"], r["rev_seq"], r["target_seq"])
        if k in seen:
            continue
        seen.add(k)
        r["journal_key"] = paper.get("journal_key", "")
        r["journal"] = paper.get("journal", "")
        r["doi"] = paper.get("doi", "")
        r["pmid"] = paper.get("pmid", "")
        r["year"] = paper.get("year", "")
        r["institution"] = paper.get("institution", "")
        r["corresponding_author"] = paper.get("corresponding_author", "")
        r["paper_species"] = paper_species
        dedup.append(r)
    return pmcid, dedup, {"esm_dl": esm_dl, "esm_ok": esm_ok, "paper_species": paper_species}


def main():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    print(f"Processing {len(manifest)} papers for oligo extraction (XML + ESM .docx/.xlsx)...", flush=True)

    all_recs = []
    papers_with_oligos = 0
    esm_attempts = 0
    esm_success = 0
    by_channel = {}
    by_assay = {}
    per_paper_stats = {}

    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(process_paper, p) for p in manifest]
        for idx, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            pmcid, recs, st = fut.result()
            esm_attempts += st["esm_dl"]
            esm_success += st["esm_ok"]
            per_paper_stats[pmcid] = {
                "n_units": len(recs),
                "esm_dl": st["esm_dl"],
                "esm_ok": st["esm_ok"],
                "paper_species": st.get("paper_species", "unknown"),
            }
            if recs:
                papers_with_oligos += 1
                all_recs.extend(recs)
                for r in recs:
                    ch = r["source_channel"]
                    by_channel[ch] = by_channel.get(ch, 0) + 1
                    ay = r["assay_type"]
                    by_assay[ay] = by_assay.get(ay, 0) + 1
            if idx % 50 == 0 or idx == len(manifest):
                print(f"  [{idx}/{len(manifest)}] papers_with_oligos={papers_with_oligos} units={len(all_recs)} esm={esm_success}/{esm_attempts} ({time.time()-t0:.1f}s)", flush=True)

    with open(OUT_RECORDS, "w", encoding="utf-8") as f:
        for r in all_recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    total_oligos = sum((1 if r["fwd_seq"] else 0) + (1 if r["rev_seq"] else 0) + (1 if r["target_seq"] else 0) for r in all_recs)
    stats = {
        "papers_scanned": len(manifest),
        "papers_with_extractable_oligos": papers_with_oligos,
        "coverage_pct": round(100.0 * papers_with_oligos / max(len(manifest), 1), 2),
        "total_units": len(all_recs),
        "total_oligos": total_oligos,
        "esm_files_attempted": esm_attempts,
        "esm_files_downloaded": esm_success,
        "units_by_channel": by_channel,
        "units_by_assay": by_assay,
        "per_paper": per_paper_stats,
    }
    with open(OUT_STATS, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=1)
    print("\nEXTRACTION DONE:", json.dumps({k: v for k, v in stats.items() if k != "per_paper"}, indent=2), flush=True)


if __name__ == "__main__":
    main()
