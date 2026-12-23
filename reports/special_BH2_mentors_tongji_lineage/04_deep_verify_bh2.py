#!/usr/bin/env python3
"""
Step 4 (0% FP RAW-EVIDENCE GATE) for BH-2:
Inspect raw OOXML (<f> formula status, headers, exact neighbor cells, docProps/core.xml,
comments) + PubMed live errata/retraction/authors for all shortlisted BH-2 candidates.
"""
import json, math, os, re, urllib.request, zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict

WORK = os.path.expanduser("~/audit_BH2_mentors_tongji")
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"

TARGETS = [
    ("ke_tang_r", "29230018"),
    ("ke_tang_r", "31110292"),
    ("ke_tang_r", "31871320"),
    ("ke_tang_r", "33432230"),
    ("ke_tang_r", "37919525"),
    ("ke_tang_r", "38360940"),
    ("ke_tang_r", "39261719"),
    ("ke_tang_r", "41927796"),
    ("ke_tang_r", "42919905"),
    ("hua_feng_zhang_r", "32367047"),
    ("zuo_hua_feng", "29712898"),
]

def col_to_idx(s):
    i = 0
    for ch in s:
        if "A" <= ch <= "Z": i = i * 26 + ord(ch) - ord("A") + 1
    return i - 1

def idx_to_col(c):
    s = ""
    c += 1
    while c > 0:
        c, rem = divmod(c - 1, 26)
        s = chr(65 + rem) + s
    return s

def parse_ref(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref or "")
    return (int(m.group(2)) - 1, col_to_idx(m.group(1))) if m else (None, None)

def dp_count(raw):
    s = raw.strip()
    if "e" in s.lower() or "." not in s: return 0
    return len(s.split(".")[1].rstrip("0"))

def pubmed_check(pmids):
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(pmids)}&retmode=xml"
    req = urllib.request.Request(url, headers={"User-Agent": "BH2Verify/1.0"})
    txt = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", errors="replace")
    root = ET.fromstring(txt)
    out = {}
    for art in root.findall(".//PubmedArticle"):
        pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
        title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
        jr = (art.findtext(".//Journal/ISOAbbreviation") or "").strip()
        yr = (art.findtext(".//Journal/JournalIssue/PubDate/Year") or "").strip()
        pt = [p.text.strip() for p in art.findall(".//PublicationTypeList/PublicationType") if p.text]
        cc = [{"type": c.attrib.get("RefType",""), "ref": (c.findtext("RefSource") or "").strip()}
              for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections")
              if c.attrib.get("RefType","") in ("ErratumIn","RetractionIn","ExpressionOfConcernIn","UpdateIn")]
        aus = [f"{a.findtext('ForeName') or ''} {a.findtext('LastName') or ''}".strip()
               for a in art.findall(".//AuthorList/Author")]
        out[pmid] = {"title": title[:140], "journal": jr, "year": yr, "pubtypes": pt, "errata": cc,
                     "first": aus[0] if aus else "", "last": aus[-1] if aus else "", "n_au": len(aus),
                     "has_bo_huang": any(re.search(r"\bBo Huang\b", x, re.I) for x in aus)}
    return out

