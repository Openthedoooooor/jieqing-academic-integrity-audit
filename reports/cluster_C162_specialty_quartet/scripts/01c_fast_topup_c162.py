#!/usr/bin/env python3
"""Cluster C162 Step 1c: Strict-Timeout Fast Source Data Excel Top-Up + Disk Sync.

- Strictly enforces connect=6s, read=15s timeouts and 30MB max download cap per file
  so no single socket can ever stall.
- First syncs any already-downloaded files in downloads/<hub>/<pmcid>/ back into manifest_c162.json.
- Saves manifest_c162.json incrementally after every single hub.
"""

from __future__ import annotations

import json
import random
import re
import time
import urllib.parse
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

import importlib.util
import requests

WORK = Path.home() / "audit_C162_specialty_quartet"
spec = importlib.util.spec_from_file_location("step1", str(WORK / "01_discover_harvest_c162.py"))
s1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s1)

TARGET_EXCEL_PER_HUB = 15
MAX_FILE_BYTES = 30 * 1024 * 1024

HIGH_EXCEL_JOURNALS = (
    'AND ("Nature communications"[Journal] OR "Communications biology"[Journal] OR '
    '"Nature aging"[Journal] OR "Nature medicine"[Journal] OR '
    '"Cell discovery"[Journal] OR "Communications medicine"[Journal] OR '
    '"Nature cancer"[Journal] OR "Nature metabolism"[Journal] OR '
    '"Signal transduction and targeted therapy"[Journal] OR '
    '"PLoS biology"[Journal] OR "Bone research"[Journal] OR '
    '"Experimental & molecular medicine"[Journal] OR '
    '"BMC medicine"[Journal] OR "Scientific reports"[Journal] OR "eLife"[Journal])'
)

S = requests.Session()
S.headers.update(s1.HEADERS)


def fast_get_bytes(url: str, max_bytes: int = MAX_FILE_BYTES) -> Optional[bytes]:
    try:
        time.sleep(0.15 + random.uniform(0.0, 0.1))
        with S.get(url, timeout=(6, 15), stream=True, allow_redirects=True) as r:
            if r.status_code != 200:
                return None
            cl = r.headers.get("Content-Length")
            if cl and cl.isdigit() and int(cl) > max_bytes:
                return None
            buf = bytearray()
            for chunk in r.iter_content(chunk_size=65536):
                if not chunk:
                    continue
                buf.extend(chunk)
                if len(buf) > max_bytes:
                    return None
            return bytes(buf)
    except Exception:
        return None


def fast_get_text(url: str, params: Optional[dict] = None) -> Optional[str]:
    for attempt in range(2):
        try:
            time.sleep(0.35 + random.uniform(0.05, 0.1))
            r = S.get(url, params=params, timeout=(6, 20), allow_redirects=True)
            if r.status_code == 200:
                return r.text
            if r.status_code in (429, 502, 503, 504):
                time.sleep(1.0 * (attempt + 1))
                continue
            return None
        except Exception:
            time.sleep(0.8)
    return None


def fast_esearch(query: str, retmax: int = 160) -> List[str]:
    txt = fast_get_text(
        f"{s1.EUTILS_BASE}/esearch.fcgi",
        params={"db": "pmc", "term": query, "retmax": str(retmax), "sort": "pub+date", "retmode": "json"},
    )
    if not txt:
        return []
    try:
        ids = json.loads(txt).get("esearchresult", {}).get("idlist", [])
        return [f"PMC{x}" if not str(x).upper().startswith("PMC") else str(x).upper() for x in ids]
    except Exception:
        return []


def fast_efetch_batch(pmcids: List[str]) -> Dict[str, str]:
    import xml.etree.ElementTree as ET
    out: Dict[str, str] = {}
    for i in range(0, len(pmcids), 10):
        chunk = [c.replace("PMC", "") for c in pmcids[i : i + 10]]
        txt = fast_get_text(
            f"{s1.EUTILS_BASE}/efetch.fcgi",
            params={"db": "pmc", "id": ",".join(chunk), "retmode": "xml"},
        )
        if not txt:
            continue
        try:
            root = ET.fromstring(txt)
        except Exception:
            continue
        for art in root.findall(".//article"):
            pmcid = ""
            for aid in art.findall(".//front/article-meta/article-id"):
                if aid.get("pub-id-type") in ("pmc", "pmcid"):
                    pmcid = s1.norm_pmcid(aid.text or "")
                    break
            if pmcid:
                out[pmcid] = ET.tostring(art, encoding="unicode")
    return out


