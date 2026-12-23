#!/usr/bin/env python3
"""
Cluster C139 Step 2: Legal OA Harvesting of Open Source Data (.xlsx/.xlsm/.xls + mandatory .zip/.rar/.7z unpacking)
and PMC JATS XMLs across:
  - ARM 1 (Full 2016-2026 uncovered career open-Excel + PMC XML portfolios):
      C139_Arm1_ZZU_Qin_CEMPS_JiangGu   [P0 Clinical]
      C139_Arm1_CEMCS_Wang_ST_Cheng
      C139_Arm1_CPU_XiaojunXu
      C139_Arm1_ST_GeLiShui_WIV_HuChen
  - ARM 2 (Capital Medical Univ 6-Hospital Expansion, STRICTLY 1 paper / distinct last-author clinical PI):
      C139_Arm2_BeijingChaoyang         (target n = 15 distinct senior clinical PIs)
      C139_Arm2_BeijingTongren          (target n = 15 distinct senior clinical PIs)
  - ARM 3 (Jiangxi Hospital-vs-Univ Pairing, STRICTLY 1 paper / distinct last-author clinical PI):
      C139_Arm3_NCU_1stAffilHosp        (target n = 15 distinct senior clinical PIs)
Uses 8 threads + curl --http1.1 (proven 100% reliable on R2).
"""
import json
import re
import shutil
import subprocess
import time
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C139_c114r1_chaoyang_tongren_ncu1")
S1 = json.loads((OUT_DIR / "step1_c139_enumerated.json").read_text(encoding="utf-8"))
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_ROOT = OUT_DIR / "pmc_xml_cache"
XLSX_ROOT.mkdir(parents=True, exist_ok=True)
XML_ROOT.mkdir(parents=True, exist_ok=True)

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
ARCHIVE_EXTS = (".zip", ".rar", ".7z")
SPREAD_EXTS = (".xlsx", ".xlsm", ".xls")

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
            try:
                subprocess.run(["7z", "e", "-y", f"-o{sub}", str(arch)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
                ok = True
            except Exception:
                ok = False
        if ok:
            unpacked += 1
            for f in list(sub.rglob("*")):
                if f.is_file() and f.suffix.lower() in SPREAD_EXTS and not f.name.startswith("~$") and f.stat().st_size > 2000:
                    tgt = d / f.name
                    if not tgt.exists():
                        shutil.move(str(f), str(tgt))
            shutil.rmtree(sub, ignore_errors=True)
    return unpacked

def extract_excel_urls_from_paper(p):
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

    if doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
        html = curl_text(f"https://doi.org/{doi}", timeout=18)
        if html:
            if re.search(r"Retraction Note|This article has been retracted|RETRACTED ARTICLE", html, re.I):
                return [], True
            for m in re.findall(r'https?://static-content\.springer\.com/esm/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip|rar|7z)', html, re.I):
                add(m)
            for m in re.findall(r'https?://media\.springernature\.com/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip|rar|7z)', html, re.I):
                add(m)
            urls.sort(key=lambda u: (0 if ("source" in u.lower() or "moesm" in u.lower()) else 1, 0 if u.lower().endswith((".xlsx", ".xls")) else 1))
    elif doi.startswith("10.7554/eLife."):
        html = curl_text(f"https://doi.org/{doi}", timeout=18)
        if html:
            for m in re.findall(r'https?://cdn\.elifesciences\.org/articles/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip)', html, re.I):
                add(m)
    elif doi.startswith("10.1371/"):
        html = curl_text(f"https://doi.org/{doi}", timeout=18)
        if html:
            for m in re.findall(r'https?://journals\.plos\.org/[^"\'<>\s]+file\?id=[^"\'<>\s]+\.(?:xlsx|xls|zip)', html, re.I):
                add(m)

    if not urls and pmcid:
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
        return fp.read_bytes()[:4] == b"\xd0\xcf\x11\xe0"
    return False

def harvest_one_paper(p):
    hub = p["hub"]
    pmid = p["pmid"]
    pdir = XLSX_ROOT / f"{hub}_{pmid}"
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
        if downloaded >= 18:
            break

    unpacked = unpack_archives_in_dir(pdir)
    valid = sorted([f for f in pdir.glob("*") if is_valid_spreadsheet(f)])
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
    baseline_pi_audit = {}
    baseline_selected = {}

    # ------------------------------------------------------------------
    # 1. HARVEST ARM 2 & ARM 3 HOSPITAL BASELINES (STRICTLY 1 PAPER / DISTINCT CLINICAL PI!)
    # ------------------------------------------------------------------
    BASELINE_TARGETS = [
        ("C139_Arm2_BeijingChaoyang", 15),
        ("C139_Arm2_BeijingTongren", 15),
        ("C139_Arm3_NCU_1stAffilHosp", 15),
    ]
    def journal_prio(p):
        d = (p.get("doi") or "").lower()
        j = (p.get("journal_iso") or "").lower()
        # Prefer Nature/Nat Commun/Nat Med/Commun Biol/STTT first, then BMC/Springer, then Sci Rep/PLOS
        if d.startswith("10.1038/") and "sci rep" not in j:
            return 0
        if d.startswith("10.1186/"):
            return 1
        if d.startswith("10.7554/"):
            return 2
        if d.startswith("10.1038/"):
            return 3
        if d.startswith("10.1007/"):
            return 4
        return 5

    for hub, target_n in BASELINE_TARGETS:
        plist = [p for p in S1["hub_papers"].get(hub, []) if not p.get("is_review")]
        by_pi = defaultdict(list)
        for p in plist:
            pk = p.get("senior_pi_key") or re.sub(r"[^a-z]", "", p["authors"][-1]["full_name"].lower())
            by_pi[pk].append(p)
        pi_order = sorted(by_pi.keys(), key=lambda pk: (min(journal_prio(x) for x in by_pi[pk]), -int(max(x.get("year","0") or "0" for x in by_pi[pk]))))
        print(f"\n[BASELINE] Harvesting {hub} (target n={target_n} distinct senior clinical PIs from {len(pi_order)} candidate PIs)...")
        got_pis = {}
        idx = 0
        while len(got_pis) < target_n and idx < len(pi_order):
            need = target_n - len(got_pis)
            batch_pis = pi_order[idx : idx + max(need + 6, 10)]
            idx += len(batch_pis)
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
                    elif len(by_pi[pk]) > 1:
                        second_try_pis.append(pk)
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

        chosen_pks = sorted(got_pis.keys())[:target_n]
        for extra_pk in set(got_pis.keys()) - set(chosen_pks):
            ep = got_pis[extra_pk][0]
            shutil.rmtree(XLSX_ROOT / f"{hub}_{ep['pmid']}", ignore_errors=True)
        baseline_selected[hub] = [got_pis[pk][0]["pmid"] for pk in chosen_pks]
        for pk in chosen_pks:
            p, res = got_pis[pk]
            final_disk[p["pmid"]] = {
                "hub": hub, "senior_pi": p["authors"][-1]["full_name"], "senior_pi_key": pk,
                "files": res["files"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"],
            }
        baseline_pi_audit[hub] = {
            "target_n": target_n,
            "achieved_distinct_pis": len(chosen_pks),
            "pis": [got_pis[pk][0]["authors"][-1]["full_name"] for pk in chosen_pks],
        }
        print(f"  [BASELINE DONE] {hub}: achieved {len(chosen_pks)}/{target_n} distinct senior clinical PIs | workbooks={sum(len(got_pis[pk][1]['files']) for pk in chosen_pks)}")

    # ------------------------------------------------------------------
    # 2. HARVEST ALL 4 ARM-1 C114 RING-1 CAREER ESCALATION HUBS (FULL COVERAGE!)
    # ------------------------------------------------------------------
    arm1_candidates = []
    for hub, plist in S1["hub_papers"].items():
        if hub.startswith("C139_Arm1_"):
            for p in plist:
                if not p.get("is_review"):
                    doi_l = (p.get("doi") or "").lower()
                    if doi_l.startswith(("10.1038/", "10.1186/", "10.1007/", "10.7554/", "10.1371/")) or p.get("pmcid"):
                        arm1_candidates.append(p)
    print(f"\n[ARM 1] Harvesting {len(arm1_candidates)} eligible non-review career papers across 4 Arm-1 tracks (8 threads)...")
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(harvest_one_paper, p): p for p in arm1_candidates}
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
            if done % 30 == 0 or done == len(arm1_candidates):
                print(f"  [ARM 1] {done}/{len(arm1_candidates)} checked | total open-Excel papers so far={len(final_disk)} ({time.time()-t0:.1f}s)")

    # ------------------------------------------------------------------
    # 3. HARVEST PMC JATS XMLs FOR ALL SELECTED BASELINE + ALL ARM-1 NON-REVIEW PAPERS
    # ------------------------------------------------------------------
    xml_targets = []
    for hub, plist in S1["hub_papers"].items():
        if hub.startswith(("C139_Arm2_", "C139_Arm3_")):
            sel = set(baseline_selected.get(hub, []))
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

    # Discover GSE/PRJNA/PXD accessions
    omics_map = {}
    acc_re = re.compile(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|PXD\d{6})\b")
    all_target_papers = []
    for hub, plist in S1["hub_papers"].items():
        if hub.startswith(("C139_Arm2_", "C139_Arm3_")):
            sel = set(baseline_selected.get(hub, []))
            all_target_papers.extend(p for p in plist if p["pmid"] in sel)
        else:
            all_target_papers.extend(p for p in plist if not p.get("is_review") and p["pmid"] not in retracted_live_pmids)

    for p in all_target_papers:
        accs = set(a for a in p.get("geo_sra", []) if a.startswith(("GSE", "PRJNA", "PXD")))
        if p["pmid"] in pmc_xmls:
            txt = Path(pmc_xmls[p["pmid"]]["path"]).read_text(encoding="utf-8", errors="ignore")
            for m in acc_re.finditer(txt):
                accs.add(m.group(0))
        if accs:
            omics_map[p["pmid"]] = {
                "hub": p["hub"], "year": p["year"], "journal": p["journal_iso"],
                "pmcid": p.get("pmcid", ""), "accessions": sorted(accs)[:10],
            }

    by_hub_papers = defaultdict(int)
    by_hub_wbs = defaultdict(int)
    by_hub_xls = defaultdict(int)
    for pm, info in final_disk.items():
        h = info["hub"]
        by_hub_papers[h] += 1
        by_hub_wbs[h] += len(info["files"])
        by_hub_xls[h] += sum(1 for f in info["files"] if f.lower().endswith(".xls"))

    xls_cnt = sum(by_hub_xls.values())
    print(f"\n=== C139 STEP 2 HARVEST COMPLETE ({time.time()-t0:.1f}s) ===")
    print(f"  Total Open-Excel Papers: {len(final_disk)} | Total Spreadsheets: {sum(by_hub_wbs.values())} (incl. {xls_cnt} legacy .xls) | Archives unpacked: {total_archives}")
    print(f"  PMC XMLs harvested: {len(pmc_xmls)} | Papers with GSE/PRJNA/PXD: {len(omics_map)} | Live-retracted skipped: {len(retracted_live_pmids)}")
    for hb in sorted(S1["hub_papers"].keys()):
        print(f"    {hb:34s}: {by_hub_papers[hb]:2d} Excel papers ({by_hub_wbs[hb]:3d} WBs, .xls={by_hub_xls[hb]:2d})")

    manifest = {
        "baseline_pi_audit": baseline_pi_audit,
        "baseline_selected_pmids": baseline_selected,
        "retracted_live_skipped": sorted(retracted_live_pmids),
        "archives_unpacked": total_archives,
        "legacy_xls_count": xls_cnt,
        "final_disk_by_pmid": final_disk,
        "pmc_xmls": pmc_xmls,
        "omics_discovered_by_pmid": omics_map,
        "total_open_excel_papers": len(final_disk),
        "total_workbooks": sum(by_hub_wbs.values()),
        "by_hub_excel": {hb: {"papers": by_hub_papers[hb], "workbooks": by_hub_wbs[hb], "xls_legacy": by_hub_xls[hb]} for hb in sorted(S1["hub_papers"].keys())},
    }
    (OUT_DIR / "step2_c139_harvest_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Saved step2_c139_harvest_manifest.json")

if __name__ == "__main__":
    main()
