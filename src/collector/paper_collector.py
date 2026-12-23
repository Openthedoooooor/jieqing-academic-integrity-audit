#!/usr/bin/env python3
"""
Legal Open-Access Paper, JATS XML & Supplementary/Source Data Collector.

Resolves metadata via OpenAlex + Crossref + Unpaywall + NCBI PMC ID Converter
(with optional Europe PMC fallback) and downloads legally accessible Open-Access
artifacts into structured per-paper directories:

    {out_dir}/{paper_id}/
        metadata.json
        paper.pdf
        paper.xml
        supp/*          (Nature/Springer Source Data .xlsx/.xls/.csv/.pdf/.zip, PMC S3, BioC)
        checksums.json

Features:
  - Polite per-host rate limiting & exponential backoff retry
  - AWS S3 PMC Open Access (`pmc-oa-opendata`) direct retrieval (no bot-check friction)
  - Nature/Springer `static-content.springer.com/esm/...` Source Data Excel extraction
  - NCBI E-utilities JATS XML & NCBI BioC Supplementary Materials API
  - Strict binary validation (PyMuPDF PDF open check, openpyxl XLSX sheet check, XML parse)
  - SHA-256 checksum manifest + resume-from-checkpoint (`checkpoint.json`)
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

import httpx
from bs4 import BeautifulSoup

try:
    import pymupdf
except ImportError:  # pragma: no cover
    import fitz as pymupdf  # type: ignore

try:
    import openpyxl
except ImportError:  # pragma: no cover
    openpyxl = None  # type: ignore


DEFAULT_MAILTO = os.environ.get("PAPER_AUDIT_MAILTO", "audit@research-integrity.org")
OPENALEX_API_KEY = os.environ.get("OPENALEX_API_KEY", "").strip()
NCBI_API_KEY = os.environ.get("NCBI_API_KEY", "").strip()

ACADEMIC_UA = f"PaperAuditCollector/1.0 (Academic Research Integrity Audit; mailto:{DEFAULT_MAILTO})"
BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)

SUPP_EXTENSIONS = {
    ".xlsx", ".xls", ".csv", ".tsv", ".pdf", ".zip", ".gz", ".tar",
    ".doc", ".docx", ".txt", ".fcs", ".fasta", ".fa", ".json", ".xml",
    ".pptx", ".ppt",
}
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".tif", ".tiff"}

HOST_MIN_INTERVAL = {
    "api.openalex.org": 0.25,
    "api.crossref.org": 0.20,
    "api.unpaywall.org": 0.20,
    "eutils.ncbi.nlm.nih.gov": 0.35,
    "pmc.ncbi.nlm.nih.gov": 0.40,
    "www.ncbi.nlm.nih.gov": 0.35,
    "pmc-oa-opendata.s3.amazonaws.com": 0.08,
    "www.nature.com": 0.60,
    "static-content.springer.com": 0.30,
    "journals.plos.org": 0.40,
    "www.ebi.ac.uk": 0.50,
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def normalize_doi(raw: Optional[str]) -> Optional[str]:
    if not raw:
        return None
    s = raw.strip()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s, flags=re.I)
    s = re.sub(r"^doi:\s*", "", s, flags=re.I).strip()
    return s.lower() if s else None


def normalize_pmcid(raw: Optional[str]) -> Optional[str]:
    if not raw:
        return None
    m = re.search(r"(?:PMC)?(\d+)", str(raw).strip(), re.I)
    return f"PMC{m.group(1)}" if m else None


def normalize_pmid(raw: Optional[str]) -> Optional[str]:
    if not raw:
        return None
    m = re.search(r"(\d+)", str(raw).strip())
    return m.group(1) if m else None


def make_paper_id(doi: Optional[str], pmcid: Optional[str], pmid: Optional[str]) -> str:
    if pmcid:
        return normalize_pmcid(pmcid) or pmcid
    if doi:
        nd = normalize_doi(doi) or doi
        safe = re.sub(r"[^A-Za-z0-9._-]+", "__", nd).strip("_")
        return safe[:120]
    if pmid:
        return f"PMID{normalize_pmid(pmid)}"
    return f"PAPER_{int(time.time())}"


def sanitize_filename(name: str, fallback: str = "file.bin") -> str:
    name = urllib.parse.unquote(name).split("?")[0].split("#")[0]
    name = name.rstrip("/").split("/")[-1]
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("._")
    return name[:160] if name else fallback


def validate_pdf(path: Path) -> Dict[str, Any]:
    """Verify PDF magic header and PyMuPDF page count."""
    if not path.is_file() or path.stat().st_size < 1024:
        return {"valid": False, "reason": "missing_or_too_small"}
    head = path.read_bytes()[:16]
    if b"%PDF-" not in head:
        return {"valid": False, "reason": f"bad_magic:{head[:12]!r}"}
    try:
        doc = pymupdf.open(str(path))
        pages = len(doc)
        doc.close()
        if pages < 1:
            return {"valid": False, "reason": "zero_pages"}
        return {"valid": True, "pages": pages, "size_bytes": path.stat().st_size}
    except Exception as exc:
        return {"valid": False, "reason": f"pymupdf_error:{exc}"}


def validate_xlsx(path: Path) -> Dict[str, Any]:
    """Verify XLSX ZIP signature and sheet readability via openpyxl."""
    if not path.is_file() or path.stat().st_size < 100:
        return {"valid": False, "reason": "missing_or_too_small"}
    head = path.read_bytes()[:8]
    if not head.startswith(b"PK\x03\x04"):
        return {"valid": False, "reason": f"bad_zip_magic:{head[:8]!r}"}
    if openpyxl is None:
        return {"valid": True, "size_bytes": path.stat().st_size, "sheets": []}
    try:
        wb = openpyxl.load_workbook(str(path), read_only=True, data_only=True)
        sheets = list(wb.sheetnames)
        wb.close()
        return {"valid": True, "size_bytes": path.stat().st_size, "sheets": sheets}
    except Exception as exc:
        return {"valid": False, "reason": f"openpyxl_error:{exc}"}


def validate_xml(path: Path) -> Dict[str, Any]:
    """Verify well-formed XML containing JATS article tags."""
    if not path.is_file() or path.stat().st_size < 200:
        return {"valid": False, "reason": "missing_or_too_small"}
    try:
        text_head = path.read_text(encoding="utf-8", errors="replace")[:4000]
        if "<html" in text_head.lower() or "does not allow downloading" in text_head.lower():
            return {"valid": False, "reason": "html_or_restricted_stub"}
        root = ET.parse(str(path)).getroot()
        return {"valid": True, "root_tag": root.tag, "size_bytes": path.stat().st_size}
    except Exception as exc:
        return {"valid": False, "reason": f"xml_parse_error:{exc}"}


class PoliteHttpClient:
    """HTTP client with per-host rate limiting and exponential backoff retries."""

    def __init__(
        self,
        timeout: float = 30.0,
        max_retries: int = 3,
        mailto: str = DEFAULT_MAILTO,
    ) -> None:
        self.timeout = timeout
        self.max_retries = max_retries
        self.mailto = mailto
        self._last_request: Dict[str, float] = {}
        self._client = httpx.Client(follow_redirects=True, timeout=timeout)

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "PoliteHttpClient":
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()

    def _pace(self, url: str) -> None:
        host = urllib.parse.urlparse(url).netloc.lower()
        min_gap = HOST_MIN_INTERVAL.get(host, 0.35)
        now = time.monotonic()
        last = self._last_request.get(host, 0.0)
        wait = min_gap - (now - last)
        if wait > 0:
            time.sleep(wait)
        self._last_request[host] = time.monotonic()

    def get(
        self,
        url: str,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        browser_ua: bool = False,
    ) -> Optional[httpx.Response]:
        hdrs = {"User-Agent": BROWSER_UA if browser_ua else ACADEMIC_UA}
        if headers:
            hdrs.update(headers)
        for attempt in range(self.max_retries):
            self._pace(url)
            try:
                resp = self._client.get(url, headers=hdrs, params=params, timeout=timeout or self.timeout)
                if resp.status_code in (429, 500, 502, 503, 504):
                    if resp.status_code == 429 and "insufficient budget" in resp.text.lower():
                        return resp
                    backoff = min(20.0, (2 ** attempt) * 1.2)
                    ra = resp.headers.get("Retry-After")
                    if ra and ra.isdigit():
                        backoff = min(30.0, float(ra))
                    time.sleep(backoff)
                    continue
                return resp
            except (httpx.TimeoutException, httpx.NetworkError, httpx.RemoteProtocolError):
                if attempt + 1 < self.max_retries:
                    time.sleep(min(12.0, (2 ** attempt) * 1.0))
                else:
                    return None
        return None

    def download_stream(
        self,
        url: str,
        dest: Path,
        max_bytes: int = 120 * 1024 * 1024,
        browser_ua: bool = True,
        expected_not_html: bool = False,
        max_seconds: float = 90.0,
    ) -> Tuple[bool, Dict[str, Any]]:
        """Stream-download URL to dest via atomic temp file, checking size, timeout & HTML traps."""
        hdrs = {"User-Agent": BROWSER_UA if browser_ua else ACADEMIC_UA}
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(dest.suffix + ".part")

        for attempt in range(self.max_retries):
            self._pace(url)
            t0 = time.monotonic()
            try:
                with self._client.stream("GET", url, headers=hdrs, timeout=max(self.timeout, 30.0)) as resp:
                    if resp.status_code in (429, 500, 502, 503, 504):
                        time.sleep(min(15.0, (2 ** attempt) * 1.5))
                        continue
                    if resp.status_code != 200:
                        return False, {"status": resp.status_code, "url": str(resp.url)}
                    ct = (resp.headers.get("content-type") or "").lower()
                    if expected_not_html and "text/html" in ct:
                        return False, {"status": 200, "reason": "html_content_type", "ct": ct}
                    cl = resp.headers.get("content-length")
                    if cl and cl.isdigit() and int(cl) > max_bytes:
                        return False, {"status": 200, "reason": f"exceeds_max_bytes:{cl}"}

                    total = 0
                    first_chunk = b""
                    with tmp.open("wb") as fh:
                        for chunk in resp.iter_bytes(chunk_size=65536):
                            if not chunk:
                                continue
                            if (time.monotonic() - t0) > max_seconds:
                                fh.close()
                                tmp.unlink(missing_ok=True)
                                return False, {"status": 200, "reason": f"download_walltime_exceeded:{max_seconds}s"}
                            if not first_chunk:
                                first_chunk = chunk[:512]
                                if expected_not_html and (
                                    first_chunk.lstrip().lower().startswith(b"<!doctype html")
                                    or first_chunk.lstrip().lower().startswith(b"<html")
                                ):
                                    fh.close()
                                    tmp.unlink(missing_ok=True)
                                    return False, {"status": 200, "reason": "html_body_detected"}
                            total += len(chunk)
                            if total > max_bytes:
                                fh.close()
                                tmp.unlink(missing_ok=True)
                                return False, {"status": 200, "reason": f"stream_exceeded:{max_bytes}"}
                            fh.write(chunk)

                    if total == 0:
                        tmp.unlink(missing_ok=True)
                        return False, {"status": 200, "reason": "empty_body"}

                    tmp.replace(dest)
                    return True, {
                        "status": 200,
                        "final_url": str(resp.url),
                        "content_type": ct,
                        "size_bytes": total,
                        "elapsed_sec": round(time.monotonic() - t0, 2),
                    }
            except (httpx.TimeoutException, httpx.NetworkError, httpx.RemoteProtocolError) as exc:
                tmp.unlink(missing_ok=True)
                if attempt + 1 < self.max_retries:
                    time.sleep(min(15.0, (2 ** attempt) * 1.2))
                else:
                    return False, {"reason": f"network_error:{exc}"}
        return False, {"reason": "retries_exhausted"}


class PaperCollector:
    """Multi-source OA metadata resolver & paper/XML/supplementary file collector."""

    def __init__(
        self,
        out_dir: Path,
        mailto: str = DEFAULT_MAILTO,
        enable_europepmc: bool = False,
        include_s3_figures: bool = False,
        max_supp_files: int = 35,
        max_supp_mb: int = 100,
        timeout: float = 25.0,
    ) -> None:
        self.out_dir = Path(out_dir)
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.mailto = mailto
        self.enable_europepmc = enable_europepmc
        self.include_s3_figures = include_s3_figures
        self.max_supp_files = max_supp_files
        self.max_supp_bytes = max_supp_mb * 1024 * 1024
        self.http = PoliteHttpClient(timeout=timeout, mailto=mailto)
        self.checkpoint_path = self.out_dir / "checkpoint.json"
        self.checkpoint: Dict[str, Any] = self._load_checkpoint()

    def close(self) -> None:
        self.http.close()

    def __enter__(self) -> "PaperCollector":
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()

    def _load_checkpoint(self) -> Dict[str, Any]:
        if self.checkpoint_path.exists():
            try:
                return json.loads(self.checkpoint_path.read_text(encoding="utf-8"))
            except Exception:
                pass
        return {"completed": {}, "updated_at": None}

    def _save_checkpoint(self) -> None:
        self.checkpoint["updated_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        tmp = self.checkpoint_path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(self.checkpoint, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self.checkpoint_path)

    # ---------- Identifier & Metadata Resolution ----------

    def resolve_pmc_ids(self, identifier: str) -> Dict[str, Optional[str]]:
        """Use NCBI PMC ID Converter API to cross-map DOI / PMID / PMCID."""
        url = "https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/"
        params = {"ids": identifier, "format": "json", "tool": "PaperAuditCollector", "email": self.mailto}
        resp = self.http.get(url, params=params, timeout=15.0)
        out: Dict[str, Optional[str]] = {"doi": None, "pmid": None, "pmcid": None}
        if resp is not None and resp.status_code == 200:
            try:
                recs = resp.json().get("records") or []
                if recs and "errmsg" not in recs[0]:
                    rec = recs[0]
                    out["doi"] = normalize_doi(rec.get("doi"))
                    out["pmid"] = normalize_pmid(rec.get("pmid"))
                    out["pmcid"] = normalize_pmcid(rec.get("pmcid"))
            except Exception:
                pass
        return out

    def fetch_openalex_work(
        self,
        doi: Optional[str] = None,
        pmid: Optional[str] = None,
        pmcid: Optional[str] = None,
    ) -> Optional[Dict[str, Any]]:
        """Query OpenAlex single work endpoint."""
        if doi:
            key = f"https://doi.org/{doi}"
        elif pmid:
            key = f"pmid:{pmid}"
        elif pmcid:
            key = f"pmcid:{pmcid}"
        else:
            return None
        url = f"https://api.openalex.org/works/{urllib.parse.quote(key, safe=':/')}"
        params: Dict[str, Any] = {"mailto": self.mailto}
        if OPENALEX_API_KEY:
            params["api_key"] = OPENALEX_API_KEY
        resp = self.http.get(url, params=params, headers={"Accept": "application/json"}, timeout=20.0)
        if resp is not None and resp.status_code == 200:
            try:
                return resp.json()
            except Exception:
                return None
        return None

    def fetch_crossref_work(self, doi: str) -> Optional[Dict[str, Any]]:
        url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
        resp = self.http.get(url, params={"mailto": self.mailto}, headers={"Accept": "application/json"}, timeout=20.0)
        if resp is not None and resp.status_code == 200:
            try:
                return resp.json().get("message")
            except Exception:
                return None
        return None

    def fetch_unpaywall(self, doi: str) -> Optional[Dict[str, Any]]:
        url = f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi, safe='')}"
        resp = self.http.get(url, params={"email": self.mailto}, headers={"Accept": "application/json"}, timeout=15.0)
        if resp is not None and resp.status_code == 200:
            try:
                return resp.json()
            except Exception:
                return None
        return None

    def fetch_europepmc(self, query_id: str) -> Optional[Dict[str, Any]]:
        if not self.enable_europepmc:
            return None
        url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
        resp = self.http.get(
            url,
            params={"query": query_id, "format": "json", "resultType": "core", "pageSize": 1},
            headers={"Accept": "application/json"},
            timeout=10.0,
        )
        if resp is not None and resp.status_code == 200:
            try:
                results = resp.json().get("resultList", {}).get("result", [])
                return results[0] if results else None
            except Exception:
                return None
        return None

    def resolve_metadata(
        self,
        doi: Optional[str] = None,
        pmid: Optional[str] = None,
        pmcid: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Resolve unified paper metadata and candidate OA download URLs."""
        doi = normalize_doi(doi)
        pmid = normalize_pmid(pmid)
        pmcid = normalize_pmcid(pmcid)

        # 1. Cross-map via PMC ID Converter
        seed = pmcid or doi or pmid
        if seed:
            mapped = self.resolve_pmc_ids(seed)
            doi = doi or mapped["doi"]
            pmid = pmid or mapped["pmid"]
            pmcid = pmcid or mapped["pmcid"]

        # 2. OpenAlex
        oa = self.fetch_openalex_work(doi=doi, pmid=pmid, pmcid=pmcid)
        if oa:
            ids = oa.get("ids") or {}
            doi = doi or normalize_doi(ids.get("doi") or oa.get("doi"))
            pmid = pmid or normalize_pmid(ids.get("pmid"))
            pmcid = pmcid or normalize_pmcid(ids.get("pmcid"))
            # Second pass ID converter if OpenAlex found DOI/PMID we didn't have
            if not pmcid and (doi or pmid):
                mapped2 = self.resolve_pmc_ids(doi or pmid)  # type: ignore[arg-type]
                pmcid = pmcid or mapped2["pmcid"]
                pmid = pmid or mapped2["pmid"]

        # 3. Crossref & Unpaywall (if DOI known)
        cr = self.fetch_crossref_work(doi) if doi else None
        upw = self.fetch_unpaywall(doi) if doi else None
        epmc = self.fetch_europepmc(pmcid or (f'DOI:"{doi}"' if doi else f"EXT_ID:{pmid}"))

        # Collect PDF & landing URL candidates in priority order
        pdf_urls: List[str] = []
        landing_urls: List[str] = []

        def _add_unique(lst: List[str], u: Optional[str]) -> None:
            if u and isinstance(u, str) and u.startswith("http") and u not in lst:
                lst.append(u)

        if upw:
            best = upw.get("best_oa_location") or {}
            _add_unique(pdf_urls, best.get("url_for_pdf"))
            _add_unique(landing_urls, best.get("url_for_landing_page"))
            for loc in upw.get("oa_locations") or []:
                _add_unique(pdf_urls, loc.get("url_for_pdf"))
                _add_unique(landing_urls, loc.get("url_for_landing_page"))

        if oa:
            best_oa = oa.get("best_oa_location") or {}
            _add_unique(pdf_urls, best_oa.get("pdf_url"))
            _add_unique(landing_urls, best_oa.get("landing_page_url"))
            for loc in oa.get("locations") or []:
                _add_unique(pdf_urls, loc.get("pdf_url"))
                _add_unique(landing_urls, loc.get("landing_page_url"))

        if cr:
            for lk in cr.get("link") or []:
                if "pdf" in (lk.get("content-type") or "").lower():
                    _add_unique(pdf_urls, lk.get("URL"))
            _add_unique(landing_urls, cr.get("URL"))

        # Publisher-specific canonical direct URLs
        if doi:
            _add_unique(landing_urls, f"https://doi.org/{doi}")
            if doi.startswith("10.1371/journal."):
                _add_unique(pdf_urls, f"https://journals.plos.org/plosone/article/file?id={doi}&type=printable")
            if doi.startswith("10.1038/"):
                art_id = doi.split("/", 1)[1]
                _add_unique(landing_urls, f"https://www.nature.com/articles/{art_id}")
                _add_unique(pdf_urls, f"https://www.nature.com/articles/{art_id}.pdf")
        if pmcid:
            _add_unique(landing_urls, f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/")

        # Extract authors & corresponding authors
        authors: List[Dict[str, Any]] = []
        corresponding_authors: List[str] = []
        if oa:
            for auth in oa.get("authorships") or []:
                a_info = auth.get("author") or {}
                insts = [
                    {"name": i.get("display_name"), "ror": i.get("ror"), "country": i.get("country_code")}
                    for i in (auth.get("institutions") or [])
                ]
                entry = {
                    "name": a_info.get("display_name") or auth.get("raw_author_name"),
                    "openalex_id": a_info.get("id"),
                    "orcid": a_info.get("orcid"),
                    "position": auth.get("author_position"),
                    "is_corresponding": bool(auth.get("is_corresponding")),
                    "institutions": insts,
                }
                authors.append(entry)
                if entry["is_corresponding"] and entry["name"]:
                    corresponding_authors.append(entry["name"])

        title = None
        journal = None
        year = None
        is_retracted = False
        retraction_info: List[Dict[str, Any]] = []
        license_str = None

        if oa:
            title = oa.get("title") or oa.get("display_name")
            year = oa.get("publication_year")
            is_retracted = bool(oa.get("is_retracted"))
            src = (oa.get("primary_location") or {}).get("source") or {}
            journal = src.get("display_name")
            license_str = (oa.get("best_oa_location") or {}).get("license")
        if cr:
            if not title and cr.get("title"):
                title = cr["title"][0]
            if not journal and cr.get("container-title"):
                journal = cr["container-title"][0]
            if not year:
                dp = (cr.get("issued") or {}).get("date-parts") or [[]]
                if dp and dp[0]:
                    year = dp[0][0]
            for upd in cr.get("updated-by") or []:
                if "retract" in str(upd.get("type", "")).lower() or "retract" in str(upd.get("label", "")).lower():
                    is_retracted = True
                    retraction_info.append(upd)
            if cr.get("update-to"):
                retraction_info.extend(cr["update-to"])

        paper_id = make_paper_id(doi, pmcid, pmid)
        return {
            "paper_id": paper_id,
            "doi": doi,
            "pmid": pmid,
            "pmcid": pmcid,
            "openalex_id": oa.get("id") if oa else None,
            "title": title,
            "journal": journal,
            "year": year,
            "is_oa": bool((oa or {}).get("open_access", {}).get("is_oa") or (upw or {}).get("is_oa") or pmcid),
            "oa_status": (oa or {}).get("open_access", {}).get("oa_status") or (upw or {}).get("oa_status"),
            "license": license_str,
            "is_retracted": is_retracted,
            "retraction_info": retraction_info,
            "authors": authors,
            "corresponding_authors": corresponding_authors,
            "pdf_urls": pdf_urls,
            "landing_urls": landing_urls,
            "sources_resolved": {
                "openalex": bool(oa),
                "crossref": bool(cr),
                "unpaywall": bool(upw),
                "europepmc": bool(epmc),
            },
            "resolved_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }

    # ---------- PMC AWS S3 Discovery ----------

    def list_pmc_s3_objects(self, pmcid: str) -> List[Dict[str, Any]]:
        """List all objects for a PMCID in AWS S3 `pmc-oa-opendata` bucket."""
        pmcid = normalize_pmcid(pmcid) or pmcid
        url = "https://pmc-oa-opendata.s3.amazonaws.com/"
        resp = self.http.get(url, params={"list-type": "2", "prefix": f"{pmcid}."}, timeout=15.0)
        if resp is None or resp.status_code != 200:
            return []
        objs: List[Dict[str, Any]] = []
        try:
            root = ET.fromstring(resp.text)
            for contents in root.iter():
                if not contents.tag.endswith("Contents"):
                    continue
                key = None
                size = 0
                for child in contents:
                    if child.tag.endswith("Key"):
                        key = child.text
                    elif child.tag.endswith("Size") and child.text and child.text.isdigit():
                        size = int(child.text)
                if key:
                    objs.append({
                        "key": key,
                        "size": size,
                        "url": f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(key, safe='/')}",
                    })
        except Exception:
            return []
        return objs

    # ---------- Supplementary Link Discovery ----------

    def discover_supp_links_from_html(self, landing_urls: List[str]) -> Tuple[List[str], List[str]]:
        """Scrape open publisher landing pages for citation_pdf_url and supplementary/Source Data links."""
        extra_pdfs: List[str] = []
        supp_urls: List[str] = []
        seen = set()

        # Prioritize nature.com / springer / plos / pmc landing pages
        prioritized = sorted(
            landing_urls,
            key=lambda u: (
                0 if ("nature.com" in u or "springer.com" in u) else
                1 if ("plos.org" in u or "elifesciences.org" in u or "frontiersin.org" in u) else
                2 if "pmc.ncbi.nlm.nih.gov" in u else 3
            ),
        )[:4]

        for lurl in prioritized:
            resp = self.http.get(lurl, browser_ua=True, timeout=20.0)
            if resp is None or resp.status_code != 200:
                continue
            ct = (resp.headers.get("content-type") or "").lower()
            if "html" not in ct:
                continue
            final_url = str(resp.url)
            html = resp.text

            # 1. Springer/Nature ESM direct regex (captures all Source Data .xlsx / .pdf / .zip)
            for m in re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+', html):
                if m not in seen:
                    seen.add(m)
                    supp_urls.append(m)

            soup = BeautifulSoup(html, "lxml")

            # 2. citation_pdf_url meta tag
            for meta in soup.find_all("meta", attrs={"name": re.compile(r"citation_pdf_url", re.I)}):
                content = meta.get("content")
                if content and content.startswith("http") and content not in extra_pdfs:
                    extra_pdfs.append(content)

            # 3. Anchor links pointing to supplementary / source data files
            for a in soup.find_all("a", href=True):
                href = a["href"].strip()
                if not href or href.startswith("#") or href.startswith("mailto:") or href.startswith("javascript:"):
                    continue
                abs_url = urllib.parse.urljoin(final_url, href)
                low = abs_url.lower()
                text_low = (a.get_text(" ", strip=True) or "").lower()
                ext = Path(urllib.parse.urlparse(low).path).suffix
                is_supp_hint = any(
                    kw in low or kw in text_low
                    for kw in (
                        "source data", "supplementary", "moesm", "mmc", "/bin/",
                        "supporting information", "additional file", "asset?id=",
                        "download-file", "elife-", "mediaobjects",
                    )
                )
                if (ext in SUPP_EXTENSIONS and is_supp_hint) or ext in (".xlsx", ".xls", ".csv", ".tsv", ".fcs"):
                    if abs_url not in seen:
                        seen.add(abs_url)
                        supp_urls.append(abs_url)
                elif "journals.plos.org" in low and "article/file?id=" in low and "representation=original" not in low and "type=supplementary" in low:
                    if abs_url not in seen:
                        seen.add(abs_url)
                        supp_urls.append(abs_url)

        return extra_pdfs, supp_urls

    def discover_supp_links_from_bioc(self, pmcid: str) -> List[str]:
        """Query NCBI BioC Supplementary Materials REST API for original_file URLs."""
        pmcid = normalize_pmcid(pmcid) or pmcid
        url = f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{pmcid}/list"
        resp = self.http.get(url, timeout=15.0)
        urls: List[str] = []
        if resp is None or resp.status_code != 200:
            return urls
        try:
            data = resp.json()
            if isinstance(data, list):
                for item in data:
                    orig = item.get("original_file")
                    if orig and isinstance(orig, str) and orig.startswith("http") and orig not in urls:
                        urls.append(orig)
        except Exception:
            pass
        return urls

    def discover_supp_filenames_from_xml(self, xml_path: Path) -> List[str]:
        """Extract supplementary filenames from downloaded JATS XML."""
        names: List[str] = []
        if not xml_path.is_file():
            return names
        try:
            root = ET.parse(str(xml_path)).getroot()
            for el in root.iter():
                tag = el.tag.split("}")[-1].lower()
                if tag in ("supplementary-material", "media", "inline-supplementary-material"):
                    for k, v in el.attrib.items():
                        if k.endswith("href") and v and v not in names:
                            names.append(v)
                    for child in el.iter():
                        for k, v in child.attrib.items():
                            if k.endswith("href") and v and v not in names:
                                names.append(v)
        except Exception:
            pass
        return names

    # ---------- Full Single-Paper Collection ----------

    def _find_in_checkpoint(
        self,
        doi: Optional[str] = None,
        pmid: Optional[str] = None,
        pmcid: Optional[str] = None,
    ) -> Optional[Tuple[str, Dict[str, Any]]]:
        """Instant local checkpoint lookup before making any network API calls."""
        ndoi = normalize_doi(doi)
        npmcid = normalize_pmcid(pmcid)
        npmid = normalize_pmid(pmid)
        completed = self.checkpoint.get("completed", {})
        if npmcid and npmcid in completed:
            return npmcid, completed[npmcid]
        for pid, info in completed.items():
            if ndoi and normalize_doi(info.get("doi")) == ndoi:
                return pid, info
            if npmcid and normalize_pmcid(info.get("pmcid")) == npmcid:
                return pid, info
            if npmid and info.get("pmid") and normalize_pmid(info.get("pmid")) == npmid:
                return pid, info
        return None

    def collect_paper(
        self,
        doi: Optional[str] = None,
        pmid: Optional[str] = None,
        pmcid: Optional[str] = None,
        force: bool = False,
        download_supp: bool = True,
    ) -> Dict[str, Any]:
        """Resolve metadata and download PDF, JATS XML, and supplementary files for one paper."""
        if not force:
            hit = self._find_in_checkpoint(doi=doi, pmid=pmid, pmcid=pmcid)
            if hit is not None:
                cp_pid, cp_summary = hit
                if (self.out_dir / cp_pid / "checksums.json").exists():
                    return {"paper_id": cp_pid, "status": "skipped_checkpoint", "summary": cp_summary}

        meta = self.resolve_metadata(doi=doi, pmid=pmid, pmcid=pmcid)
        paper_id = meta["paper_id"]

        if not force and paper_id in self.checkpoint.get("completed", {}):
            prev = self.checkpoint["completed"][paper_id]
            if (self.out_dir / paper_id / "checksums.json").exists():
                return {"paper_id": paper_id, "status": "skipped_checkpoint", "summary": prev}

        paper_dir = self.out_dir / paper_id
        supp_dir = paper_dir / "supp"
        paper_dir.mkdir(parents=True, exist_ok=True)
        supp_dir.mkdir(parents=True, exist_ok=True)

        # Discover AWS S3 objects if PMCID exists
        s3_objs = self.list_pmc_s3_objects(meta["pmcid"]) if meta.get("pmcid") else []
        meta["pmc_s3_object_count"] = len(s3_objs)

        # Scrape landing pages for citation_pdf_url + supplementary/Source Data links
        extra_pdfs, html_supp_urls = self.discover_supp_links_from_html(meta.get("landing_urls", []))
        for ep in extra_pdfs:
            if ep not in meta["pdf_urls"]:
                meta["pdf_urls"].insert(0, ep)

        # ---- 1. Download paper.xml (JATS XML) ----
        xml_path = paper_dir / "paper.xml"
        xml_info: Dict[str, Any] = {"downloaded": False}

        # Candidate 1a: S3 XML
        s3_xmls = [o for o in s3_objs if o["key"].lower().endswith((".xml", ".nxml"))]
        for obj in s3_xmls:
            ok, dl = self.http.download_stream(obj["url"], xml_path, max_bytes=40 * 1024 * 1024, browser_ua=False)
            if ok:
                val = validate_xml(xml_path)
                if val["valid"]:
                    xml_info = {"downloaded": True, "source": "pmc_s3", "url": obj["url"], **val}
                    break
                xml_path.unlink(missing_ok=True)

        # Candidate 1b: NCBI E-utilities efetch
        if not xml_info["downloaded"] and meta.get("pmcid"):
            pmc_num = meta["pmcid"].replace("PMC", "")
            efetch_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_num}&retmode=xml"
            if NCBI_API_KEY:
                efetch_url += f"&api_key={NCBI_API_KEY}"
            ok, dl = self.http.download_stream(efetch_url, xml_path, max_bytes=40 * 1024 * 1024, browser_ua=False)
            if ok:
                val = validate_xml(xml_path)
                if val["valid"]:
                    xml_info = {"downloaded": True, "source": "ncbi_efetch", "url": efetch_url, **val}
                else:
                    xml_path.unlink(missing_ok=True)

        # ---- 2. Download paper.pdf (CDN-backed publisher OA URLs first, PMC S3 as fallback) ----
        pdf_path = paper_dir / "paper.pdf"
        pdf_info: Dict[str, Any] = {"downloaded": False, "attempts": []}

        pdf_candidates: List[Tuple[str, str]] = []
        for u in meta.get("pdf_urls", []):
            # Skip known bot-challenged endpoints that return HTML wrappers
            if "europepmc.org/backend/ptpmcrender" in u:
                continue
            if "pmc.ncbi.nlm.nih.gov/articles/" in u and "/pdf" in u:
                continue
            pdf_candidates.append(("oa_url", u))
        # S3 PDFs as reliable fallback (exclude obvious supplementary MOESM/supp PDFs)
        for obj in s3_objs:
            kl = obj["key"].lower()
            if kl.endswith(".pdf") and not any(t in kl for t in ("moesm", "supp", "mmc", "appendix")):
                pdf_candidates.append(("pmc_s3", obj["url"]))

        for src_label, url in pdf_candidates:
            ok, dl = self.http.download_stream(
                url, pdf_path, max_bytes=max(self.max_supp_bytes, 45 * 1024 * 1024), browser_ua=True, expected_not_html=True, max_seconds=60.0
            )
            if ok:
                val = validate_pdf(pdf_path)
                if val["valid"]:
                    pdf_info = {"downloaded": True, "source": src_label, "url": url, **val}
                    break
                pdf_info["attempts"].append({"url": url, "reason": val.get("reason")})
                pdf_path.unlink(missing_ok=True)
            else:
                pdf_info["attempts"].append({"url": url, "reason": dl.get("reason") or dl.get("status")})

        # ---- 3. Download Supplementary & Source Data files ----
        supp_records: List[Dict[str, Any]] = []
        if download_supp:
            supp_queue: List[Tuple[str, str, str]] = []  # (source, url, filename)
            seen_urls = set()
            seen_fnames = set()

            # 3a. Nature / Springer / Publisher HTML discovered supp & Source Data Excel files FIRST (fast CDN)
            for u in html_supp_urls:
                fname = sanitize_filename(u)
                if u not in seen_urls and fname.lower() not in seen_fnames:
                    seen_urls.add(u)
                    seen_fnames.add(fname.lower())
                    supp_queue.append(("html_esm", u, fname))

            # 3b. PMC S3 supplementary objects (only filenames not already queued from fast CDN)
            pmcid_lower = (meta.get("pmcid") or "").lower()
            for obj in s3_objs:
                key = obj["key"]
                fname = sanitize_filename(key)
                fl = fname.lower()
                ext = Path(fname).suffix.lower()
                if key.lower().endswith((".xml", ".nxml")):
                    continue
                if pdf_info.get("url") == obj["url"]:
                    continue
                # Skip S3 duplicate of the main article PDF (e.g. PMC10821893.1.pdf)
                if pmcid_lower and fl.startswith(pmcid_lower + ".") and ext == ".pdf" and pdf_info.get("downloaded"):
                    continue
                if fl in seen_fnames:
                    continue
                if ext in SUPP_EXTENSIONS or (self.include_s3_figures and ext in IMAGE_EXTENSIONS):
                    if obj["url"] not in seen_urls:
                        seen_urls.add(obj["url"])
                        seen_fnames.add(fl)
                        supp_queue.append(("pmc_s3", obj["url"], fname))

            # 3c. NCBI BioC Supplementary Materials API
            if meta.get("pmcid"):
                for u in self.discover_supp_links_from_bioc(meta["pmcid"]):
                    fname = sanitize_filename(u)
                    if u not in seen_urls and fname.lower() not in seen_fnames:
                        seen_urls.add(u)
                        seen_fnames.add(fname.lower())
                        supp_queue.append(("ncbi_bioc", u, fname))

            # 3d. JATS XML supplementary filenames (resolve against PMC instance bin if not already covered)
            if xml_info.get("downloaded") and meta.get("pmcid"):
                pmc_num = meta["pmcid"].replace("PMC", "")
                for rel_name in self.discover_supp_filenames_from_xml(xml_path):
                    fname = sanitize_filename(rel_name)
                    if fname.lower() in seen_fnames:
                        continue
                    ext = Path(fname).suffix.lower()
                    if ext in SUPP_EXTENSIONS:
                        u = f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmc_num}/bin/{rel_name}"
                        if u not in seen_urls:
                            seen_urls.add(u)
                            seen_fnames.add(fname.lower())
                            supp_queue.append(("jats_xml_pmc", u, fname))

            # Prioritize Excel/CSV Source Data files first!
            supp_queue.sort(
                key=lambda item: (
                    0 if item[2].lower().endswith((".xlsx", ".xls", ".csv", ".tsv")) else
                    1 if item[2].lower().endswith(".pdf") else
                    2 if item[2].lower().endswith(".zip") else 3,
                    0 if item[0] == "html_esm" else 1,
                    item[2].lower(),
                )
            )

            used_names = set()
            for src_label, url, fname in supp_queue[: self.max_supp_files]:
                # Avoid filename collision
                base = Path(fname).stem
                ext = Path(fname).suffix
                final_name = fname
                idx = 1
                while final_name.lower() in used_names:
                    final_name = f"{base}_{idx}{ext}"
                    idx += 1
                used_names.add(final_name.lower())

                dest = supp_dir / final_name
                ok, dl = self.http.download_stream(
                    url, dest, max_bytes=self.max_supp_bytes, browser_ua=True, expected_not_html=True, max_seconds=45.0
                )
                if not ok:
                    continue

                rec: Dict[str, Any] = {
                    "filename": final_name,
                    "rel_path": f"supp/{final_name}",
                    "source": src_label,
                    "url": url,
                    "size_bytes": dest.stat().st_size,
                    "sha256": sha256_file(dest),
                }
                if ext.lower() == ".xlsx":
                    val = validate_xlsx(dest)
                    if not val["valid"]:
                        dest.unlink(missing_ok=True)
                        continue
                    rec["validation"] = val
                elif ext.lower() == ".pdf":
                    val = validate_pdf(dest)
                    if not val["valid"]:
                        dest.unlink(missing_ok=True)
                        continue
                    rec["validation"] = val
                supp_records.append(rec)

        # ---- 4. Save metadata.json & checksums.json ----
        meta["collection_result"] = {
            "paper_pdf": pdf_info,
            "paper_xml": xml_info,
            "supp_count": len(supp_records),
        }
        meta_path = paper_dir / "metadata.json"
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

        manifest_files: List[Dict[str, Any]] = [
            {"rel_path": "metadata.json", "size_bytes": meta_path.stat().st_size, "sha256": sha256_file(meta_path)}
        ]
        if pdf_info.get("downloaded") and pdf_path.is_file():
            manifest_files.append({
                "rel_path": "paper.pdf",
                "size_bytes": pdf_path.stat().st_size,
                "sha256": sha256_file(pdf_path),
                "pages": pdf_info.get("pages"),
            })
        if xml_info.get("downloaded") and xml_path.is_file():
            manifest_files.append({
                "rel_path": "paper.xml",
                "size_bytes": xml_path.stat().st_size,
                "sha256": sha256_file(xml_path),
            })
        manifest_files.extend(supp_records)

        checksums = {
            "paper_id": paper_id,
            "doi": meta.get("doi"),
            "pmcid": meta.get("pmcid"),
            "pmid": meta.get("pmid"),
            "collected_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "files": manifest_files,
        }
        (paper_dir / "checksums.json").write_text(
            json.dumps(checksums, ensure_ascii=False, indent=2), encoding="utf-8"
        )

        summary = {
            "paper_id": paper_id,
            "doi": meta.get("doi"),
            "pmcid": meta.get("pmcid"),
            "title": meta.get("title"),
            "pdf_ok": bool(pdf_info.get("downloaded")),
            "xml_ok": bool(xml_info.get("downloaded")),
            "supp_count": len(supp_records),
            "dir": str(paper_dir),
        }
        self.checkpoint["completed"][paper_id] = summary
        self._save_checkpoint()
        return {"paper_id": paper_id, "status": "collected", "summary": summary, "checksums": checksums}

    # ---------- Batch / Cohort Collection ----------

    def collect_author_oa_works(self, openalex_author_id: str, max_works: int = 20, force: bool = False) -> List[Dict[str, Any]]:
        """Query OpenAlex for an author's OA works and collect them."""
        aid = openalex_author_id.split("/")[-1]
        url = "https://api.openalex.org/works"
        params: Dict[str, Any] = {
            "filter": f"author.id:{aid},is_oa:true",
            "per-page": min(max_works, 50),
            "sort": "publication_year:desc",
            "mailto": self.mailto,
        }
        if OPENALEX_API_KEY:
            params["api_key"] = OPENALEX_API_KEY
        resp = self.http.get(url, params=params, headers={"Accept": "application/json"}, timeout=25.0)
        results: List[Dict[str, Any]] = []
        if resp is None or resp.status_code != 200:
            return results
        for work in resp.json().get("results", [])[:max_works]:
            ids = work.get("ids") or {}
            res = self.collect_paper(
                doi=ids.get("doi") or work.get("doi"),
                pmid=ids.get("pmid"),
                pmcid=ids.get("pmcid"),
                force=force,
            )
            results.append(res)
        return results

    def collect_from_cohort_json(self, cohort_path: Path, max_per_author: int = 25, force: bool = False) -> List[Dict[str, Any]]:
        """Collect papers from a cohort manifest generated by target_cohort_builder.py."""
        cohort = json.loads(cohort_path.read_text(encoding="utf-8"))
        results: List[Dict[str, Any]] = []
        seen = set()
        for researcher in cohort.get("researchers", []):
            works = researcher.get("oa_works_list", [])[:max_per_author]
            for w in works:
                key = w.get("pmcid") or w.get("doi") or w.get("pmid")
                if not key or key in seen:
                    continue
                seen.add(key)
                results.append(
                    self.collect_paper(doi=w.get("doi"), pmid=w.get("pmid"), pmcid=w.get("pmcid"), force=force)
                )
        return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Legal Open-Access Paper & Supplementary/Source Data Collector")
    parser.add_argument("--out-dir", type=str, required=True, help="Output directory for per-paper folders")
    parser.add_argument("--doi", type=str, default=None, help="Single DOI to collect")
    parser.add_argument("--pmid", type=str, default=None, help="Single PMID to collect")
    parser.add_argument("--pmcid", type=str, default=None, help="Single PMCID to collect")
    parser.add_argument("--author-id", type=str, default=None, help="OpenAlex Author ID (e.g. A5023888391)")
    parser.add_argument("--cohort-json", type=str, default=None, help="Cohort manifest JSON from target_cohort_builder.py")
    parser.add_argument("--max-works", type=int, default=20, help="Max works per author/cohort researcher")
    parser.add_argument("--max-supp-files", type=int, default=35, help="Max supplementary files per paper")
    parser.add_argument("--max-supp-mb", type=int, default=100, help="Max MB per downloaded file")
    parser.add_argument("--include-s3-figures", action="store_true", help="Also download high-res S3 figure JPGs")
    parser.add_argument("--no-supp", action="store_true", help="Skip supplementary files")
    parser.add_argument("--enable-europepmc", action="store_true", help="Enable Europe PMC fallback query")
    parser.add_argument("--force", action="store_true", help="Re-download even if present in checkpoint")
    args = parser.parse_args()

    with PaperCollector(
        out_dir=Path(args.out_dir),
        enable_europepmc=args.enable_europepmc,
        include_s3_figures=args.include_s3_figures,
        max_supp_files=args.max_supp_files,
        max_supp_mb=args.max_supp_mb,
    ) as collector:
        if args.doi or args.pmid or args.pmcid:
            res = collector.collect_paper(
                doi=args.doi,
                pmid=args.pmid,
                pmcid=args.pmcid,
                force=args.force,
                download_supp=not args.no_supp,
            )
            print(json.dumps(res["summary"], ensure_ascii=False, indent=2))
        elif args.author_id:
            res_list = collector.collect_author_oa_works(args.author_id, max_works=args.max_works, force=args.force)
            print(f"[OK] Processed {len(res_list)} works for author {args.author_id}")
        elif args.cohort_json:
            res_list = collector.collect_from_cohort_json(
                Path(args.cohort_json), max_per_author=args.max_works, force=args.force
            )
            print(f"[OK] Processed {len(res_list)} works from cohort {args.cohort_json}")
        else:
            parser.error("Provide at least one of --doi, --pmid, --pmcid, --author-id, or --cohort-json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
