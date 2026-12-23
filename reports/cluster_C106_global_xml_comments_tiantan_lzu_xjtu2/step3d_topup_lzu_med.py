#!/usr/bin/env python3
"""
Cluster C106 — Step 3D:
1. Build 100% RECURSIVE prior-cluster exclusion index across ALL cluster_C* (excl. C106),
   including reports/*.json, reports/*.csv, verified/hit/manifest/summary files, and download dirs,
   explicitly capturing C50, C78, C87, C88, C89, C102, C111, cohort_sourcedata, cohort_jieqing!
2. Top up C106_A3_LZU_Med_Hospitals_Ring3 (Lanzhou University School of Basic Medical Sciences,
   School of Pharmacy/Stomatology/Public Health, First Hospital of LZU, Second Hospital of LZU)
   to >= 15 strictly non-overlapping unique-PI PRIMARY-LED open-Excel papers,
   for a clean paired comparison against C88's LZU SLS (3/13 = 23.08%)!
3. Run full multimodal forensics (v1.1 excel + raw OOXML + statcheck + ICLAC v14) on all newly added LZU Med/Hosp papers.
"""
import concurrent.futures, hashlib, json, os, re, shutil, sys, time, urllib.parse, urllib.request, zipfile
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

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) C106LZUMed/1.0"}
ICLAC_DB = str(ROOT / "cluster_C46_c8_external_seeds" / "iclac_scanner_ready_v14.json")

def build_recursive_dedup():
    p_dois, p_pmcs, p_pmids = {}, {}, {}
    def radd(d, k, src):
        if k and k not in d: d[k] = src

    for base in sorted(ROOT.glob("cluster_C*")) + [ROOT / "cohort_sourcedata", ROOT / "cohort_jieqing"]:
        if not base.is_dir() or base.name.startswith("cluster_C106"): continue
        cname = base.name
        # 1. All json/csv files up to depth 2 (catches reports/cluster_*_summary.json, verified_*.csv, etc.!)
        for fp in list(base.glob("*.json")) + list(base.glob("*.csv")) + list(base.glob("*/*.json")) + list(base.glob("*/*.csv")):
            if not fp.is_file() or fp.stat().st_size > 25_000_000: continue
            low = fp.name.lower()
            if any(k in low for k in ["manifest", "hit", "verified", "summary", "audit", "forensic", "statcheck", "7engine", "final", "clean", "finding", "registry"]):
                txt = fp.read_text("utf-8", errors="ignore")
                for mm in re.findall(r"10\.\d{4,9}/[^\s,;\"'<>}\]]+", txt): radd(p_dois, mm.lower().rstrip(".)]"), cname)
                for mm in re.findall(r"PMC\d{5,}", txt, re.I): radd(p_pmcs, mm.upper(), cname)
                for mm in re.findall(r'"pmid"\s*:\s*"?([234]\d{7})"?|PMID[_:\s]+([234]\d{7})|\b([234]\d{7})\b', txt):
                    pid = mm[0] or mm[1] or mm[2]
                    if pid: radd(p_pmids, pid, cname)
        # 2. Physical download dir names (depth 1-3)
        for sub in ("harvest", "papers", "downloads", "xlsx", "source_data", "excel", "excel_corpus", "workbooks", "data", "ring1_xlsx", "ring23_xlsx", "harvested_xlsx", "wave1", "wave2", "wave3"):
            sd = base / sub
            if not sd.exists(): continue
            for p in sd.rglob("*"):
                s = p.name
                for mm in re.findall(r"PMC\d{5,}", s, re.I): radd(p_pmcs, mm.upper(), cname)
                for mm in re.findall(r"(?:^|[^0-9])([234]\d{7})(?:[^0-9]|$)", s): radd(p_pmids, mm, cname)
                for mm in re.findall(r"10\.\d{4,9}[/_][^\s,;\"'<>}\]]+", s):
                    nd = re.sub(r"^(10\.\d{4,9})_", r"\1/", mm).lower().rstrip(".)]_")
                    nd = re.split(r"__|\.(?:xlsx|pdf|xml|zip)$", nd)[0]
                    radd(p_dois, nd, cname)
    for x in ["PMC10950862", "PMC13845060", "PMC8185077", "PMC11929859", "PMC13737150", "PMC12804980", "PMC12102147", "PMC10966064"]:
        radd(p_pmcs, x, "EXPLICIT_EXCL")
    return p_dois, p_pmcs, p_pmids

