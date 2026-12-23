#!/usr/bin/env python3
"""ADV-13 R2 script: Download raw PMC JATS XML (fallback EuropePMC / PMC HTML)
for the 65 remaining method_M2_aimed_f1_youden_audit papers.
Preserves rowspan/colspan metadata, detects CV-fold-averaging, literature review,
P-value rows, ablation, segmentation, F1=HM(Sens,Spec) misuse, etc.
"""

import json
import os
import re
import time
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser

BASE = os.path.expanduser("~/adv13_work")
XML_DIR = os.path.join(BASE, "xml")
os.makedirs(XML_DIR, exist_ok=True)

with open(os.path.join(BASE, "remaining_65_targets.json"), "r", encoding="utf-8") as f:
    TARGETS = json.load(f)

UA = {"User-Agent": "Mozilla/5.0 (compatible; AcademicIntegrityAudit/2.0; +https://example.org)"}

def fetch_url(url, timeout=30, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                if resp.status == 200:
                    return resp.read(), resp.status
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(2.0 * (i + 1))
                continue
            return None, e.code
        except Exception:
            if i == retries - 1:
                return None, -1
            time.sleep(1.5 * (i + 1))
    return None, -1

def download_pmc_source(pmcid):
    xml_path = os.path.join(XML_DIR, f"{pmcid}.xml")
    html_path = os.path.join(XML_DIR, f"{pmcid}.html")
    if os.path.exists(xml_path) and os.path.getsize(xml_path) > 500:
        return xml_path, "xml_cached"
    if os.path.exists(html_path) and os.path.getsize(html_path) > 2000:
        return html_path, "html_cached"

    pmc_num = pmcid.replace("PMC", "").strip()
    # 1. NCBI E-utilities efetch
    url1 = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_num}&retmode=xml"
    raw, status = fetch_url(url1, timeout=30, retries=3)
    if raw and (b"<table-wrap" in raw or b"<article" in raw[:5000]) and b"<error>" not in raw[:500]:
        with open(xml_path, "wb") as f:
            f.write(raw)
        return xml_path, "ncbi_xml"

    # 2. EuropePMC fullTextXML
    url2 = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    raw, status = fetch_url(url2, timeout=30, retries=3)
    if raw and (b"<table-wrap" in raw or b"<article" in raw[:5000]):
        with open(xml_path, "wb") as f:
            f.write(raw)
        return xml_path, "epmc_xml"

    # 3. Fallback: PMC HTML article page
    url3 = f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"
    raw, status = fetch_url(url3, timeout=30, retries=2)
    if raw and len(raw) > 5000 and b"<table" in raw.lower():
        with open(html_path, "wb") as f:
            f.write(raw)
        return html_path, "pmc_html"

    # 4. Check ~/adv8_work/m2_xml cache
    adv8_xml = os.path.expanduser(f"~/adv8_work/m2_xml/{pmcid}.xml")
    if os.path.exists(adv8_xml) and os.path.getsize(adv8_xml) > 500:
        return adv8_xml, "adv8_cache"

    return None, f"failed_last_status_{status}"

def elem_text(el):
    if el is None:
        return ""
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()

