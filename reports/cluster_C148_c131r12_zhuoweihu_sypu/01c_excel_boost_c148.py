#!/usr/bin/env python3
"""
Cluster C148 Phase-1c Excel Source Data Booster (runs on R2, max_workers=6).
Uses:
  1. Direct nature.com/articles/<suffix> and link.springer.com/article/<doi> ESM scraping
  2. NCBI PMC oa.fcgi .tar.gz package unpacking (captures eLife/PLOS/BMC/Cell Death/JTM/AdvSci Excel!)
  3. Dedicated SYPU Ring-3 Nature-portfolio + Springer/BMC Excel harvest to reach >=20 distinct last-author PIs!
"""

import importlib.util
import json
import os
import re
import shutil
import tarfile
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

BASE = os.path.expanduser("~/audit_C148")
MAN_PATH = os.path.join(BASE, "harvest_manifest.json")

spec = importlib.util.spec_from_file_location("h1", os.path.join(BASE, "01_harvest_c148.py"))
h1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h1)


def fetch_esm_direct(hub_id, rec):
    """Try direct nature.com / springer / pmc oa.fcgi to grab Excel workbooks."""
    pmid = rec["pmid"]
    pmcid = rec.get("pmcid", "")
    doi = (rec.get("doi") or "").lower().strip()
    dest = os.path.join(h1.XLSX_DIR, hub_id, pmid)
    found = list(rec.get("workbooks") or [])
    if found:
        return rec, 0

    esm_urls = []
    # Direct Nature / Springer HTML
    html_urls = []
    if doi.startswith("10.1038/"):
        suffix = doi.split("/", 1)[1]
        html_urls.append(f"https://www.nature.com/articles/{suffix}")
    elif doi.startswith(("10.1186/", "10.1007/")):
        html_urls.append(f"https://link.springer.com/article/{doi}")
    for hu in html_urls:
        raw_h = h1.http_get(hu, timeout=14, retries=1, max_bytes=3 * 1024 * 1024, max_total_sec=18)
        if not raw_h:
            continue
        h = raw_h.decode("utf-8", "ignore")
        for u in re.findall(r'(?:https?:)?//static-content\.springer\.com/esm/[^"\'\s<>]+', h, re.I):
            u = u.replace("&amp;", "&")
            if u.startswith("//"):
                u = "https:" + u
            if re.search(r"\.(xlsx|xls|xlsm|zip|rar|7z)(\?|$)", u, re.I) and u not in esm_urls:
                esm_urls.append(u)
        if esm_urls:
            break

    if esm_urls:
        os.makedirs(dest, exist_ok=True)
        for u in esm_urls[:14]:
            bn = re.sub(r"[^\w.\-]", "_", os.path.basename(urllib.parse.urlparse(u).path) or "esm.xlsx")[:120]
            data = h1.http_get(u, timeout=16, retries=1, max_bytes=h1.MAX_WB_BYTES, max_total_sec=22)
            if not data or len(data) < 1024 or data[:15].lower().startswith((b"<!doctype", b"<html")):
                continue
            op = os.path.join(dest, bn)
            with open(op, "wb") as f:
                f.write(data)
            if bn.lower().endswith((".xlsx", ".xls", ".xlsm")) and h1.is_valid_wb(op):
                found.append(op)
            elif bn.lower().endswith((".zip", ".rar", ".7z")):
                found.extend(h1.unpack_archive_recursive(op, dest))

    # Channel 2: NCBI oa.fcgi .tar.gz for PMC papers (non-Nature)
    if (not found) and pmcid and (not doi.startswith("10.1038/")):
        oa_raw = h1.http_get(f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}", timeout=10, retries=0, max_bytes=2 * 1024 * 1024, max_total_sec=12)
        if oa_raw:
            m = re.search(r'href="((?:ftp|https)://[^"]+\.tar\.gz)"', oa_raw.decode("utf-8", "ignore"))
            if m:
                turl = m.group(1).replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/")
                tdata = h1.http_get(turl, timeout=16, retries=0, max_bytes=30 * 1024 * 1024, max_total_sec=20)
                if tdata and len(tdata) < 30 * 1024 * 1024:
                    os.makedirs(dest, exist_ok=True)
                    tp = os.path.join(dest, f"{pmcid}.tar.gz")
                    with open(tp, "wb") as f:
                        f.write(tdata)
                    try:
                        with tarfile.open(tp, "r:gz") as tf:
                            for mem in tf.getmembers():
                                if not mem.isfile() or mem.size > h1.MAX_WB_BYTES:
                                    continue
                                mbn = os.path.basename(mem.name)
                                if mbn.lower().endswith((".xlsx", ".xls", ".xlsm", ".zip", ".rar", ".7z")):
                                    sbn = re.sub(r"[^\w.\-]", "_", mbn)[:120]
                                    op = os.path.join(dest, sbn)
                                    ef = tf.extractfile(mem)
                                    if ef:
                                        with open(op, "wb") as dst:
                                            shutil.copyfileobj(ef, dst)
                                        if sbn.lower().endswith((".xlsx", ".xls", ".xlsm")) and h1.is_valid_wb(op):
                                            found.append(op)
                                        elif sbn.lower().endswith((".zip", ".rar", ".7z")):
                                            found.extend(h1.unpack_archive_recursive(op, dest))
                    except Exception:
                        pass
                    finally:
                        try:
                            os.remove(tp)
                        except Exception:
                            pass

    found = sorted(set(p for p in found if os.path.exists(p) and h1.is_valid_wb(p)))
    rec["workbooks"] = found
    rec["n_workbooks"] = len(found)
    return rec, len(found)