def http_get(url, timeout=18, max_bytes=45*1024*1024):
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                cl = r.headers.get("Content-Length")
                if cl and cl.isdigit() and int(cl) > max_bytes: return None, "TOO_LARGE"
                d = r.read(max_bytes + 1)
                if len(d) > max_bytes: return None, "TOO_LARGE"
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

def harvest_lzu_med(p):
    pid = p["pmcid"] if p["pmcid"] else f"PMID_{p['pmid']}"
    pdir = HARVEST / "C106_A3_LZU_Med_Ring3" / pid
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
        dst = pdir / f"lzumed_{bn}"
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
        "hub": "C106_A3_LZU_Med_Ring3", "arm": "Arm3_Ring3",
        "pmid": p["pmid"], "pmcid": pmcid, "doi": doi, "year": p["year"],
        "journal": p["journal"], "title": p["title"], "last_author": p["last_author"],
        "last_aff": p["last_aff"], "leadership": "LZU_MedHosp_Primary_Led",
        "subunit": p["subunit"], "xml_path": xml_path, "xlsx_files": uniq,
        "xls_raw_files": raw_xls, "archives_unpacked": archs,
        "status": "OPEN_EXCEL_HARVESTED" if uniq else ("OA_XML_ONLY" if xml_path else "NO_ESM"),
    }