def parse_xml_table_with_spans(tbl):
    rows = []
    span_map = {}
    tbody_rowspans = []
    tbody_colspans = []
    thead_rows = len(tbl.findall("./thead/tr"))
    all_trs = []
    for section in ("thead", "tbody"):
        sec = tbl.find(f"./{section}")
        if sec is not None:
            for tr in sec.findall("./tr"):
                all_trs.append((section, tr))
    if not all_trs:
        for tr in tbl.findall(".//tr"):
            all_trs.append(("body", tr))

    for r_idx, (sec, tr) in enumerate(all_trs):
        row = []
        col = 0
        cells = [c for c in tr if c.tag in ("td", "th")]
        c_idx = 0
        while c_idx < len(cells) or col in span_map:
            if col in span_map:
                rem, txt, orig_rs = span_map[col]
                row.append(txt)
                if rem <= 1:
                    del span_map[col]
                else:
                    span_map[col] = (rem - 1, txt, orig_rs)
                col += 1
                continue
            if c_idx >= len(cells):
                break
            cell = cells[c_idx]
            c_idx += 1
            txt = elem_text(cell)
            try:
                cs = int(cell.attrib.get("colspan", "1") or "1")
            except ValueError:
                cs = 1
            try:
                rs = int(cell.attrib.get("rowspan", "1") or "1")
            except ValueError:
                rs = 1
            cs = max(1, min(cs, 30))
            rs = max(1, min(rs, 30))
            if sec != "thead":
                if rs > 1:
                    tbody_rowspans.append(f"r{r_idx}c{col}:rs={rs}:{txt[:25]}")
                if cs > 1:
                    tbody_colspans.append(f"r{r_idx}c{col}:cs={cs}:{txt[:25]}")
            for k in range(cs):
                row.append(txt)
                if rs > 1:
                    span_map[col + k] = (rs - 1, txt, rs)
            col += cs
        if any(x.strip() for x in row):
            rows.append(row)
    return rows, thead_rows, tbody_rowspans, tbody_colspans

def extract_context_hints(full_text):
    hints = []
    patterns = [
        ("CV_MENTION", r"(?:\b(?:5|10|five|ten|k|\d+)\s*[-–]\s*fold\s+cross[- ]validation|\bcross[- ]validation\b.{0,120}\b(?:mean|average|averaged|SD|±)\b|\b(?:mean|average|averaged)\b.{0,80}\b(?:cross[- ]validation|folds?)\b)"),
        ("AVERAGED_FOLDS", r"\b(?:averaged\s+(?:over|across)\s+(?:the\s+)?(?:\d+|five|ten|all)\s+folds?|mean\s+±\s*SD\s+across|mean\s+of\s+(?:the\s+)?\d+\s+folds?)\b"),
        ("MACRO_WEIGHTED_F1", r"\b(?:weighted|macro|micro)[- ]?(?:averaged?)?[- ]?F1(?:\s*[- ]score)?\b"),
        ("F1_FORMULA", r"F1\s*(?:score)?\s*=\s*2\s*[×x*]\s*[^.;\n]{3,80}"),
        ("BOOTSTRAP", r"\bbootstrap(?:ping|ped)?\b.{0,60}"),
        ("RELATED_WORK", r"\b(?:summary of (?:related|previous) work|comparison with (?:previous|prior|other) studies|state[- ]of[- ]the[- ]art)\b"),
        ("SEGMENTATION", r"\b(?:pixel[- ]level|semantic segmentation|Dice (?:similarity|coefficient)|IoU|Jaccard)\b"),
        ("ABLATION", r"\b(?:ablation\s+(?:study|experiment|analysis))\b"),
        ("COHORT_SPLIT", r"(?:training|validation|test(?:ing)?)\s+(?:set|cohort|group).{0,60}(?:\bn\s*=\s*\d+|\d+\s+patients|\d+\s+cases)"),
    ]
    for tag, pat in patterns:
        matches = []
        for m in re.finditer(pat, full_text, re.I):
            s = max(0, m.start() - 40)
            e = min(len(full_text), m.end() + 60)
            snippet = re.sub(r"\s+", " ", full_text[s:e]).strip()
            if snippet not in matches:
                matches.append(snippet)
            if len(matches) >= 3:
                break
        if matches:
            hints.append(f"[{tag}] " + " | ".join(matches))
    return hints

def norm_tbl_label(s):
    if not s:
        return ""
    s = s.lower().strip()
    m = re.search(r"(?:table|html_t)\s*(s?\d+[a-z]?)", s)
    if m:
        return m.group(1)
    m = re.search(r"\b(s?\d+)\b", s)
    return m.group(1) if m else s