def fast_sn_links(doi: str) -> List[str]:
    if not doi.startswith(("10.1038/", "10.1186/")):
        return []
    url = f"https://www.nature.com/articles/{doi.split('/', 1)[1]}" if doi.startswith("10.1038/") else f"https://doi.org/{doi}"
    html = fast_get_text(url)
    if not html:
        return []
    links = re.findall(
        r'https://(?:static-content\.springer\.com|media\.springernature\.com)/[^\s"\'<>]+?\.(?:xlsx|xls|zip|rar)',
        html,
        re.I,
    )
    seen, out = set(), []
    for u in links:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def fast_dl_and_unpack(url_candidates: List[str], dest_dir: Path, fname_hint: str) -> List[str]:
    saved: List[str] = []
    clean_name = re.sub(r"[^A-Za-z0-9._\-]", "_", fname_hint)[:120]
    for u in url_candidates:
        data = fast_get_bytes(u)
        if not data:
            continue
        kind = s1.is_valid_excel_or_archive(data)
        if not kind:
            continue
        dest_dir.mkdir(parents=True, exist_ok=True)
        out_path = dest_dir / clean_name
        out_path.write_bytes(data)
        if clean_name.lower().endswith(".zip"):
            try:
                unpack_dir = dest_dir / (out_path.stem + "_unpacked")
                unpack_dir.mkdir(parents=True, exist_ok=True)
                with zipfile.ZipFile(out_path, "r") as zf:
                    for member in zf.namelist():
                        ml = member.lower()
                        if ml.endswith((".xlsx", ".xls")) and "__macosx" not in ml:
                            base_m = Path(member).name
                            if not base_m:
                                continue
                            mb = zf.read(member)
                            if s1.is_valid_excel_or_archive(mb):
                                mp = unpack_dir / re.sub(r"[^A-Za-z0-9._\-]", "_", base_m)[:120]
                                mp.write_bytes(mb)
                                saved.append(str(mp))
                saved.append(str(out_path))
                return saved
            except Exception:
                pass
        saved.append(str(out_path))
        return saved
    return saved


def try_download(meta: Dict[str, Any], pdir: Path) -> List[str]:
    dl_files: List[str] = []
    if meta["doi"].startswith(("10.1038/", "10.1186/")):
        sn = fast_sn_links(meta["doi"])
        prioritized = sorted(sn, key=lambda u: (0 if "source" in u.lower() else 1, 0 if u.lower().endswith(".xlsx") else 1, u))[:4]
        for u in prioritized:
            fn = urllib.parse.unquote(u.split("/")[-1].split("?")[0])
            got = fast_dl_and_unpack([u], pdir, fn)
            if got:
                dl_files.extend(got)
                meta["excel_source"] = "springer_nature_direct"
    if not dl_files and meta.get("supp_links"):
        psupp = sorted(
            meta["supp_links"],
            key=lambda s: (0 if "source" in (s["label"] + " " + s["caption"] + " " + s["href"]).lower() else 1,
                           0 if s["href"].lower().endswith(".xlsx") else 1),
        )[:4]
        for s in psupp:
            got = fast_dl_and_unpack(s1.build_download_urls(meta, s["href"]), pdir, Path(s["href"]).name)
            if got:
                dl_files.extend(got)
                meta["excel_source"] = "pmc_supp"
    return sorted(set(dl_files))


