#!/usr/bin/env python3
"""
Step 5d: Deep cell-by-cell, formula, raw OOXML <f>/<v>, metadata, RW, and PMC XML caption
verification for ALL shortlisted finalists across Arm 2, Arm 1B, Arm 1A, and Arm 1C (US/EU Control).
"""
import os, sys, json, re, glob, time, zipfile, sqlite3, urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
import openpyxl
from openpyxl.utils import get_column_letter
import scipy.stats as stats

BASE = "/home/auditor/10T3/paper_audit/cluster_C110_elife_embo_w4_ge_yang"
RW_DB = "/home/auditor/10T3/paper_audit/retraction_watch.sqlite"
OUT_TXT = os.path.join(BASE, "results", "step5d_deep_finalists.txt")
META_OUT = os.path.join(BASE, "results", "step5d_paper_meta.json")

# Load manifests for exact metadata
meta_map = {}
for mpath in [
    os.path.join(BASE, "metadata", "arm1_harvest_manifest.json"),
    os.path.join(BASE, "metadata", "arm2_harvest_manifest.json"),
    os.path.join(BASE, "metadata", "arm1_candidates.json"),
    os.path.join(BASE, "metadata", "arm2_candidates.json"),
]:
    if not os.path.exists(mpath):
        continue
    try:
        data = json.load(open(mpath))
        items = []
        if isinstance(data, list):
            items = data
        elif isinstance(data, dict):
            for k, v in data.items():
                if isinstance(v, list):
                    for it in v:
                        if isinstance(it, dict):
                            it.setdefault("_bucket", k)
                            items.append(it)
                elif isinstance(v, dict):
                    v.setdefault("_bucket", k)
                    items.append(v)
        for it in items:
            if not isinstance(it, dict):
                continue
            pids = [it.get("paper_id"), it.get("pmcid"), f"PMID_{it.get('pmid')}" if it.get("pmid") else None]
            for pid in pids:
                if pid:
                    cur = meta_map.setdefault(pid, {})
                    for kk, vv in it.items():
                        if vv and (kk not in cur or not cur[kk]):
                            cur[kk] = vv
    except Exception as e:
        print(f"Manifest read warn {mpath}: {e}", file=sys.stderr)

# Load RW lookup (auto-discover table & column names)
rw_conn = sqlite3.connect(RW_DB) if os.path.exists(RW_DB) else None
rw_tbl = None
rw_cols = set()
if rw_conn:
    tbls = [r[0] for r in rw_conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    if tbls:
        rw_tbl = tbls[0]
        rw_cols = {r[1] for r in rw_conn.execute(f"PRAGMA table_info({rw_tbl})").fetchall()}

def check_rw(doi, pmid):
    if not rw_conn or not rw_tbl:
        return "NO_DB"
    cur = rw_conn.cursor()
    doi_col = next((c for c in ["OriginalPaperDOI", "original_paper_doi", "doi", "DOI"] if c in rw_cols), None)
    pmid_col = next((c for c in ["OriginalPaperPubMedID", "original_paper_pubmed_id", "pmid", "PMID"] if c in rw_cols), None)
    id_col = next((c for c in ["RecordID", "record_id", "id"] if c in rw_cols), "rowid")
    nat_col = next((c for c in ["RetractionNature", "retraction_nature", "nature"] if c in rw_cols), "''")
    rsn_col = next((c for c in ["Reason", "reason"] if c in rw_cols), "''")
    dt_col = next((c for c in ["RetractionDate", "retraction_date", "date"] if c in rw_cols), "''")
    hits = []
    if doi and doi_col:
        d = doi.lower().strip()
        for r in cur.execute(f"SELECT {id_col}, {nat_col}, {rsn_col}, {dt_col} FROM {rw_tbl} WHERE lower({doi_col})=?", (d,)):
            hits.append(dict(zip(["id","nature","reason","date"], r)))
    if pmid and str(pmid).isdigit() and pmid_col:
        for r in cur.execute(f"SELECT {id_col}, {nat_col}, {rsn_col}, {dt_col} FROM {rw_tbl} WHERE {pmid_col}=?", (str(pmid),)):
            if not any(h["id"] == r[0] for h in hits):
                hits.append(dict(zip(["id","nature","reason","date"], r)))
    return hits

def find_paper_dir(pid):
    for root in ["xlsx_arm2_hubs", "xlsx_arm1_embo", "xlsx_arm1_elife", "xlsx_arm1_intl_ctrl"]:
        p = os.path.join(BASE, root)
        if not os.path.isdir(p):
            continue
        for sub in os.listdir(p):
            cand = os.path.join(p, sub, pid)
            if os.path.isdir(cand):
                return cand
        cand2 = os.path.join(p, pid)
        if os.path.isdir(cand2):
            return cand2
    return None

def find_xlsx(pid, substr):
    pdir = find_paper_dir(pid)
    if not pdir:
        return None
    matches = []
    for r, ds, fs in os.walk(pdir):
        for f in sorted(fs):
            if f.lower().endswith(".xlsx") and substr.lower() in f.lower():
                matches.append(os.path.join(r, f))
    if not matches:
        return None
    # prefer shortest basename / non-duplicate
    matches.sort(key=lambda x: (len(os.path.basename(x)), x))
    return matches[0]

def list_xlsx(pid):
    pdir = find_paper_dir(pid)
    if not pdir:
        return []
    out = []
    for r, ds, fs in os.walk(pdir):
        for f in sorted(fs):
            if f.lower().endswith(".xlsx"):
                out.append(os.path.join(r, f))
    return out

def fmt_cell(v, f):
    if v is None and f is None:
        return ""
    if isinstance(v, float):
        sv = f"{v:.10g}"
    else:
        sv = str(v) if v is not None else "None"
    if isinstance(f, str) and f.startswith("="):
        return f"{sv}[F:{f}]"
    return sv

def dump_region(wb_val, wb_f, sheet_name, r1, r2, c1, c2, out, max_cell_len=65):
    if sheet_name not in wb_val.sheetnames:
        out.append(f"  !! Sheet '{sheet_name}' NOT FOUND. Available: {wb_val.sheetnames}")
        return
    ws_v = wb_val[sheet_name]
    ws_f = wb_f[sheet_name]
    r2 = min(r2, ws_v.max_row)
    c2 = min(c2, ws_v.max_column)
    out.append(f"  -- Sheet '{sheet_name}' (shape {ws_v.max_row}x{ws_v.max_column}) rows {r1}..{r2}, cols {get_column_letter(c1)}..{get_column_letter(c2)} --")
    hdr = "Row | " + " | ".join(get_column_letter(c) for c in range(c1, c2+1))
    out.append("  " + hdr)
    for r in range(r1, r2+1):
        vals = []
        any_nonempty = False
        for c in range(c1, c2+1):
            v = ws_v.cell(r, c).value
            f = ws_f.cell(r, c).value
            s = fmt_cell(v, f)
            if s != "":
                any_nonempty = True
            if len(s) > max_cell_len:
                s = s[:max_cell_len-3] + "..."
            vals.append(s)
        if any_nonempty:
            out.append(f"  R{r:<4d}| " + " | ".join(vals))

def dump_raw_ooxml_cells(xlsx_path, sheet_name, cell_refs, out):
    """Extract raw <f> and <v> from worksheet XML for exact cell references."""
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {}
        for rel in rels_xml:
            rid_to_target[rel.attrib.get("Id")] = rel.attrib.get("Target")
        target = None
        for sh in wb_xml.iter():
            if sh.tag.endswith("}sheet") and sh.attrib.get("name") == sheet_name:
                for k, v in sh.attrib.items():
                    if k.endswith("}id") or k == "r:id":
                        target = rid_to_target.get(v)
        if not target:
            out.append(f"  !! Raw OOXML sheet '{sheet_name}' not resolved")
            return
        if not target.startswith("xl/"):
            target = "xl/" + target.lstrip("/")
        ws_xml = ET.fromstring(zf.read(target))
        wanted = set(cell_refs)
        out.append(f"  -- Raw OOXML <c> for {sheet_name} ({target}): --")
        for c_el in ws_xml.iter():
            if c_el.tag.endswith("}c") and c_el.attrib.get("r") in wanted:
                ref = c_el.attrib.get("r")
                f_el = None
                v_el = None
                for ch in c_el:
                    if ch.tag.endswith("}f"):
                        f_el = ch
                    elif ch.tag.endswith("}v"):
                        v_el = ch
                f_txt = f_el.text if f_el is not None else None
                f_attr = f_el.attrib if f_el is not None else {}
                v_txt = v_el.text if v_el is not None else None
                out.append(f"    {ref}: type={c_el.attrib.get('t')} <f {f_attr}>={f_txt} | <v>={v_txt}")

def fetch_pmc_xml(pmcid):
    # Check local arm2 cache first
    for hit in glob.glob(os.path.join(BASE, "pmc_xml_arm2", "*", f"{pmcid}.xml")):
        return open(hit, encoding="utf-8", errors="replace").read()
    cache_dir = os.path.join(BASE, "results", "pmc_xml_finalists")
    os.makedirs(cache_dir, exist_ok=True)
    cpath = os.path.join(cache_dir, f"{pmcid}.xml")
    if os.path.exists(cpath) and os.path.getsize(cpath) > 500:
        return open(cpath, encoding="utf-8", errors="replace").read()
    num = pmcid.replace("PMC", "")
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "C110PaperAudit/1.0"})
        with urllib.request.urlopen(req, timeout=25) as resp:
            txt = resp.read().decode("utf-8", errors="replace")
        if len(txt) > 500:
            open(cpath, "w", encoding="utf-8").write(txt)
        time.sleep(0.42)
        return txt
    except Exception as e:
        return f"FETCH_ERR: {e}"