def parse_xml_file(path):
    try:
        tree = ET.parse(path)
        root = tree.getroot()
    except Exception as e:
        return {"error": f"XML parse error: {e}", "tables": [], "hints": []}

    # Extract full text for methods/results hints
    body_el = root.find(".//body")
    full_text = elem_text(body_el) if body_el is not None else elem_text(root)
    hints = extract_context_hints(full_text)

    # Extract notice/correction hints from article-meta
    meta_notices = []
    for n in root.findall(".//article-meta//related-article"):
        meta_notices.append(f"{n.attrib.get('ext-link-type','')}:{n.attrib.get('related-article-type','')}:{elem_text(n)[:80]}")

    tables = []
    for tw in root.findall(".//table-wrap"):
        label = elem_text(tw.find("label"))
        caption = elem_text(tw.find("caption"))
        foot = elem_text(tw.find("table-wrap-foot"))
        tbl_el = tw.find(".//table")
        if tbl_el is not None:
            grid, thead_n, trs, tcs = parse_xml_table_with_spans(tbl_el)
        else:
            grid, thead_n, trs, tcs = [], 0, [], []
        tables.append({
            "label": label,
            "norm_label": norm_tbl_label(label),
            "caption": caption[:400],
            "foot": foot[:600],
            "thead_rows": thead_n,
            "n_rows": len(grid),
            "tbody_rowspans": trs[:15],
            "tbody_colspans": tcs[:15],
            "grid": grid[:80],
        })
    return {"error": None, "tables": tables, "hints": hints, "meta_notices": meta_notices}

class SimpleHTMLTableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_table = 0
        self.in_tr = False
        self.in_cell = False
        self.tables = []
        self.cur_table = None
        self.cur_tr = None
        self.cur_cell = None
        self.cur_cell_attrs = {}
        self.in_caption = False
        self.cur_caption = []

    def handle_starttag(self, tag, attrs):
        attrs_d = dict(attrs)
        if tag == "table":
            self.in_table += 1
            if self.in_table == 1:
                self.cur_table = {"rows": [], "caption": ""}
        elif self.in_table == 1:
            if tag == "caption":
                self.in_caption = True
                self.cur_caption = []
            elif tag == "tr":
                self.in_tr = True
                self.cur_tr = []
            elif tag in ("td", "th") and self.in_tr:
                self.in_cell = True
                self.cur_cell = []
                self.cur_cell_attrs = attrs_d

    def handle_endtag(self, tag):
        if tag == "table" and self.in_table > 0:
            if self.in_table == 1 and self.cur_table is not None:
                self.tables.append(self.cur_table)
                self.cur_table = None
            self.in_table -= 1
        elif self.in_table == 1:
            if tag == "caption":
                self.in_caption = False
                if self.cur_table is not None:
                    self.cur_table["caption"] = re.sub(r"\s+", " ", "".join(self.cur_caption)).strip()
            elif tag in ("td", "th") and self.in_cell:
                txt = re.sub(r"\s+", " ", "".join(self.cur_cell)).strip()
                cs = int(self.cur_cell_attrs.get("colspan", "1") or "1") if str(self.cur_cell_attrs.get("colspan", "1")).isdigit() else 1
                rs = int(self.cur_cell_attrs.get("rowspan", "1") or "1") if str(self.cur_cell_attrs.get("rowspan", "1")).isdigit() else 1
                self.cur_tr.append((txt, max(1, min(cs, 30)), max(1, min(rs, 30))))
                self.in_cell = False
            elif tag == "tr" and self.in_tr:
                if self.cur_tr:
                    self.cur_table["rows"].append(self.cur_tr)
                self.in_tr = False

    def handle_data(self, data):
        if self.in_caption:
            self.cur_caption.append(data)
        elif self.in_cell:
            self.cur_cell.append(data)

