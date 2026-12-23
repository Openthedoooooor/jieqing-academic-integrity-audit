#!/usr/bin/env python3
"""
Cluster C139 Step 2b (Resume-Safe Top-Up — ZERO Re-Downloading!):
  1. Top up C139_Arm2_BeijingChaoyang (12 -> 15 distinct senior clinical PIs) and
     C139_Arm2_BeijingTongren (11 -> 15 distinct senior clinical PIs) via broader
     PubMed OA ("pubmed pmc"[sb]) + EuropePMC supplementaryFiles API!
  2. Also check EuropePMC supplementaryFiles for already-enumerated PMC papers in
     C139_Arm1_ZZU_Qin_CEMPS_JiangGu (P0 Clinical) & C139_Arm1_CPU_XiaojunXu
     that had non-Nature/Springer DOIs so we don't miss clinical Excel supplements!
  3. Strictly enforce 0% overlap against prior_excluded_c1_c138.json + existing C139!
"""
import json
import re
import shutil
import subprocess
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C139_c114r1_chaoyang_tongren_ncu1")
PRIOR = json.loads((OUT_DIR / "prior_excluded_c1_c138.json").read_text(encoding="utf-8"))
S1 = json.loads((OUT_DIR / "step1_c139_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c139_harvest_manifest.json").read_text(encoding="utf-8"))

PRIOR_PMIDS = set(PRIOR["pmids"])
PRIOR_DOIS = set(x.lower().strip() for x in PRIOR["dois"] if x)
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_ROOT = OUT_DIR / "pmc_xml_cache"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
SPREAD_EXTS = (".xlsx", ".xlsm", ".xls")

def esearch(term, retmax=400):
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode({
        "db": "pubmed", "term": term, "retmax": retmax, "retmode": "json", "sort": "pub+date"
    })
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data["esearchresult"]["idlist"], int(data["esearchresult"]["count"])
        except Exception:
            time.sleep(1.2)
    return [], 0

def efetch_batch(pmids):
    papers = []
    for i in range(0, len(pmids), 100):
        chunk = pmids[i:i+100]
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        body = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"}).encode()
        xml_bytes = None
        for _ in range(3):
            try:
                req = urllib.request.Request(url, data=body, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    xml_bytes = resp.read()
                    break
            except Exception:
                time.sleep(1.2)
        if not xml_bytes:
            continue
        root = ET.fromstring(xml_bytes)
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
            yr = (art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate") or "")[:4]
            doi, pmcid = "", ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi": doi = (aid.text or "").strip()
                elif t == "pmc": pmcid = (aid.text or "").strip()
            ptypes = [pt.text or "" for pt in art.findall(".//PublicationTypeList/PublicationType")]
            is_rev = any(x in ptypes for x in ("Review", "Systematic Review", "Meta-Analysis", "Editorial", "Comment", "Letter", "News", "Published Erratum", "Retraction of Publication", "Retracted Publication"))
            is_not = any(x in ptypes for x in ("Published Erratum", "Retraction of Publication", "Expression of Concern"))
            err_in, ret_in = [], []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                ref_pm = (cc.findtext("PMID") or "").strip()
                if rt == "ErratumIn" and ref_pm: err_in.append(ref_pm)
                elif rt == "RetractionIn" and ref_pm: ret_in.append(ref_pm)
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                if not ln: continue
                affs = ["".join(af.itertext()).strip() for af in au.findall(".//AffiliationInfo/Affiliation")]
                authors.append({"full_name": f"{fn} {ln}".strip(), "last_name": ln, "fore_name": fn, "affiliations": affs})
            abs_txt = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))
            geo_sra = sorted(set(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|PXD\d{6}|PRJCA\d{6}|CRA\d{6})\b", abs_txt)))
            papers.append({
                "pmid": pmid, "doi": doi, "pmcid": pmcid, "year": yr, "journal_iso": journal,
                "title": title, "is_review": is_rev, "is_notice": is_not, "ptypes": ptypes,
                "errata_in": err_in, "retraction_in": ret_in, "authors": authors, "geo_sra": geo_sra,
            })
        time.sleep(0.3)
    return papers

def norm_pi(name):
    return re.sub(r"[^a-z]", "", name.lower())

def is_valid_spreadsheet(fp: Path):
    if not fp.is_file() or fp.stat().st_size < 2000:
        return False
    suf = fp.suffix.lower()
    if suf in (".xlsx", ".xlsm"):
        return zipfile.is_zipfile(fp)
    if suf == ".xls":
        return fp.read_bytes()[:4] == b"\xd0\xcf\x11\xe0"
    return False

def curl_text(url, timeout=18):
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, url], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""