def parse_pmc_meta_and_captions(xml_txt, fig_keywords=None):
    res = {"title": "", "journal": "", "year": "", "doi": "", "pmid": "", "authors": [], "captions": []}
    if not xml_txt or xml_txt.startswith("FETCH_ERR"):
        res["err"] = xml_txt
        return res
    try:
        root = ET.fromstring(xml_txt)
    except Exception as e:
        res["err"] = f"XML_PARSE_ERR: {e}"
        return res
    t_el = root.find(".//article-meta/title-group/article-title")
    if t_el is not None:
        res["title"] = " ".join("".join(t_el.itertext()).split())
    j_el = root.find(".//journal-meta/journal-title-group/journal-title")
    if j_el is not None:
        res["journal"] = " ".join("".join(j_el.itertext()).split())
    for aid in root.findall(".//article-meta/article-id"):
        if aid.attrib.get("pub-id-type") == "doi":
            res["doi"] = (aid.text or "").strip()
        elif aid.attrib.get("pub-id-type") == "pmid":
            res["pmid"] = (aid.text or "").strip()
    for pd in root.findall(".//article-meta/pub-date"):
        y = pd.find("year")
        if y is not None and y.text:
            res["year"] = y.text.strip()
            break
    for contrib in root.findall(".//article-meta/contrib-group/contrib[@contrib-type='author']"):
        sn = contrib.findtext("name/surname") or ""
        gn = contrib.findtext("name/given-names") or ""
        if sn or gn:
            res["authors"].append(f"{gn} {sn}".strip())
    # Captions for figs / supplementary-material
    for tag in ["fig", "supplementary-material", "table-wrap"]:
        for el in root.findall(f".//{tag}"):
            lbl = " ".join("".join(el.find("label").itertext()).split()) if el.find("label") is not None else ""
            cap_el = el.find("caption")
            cap = " ".join("".join(cap_el.itertext()).split()) if cap_el is not None else ""
            if not lbl and not cap:
                continue
            full = f"[{tag}] {lbl}: {cap}"
            if fig_keywords:
                low = full.lower()
                if any(kw.lower() in low for kw in fig_keywords):
                    res["captions"].append(full[:900])
    return res

class _Cell:
    __slots__ = ("value",)
    def __init__(self, v): self.value = v

class _MemSheet:
    def __init__(self, rows):
        self._rows = rows
        self.max_row = len(rows)
        self.max_column = max((len(r) for r in rows), default=0)
    def cell(self, r, c):
        if 1 <= r <= len(self._rows) and 1 <= c <= len(self._rows[r-1]):
            return _Cell(self._rows[r-1][c-1])
        return _Cell(None)

class _MemWB:
    def __init__(self, path, data_only):
        wb = openpyxl.load_workbook(path, data_only=data_only, read_only=True)
        self.sheetnames = list(wb.sheetnames)
        self._sheets = {}
        for sn in self.sheetnames:
            rows = []
            for row in wb[sn].iter_rows(values_only=True):
                rows.append(list(row))
            self._sheets[sn] = _MemSheet(rows)
        wb.close()
    def __getitem__(self, sn):
        return self._sheets[sn]

def open_pair(path):
    try:
        wb_v = openpyxl.load_workbook(path, data_only=True, read_only=False)
        wb_f = openpyxl.load_workbook(path, data_only=False, read_only=False)
        return wb_v, wb_f
    except Exception:
        return _MemWB(path, True), _MemWB(path, False)

out = []
meta_out = {}