def parse_html_file(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        raw = f.read()
    # Strip tags for hints
    txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt)
    hints = extract_context_hints(txt)

    p = SimpleHTMLTableParser()
    p.feed(raw)
    tables = []
    for idx, t in enumerate(p.tables, 1):
        # expand spans
        grid = []
        span_map = {}
        trs = []
        tcs = []
        for r_i, r_cells in enumerate(t["rows"]):
            row = []
            col = 0
            c_i = 0
            while c_i < len(r_cells) or col in span_map:
                if col in span_map:
                    rem, ctxt = span_map[col]
                    row.append(ctxt)
                    if rem <= 1:
                        del span_map[col]
                    else:
                        span_map[col] = (rem - 1, ctxt)
                    col += 1
                    continue
                if c_i >= len(r_cells):
                    break
                ctxt, cs, rs = r_cells[c_i]
                c_i += 1
                if rs > 1 and r_i > 0:
                    trs.append(f"r{r_i}c{col}:rs={rs}:{ctxt[:25]}")
                if cs > 1 and r_i > 0:
                    tcs.append(f"r{r_i}c{col}:cs={cs}:{ctxt[:25]}")
                for k in range(cs):
                    row.append(ctxt)
                    if rs > 1:
                        span_map[col + k] = (rs - 1, ctxt)
                col += cs
            if any(x.strip() for x in row):
                grid.append(row)
        tables.append({
            "label": f"HTML_T{idx}",
            "norm_label": str(idx),
            "caption": t["caption"][:400],
            "foot": "",
            "thead_rows": 1,
            "n_rows": len(grid),
            "tbody_rowspans": trs[:15],
            "tbody_colspans": tcs[:15],
            "grid": grid[:80],
        })
    return {"error": None, "tables": tables, "hints": hints, "meta_notices": []}

def extract_num(s):
    if not s:
        return None
    s = s.replace("−", "-").replace("–", "-").replace(",", "").strip()
    m = re.match(r"^(-?\d+(?:\.\d+)?)\s*(%|±|\(|\[|$)", s)
    if not m:
        return None
    v = float(m.group(1))
    if "%" in s and v > 1.0:
        v /= 100.0
    elif v > 1.0 and v <= 100.0:
        pass
    return v