def load_xlsx_summary(path):
    if not zipfile.is_zipfile(path):
        return None
    meta, sheets = {}, []
    with zipfile.ZipFile(path, "r") as zf:
        names = set(zf.namelist())
        if "docProps/core.xml" in names:
            try:
                cr = ET.fromstring(zf.read("docProps/core.xml"))
                for el in cr.iter():
                    tg = el.tag.split("}")[-1]
                    if tg in ("creator", "lastModifiedBy", "created", "modified") and el.text:
                        meta[tg] = el.text.strip()
            except Exception: pass
        sst = []
        if "xl/sharedStrings.xml" in names:
            try:
                sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                for si in sr.findall(f"{{{NS}}}si"):
                    sst.append("".join(t.text or "" for t in si.iter() if t.tag.endswith("}t")))
            except Exception: pass
        smap = {}
        if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
            try:
                rels = {}
                for rel in ET.fromstring(zf.read("xl/_rels/workbook.xml.rels")):
                    rid = rel.attrib.get("Id"); tgt = rel.attrib.get("Target","").lstrip("/")
                    if tgt and not tgt.startswith("xl/"): tgt = "xl/" + tgt
                    if rid: rels[rid] = tgt
                for sh in ET.fromstring(zf.read("xl/workbook.xml")).findall(f".//{{{NS}}}sheet"):
                    rid = next((v for k, v in sh.attrib.items() if k.endswith("id")), "")
                    if rid in rels: smap[rels[rid]] = sh.attrib.get("name","")
            except Exception: pass
        for sp in sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
            sname = smap.get(sp, os.path.basename(sp))
            nums, txts, forms = {}, {}, {}
            try:
                sroot = ET.fromstring(zf.read(sp))
                for c in sroot.iter(f"{{{NS}}}c"):
                    ref = c.attrib.get("r","")
                    r, col = parse_ref(ref)
                    if r is None: continue
                    fe = c.find(f"{{{NS}}}f")
                    if fe is not None and fe.text: forms[(r,col)] = fe.text
                    ve = c.find(f"{{{NS}}}v")
                    if ve is None or ve.text is None: continue
                    raw = ve.text.strip()
                    t = c.attrib.get("t","")
                    if t == "s":
                        try: txts[(r,col)] = sst[int(raw)]
                        except Exception: pass
                    elif t in ("str","inlineStr","b","e"):
                        txts[(r,col)] = raw
                    else:
                        try:
                            fv = float(raw)
                            if math.isfinite(fv): nums[(r,col)] = (fv, raw)
                        except Exception: pass
            except Exception: continue
            sheets.append((sname, nums, txts, forms))
    return meta, sheets