def main():
    t0 = time.time()
    p_dois, p_pmcs, p_pmids = build_recursive_dedup()
    (OUT / "prior_dedup_recursive.json").write_text(json.dumps({
        "n_dois": len(p_dois), "n_pmcs": len(p_pmcs), "n_pmids": len(p_pmids),
        "dois": list(p_dois.keys()), "pmcs": list(p_pmcs.keys()), "pmids": list(p_pmids.keys()),
    }), encoding="utf-8")
    print(f"[RECURSIVE DEDUP] {len(p_dois)} DOIs, {len(p_pmcs)} PMCs, {len(p_pmids)} PMIDs (incl. reports/ of C50, C88, C89, C102, C111!)", flush=True)

    # Verify our current verified C106 hits have 0.0% overlap!
    for chk_pmc, chk_doi, lbl in [
        ("PMC13820733", "10.1038/s42003-026-10552-x", "Zhiping Wang LZU 2nd Hosp"),
        ("PMC11579381", "10.1038/s42003-024-07196-0", "Xuewen Kang LZU 2nd Hosp"),
        ("PMC11822037", "10.1038/s41467-025-56857-z", "Rikard Holmdahl XJTU2 Primary"),
        ("PMC10786880", "10.1038/s41467-024-44779-1", "Huashan Liu XJTU2 Ext"),
        ("PMC11785528", "10.1038/s41590-024-02042-1", "Gianpietro Dotti XJTU2 Ext"),
        ("PMC11848607", "10.1002/advs.202401127", "Zongfang Li XJTU2 Primary ICLAC"),
    ]:
        hit_src = p_dois.get(chk_doi) or p_pmcs.get(chk_pmc)
        print(f"  [HIT DEDUP CHECK] {chk_pmc} ({lbl}): {'OVERLAP -> '+hit_src if hit_src else '0% OVERLAP (CLEAN NEW!)'}", flush=True)

    # Existing LZU Med/Hosp PIs already audited in C106
    manifest = json.loads((OUT / "harvest_manifest.json").read_text("utf-8"))
    existing_ids = set()
    existing_pis = set()
    for p in manifest["papers"]:
        if p["hub"] == "C106_A3_LZU_Ring3":
            existing_ids.add(str(p["pmid"]))
            if p.get("doi"): existing_ids.add(p["doi"].lower())
            if p.get("pmcid"): existing_ids.add(p["pmcid"].upper())
            if p.get("xlsx_files"):
                la = (p.get("last_author") or "").strip().lower()
                if la: existing_pis.add(la)

    broad_jrn = (
        '("Nat Commun"[TA] OR "Commun Biol"[TA] OR "Commun Med"[TA] OR "Cell Death Dis"[TA] OR "Cell Death Discov"[TA] '
        'OR "Signal Transduct Target Ther"[TA] OR "Exp Mol Med"[TA] OR "Bone Res"[TA] OR "Cell Discov"[TA] '
        'OR "Adv Sci (Weinh)"[TA] OR "Sci Adv"[TA] OR "BMC Med"[TA] OR "BMC Biol"[TA] OR "BMC Cancer"[TA] '
        'OR "J Transl Med"[TA] OR "J Exp Clin Cancer Res"[TA] OR "Mol Cancer"[TA] OR "J Hematol Oncol"[TA] '
        'OR "Theranostics"[TA] OR "J Nanobiotechnology"[TA] OR "Int J Biol Sci"[TA] OR "Cell Rep"[TA] '
        'OR "Cell Rep Med"[TA] OR "iScience"[TA] OR "PLoS Biol"[TA] OR "PLoS Pathog"[TA] OR "Elife"[TA] '
        'OR "EBioMedicine"[TA] OR "NPJ Precis Oncol"[TA] OR "Acta Pharm Sin B"[TA] OR "Redox Biol"[TA] OR "Bioact Mater"[TA] '
        'OR "Mol Ther"[TA] OR "Genome Med"[TA] OR "Nat Med"[TA] OR "Nat Metab"[TA] OR "Nat Cancer"[TA])'
    )
    q = (
        '("First Hospital of Lanzhou University"[AD] OR "First Affiliated Hospital of Lanzhou University"[AD] '
        'OR "Second Hospital of Lanzhou University"[AD] OR "Lanzhou University Second Hospital"[AD] '
        'OR "Second Affiliated Hospital of Lanzhou University"[AD] '
        'OR "School of Basic Medical Sciences, Lanzhou University"[AD] '
        'OR "School of Pharmacy, Lanzhou University"[AD] '
        'OR "School of Public Health, Lanzhou University"[AD] '
        'OR "School of Stomatology, Lanzhou University"[AD] '
        'OR ("Lanzhou University"[AD] AND ("Basic Medical"[AD] OR "Hospital"[AD] OR "Pharmacy"[AD] OR "Stomatology"[AD]))) '
        f'AND {broad_jrn} AND 2019:2026[DP] NOT ("Retracted Publication"[PT] OR "Published Erratum"[PT])'
    )
    pmids, cnt = s2.esearch_pmids(q, retmax=300)
    print(f"\n[LZU MED/HOSP TOPUP] PubMed matched {cnt} papers (fetched {len(pmids)})", flush=True)
    arts = s2.efetch_articles(pmids)

    cands = []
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
        if "lanzhou" not in la_aff: continue
        # Must be LZU Basic Medical / Pharmacy / Stomatology / Public Health / 1st or 2nd Hospital (NOT SLS, NOT Ecology, NOT Veterinary!)
        if any(bad in la_aff for bad in ["veterinary", "animal disease", "life science", "ecology", "grassland", "pastoral"]):
            continue
        if not any(good in la_aff for good in ["hospital", "basic medical", "medical sciences", "pharmacy", "pharmaceut", "stomatology", "public health", "nursing", "clinical", "medicine"]):
            continue
        sub = "LZU_1st_or_2nd_Hospital" if "hospital" in la_aff else ("LZU_Pharmacy" if "pharmac" in la_aff else "LZU_Basic_Med_or_PH")
        seen_pi.add(la)
        cands.append({
            "pmid": a["pmid"], "pmcid": a["pmcid"], "doi": a["doi"], "year": a["year"],
            "journal": a["journal"], "title": a["title"], "last_author": a["last_author"],
            "last_aff": a["last_aff"][:220], "subunit": sub,
        })

    print(f"[LZU MED/HOSP TOPUP] Strictly non-overlapping unique-PI PRIMARY LZU Med/Hosp candidates: {len(cands)}", flush=True)
    to_probe = cands[:40]
    new_res = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for r in ex.map(harvest_lzu_med, to_probe):
            new_res.append(r)

    xl_new = [r for r in new_res if r["xlsx_files"]]
    print(f"[LZU MED/HOSP TOPUP] Harvested {len(xl_new)} BRAND-NEW unique-PI PRIMARY LZU Med/Hosp open-Excel papers!", flush=True)

    scanner = cell_line_scanner.ICLACScanner(ICLAC_DB)
    new_audited = []
    for r in new_res:
        if not r["xlsx_files"] and not r["xml_path"]: continue
        au = s4.audit_one_paper(r)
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
            print(f"  [LZU_MED CAND] {r['pmcid'] or r['pmid']} ({r['subunit']}, {r['year']} {r['journal']}, last={r['last_author']}): v11={len(au['v11_excel_findings'])} raw={len(au['raw_ooxml_findings'])} stat={len(au['statcheck_findings'])} iclac={len(au['iclac_findings'])}", flush=True)

    (OUT / "lzu_med_topup_results.json").write_text(json.dumps({
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "harvested": new_res,
        "audited": new_audited,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== LZU MED/HOSP TOPUP COMPLETE in {time.time()-t0:.1f}s ===", flush=True)

if __name__ == "__main__":
    main()