def hdr_paper(sec, pid, fetch_xml=False, fig_kws=None):
    out.append("=" * 100)
    m = meta_map.get(pid, {})
    doi = m.get("doi", "")
    pmid = m.get("pmid", "")
    title = m.get("title", "")
    journal = m.get("journal", "")
    year = m.get("year", "")
    authors = m.get("authors", "")
    if fetch_xml and pid.startswith("PMC"):
        xml_txt = fetch_pmc_xml(pid)
        pm = parse_pmc_meta_and_captions(xml_txt, fig_kws)
        if pm.get("title"): title = pm["title"]
        if pm.get("doi"): doi = pm["doi"]
        if pm.get("pmid"): pmid = pm["pmid"]
        if pm.get("journal"): journal = pm["journal"]
        if pm.get("year"): year = pm["year"]
        if pm.get("authors"): authors = pm["authors"]
    else:
        pm = None
    rw = check_rw(doi, pmid)
    auth_str = ", ".join(authors) if isinstance(authors, list) else str(authors)
    if len(auth_str) > 220:
        if isinstance(authors, list) and len(authors) > 6:
            auth_str = ", ".join(authors[:3]) + f" ... ({len(authors)} total) ... " + ", ".join(authors[-3:])
        else:
            auth_str = auth_str[:220] + "..."
    out.append(f"[{sec}] {pid} | {journal} ({year}) | DOI={doi} | PMID={pmid} | RW={rw}")
    out.append(f"  Title: {title}")
    out.append(f"  Authors: {auth_str}")
    if pm and pm.get("captions"):
        for c in pm["captions"][:6]:
            out.append(f"  CAPTION: {c}")
    meta_out[pid] = {
        "sec": sec, "doi": doi, "pmid": pmid, "title": title,
        "journal": journal, "year": year, "authors": authors, "rw": rw,
        "captions": pm.get("captions", []) if pm else []
    }
    return pm

# ==============================================================================
# PART 1: ARM 2 FOUR HUBS
# ==============================================================================
out.append("\n" + "#" * 100 + "\nPART 1: ARM 2 FOUR HUBS\n" + "#" * 100)

# 1.1 Baoxue Ge: PMC12623739 (THERMONUCLEAR L1)
hdr_paper("Arm2_H1_BaoxueGe", "PMC12623739", fetch_xml=True, fig_kws=["supplementary data 1", "supplementary data 2", "supplementary data 3", "proteom", "riok2", "mass spec", "moesm"])
p = find_xlsx("PMC12623739", "MOESM3")
if p:
    wb_v, wb_f = open_pair(p)
    ws = wb_v["Proteins"]
    ws_f = wb_f["Proteins"]
    out.append(f"  All workbooks in PMC12623739: {[os.path.basename(x) for x in list_xlsx('PMC12623739')]}")
    out.append(f"  MOESM3 sheets: {wb_v.sheetnames}, Proteins shape: {ws.max_row}x{ws.max_column}")
    dump_region(wb_v, wb_f, "Proteins", 1, 15, 1, min(20, ws.max_column), out, max_cell_len=45)
    # Full quantitative audit of Proteins sheet
    headers = [ws.cell(1, c).value for c in range(1, ws.max_column+1)]
    out.append(f"  Headers: {[(get_column_letter(c+1), h) for c, h in enumerate(headers)]}")
    # Check formulas anywhere in sheet
    n_form = 0
    for r in range(1, ws.max_row+1):
        for c in range(1, ws.max_column+1):
            fv = ws_f.cell(r, c).value
            if isinstance(fv, str) and fv.startswith("="):
                n_form += 1
    out.append(f"  Total formulas in Proteins sheet: {n_form}")
    # Identify abundance columns & # Peptides & calc. pI
    ab_cols = [c+1 for c, h in enumerate(headers) if h and "Abundance" in str(h)]
    out.append(f"  Abundance cols: {[(get_column_letter(c), headers[c-1]) for c in ab_cols]}")
    for i in range(len(ab_cols)):
        for j in range(i+1, len(ab_cols)):
            ca, cb = ab_cols[i], ab_cols[j]
            ratios = []
            outliers = []
            for r in range(2, ws.max_row+1):
                va, vb = ws.cell(r, ca).value, ws.cell(r, cb).value
                if isinstance(va, (int, float)) and isinstance(vb, (int, float)) and va != 0:
                    rt = vb / va
                    ratios.append((r, rt, va, vb, ws.cell(r, 3).value))
            if not ratios:
                continue
            rounded = Counter(round(x[1], 8) for x in ratios)
            top_r, top_cnt = rounded.most_common(1)[0]
            if top_cnt >= 50:
                exact_12 = Counter(round(x[1], 12) for x in ratios if round(x[1], 8) == top_r).most_common(3)
                outs = [(x[0], x[4], x[2], x[3], round(x[1], 8)) for x in ratios if round(x[1], 8) != top_r]
                out.append(f"  RATIO {headers[cb-1]} / {headers[ca-1]}: mode={top_r} ({top_cnt}/{len(ratios)} = {top_cnt/len(ratios)*100:.2f}%), 12-dig={exact_12}, outliers({len(outs)})={outs[:8]}")
    # Check # Peptides and calc. pI
    for col_kw in ["Peptides", "pI", "PSMs", "Unique"]:
        for c, h in enumerate(headers, 1):
            if h and col_kw.lower() in str(h).lower():
                vals = [(r, ws.cell(r, 3).value, ws.cell(r, c).value) for r in range(2, ws.max_row+1) if isinstance(ws.cell(r, c).value, (int, float))]
                non_int = [x for x in vals if abs(x[2] - round(x[2])) > 1e-6]
                if "pI" in col_kw:
                    hi = [x for x in vals if x[2] > 14.0]
                    out.append(f"  COL {get_column_letter(c)} ({h}): n={len(vals)}, min={min(x[2] for x in vals):.3f}, max={max(x[2] for x in vals):.3f}, >14 count={len(hi)}, examples={hi[:10]}")
                else:
                    # check mod 0.83125
                    mod_83125 = sum(1 for x in vals if abs(x[2]/0.83125 - round(x[2]/0.83125)) < 1e-5)
                    out.append(f"  COL {get_column_letter(c)} ({h}): n={len(vals)}, non-integer={len(non_int)}, exact_multiples_of_0.83125={mod_83125}/{len(vals)}, sample_nonint={[(x[0],x[1],x[2]) for x in non_int[:10]]}")

# 1.2 Baoxue Ge: PMC11222154
hdr_paper("Arm2_H1_BaoxueGe", "PMC11222154", fetch_xml=True, fig_kws=["extended data fig. 1", "ed_fig.1", "anhydroglucose", "aconitic", "supplementary table"])
p10 = find_xlsx("PMC11222154", "MOESM10")
if p10:
    wb_v, wb_f = open_pair(p10)
    for sn in wb_v.sheetnames:
        if "1o" in sn.lower():
            dump_region(wb_v, wb_f, sn, 1, 30, 1, 20, out)
