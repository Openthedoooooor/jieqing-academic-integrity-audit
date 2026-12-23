#!/usr/bin/env python3
"""
Cluster C106 — Step 3C:
Top up C106_A3_XJTU2_Ring3 (Second Affiliated Hospital of Xi'an Jiaotong University)
with strictly 0%-overlap unique-PI open-Excel papers (checked against prior_dedup_ultra.json:
29,982 DOIs / 19,556 PMCs / 30,248 PMIDs across ALL C1-C111 + cohorts!)
so XJTU2_Ring3 achieves n >= 15 strictly non-overlapping unique-PI open-Excel papers
(prioritizing XJTU2_Primary_Led papers first!), and run full multimodal forensics on the newly added papers.
"""
import concurrent.futures, hashlib, json, os, re, shutil, signal, sys, time, urllib.parse, urllib.request, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C106_global_xml_comments_tiantan_lzu_xjtu2"
HARVEST = OUT / "harvest"
sys.path.insert(0, str(OUT))
sys.path.insert(0, str(ROOT / "vector_excel"))
sys.path.insert(0, str(ROOT / "cluster_C46_c8_external_seeds" / "scripts"))

import step2_discover_arm2_arm3_c106 as s2
import step4_forensics_c106 as s4
import stat_forensics, cell_line_scanner, openpyxl, xlrd

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) C106Topup/1.0"}
ICLAC_DB = str(ROOT / "cluster_C46_c8_external_seeds" / "iclac_scanner_ready_v14.json")

def http_get(url, timeout=18, max_bytes=45*1024*1024):
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                cl = r.headers.get("Content-Length")
                if cl and cl.isdigit() and int(cl) > max_bytes:
                    return None, "TOO_LARGE"
                d = r.read(max_bytes + 1)
                if len(d) > max_bytes:
                    return None, "TOO_LARGE"
                return d, "OK"
        except urllib.error.HTTPError as e:
            if e.code in (400, 401, 403, 404, 410, 451): return None, f"HTTP_{e.code}"
            time.sleep(0.8)
        except Exception:
            time.sleep(0.8)
    return None, "ERR"

def conv_xls(xls_path: Path, out_dir: Path):
    out_path = out_dir / f"xlsconv_{xls_path.stem}.xlsx"
    try:
        book = xlrd.open_workbook(str(xls_path), formatting_info=False)
        wb = openpyxl.Workbook(); wb.remove(wb.active)
        for sh in book.sheets():
            sn = re.sub(r"[\[\]:*?/\\]", "_", sh.name)[:31] or "Sheet"
            base = sn; k = 1
            while sn in wb.sheetnames: sn = f"{base[:28]}_{k}"; k += 1
            ws = wb.create_sheet(title=sn)
            for r in range(sh.nrows):
                rv = sh.row_values(r)
                if any(v != "" and v is not None for v in rv): ws.append(rv)
        wb.save(str(out_path))
        return out_path
    except Exception:
        return None

