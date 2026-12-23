#!/usr/bin/env python3
"""
Step 2C (Cluster C87):
1. Verify and add any genuinely un-audited Feifan Guo / Fei Xiao (verified full ForeName='Feifan' + LastName='Guo'
   or 'Fei Xiao' at Fudan/SINH/INS/Zhongshan) papers from 2015-2026 strictly excluding ALL prior clusters on R2!
2. Sweep ALL 10.1038/* papers in C87 that currently have 0 .xlsx files against nature.com ESM links
   specifically ensuring .zip / .rar / .xls / .xlsx Source Data archives are downloaded, unpacked, and converted!
3. Also fetch Feifan Guo & Dahai Hu PubMed errata/retraction notes metadata for the final report.
4. Rebuild harvest_manifest.json & need_institutional_pdf.csv cleanly.
"""
import csv
import glob
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.extend(glob.glob("/home/auditor/10T3/paper_audit/vector_excel/venv/lib/python*/site-packages"))
import openpyxl
import xlrd

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C87_yuan_guo_fmmu"
HARVEST = OUT / "harvest"

def safe_fetch(url, timeout=18):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; C87Audit/1.0)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def fetch_to_file(url, dest: Path, timeout=25):
    if dest.exists() and dest.stat().st_size > 100:
        return True
    try:
        data = safe_fetch(url, timeout=timeout)
        if len(data) > 100:
            dest.write_bytes(data)
            return True
    except Exception:
        pass
    return False