p3 = find_xlsx("PMC11222154", "MOESM3")
if p3:
    wb_v, wb_f = open_pair(p3)
    out.append(f"  MOESM3 sheets: {wb_v.sheetnames}")
    ws = wb_v[wb_v.sheetnames[0]]
    dump_region(wb_v, wb_f, wb_v.sheetnames[0], 1, 5, 1, 16, out)
    for r in range(1, ws.max_row+1):
        v = str(ws.cell(r, 1).value or "") + " " + str(ws.cell(r, 2).value or "")
        if "anhydroglucose" in v.lower() or "aconitic" in v.lower():
            dump_region(wb_v, wb_f, wb_v.sheetnames[0], r, r, 1, min(20, ws.max_column), out)

# 1.3 Baoxue Ge: PMID_31942069 & PMC6347829
hdr_paper("Arm2_H1_BaoxueGe", "PMID_31942069")
p7 = find_xlsx("PMID_31942069", "MOESM7")
if p7:
    wb_v, wb_f = open_pair(p7)
    out.append(f"  MOESM7 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames[:3]:
        dump_region(wb_v, wb_f, sn, 1, 25, 1, 14, out)

hdr_paper("Arm2_H1_BaoxueGe", "PMC6347829")
p4 = find_xlsx("PMC6347829", "MOESM4")
if p4:
    wb_v, wb_f = open_pair(p4)
    out.append(f"  MOESM4 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        ws = wb_v[sn]
        for r in range(1, min(40, ws.max_row+1)):
            for c in range(1, min(20, ws.max_column+1)):
                if "pbs" in str(ws.cell(r, c).value or "").lower():
                    dump_region(wb_v, wb_f, sn, 1, min(25, ws.max_row), 1, min(15, ws.max_column), out)
                    break
            else:
                continue
            break

# 1.4 Qifeng Yang: PMID_35122005, PMC12957787, PMC11800637
hdr_paper("Arm2_H2_QifengYang", "PMID_35122005")
p13 = find_xlsx("PMID_35122005", "MOESM13")
if p13:
    wb_v, wb_f = open_pair(p13)
    out.append(f"  MOESM13 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        if "7" in sn:
            dump_region(wb_v, wb_f, sn, 1, 25, 45, 53, out)
p4q = find_xlsx("PMID_35122005", "MOESM4")
if p4q:
    wb_v, wb_f = open_pair(p4q)
    out.append(f"  MOESM4 sheets: {wb_v.sheetnames}")
    dump_region(wb_v, wb_f, wb_v.sheetnames[0], 1, 25, 25, 32, out)

hdr_paper("Arm2_H2_QifengYang", "PMC12957787")
for xp in list_xlsx("PMC12957787"):
    if "s10" in os.path.basename(xp).lower() or "10" in os.path.basename(xp).lower():
        wb_v, wb_f = open_pair(xp)
        out.append(f"  {os.path.basename(xp)} sheets: {wb_v.sheetnames}")
        sn = wb_v.sheetnames[0]
        dump_region(wb_v, wb_f, sn, 1, 12, 1, 10, out)
        dump_region(wb_v, wb_f, sn, 86, 98, 1, 10, out)

hdr_paper("Arm2_H2_QifengYang", "PMC11800637")
p3q = find_xlsx("PMC11800637", "MOESM3")
if p3q:
    wb_v, wb_f = open_pair(p3q)
    out.append(f"  MOESM3 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        ws = wb_v[sn]
        if ws.max_row >= 7 and ws.max_column >= 8:
            if [ws.cell(6, c).value for c in range(5, 9)] == [ws.cell(7, c).value for c in range(5, 9)]:
                dump_region(wb_v, wb_f, sn, 1, 15, 1, 12, out)

# 1.5 Daifeng Cheng / Yongyue Lu: PMC13116434, PMC5799270, PMC11849186, PMC6668852, PMC12631853
hdr_paper("Arm2_H3_ChengLu", "PMC13116434")
for xp in list_xlsx("PMC13116434"):
    wb_v, wb_f = open_pair(xp)
    out.append(f"  {os.path.basename(xp)} sheets: {wb_v.sheetnames}")
    dump_region(wb_v, wb_f, wb_v.sheetnames[0], 1, 15, 1, 14, out)

hdr_paper("Arm2_H3_ChengLu", "PMC5799270")
for xp in list_xlsx("PMC5799270"):
    if "2" in os.path.basename(xp):
        wb_v, wb_f = open_pair(xp)
        sn = wb_v.sheetnames[0]
        ws = wb_v[sn]
        dump_region(wb_v, wb_f, sn, 1, 3, 1, min(20, ws.max_column), out)
        for r in range(1, ws.max_row+1):
            v = str(ws.cell(r, 1).value or "")
            if v in ("K07566", "K01972"):
                dump_region(wb_v, wb_f, sn, r, r, 1, min(20, ws.max_column), out)

hdr_paper("Arm2_H3_ChengLu", "PMC11849186", fetch_xml=True)
p9 = find_xlsx("PMC11849186", "MOESM9")
p10c = find_xlsx("PMC11849186", "MOESM10")
if p9 and p10c:
    wb9, _ = open_pair(p9)
    wb10, _ = open_pair(p10c)
    out.append(f"  MOESM9 sheets={wb9.sheetnames} | MOESM10 sheets={wb10.sheetnames}")
    dump_region(wb9, wb9, wb9.sheetnames[0], 1, 8, 1, 10, out)
    dump_region(wb10, wb10, wb10.sheetnames[0], 1, 8, 1, 10, out)
xml_118 = fetch_pmc_xml("PMC11849186")
for m in re.finditer(r"5\.866|MOESM9|MOESM10|Supplementary\s+Data\s+[56789]", xml_118, re.I):
    s = max(0, m.start()-180); e = min(len(xml_118), m.end()+220)
    out.append("  XML_CTX: " + " ".join(re.sub(r"<[^>]+>", " ", xml_118[s:e]).split()))

hdr_paper("Arm2_H3_ChengLu", "PMC6668852", fetch_xml=True)
xml_666 = fetch_pmc_xml("PMC6668852")
for m in re.finditer(r"0\.044|0\.178", xml_666):
    s = max(0, m.start()-220); e = min(len(xml_666), m.end()+220)
    out.append("  XML_CTX: " + " ".join(re.sub(r"<[^>]+>", " ", xml_666[s:e]).split()))

hdr_paper("Arm2_H3_ChengLu", "PMC12631853", fetch_xml=True)
xml_1263 = fetch_pmc_xml("PMC12631853")
for m in re.finditer(r"11\.07", xml_1263):
    s = max(0, m.start()-220); e = min(len(xml_1263), m.end()+220)
    out.append("  XML_CTX: " + " ".join(re.sub(r"<[^>]+>", " ", xml_1263[s:e]).split()))
out.append(f"  scipy F.sf(11.07, 1.419, 2.838)={stats.f.sf(11.07, 1.419, 2.838):.6f} | F.sf(11.07, 1, 2)={stats.f.sf(11.07, 1, 2):.6f} | F.sf(11.07, 2, 3)={stats.f.sf(11.07, 2, 3):.6f}")

# 1.6 Bin Li: PMID_34429546, PMC11735098, PMC13778252, PMC10901893
hdr_paper("Arm2_H4_BinLi", "PMID_34429546")
p5b = find_xlsx("PMID_34429546", "MOESM5")
if p5b:
    wb_v, wb_f = open_pair(p5b)
    out.append(f"  MOESM5 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        if any(k in sn.lower() for k in ["2b", "2c", "2d", "2e"]):
            dump_region(wb_v, wb_f, sn, 1, 25, 1, 16, out)
p10b = find_xlsx("PMID_34429546", "MOESM10")
if p10b:
    wb_v, wb_f = open_pair(p10b)
    out.append(f"  MOESM10 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        if "5a" in sn.lower():
            dump_region(wb_v, wb_f, sn, 1, 25, 1, 16, out)

hdr_paper("Arm2_H4_BinLi", "PMC11735098")
for xp in list_xlsx("PMC11735098"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "4f" in sn.lower() or "5b" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)}")
            dump_region(wb_v, wb_f, sn, 1, 25, 1, 12, out)

hdr_paper("Arm2_H4_BinLi", "PMC13778252")
for xp in list_xlsx("PMC13778252"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if sn.lower().strip() in ("fig1", "fig 1", "supplementary fig4", "supplementary fig 4"):
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            if "1" in sn:
                dump_region(wb_v, wb_f, sn, 1, 20, 30, 52, out)
            else:
                dump_region(wb_v, wb_f, sn, 1, 25, 1, 16, out)

hdr_paper("Arm2_H4_BinLi", "PMC10901893")
for xp in list_xlsx("PMC10901893"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "6" in sn or "8" in sn:
            if "sup" in sn.lower():
                out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
                dump_region(wb_v, wb_f, sn, 1, 25, 1, 12, out)

# ==============================================================================
# PART 2: ARM 1B EMBO PRESS CHINA
# ==============================================================================
out.append("\n" + "#" * 100 + "\nPART 2: ARM 1B EMBO PRESS CHINA\n" + "#" * 100)

# 2.1 PMC13219678 (NUCLEAR L1 CANDIDATE)
hdr_paper("Arm1B_EMBO", "PMC13219678", fetch_xml=True, fig_kws=["proliferation", "figure 1", "figure 2", "figure 3", "figure 4", "figure 5", "ev"])
out.append(f"  All workbooks: {[os.path.basename(x) for x in list_xlsx('PMC13219678')]}")
p_prol = find_xlsx("PMC13219678", "cell_proliferation")
if p_prol:
    wb_v, wb_f = open_pair(p_prol)
    for sn in wb_v.sheetnames:
        dump_region(wb_v, wb_f, sn, 1, wb_v[sn].max_row, 1, wb_v[sn].max_column, out)

# 2.2 PMC13365543 (Tsinghua Xin Lin / Yang-Xin Fu)
hdr_paper("Arm1B_EMBO", "PMC13365543", fetch_xml=True, fig_kws=["tnf", "il2", "il-2", "p53", "cytokine"])
for kw in ["123.xlsx", "cytokines"]:
    px = find_xlsx("PMC13365543", kw)
    if px:
        wb_v, wb_f = open_pair(px)
        out.append(f"  File: {os.path.basename(px)} sheets={wb_v.sheetnames}")
        for sn in wb_v.sheetnames:
            dump_region(wb_v, wb_f, sn, 1, min(35, wb_v[sn].max_row), 1, min(20, wb_v[sn].max_column), out)

# 2.3 PMC13372822 (H Eric Xu)
hdr_paper("Arm1B_EMBO", "PMC13372822", fetch_xml=True, fig_kws=["figure 3", "fig. 3", "3h"])
for xp in list_xlsx("PMC13372822"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "3h" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 35, 21, 34, out)

# 2.4 PMC13694719 (Wei Ge)
hdr_paper("Arm1B_EMBO", "PMC13694719", fetch_xml=True, fig_kws=["qc", "rsd", "dataset", "metabol", "proteom"])
px = find_xlsx("PMC13694719", "MOESM6")
if px:
    wb_v, wb_f = open_pair(px)
    ws = wb_v["all"]
    dump_region(wb_v, wb_f, "all", 1, 15, 24, min(35, ws.max_column), out)
    # Check how many rows QC-3 == QC.RSD
    hdrs = [ws.cell(1, c).value for c in range(1, ws.max_column+1)]
    c_qc3 = next((i+1 for i, h in enumerate(hdrs) if str(h) == "QC-3"), None)
    c_rsd = next((i+1 for i, h in enumerate(hdrs) if str(h) == "QC.RSD"), None)
    if c_qc3 and c_rsd:
        same = sum(1 for r in range(2, ws.max_row+1) if ws.cell(r, c_qc3).value == ws.cell(r, c_rsd).value)
        out.append(f"  QC-3 (col {get_column_letter(c_qc3)}) == QC.RSD (col {get_column_letter(c_rsd)}): {same}/{ws.max_row-1} rows!")

# 2.5 PMC13631325
hdr_paper("Arm1B_EMBO", "PMC13631325")
px = find_xlsx("PMC13631325", "MOESM5")
if px:
    wb_v, wb_f = open_pair(px)
    out.append(f"  MOESM5 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        if "ko" in sn.lower():
            dump_region(wb_v, wb_f, sn, 1, 25, 1, 14, out)

# 2.6 PMC13788203
hdr_paper("Arm1B_EMBO", "PMC13788203")
px = find_xlsx("PMC13788203", "VO2_VCO2")
if px:
    wb_v, wb_f = open_pair(px)
    if "dbdb" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "dbdb", 1, 12, 1, 28, out)

# 2.7 PMC13845044
hdr_paper("Arm1B_EMBO", "PMC13845044", fetch_xml=True, fig_kws=["igg", "iga", "lung", "asc"])
px = find_xlsx("PMC13845044", "MOESM1")
if px:
    wb_v, wb_f = open_pair(px)
    dump_region(wb_v, wb_f, "Sheet1", 1, 25, 1, 6, out)
    dump_region(wb_v, wb_f, "Sheet1", 1, 25, 16, 22, out)
    dump_region(wb_v, wb_f, "Sheet1", 320, 355, 1, 6, out)

# 2.8 PMC13179361
hdr_paper("Arm1B_EMBO", "PMC13179361")
for kw in ["RSV_B_neutralization", "Body_weight-5"]:
    px = find_xlsx("PMC13179361", kw)
    if px:
        wb_v, wb_f = open_pair(px)
        out.append(f"  File: {os.path.basename(px)} sheets={wb_v.sheetnames}")
        dump_region(wb_v, wb_f, wb_v.sheetnames[0], 1, 22, 1, 18, out)

# 2.9 PMC13649788
hdr_paper("Arm1B_EMBO", "PMC13649788")
px = find_xlsx("PMC13649788", "Figure_2_Numerical")
if px:
    wb_v, wb_f = open_pair(px)
    if "2B" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "2B", 1, 45, 1, 12, out)

# 2.10 PMC13748614
hdr_paper("Arm1B_EMBO", "PMC13748614")
px = find_xlsx("PMC13748614", "MOESM2")
if px:
    wb_v, wb_f = open_pair(px)
    out.append(f"  MOESM2 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames[:2]:
        dump_region(wb_v, wb_f, sn, 1, 20, 1, 14, out)

# ==============================================================================
# PART 3: ARM 1A eLIFE CHINA
# ==============================================================================
out.append("\n" + "#" * 100 + "\nPART 3: ARM 1A eLIFE CHINA\n" + "#" * 100)

# 3.1 PMC13707378 (NUCLEAR L1: Row59 = Row58 - 60 + fig1 dups)
hdr_paper("Arm1A_eLife", "PMC13707378", fetch_xml=True, fig_kws=["figure 1", "figure 4", "rapamycin", "ethanol"])
px = find_xlsx("PMC13707378", "fig4-data1")
if px:
    wb_v, wb_f = open_pair(px)
    ws = wb_v["Sheet1"]
    dump_region(wb_v, wb_f, "Sheet1", 52, 65, 1, min(35, ws.max_column), out)
px1 = find_xlsx("PMC13707378", "fig1-data1")
if px1:
    wb_v, wb_f = open_pair(px1)
    ws = wb_v[wb_v.sheetnames[0]]
    dump_region(wb_v, wb_f, wb_v.sheetnames[0], 1, min(35, ws.max_row), 1, min(20, ws.max_column), out)

# 3.2 PMC12638048 (Figure 11C exact 9-decimal dup siNC == siAjCTP1/2-1)
hdr_paper("Arm1A_eLife", "PMC12638048", fetch_xml=True, fig_kws=["figure 11"])
px = find_xlsx("PMC12638048", "fig11-data1")
if px:
    wb_v, wb_f = open_pair(px)
    out.append(f"  fig11-data1 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        if "11c" in sn.lower():
            dump_region(wb_v, wb_f, sn, 1, 30, 1, 10, out)

# 3.3 PMC13167112 (fig4-figsupp1-data1 symmetric 6-decimal triplicates!)
hdr_paper("Arm1A_eLife", "PMC13167112", fetch_xml=True, fig_kws=["figure 4", "figure supplement 1"])
px = find_xlsx("PMC13167112", "fig4-figsupp1-data1")
if px:
    wb_v, wb_f = open_pair(px)
    for sn in wb_v.sheetnames:
        dump_region(wb_v, wb_f, sn, 1, min(60, wb_v[sn].max_row), 1, min(20, wb_v[sn].max_column), out)

# 3.4 PMC13211875 (Figure S1C '=B25-0.04585' Control well OD formula + symmetric triplicates + Fig 1E/1F + S2D)
hdr_paper("Arm1A_eLife", "PMC13211875", fetch_xml=True, fig_kws=["figure 1", "figure supplement 1", "figure supplement 2"])
px = find_xlsx("PMC13211875", "fig1-figsupp1-data1")
if px:
    wb_v, wb_f = open_pair(px)
    out.append(f"  fig1-figsupp1-data1 sheets: {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        if "s1c" in sn.lower():
            dump_region(wb_v, wb_f, sn, 1, wb_v[sn].max_row, 1, wb_v[sn].max_column, out)
px1 = find_xlsx("PMC13211875", "fig1-data1")
if px1:
    wb_v, wb_f = open_pair(px1)
    for sn in ["Figure 1E", "Figure 1F"]:
        if sn in wb_v.sheetnames:
            dump_region(wb_v, wb_f, sn, 1, 25, 1, 10, out)
px2 = find_xlsx("PMC13211875", "fig1-figsupp2-data1")
if px2:
    wb_v, wb_f = open_pair(px2)
    if "Figure S2D" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "Figure S2D", 1, 3, 1, 16, out)
        dump_region(wb_v, wb_f, "Figure S2D", 70, 108, 1, 16, out)
pxs2 = find_xlsx("PMC13211875", "supp2")
if pxs2:
    wb_v, wb_f = open_pair(pxs2)
    dump_region(wb_v, wb_f, wb_v.sheetnames[0], 1, 5, 1, 10, out)
    dump_region(wb_v, wb_f, wb_v.sheetnames[0], 32, 42, 1, 10, out)

# 3.5 PMC13412320 (supp3 & supp4 daily mouse body weight dups)
hdr_paper("Arm1A_eLife", "PMC13412320", fetch_xml=True, fig_kws=["supplementary", "body weight", "weight"])
for kw in ["supp3", "supp4"]:
    px = find_xlsx("PMC13412320", kw)
    if px:
        wb_v, wb_f = open_pair(px)
        out.append(f"  File: {os.path.basename(px)} sheets={wb_v.sheetnames}")
        sn = wb_v.sheetnames[0]
        dump_region(wb_v, wb_f, sn, 1, min(30, wb_v[sn].max_row), 1, min(26, wb_v[sn].max_column), out)

# 3.6 PMC12726830 (F2d cache mismatch + Fig7 -9.0 offset + Fig1 + Fig6-S1)
hdr_paper("Arm1A_eLife", "PMC12726830", fetch_xml=True, fig_kws=["figure 1", "figure 6", "figure 7"])
for xp in list_xlsx("PMC12726830"):
    wb_v, wb_f = open_pair(xp)
    out.append(f"  File: {os.path.basename(xp)} sheets={wb_v.sheetnames}")
    if "Figure 1" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "Figure 1", 55, 85, 1, 16, out)
    if "Figure 1-supplement figure 1" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "Figure 1-supplement figure 1", 48, 78, 8, 18, out)
        dump_raw_ooxml_cells(xp, "Figure 1-supplement figure 1", ["N71","N72","N73","N74","N75","O71","O72","O73","O74","O75"], out)
    if "Figure 6-supplement figure 1" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "Figure 6-supplement figure 1", 1, 18, 1, 16, out)
    if "Figure 7" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "Figure 7", 15, 30, 1, 18, out)

# 3.7 PMC13143273 (=J8/0.86675 + C vs D dup + fig1-figsupp5)
hdr_paper("Arm1A_eLife", "PMC13143273", fetch_xml=True, fig_kws=["figure 6", "figure 1"])
px = find_xlsx("PMC13143273", "fig6-data1")
if px:
    wb_v, wb_f = open_pair(px)
    for sn in ["C", "D"]:
        if sn in wb_v.sheetnames:
            dump_region(wb_v, wb_f, sn, 1, 32, 1, 16, out)
pxs5 = find_xlsx("PMC13143273", "fig1-figsupp5-data1")
if pxs5:
    wb_v, wb_f = open_pair(pxs5)
    dump_region(wb_v, wb_f, wb_v.sheetnames[0], 1, 30, 1, 20, out)

# 3.8 PMC13649261 (Luoying Zhang HUST: 1C trailing comma + 3I k/81 + 4H + 5J)
hdr_paper("Arm1A_eLife", "PMC13649261", fetch_xml=True, fig_kws=["figure 1", "figure 3", "figure 4", "figure 5"])
p1 = find_xlsx("PMC13649261", "fig1-data1")
if p1:
    wb_v, wb_f = open_pair(p1)
    if "1C" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "1C", 95, 110, 1, 6, out)
        dump_raw_ooxml_cells(p1, "1C", ["C105","C106","C107"], out)
        ws = wb_v["1C"]
        nums = [ws.cell(r, 3).value for r in range(3, 99) if isinstance(ws.cell(r, 3).value, (int, float))]
        out.append(f"  1C!C3:C98 count={len(nums)}, sum={sum(nums)}, mean={sum(nums)/len(nums):.6f}, sum/(n+1)={sum(nums)/(len(nums)+1):.6f}")
p3 = find_xlsx("PMC13649261", "fig3-data1")
if p3:
    wb_v, wb_f = open_pair(p3)
    if "3I" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "3I", 1, 5, 1, 14, out)
        dump_region(wb_v, wb_f, "3I", 22, 26, 8, 12, out)
        dump_region(wb_v, wb_f, "3I", 42, 54, 8, 12, out)
p4 = find_xlsx("PMC13649261", "fig4-data1")
if p4:
    wb_v, wb_f = open_pair(p4)
    if "4H" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "4H", 1, 25, 1, 10, out)
p5 = find_xlsx("PMC13649261", "fig5-data1")
if p5:
    wb_v, wb_f = open_pair(p5)
    if "5J" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "5J", 1, 5, 1, 10, out)
        dump_region(wb_v, wb_f, "5J", 40, 65, 1, 10, out)

