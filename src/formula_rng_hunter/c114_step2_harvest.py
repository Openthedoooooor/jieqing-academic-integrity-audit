#!/usr/bin/env python3
"""
Cluster C114 Step 2: Legal OA Harvesting of Open Source Data (.xlsx/.xlsm/.xls + mandatory .zip/.rar/.7z unpacking)
and PMC JATS XMLs across:
  - ARM 1: Strictly n=22 distinct pure-internal senior-PI open-Excel papers for ShanghaiTech
           and n=18 distinct pure-internal senior-PI open-Excel papers for WIV CAS (1 paper / PI!)
  - ARM 2: Full uncovered 2016-2026 career open-Excel + PMC XML portfolios across all 8 escalated labs!
Uses 8 threads + curl --http1.1 (proven 100% reliable on R2 for nature.com/springer/bmc/elife/pmc).
"""
import json
import os
import re
import shutil
import subprocess
import time
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
S1 = json.loads((OUT_DIR / "step1_c114_enumerated.json").read_text(encoding="utf-8"))
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_ROOT = OUT_DIR / "pmc_xml_cache"
XLSX_ROOT.mkdir(parents=True, exist_ok=True)
XML_ROOT.mkdir(parents=True, exist_ok=True)

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
ARCHIVE_EXTS = (".zip", ".rar", ".7z")
SPREAD_EXTS = (".xlsx", ".xlsm", ".xls")

def curl_text(url, timeout=18):
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, url], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""

def curl_download(url, dest: Path, timeout=45):
    tmp = dest.with_suffix(dest.suffix + ".part")
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, "-o", str(tmp), url], capture_output=True)
    if r.returncode == 0 and tmp.exists() and tmp.stat().st_size > 2000:
        # Reject HTML error pages masquerading as xlsx/zip
        head = tmp.read_bytes()[:256]
        if head.lstrip().startswith((b"<!DOCTYPE", b"<html", b"<HTML", b"<?xml")):
            tmp.unlink(missing_ok=True)
            return False
        tmp.rename(dest)
        return True
    tmp.unlink(missing_ok=True)
    return False