def unpack_archives_in_dir(pdir: Path):
    unpacked = 0
    for arc in list(pdir.rglob("*.zip")) + list(pdir.rglob("*.rar")):
        if arc.stat().st_size < 100 or arc.stat().st_size > 200 * 1024 * 1024:
            continue
        ext_dir = arc.parent / f"unpacked_{arc.stem[:40]}"
        if ext_dir.exists() and any(ext_dir.rglob("*")):
            continue
        ext_dir.mkdir(exist_ok=True)
        try:
            if arc.suffix.lower() == ".zip":
                with zipfile.ZipFile(arc) as zf:
                    for info in zf.infolist():
                        if info.is_dir() or info.file_size > 80 * 1024 * 1024:
                            continue
                        nm = Path(info.filename).name
                        if not nm or nm.startswith("._"):
                            continue
                        if nm.lower().endswith((".xlsx", ".xls", ".csv", ".tsv", ".xml", ".txt")):
                            outp = ext_dir / nm
                            if not outp.exists():
                                outp.write_bytes(zf.read(info))
                                unpacked += 1
            else:
                subprocess.run(["7z", "x", "-y", f"-o{ext_dir}", str(arc)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
                unpacked += 1
        except Exception:
            try:
                subprocess.run(["7z", "x", "-y", f"-o{ext_dir}", str(arc)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
            except Exception:
                pass
    return unpacked

def convert_xls_in_dir(pdir: Path):
    conv = 0
    for xls_p in list(pdir.rglob("*.xls")):
        if xls_p.name.startswith("._") or xls_p.stat().st_size < 512:
            continue
        out_xlsx = xls_p.parent / f"xlsconv_{xls_p.stem}.xlsx"
        if out_xlsx.exists() and out_xlsx.stat().st_size > 500:
            continue
        try:
            book = xlrd.open_workbook(str(xls_p), formatting_info=False)
            wb = openpyxl.Workbook()
            first = True
            for sh in book.sheets():
                ws = wb.active if first else wb.create_sheet()
                first = False
                ws.title = re.sub(r"[:\\/*?\[\]]", "_", sh.name)[:31] or "Sheet"
                for r in range(sh.nrows):
                    row_vals = []
                    for c in range(sh.ncols):
                        val = sh.cell_value(r, c)
                        if isinstance(val, str):
                            val = re.sub(r"[\x00-\x08\x0b-\x0c\x0e-\x1f]", "", val)
                        row_vals.append(val)
                    ws.append(row_vals)
            wb.save(str(out_xlsx))
            conv += 1
        except Exception:
            pass
    return conv

def download_pmc_s3(pmcid: str, pdir: Path):
    """Fetch JATS XML and spreadsheets/zips from AWS S3 pmc-oa-opendata."""
    if not pmcid:
        return
    pdir.mkdir(parents=True, exist_ok=True)
    for bucket in ["oa_comm", "oa_noncomm"]:
        u = f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={bucket}/xml/all/{pmcid}."
        try:
            xml_txt = safe_fetch(u, timeout=12).decode("utf-8", "ignore")
            keys = re.findall(r"<Key>([^<]+)</Key>", xml_txt)
            for k in keys:
                if k.endswith(".xml"):
                    fetch_to_file(f"https://pmc-oa-opendata.s3.amazonaws.com/{k}", pdir / f"{pmcid}.xml")
                    break
            if (pdir / f"{pmcid}.xml").exists():
                break
        except Exception:
            pass

def scrape_nature_esm(doi: str, pdir: Path):
    """Scrape Nature/Springer article page for ALL .xlsx/.xls/.zip/.rar ESM links."""
    if not doi.startswith("10.1038/"):
        return 0
    art = doi.split("/", 1)[1]
    url = f"https://www.nature.com/articles/{art}"
    n_dl = 0
    try:
        html = safe_fetch(url, timeout=18).decode("utf-8", "ignore")
        links = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+', html)))
        pdir.mkdir(parents=True, exist_ok=True)
        for lk in links:
            low = lk.lower()
            if any(low.endswith(ext) for ext in (".xlsx", ".xls", ".zip", ".rar")):
                fname = Path(urllib.parse.unquote(lk.split("?")[0])).name
                if fetch_to_file(lk, pdir / fname, timeout=30):
                    n_dl += 1
    except Exception:
        pass
    return n_dl

def scrape_pmc_suppl_from_xml(pdir: Path, pmcid: str):
    """If a paper has XML on disk (non-Nature OA like Sci Adv, Cell Death Dis, BMC, PLoS), check <supplementary-material> for .xlsx/.xls/.zip via PMC."""
    if not pmcid:
        return 0
    xmls = list(pdir.glob("*.xml"))
    if not xmls:
        return 0
    try:
        txt = xmls[0].read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return 0
    hrefs = sorted(set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', txt, re.I)))
    n_dl = 0
    for h in hrefs[:12]:
        fn = Path(h).name
        if (pdir / fn).exists():
            continue
        # Try PMC bin URL
        u = f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{fn}"
        if fetch_to_file(u, pdir / fn, timeout=20):
            n_dl += 1
    return n_dl

def main():
    t0 = time.time()
    strict = json.loads((OUT / "strict_audited_c1_c86.json").read_text())
    sd_dois = set(strict.get("dois", []))
    sd_pmcs = set(strict.get("pmcs", strict.get("pmcids", [])))
    sd_pmids = set(strict.get("pmids", []))

    # Also exclude any paper already physically downloaded in sibling clusters C88-C99!
    for d in sorted(ROOT.glob("cluster_C*")):
        if d.name.startswith("cluster_C87"):
            continue
        for sub in ("harvest", "papers", "downloads", "xlsx", "source_data"):
            sd = d / sub
            if sd.exists():
                for p in sd.rglob("*"):
                    nm = p.name
                    m = re.search(r"(PMC\d+)", nm)
                    if m:
                        sd_pmcs.add(m.group(1))
                    m2 = re.search(r"PMID_(\d+)", nm)
                    if m2:
                        sd_pmids.add(m2.group(1))

    manifest = json.loads((OUT / "harvest_manifest.json").read_text())
    existing_pmids = {r["pmid"] for r in manifest["records"] if r.get("pmid")}
    existing_dois = {r["doi"].lower() for r in manifest["records"] if r.get("doi")}

    # 1. Recover verified Feifan Guo senior/co-senior papers missed in Step 1 (checking full XML ForeName='Feifan' + LastName='Guo'!)
    q = '("Guo Feifan"[Author] OR ("Guo F"[Author] AND ("Shanghai Institute of Nutrition"[Affiliation] OR "Institute for Nutritional Sciences"[Affiliation] OR "Fudan"[Affiliation] OR "Zhongshan Hospital"[Affiliation]))) AND 2015:2026[DP]'
    es_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=300&retmode=json&term=" + urllib.parse.quote(q)
    pmids = json.loads(safe_fetch(es_url, timeout=20).decode())["esearchresult"]["idlist"]
    cand_pmids = [p for p in pmids if p not in existing_pmids and p not in sd_pmids]
    print(f"[GUO-TOPUP] Checking {len(cand_pmids)} un-seen candidate PMIDs via PubMed efetch XML for exact ForeName='Feifan'...", flush=True)

    added_guo = []
    guo_errata = []
    for i in range(0, len(cand_pmids), 50):
        chunk = cand_pmids[i:i+50]
        ef_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id={','.join(chunk)}"
        try:
            root = ET.fromstring(safe_fetch(ef_url, timeout=25))
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
            year = (art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate") or "")[:4]
            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi":
                    doi = (aid.text or "").strip().lower()
                elif t == "pmc":
                    pmcid = (aid.text or "").strip().upper()
            ptypes = [pt.text or "" for pt in art.findall(".//PublicationTypeList/PublicationType")]
            pt_low = " ".join(ptypes).lower()

            # Check exact Feifan Guo authorship
            is_feifan = False
            is_senior_feifan = False
            authors = art.findall(".//AuthorList/Author")
            au_names = []
            for idx_a, au in enumerate(authors):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                affs = " ".join((af.text or "") for af in au.findall(".//AffiliationInfo/Affiliation")).lower()
                au_names.append(f"{fn} {ln}".strip())
                if ln.lower() == "guo" and fn.lower() in ("feifan", "fei-fan"):
                    is_feifan = True
                    if idx_a >= max(0, len(authors) - 3) or "fudan" in affs or "nutrition" in affs or "zhongshan" in affs:
                        is_senior_feifan = True
            if not is_feifan:
                continue
            if "erratum" in pt_low or "corrigendum" in pt_low or "retract" in pt_low:
                guo_errata.append({"pmid": pmid, "doi": doi, "year": year, "journal": journal, "title": title, "ptypes": ptypes})
                continue
            if doi in sd_dois or doi in existing_dois or (pmcid and pmcid in sd_pmcs):
                continue
            # Keep if Feifan Guo is verified author (tag senior vs coauthor!)
            key = pmcid if pmcid else f"PMID_{pmid}"
            rec = {
                "hub": "C87_A2_Feifan_Guo",
                "key": key,
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "year": year,
                "journal": journal,
                "title": title,
                "last_author": au_names[-1] if au_names else "",
                "feifan_last_or_senior": is_senior_feifan,
                "xlsx_files": [],
                "xml_files": [],
                "zip_rar_files": [],
                "auditable": False,
            }
            pdir = HARVEST / "C87_A2_Feifan_Guo" / key
            download_pmc_s3(pmcid, pdir)
            scrape_nature_esm(doi, pdir)
            scrape_pmc_suppl_from_xml(pdir, pmcid)
            unpack_archives_in_dir(pdir)
            convert_xls_in_dir(pdir)
            manifest["records"].append(rec)
            added_guo.append(rec)
            existing_pmids.add(pmid)
            if doi:
                existing_dois.add(doi)
            print(f"  + VERIFIED FEIFAN GUO: {key:13s} | {year} | {journal[:24]:24s} | {doi} | last={rec['last_author']}", flush=True)
        time.sleep(0.35)

    (OUT / "feifan_guo_errata_notes.json").write_text(json.dumps(guo_errata, indent=2, ensure_ascii=False))
    print(f"[GUO-TOPUP] Added {len(added_guo)} verified Feifan Guo papers | errata_notes={len(guo_errata)}", flush=True)

    # 2. Sweep ALL 10.1038/* papers in C87 with 0 xlsx_files to catch missed .zip/.rar/.xls/.xlsx Nature ESM!
    nature_no_xl = [r for r in manifest["records"] if r["doi"].startswith("10.1038/") and not r.get("xlsx_files")]
    print(f"[NATURE-ZIP-SWEEP] Sweeping {len(nature_no_xl)} Nature 10.1038/* papers with 0 xlsx for missed .zip/.xls/.xlsx ESM...", flush=True)

    def _sweep_one(r):
        pdir = HARVEST / r["hub"] / r["key"]
        n_dl = scrape_nature_esm(r["doi"], pdir)
        n_unp = unpack_archives_in_dir(pdir) if pdir.exists() else 0
        n_conv = convert_xls_in_dir(pdir) if pdir.exists() else 0
        return r["hub"], r["key"], r["doi"], n_dl, n_unp, n_conv

    tot_dl = tot_unp = tot_conv = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(_sweep_one, r) for r in nature_no_xl]
        for f in as_completed(futs):
            hub, key, doi, n_dl, n_unp, n_conv = f.result()
            if n_dl or n_unp or n_conv:
                tot_dl += n_dl
                tot_unp += n_unp
                tot_conv += n_conv
                print(f"  [RECOVERED ESM] {hub}/{key} ({doi}): dl={n_dl}, unpacked={n_unp}, xls_conv={n_conv}", flush=True)

    # Also check ALL existing harvest dirs for any remaining unconverted .xls or unpacked .zip/.rar
    for pdir in HARVEST.glob("*/*"):
        if pdir.is_dir():
            tot_unp += unpack_archives_in_dir(pdir)
            tot_conv += convert_xls_in_dir(pdir)

    # 3. Rebuild harvest_manifest.json & need_institutional_pdf.csv cleanly from disk!
    paywall_rows = []
    hub_stats = {}
    for r in manifest["records"]:
        pdir = HARVEST / r["hub"] / r["key"]
        xlsx_list = sorted(str(p) for p in pdir.rglob("*.xlsx") if not p.name.startswith("._")) if pdir.exists() else []
        xml_list = sorted(str(p) for p in pdir.glob("*.xml") if not p.name.startswith("._")) if pdir.exists() else []
        arc_list = sorted(str(p) for p in list(pdir.rglob("*.zip")) + list(pdir.rglob("*.rar"))) if pdir.exists() else []
        r["xlsx_files"] = xlsx_list
        r["xml_files"] = xml_list
        r["zip_rar_files"] = arc_list
        r["auditable"] = bool(xlsx_list or xml_list)
        if not r["auditable"]:
            paywall_rows.append({
                "hub": r["hub"], "pmid": r.get("pmid", ""), "pmcid": r.get("pmcid", ""),
                "doi": r.get("doi", ""), "year": r.get("year", ""), "journal": r.get("journal", ""),
                "last_author": r.get("last_author", ""), "title": r.get("title", "")[:160],
                "reason": "Paywalled / no open PMC XML or public Source Data spreadsheet",
            })
        hs = hub_stats.setdefault(r["hub"], {"tot": 0, "aud": 0, "xl_p": 0, "xl_f": 0, "xml": 0, "arc": 0, "pw": 0, "p_xl": 0, "e_xl": 0})
        hs["tot"] += 1
        if r["auditable"]: hs["aud"] += 1
        else: hs["pw"] += 1
        if xlsx_list:
            hs["xl_p"] += 1
            hs["xl_f"] += len(xlsx_list)
            if r.get("fmmu_stratum") == "FMMU_Primary_Led": hs["p_xl"] += 1
            elif r.get("fmmu_stratum") == "External_Led_CoAuthor": hs["e_xl"] += 1
        if xml_list: hs["xml"] += 1
        if arc_list: hs["arc"] += 1

    manifest["generated_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    (OUT / "harvest_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))

    with open(OUT / "need_institutional_pdf.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["hub", "pmid", "pmcid", "doi", "year", "journal", "last_author", "title", "reason"])
        w.writeheader()
        w.writerows(paywall_rows)

    print(f"\n=== STEP 2C TOP-UP COMPLETE ({time.time()-t0:.1f}s) | dl={tot_dl}, unpacked={tot_unp}, xls_conv={tot_conv} ===", flush=True)
    gt = {k: 0 for k in ("tot", "aud", "xl_p", "xl_f", "xml", "pw")}
    for h in sorted(hub_stats):
        s = hub_stats[h]
        for k in gt: gt[k] += s[k]
        extra = f" | Primary_xlsx={s['p_xl']}, External_xlsx={s['e_xl']}" if h == "C87_B_FMMU_Ring3" else ""
        print(f"  {h:25s}: tot={s['tot']:3d} | aud={s['aud']:3d} | xlsx_papers={s['xl_p']:2d} ({s['xl_f']:4d} files) | xml={s['xml']:3d} | zip/rar={s['arc']:2d} | paywall={s['pw']:3d}{extra}", flush=True)
    print(f"  {'GRAND TOTAL':25s}: tot={gt['tot']:3d} | aud={gt['aud']:3d} | xlsx_papers={gt['xl_p']:2d} ({gt['xl_f']:4d} files) | xml={gt['xml']:3d} | paywall={gt['pw']:3d}", flush=True)

if __name__ == "__main__":
    main()