def curl_download(url, dest: Path, timeout=45):
    tmp = dest.with_suffix(dest.suffix + ".part")
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, "-o", str(tmp), url], capture_output=True)
    if r.returncode == 0 and tmp.exists() and tmp.stat().st_size > 2000:
        head = tmp.read_bytes()[:256]
        if head.lstrip().startswith((b"<!DOCTYPE", b"<html", b"<HTML", b"<?xml")):
            tmp.unlink(missing_ok=True)
            return False
        tmp.rename(dest)
        return True
    tmp.unlink(missing_ok=True)
    return False

def harvest_via_epmc_or_doi(p):
    """Try DOI Springer/Nature/BMC/eLife/PLOS first, then EuropePMC supplementaryFiles ZIP!"""
    hub = p["hub"]
    pmid = p["pmid"]
    pmcid = (p.get("pmcid") or "").strip()
    doi = (p.get("doi") or "").strip()
    pdir = XLSX_ROOT / f"{hub}_{pmid}"
    if pdir.exists():
        existing = sorted([f for f in pdir.glob("*") if is_valid_spreadsheet(f)])
        if existing:
            return {"pmid": pmid, "hub": hub, "files": [str(f) for f in existing], "archives": 0}

    urls = []
    if doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
        html = curl_text(f"https://doi.org/{doi}", timeout=16)
        if html:
            if re.search(r"Retraction Note|This article has been retracted|RETRACTED ARTICLE", html, re.I):
                return {"pmid": pmid, "hub": hub, "files": [], "archives": 0, "retracted": True}
            urls.extend(re.findall(r'https?://(?:static-content\.springer\.com/esm|media\.springernature\.com)/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip)', html, re.I))

    pdir.mkdir(parents=True, exist_ok=True)
    archives = 0
    if urls:
        seen = set()
        for idx, u in enumerate(urls[:12]):
            u = u.replace("&amp;", "&")
            if u in seen: continue
            seen.add(u)
            bn = re.sub(r"[^A-Za-z0-9._-]+", "_", u.split("?")[0].split("/")[-1]) or f"supp_{idx}.xlsx"
            dest = pdir / bn
            if curl_download(u, dest, timeout=35) and dest.suffix.lower() == ".zip":
                try:
                    with zipfile.ZipFile(dest) as zf:
                        for zi in zf.infolist():
                            zbn = Path(zi.filename).name
                            if zbn and not zbn.startswith(".") and "__MACOSX" not in zi.filename and Path(zbn).suffix.lower() in SPREAD_EXTS and zi.file_size < 100*1024*1024:
                                (pdir / zbn).write_bytes(zf.read(zi))
                    archives += 1
                except Exception:
                    pass

    valid = sorted([f for f in pdir.glob("*") if is_valid_spreadsheet(f)])

    # Fallback: EuropePMC supplementaryFiles ZIP (covers Wiley/AdvSci, CellPress, Frontiers, MDPI, Oxford, etc.!)
    if not valid and pmcid:
        zdest = pdir / f"{pmcid}_epmc_supp.zip"
        epmc_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
        if curl_download(epmc_url, zdest, timeout=45):
            if zipfile.is_zipfile(zdest):
                try:
                    with zipfile.ZipFile(zdest) as zf:
                        extracted_any = False
                        for zi in zf.infolist():
                            zbn = Path(zi.filename).name
                            if not zbn or zbn.startswith(".") or "__MACOSX" in zi.filename:
                                continue
                            if Path(zbn).suffix.lower() in SPREAD_EXTS and 2000 < zi.file_size < 100*1024*1024:
                                (pdir / zbn).write_bytes(zf.read(zi))
                                extracted_any = True
                            elif Path(zbn).suffix.lower() == ".zip" and zi.file_size < 100*1024*1024:
                                inner = pdir / f"_in_{zbn}"
                                inner.write_bytes(zf.read(zi))
                                if zipfile.is_zipfile(inner):
                                    with zipfile.ZipFile(inner) as zf2:
                                        for zi2 in zf2.infolist():
                                            zbn2 = Path(zi2.filename).name
                                            if zbn2 and not zbn2.startswith(".") and Path(zbn2).suffix.lower() in SPREAD_EXTS and 2000 < zi2.file_size < 100*1024*1024:
                                                (pdir / zbn2).write_bytes(zf2.read(zi2))
                                                extracted_any = True
                                inner.unlink(missing_ok=True)
                        if extracted_any:
                            archives += 1
                except Exception:
                    pass
            zdest.unlink(missing_ok=True)
        valid = sorted([f for f in pdir.glob("*") if is_valid_spreadsheet(f)])

    # Clean non-spreadsheets
    for f in list(pdir.glob("*")):
        if f.is_file() and f not in valid:
            f.unlink(missing_ok=True)
    if not valid:
        shutil.rmtree(pdir, ignore_errors=True)
        return {"pmid": pmid, "hub": hub, "files": [], "archives": archives}

    return {"pmid": pmid, "hub": hub, "files": [str(f) for f in valid], "archives": archives}