# 3.9 Remaining Arm 1A candidates (compact surgical dumps)
# PMC13086497
hdr_paper("Arm1A_eLife", "PMC13086497", fetch_xml=True, fig_kws=["figure 2", "figure 7"])
for xp in list_xlsx("PMC13086497"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if any(k in sn.lower() for k in ["7e", "7f", "2c", "2f"]):
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 25, 1, 14, out)

# PMC13485305
hdr_paper("Arm1A_eLife", "PMC13485305", fetch_xml=True, fig_kws=["figure 4"])
for xp in list_xlsx("PMC13485305"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "figure_4" in sn.lower() or "figure 4" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 3, 1, 5, out)
            dump_region(wb_v, wb_f, sn, 98, 112, 1, 5, out)
            dump_region(wb_v, wb_f, sn, 1, 3, 36, 40, out)
            dump_region(wb_v, wb_f, sn, 88, 101, 36, 40, out)
            dump_region(wb_v, wb_f, sn, 1, 3, 40, 52, out)
            dump_region(wb_v, wb_f, sn, 207, 215, 40, 52, out)
            dump_region(wb_v, wb_f, sn, 1, 3, 63, 71, out)
            dump_region(wb_v, wb_f, sn, 78, 101, 63, 71, out)

# PMC13592816
hdr_paper("Arm1A_eLife", "PMC13592816", fetch_xml=True, fig_kws=["figure 2"])
for xp in list_xlsx("PMC13592816"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if any(k in sn.lower() for k in ["2g", "2l"]):
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 20, 1, 12, out)

