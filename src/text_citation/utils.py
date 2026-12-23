"""Shared utilities for text, citation, retraction, and author auditing."""

from __future__ import annotations

import os
import re
import unicodedata
from datetime import datetime
from pathlib import Path
from typing import Optional

# Evidence severity levels aligned with Phase 1 Fraud Taxonomy
LEVEL_L1 = "L1"  # High-certainty objective technical anomaly
LEVEL_L2 = "L2"  # Moderate-to-high suspicion requiring source verification
LEVEL_L3 = "L3"  # Triage / contextual risk indicator (never standalone misconduct proof)

DEFAULT_R2_BASE = Path("/home/auditor/10T3/paper_audit/text_citation")
DEFAULT_MAILTO = os.environ.get("AUDIT_MAILTO", "integrity-audit@research-verify.org")
DEFAULT_USER_AGENT = f"PaperDataIntegrityAudit/1.0 (mailto:{DEFAULT_MAILTO})"

DOI_URL_PREFIX_RE = re.compile(
    r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*|doi\s+)",
    re.IGNORECASE,
)
DOI_SYNTAX_RE = re.compile(r"^10\.\d{4,9}/[^\s]+$")
DOI_EXTRACT_RE = re.compile(
    r"(?:https?://(?:dx\.)?doi\.org/|doi:\s*)?(10\.\d{4,9}/(?:[^\s\"'<>\]\)]+|\([^\s\"'<>\]\)]+\))+)",
    re.IGNORECASE,
)
PMID_EXTRACT_RE = re.compile(
    r"(?:PMID|PubMed\s*ID)\s*[:#]?\s*(\d{5,9})\b",
    re.IGNORECASE,
)

INVALID_DOI_TOKENS = {
    "",
    "unavailable",
    "none",
    "n/a",
    "na",
    "null",
    "0",
    "-",
    "not available",
    "unknown",
}


def resolve_default_data_dir() -> Path:
    """Resolve the default data directory (env override > R2 canonical path > local sibling)."""
    env_dir = os.environ.get("TEXT_CITATION_DATA_DIR")
    if env_dir:
        return Path(env_dir)
    r2_data = DEFAULT_R2_BASE / "data"
    if r2_data.exists():
        return r2_data
    return Path(__file__).resolve().parent / "data"


def resolve_default_cache_dir() -> Path:
    """Resolve the default cache directory."""
    env_dir = os.environ.get("TEXT_CITATION_CACHE_DIR")
    if env_dir:
        return Path(env_dir)
    r2_cache = DEFAULT_R2_BASE / "cache"
    if r2_cache.exists():
        return r2_cache
    return Path(__file__).resolve().parent / "cache"


def normalize_doi(raw: Optional[str]) -> Optional[str]:
    """Normalize a DOI string to canonical lowercase `10.xxxx/...` or return None if invalid."""
    if not raw:
        return None
    s = raw.strip()
    if not s:
        return None
    s = DOI_URL_PREFIX_RE.sub("", s).strip()
    # Normalize Unicode minus/en-dash/em-dash typesetting artifacts (e.g. Wiley JATS XML '−') to ASCII '-'
    s = s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
    # Strip trailing sentence punctuation often attached in bibliographies
    while s and s[-1] in ".,;:)]}>\"'":
        # Preserve balanced parentheses inside DOIs like 10.1002/(SICI)...
        if s[-1] == ")" and s.count("(") >= s.count(")"):
            break
        s = s[:-1]
    s = s.strip().lower()
    if s in INVALID_DOI_TOKENS:
        return None
    if not DOI_SYNTAX_RE.match(s):
        return None
    return s


def is_syntactically_valid_doi(raw: Optional[str]) -> bool:
    """Return True if raw string normalizes to a syntactically valid DOI."""
    return normalize_doi(raw) is not None


def normalize_pmid(raw: Optional[str]) -> Optional[str]:
    """Normalize PubMed ID to numeric string or None."""
    if raw is None:
        return None
    s = str(raw).strip()
    if not s or s == "0":
        return None
    m = re.search(r"\b(\d{5,10})\b", s)
    if not m:
        return None
    val = m.group(1)
    return None if val == "0" else val


def strip_accents(text: str) -> str:
    """Fold Unicode accents/diacritics to ASCII equivalents where possible."""
    if not text:
        return ""
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def normalize_text_for_match(text: Optional[str]) -> str:
    """Normalize a title or string for fuzzy/exact comparison."""
    if not text:
        return ""
    s = strip_accents(text).lower()
    # Remove HTML/XML tags if present
    s = re.sub(r"<[^>]+>", " ", s)
    # Replace non-alphanumeric with spaces
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return " ".join(s.split())


def normalize_person_name(name: Optional[str]) -> str:
    """Normalize an author name for lookup/matching (lowercase, ASCII-folded, single spaces)."""
    if not name:
        return ""
    s = strip_accents(name).lower()
    s = re.sub(r"[^\w\s-]", " ", s)
    s = s.replace("-", " ").replace("_", " ")
    return " ".join(s.split())


