#!/usr/bin/env python3
"""
Cluster C27 Phase 2: 100% Legal OA Source Data (.xlsx/.xls) & JATS XML Harvester (R2).

Harvests across all 15 untouched withheld-omics Jieqing PIs' 2020-2026 Ring-1 portfolios:
  1. Nature Portfolio (10.1038/) open Springer ESM .xlsx/.xls Source Data & Supp Tables
  2. Springer / BMC (10.1186/, 10.1007/) open Springer ESM .xlsx/.xls Supp Tables
  3. eLife (10.7554/eLife.*) open Source Data .xlsx links
  4. AWS S3 `pmc-oa-opendata` direct listing for ALL PMCIDs (.xml + .xlsx/.xls)
  5. NCBI BioC Supplmat fallback for PMC OA .xlsx/.xls (Adv Sci, PNAS, EMBO, Plant Physiol, etc.)
  6. Europe PMC public fullTextXML fallback when S3 lacks XML
  7. Logs ALL paywalled / non-OA papers lacking open XLSX/XML into `need_institutional_pdf.csv`!
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Force IPv4 on CentOS 8 R2
_ORIG_GAI = socket.getaddrinfo


def _ipv4_gai(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GAI(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_gai

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C27_withheld_omics_crossmodal")
PORTFOLIO_JSON = BASE / "c27_phase1_portfolio.json"
DL_XLSX = BASE / "downloads" / "xlsx"
DL_XML = BASE / "downloads" / "xml"

UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0 AcademicAudit/C27"

_SPRINGER_ESM_RE = re.compile(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls)', re.I)
_ELIFE_XLSX_RE = re.compile(r'https://cdn\.elifesciences\.org/articles/\d+/[^"\'\s<>]+\.xlsx', re.I)


def _http_get(url: str, timeout: int = 25, max_bytes: int = 35 * 1024 * 1024) -> Tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for att in range(2):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                data = resp.read(max_bytes + 1)
                if len(data) > max_bytes:
                    return 413, b""
                return resp.getcode(), data
        except urllib.error.HTTPError as he:
            if he.code in (400, 401, 403, 404, 410, 451):
                return he.code, b""
            if att == 1:
                return he.code, b""
            time.sleep(0.8)
        except Exception:
            if att == 1:
                return 0, b""
            time.sleep(0.9)
    return 0, b""


def _safe_fname(url: str, fallback: str) -> str:
    path_part = urllib.parse.urlparse(url).path
    fn = urllib.parse.unquote(path_part.rsplit("/", 1)[-1]) if "/" in path_part else fallback
    fn = re.sub(r"[^A-Za-z0-9._-]", "_", fn)
    if not fn or len(fn) < 5:
        fn = fallback
    if len(fn) > 120:
        ext = ".xlsx" if fn.lower().endswith(".xlsx") else (".xls" if fn.lower().endswith(".xls") else ".bin")
        fn = fn[:100] + "_" + hashlib.md5(url.encode()).hexdigest()[:8] + ext
    return fn


def harvest_one_paper(paper: Dict[str, Any]) -> Dict[str, Any]:
    pmid = str(paper["pmid"])
    pmcid = (paper.get("pmcid") or "").strip().upper()
    doi = (paper.get("doi") or "").strip().lower()
    pi_id = paper["pi_id"]

    xlsx_urls: List[Tuple[str, str]] = []  # (source, url)
    seen_u = set()
    xml_url: Optional[Tuple[str, str]] = None
    paywall_notes: List[str] = []

    def _add_xlsx(src: str, u: str):
        u_clean = u.replace("&amp;", "&").strip()
        if u_clean not in seen_u:
            seen_u.add(u_clean)
            xlsx_urls.append((src, u_clean))

    # 1. Nature Portfolio 10.1038/ -> public Springer ESM links
    if doi.startswith("10.1038/"):
        art_id = doi.split("/", 1)[1]
        code, raw = _http_get(f"https://www.nature.com/articles/{art_id}", timeout=20, max_bytes=4 * 1024 * 1024)
        if code == 200 and raw:
            html = raw.decode("utf-8", errors="replace")
            for u in _SPRINGER_ESM_RE.findall(html):
                _add_xlsx("nature_esm", u)
        else:
            paywall_notes.append(f"nature_html_http_{code}")

    # 2. Springer / BMC OA (10.1186/, 10.1007/) -> public Springer ESM links
    elif doi.startswith("10.1186/") or doi.startswith("10.1007/"):
        url_probe = f"https://link.springer.com/article/{doi}" if doi.startswith("10.1007/") else f"https://doi.org/{doi}"
        code, raw = _http_get(url_probe, timeout=20, max_bytes=4 * 1024 * 1024)
        if code == 200 and raw:
            html = raw.decode("utf-8", errors="replace")
            for u in _SPRINGER_ESM_RE.findall(html):
                _add_xlsx("springer_esm", u)
        else:
            paywall_notes.append(f"springer_html_http_{code}")

    # 3. eLife (10.7554/eLife.*)
    elif doi.startswith("10.7554/elife."):
        elife_id = doi.split("elife.", 1)[1].split(".", 1)[0]
        code, raw = _http_get(f"https://elifesciences.org/articles/{elife_id}", timeout=20, max_bytes=4 * 1024 * 1024)
        if code == 200 and raw:
            html = raw.decode("utf-8", errors="replace")
            for u in _ELIFE_XLSX_RE.findall(html):
                _add_xlsx("elife_cdn", u)

    # 4. AWS S3 pmc-oa-opendata (ALL PMCIDs — fast & legal open access)
    if pmcid and pmcid.startswith("PMC"):
        code, s3_raw = _http_get(f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}.", timeout=15)
        if code == 200 and s3_raw:
            try:
                root = ET.fromstring(s3_raw)
                for el in root.iter():
                    if el.tag.endswith("Key") and el.text:
                        k = el.text.strip()
                        kl = k.lower()
                        if kl.endswith(".xml") and not xml_url:
                            xml_url = ("s3_pmc_oa", f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(k)}")
                        elif kl.endswith(".xlsx") or kl.endswith(".xls"):
                            _add_xlsx("s3_pmc_oa", f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(k)}")
            except Exception:
                pass

        # 5. BioC Supplmat fallback for PMC OA spreadsheets (Adv Sci, PNAS, EMBO, Plant Physiol, etc.)
        if not xlsx_urls:
            code_bc, bc_raw = _http_get(
                f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{pmcid}/list",
                timeout=12,
            )
            if code_bc == 200 and bc_raw:
                try:
                    flist = json.loads(bc_raw.decode("utf-8", errors="replace"))
                    if isinstance(flist, list):
                        for fn in flist:
                            fns = str(fn)
                            if fns.lower().endswith(".xlsx") or fns.lower().endswith(".xls"):
                                _add_xlsx(
                                    "bioc_pmc",
                                    f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{urllib.parse.quote(fns)}",
                                )
                except Exception:
                    pass

        # 6. Europe PMC public OA fullTextXML fallback if not on S3
        if not xml_url:
            xml_url = ("epmc_oa", f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML")

    # Download XML
    xml_saved: Optional[str] = None
    xml_source: str = ""
    if xml_url:
        src, u = xml_url
        dest = DL_XML / pi_id / f"{pmid}_{pmcid}.xml"
        if dest.exists() and dest.stat().st_size > 1000:
            xml_saved = str(dest)
            xml_source = f"{src}_cached"
        else:
            code, data = _http_get(u, timeout=25, max_bytes=15 * 1024 * 1024)
            if code == 200 and len(data) > 1000 and (b"<article" in data[:4000] or b"<pmc-articleset" in data[:4000]):
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
                xml_saved = str(dest)
                xml_source = src
            else:
                paywall_notes.append(f"xml_{src}_http_{code}")

    # Download spreadsheets (.xlsx / .xls)
    xlsx_saved: List[Dict[str, Any]] = []
    seen_sha = set()
    p_dir = DL_XLSX / pi_id / pmid
    for idx_u, (src, u) in enumerate(xlsx_urls[:25]):  # cap 25 workbooks/paper to stay fast & bounded
        fn = _safe_fname(u, f"supp_{idx_u}.xlsx")
        dest = p_dir / fn
        if dest.exists() and dest.stat().st_size > 500:
            raw_b = dest.read_bytes()
            sha = hashlib.sha256(raw_b).hexdigest()
            if sha not in seen_sha:
                seen_sha.add(sha)
                xlsx_saved.append({"path": str(dest), "name": fn, "source": f"{src}_cached", "size": len(raw_b), "sha256": sha})
            continue
        code, data = _http_get(u, timeout=30, max_bytes=35 * 1024 * 1024)
        if code != 200 or len(data) < 300:
            paywall_notes.append(f"xlsx_{src}_http_{code}:{fn[:30]}")
            continue
        is_zip = data.startswith(b"PK")
        is_ole = data.startswith(b"\xd0\xcf\x11\xe0")
        if not (is_zip or is_ole):
            paywall_notes.append(f"xlsx_non_excel_magic:{fn[:30]}")
            continue
        sha = hashlib.sha256(data).hexdigest()
        if sha in seen_sha:
            continue
        seen_sha.add(sha)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        xlsx_saved.append({"path": str(dest), "name": fn, "source": src, "size": len(data), "sha256": sha, "fmt": "xlsx" if is_zip else "xls"})

    needs_inst = (not xlsx_saved) and (not xml_saved)
    reason_need = ""
    if needs_inst:
        if not pmcid:
            reason_need = "no_pmcid_paywalled_or_non_oa"
        else:
            reason_need = ";".join(paywall_notes[:4]) or "pmc_non_oa_embargoed_or_no_supp"

    return {
        "pi_id": pi_id,
        "pi_name": paper["pi_name"],
        "grant_id": paper["grant_id"],
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "pub_year": paper.get("pub_year"),
        "journal": paper.get("journal", ""),
        "title": paper.get("title", ""),
        "is_seed": bool(paper.get("is_seed", False)),
        "previously_flagged_tag": paper.get("previously_flagged_tag", ""),
        "is_retracted_pubmed": bool(paper.get("is_retracted_pubmed", False)),
        "is_erratum_pubmed": bool(paper.get("is_erratum_pubmed", False)),
        "is_eoc_pubmed": bool(paper.get("is_eoc_pubmed", False)),
        "xlsx_urls_found": len(xlsx_urls),
        "xlsx_files": xlsx_saved,
        "xml_path": xml_saved,
        "xml_source": xml_source,
        "needs_institutional_pdf": needs_inst,
        "need_reason": reason_need,
    }


def main() -> None:
    t0 = time.time()
    p1 = json.loads(PORTFOLIO_JSON.read_text(encoding="utf-8"))
    all_papers: List[Dict[str, Any]] = []
    for pi_id, plist in p1["pi_portfolios"].items():
        all_papers.extend(plist)

    print(f"=== C27 Phase 2 Harvest: {len(all_papers)} Ring-1 papers across {p1['n_pis']} PIs ===")
    results: List[Dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = [ex.submit(harvest_one_paper, p) for p in all_papers]
        done = 0
        for fut in as_completed(futs):
            done += 1
            results.append(fut.result())
            if done % 60 == 0 or done == len(all_papers):
                n_x = sum(1 for r in results if r["xlsx_files"])
                n_w = sum(len(r["xlsx_files"]) for r in results)
                n_xml = sum(1 for r in results if r["xml_path"])
                print(f"  progress {done}/{len(all_papers)} | papers_with_xlsx={n_x} ({n_w} workbooks) | xmls={n_xml}")

    results.sort(key=lambda x: (x["pi_id"], -int(x["is_seed"]), -(x["pub_year"] or 0), x["pmid"]))

    # Write need_institutional_pdf.csv
    need_rows = [r for r in results if r["needs_institutional_pdf"]]
    need_csv = BASE / "need_institutional_pdf.csv"
    with need_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["pi_id", "pi_name", "grant_id", "pmid", "pmcid", "doi", "pub_year", "journal", "is_seed", "need_reason", "title"])
        for r in need_rows:
            w.writerow([r["pi_id"], r["pi_name"], r["grant_id"], r["pmid"], r["pmcid"], r["doi"], r["pub_year"], r["journal"], r["is_seed"], r["need_reason"], r["title"]])

    # Per-PI summary print
    from collections import defaultdict
    by_pi = defaultdict(list)
    for r in results:
        by_pi[r["pi_id"]].append(r)
    print("\n=== PER-PI HARVEST SUMMARY ===")
    for pi_id in sorted(by_pi):
        rs = by_pi[pi_id]
        nx_p = sum(1 for r in rs if r["xlsx_files"])
        nx_f = sum(len(r["xlsx_files"]) for r in rs)
        n_xml = sum(1 for r in rs if r["xml_path"])
        n_need = sum(1 for r in rs if r["needs_institutional_pdf"])
        print(f"  {pi_id:22s} | papers={len(rs):3d} | xlsx_papers={nx_p:2d} ({nx_f:3d} wb) | xmls={n_xml:2d} | paywall/need_pdf={n_need:3d}")

    out_obj = {
        "generated_at_utc": dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_sec": round(time.time() - t0, 2),
        "total_papers": len(results),
        "papers_with_xlsx": sum(1 for r in results if r["xlsx_files"]),
        "total_xlsx_workbooks": sum(len(r["xlsx_files"]) for r in results),
        "papers_with_xml": sum(1 for r in results if r["xml_path"]),
        "papers_needing_institutional_pdf": len(need_rows),
        "papers": results,
    }
    out_path = BASE / "c27_phase2_harvest_manifest.json"
    out_path.write_text(json.dumps(out_obj, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nPhase 2 DONE in {out_obj['elapsed_sec']}s -> {out_path}")
    print(f"  TOTAL: {out_obj['papers_with_xlsx']} papers w/ Excel ({out_obj['total_xlsx_workbooks']} workbooks), {out_obj['papers_with_xml']} OA XMLs, {out_obj['papers_needing_institutional_pdf']} logged in need_institutional_pdf.csv")


if __name__ == "__main__":
    main()