# PMC13568701
hdr_paper("Arm1A_eLife", "PMC13568701")
for kw, r1, r2 in [("fig1-data3", 25, 38), ("fig3-figsupp1-data1", 1, 15)]:
    px = find_xlsx("PMC13568701", kw)
    if px:
        wb_v, wb_f = open_pair(px)
        sn = wb_v.sheetnames[0]
        out.append(f"  File: {os.path.basename(px)} sheet={sn}")
        dump_region(wb_v, wb_f, sn, 1, 3, 1, 14, out)
        dump_region(wb_v, wb_f, sn, r1, r2, 1, 14, out)

# PMC12726828
hdr_paper("Arm1A_eLife", "PMC12726828", fetch_xml=True, fig_kws=["figure 2"])
for xp in list_xlsx("PMC12726828"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "2 c" in sn.lower() or "2 d" in sn.lower() or "2c" in sn.lower() or "2d" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 18, 1, 10, out)

# PMC13082789
hdr_paper("Arm1A_eLife", "PMC13082789")
for xp in list_xlsx("PMC13082789"):
    wb_v, wb_f = open_pair(xp)
    if "Sheet1" in wb_v.sheetnames and "Sheet2" in wb_v.sheetnames:
        out.append(f"  File: {os.path.basename(xp)} sheets={wb_v.sheetnames}")
        dump_region(wb_v, wb_f, "Sheet1", 1, 15, 1, 10, out)
        dump_region(wb_v, wb_f, "Sheet2", 1, 15, 1, 10, out)