def inspect_paper(hub, pmid, pinfo):
    print("=" * 95)
    print(f"PMID {pmid} ({pinfo.get('year')} {pinfo.get('journal')}) | first={pinfo.get('first')} | last={pinfo.get('last')} (n={pinfo.get('n_au')}) | has_BH={pinfo.get('has_bo_huang')}")
    print(f"  Title: {pinfo.get('title')}")
    if pinfo.get("errata"):
        print(f"  *** PUBMED ERRATA/RETRACTION: {pinfo['errata']}")
    else:
        print(f"  PubMed status: LIVE UNRETRACTED, ZERO ERRATA")

    base = os.path.join(WORK, "xlsx", hub, pmid)
    if not os.path.isdir(base):
        print("  [No dir]")
        return
    files = []
    for dp, _, fns in os.walk(base):
        for fn in fns:
            if fn.lower().endswith((".xlsx", ".xlsm")):
                files.append(os.path.join(dp, fn))
    files.sort()

    for fp in files:
        res = load_xlsx_summary(fp)
        if not res: continue
        meta, sheets = res
        total_f = sum(len(s[3]) for s in sheets)
        bn = os.path.basename(fp)
        # Check strong signatures in each sheet
        wb_notes = []
        for sname, nums, txts, forms in sheets:
            # Build rows & cols non-formula
            rows, cols = defaultdict(list), defaultdict(list)
            for (r,c), (v, raw) in nums.items():
                if (r,c) in forms: continue
                rows[r].append((c, v, raw))
                cols[c].append((r, v, raw))
            for k in rows: rows[k].sort()
            for k in cols: cols[k].sort()

            # A. Exact any_position_midpoint with high precision (>=2 dp)
            mids = []
            for axis, mp in [("row", rows), ("col", cols)]:
                for idx, lst in mp.items():
                    for i in range(len(lst)-2):
                        p0, v0, r0 = lst[i]; p1, v1, r1 = lst[i+1]; p2, v2, r2 = lst[i+2]
                        if p1 != p0+1 or p2 != p1+1: continue
                        if min(dp_count(r0), dp_count(r1), dp_count(r2)) < 2: continue
                        sv = sorted([v0, v1, v2])
                        d1, d2 = sv[1]-sv[0], sv[2]-sv[1]
                        if d1 > 1e-4 and abs(d1-d2) <= 1e-9:
                            if abs(d1 - round(d1,1)) < 1e-9 and abs(sv[0] - round(sv[0],1)) < 1e-9: continue
                            coord = f"R{idx+1}C{p0+1}-C{p2+1}" if axis=="row" else f"C{idx+1}R{p0+1}-R{p2+1}"
                            mids.append((coord, [v0, v1, v2], round(d1, 6), dp_count(r0), dp_count(r1), dp_count(r2)))
            if len(mids) >= 3:
                hdr_ctx = " | ".join(txts.get((0, c), txts.get((1, c), ""))[:18] for c in range(0, 6) if (0,c) in txts or (1,c) in txts)
                wb_notes.append(f"  [MIDPOINT x{len(mids)}] sheet='{sname}' hdr='{hdr_ctx[:70]}'")
                for m in mids[:4]:
                    wb_notes.append(f"     {m[0]}: {m[1]} (delta={m[2]}, dp={m[3:]})")

            # B. SEQ5 keyboard walks (raw string)
            seqs = []
            for (r,c), (v, raw) in nums.items():
                if (r,c) in forms: continue
                dstr = re.sub(r"[^0-9]", "", raw)
                for pat in ("123456","654321","234567","765432","345678","876543","456789","987654","12345","54321","65432","23456","34567","45678","76543","87654"):
                    if pat in dstr:
                        lbl = txts.get((r, 0), txts.get((r, 1), ""))[:20]
                        seqs.append((f"{idx_to_col(c)}{r+1}", raw, pat, lbl))
                        break
            if seqs and (any(len(x[2])==6 for x in seqs) or len(seqs) >= 2):
                wb_notes.append(f"  [SEQ_KB x{len(seqs)}] sheet='{sname}': {seqs[:5]}")

            # C. Exact integer shift tail-lock (>=4 dp)
            col_keys = sorted(cols.keys())
            for ia in range(len(col_keys)):
                ca = col_keys[ia]
                ma = {r: v for r, v, raw in cols[ca] if dp_count(raw) >= 4}
                if len(ma) < 4: continue
                for ib in range(ia+1, min(ia+12, len(col_keys))):
                    cb = col_keys[ib]
                    mb = {r: v for r, v, raw in cols[cb] if dp_count(raw) >= 4}
                    com = sorted(set(ma) & set(mb))
                    if len(com) < 4: continue
                    hits = [(r+1, ma[r], mb[r], round(mb[r]-ma[r], 6)) for r in com if abs(mb[r]-ma[r]) > 1e-6 and abs((mb[r]-ma[r]) - round(mb[r]-ma[r])) < 1e-6]
                    if len(hits) >= 4:
                        wb_notes.append(f"  [SHIFT_TAIL_LOCK n={len(hits)}] sheet='{sname}' {idx_to_col(ca)} vs {idx_to_col(cb)}: {hits[:4]}")
                        break
                if any("SHIFT_TAIL_LOCK" in n for n in wb_notes): break

        if wb_notes:
            print(f"  WB {bn} | <f>={total_f} | meta={meta.get('creator','?')}/{meta.get('lastModifiedBy','?')} ({meta.get('modified','')[:10]})")
            for ln in wb_notes[:12]:
                print(ln)

def main():
    pmids = [p for _, p in TARGETS]
    pmap = pubmed_check(pmids)
    for hub, pmid in TARGETS:
        inspect_paper(hub, pmid, pmap.get(pmid, {}))

if __name__ == "__main__":
    main()