def extract_surname(author_name: Optional[str]) -> str:
    """Extract normalized surname from either 'First Last' or 'Last, First' or 'Last F' formats."""
    if not author_name:
        return ""
    raw = strip_accents(author_name).strip()
    if not raw:
        return ""
    if "," in raw:
        # "Zhang, Wei" or "Lesne, S."
        surname = raw.split(",", 1)[0].strip()
        tokens = re.findall(r"[A-Za-z]+", surname)
        return " ".join(tokens).lower()
    # Clean punctuation
    tokens = re.findall(r"[A-Za-z]+", raw)
    if not tokens:
        return ""
    if len(tokens) == 1:
        return tokens[0].lower()
    # Detect Vancouver style "Lesne S" or "Zhang W" or "Smith JA" (last token is 1-3 uppercase initials)
    raw_tokens = re.findall(r"[A-Za-z]+", raw)
    if len(raw_tokens) >= 2:
        last_tok = raw_tokens[-1]
        first_tok = raw_tokens[0]
        if len(last_tok) <= 3 and last_tok.isupper() and len(first_tok) > 1 and not first_tok.isupper():
            return first_tok.lower()
    # Standard "First Middle Last"
    return tokens[-1].lower()


def parse_date_to_iso(raw: Optional[str]) -> Optional[str]:
    """Parse common date formats (Retraction Watch M/D/YYYY, ISO, YYYY-MM, YYYY) to YYYY-MM-DD."""
    if not raw:
        return None
    s = str(raw).strip()
    if not s or s.lower() in {"unavailable", "none", "n/a", "0"}:
        return None
    # Strip trailing time component like " 0:00" or "T00:00:00Z"
    s_date = re.split(r"[T\s]+", s)[0].strip()

    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d", "%d/%m/%Y"):
        try:
            dt = datetime.strptime(s_date, fmt)
            if 1800 <= dt.year <= 2100:
                return dt.strftime("%Y-%m-%d")
        except ValueError:
            continue

    m_ym = re.match(r"^(\d{4})-(\d{1,2})$", s_date)
    if m_ym:
        y, mo = int(m_ym.group(1)), int(m_ym.group(2))
        if 1800 <= y <= 2100 and 1 <= mo <= 12:
            return f"{y:04d}-{mo:02d}-01"

    m_y = re.search(r"\b((?:19|20)\d{2})\b", s_date)
    if m_y:
        return f"{int(m_y.group(1)):04d}-01-01"

    return None


def extract_year(raw: Optional[str]) -> Optional[int]:
    """Extract a plausible publication year (1800-2035) from a date string or int."""
    if raw is None:
        return None
    m = re.search(r"\b((?:18|19|20)\d{2})\b", str(raw))
    if not m:
        return None
    y = int(m.group(1))
    return y if 1800 <= y <= 2035 else None


def extract_text_from_pdf(pdf_path: str | Path) -> str:
    """Extract clean reading-order text from a PDF using PyMuPDF."""
    try:
        import pymupdf as pdf_mod
    except ImportError:  # pragma: no cover
        import fitz as pdf_mod

    pages: list[str] = []
    with pdf_mod.open(str(pdf_path)) as doc:
        for page in doc:
            pages.append(page.get_text("text", sort=True))
    return "\n\n".join(pages)


def extract_text_from_jats(xml_path: str | Path) -> dict[str, str]:
    """Extract structured title, abstract, body, and full text from a JATS XML article."""
    from lxml import etree

    parser = etree.XMLParser(recover=True, remove_comments=True)
    tree = etree.parse(str(xml_path), parser)
    root = tree.getroot()

    def _txt(el) -> str:
        return " ".join("".join(el.itertext()).split()) if el is not None else ""

    title_el = root.find(".//article-meta/title-group/article-title")
    abs_els = root.findall(".//article-meta/abstract")
    body_el = root.find(".//body")

    title = _txt(title_el)
    abstract = "\n".join(_txt(a) for a in abs_els if _txt(a))
    body = _txt(body_el)
    full_text = "\n\n".join(part for part in (title, abstract, body) if part)

    # Extract article DOI, PMID, and publication date
    doi = None
    pmid = None
    for aid in root.findall(".//article-meta/article-id"):
        id_type = (aid.get("pub-id-type") or "").lower()
        val = (aid.text or "").strip()
        if id_type == "doi" and not doi:
            doi = normalize_doi(val)
        elif id_type == "pmid" and not pmid:
            pmid = normalize_pmid(val)

    pub_date = None
    for pdate in root.findall(".//article-meta/pub-date"):
        y = _txt(pdate.find("year"))
        m = _txt(pdate.find("month")) or "01"
        d = _txt(pdate.find("day")) or "01"
        if y and y.isdigit():
            try:
                pub_date = f"{int(y):04d}-{int(m):02d}-{int(d):02d}"
                break
            except ValueError:
                pub_date = f"{int(y):04d}-01-01"
                break

    return {
        "title": title,
        "abstract": abstract,
        "body": body,
        "full_text": full_text,
        "doi": doi or "",
        "pmid": pmid or "",
        "pub_date": pub_date or "",
    }
