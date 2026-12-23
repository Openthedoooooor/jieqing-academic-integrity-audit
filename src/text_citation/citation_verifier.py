"""Hallucinated / Fake Citation & Reference Verifier.

Features:
  1. Reference extraction from PDF (PyMuPDF) and JATS XML (lxml), plus direct JSON/dict inputs.
  2. Concurrent async verification via Crossref, DataCite, doi.org Handle API, OpenAlex, and
     PubMed E-utilities with polite User-Agent/mailto headers, concurrency throttling, retries,
     and a persistent SQLite response cache (`citation_cache.sqlite`).
  3. Evidence-graded anomaly detection:
     - L1 (`PHANTOM_DOI`): Syntactically valid DOI returns 404 across Crossref, DataCite, and
       doi.org handle registry.
     - L1 (`DOI_METADATA_MISMATCH`): DOI resolves to a completely different paper
       (title similarity < 0.45 and author mismatch -> LLM citation hallucination).
     - L2 (`UNVERIFIED_REFERENCE`): Reference without DOI whose title + year + first author
       cannot be matched in Crossref, OpenAlex, or PubMed.
     - L2 / L3 (`CITES_RETRACTED_BEFORE_PUBLICATION`, `CITES_RETRACTED_AFTER_PUBLICATION`,
       `CITES_RETRACTED_PAPER`, `CITES_EXPRESSION_OF_CONCERN`): Cross-checked against local
       `retraction_watch.sqlite`, recording whether retracted *before* vs *after* citing paper.
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import os
import re
import sqlite3
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote

import httpx
from rapidfuzz import fuzz

try:
    from .retraction_db import PaperRetractionStatus, RetractionWatchDB
    from .utils import (
        DEFAULT_MAILTO,
        DEFAULT_USER_AGENT,
        DOI_EXTRACT_RE,
        LEVEL_L1,
        LEVEL_L2,
        LEVEL_L3,
        PMID_EXTRACT_RE,
        extract_surname,
        extract_text_from_jats,
        extract_text_from_pdf,
        extract_year,
        normalize_doi,
        normalize_pmid,
        normalize_text_for_match,
        parse_date_to_iso,
        resolve_default_cache_dir,
        resolve_default_data_dir,
    )
except ImportError:  # pragma: no cover
    from retraction_db import PaperRetractionStatus, RetractionWatchDB
    from utils import (
        DEFAULT_MAILTO,
        DEFAULT_USER_AGENT,
        DOI_EXTRACT_RE,
        LEVEL_L1,
        LEVEL_L2,
        LEVEL_L3,
        PMID_EXTRACT_RE,
        extract_surname,
        extract_text_from_jats,
        extract_text_from_pdf,
        extract_year,
        normalize_doi,
        normalize_pmid,
        normalize_text_for_match,
        parse_date_to_iso,
        resolve_default_cache_dir,
        resolve_default_data_dir,
    )


@dataclass
class ReferenceItem:
    ref_id: str
    raw_text: str = ""
    doi: Optional[str] = None
    pmid: Optional[str] = None
    title: Optional[str] = None
    authors: list[str] = field(default_factory=list)
    year: Optional[int] = None
    journal: Optional[str] = None
    extraction_source: str = "input"  # input | jats | pdf

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class CitationFlag:
    level: str  # L1 | L2 | L3
    code: str
    message: str
    evidence: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class APISQLiteCache:
    """Thread-safe persistent SQLite cache for external bibliographic API responses."""

    def __init__(self, cache_path: str | Path | None = None, ttl_seconds: int = 30 * 86400) -> None:
        if cache_path is None:
            cache_path = resolve_default_cache_dir() / "citation_cache.sqlite"
        self.cache_path = Path(cache_path)
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self.ttl_seconds = ttl_seconds
        self._conn = sqlite3.connect(str(self.cache_path), check_same_thread=False)
        self._conn.execute("PRAGMA journal_mode = WAL")
        self._conn.execute("PRAGMA synchronous = NORMAL")
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS api_cache (
                cache_key TEXT PRIMARY KEY,
                source TEXT NOT NULL,
                status_code INTEGER NOT NULL,
                payload_json TEXT NOT NULL,
                created_at REAL NOT NULL
            )
            """
        )
        self._conn.commit()

    def close(self) -> None:
        if self._conn is not None:
            self._conn.close()
            self._conn = None

    @staticmethod
    def _make_key(source: str, query: str) -> str:
        digest = hashlib.sha256(f"{source}::{query}".encode("utf-8")).hexdigest()
        return f"{source}:{digest}"

    def get(self, source: str, query: str) -> Optional[tuple[int, dict[str, Any]]]:
        key = self._make_key(source, query)
        row = self._conn.execute(
            "SELECT status_code, payload_json, created_at FROM api_cache WHERE cache_key = ?",
            (key,),
        ).fetchone()
        if not row:
            return None
        status_code, payload_json, created_at = row
        if time.time() - created_at > self.ttl_seconds:
            return None
        try:
            return status_code, json.loads(payload_json)
        except json.JSONDecodeError:
            return None

    def set(self, source: str, query: str, status_code: int, payload: dict[str, Any]) -> None:
        # Never cache transient server/rate-limit errors (429, 5xx)
        if status_code >= 429 or status_code == 0:
            return
        key = self._make_key(source, query)
        self._conn.execute(
            """
            INSERT OR REPLACE INTO api_cache (cache_key, source, status_code, payload_json, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (key, source, status_code, json.dumps(payload, ensure_ascii=False), time.time()),
        )
        self._conn.commit()


# =============================================================================
# Reference Extraction (JATS XML & PDF)
# =============================================================================

def extract_references_from_jats(xml_path: str | Path) -> tuple[dict[str, str], list[ReferenceItem]]:
    """Extract citing article metadata and structured references from a JATS XML file."""
    from lxml import etree

    article_meta = extract_text_from_jats(xml_path)
    parser = etree.XMLParser(recover=True, remove_comments=True)
    tree = etree.parse(str(xml_path), parser)
    root = tree.getroot()

    refs: list[ReferenceItem] = []
    for idx, ref_el in enumerate(root.findall(".//ref-list//ref"), start=1):
        ref_id = ref_el.get("id") or f"ref_{idx}"
        raw_text = " ".join("".join(ref_el.itertext()).split())

        cit = ref_el.find(".//element-citation")
        if cit is None:
            cit = ref_el.find(".//mixed-citation")
        if cit is None:
            cit = ref_el

        doi = None
        pmid = None
        for pid in cit.findall(".//pub-id"):
            ptype = (pid.get("pub-id-type") or "").lower()
            val = (pid.text or "").strip()
            if ptype == "doi" and not doi:
                doi = normalize_doi(val)
            elif ptype == "pmid" and not pmid:
                pmid = normalize_pmid(val)

        if not doi:
            m_doi = DOI_EXTRACT_RE.search(raw_text)
            if m_doi:
                doi = normalize_doi(m_doi.group(1))
        if not pmid:
            m_pmid = PMID_EXTRACT_RE.search(raw_text)
            if m_pmid:
                pmid = normalize_pmid(m_pmid.group(1))

        title_el = cit.find(".//article-title")
        if title_el is None:
            title_el = cit.find(".//chapter-title")
        title = " ".join("".join(title_el.itertext()).split()) if title_el is not None else None

        source_el = cit.find(".//source")
        journal = " ".join("".join(source_el.itertext()).split()) if source_el is not None else None

        year_el = cit.find(".//year")
        year = extract_year("".join(year_el.itertext())) if year_el is not None else extract_year(raw_text)

        authors: list[str] = []
        for name_el in cit.findall(".//person-group//name"):
            sn = "".join(name_el.find("surname").itertext()).strip() if name_el.find("surname") is not None else ""
            gn = "".join(name_el.find("given-names").itertext()).strip() if name_el.find("given-names") is not None else ""
            full = f"{gn} {sn}".strip() if gn else sn
            if full:
                authors.append(full)
        if not authors:
            for str_name in cit.findall(".//string-name"):
                full = " ".join("".join(str_name.itertext()).split())
                if full:
                    authors.append(full)

        refs.append(
            ReferenceItem(
                ref_id=ref_id,
                raw_text=raw_text,
                doi=doi,
                pmid=pmid,
                title=title,
                authors=authors,
                year=year,
                journal=journal,
                extraction_source="jats",
            )
        )
    return article_meta, refs


_REF_SECTION_RE = re.compile(
    r"^\s*(?:\d+\.?\s+)?(references|bibliography|literature\s+cited|works\s+cited)\s*$",
    re.IGNORECASE | re.MULTILINE,
)
_NUMBERED_REF_START_RE = re.compile(
    r"(?:^|\n)\s*(?:\[(\d{1,4})\]|(\d{1,4})\.)\s+(?=[A-Z\u00C0-\u024F])"
)


def _heuristic_parse_ref_entry(ref_id: str, raw: str) -> ReferenceItem:
    """Parse DOI, PMID, year, heuristic authors, and heuristic title from a raw reference line."""
    clean = " ".join(raw.split())
    doi = None
    m_doi = DOI_EXTRACT_RE.search(clean)
    if m_doi:
        doi = normalize_doi(m_doi.group(1))

    pmid = None
    m_pmid = PMID_EXTRACT_RE.search(clean)
    if m_pmid:
        pmid = normalize_pmid(m_pmid.group(1))

    # Year: prefer parenthesized (2021) or trailing/mid 19xx/20xx
    year = None
    m_py = re.search(r"\(((?:19|20)\d{2})[a-z]?\)", clean)
    if m_py:
        year = int(m_py.group(1))
    else:
        years = [int(y) for y in re.findall(r"\b((?:19|20)\d{2})\b", clean)]
        if years:
            year = years[-1]

    # Heuristic split into segments around period boundaries (avoiding initials like "A. B.")
    # Pattern A: APA style -> Author(s) (YYYY). Title. Journal...
    # Guard against Nature/Vancouver style where (YYYY) appears after the journal name.
    authors: list[str] = []
    title: Optional[str] = None
    m_apa = re.match(r"^(.{3,220}?)\s*\((?:19|20)\d{2}[a-z]?\)\.?\s+(.+?)\.\s+(.+)$", clean)
    apa_valid = (
        m_apa is not None
        and not re.search(r"(?<![A-Z])\.\s+[A-Z]", m_apa.group(1))
        and not re.match(r"^(?:doi|https?://|pmid)", m_apa.group(2).strip(), re.I)
    )
    if apa_valid and m_apa is not None:
        auth_part, title_part = m_apa.group(1).strip(), m_apa.group(2).strip()
        authors = [a.strip() for a in re.split(r",(?=\s+[A-Z])|;|\band\b|&", auth_part) if len(a.strip()) >= 2][:10]
        if 15 <= len(title_part) <= 350:
            title = title_part
    else:
        # Pattern B: Author1, Author2. Title. Journal YYYY; ...
        # Split on sentence breaks followed by a real capitalized word or "A <word>" (not "J. A.")
        parts = re.split(r"(?<!\bet al)\.\s+(?=(?:[A-Z][a-z]|[AI]\s+[a-z]|\"|“))", clean)
        if len(parts) >= 2:
            # Strip trailing doi/url tail from candidate segments
            for idx, seg in enumerate(parts):
                s = re.sub(r"\s+(?:doi|https?://|pmid)\b.*$", "", seg, flags=re.I).strip().strip('"“”.')
                if idx == 0:
                    authors = [a.strip() for a in re.split(r",|;|\band\b|&", s) if len(a.strip()) >= 2][:10]
                elif title is None and 18 <= len(s) <= 350 and not re.match(r"^(?:doi|https?://|pmid)", s, re.I):
                    # Skip author continuation fragments like "Smith, B. C. Jones"
                    if "," not in s or len(s.split()) >= 5:
                        title = s
                        break

    return ReferenceItem(
        ref_id=ref_id,
        raw_text=clean,
        doi=doi,
        pmid=pmid,
        title=title,
        authors=authors,
        year=year,
        extraction_source="pdf",
    )


def extract_references_from_pdf(pdf_path: str | Path) -> list[ReferenceItem]:
    """Extract reference entries from a PDF file using PyMuPDF."""
    full_text = extract_text_from_pdf(pdf_path)
    matches = list(_REF_SECTION_RE.finditer(full_text))
    if not matches:
        # Fallback: scan entire tail 35% of document for DOIs/numbered refs
        ref_block = full_text[int(len(full_text) * 0.65) :]
    else:
        # Use the last occurrence of a References header (avoids Table of Contents)
        ref_block = full_text[matches[-1].end() :]

    # Stop before obvious post-reference sections if any
    stop_m = re.search(
        r"\n\s*(?:supplementary\s+(?:information|materials|figures)|appendix|extended\s+data)\s*\n",
        ref_block,
        re.IGNORECASE,
    )
    if stop_m and stop_m.start() > 500:
        ref_block = ref_block[: stop_m.start()]

    starts = list(_NUMBERED_REF_START_RE.finditer(ref_block))
    refs: list[ReferenceItem] = []

    if len(starts) >= 3:
        for i, m in enumerate(starts):
            num = m.group(1) or m.group(2) or str(i + 1)
            seg_start = m.end()
            seg_end = starts[i + 1].start() if i + 1 < len(starts) else len(ref_block)
            entry = ref_block[seg_start:seg_end].strip()
            if len(entry) >= 15:
                refs.append(_heuristic_parse_ref_entry(f"ref_{num}", entry))
    else:
        # Paragraph-based fallback
        chunks = [c.strip() for c in re.split(r"\n\s*\n", ref_block) if len(c.strip()) >= 25]
        for idx, chunk in enumerate(chunks, start=1):
            if DOI_EXTRACT_RE.search(chunk) or re.search(r"\b(?:19|20)\d{2}\b", chunk):
                refs.append(_heuristic_parse_ref_entry(f"ref_{idx}", chunk))

    return refs


# =============================================================================
# Title & Author Similarity Helpers
# =============================================================================

def compute_title_similarity(cited_title: Optional[str], resolved_title: Optional[str]) -> float:
    """Return title similarity in [0.0, 1.0], resilient to subtitles and punctuation."""
    a = normalize_text_for_match(cited_title)
    b = normalize_text_for_match(resolved_title)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    # Handle subtitle truncation when shorter title is a prefix (e.g., "Main Title" vs "Main Title: Very Long Subtitle...")
    shorter, longer = (a, b) if len(a) <= len(b) else (b, a)
    if len(shorter) >= 20 and longer.startswith(shorter) and (
        (len(shorter) / len(longer)) >= 0.55 or (len(shorter) >= 25 and longer[len(shorter) : len(shorter) + 1] in ("", " "))
    ):
        return 0.95
    r1 = fuzz.ratio(a, b) / 100.0
    r2 = fuzz.token_sort_ratio(a, b) / 100.0
    return round(max(r1, r2), 4)


def check_author_match(
    cited_authors: list[str],
    resolved_authors: list[str],
) -> tuple[str, list[str]]:
    """Compare cited author surnames against resolved author surnames.

    Returns (status, matched_surnames) where status is:
      'matched' | 'mismatch' | 'not_provided'
    """
    cited_surnames = [extract_surname(a) for a in cited_authors if extract_surname(a)]
    resolved_surnames = [extract_surname(a) for a in resolved_authors if extract_surname(a)]

    if not cited_surnames or not resolved_surnames:
        return "not_provided", []

    matched: list[str] = []
    for cs in cited_surnames:
        for rs in resolved_surnames:
            if cs == rs or (len(cs) >= 4 and len(rs) >= 4 and fuzz.ratio(cs, rs) >= 85):
                matched.append(cs)
                break

    if matched:
        return "matched", sorted(set(matched))
    return "mismatch", []


# =============================================================================
# Concurrent Multi-API Verifier
# =============================================================================

class CitationVerifier:
    """Async batch verifier querying Crossref, DataCite, doi.org, OpenAlex, PubMed, and local RW DB."""

    def __init__(
        self,
        retraction_db_path: str | Path | None = None,
        cache_path: str | Path | None = None,
        mailto: str = DEFAULT_MAILTO,
        max_concurrency: int = 8,
        timeout_seconds: float = 20.0,
    ) -> None:
        self.mailto = mailto
        self.headers = {"User-Agent": f"PaperDataIntegrityAudit/1.0 (mailto:{mailto})"}
        self.openalex_api_key = os.environ.get("OPENALEX_API_KEY")
        self.ncbi_api_key = os.environ.get("NCBI_API_KEY")
        self.max_concurrency = max_concurrency
        self.timeout_seconds = timeout_seconds
        self.cache = APISQLiteCache(cache_path)
        self._ncbi_min_interval = 0.12 if self.ncbi_api_key else 0.38
        self._ncbi_last_req = 0.0
        self._ncbi_lock: Optional[asyncio.Lock] = None

        rw_path = Path(retraction_db_path) if retraction_db_path else resolve_default_data_dir() / "retraction_watch.sqlite"
        self.rw_db: Optional[RetractionWatchDB] = RetractionWatchDB(rw_path) if rw_path.exists() else None

    def close(self) -> None:
        self.cache.close()
        if self.rw_db is not None:
            self.rw_db.close()

    def __enter__(self) -> "CitationVerifier":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()

    async def _get_json_cached(
        self,
        client: httpx.AsyncClient,
        sem: asyncio.Semaphore,
        source: str,
        cache_key: str,
        url: str,
        params: Optional[dict[str, Any]] = None,
    ) -> tuple[int, dict[str, Any], bool]:
        """Cached async GET returning (status_code, payload_dict, from_cache).

        status_code == 0 indicates network/timeout failure.
        """
        cached = self.cache.get(source, cache_key)
        if cached is not None:
            return cached[0], cached[1], True

        is_ncbi = source.startswith("pubmed")
        for attempt in range(3):
            if is_ncbi:
                if self._ncbi_lock is None:
                    self._ncbi_lock = asyncio.Lock()
                async with self._ncbi_lock:
                    wait = self._ncbi_min_interval - (time.monotonic() - self._ncbi_last_req)
                    if wait > 0:
                        await asyncio.sleep(wait)
                    self._ncbi_last_req = time.monotonic()
            async with sem:
                try:
                    resp = await client.get(url, params=params, headers=self.headers, timeout=self.timeout_seconds)
                    status = resp.status_code
                    if status == 429 or status >= 500:
                        await asyncio.sleep(0.8 * (2**attempt))
                        continue
                    try:
                        payload = resp.json() if resp.content else {}
                    except ValueError:
                        payload = {}
                    if not isinstance(payload, dict):
                        payload = {"data": payload}
                    self.cache.set(source, cache_key, status, payload)
                    return status, payload, False
                except (httpx.TimeoutException, httpx.TransportError):
                    await asyncio.sleep(0.6 * (2**attempt))
        return 0, {}, False

    # --- Source-specific metadata extractors ---

    async def _fetch_crossref_doi(
        self, client: httpx.AsyncClient, sem: asyncio.Semaphore, doi: str
    ) -> tuple[int, Optional[dict[str, Any]]]:
        url = f"https://api.crossref.org/works/{quote(doi, safe='')}"
        status, data, _ = await self._get_json_cached(
            client, sem, "crossref_doi", doi, url, params={"mailto": self.mailto}
        )
        if status == 200 and isinstance(data.get("message"), dict):
            msg = data["message"]
            titles = msg.get("title") or []
            title = titles[0] if titles else ""
            authors = []
            for a in msg.get("author") or []:
                full = f"{a.get('given', '')} {a.get('family', '')}".strip() or a.get("name", "")
                if full:
                    authors.append(full)
            year = None
            for date_field in ("published-print", "published-online", "issued", "created"):
                parts = (msg.get(date_field) or {}).get("date-parts") or []
                if parts and parts[0] and parts[0][0]:
                    year = int(parts[0][0])
                    break
            return 200, {
                "source": "crossref",
                "doi": normalize_doi(msg.get("DOI")) or doi,
                "title": title,
                "authors": authors,
                "year": year,
                "journal": (msg.get("container-title") or [""])[0],
            }
        return status, None

    async def _fetch_datacite_doi(
        self, client: httpx.AsyncClient, sem: asyncio.Semaphore, doi: str
    ) -> tuple[int, Optional[dict[str, Any]]]:
        url = f"https://api.datacite.org/dois/{quote(doi, safe='')}"
        status, data, _ = await self._get_json_cached(client, sem, "datacite_doi", doi, url)
        if status == 200 and isinstance(data.get("data"), dict):
            attrs = data["data"].get("attributes") or {}
            titles = attrs.get("titles") or []
            title = titles[0].get("title", "") if titles and isinstance(titles[0], dict) else ""
            authors = []
            for c in attrs.get("creators") or []:
                full = c.get("name") or f"{c.get('givenName', '')} {c.get('familyName', '')}".strip()
                if full:
                    authors.append(full)
            year = extract_year(attrs.get("publicationYear"))
            return 200, {
                "source": "datacite",
                "doi": normalize_doi(attrs.get("doi")) or doi,
                "title": title,
                "authors": authors,
                "year": year,
                "journal": attrs.get("publisher") or "",
            }
        return status, None

    async def _check_doi_handle_exists(
        self, client: httpx.AsyncClient, sem: asyncio.Semaphore, doi: str
    ) -> Optional[bool]:
        """Authoritative Handle System check (catches valid mEDRA/CNKI/JaLC DOIs not in Crossref/DataCite)."""
        url = f"https://doi.org/api/handles/{quote(doi, safe='')}"
        status, data, _ = await self._get_json_cached(client, sem, "doi_handle", doi, url)
        if status == 0:
            return None
        code = data.get("responseCode")
        if status == 200 and code == 1:
            return True
        if status == 404 or code in (100, 200):
            return False
        return None

    async def _fetch_pubmed_pmid(
        self, client: httpx.AsyncClient, sem: asyncio.Semaphore, pmid: str
    ) -> tuple[int, Optional[dict[str, Any]]]:
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
        params: dict[str, Any] = {"db": "pubmed", "id": pmid, "retmode": "json", "email": self.mailto}
        if self.ncbi_api_key:
            params["api_key"] = self.ncbi_api_key
        status, data, _ = await self._get_json_cached(client, sem, "pubmed_pmid", pmid, url, params=params)
        if status == 200:
            rec = (data.get("result") or {}).get(str(pmid))
            if isinstance(rec, dict) and rec.get("title") and not rec.get("error"):
                doi = None
                for aid in rec.get("articleids") or []:
                    if aid.get("idtype") == "doi":
                        doi = normalize_doi(aid.get("value"))
                        break
                authors = [a.get("name", "") for a in (rec.get("authors") or []) if a.get("name")]
                return 200, {
                    "source": "pubmed",
                    "pmid": str(pmid),
                    "doi": doi,
                    "title": rec.get("title", "").rstrip("."),
                    "authors": authors,
                    "year": extract_year(rec.get("pubdate")),
                    "journal": rec.get("fulljournalname") or rec.get("source") or "",
                }
            return 404, None
        return status, None

    async def _search_crossref_bib(
        self, client: httpx.AsyncClient, sem: asyncio.Semaphore, ref: ReferenceItem
    ) -> tuple[int, list[dict[str, Any]]]:
        q_parts = [ref.title or ""]
        if ref.authors:
            q_parts.append(extract_surname(ref.authors[0]))
        if ref.year:
            q_parts.append(str(ref.year))
        query = " ".join(p for p in q_parts if p).strip()
        if len(query) < 8:
            return 200, []
        url = "https://api.crossref.org/works"
        params: dict[str, Any] = {"query.title": (ref.title or query), "rows": 8, "mailto": self.mailto}
        if ref.authors:
            sn = extract_surname(ref.authors[0])
            if sn:
                params["query.author"] = sn
        status, data, _ = await self._get_json_cached(client, sem, "crossref_search", query.lower(), url, params=params)
        if status != 200:
            return status, []
        items = (data.get("message") or {}).get("items") or []
        out: list[dict[str, Any]] = []
        for msg in items:
            titles = msg.get("title") or []
            title = titles[0] if titles else ""
            authors = [
                f"{a.get('given', '')} {a.get('family', '')}".strip() or a.get("name", "")
                for a in (msg.get("author") or [])
            ]
            year = None
            for df in ("published-print", "published-online", "issued"):
                dp = (msg.get(df) or {}).get("date-parts") or []
                if dp and dp[0] and dp[0][0]:
                    year = int(dp[0][0])
                    break
            out.append(
                {
                    "source": "crossref",
                    "doi": normalize_doi(msg.get("DOI")),
                    "title": title,
                    "authors": [a for a in authors if a],
                    "year": year,
                }
            )
        return 200, out

    async def _search_openalex_bib(
        self, client: httpx.AsyncClient, sem: asyncio.Semaphore, ref: ReferenceItem
    ) -> tuple[int, list[dict[str, Any]]]:
        query = (ref.title or "").strip()
        if len(query) < 8:
            return 200, []
        url = "https://api.openalex.org/works"
        params: dict[str, Any] = {
            "search": query,
            "per-page": 5,
            "mailto": self.mailto,
            "select": "id,doi,title,publication_year,authorships",
        }
        if self.openalex_api_key:
            params["api_key"] = self.openalex_api_key
        status, data, _ = await self._get_json_cached(client, sem, "openalex_search", query.lower(), url, params=params)
        if status != 200:
            return status, []
        out: list[dict[str, Any]] = []
        for w in data.get("results") or []:
            authors = [
                (au.get("author") or {}).get("display_name", "")
                for au in (w.get("authorships") or [])
            ]
            out.append(
                {
                    "source": "openalex",
                    "openalex_id": w.get("id"),
                    "doi": normalize_doi(w.get("doi")),
                    "title": w.get("title") or "",
                    "authors": [a for a in authors if a],
                    "year": w.get("publication_year"),
                }
            )
        return 200, out

    async def _search_pubmed_bib(
        self, client: httpx.AsyncClient, sem: asyncio.Semaphore, ref: ReferenceItem
    ) -> tuple[int, list[dict[str, Any]]]:
        title = (ref.title or "").strip()
        if len(title) < 10:
            return 200, []
        # Clean punctuation for PubMed title search
        clean_t = re.sub(r"[^A-Za-z0-9\s-]", " ", title)
        clean_t = " ".join(clean_t.split())
        term = f'"{clean_t}"[Title]'
        if ref.authors:
            sn = extract_surname(ref.authors[0])
            if sn:
                term = f"({clean_t}[Title]) AND {sn}[Author]"
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
        params: dict[str, Any] = {
            "db": "pubmed",
            "term": term,
            "retmax": 5,
            "retmode": "json",
            "email": self.mailto,
        }
        if self.ncbi_api_key:
            params["api_key"] = self.ncbi_api_key
        status, data, _ = await self._get_json_cached(client, sem, "pubmed_esearch", term.lower(), url, params=params)
        if status != 200:
            return status, []
        idlist = (data.get("esearchresult") or {}).get("idlist") or []
        if not idlist:
            # Broader title-only retry without author filter
            term2 = f"{clean_t}[Title]"
            params2 = dict(params, term=term2)
            st2, data2, _ = await self._get_json_cached(client, sem, "pubmed_esearch", term2.lower(), url, params=params2)
            if st2 == 200:
                idlist = (data2.get("esearchresult") or {}).get("idlist") or []
        if not idlist:
            return 200, []

        # Fetch summaries for top 3 PMIDs
        out: list[dict[str, Any]] = []
        for pmid in idlist[:3]:
            st_p, rec = await self._fetch_pubmed_pmid(client, sem, pmid)
            if st_p == 200 and rec:
                out.append(rec)
        return 200, out

    @staticmethod
    def _pick_best_candidate(
        ref: ReferenceItem, candidates: list[dict[str, Any]]
    ) -> Optional[tuple[dict[str, Any], float, str, bool]]:
        """Score candidates against ref; return (best_cand, title_sim, author_status, year_ok) or None."""
        best = None
        best_score = -1.0
        for cand in candidates:
            tsim = compute_title_similarity(ref.title, cand.get("title"))
            auth_status, _ = check_author_match(ref.authors, cand.get("authors") or [])
            year_ok = (
                ref.year is None
                or cand.get("year") is None
                or abs(int(ref.year) - int(cand["year"])) <= 1
            )
            composite = (
                tsim
                + (0.30 if auth_status == "matched" else (-0.25 if auth_status == "mismatch" else 0.0))
                + (0.06 if year_ok else -0.10)
            )
            if composite > best_score:
                best_score = composite
                best = (cand, tsim, auth_status, year_ok)

        if best is None:
            return None
        cand, tsim, auth_status, year_ok = best
        # Match acceptance thresholds (reject author mismatch unless virtually exact title + matching year)
        if auth_status == "matched" and tsim >= 0.72:
            return best
        if auth_status == "matched" and tsim >= 0.62 and year_ok:
            return best
        if auth_status == "not_provided" and (tsim >= 0.88 or (tsim >= 0.75 and year_ok)):
            return best
        if auth_status == "mismatch" and tsim >= 0.96 and year_ok:
            return best
        return None

    async def _verify_single_reference(
        self,
        client: httpx.AsyncClient,
        sem: asyncio.Semaphore,
        ref: ReferenceItem,
    ) -> dict[str, Any]:
        flags: list[CitationFlag] = []
        norm_doi = normalize_doi(ref.doi)
        norm_pmid = normalize_pmid(ref.pmid)
        resolved: Optional[dict[str, Any]] = None
        status_label = "unverified"
        title_sim: Optional[float] = None
        author_status: str = "not_provided"

        # Case 1: Syntactically valid DOI provided
        if norm_doi:
            cr_status, cr_rec = await self._fetch_crossref_doi(client, sem, norm_doi)
            if cr_status == 200 and cr_rec:
                resolved = cr_rec
            elif cr_status == 404:
                dc_status, dc_rec = await self._fetch_datacite_doi(client, sem, norm_doi)
                if dc_status == 200 and dc_rec:
                    resolved = dc_rec
                elif dc_status == 404:
                    handle_exists = await self._check_doi_handle_exists(client, sem, norm_doi)
                    if handle_exists is True:
                        status_label = "verified_handle_only"
                    elif handle_exists is False:
                        status_label = "phantom_doi"
                        flags.append(
                            CitationFlag(
                                level=LEVEL_L1,
                                code="PHANTOM_DOI",
                                message=f"Syntactically valid DOI '{norm_doi}' returned 404 across Crossref, DataCite, and doi.org Handle Registry.",
                                evidence={
                                    "doi": norm_doi,
                                    "crossref_status": cr_status,
                                    "datacite_status": dc_status,
                                    "handle_exists": False,
                                },
                            )
                        )
                    else:
                        status_label = "api_unavailable"
                else:
                    status_label = "api_unavailable"
            else:
                status_label = "api_unavailable"

            if resolved:
                status_label = "verified_doi"
                if ref.title and len(normalize_text_for_match(ref.title)) >= 15 and resolved.get("title"):
                    title_sim = compute_title_similarity(ref.title, resolved["title"])
                    author_status, matched_surnames = check_author_match(ref.authors, resolved.get("authors") or [])
                    if title_sim < 0.45:
                        if author_status == "mismatch":
                            status_label = "doi_metadata_mismatch"
                            flags.append(
                                CitationFlag(
                                    level=LEVEL_L1,
                                    code="DOI_METADATA_MISMATCH",
                                    message=(
                                        f"DOI '{norm_doi}' resolves to a completely different paper "
                                        f"(title_similarity={title_sim:.2f} < 0.45, author mismatch)."
                                    ),
                                    evidence={
                                        "doi": norm_doi,
                                        "cited_title": ref.title,
                                        "resolved_title": resolved.get("title"),
                                        "title_similarity": title_sim,
                                        "cited_authors": ref.authors[:5],
                                        "resolved_authors": (resolved.get("authors") or [])[:5],
                                        "author_status": author_status,
                                    },
                                )
                            )
                        elif author_status == "not_provided" and title_sim < 0.38:
                            status_label = "doi_metadata_mismatch"
                            flags.append(
                                CitationFlag(
                                    level=LEVEL_L1,
                                    code="DOI_METADATA_MISMATCH",
                                    message=(
                                        f"DOI '{norm_doi}' resolves to a completely unrelated title "
                                        f"(title_similarity={title_sim:.2f} < 0.38; no matching authors supplied)."
                                    ),
                                    evidence={
                                        "doi": norm_doi,
                                        "cited_title": ref.title,
                                        "resolved_title": resolved.get("title"),
                                        "title_similarity": title_sim,
                                        "author_status": author_status,
                                    },
                                )
                            )
                        else:
                            status_label = "doi_title_mismatch"
                            flags.append(
                                CitationFlag(
                                    level=LEVEL_L2,
                                    code="DOI_TITLE_MISMATCH_SAME_AUTHOR",
                                    message=(
                                        f"DOI '{norm_doi}' title differs markedly (similarity={title_sim:.2f}), "
                                        f"though author status is '{author_status}' (possible wrong paper by same author)."
                                    ),
                                    evidence={
                                        "doi": norm_doi,
                                        "cited_title": ref.title,
                                        "resolved_title": resolved.get("title"),
                                        "title_similarity": title_sim,
                                        "author_status": author_status,
                                        "matched_surnames": matched_surnames,
                                    },
                                )
                            )

        # Case 2: No DOI, try PMID first
        elif norm_pmid:
            pm_status, pm_rec = await self._fetch_pubmed_pmid(client, sem, norm_pmid)
            if pm_status == 200 and pm_rec:
                resolved = pm_rec
                status_label = "verified_pmid"
                if ref.title and pm_rec.get("title"):
                    title_sim = compute_title_similarity(ref.title, pm_rec["title"])
                    author_status, _ = check_author_match(ref.authors, pm_rec.get("authors") or [])
                    if title_sim < 0.45 and author_status == "mismatch":
                        status_label = "pmid_metadata_mismatch"
                        flags.append(
                            CitationFlag(
                                level=LEVEL_L1,
                                code="PMID_METADATA_MISMATCH",
                                message=f"PMID '{norm_pmid}' resolves to a completely different paper (similarity={title_sim:.2f}).",
                                evidence={
                                    "pmid": norm_pmid,
                                    "cited_title": ref.title,
                                    "resolved_title": pm_rec.get("title"),
                                    "title_similarity": title_sim,
                                },
                            )
                        )
            elif pm_status == 404:
                status_label = "unverified_pmid"
                flags.append(
                    CitationFlag(
                        level=LEVEL_L2,
                        code="INVALID_PMID",
                        message=f"PMID '{norm_pmid}' was not found in PubMed.",
                        evidence={"pmid": norm_pmid},
                    )
                )

        # Case 3: No DOI and not yet verified -> Search Crossref, OpenAlex, PubMed
        if not resolved and not norm_doi and ref.title and len(normalize_text_for_match(ref.title)) >= 12:
            apis_ok = 0
            all_candidates: list[dict[str, Any]] = []

            # Try Crossref first (unlimited polite pool)
            cr_st, cr_cands = await self._search_crossref_bib(client, sem, ref)
            if cr_st == 200:
                apis_ok += 1
                all_candidates.extend(cr_cands)

            best = self._pick_best_candidate(ref, all_candidates)
            if not best:
                # Query OpenAlex & PubMed concurrently to exhaust all three authorities
                oa_task = self._search_openalex_bib(client, sem, ref)
                pm_task = self._search_pubmed_bib(client, sem, ref)
                (oa_st, oa_cands), (pm_st, pm_cands) = await asyncio.gather(oa_task, pm_task)
                if oa_st == 200:
                    apis_ok += 1
                    all_candidates.extend(oa_cands)
                if pm_st == 200:
                    apis_ok += 1
                    all_candidates.extend(pm_cands)
                best = self._pick_best_candidate(ref, all_candidates)

            if best:
                cand, title_sim, author_status, _ = best
                resolved = cand
                status_label = f"verified_search_{cand['source']}"
            elif apis_ok >= 2:
                status_label = "unverified_reference"
                flags.append(
                    CitationFlag(
                        level=LEVEL_L2,
                        code="UNVERIFIED_REFERENCE",
                        message=(
                            "Reference without DOI could not be matched by title/year/first author "
                            "across Crossref, OpenAlex, and PubMed."
                        ),
                        evidence={
                            "cited_title": ref.title,
                            "cited_authors": ref.authors[:5],
                            "cited_year": ref.year,
                            "apis_checked_ok": apis_ok,
                            "candidates_inspected": len(all_candidates),
                        },
                    )
                )
            else:
                status_label = "api_unavailable"

        elif not resolved and not norm_doi and not norm_pmid:
            status_label = "insufficient_metadata"

        return {
            "ref_id": ref.ref_id,
            "input_doi": norm_doi,
            "input_pmid": norm_pmid,
            "input_title": ref.title,
            "input_authors": ref.authors[:5],
            "input_year": ref.year,
            "status": status_label,
            "title_similarity": title_sim,
            "author_match_status": author_status,
            "resolved": resolved,
            "retraction": None,
            "flags": [f.to_dict() for f in flags],
        }

    async def verify_references_async(
        self,
        references: list[ReferenceItem | dict[str, Any]],
        citing_pub_date: Optional[str] = None,
    ) -> dict[str, Any]:
        """Concurrently verify all references and cross-check local Retraction Watch DB."""
        t0 = time.perf_counter()
        ref_objs: list[ReferenceItem] = []
        for idx, item in enumerate(references):
            if isinstance(item, ReferenceItem):
                ref_objs.append(item)
            else:
                ref_objs.append(
                    ReferenceItem(
                        ref_id=str(item.get("ref_id") or f"ref_{idx + 1}"),
                        raw_text=str(item.get("raw_text") or ""),
                        doi=item.get("doi"),
                        pmid=str(item["pmid"]) if item.get("pmid") is not None else None,
                        title=item.get("title"),
                        authors=list(item.get("authors") or []),
                        year=extract_year(item.get("year")),
                        journal=item.get("journal"),
                        extraction_source=str(item.get("extraction_source") or "input"),
                    )
                )

        sem = asyncio.Semaphore(self.max_concurrency)
        self._ncbi_lock = asyncio.Lock()
        async with httpx.AsyncClient(follow_redirects=True) as client:
            tasks = [self._verify_single_reference(client, sem, r) for r in ref_objs]
            results = await asyncio.gather(*tasks)

        # Batch Retraction Watch check using both input AND resolved DOIs/PMIDs/titles
        citing_iso = parse_date_to_iso(citing_pub_date)
        if self.rw_db is not None and results:
            rw_queries = []
            for r in results:
                res_meta = r.get("resolved") or {}
                rw_queries.append(
                    {
                        "ref_id": r["ref_id"],
                        "doi": r["input_doi"] or res_meta.get("doi"),
                        "pmid": r["input_pmid"] or res_meta.get("pmid"),
                        "title": res_meta.get("title") or r["input_title"],
                    }
                )
            rw_report = self.rw_db.check_references(rw_queries, citing_pub_date=citing_iso)
            rw_by_id = {f["ref_id"]: f for f in rw_report["flagged_references"]}

            for r in results:
                hit = rw_by_id.get(r["ref_id"])
                if not hit:
                    continue
                r["retraction"] = hit
                eff = hit["effective_status"]
                timing = hit["timing_relation"]
                rdate = hit.get("earliest_retraction_date")

                if eff == "retracted":
                    if timing == "retracted_before_citing":
                        lvl = LEVEL_L2
                        code = "CITES_RETRACTED_BEFORE_PUBLICATION"
                        msg = (
                            f"Cited paper was retracted on {rdate}, BEFORE citing paper publication ({citing_iso})."
                        )
                    elif timing == "retracted_after_citing":
                        lvl = LEVEL_L3
                        code = "CITES_RETRACTED_AFTER_PUBLICATION"
                        msg = (
                            f"Cited paper was retracted on {rdate}, AFTER citing paper publication ({citing_iso})."
                        )
                    else:
                        lvl = LEVEL_L2
                        code = "CITES_RETRACTED_PAPER"
                        msg = f"Cited paper is retracted in Retraction Watch (retraction_date={rdate}, citing_pub_date unknown)."
                else:
                    lvl = LEVEL_L3
                    code = "CITES_EXPRESSION_OF_CONCERN"
                    msg = f"Cited paper has an Expression of Concern in Retraction Watch (date={rdate})."

                r["flags"].append(
                    CitationFlag(
                        level=lvl,
                        code=code,
                        message=msg,
                        evidence={
                            "effective_status": eff,
                            "earliest_retraction_date": rdate,
                            "citing_pub_date": citing_iso,
                            "timing_relation": timing,
                            "reasons": hit.get("reasons", []),
                            "matched_by": hit.get("matched_by"),
                        },
                    ).to_dict()
                )

        # Aggregate summary counts
        l1_count = sum(1 for r in results for f in r["flags"] if f["level"] == LEVEL_L1)
        l2_count = sum(1 for r in results for f in r["flags"] if f["level"] == LEVEL_L2)
        l3_count = sum(1 for r in results for f in r["flags"] if f["level"] == LEVEL_L3)
        by_code: dict[str, int] = {}
        for r in results:
            for f in r["flags"]:
                by_code[f["code"]] = by_code.get(f["code"], 0) + 1

        elapsed = round(time.perf_counter() - t0, 3)
        return {
            "citing_pub_date": citing_iso,
            "elapsed_seconds": elapsed,
            "summary": {
                "total_references": len(results),
                "verified_clean": sum(1 for r in results if not r["flags"] and r["status"].startswith("verified")),
                "flagged_references": sum(1 for r in results if r["flags"]),
                "l1_flags": l1_count,
                "l2_flags": l2_count,
                "l3_flags": l3_count,
                "by_flag_code": by_code,
            },
            "references": results,
        }

    def verify_references(
        self,
        references: list[ReferenceItem | dict[str, Any]],
        citing_pub_date: Optional[str] = None,
    ) -> dict[str, Any]:
        return asyncio.run(self.verify_references_async(references, citing_pub_date=citing_pub_date))

    def verify_file(
        self,
        file_path: str | Path,
        citing_pub_date: Optional[str] = None,
    ) -> dict[str, Any]:
        """Extract references from a PDF or JATS XML file and verify them end-to-end."""
        p = Path(file_path)
        suffix = p.suffix.lower()
        article_meta: dict[str, str] = {}
        if suffix in {".xml", ".nxml", ".jats"}:
            article_meta, refs = extract_references_from_jats(p)
            if not citing_pub_date and article_meta.get("pub_date"):
                citing_pub_date = article_meta["pub_date"]
        elif suffix == ".pdf":
            refs = extract_references_from_pdf(p)
        elif suffix == ".json":
            raw = json.loads(p.read_text(encoding="utf-8"))
            refs = raw if isinstance(raw, list) else raw.get("references", [])
        else:
            raise ValueError(f"Unsupported input format for citation verification: {p.suffix}")

        report = self.verify_references(refs, citing_pub_date=citing_pub_date)
        report["input_file"] = str(p)
        if article_meta:
            report["article_metadata"] = {
                k: v for k, v in article_meta.items() if k in {"title", "doi", "pmid", "pub_date"}
            }
        return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Hallucinated / Fake Citation & Reference Verifier")
    parser.add_argument("--input", type=Path, help="Input PDF, JATS XML (.xml/.nxml), or JSON list of references")
    parser.add_argument("--doi", action="append", help="Quick check one or more DOIs directly")
    parser.add_argument("--citing-date", help="Citing paper publication date (YYYY-MM-DD or YYYY)")
    parser.add_argument("--rw-db", type=Path, default=None, help="Path to retraction_watch.sqlite")
    parser.add_argument("--cache", type=Path, default=None, help="Path to citation_cache.sqlite")
    parser.add_argument("--out", type=Path, default=None, help="Optional output JSON report path")
    args = parser.parse_args()

    with CitationVerifier(retraction_db_path=args.rw_db, cache_path=args.cache) as verifier:
        if args.input:
            report = verifier.verify_file(args.input, citing_pub_date=args.citing_date)
        elif args.doi:
            refs = [{"ref_id": f"doi_{i+1}", "doi": d} for i, d in enumerate(args.doi)]
            report = verifier.verify_references(refs, citing_pub_date=args.citing_date)
        else:
            parser.error("Provide either --input or --doi")
            return

    out_str = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(out_str, encoding="utf-8")
        print(f"Saved report to {args.out}")
    else:
        print(out_str)


if __name__ == "__main__":
    main()