def auto_audit_table(tbl):
    """Quick deterministic check on a parsed table grid to assist human/red-team reading."""
    grid = tbl["grid"]
    if not grid or len(grid) < 2:
        return {}
    # Find header row matching metric keywords
    kw_map = {
        "sens": re.compile(r"\b(sens|sensitivity|sen|recall|rec|tpr)\b", re.I),
        "spec": re.compile(r"\b(spec|specificity|spe|tnr)\b", re.I),
        "ppv": re.compile(r"\b(ppv|precision|prec)\b", re.I),
        "npv": re.compile(r"\b(npv)\b", re.I),
        "acc": re.compile(r"\b(acc|accuracy)\b", re.I),
        "f1": re.compile(r"\b(f1|f-1|f1[- ]?score)\b", re.I),
        "youden": re.compile(r"\b(youden|j[- ]?index)\b", re.I),
        "auc": re.compile(r"\b(auc|auroc)\b", re.I),
    }
    col_idx = {}
    hdr_end = 0
    for r_i in range(min(3, len(grid))):
        row = grid[r_i]
        found_this = 0
        for c_i, cell in enumerate(row):
            for k, pat in kw_map.items():
                if k not in col_idx and pat.search(cell):
                    # Avoid matching "AUC (95% CI)" as p-value etc.
                    if "p value" in cell.lower() or "p-value" in cell.lower():
                        continue
                    col_idx[k] = c_i
                    found_this += 1
        if found_this >= 2:
            hdr_end = r_i + 1
            break
    if len(col_idx) < 2:
        return {"cols_found": col_idx}

    f1_hm_sens_spec_matches = 0
    f1_hm_ppv_rec_matches = 0
    f1_rows_checked = 0
    acc_outside_rows = []
    f1_exceed_rows = []
    youden_mismatch_rows = []

    for r_i in range(hdr_end, len(grid)):
        row = grid[r_i]
        def gv(k):
            ci = col_idx.get(k)
            if ci is None or ci >= len(row):
                return None
            val = extract_num(row[ci])
            if val is None:
                return None
            if val > 1.0 and val <= 100.0 and k != "f1":
                return val / 100.0
            return val
        sens = gv("sens")
        spec = gv("spec")
        ppv = gv("ppv")
        acc = gv("acc")
        f1 = gv("f1")
        youden = gv("youden")

        # Normalize percentages if row appears to be 0-100 scale
        scale_100 = any(x is not None and x > 1.5 for x in (sens, spec, ppv, acc))
        if scale_100 and f1 is not None and f1 > 1.5:
            f1 = f1 / 100.0

        if f1 is not None and sens is not None:
            if spec is not None and sens > 0 and spec > 0 and (sens + spec) > 0:
                hm_ss = 2 * sens * spec / (sens + spec)
                if abs(f1 - hm_ss) <= 0.006:
                    f1_hm_sens_spec_matches += 1
            if ppv is not None and sens > 0 and ppv > 0 and (sens + ppv) > 0:
                hm_pr = 2 * ppv * sens / (ppv + sens)
                if abs(f1 - hm_pr) <= 0.006:
                    f1_hm_ppv_rec_matches += 1
                elif f1 > max(ppv, sens) + 0.005:
                    f1_exceed_rows.append(f"r{r_i}:{row[0][:20]} F1={f1:.3f} vs P={ppv:.3f}/R={sens:.3f}")
            f1_rows_checked += 1

        if acc is not None and sens is not None and spec is not None:
            lo, hi = min(sens, spec), max(sens, spec)
            if acc < lo - 0.006 or acc > hi + 0.006:
                acc_outside_rows.append(f"r{r_i}:{row[0][:20]} Acc={acc:.3f} vs [{lo:.3f},{hi:.3f}]")

        if youden is not None and sens is not None and spec is not None:
            exp_y = sens + spec - 1.0
            if abs(youden - exp_y) > 0.008:
                youden_mismatch_rows.append(f"r{r_i}:{row[0][:20]} Y={youden:.3f} vs exp={exp_y:.3f}")

    return {
        "cols_found": col_idx,
        "f1_rows_checked": f1_rows_checked,
        "f1_hm_sens_spec_matches": f1_hm_sens_spec_matches,
        "f1_hm_ppv_rec_matches": f1_hm_ppv_rec_matches,
        "acc_outside_rows": acc_outside_rows[:8],
        "f1_exceed_rows": f1_exceed_rows[:8],
        "youden_mismatch_rows": youden_mismatch_rows[:8],
    }

def process_one(item):
    pmcid = item["pmcid"]
    path, src = download_pmc_source(pmcid)
    if path is None:
        return {**item, "fetch_status": src, "tables_summary": [], "hints": [], "meta_notices": [], "error": "unavailable"}

    if path.endswith(".xml"):
        parsed = parse_xml_file(path)
    else:
        parsed = parse_html_file(path)

    # Match claimed tables
    claimed_norms = set()
    for h in item["hits"]:
        if h.get("table_label"):
            claimed_norms.add(norm_tbl_label(h["table_label"]))

    matched_tables = []
    for t in parsed["tables"]:
        is_match = (t["norm_label"] in claimed_norms) or (not claimed_norms)
        if not is_match:
            # Also match if caption mentions metric words and label overlaps
            for h in item["hits"]:
                tl = (h.get("table_label") or "").lower()
                if tl and (tl in t["label"].lower() or t["label"].lower() in tl):
                    is_match = True
                    break
        if is_match:
            t_copy = dict(t)
            t_copy["auto_audit"] = auto_audit_table(t)
            matched_tables.append(t_copy)

    # If no table matched by label, include all tables with >= 2 metric keywords
    if not matched_tables and parsed["tables"]:
        for t in parsed["tables"]:
            aa = auto_audit_table(t)
            if len(aa.get("cols_found", {})) >= 3:
                t_copy = dict(t)
                t_copy["auto_audit"] = aa
                matched_tables.append(t_copy)
        if not matched_tables:
            for t in parsed["tables"][:2]:
                t_copy = dict(t)
                t_copy["auto_audit"] = auto_audit_table(t)
                matched_tables.append(t_copy)

    return {
        "doi": item["doi"],
        "pmcid": pmcid,
        "pmid": item["pmid"],
        "journal": item["journal"],
        "pub_year": item["pub_year"],
        "title": item["title"],
        "hits": item["hits"],
        "fetch_status": src,
        "n_total_tables": len(parsed["tables"]),
        "matched_tables": matched_tables,
        "hints": parsed["hints"],
        "meta_notices": parsed.get("meta_notices", []),
        "error": parsed.get("error"),
    }