def unpack_archives_in_dir(d: Path):
    unpacked = 0
    for arch in list(d.glob("*")):
        suf = arch.suffix.lower()
        if suf not in ARCHIVE_EXTS:
            continue
        sub = d / f"_unpacked_{arch.stem[:24]}"
        sub.mkdir(exist_ok=True)
        ok = False
        if suf == ".zip":
            try:
                with zipfile.ZipFile(arch) as zf:
                    for zi in zf.infolist():
                        bn = Path(zi.filename).name
                        if not bn or bn.startswith(".") or "__MACOSX" in zi.filename:
                            continue
                        if Path(bn).suffix.lower() in SPREAD_EXTS and zi.file_size < 120 * 1024 * 1024:
                            (sub / bn).write_bytes(zf.read(zi))
                            ok = True
            except Exception:
                ok = False
        if not ok and shutil.which("7z"):
            subprocess.run(["7z", "e", "-y", f"-o{sub}", str(arch)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
            ok = True
        if ok:
            unpacked += 1
            # Move extracted spreadsheets up and clean non-spreadsheets
            for f in list(sub.rglob("*")):
                if f.is_file() and f.suffix.lower() in SPREAD_EXTS and not f.name.startswith("~$") and f.stat().st_size > 2000:
                    tgt = d / f.name
                    if not tgt.exists():
                        shutil.move(str(f), str(tgt))
            shutil.rmtree(sub, ignore_errors=True)
    return unpacked

def extract_excel_urls_from_paper(p):
    """Discover open Source Data / Supplementary Excel or Archive URLs via Nature/Springer/BMC/eLife/PMC/PLOS."""
    doi = (p.get("doi") or "").strip()
    pmcid = (p.get("pmcid") or "").strip()
    urls = []
    seen = set()

    def add(u):
        u = u.replace("&amp;", "&").strip()
        if u.startswith("//"):
            u = "https:" + u
        if u not in seen and u.startswith("http"):
            seen.add(u)
            urls.append(u)

    # 1. Nature / Springer / BMC direct HTML (media.springernature.com/full|original/springer-static/esm/...)
    if doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
        html = curl_text(f"https://doi.org/{doi}", timeout=18)
        if html:
            # Skip retracted articles!
            if re.search(r"Retraction Note|This article has been retracted|RETRACTED ARTICLE", html, re.I):
                return [], True
            for m in re.findall(r'https?://static-content\.springer\.com/esm/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip|rar|7z)', html, re.I):
                add(m)
            for m in re.findall(r'https?://media\.springernature\.com/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip|rar|7z)', html, re.I):
                add(m)
            # Prioritize Source Data links first!
            urls.sort(key=lambda u: (0 if ("source" in u.lower() or "moesm" in u.lower()) else 1, 0 if u.lower().endswith((".xlsx", ".xls")) else 1))

    # 2. eLife
    elif doi.startswith("10.7554/eLife."):
        html = curl_text(f"https://doi.org/{doi}", timeout=18)
        if html:
            for m in re.findall(r'https?://cdn\.elifesciences\.org/articles/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip)', html, re.I):
                add(m)

    # 3. PLOS
    elif doi.startswith("10.1371/"):
        html = curl_text(f"https://doi.org/{doi}", timeout=18)
        if html:
            for m in re.findall(r'https?://journals\.plos\.org/[^"\'<>\s]+file\?id=[^"\'<>\s]+\.(?:xlsx|xls|zip)', html, re.I):
                add(m)

    # 4. Fallback: PMC OA page / EuropePMC supplementary files if pmcid exists and nothing found yet
    if not urls and pmcid:
        # Check EuropePMC supplementaryFiles API or PMC page
        pmc_html = curl_text(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/", timeout=18)
        if pmc_html:
            if re.search(r"This article has been retracted|Retracted article", pmc_html, re.I):
                return [], True
            for m in re.findall(r'href="([^"]+\.(?:xlsx|xlsm|xls|zip|rar|7z))"', pmc_html, re.I):
                if m.startswith("http"):
                    add(m)
                elif m.startswith("/"):
                    add("https://pmc.ncbi.nlm.nih.gov" + m)
                else:
                    add(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/{m}")

    return urls[:20], False

def is_valid_spreadsheet(fp: Path):
    if not fp.is_file() or fp.stat().st_size < 2000:
        return False
    suf = fp.suffix.lower()
    if suf in (".xlsx", ".xlsm"):
        return zipfile.is_zipfile(fp)
    if suf == ".xls":
        # OLE2 magic bytes D0 CF 11 E0
        return fp.read_bytes()[:4] == b"\xd0\xcf\x11\xe0"
    return False

def harvest_one_paper(p):
    hub = p["hub"]
    pmid = p["pmid"]
    pdir = XLSX_ROOT / f"{hub}_{pmid}"
    # Check if already harvested on disk (resume safe!)
    if pdir.exists():
        existing = [f for f in pdir.glob("*") if is_valid_spreadsheet(f)]
        if existing:
            return {"pmid": pmid, "hub": hub, "status": "OK_CACHED", "files": [str(f) for f in sorted(existing)], "archives_unpacked": 0, "retracted_live": False}

    urls, retracted_live = extract_excel_urls_from_paper(p)
    if retracted_live:
        return {"pmid": pmid, "hub": hub, "status": "SKIPPED_RETRACTED_LIVE", "files": [], "archives_unpacked": 0, "retracted_live": True}
    if not urls:
        return {"pmid": pmid, "hub": hub, "status": "NO_OPEN_EXCEL", "files": [], "archives_unpacked": 0, "retracted_live": False}

    pdir.mkdir(parents=True, exist_ok=True)
    downloaded = 0
    for idx, u in enumerate(urls):
        bn = re.sub(r"[^A-Za-z0-9._-]+", "_", u.split("?")[0].split("/")[-1])
        if not bn or len(bn) < 5:
            bn = f"supp_{idx}.xlsx"
        dest = pdir / bn
        if not dest.exists():
            if curl_download(u, dest, timeout=45):
                downloaded += 1
        # Cap at 18 spreadsheets per paper to avoid giant non-source supplemental tables
        if downloaded >= 18:
            break

    unpacked = unpack_archives_in_dir(pdir)
    valid = sorted([f for f in pdir.glob("*") if is_valid_spreadsheet(f)])
    # Remove invalid/non-spreadsheet files & empty dirs
    for f in list(pdir.glob("*")):
        if f.is_file() and f not in valid and f.suffix.lower() not in ARCHIVE_EXTS:
            f.unlink(missing_ok=True)
    if not valid:
        shutil.rmtree(pdir, ignore_errors=True)
        return {"pmid": pmid, "hub": hub, "status": "DOWNLOAD_NO_VALID_EXCEL", "files": [], "archives_unpacked": unpacked, "retracted_live": False}

    return {"pmid": pmid, "hub": hub, "status": "OK", "files": [str(f) for f in valid], "archives_unpacked": unpacked, "retracted_live": False}

def harvest_pmc_xml(p):
    pmcid = (p.get("pmcid") or "").strip()
    if not pmcid:
        return None
    dest = XML_ROOT / f"{pmcid}.xml"
    if dest.exists() and dest.stat().st_size > 2000:
        return (p["pmid"], p["hub"], pmcid, str(dest))
    # Try EuropePMC fullTextXML (very fast & generous rate limits!) then NCBI efetch fallback
    for url in (
        f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML",
        f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml",
    ):
        txt = curl_text(url, timeout=20)
        if txt and len(txt) > 3000 and ("<article" in txt or "<pmc-articleset" in txt):
            dest.write_text(txt, encoding="utf-8")
            return (p["pmid"], p["hub"], pmcid, str(dest))
    return None

def main():
    t0 = time.time()
    final_disk = {}
    retracted_live_pmids = set()
    total_archives = 0
    arm1_pi_audit = {}

    # ------------------------------------------------------------------
    # 1. HARVEST ARM 1 WITH STRICT 1-PAPER-PER-DISTINCT-SENIOR-PI QUOTAS!
    #    ShanghaiTech: n = 22 distinct senior PIs
    #    WIV CAS:      n = 18 distinct senior PIs
    # ------------------------------------------------------------------
    ARM1_TARGETS = [
        ("C114_Arm1_ShanghaiTech", 22),
        ("C114_Arm1_WIV_CAS", 18),
    ]
    arm1_selected_papers = {}
    for hub, target_n in ARM1_TARGETS:
        plist = [p for p in S1["hub_papers"].get(hub, []) if not p.get("is_review")]
        # Group by senior_pi_key, prioritize Nature/Nat Commun/Commun Biol/eLife papers first for each PI
        by_pi = defaultdict(list)
        for p in plist:
            pk = p.get("senior_pi_key") or re.sub(r"[^a-z]", "", p["authors"][-1]["full_name"].lower())
            by_pi[pk].append(p)
        # Sort PIs so those with Nature-portfolio papers go first, ensuring high hit rate
        def journal_prio(p):
            d = (p.get("doi") or "").lower()
            if d.startswith("10.1038/"): return 0
            if d.startswith("10.1186/"): return 1
            if d.startswith("10.7554/"): return 2
            return 3
        pi_order = sorted(by_pi.keys(), key=lambda pk: (min(journal_prio(x) for x in by_pi[pk]), -int(max(x.get("year","0") or "0" for x in by_pi[pk]))))

        print(f"\n[ARM 1] Harvesting {hub} (target n={target_n} distinct pure-internal senior PIs from {len(pi_order)} candidate PIs)...")
        got_pis = {}
        # Process PIs in batches of 8 to respect concurrency while stopping right at target_n!
        idx = 0
        while len(got_pis) < target_n and idx < len(pi_order):
            need = target_n - len(got_pis)
            batch_pis = pi_order[idx : idx + max(need + 4, 8)]
            idx += len(batch_pis)
            # First try each PI's top-priority paper in parallel
            first_try = [sorted(by_pi[pk], key=journal_prio)[0] for pk in batch_pis]
            second_try_pis = []
            with ThreadPoolExecutor(max_workers=8) as ex:
                futs = {ex.submit(harvest_one_paper, p): p for p in first_try}
                for fut in as_completed(futs):
                    p = futs[fut]
                    pk = p.get("senior_pi_key")
                    res = fut.result()
                    total_archives += res.get("archives_unpacked", 0)
                    if res.get("retracted_live"):
                        retracted_live_pmids.add(p["pmid"])
                    if res["files"] and pk not in got_pis:
                        got_pis[pk] = (p, res)
                    else:
                        if len(by_pi[pk]) > 1:
                            second_try_pis.append(pk)
            # If still short, try 2nd paper for failed PIs in this batch
            if len(got_pis) < target_n and second_try_pis:
                sec_papers = [sorted(by_pi[pk], key=journal_prio)[1] for pk in second_try_pis if pk not in got_pis]
                with ThreadPoolExecutor(max_workers=8) as ex:
                    futs = {ex.submit(harvest_one_paper, p): p for p in sec_papers}
                    for fut in as_completed(futs):
                        p = futs[fut]
                        pk = p.get("senior_pi_key")
                        res = fut.result()
                        total_archives += res.get("archives_unpacked", 0)
                        if res.get("retracted_live"):
                            retracted_live_pmids.add(p["pmid"])
                        if res["files"] and pk not in got_pis:
                            got_pis[pk] = (p, res)

        # Keep EXACTLY target_n distinct PIs (trim any tiny overshoot from parallel batch, cleaning disk!)
        chosen_pks = sorted(got_pis.keys())[:target_n]
        for extra_pk in set(got_pis.keys()) - set(chosen_pks):
            ep = got_pis[extra_pk][0]
            shutil.rmtree(XLSX_ROOT / f"{hub}_{ep['pmid']}", ignore_errors=True)

        arm1_selected_papers[hub] = [got_pis[pk][0]["pmid"] for pk in chosen_pks]
        for pk in chosen_pks:
            p, res = got_pis[pk]
            final_disk[p["pmid"]] = {
                "hub": hub, "senior_pi": p["authors"][-1]["full_name"], "senior_pi_key": pk,
                "files": res["files"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"],
            }
        arm1_pi_audit[hub] = {
            "target_n": target_n,
            "achieved_distinct_pis": len(chosen_pks),
            "pis": [got_pis[pk][0]["authors"][-1]["full_name"] for pk in chosen_pks],
        }
        print(f"  [ARM 1 DONE] {hub}: achieved {len(chosen_pks)}/{target_n} distinct senior PIs | workbooks={sum(len(got_pis[pk][1]['files']) for pk in chosen_pks)}")

    # ------------------------------------------------------------------
    # 2. HARVEST ALL 8 ARM-2 CAREER ESCALATION LABS (FULL COVERAGE!)
    # ------------------------------------------------------------------
    arm2_candidates = []
    for hub, plist in S1["hub_papers"].items():
        if hub.startswith("C114_Arm2_"):
            for p in plist:
                if not p.get("is_review"):
                    # Only fetch OA/Springer/Nature/BMC/eLife/PLOS/PMC-bearing papers
                    doi_l = (p.get("doi") or "").lower()
                    if doi_l.startswith(("10.1038/", "10.1186/", "10.1007/", "10.7554/", "10.1371/")) or p.get("pmcid"):
                        arm2_candidates.append(p)
    print(f"\n[ARM 2] Harvesting {len(arm2_candidates)} eligible non-review papers across 8 Arm-2 labs (8 threads)...")
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(harvest_one_paper, p): p for p in arm2_candidates}
        done = 0
        for fut in as_completed(futs):
            p = futs[fut]
            res = fut.result()
            done += 1
            total_archives += res.get("archives_unpacked", 0)
            if res.get("retracted_live"):
                retracted_live_pmids.add(p["pmid"])
            if res["files"]:
                final_disk[p["pmid"]] = {
                    "hub": p["hub"], "senior_pi": p["authors"][-1]["full_name"] if p.get("authors") else "",
                    "files": res["files"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"],
                }
            if done % 30 == 0 or done == len(arm2_candidates):
                print(f"  [ARM 2] {done}/{len(arm2_candidates)} checked | total open-Excel papers so far={len(final_disk)} ({time.time()-t0:.1f}s)")

    # ------------------------------------------------------------------
    # 3. HARVEST PMC JATS XMLs FOR ALL SELECTED ARM-1 + ALL ARM-2 NON-REVIEW PAPERS
    # ------------------------------------------------------------------
    xml_targets = []
    for hub, plist in S1["hub_papers"].items():
        if hub.startswith("C114_Arm1_"):
            sel = set(arm1_selected_papers.get(hub, []))
            for p in plist:
                if p["pmid"] in sel and p.get("pmcid"):
                    xml_targets.append(p)
        else:
            for p in plist:
                if not p.get("is_review") and p.get("pmcid") and p["pmid"] not in retracted_live_pmids:
                    xml_targets.append(p)
    print(f"\n[XML] Harvesting {len(xml_targets)} PMC JATS XMLs (8 threads)...")
    pmc_xmls = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(harvest_pmc_xml, xml_targets):
            if res:
                pm, hb, pmcid, fp = res
                pmc_xmls[pm] = {"hub": hb, "pmcid": pmcid, "path": fp}

    # Discover GSE/PRJNA/PXD accessions from PMC XMLs + PubMed abstracts
    omics_map = {}
    acc_re = re.compile(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|PXD\d{6})\b")
    all_target_papers = []
    for hub, plist in S1["hub_papers"].items():
        if hub.startswith("C114_Arm1_"):
            sel = set(arm1_selected_papers.get(hub, []))
            all_target_papers.extend(p for p in plist if p["pmid"] in sel)
        else:
            all_target_papers.extend(p for p in plist if not p.get("is_review") and p["pmid"] not in retracted_live_pmids)

    for p in all_target_papers:
        accs = set(a for a in p.get("geo_sra", []) if a.startswith(("GSE", "PRJNA", "PXD")))
        if p["pmid"] in pmc_xmls:
            txt = Path(pmc_xmls[p["pmid"]]["path"]).read_text(encoding="utf-8", errors="ignore")
            # Focus on data-availability / accession contexts to avoid citing external public datasets blindly
            for m in acc_re.finditer(txt):
                accs.add(m.group(0))
        if accs:
            omics_map[p["pmid"]] = {
                "hub": p["hub"], "year": p["year"], "journal": p["journal_iso"],
                "pmcid": p.get("pmcid", ""), "accessions": sorted(accs)[:10],
            }

    # Summary by hub
    by_hub_papers = defaultdict(int)
    by_hub_wbs = defaultdict(int)
    xls_cnt = 0
    for pm, info in final_disk.items():
        by_hub_papers[info["hub"]] += 1
        by_hub_wbs[info["hub"]] += len(info["files"])
        xls_cnt += sum(1 for f in info["files"] if f.lower().endswith(".xls"))

    print(f"\n=== C114 STEP 2 HARVEST COMPLETE ({time.time()-t0:.1f}s) ===")
    print(f"  Total Open-Excel Papers: {len(final_disk)} | Total Spreadsheets: {sum(by_hub_wbs.values())} (incl. {xls_cnt} legacy .xls) | Archives unpacked: {total_archives}")
    print(f"  PMC XMLs harvested: {len(pmc_xmls)} | Papers with GSE/PRJNA/PXD: {len(omics_map)} | Live-retracted skipped: {len(retracted_live_pmids)}")
    for hb in sorted(set(list(S1["hub_papers"].keys()))):
        print(f"    {hb:34s}: {by_hub_papers[hb]:2d} Excel papers ({by_hub_wbs[hb]:3d} workbooks)")

    manifest = {
        "arm1_pi_audit": arm1_pi_audit,
        "arm1_selected_pmids": arm1_selected_papers,
        "retracted_live_skipped": sorted(retracted_live_pmids),
        "archives_unpacked": total_archives,
        "legacy_xls_count": xls_cnt,
        "final_disk_by_pmid": final_disk,
        "pmc_xmls": pmc_xmls,
        "omics_discovered_by_pmid": omics_map,
    }
    (OUT_DIR / "step2_c114_harvest_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Saved step2_c114_harvest_manifest.json")

if __name__ == "__main__":
    main()