def sync_existing_downloads(manifest: Dict[str, Any], excl_dois: Set[str], excl_pmids: Set[str], excl_pmcids: Set[str]) -> None:
    """Attach any valid files already downloaded to disk back into manifest."""
    hub_cfg_map = {h["hub_id"]: h for h in s1.HUBS}
    for h in manifest["hubs"]:
        hid = h["hub_id"]
        hcfg = hub_cfg_map[hid]
        known_pmcs = {p["pmcid"]: p for p in h["papers"]}
        seen_pi = {s1.norm_pi_key(p["last_author"]) for p in h["papers"] if p.get("last_author")}
        dl_root = s1.DL_DIR / hid
        xml_root = s1.XML_DIR / hid
        if not dl_root.exists():
            continue
        synced = 0
        for pdir in sorted(dl_root.iterdir()):
            if not pdir.is_dir():
                continue
            pmcid = pdir.name.upper()
            files = [str(f) for f in pdir.rglob("*") if f.is_file() and f.suffix.lower() in (".xlsx", ".xls", ".zip", ".rar")]
            if not files:
                continue
            if pmcid in known_pmcs:
                if not known_pmcs[pmcid].get("downloaded_files"):
                    known_pmcs[pmcid]["downloaded_files"] = sorted(files)
                    synced += 1
            else:
                xp = xml_root / f"{pmcid}.xml"
                if xp.exists():
                    meta = s1.parse_article_meta(xp.read_text(encoding="utf-8", errors="replace"), hcfg["affil_re"])
                    if not meta["pmcid"]:
                        meta["pmcid"] = pmcid
                    if meta["doi"] in excl_dois or meta["pmid"] in excl_pmids or meta["pmcid"] in excl_pmcids:
                        continue
                    pik = s1.norm_pi_key(meta["last_author"])
                    if pik and pik not in seen_pi and meta["last_author_matches_hub"]:
                        meta["hub_id"] = hid
                        meta["xml_path"] = str(xp)
                        meta["downloaded_files"] = sorted(files)
                        meta["excel_source"] = "synced_from_disk"
                        h["papers"].append(meta)
                        seen_pi.add(pik)
                        synced += 1
        h["selected_ring3_papers"] = len(h["papers"])
        h["excel_papers_downloaded"] = sum(1 for p in h["papers"] if p.get("downloaded_files"))
        if synced:
            print(f"[SYNC] {hid}: synced +{synced} papers -> Excel={h['excel_papers_downloaded']}")


def save_manifest(manifest: Dict[str, Any], excl_dois: Set[str], excl_pmids: Set[str], excl_pmcids: Set[str]) -> None:
    all_dois, all_pmids, all_pmcids = set(), set(), set()
    for h in manifest["hubs"]:
        h["selected_ring3_papers"] = len(h["papers"])
        h["excel_papers_downloaded"] = sum(1 for p in h["papers"] if p.get("downloaded_files"))
        for p in h["papers"]:
            if p.get("doi"):
                all_dois.add(p["doi"])
            if p.get("pmid"):
                all_pmids.add(p["pmid"])
            if p.get("pmcid"):
                all_pmcids.add(p["pmcid"])
    assert len(all_dois & excl_dois) == 0
    assert len(all_pmids & excl_pmids) == 0
    assert len(all_pmcids & excl_pmcids) == 0
    manifest["totals"] = {
        "ring3_papers_total": sum(h["selected_ring3_papers"] for h in manifest["hubs"]),
        "excel_papers_downloaded": sum(h["excel_papers_downloaded"] for h in manifest["hubs"]),
        "workbooks_downloaded": sum(
            len([f for f in p["downloaded_files"] if f.lower().endswith((".xlsx", ".xls"))])
            for h in manifest["hubs"]
            for p in h["papers"]
        ),
    }
    (WORK / "manifest_c162.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")