def main():
    t0 = time.time()
    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(process_one, item): item for item in TARGETS}
        for i, fut in enumerate(as_completed(futs), 1):
            r = fut.result()
            results.append(r)
            if i % 10 == 0 or i == len(TARGETS):
                ok = sum(1 for x in results if not x["error"])
                print(f"[{i}/{len(TARGETS)}] done, ok={ok}, elapsed={time.time()-t0:.1f}s", flush=True)

    # Restore original order
    order = {x["doi"].lower(): idx for idx, x in enumerate(TARGETS)}
    results.sort(key=lambda x: order.get(x["doi"].lower(), 999))

    out_json = os.path.join(BASE, "adv13_extracted_65.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    # Write human/red-team readable digest split cleanly into 3 chunks
    lines = []
    for idx, r in enumerate(results, 1):
        lines.append("=" * 90)
        lines.append(f"#{idx:02d} | {r['pmcid']} | {r['doi']} | {r['pub_year']} | {r['journal']} | fetch={r['fetch_status']} | tables={r.get('n_total_tables', 0)}")
        lines.append(f"TITLE: {r['title']}")
        for h in r["hits"][:4]:
            lines.append(f"  CLAIM: [{h['top_detector']}] {h['table_label']} | row={h['row_label']} | obs={h['observed']} exp={h['expected']} diff={h['diff']} | {h['summary_en'][:160]}")
        if r.get("error"):
            lines.append(f"  ERROR: {r['error']}")
        if r.get("meta_notices"):
            lines.append("  NOTICES: " + " ; ".join(r["meta_notices"]))
        for hint in r["hints"]:
            lines.append("  HINT: " + hint[:280])
        for t in r.get("matched_tables", [])[:3]:
            lines.append(f"  --- TABLE: {t['label']} | rows={t['n_rows']} | thead={t['thead_rows']} ---")
            if t["caption"]:
                lines.append(f"  CAP: {t['caption'][:300]}")
            if t["foot"]:
                lines.append(f"  FOOT: {t['foot'][:350]}")
            if t["tbody_rowspans"]:
                lines.append(f"  TBODY_ROWSPANS: {'; '.join(t['tbody_rowspans'][:8])}")
            if t["tbody_colspans"]:
                lines.append(f"  TBODY_COLSPANS: {'; '.join(t['tbody_colspans'][:8])}")
            aa = t.get("auto_audit", {})
            if aa:
                lines.append(f"  AUTO_AUDIT: {json.dumps(aa, ensure_ascii=False)[:350]}")
            for r_i, row in enumerate(t["grid"][:35]):
                lines.append(f"    R{r_i:02d}: " + " | ".join(c[:45] for c in row[:14]))
            if len(t["grid"]) > 35:
                lines.append(f"    ... ({len(t['grid']) - 35} more rows)")

    out_txt = os.path.join(BASE, "adv13_digest_65.txt")
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # Summary stats
    from collections import Counter
    fc = Counter(r["fetch_status"] for r in results)
    print("\nFetch status counts:", dict(fc))
    print(f"Total elapsed: {time.time()-t0:.1f}s")
    print(f"Saved: {out_json} ({os.path.getsize(out_json)} bytes)")
    print(f"Saved: {out_txt} ({os.path.getsize(out_txt)} bytes)")

if __name__ == "__main__":
    main()
