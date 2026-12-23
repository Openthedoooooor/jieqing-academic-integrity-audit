#!/usr/bin/env python3
"""
Cluster C82 Phase 2 (R2): 100% Legal OA Source Data (.xlsx/.xls + MANDATORY .zip/.rar/.7z Archive Unpacking)
& JATS XML Harvester.

Harvests ALL papers from:
  - Hub C82-A1: Lingqiang Zhang (Beijing Institute of Lifeomics, 2016-2026, excl C27 39039255 & C1-C81)
  - Hub C82-A2: Beijing Institute of Lifeomics Independent Ring-3 Baseline (2022-2026, excl Lingqiang Zhang & C1-C81)
  - Hub C82-A3: Yongfeng Jin (ZJU College of Life Sciences, 2016-2026, excl C27 37410725 & C1-C81)
  - Hub C82-B : EVERY >=12-month Hard-Lockout Candidate Paper discovered in Wave-2 Live Omics Sweep!

MANDATORY ARCHIVE UNPACKING:
  - Captures .xlsx, .xls, .zip, .rar, .7z from:
      (1) Nature Portfolio / Springer / EMBO ESM (`static-content.springer.com/esm/...`)
      (2) eLife CDN (`cdn.elifesciences.org/...`)
      (3) AWS S3 `pmc-oa-opendata` bucket listing for all PMCIDs
      (4) NCBI BioC Supplmat JSON file listing (`pmc.ncbi.nlm.nih.gov/articles/instance/{id}/bin/{fn}`)
      (5) JATS XML `<supplementary-material>` / `<media>` `xlink:href` links!
  - Recursively unpacks EVERY downloaded `.zip` (via zipfile) and `.rar`/`.7z` (via `/usr/bin/7z x -y`), up to depth 2,
    extracting ALL nested `.xlsx`/`.xls` files and deduplicating by SHA-256!
  - Logs paywalled / non-OA papers cleanly in `need_institutional_pdf.csv`.
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import os
import re
import socket
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Force IPv4 on R2
_ORIG_GAI = socket.getaddrinfo
def _ipv4_gai(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GAI(host, port, socket.AF_INET, type, proto, flags)
socket.getaddrinfo = _ipv4_gai

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C82_lifeomics_zju_omics_w2")
HUBA_JSON = BASE / "c82_phase1_hubA_portfolio.json"
HUBB_JSON = BASE / "c82_phase1_hubB_omics_w2.json"
DL_XLSX = BASE / "downloads" / "xlsx"
DL_XML = BASE / "downloads" / "xml"

UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0 AcademicAudit/C82"

_SPRINGER_ESM_RE = re.compile(
    r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls|zip|rar|7z)',
    re.I,
)
_ELIFE_FILE_RE = re.compile(
    r'https://cdn\.elifesciences\.org/articles/\d+/[^"\'\s<>]+\.(?:xlsx|xls|zip|rar)',
    re.I,
)
_ARCHIVE_EXTS = (".zip", ".rar", ".7z")
_EXCEL_EXTS = (".xlsx", ".xls")


def _http_get(url: str, timeout: int = 25, max_bytes: int = 60 * 1024 * 1024) -> Tuple[int, bytes]:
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
        ext = os.path.splitext(fn)[1].lower() or ".bin"
        fn = fn[:95] + "_" + hashlib.md5(url.encode()).hexdigest()[:8] + ext
    return fn


def _unpack_archive_recursive(arch_path: Path, out_root: Path, depth: int = 0) -> Tuple[List[Path], int]:
    """Recursively unpack .zip / .rar / .7z (up to depth 2) and return all extracted .xlsx/.xls Paths + archives unpacked count."""
    if depth > 2:
        return [], 0
    ext = arch_path.suffix.lower()
    stem = re.sub(r"[^A-Za-z0-9._-]", "_", arch_path.stem)[:60]
    target_dir = out_root / f"unpacked_d{depth}_{stem}"
    target_dir.mkdir(parents=True, exist_ok=True)
    ok = False
    if ext == ".zip":
        try:
            with zipfile.ZipFile(arch_path, "r") as zf:
                for member in zf.infolist():
                    if member.is_dir():
                        continue
                    ml = member.filename.lower()
                    if "__macosx" in ml or os.path.basename(ml).startswith("._"):
                        continue
                    if not (ml.endswith(_EXCEL_EXTS) or ml.endswith(_ARCHIVE_EXTS)):
                        continue
                    if member.file_size > 40 * 1024 * 1024:
                        continue
                    safe_rel = re.sub(r"[^A-Za-z0-9._/-]", "_", member.filename).lstrip("/")
                    safe_rel = safe_rel.replace("..", "_")
                    dest = target_dir / safe_rel
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    with zf.open(member, "r") as src_f:
                        dest.write_bytes(src_f.read())
                ok = True
        except Exception:
            ok = False
    if not ok:
        # Use /usr/bin/7z for .rar, .7z, or tricky .zip!
        try:
            res = subprocess.run(
                ["/usr/bin/7z", "x", "-y", f"-o{target_dir}", str(arch_path)],
                capture_output=True,
                timeout=45,
            )
            ok = (res.returncode == 0)
        except Exception:
            ok = False

    if not ok:
        return [], 0

    found_excels: List[Path] = []
    unpacked_cnt = 1
    for root_d, _, files in os.walk(target_dir):
        for fn in files:
            if fn.startswith("._") or "__MACOSX" in root_d:
                continue
            fp = Path(root_d) / fn
            fl = fn.lower()
            if fl.endswith(_EXCEL_EXTS) and fp.stat().st_size >= 300:
                found_excels.append(fp)
            elif fl.endswith(_ARCHIVE_EXTS) and fp.stat().st_size >= 100 and depth < 2:
                sub_xl, sub_cnt = _unpack_archive_recursive(fp, target_dir, depth + 1)
                found_excels.extend(sub_xl)
                unpacked_cnt += sub_cnt
    return found_excels, unpacked_cnt


def _extract_xml_supp_urls(xml_path: Path, pmcid: str) -> List[Tuple[str, str]]:
    """Parse JATS XML for supplementary-material/media links (.xlsx/.xls/.zip/.rar)."""
    urls: List[Tuple[str, str]] = []
    if not pmcid.startswith("PMC") or not xml_path.exists():
        return urls
    try:
        txt = xml_path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return urls
    pmc_num = pmcid[3:]
    for m in re.finditer(r'xlink:href=["\']([^"\']+\.(?:xlsx|xls|zip|rar|7z))["\']', txt, re.I):
        href = m.group(1).strip()
        if href.startswith("http"):
            urls.append(("xml_href", href))
        else:
            urls.append(("xml_pmc_bin", f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmc_num}/bin/{urllib.parse.quote(href)}"))
    return urls


def harvest_one_paper(paper: Dict[str, Any]) -> Dict[str, Any]:
    pmid = str(paper["pmid"])
    pmcid = (paper.get("pmcid") or "").strip().upper()
    doi = (paper.get("doi") or "").strip().lower()
    hub = paper["hub"]

    file_urls: List[Tuple[str, str]] = []
    seen_u = set()
    xml_url: Optional[Tuple[str, str]] = None
    paywall_notes: List[str] = []

    def _add_url(src: str, u: str):
        u_clean = u.replace("&amp;", "&").strip()
        if u_clean not in seen_u:
            seen_u.add(u_clean)
            file_urls.append((src, u_clean))

    # 1. Nature Portfolio 10.1038/ -> Springer ESM (.xlsx, .xls, .zip, .rar!)
    if doi.startswith("10.1038/"):
        art_id = doi.split("/", 1)[1]
        code, raw = _http_get(f"https://www.nature.com/articles/{art_id}", timeout=20, max_bytes=4 * 1024 * 1024)
        if code == 200 and raw:
            h = raw.decode("utf-8", errors="replace")
            for u in _SPRINGER_ESM_RE.findall(h):
                _add_url("nature_esm", u)
        else:
            paywall_notes.append(f"nature_html_http_{code}")

    # 2. Springer / BMC / EMBO (10.1186/, 10.1007/, 10.15252/)
    elif doi.startswith("10.1186/") or doi.startswith("10.1007/"):
        url_probe = f"https://link.springer.com/article/{doi}" if doi.startswith("10.1007/") else f"https://doi.org/{doi}"
        code, raw = _http_get(url_probe, timeout=20, max_bytes=4 * 1024 * 1024)
        if code == 200 and raw:
            h = raw.decode("utf-8", errors="replace")
            for u in _SPRINGER_ESM_RE.findall(h):
                _add_url("springer_esm", u)
        else:
            paywall_notes.append(f"springer_html_http_{code}")

    # 3. eLife (10.7554/eLife.*)
    elif doi.startswith("10.7554/elife."):
        elife_id = doi.split("elife.", 1)[1].split(".", 1)[0]
        code, raw = _http_get(f"https://elifesciences.org/articles/{elife_id}", timeout=20, max_bytes=4 * 1024 * 1024)
        if code == 200 and raw:
            h = raw.decode("utf-8", errors="replace")
            for u in _ELIFE_FILE_RE.findall(h):
                _add_url("elife_cdn", u)

    # 4. AWS S3 pmc-oa-opendata (ALL PMCIDs — .xml, .xlsx, .xls, .zip, .rar!)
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
                        elif kl.endswith(_EXCEL_EXTS) or kl.endswith(_ARCHIVE_EXTS):
                            _add_url("s3_pmc_oa", f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(k)}")
            except Exception:
                pass

        # 5. BioC Supplmat JSON file list (includes .xlsx, .xls, .zip, .rar!)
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
                        fl = fns.lower()
                        if fl.endswith(_EXCEL_EXTS) or fl.endswith(_ARCHIVE_EXTS):
                            _add_url(
                                "bioc_pmc",
                                f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{urllib.parse.quote(fns)}",
                            )
            except Exception:
                pass

        # 6. Direct NCBI PMC efetch fallback for XML (fast & reliable — avoids EBI timeout!)
        if not xml_url:
            xml_url = ("ncbi_pmc_efetch", f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid[3:]}&retmode=xml")

    # Download or reuse XML
    xml_saved: Optional[str] = None
    xml_source: str = ""
    existing_hubB_xml = paper.get("xml_path")
    if existing_hubB_xml and Path(existing_hubB_xml).exists() and Path(existing_hubB_xml).stat().st_size > 1000:
        xml_saved = str(existing_hubB_xml)
        xml_source = "hubB_cached_xml"
    elif xml_url:
        src, u = xml_url
        dest = DL_XML / hub / f"{pmid}_{pmcid}.xml"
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

    # Also harvest any .xlsx/.xls/.zip/.rar hrefs declared inside the JATS XML!
    if xml_saved and pmcid:
        for src, u in _extract_xml_supp_urls(Path(xml_saved), pmcid):
            _add_url(src, u)

    # Download spreadsheets & archives (and MANDATORY unpack every .zip/.rar/.7z!)
    xlsx_saved: List[Dict[str, Any]] = []
    archives_unpacked = 0
    seen_sha = set()
    p_dir = DL_XLSX / hub / pmid

    def _register_excel(fp: Path, src: str):
        try:
            raw_b = fp.read_bytes()
        except Exception:
            return
        if len(raw_b) < 300:
            return
        is_zip = raw_b.startswith(b"PK")
        is_ole = raw_b.startswith(b"\xd0\xcf\x11\xe0")
        if not (is_zip or is_ole):
            return
        sha = hashlib.sha256(raw_b).hexdigest()
        if sha in seen_sha:
            return
        seen_sha.add(sha)
        xlsx_saved.append({
            "path": str(fp),
            "name": fp.name,
            "source": src,
            "size": len(raw_b),
            "sha256": sha,
            "fmt": "xlsx" if is_zip else "xls",
        })

    for idx_u, (src, u) in enumerate(file_urls[:30]):
        fn = _safe_fname(u, f"supp_{idx_u}.bin")
        fl = fn.lower()
        dest = p_dir / fn
        data = b""
        if dest.exists() and dest.stat().st_size > 200:
            data = dest.read_bytes()
            src_tag = f"{src}_cached"
        else:
            code, data = _http_get(u, timeout=35, max_bytes=60 * 1024 * 1024)
            if code != 200 or len(data) < 200:
                paywall_notes.append(f"file_{src}_http_{code}:{fn[:30]}")
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            src_tag = src

        if fl.endswith(_ARCHIVE_EXTS):
            # MANDATORY RECURSIVE UNPACK!
            extracted_xls, n_unp = _unpack_archive_recursive(dest, p_dir / "unpacked", depth=0)
            archives_unpacked += n_unp
            for ex_p in extracted_xls:
                _register_excel(ex_p, f"{src_tag}::unpacked_from_{fn}")
        elif fl.endswith(_EXCEL_EXTS):
            _register_excel(dest, src_tag)

    needs_inst = (not xlsx_saved) and (not xml_saved)
    reason_need = ""
    if needs_inst:
        reason_need = "no_pmcid_paywalled_or_non_oa" if not pmcid else (";".join(paywall_notes[:4]) or "pmc_non_oa_or_no_supp")

    return {
        "hub": hub,
        "pi_name": paper.get("pi_name") or paper.get("last_author") or "",
        "pi_role": paper.get("pi_role", ""),
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "pub_year": paper.get("pub_year"),
        "journal": paper.get("journal", ""),
        "title": paper.get("title", ""),
        "is_retracted_pubmed": bool(paper.get("is_retracted_pubmed", False)),
        "is_erratum_pubmed": bool(paper.get("is_erratum_pubmed", False)),
        "lockout_accessions": [
            x["accession"] for x in paper.get("live_checks", [])
            if x.get("status") in ("LOCKED_PRIVATE", "NOT_FOUND_404", "UNRELEASED_404")
        ],
        "file_urls_found": len(file_urls),
        "archives_unpacked": archives_unpacked,
        "xlsx_files": xlsx_saved,
        "xml_path": xml_saved,
        "xml_source": xml_source,
        "needs_institutional_pdf": needs_inst,
        "need_reason": reason_need,
    }


def main() -> None:
    t0 = time.time()
    pA = json.loads(HUBA_JSON.read_text(encoding="utf-8"))
    pB = json.loads(HUBB_JSON.read_text(encoding="utf-8"))

    targets: List[Dict[str, Any]] = []
    seen_pmids = set()

    # 1. All Hub A papers
    for p in pA["papers"]:
        if p["pmid"] not in seen_pmids:
            seen_pmids.add(p["pmid"])
            targets.append(p)

    # 2. All Hub B >=12m hard-lockout candidate papers (for instant real-time cross-modal Source Data audit!)
    lock_set = set(pB.get("lockout_candidate_pmids", []))
    hubB_lock_papers = [p for p in pB["papers"] if p["pmid"] in lock_set]
    for p in hubB_lock_papers:
        if p["pmid"] not in seen_pmids:
            seen_pmids.add(p["pmid"])
            p_copy = dict(p)
            p_copy["hub"] = "Hub_B_Omics_Lockout_W2"
            p_copy["pi_name"] = p.get("last_author", "")
            targets.append(p_copy)

    print(f"=== C82 Phase 2 Harvest + Mandatory Archive Unpacking: {len(targets)} papers (HubA={len(pA['papers'])}, HubB_lockouts={len(hubB_lock_papers)}) ===")
    results: List[Dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(harvest_one_paper, p) for p in targets]
        done = 0
        for fut in as_completed(futs):
            done += 1
            results.append(fut.result())
            if done % 30 == 0 or done == len(targets):
                n_x = sum(1 for r in results if r["xlsx_files"])
                n_w = sum(len(r["xlsx_files"]) for r in results)
                n_a = sum(r["archives_unpacked"] for r in results)
                n_xml = sum(1 for r in results if r["xml_path"])
                print(f"  progress {done}/{len(targets)} | xlsx_papers={n_x} ({n_w} wb) | archives_unpacked={n_a} | xmls={n_xml}")

    results.sort(key=lambda x: (x["hub"], -(x["pub_year"] or 0), x["pmid"]))

    # Write need_institutional_pdf.csv
    need_rows = [r for r in results if r["needs_institutional_pdf"]]
    need_csv = BASE / "need_institutional_pdf.csv"
    with need_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["hub", "pi_name", "pmid", "pmcid", "doi", "pub_year", "journal", "need_reason", "title"])
        for r in need_rows:
            w.writerow([r["hub"], r["pi_name"], r["pmid"], r["pmcid"], r["doi"], r["pub_year"], r["journal"], r["need_reason"], r["title"]])

    by_hub = defaultdict(list)
    for r in results:
        by_hub[r["hub"]].append(r)
    print("\n=== PER-HUB HARVEST SUMMARY ===")
    for h in sorted(by_hub):
        rs = by_hub[h]
        print(
            f"  {h:32s} | papers={len(rs):3d} | xlsx_papers={sum(1 for r in rs if r['xlsx_files']):3d} "
            f"({sum(len(r['xlsx_files']) for r in rs):4d} wb) | archives_unpacked={sum(r['archives_unpacked'] for r in rs):3d} "
            f"| xmls={sum(1 for r in rs if r['xml_path']):3d} | need_pdf={sum(1 for r in rs if r['needs_institutional_pdf']):3d}"
        )

    out_obj = {
        "generated_at_utc": dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_sec": round(time.time() - t0, 2),
        "total_papers": len(results),
        "papers_with_xlsx": sum(1 for r in results if r["xlsx_files"]),
        "total_xlsx_workbooks": sum(len(r["xlsx_files"]) for r in results),
        "total_archives_unpacked": sum(r["archives_unpacked"] for r in results),
        "papers_with_xml": sum(1 for r in results if r["xml_path"]),
        "papers_needing_institutional_pdf": len(need_rows),
        "papers": results,
    }
    (BASE / "c82_phase2_harvest_manifest.json").write_text(json.dumps(out_obj, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nPhase 2 DONE in {out_obj['elapsed_sec']}s")


if __name__ == "__main__":
    main()