def harvest_pmc_xml(p):
    pmcid = (p.get("pmcid") or "").strip()
    if not pmcid:
        return None
    dest = XML_ROOT / f"{pmcid}.xml"
    if dest.exists() and dest.stat().st_size > 2000:
        return (p["pmid"], p["hub"], pmcid, str(dest))
    txt = curl_text(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=20)
    if txt and len(txt) > 3000 and ("<article" in txt or "<pmc-articleset" in txt):
        dest.write_text(txt, encoding="utf-8")
        return (p["pmid"], p["hub"], pmcid, str(dest))
    return None

def main():
    t0 = time.time()
    final_disk = S2["final_disk_by_pmid"]
    pmc_xmls = S2["pmc_xmls"]
    omics_map = S2["omics_discovered_by_pmid"]
    used_pmids = set(PRIOR_PMIDS) | set(final_disk.keys()) | set(p["pmid"] for pl in S1["hub_papers"].values() for p in pl)
    used_dois = set(PRIOR_DOIS) | set((p.get("doi") or "").lower().strip() for pl in S1["hub_papers"].values() for p in pl if p.get("doi"))

    # 1. Top up Chaoyang (12->15) and Tongren (11->15) using broad "pubmed pmc"[sb] OA query!
    TOPUP_SPECS = [
        ("C139_Arm2_BeijingChaoyang", 15,
         '("Beijing Chaoyang Hospital"[ad] OR "Beijing Chao-Yang Hospital"[ad] OR "Chaoyang Hospital, Capital Medical University"[ad]) AND "pubmed pmc"[sb] AND 2021:2026[dp] NOT "Review"[pt]',
         ("chaoyang hospital", "chao-yang hospital"),
         ("tiantan", "xuanwu", "friendship hospital", "anzhen")),
        ("C139_Arm2_BeijingTongren", 15,
         '("Beijing Tongren Hospital"[ad] OR "Beijing Tong Ren Hospital"[ad] OR "Tongren Hospital, Capital Medical University"[ad]) AND "pubmed pmc"[sb] AND 2021:2026[dp] NOT "Review"[pt]',
         ("tongren hospital", "tong ren hospital"),
         ("tiantan", "xuanwu", "friendship hospital", "anzhen", "shanghai tongren")),
    ]

    added_papers_for_xml = []
    for hub, target_n, query, inc_kws, excl_kws in TOPUP_SPECS:
        existing_pmids = [pm for pm, inf in final_disk.items() if inf["hub"] == hub]
        existing_pis = set(final_disk[pm].get("senior_pi_key") or norm_pi(final_disk[pm].get("senior_pi", "")) for pm in existing_pmids)
        need = target_n - len(existing_pis)
        print(f"\n[TOPUP] {hub}: currently {len(existing_pis)}/{target_n} distinct PIs -> need +{need}")
        if need <= 0:
            continue

        # Also check remaining ALREADY-enumerated S1 papers for this hub whose PI isn't in existing_pis yet (via EuropePMC!)
        cand_by_pi = defaultdict(list)
        for p in S1["hub_papers"].get(hub, []):
            if p.get("is_review") or not p.get("pmcid") or p["pmid"] in final_disk:
                continue
            pk = p.get("senior_pi_key") or norm_pi(p["authors"][-1]["full_name"])
            if pk not in existing_pis:
                cand_by_pi[pk].append(p)

        # Fetch fresh broad PubMed PMC OA pool!
        ids, cnt = esearch(query, retmax=320)
        new_ids = [i for i in ids if i not in used_pmids]
        print(f"  Broad PMC search: total={cnt}, fresh_new_ids={len(new_ids)}")
        fresh = efetch_batch(new_ids[:240])
        fresh_kept = 0
        for p in fresh:
            pm = p["pmid"]
            doi_l = (p.get("doi") or "").lower().strip()
            if pm in PRIOR_PMIDS or (doi_l and doi_l in PRIOR_DOIS) or pm in used_pmids or (doi_l and doi_l in used_dois):
                continue
            if p["is_review"] or p["is_notice"] or not p.get("pmcid") or not p.get("authors"):
                continue
            la_aff = " ".join(p["authors"][-1].get("affiliations", [])).lower()
            if not any(k in la_aff for k in inc_kws):
                continue
            if any(ek in la_aff for ek in excl_kws):
                continue
            if "beijing" not in la_aff and "capital medical" not in la_aff:
                continue
            pk = norm_pi(p["authors"][-1]["full_name"])
            if pk in existing_pis:
                continue
            p["hub"] = hub
            p["senior_pi_key"] = pk
            cand_by_pi[pk].append(p)
            S1["hub_papers"][hub].append(p)
            used_pmids.add(pm)
            if doi_l: used_dois.add(doi_l)
            fresh_kept += 1

        print(f"  Candidate new distinct PIs ready for EuropePMC/DOI harvest: {len(cand_by_pi)} (added {fresh_kept} fresh S1 papers)")
        pi_list = list(cand_by_pi.keys())
        idx = 0
        while len(existing_pis) < target_n and idx < len(pi_list):
            still = target_n - len(existing_pis)
            batch_pks = pi_list[idx : idx + max(still * 4, 12)]
            idx += len(batch_pks)
            batch_papers = [cand_by_pi[pk][0] for pk in batch_pks]
            with ThreadPoolExecutor(max_workers=8) as ex:
                futs = {ex.submit(harvest_via_epmc_or_doi, p): p for p in batch_papers}
                for fut in as_completed(futs):
                    p = futs[fut]
                    pk = p["senior_pi_key"]
                    res = fut.result()
                    if res["files"] and pk not in existing_pis and len(existing_pis) < target_n:
                        existing_pis.add(pk)
                        final_disk[p["pmid"]] = {
                            "hub": hub, "senior_pi": p["authors"][-1]["full_name"], "senior_pi_key": pk,
                            "files": res["files"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"],
                        }
                        S2["baseline_selected_pmids"].setdefault(hub, []).append(p["pmid"])
                        S2["archives_unpacked"] = S2.get("archives_unpacked", 0) + res.get("archives", 0)
                        added_papers_for_xml.append(p)
                        print(f"    + GOT {hub} PI #{len(existing_pis)}/{target_n}: {p['authors'][-1]['full_name']} (PMID {p['pmid']}, {p['journal_iso']} {p['year']}, {len(res['files'])} files)")
                    elif res["files"]:
                        # Overshoot cleanup!
                        shutil.rmtree(XLSX_ROOT / f"{hub}_{p['pmid']}", ignore_errors=True)

        S2["baseline_pi_audit"][hub] = {
            "target_n": target_n,
            "achieved_distinct_pis": len(existing_pis),
            "pis": sorted([final_disk[pm]["senior_pi"] for pm, inf in final_disk.items() if inf["hub"] == hub]),
        }
        print(f"  [TOPUP DONE] {hub}: {len(existing_pis)}/{target_n} distinct senior clinical PIs!")

    # 2. Check EuropePMC supplementaryFiles for Arm-1 P0 Clinical (ZZU Qin / CEMPS JiangGu) & CPU Xiaojun Xu!
    arm1_epmc_cands = []
    for hub in ("C139_Arm1_ZZU_Qin_CEMPS_JiangGu", "C139_Arm1_CPU_XiaojunXu", "C139_Arm1_CEMCS_Wang_ST_Cheng"):
        for p in S1["hub_papers"].get(hub, []):
            if not p.get("is_review") and p.get("pmcid") and p["pmid"] not in final_disk:
                # Focus on papers not already attempted or non-Nature/BMC OA papers that might host Excel in EuropePMC!
                arm1_epmc_cands.append(p)
    print(f"\n[ARM1 EPMC RESCUE] Checking EuropePMC supplementaryFiles for {len(arm1_epmc_cands)} PMC papers in ZZU/CEMPS + CPU Xu + CEMCS Wang (8 threads)...")
    arm1_rescued = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(harvest_via_epmc_or_doi, p): p for p in arm1_epmc_cands}
        for fut in as_completed(futs):
            p = futs[fut]
            res = fut.result()
            if res["files"]:
                arm1_rescued += 1
                final_disk[p["pmid"]] = {
                    "hub": p["hub"], "senior_pi": p["authors"][-1]["full_name"] if p.get("authors") else "",
                    "files": res["files"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"],
                }
                S2["archives_unpacked"] = S2.get("archives_unpacked", 0) + res.get("archives", 0)
                added_papers_for_xml.append(p)
                print(f"    + RESCUED {p['hub']}: PMID {p['pmid']} ({p['journal_iso']} {p['year']}, {len(res['files'])} spreadsheets)")
    print(f"  [ARM1 EPMC RESCUE DONE] Rescued +{arm1_rescued} open-Excel papers!")

    # Harvest XMLs for newly added baseline papers
    if added_papers_for_xml:
        with ThreadPoolExecutor(max_workers=8) as ex:
            for res in ex.map(harvest_pmc_xml, added_papers_for_xml):
                if res:
                    pm, hb, pmcid, fp = res
                    pmc_xmls[pm] = {"hub": hb, "pmcid": pmcid, "path": fp}

    # Recompute exact summary counts
    by_hub_papers = defaultdict(int)
    by_hub_wbs = defaultdict(int)
    by_hub_xls = defaultdict(int)
    for pm, info in final_disk.items():
        h = info["hub"]
        by_hub_papers[h] += 1
        by_hub_wbs[h] += len(info["files"])
        by_hub_xls[h] += sum(1 for f in info["files"] if f.lower().endswith(".xls"))

    S2["total_open_excel_papers"] = len(final_disk)
    S2["total_workbooks"] = sum(by_hub_wbs.values())
    S2["legacy_xls_count"] = sum(by_hub_xls.values())
    S2["by_hub_excel"] = {hb: {"papers": by_hub_papers[hb], "workbooks": by_hub_wbs[hb], "xls_legacy": by_hub_xls[hb]} for hb in sorted(S1["hub_papers"].keys())}

    (OUT_DIR / "step1_c139_enumerated.json").write_text(json.dumps(S1, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT_DIR / "step2_c139_harvest_manifest.json").write_text(json.dumps(S2, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\n=== C139 STEP 2b TOP-UP COMPLETE ({time.time()-t0:.1f}s) ===")
    print(f"  Total Open-Excel Papers: {S2['total_open_excel_papers']} | Total Workbooks: {S2['total_workbooks']} (legacy .xls={S2['legacy_xls_count']}) | PMC XMLs: {len(pmc_xmls)}")
    for hb in sorted(S1["hub_papers"].keys()):
        print(f"    {hb:34s}: {by_hub_papers[hb]:2d} Excel papers ({by_hub_wbs[hb]:3d} WBs, .xls={by_hub_xls[hb]:2d})")

if __name__ == "__main__":
    main()