def harvest_candidate(p):
    pid = p["pmcid"] if p["pmcid"] else f"PMID_{p['pmid']}"
    pdir = HARVEST / "C106_A3_XJTU2_Ring3" / pid
    pdir.mkdir(parents=True, exist_ok=True)
    pmcid = p["pmcid"]; doi = p["doi"]
    xml_path = None
    if pmcid:
        xp = pdir / f"{pmcid}.xml"
        if xp.exists() and xp.stat().st_size > 1000:
            xml_path = str(xp)
        else:
            for b in ("oa_comm", "oa_noncomm", "oa_other"):
                d, st = http_get(f"https://pmc-oa-opendata.s3.amazonaws.com/{b}/xml/all/{pmcid}.xml", timeout=15)
                if st == "OK" and d and b"<article" in d[:2000]:
                    xp.write_bytes(d); xml_path = str(xp); break
    urls = []
    if doi.startswith("10.1038/"):
        hb, st = http_get(f"https://www.nature.com/articles/{doi.split('/',1)[1]}", timeout=15, max_bytes=8*1024*1024)
        if st == "OK" and hb:
            html = hb.decode("utf-8", "ignore")
            urls.extend(re.findall(r'https?://static-content\.springer\.com/esm/[^"\'\s<>]+?\.(?:xlsx|xlsm|xls|zip)', html, re.I))
    elif doi.startswith(("10.1186/", "10.1007/")):
        hb, st = http_get(f"https://doi.org/{doi}", timeout=15, max_bytes=8*1024*1024)
        if st == "OK" and hb:
            html = hb.decode("utf-8", "ignore")
            urls.extend(re.findall(r'https?://static-content\.springer\.com/esm/[^"\'\s<>]+?\.(?:xlsx|xlsm|xls|zip)', html, re.I))
    if pmcid and not urls:
        urls.append(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles")

    found_xl, raw_xls, archs = [], [], []
    seen_u = set()
    for idx, u in enumerate(urls[:12]):
        if u in seen_u: continue
        seen_u.add(u)
        is_epmc = "europepmc/webservices/rest" in u
        bn = f"epmc_{pmcid}_supp.zip" if is_epmc else os.path.basename(urllib.parse.urlparse(u).path)
        bn = re.sub(r"[^\w.\-()]+", "_", bn) or f"f_{idx}.bin"
        ext = os.path.splitext(bn)[1].lower()
        dst = pdir / f"topup_{bn}"
        d, st = http_get(u, timeout=25, max_bytes=45*1024*1024)
        if st != "OK" or not d or len(d) < 200 or d[:16].lstrip().startswith((b"<!DOC", b"<html", b"<HTML", b"<?xml")):
            continue
        dst.write_bytes(d)
        if ext in (".xlsx", ".xlsm"):
            found_xl.append(str(dst))
        elif ext == ".xls":
            raw_xls.append(str(dst))
            c = conv_xls(dst, pdir)
            if c: found_xl.append(str(c))
        elif ext == ".zip" or is_epmc:
            archs.append(str(dst))
            udir = pdir / f"unpacked_{idx}"
            udir.mkdir(exist_ok=True)
            try:
                with zipfile.ZipFile(str(dst), "r") as zf:
                    for info in zf.infolist():
                        if info.is_dir(): continue
                        b2 = os.path.basename(info.filename)
                        if not b2 or b2.startswith("~$") or "__MACOSX" in info.filename: continue
                        low = b2.lower()
                        if low.endswith((".xlsx", ".xlsm", ".xls")):
                            o2 = udir / f"zip_{re.sub(r'[^\\w.\\-()]+','_',b2)}"
                            with zf.open(info) as src, open(o2, "wb") as f2: shutil.copyfileobj(src, f2)
                            if low.endswith(".xls"):
                                raw_xls.append(str(o2))
                                c2 = conv_xls(o2, udir)
                                if c2: found_xl.append(str(c2))
                            else:
                                found_xl.append(str(o2))
            except Exception:
                pass
    uniq, seen_h = [], set()
    for fp in sorted(set(found_xl)):
        try:
            with zipfile.ZipFile(fp, "r") as zchk:
                if not any(n.startswith("xl/") for n in zchk.namelist()): continue
            h = hashlib.sha256(Path(fp).read_bytes()).hexdigest()[:16]
            if h not in seen_h: seen_h.add(h); uniq.append(fp)
        except Exception:
            pass
    return {
        "hub": "C106_A3_XJTU2_Ring3", "arm": "Arm3_Ring3",
        "pmid": p["pmid"], "pmcid": pmcid, "doi": doi, "year": p["year"],
        "journal": p["journal"], "title": p["title"], "last_author": p["last_author"],
        "leadership": p["leadership"], "subunit": "XJTU_2nd_Hospital",
        "xml_path": xml_path, "xlsx_files": uniq, "xls_raw_files": raw_xls,
        "archives_unpacked": archs, "candidate_links_found": len(urls),
        "status": "OPEN_EXCEL_HARVESTED" if uniq else ("OA_XML_ONLY" if xml_path else "NO_ESM"),
    }

def main():
    t0 = time.time()
    ultra = json.loads((OUT / "prior_dedup_ultra.json").read_text("utf-8"))
    p_dois, p_pmcs, p_pmids = set(ultra["dois"]), set(ultra["pmcs"]), set(ultra["pmids"])

    manifest = json.loads((OUT / "harvest_manifest.json").read_text("utf-8"))
    # Collect existing strictly non-overlapping XJTU2 open-Excel papers & their PIs
    existing_ids = set()
    existing_pis = set()
    cur_xjtu2_xl = 0
    for p in manifest["papers"]:
        if p["hub"] != "C106_A3_XJTU2_Ring3": continue
        existing_ids.add(str(p["pmid"]))
        if p.get("doi"): existing_ids.add(p["doi"].lower())
        if p.get("pmcid"): existing_ids.add(p["pmcid"].upper())
        d = (p.get("doi") or "").lower(); pmc = (p.get("pmcid") or "").upper(); pm = str(p.get("pmid") or "")
        if d in p_dois or pmc in p_pmcs or pm in p_pmids:
            continue
        if p.get("xlsx_files"):
            cur_xjtu2_xl += 1
            la = (p.get("last_author") or "").strip().lower()
            if la: existing_pis.add(la)
    print(f"[TOPUP] Current strictly non-overlapping XJTU2 open-Excel papers: {cur_xjtu2_xl} (PIs={len(existing_pis)})", flush=True)

    # Query PubMed 2018-2026 across broad OA Excel-rich journals for XJTU 2nd Affiliated Hospital!
    broad_jrn = (
        '("BMC Med"[TA] OR "BMC Biol"[TA] OR "BMC Cancer"[TA] OR "BMC Genomics"[TA] OR "Genome Med"[TA] OR "Genome Biol"[TA] '
        'OR "J Transl Med"[TA] OR "J Exp Clin Cancer Res"[TA] OR "Mol Cancer"[TA] OR "J Hematol Oncol"[TA] '
        'OR "J Nanobiotechnology"[TA] OR "Int J Biol Sci"[TA] OR "Mil Med Res"[TA] OR "Theranostics"[TA] '
        'OR "PLoS Biol"[TA] OR "PLoS Pathog"[TA] OR "PLoS Genet"[TA] OR "PLoS Comput Biol"[TA] OR "PLoS Med"[TA] '
        'OR "Elife"[TA] OR "Cell Rep"[TA] OR "Cell Rep Med"[TA] OR "iScience"[TA] OR "Adv Sci (Weinh)"[TA] '
        'OR "Sci Adv"[TA] OR "Nat Commun"[TA] OR "Commun Biol"[TA] OR "Commun Med"[TA] OR "Cell Death Dis"[TA] '
        'OR "Cell Death Discov"[TA] OR "Signal Transduct Target Ther"[TA] OR "NPJ Precis Oncol"[TA] OR "Sci Rep"[TA] '
        'OR "Mol Ther"[TA] OR "Redox Biol"[TA] OR "Bioact Mater"[TA] OR "Acta Pharm Sin B"[TA])'
    )
    q = (
        '("Second Affiliated Hospital of Xi\'an Jiaotong University"[AD] '
        'OR "2nd Affiliated Hospital of Xi\'an Jiaotong University"[AD] '
        'OR "Second Affiliated Hospital, Xi\'an Jiaotong University"[AD] '
        'OR "Second Affiliated Hospital of Xian Jiaotong University"[AD]) '
        f'AND {broad_jrn} AND 2018:2026[DP] NOT ("Retracted Publication"[PT] OR "Published Erratum"[PT])'
    )
    pmids, cnt = s2.esearch_pmids(q, retmax=350)
    print(f"[TOPUP] PubMed query matched {cnt} papers (fetched {len(pmids)})", flush=True)
    arts = s2.efetch_articles(pmids)

    prim_cands, ext_cands = [], []
    seen_pi = set(existing_pis)
    for a in arts:
        is_ret, is_err = s2.is_retracted_or_erratum(a["ptypes"])
        if is_ret or is_err: continue
        if a["pmid"] in p_pmids or a["pmid"] in existing_ids: continue
        if a["doi"] and (a["doi"] in p_dois or a["doi"] in existing_ids): continue
        if a["pmcid"] and (a["pmcid"] in p_pmcs or a["pmcid"] in existing_ids): continue
        if not a["pmcid"] and not a["doi"].startswith(("10.1038/", "10.1186/")): continue
        la = (a["last_author"] or "").strip().lower()
        if not la or la in seen_pi: continue
        la_aff = (a["last_aff"] or "").lower()
        is_prim = ("second affiliated hospital" in la_aff or "second hospital" in la_aff or "2nd affiliated hospital" in la_aff) and ("jiaotong" in la_aff or "xi'an" in la_aff or "xian" in la_aff)
        rec = {
            "pmid": a["pmid"], "pmcid": a["pmcid"], "doi": a["doi"], "year": a["year"],
            "journal": a["journal"], "title": a["title"], "last_author": a["last_author"],
            "leadership": "XJTU2_Primary_Led" if is_prim else "External_Led_CoAuthor",
        }
        seen_pi.add(la)
        if is_prim: prim_cands.append(rec)
        else: ext_cands.append(rec)

    print(f"[TOPUP] Strictly non-overlapping unique-PI candidates: Primary={len(prim_cands)}, External={len(ext_cands)}", flush=True)
    # Probe up to 45 Primary first + 10 External to easily pass n >= 15 (and boost Primary >= 12+!)
    to_probe = prim_cands[:45] + ext_cands[:10]
    new_res = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for r in ex.map(harvest_candidate, to_probe):
            new_res.append(r)

    xl_new = [r for r in new_res if r["xlsx_files"]]
    prim_new = [r for r in xl_new if r["leadership"] == "XJTU2_Primary_Led"]
    print(f"[TOPUP] Harvested {len(xl_new)} BRAND-NEW non-overlap XJTU2 open-Excel papers (Primary={len(prim_new)}, External={len(xl_new)-len(prim_new)})!", flush=True)

    # Audit newly harvested papers immediately (v1.1 excel + raw OOXML + statcheck + ICLAC)!
    scanner = cell_line_scanner.ICLACScanner(ICLAC_DB)
    new_audited = []
    for r in new_res:
        if not r["xlsx_files"] and not r["xml_path"]: continue
        au = s4.audit_one_paper(r)
        # proper statcheck & ICLAC
        if r["xml_path"] and os.path.exists(r["xml_path"]):
            body, _ = s4.extract_body_text_from_jats(r["xml_path"])
            if body:
                sc = stat_forensics.run_statcheck(body)
                au["statcheck_findings"] = [x for x in sc if x.get("decision_error") or (x.get("inconsistent") and not x.get("consistent", True))]
                ih = scanner.scan_text(body, source_file=os.path.basename(r["xml_path"]))
                au["iclac_findings"] = [
                    {"name": h.canonical_name, "matched": h.matched_text, "id": h.registration_id, "tier": h.tier, "contam": h.contaminating_cell_line, "cnt": h.occurrence_count, "snips": h.context_snippets[:2]}
                    for h in ih if not h.disclosed_by_author and h.has_cell_context and h.tier in ("L1", "L2")
                ]
        new_audited.append(au)
        if au["v11_excel_findings"] or au["raw_ooxml_findings"] or au["statcheck_findings"] or au["iclac_findings"]:
            print(f"  [TOPUP CAND] {r['pmcid'] or r['pmid']} ({r['leadership']}, {r['year']} {r['journal']}, last={r['last_author']}): v11={len(au['v11_excel_findings'])} raw={len(au['raw_ooxml_findings'])} stat={len(au['statcheck_findings'])} iclac={len(au['iclac_findings'])}", flush=True)

    (OUT / "xjtu2_topup_results.json").write_text(json.dumps({
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "harvested": new_res,
        "audited": new_audited,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== XJTU2 TOPUP COMPLETE in {time.time()-t0:.1f}s | New XJTU2 total non-overlap Excel = {cur_xjtu2_xl + len(xl_new)} ===", flush=True)

if __name__ == "__main__":
    main()