def main():
    t0 = time.time()
    man = json.load(open(MAN_PATH, encoding="utf-8"))
    hub_map = {h["hub_id"]: h for h in man["hubs"]}

    # Step 1: Boost existing papers that had 0 workbooks (only those with Springer/Nature DOI or PMC)
    total_new_excel = 0
    for h in man["hubs"]:
        hid = h["hub_id"]
        targets = [
            p for p in h["papers"]
            if p.get("n_workbooks", 0) == 0 and (
                (p.get("doi") or "").startswith(("10.1038/", "10.1186/", "10.1007/")) or p.get("pmcid")
            )
        ]
        if not targets:
            continue
        print(f"[boost:{hid}] trying {len(targets)} papers...")
        got_p = 0
        got_w = 0
        with ThreadPoolExecutor(max_workers=6) as ex:
            futs = [ex.submit(fetch_esm_direct, hid, p) for p in targets]
            for fut in as_completed(futs):
                try:
                    _, nw = fut.result()
                    if nw > 0:
                        got_p += 1
                        got_w += nw
                except Exception:
                    pass
        total_new_excel += got_p
        print(f"[boost:{hid}] +{got_p} excel papers (+{got_w} wbs)")

    # Step 2: Dedicated SYPU Ring-3 Nature-portfolio + Springer/BMC search if still < 20 Excel papers
    sypu_h = hub_map["arm4_sypu_ring3"]
    cur_sypu_ex = sum(1 for p in sypu_h["papers"] if p["n_workbooks"] > 0)
    print(f"[sypu] currently {cur_sypu_ex} excel papers")
    if cur_sypu_ex < 20:
        seen_pmids = {str(p["pmid"]) for hh in man["hubs"] for p in hh["papers"]}
        seen_pis = {
            h1.norm_name(p["authors"][-1]["fore"], p["authors"][-1]["last"])
            for p in sypu_h["papers"] if p.get("authors")
        }
        q_nat = (
            '"Shenyang Pharmaceutical University"[Affiliation] AND 2021:2026[dp] AND '
            '(10.1038[aid] OR "Nat Commun"[Journal] OR "Commun Biol"[Journal] OR "Commun Chem"[Journal] '
            'OR "Commun Med"[Journal] OR "Sci Rep"[Journal] OR "Signal Transduct Target Ther"[Journal] '
            'OR "Cell Death Dis"[Journal] OR "Cell Death Discov"[Journal] OR "npj"[Journal] '
            'OR "Nat Nanotechnol"[Journal] OR "Nat Cancer"[Journal] OR "Nat Chem Biol"[Journal])'
        )
        pms = h1.esearch_pmids(q_nat, retmax=300)
        recs = h1.efetch_pubmed_batch(pms)
        cands = []
        for r in recs:
            if h1.is_excluded(r) or r["pmid"] in seen_pmids or not r.get("authors"):
                continue
            la = r["authors"][-1]
            if "shenyang pharmaceutical university" not in " ".join(la["affs"]).lower():
                continue
            pk = h1.norm_name(la["fore"], la["last"])
            if len(pk) < 4 or pk in seen_pis:
                continue
            seen_pis.add(pk)
            r["author_role"] = f"corresponding_last ({la['idx']}/{len(r['authors'])})"
            r["target_pi"] = la["full"]
            r["institution"] = "Shenyang Pharmaceutical University (SYPU)"
            r["hub_id"] = "arm4_sypu_ring3"
            r["has_xml"] = False
            r["xml_path"] = ""
            r["workbooks"] = []
            r["n_workbooks"] = 0
            cands.append(r)
        print(f"[sypu_nat] {len(pms)} esearch -> {len(cands)} new distinct-PI Nature-portfolio candidates")
        if cands:
            added = []
            with ThreadPoolExecutor(max_workers=6) as ex:
                futs = [ex.submit(fetch_esm_direct, "arm4_sypu_ring3", r) for r in cands[:60]]
                for fut in as_completed(futs):
                    try:
                        rr, nw = fut.result()
                        if nw > 0:
                            added.append(rr)
                    except Exception:
                        pass
            sypu_h["papers"].extend(added)
            print(f"[sypu_nat] ADDED {len(added)} Excel papers (+{sum(x['n_workbooks'] for x in added)} wbs)")

    man["boost_elapsed_sec"] = round(time.time() - t0, 1)
    man["updated_at"] = datetime.now(timezone.utc).isoformat()
    with open(MAN_PATH, "w", encoding="utf-8") as f:
        json.dump(man, f, indent=2, ensure_ascii=False)

    print(f"\n[BOOST DONE in {man['boost_elapsed_sec']}s] Final C148 Denominators:")
    for h in man["hubs"]:
        ps = h["papers"]
        ex_p = sum(1 for p in ps if p["n_workbooks"] > 0)
        wbs = sum(p["n_workbooks"] for p in ps)
        xmls = sum(1 for p in ps if p["has_xml"])
        print(f"  {h['hub_id']:28s} | papers={len(ps):3d} | excel_papers={ex_p:2d} | wbs={wbs:3d} | xmls={xmls:2d}")


if __name__ == "__main__":
    main()