# PMC12747526
hdr_paper("Arm1A_eLife", "PMC12747526")
for xp in list_xlsx("PMC12747526"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "hom" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 18, 1, 14, out)

# PMC13585425
hdr_paper("Arm1A_eLife", "PMC13585425", fetch_xml=True, fig_kws=["figure 7", "s11"])
for xp in list_xlsx("PMC13585425"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "7e" in sn.lower() or "s11c" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 15, 1, 10, out)

# PMC13661043
hdr_paper("Arm1A_eLife", "PMC13661043")
for kw in ["fig3", "fig8"]:
    for xp in list_xlsx("PMC13661043"):
        if kw in os.path.basename(xp).lower():
            wb_v, wb_f = open_pair(xp)
            out.append(f"  File: {os.path.basename(xp)} sheets={wb_v.sheetnames}")
            for sn in wb_v.sheetnames[:3]:
                dump_region(wb_v, wb_f, sn, 1, 15, 1, 10, out)

# PMC13784772
hdr_paper("Arm1A_eLife", "PMC13784772", fetch_xml=True, fig_kws=["figure 3", "figure 4"])
for xp in list_xlsx("PMC13784772"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "3n" in sn.lower() or "4g" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 24, 1, 14, out)

# PMC12959881
hdr_paper("Arm1A_eLife", "PMC12959881")
for kw in ["fig2-data1", "fig5-data1"]:
    px = find_xlsx("PMC12959881", kw)
    if px:
        wb_v, wb_f = open_pair(px)
        out.append(f"  File: {os.path.basename(px)} sheets={wb_v.sheetnames}")
        for sn in wb_v.sheetnames[:3]:
            dump_region(wb_v, wb_f, sn, 1, 15, 1, 12, out)