def main():
    excl = json.loads((WORK / "merged_exclusion_c162.json").read_text(encoding="utf-8"))
    excl_dois = set(excl["dois"])
    excl_pmids = set(excl["pmids"])
    excl_pmcids = set(excl["pmcids"])

    manifest = json.loads((WORK / "manifest_c162.json").read_text(encoding="utf-8"))
    sync_existing_downloads(manifest, excl_dois, excl_pmids, excl_pmcids)
    save_manifest(manifest, excl_dois, excl_pmids, excl_pmcids)

    hub_by_id = {h["hub_id"]: h for h in manifest["hubs"]}

    for hub_cfg in s1.HUBS:
        hid = hub_cfg["hub_id"]
        h = hub_by_id[hid]
        cur_excel = sum(1 for p in h["papers"] if p.get("downloaded_files"))
        if cur_excel >= TARGET_EXCEL_PER_HUB:
            print(f"[{hid}] Already has {cur_excel} Excel papers; done.")
            continue
        print(f"\n=== Fast Top-Up {hid}: cur={cur_excel} -> target={TARGET_EXCEL_PER_HUB} ===")

        seen_pi = {s1.norm_pi_key(p["last_author"]) for p in h["papers"] if p.get("last_author")}
        seen_doi = {p["doi"] for p in h["papers"] if p.get("doi")}
        seen_pmid = {p["pmid"] for p in h["papers"] if p.get("pmid")}
        seen_pmcid = {p["pmcid"] for p in h["papers"] if p.get("pmcid")}

        q = f"{hub_cfg['esearch_query']} {HIGH_EXCEL_JOURNALS}"
        cand_ids = [cid for cid in fast_esearch(q, retmax=180) if cid not in excl_pmcids and cid not in seen_pmcid]
        print(f"[{hid}] {len(cand_ids)} new high-Excel candidates")

        xml_dir = s1.XML_DIR / hid
        dl_dir = s1.DL_DIR / hid
        added = 0
        for start in range(0, min(len(cand_ids), 180), 40):
            if cur_excel + added >= TARGET_EXCEL_PER_HUB:
                break
            chunk = cand_ids[start : start + 40]
            xml_map = fast_efetch_batch(chunk)
            cands = []
            for pmcid in chunk:
                xml_str = xml_map.get(pmcid)
                if not xml_str:
                    continue
                meta = s1.parse_article_meta(xml_str, hub_cfg["affil_re"])
                if not meta["pmcid"]:
                    meta["pmcid"] = pmcid
                if meta["is_retracted_meta"]:
                    continue
                if meta["doi"] in excl_dois or meta["pmid"] in excl_pmids or meta["pmcid"] in excl_pmcids:
                    continue
                if meta["doi"] in seen_doi or meta["pmid"] in seen_pmid or meta["pmcid"] in seen_pmcid:
                    continue
                if not meta["last_author_matches_hub"]:
                    continue
                pik = s1.norm_pi_key(meta["last_author"])
                if not pik or pik in seen_pi:
                    continue
                if not meta["doi"].startswith(("10.1038/", "10.1186/")) and not meta["supp_links"]:
                    continue
                seen_pi.add(pik)
                if meta["doi"]:
                    seen_doi.add(meta["doi"])
                if meta["pmid"]:
                    seen_pmid.add(meta["pmid"])
                seen_pmcid.add(meta["pmcid"])
                meta["hub_id"] = hid
                meta["excel_source"] = "none"
                meta["downloaded_files"] = []
                meta["_xml_str"] = xml_str
                cands.append(meta)

            if not cands:
                continue
            print(f"[{hid}] chunk {start}-{start+40}: downloading {len(cands)} candidates...")
            with ThreadPoolExecutor(max_workers=6) as ex:
                fmap = {ex.submit(try_download, m, dl_dir / m["pmcid"]): m for m in cands}
                for fut in as_completed(fmap):
                    m = fmap[fut]
                    try:
                        got = fut.result()
                    except Exception:
                        got = []
                    if got:
                        xp = xml_dir / f"{m['pmcid']}.xml"
                        xp.write_text(m.pop("_xml_str"), encoding="utf-8")
                        m["xml_path"] = str(xp)
                        m["downloaded_files"] = got
                        h["papers"].append(m)
                        added += 1
                        print(f"  + [{hid}] {m['pmcid']} ({m['journal'][:25]}, PI={m['last_author']}) -> {len(got)} files")
                    else:
                        m.pop("_xml_str", None)

        save_manifest(manifest, excl_dois, excl_pmids, excl_pmcids)
        print(f"[{hid}] SAVED: Ring-3={h['selected_ring3_papers']}, Excel={h['excel_papers_downloaded']}")

    print("\n[FAST TOPUP DONE]", json.dumps(manifest["totals"], indent=2))


if __name__ == "__main__":
    main()