# PMC13795848
hdr_paper("Arm1A_eLife", "PMC13795848")
px = find_xlsx("PMC13795848", "fig5-figsupp1-data1")
if px:
    wb_v, wb_f = open_pair(px)
    sn = wb_v.sheetnames[0]
    dump_region(wb_v, wb_f, sn, 75, 84, 1, 12, out)
    dump_region(wb_v, wb_f, sn, 170, 179, 1, 12, out)

# PMC12768407
hdr_paper("Arm1A_eLife", "PMC12768407")
px3 = find_xlsx("PMC12768407", "fig3-data1")
if px3:
    wb_v, wb_f = open_pair(px3)
    out.append(f"  fig3-data1 sheets={wb_v.sheetnames}")
    dump_region(wb_v, wb_f, wb_v.sheetnames[0], 1, 18, 1, 12, out)
px5 = find_xlsx("PMC12768407", "fig5-data1")
if px5:
    wb_v, wb_f = open_pair(px5)
    if "RawData" in wb_v.sheetnames:
        dump_region(wb_v, wb_f, "RawData", 1, 3, 1, 14, out)
        dump_region(wb_v, wb_f, "RawData", 2243, 2247, 1, 14, out)
        dump_region(wb_v, wb_f, "RawData", 3154, 3158, 1, 14, out)

# PMC13004595
hdr_paper("Arm1A_eLife", "PMC13004595")
for kw in ["supp4", "supp5"]:
    px = find_xlsx("PMC13004595", kw)
    if px:
        wb_v, wb_f = open_pair(px)
        out.append(f"  File: {os.path.basename(px)} sheets={wb_v.sheetnames}")
        dump_region(wb_v, wb_f, wb_v.sheetnames[0], 1, 18, 1, 10, out)

# ==============================================================================
# PART 4: ARM 1C US/EU TOP-6 CONTROL (STRICTLY QUARANTINED!)
# ==============================================================================
out.append("\n" + "#" * 100 + "\nPART 4: ARM 1C US/EU TOP-6 CONTROL (QUARANTINED)\n" + "#" * 100)

# 4.1 PMC13367976 (Harvard Gökhan S Hotamışlıgil, JCI 2026 — IRONCLAD L1)
hdr_paper("Arm1C_IntlCtrl_JCI", "PMC13367976", fetch_xml=True, fig_kws=["figure 1", "1j", "1k"])
px = find_xlsx("PMC13367976", "s330")
if px:
    wb_v, wb_f = open_pair(px)
    out.append(f"  s330 sheets ({len(wb_v.sheetnames)}): {wb_v.sheetnames}")
    for sn in wb_v.sheetnames:
        if "1j" in sn.lower():
            dump_region(wb_v, wb_f, sn, 1, 30, 1, 20, out)
    # Scan ALL sheets in s330 for ANY exact 2-decimal-tail matching across columns/rows (n>=4)
    out.append("  -- Scanning ALL sheets of PMC13367976 s330 for decimal-tail-preserving integer-offset pairs --")
    for sn in wb_v.sheetnames:
        ws = wb_v[sn]
        # check column pairs
        cols = {}
        for c in range(1, min(40, ws.max_column+1)):
            vals = {}
            for r in range(1, min(150, ws.max_row+1)):
                v = ws.cell(r, c).value
                if isinstance(v, (int, float)) and abs(v - round(v)) > 1e-4:
                    vals[r] = float(v)
            if len(vals) >= 4:
                cols[c] = vals
        c_list = sorted(cols.keys())
        for i in range(len(c_list)):
            for j in range(i+1, len(c_list)):
                ca, cb = c_list[i], c_list[j]
                shared = sorted(set(cols[ca]).intersection(cols[cb]))
                if len(shared) >= 4:
                    diffs = [cols[cb][r] - cols[ca][r] for r in shared]
                    int_diffs = [d for d in diffs if abs(d - round(d)) < 1e-4]
                    nonzero_int = [round(d) for d in int_diffs if abs(d) > 0.5]
                    if len(int_diffs) >= 4 and len(int_diffs) / len(shared) >= 0.8 and len(nonzero_int) >= 2:
                        ha = [ws.cell(r, ca).value for r in range(1, 5)]
                        hb = [ws.cell(r, cb).value for r in range(1, 5)]
                        out.append(f"    DECIMAL-TAIL COL MATCH {sn}: {get_column_letter(ca)}({ha}) vs {get_column_letter(cb)}({hb}) -> {len(int_diffs)}/{len(shared)} exact int diffs={list(map(lambda x: round(x,4), diffs))}")

# 4.2 PMC12700454
hdr_paper("Arm1C_IntlCtrl_PLOSB", "PMC12700454", fetch_xml=True, fig_kws=["pdcf", "figure"])
for xp in list_xlsx("PMC12700454"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "qb" in sn.lower() or "6b" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 45, 1, 10, out)

# 4.3 PMC13713030
hdr_paper("Arm1C_IntlCtrl_PLOSB", "PMC13713030", fetch_xml=True, fig_kws=["figure 2"])
for xp in list_xlsx("PMC13713030"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "2c" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 22, 1, 12, out)

# 4.4 PMC13367961
hdr_paper("Arm1C_IntlCtrl_JCI", "PMC13367961")
for xp in list_xlsx("PMC13367961"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if any(k in sn.lower() for k in ["4g", "4h", "4i", "4j"]):
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 20, 1, 12, out)

# 4.5 PMC13707376
hdr_paper("Arm1C_IntlCtrl_eLifeEMBO", "PMC13707376")
for xp in list_xlsx("PMC13707376"):
    wb_v, wb_f = open_pair(xp)
    for sn in wb_v.sheetnames:
        if "1a" in sn.lower():
            out.append(f"  File: {os.path.basename(xp)} sheet={sn}")
            dump_region(wb_v, wb_f, sn, 1, 18, 1, 25, out)

open(OUT_TXT, "w", encoding="utf-8").write("\n".join(out))
json.dump(meta_out, open(META_OUT, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print(f"DONE! Wrote {len(out)} lines to {OUT_TXT} ({os.path.getsize(OUT_TXT)} bytes) and {len(meta_out)} paper metas.")
