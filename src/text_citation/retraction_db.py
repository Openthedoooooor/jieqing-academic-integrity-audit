"""Local Crossref Retraction Watch SQLite Database & Millisecond Batch Lookup Engine.

Official live data source:
  Crossref migrated the public Retraction Watch dataset from the deprecated
  `https://api.labs.crossref.org/data/retractionwatch` endpoint (HTTP 503) to
  the daily-updated GitLab repository:
  `https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retraction_watch.csv`

Capabilities:
  1. Download/refresh the official Crossref Retraction Watch CSV cleanly.
  2. Build an indexed SQLite database (`retraction_watch.sqlite`) indexed by
     normalized DOI (OriginalPaperDOI & RetractionDOI), PMID, normalized Title,
     Author, Institution, Country, RetractionNature, and Reason (+ FTS5).
  3. Millisecond batch lookups for:
     (a) Target paper retraction / Expression of Concern / Reinstatement status.
     (b) Batch reference audit (how many cited papers are retracted, and whether
         retracted *before* vs *after* the citing paper's publication date).
     (c) Author and Institution prior-retraction history lookup.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sqlite3
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

import requests
from rapidfuzz import fuzz

try:
    from .utils import (
        DEFAULT_USER_AGENT,
        extract_surname,
        normalize_doi,
        normalize_person_name,
        normalize_pmid,
        normalize_text_for_match,
        parse_date_to_iso,
        resolve_default_data_dir,
    )
except ImportError:  # pragma: no cover - direct script execution
    from utils import (
        DEFAULT_USER_AGENT,
        extract_surname,
        normalize_doi,
        normalize_person_name,
        normalize_pmid,
        normalize_text_for_match,
        parse_date_to_iso,
        resolve_default_data_dir,
    )

OFFICIAL_RW_CSV_URL = (
    "https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retraction_watch.csv"
)
LEGACY_CROSSREF_RW_URL = "https://api.labs.crossref.org/data/retractionwatch"
SCHEMA_VERSION = "1.0"


@dataclass
class RetractionRecord:
    record_id: int
    title: str
    subject: str
    institution: str
    journal: str
    publisher: str
    country: str
    author: str
    urls: str
    article_type: str
    retraction_date: str
    retraction_date_iso: Optional[str]
    retraction_doi: Optional[str]
    retraction_pmid: Optional[str]
    original_paper_date: str
    original_date_iso: Optional[str]
    original_doi: Optional[str]
    original_pmid: Optional[str]
    retraction_nature: str
    reason: str
    paywalled: str
    notes: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class PaperRetractionStatus:
    query: str
    matched: bool
    matched_by: Optional[str] = None  # original_doi | retraction_doi | pmid | title_exact | title_fuzzy
    effective_status: str = "clean"  # clean | retracted | expression_of_concern | correction | reinstated
    is_retracted: bool = False
    is_expression_of_concern: bool = False
    is_reinstated: bool = False
    earliest_retraction_date: Optional[str] = None
    latest_notice_date: Optional[str] = None
    reasons: list[str] = field(default_factory=list)
    records: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _split_semicolon(raw: Optional[str]) -> list[str]:
    if not raw:
        return []
    out: list[str] = []
    seen: set[str] = set()
    for part in raw.split(";"):
        p = " ".join(part.strip().split())
        if p and p.lower() not in seen:
            seen.add(p.lower())
            out.append(p)
    return out


def _normalize_nature(raw: Optional[str]) -> str:
    s = (raw or "").strip().lower()
    if "retract" in s:
        return "retraction"
    if "expression" in s or "concern" in s:
        return "expression_of_concern"
    if "reinstate" in s:
        return "reinstatement"
    if "correct" in s:
        return "correction"
    return s or "other"


def _row_to_record(row: sqlite3.Row) -> RetractionRecord:
    return RetractionRecord(
        record_id=row["record_id"],
        title=row["title"] or "",
        subject=row["subject"] or "",
        institution=row["institution"] or "",
        journal=row["journal"] or "",
        publisher=row["publisher"] or "",
        country=row["country"] or "",
        author=row["author"] or "",
        urls=row["urls"] or "",
        article_type=row["article_type"] or "",
        retraction_date=row["retraction_date"] or "",
        retraction_date_iso=row["retraction_date_iso"],
        retraction_doi=row["retraction_doi_norm"],
        retraction_pmid=row["retraction_pmid"],
        original_paper_date=row["original_paper_date"] or "",
        original_date_iso=row["original_date_iso"],
        original_doi=row["original_doi_norm"],
        original_pmid=row["original_pmid"],
        retraction_nature=row["retraction_nature"] or "",
        reason=row["reason"] or "",
        paywalled=row["paywalled"] or "",
        notes=row["notes"] or "",
    )


def _summarize_records(
    query: str,
    records: list[RetractionRecord],
    matched_by: Optional[str],
) -> PaperRetractionStatus:
    if not records:
        return PaperRetractionStatus(query=query, matched=False)

    retraction_dates: list[str] = []
    eoc_dates: list[str] = []
    reinstatement_dates: list[str] = []
    all_dates: list[str] = []
    natures: set[str] = set()
    reasons_seen: set[str] = set()
    reasons_list: list[str] = []

    for rec in records:
        nat = _normalize_nature(rec.retraction_nature)
        natures.add(nat)
        if rec.retraction_date_iso:
            all_dates.append(rec.retraction_date_iso)
            if nat == "retraction":
                retraction_dates.append(rec.retraction_date_iso)
            elif nat == "expression_of_concern":
                eoc_dates.append(rec.retraction_date_iso)
            elif nat == "reinstatement":
                reinstatement_dates.append(rec.retraction_date_iso)
        for r in _split_semicolon(rec.reason):
            rl = r.lower()
            if rl not in reasons_seen:
                reasons_seen.add(rl)
                reasons_list.append(r)

    latest_retract = max(retraction_dates) if retraction_dates else None
    latest_reinstate = max(reinstatement_dates) if reinstatement_dates else None
    is_reinstated = (
        "reinstatement" in natures
        and (latest_retract is None or (latest_reinstate is not None and latest_reinstate >= latest_retract))
    )
    is_retracted = ("retraction" in natures) and not is_reinstated
    is_eoc = ("expression_of_concern" in natures) and not is_retracted and not is_reinstated

    if is_reinstated:
        effective = "reinstated"
    elif is_retracted:
        effective = "retracted"
    elif is_eoc:
        effective = "expression_of_concern"
    elif "correction" in natures:
        effective = "correction"
    else:
        effective = "other"

    # Sort records: Retraction first, then EoC, then newest notice first
    priority = {"retraction": 0, "expression_of_concern": 1, "reinstatement": 2, "correction": 3}
    sorted_records = sorted(
        records,
        key=lambda r: (
            priority.get(_normalize_nature(r.retraction_nature), 9),
            r.retraction_date_iso or "",
        ),
    )

    earliest_date = (
        min(retraction_dates)
        if retraction_dates
        else (min(eoc_dates) if eoc_dates else (min(all_dates) if all_dates else None))
    )
    latest_date = max(all_dates) if all_dates else None

    return PaperRetractionStatus(
        query=query,
        matched=True,
        matched_by=matched_by,
        effective_status=effective,
        is_retracted=is_retracted,
        is_expression_of_concern=is_eoc,
        is_reinstated=is_reinstated,
        earliest_retraction_date=earliest_date,
        latest_notice_date=latest_date,
        reasons=reasons_list,
        records=[r.to_dict() for r in sorted_records],
    )


def download_retraction_watch_csv(
    dest_path: str | Path,
    url: str = OFFICIAL_RW_CSV_URL,
    timeout: int = 120,
) -> Path:
    """Stream-download the official Crossref Retraction Watch CSV atomically."""
    dest = Path(dest_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = dest.with_suffix(dest.suffix + ".part")

    headers = {"User-Agent": DEFAULT_USER_AGENT}
    with requests.get(url, headers=headers, stream=True, timeout=timeout) as resp:
        resp.raise_for_status()
        with open(tmp_path, "wb") as fh:
            for chunk in resp.iter_content(chunk_size=1024 * 256):
                if chunk:
                    fh.write(chunk)

    if tmp_path.stat().st_size < 1_000_000:
        raise RuntimeError(
            f"Downloaded Retraction Watch CSV looks suspiciously small ({tmp_path.stat().st_size} bytes)"
        )
    os.replace(tmp_path, dest)
    return dest


def build_retraction_db(
    csv_path: str | Path,
    db_path: str | Path,
    source_url: str = OFFICIAL_RW_CSV_URL,
) -> dict[str, Any]:
    """Build a freshly indexed SQLite database from the Retraction Watch CSV atomically."""
    csv_file = Path(csv_path)
    if not csv_file.exists():
        raise FileNotFoundError(f"Retraction Watch CSV not found: {csv_file}")

    db_file = Path(db_path)
    db_file.parent.mkdir(parents=True, exist_ok=True)
    tmp_db = db_file.with_suffix(db_file.suffix + ".building")
    if tmp_db.exists():
        tmp_db.unlink()

    t0 = time.perf_counter()
    conn = sqlite3.connect(str(tmp_db))
    conn.execute("PRAGMA journal_mode = OFF")
    conn.execute("PRAGMA synchronous = OFF")
    conn.execute("PRAGMA temp_store = MEMORY")
    conn.execute("PRAGMA cache_size = -131072")  # 128 MB build cache

    conn.executescript(
        """
        CREATE TABLE metadata (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE retractions (
            record_id INTEGER PRIMARY KEY,
            title TEXT,
            title_norm TEXT,
            subject TEXT,
            institution TEXT,
            journal TEXT,
            publisher TEXT,
            country TEXT,
            author TEXT,
            urls TEXT,
            article_type TEXT,
            retraction_date TEXT,
            retraction_date_iso TEXT,
            retraction_doi TEXT,
            retraction_doi_norm TEXT,
            retraction_pmid TEXT,
            original_paper_date TEXT,
            original_date_iso TEXT,
            original_doi TEXT,
            original_doi_norm TEXT,
            original_pmid TEXT,
            retraction_nature TEXT,
            retraction_nature_norm TEXT,
            reason TEXT,
            paywalled TEXT,
            notes TEXT
        );

        CREATE TABLE retraction_authors (
            record_id INTEGER NOT NULL,
            author_name TEXT NOT NULL,
            author_norm TEXT NOT NULL,
            last_name_norm TEXT NOT NULL
        );

        CREATE TABLE retraction_institutions (
            record_id INTEGER NOT NULL,
            institution TEXT NOT NULL,
            institution_norm TEXT NOT NULL
        );

        CREATE TABLE retraction_countries (
            record_id INTEGER NOT NULL,
            country TEXT NOT NULL,
            country_norm TEXT NOT NULL
        );

        CREATE TABLE retraction_reasons (
            record_id INTEGER NOT NULL,
            reason TEXT NOT NULL,
            reason_norm TEXT NOT NULL
        );

        CREATE VIRTUAL TABLE retractions_fts USING fts5(
            title,
            author,
            institution,
            reason,
            content='retractions',
            content_rowid='record_id'
        );
        """
    )

    main_batch: list[tuple[Any, ...]] = []
    author_batch: list[tuple[Any, ...]] = []
    inst_batch: list[tuple[Any, ...]] = []
    country_batch: list[tuple[Any, ...]] = []
    reason_batch: list[tuple[Any, ...]] = []

    row_count = 0
    valid_orig_doi = 0
    valid_retr_doi = 0
    seen_ids: set[int] = set()
    batch_size = 5000

    def _flush() -> None:
        if main_batch:
            conn.executemany(
                """
                INSERT OR REPLACE INTO retractions (
                    record_id, title, title_norm, subject, institution, journal,
                    publisher, country, author, urls, article_type,
                    retraction_date, retraction_date_iso, retraction_doi, retraction_doi_norm,
                    retraction_pmid, original_paper_date, original_date_iso,
                    original_doi, original_doi_norm, original_pmid,
                    retraction_nature, retraction_nature_norm, reason, paywalled, notes
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """,
                main_batch,
            )
            main_batch.clear()
        if author_batch:
            conn.executemany(
                "INSERT INTO retraction_authors (record_id, author_name, author_norm, last_name_norm) VALUES (?,?,?,?)",
                author_batch,
            )
            author_batch.clear()
        if inst_batch:
            conn.executemany(
                "INSERT INTO retraction_institutions (record_id, institution, institution_norm) VALUES (?,?,?)",
                inst_batch,
            )
            inst_batch.clear()
        if country_batch:
            conn.executemany(
                "INSERT INTO retraction_countries (record_id, country, country_norm) VALUES (?,?,?)",
                country_batch,
            )
            country_batch.clear()
        if reason_batch:
            conn.executemany(
                "INSERT INTO retraction_reasons (record_id, reason, reason_norm) VALUES (?,?,?)",
                reason_batch,
            )
            reason_batch.clear()

    with open(csv_file, "r", encoding="utf-8-sig", errors="replace", newline="") as fh:
        reader = csv.DictReader(fh)
        for idx, row in enumerate(reader, start=1):
            raw_id = (row.get("Record ID") or "").strip()
            try:
                rec_id = int(raw_id)
            except ValueError:
                rec_id = 10_000_000 + idx
            if rec_id in seen_ids:
                # Avoid PK collision if CSV ever duplicates an ID
                continue
            seen_ids.add(rec_id)

            title = (row.get("Title") or "").strip()
            title_norm = normalize_text_for_match(title)
            subject = (row.get("Subject") or "").strip()
            institution = (row.get("Institution") or "").strip()
            journal = (row.get("Journal") or "").strip()
            publisher = (row.get("Publisher") or "").strip()
            country = (row.get("Country") or "").strip()
            author = (row.get("Author") or "").strip()
            urls = (row.get("URLS") or "").strip()
            article_type = (row.get("ArticleType") or "").strip()

            retr_date_raw = (row.get("RetractionDate") or "").strip()
            retr_date_iso = parse_date_to_iso(retr_date_raw)
            retr_doi_raw = (row.get("RetractionDOI") or "").strip()
            retr_doi_norm = normalize_doi(retr_doi_raw)
            retr_pmid = normalize_pmid(row.get("RetractionPubMedID"))

            orig_date_raw = (row.get("OriginalPaperDate") or "").strip()
            orig_date_iso = parse_date_to_iso(orig_date_raw)
            orig_doi_raw = (row.get("OriginalPaperDOI") or "").strip()
            orig_doi_norm = normalize_doi(orig_doi_raw)
            orig_pmid = normalize_pmid(row.get("OriginalPaperPubMedID"))

            nature_raw = (row.get("RetractionNature") or "").strip()
            nature_norm = _normalize_nature(nature_raw)
            reason = (row.get("Reason") or "").strip()
            paywalled = (row.get("Paywalled") or "").strip()
            notes = (row.get("Notes") or "").strip()

            if orig_doi_norm:
                valid_orig_doi += 1
            if retr_doi_norm:
                valid_retr_doi += 1

            main_batch.append(
                (
                    rec_id,
                    title,
                    title_norm,
                    subject,
                    institution,
                    journal,
                    publisher,
                    country,
                    author,
                    urls,
                    article_type,
                    retr_date_raw,
                    retr_date_iso,
                    retr_doi_raw,
                    retr_doi_norm,
                    retr_pmid,
                    orig_date_raw,
                    orig_date_iso,
                    orig_doi_raw,
                    orig_doi_norm,
                    orig_pmid,
                    nature_raw,
                    nature_norm,
                    reason,
                    paywalled,
                    notes,
                )
            )

            for a in _split_semicolon(author):
                anorm = normalize_person_name(a)
                if anorm:
                    author_batch.append((rec_id, a, anorm, extract_surname(a)))

            for inst in _split_semicolon(institution):
                inorm = normalize_text_for_match(inst)
                if inorm:
                    inst_batch.append((rec_id, inst, inorm))

            for c in _split_semicolon(country):
                cnorm = normalize_text_for_match(c)
                if cnorm:
                    country_batch.append((rec_id, c, cnorm))

            for r in _split_semicolon(reason):
                rnorm = normalize_text_for_match(r)
                if rnorm:
                    reason_batch.append((rec_id, r, rnorm))

            row_count += 1
            if len(main_batch) >= batch_size:
                _flush()

    _flush()

    # Populate FTS5 index from retractions table
    conn.execute("INSERT INTO retractions_fts(retractions_fts) VALUES('rebuild')")

    # Create all secondary B-tree indexes
    conn.executescript(
        """
        CREATE INDEX idx_retractions_orig_doi ON retractions(original_doi_norm);
        CREATE INDEX idx_retractions_retr_doi ON retractions(retraction_doi_norm);
        CREATE INDEX idx_retractions_orig_pmid ON retractions(original_pmid);
        CREATE INDEX idx_retractions_retr_pmid ON retractions(retraction_pmid);
        CREATE INDEX idx_retractions_title_norm ON retractions(title_norm);
        CREATE INDEX idx_retractions_nature ON retractions(retraction_nature_norm);
        CREATE INDEX idx_retractions_date_iso ON retractions(retraction_date_iso);

        CREATE INDEX idx_rw_authors_norm ON retraction_authors(author_norm);
        CREATE INDEX idx_rw_authors_last ON retraction_authors(last_name_norm);
        CREATE INDEX idx_rw_authors_rec ON retraction_authors(record_id);

        CREATE INDEX idx_rw_inst_norm ON retraction_institutions(institution_norm);
        CREATE INDEX idx_rw_inst_rec ON retraction_institutions(record_id);

        CREATE INDEX idx_rw_country_norm ON retraction_countries(country_norm);
        CREATE INDEX idx_rw_reason_norm ON retraction_reasons(reason_norm);
        """
    )

    built_at = datetime.now(timezone.utc).isoformat()
    meta_rows = [
        ("schema_version", SCHEMA_VERSION),
        ("source_url", source_url),
        ("csv_path", str(csv_file)),
        ("csv_size_bytes", str(csv_file.stat().st_size)),
        ("built_at_utc", built_at),
        ("total_records", str(row_count)),
        ("valid_original_dois", str(valid_orig_doi)),
        ("valid_retraction_dois", str(valid_retr_doi)),
    ]
    conn.executemany("INSERT OR REPLACE INTO metadata (key, value) VALUES (?, ?)", meta_rows)
    conn.execute("ANALYZE")
    conn.execute("PRAGMA journal_mode = WAL")
    conn.commit()
    conn.close()

    os.replace(tmp_db, db_file)
    elapsed = round(time.perf_counter() - t0, 3)

    return {
        "db_path": str(db_file),
        "db_size_bytes": db_file.stat().st_size,
        "total_records": row_count,
        "valid_original_dois": valid_orig_doi,
        "valid_retraction_dois": valid_retr_doi,
        "build_seconds": elapsed,
        "built_at_utc": built_at,
    }


class RetractionWatchDB:
    """Fast read-only/cached SQLite lookup engine for Crossref Retraction Watch."""

    def __init__(self, db_path: str | Path | None = None) -> None:
        if db_path is None:
            db_path = resolve_default_data_dir() / "retraction_watch.sqlite"
        self.db_path = Path(db_path)
        if not self.db_path.exists():
            raise FileNotFoundError(
                f"Retraction Watch SQLite DB not found at {self.db_path}. "
                "Run `python retraction_db.py --download --build` first."
            )
        self._conn = sqlite3.connect(
            f"file:{self.db_path}?mode=ro",
            uri=True,
            check_same_thread=False,
        )
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA cache_size = -65536")
        self._conn.execute("PRAGMA temp_store = MEMORY")

    def close(self) -> None:
        if self._conn is not None:
            self._conn.close()
            self._conn = None

    def __enter__(self) -> "RetractionWatchDB":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()

    def stats(self) -> dict[str, Any]:
        meta = dict(self._conn.execute("SELECT key, value FROM metadata").fetchall())
        total = self._conn.execute("SELECT COUNT(*) FROM retractions").fetchone()[0]
        distinct_orig_dois = self._conn.execute(
            "SELECT COUNT(DISTINCT original_doi_norm) FROM retractions WHERE original_doi_norm IS NOT NULL"
        ).fetchone()[0]
        distinct_retr_dois = self._conn.execute(
            "SELECT COUNT(DISTINCT retraction_doi_norm) FROM retractions WHERE retraction_doi_norm IS NOT NULL"
        ).fetchone()[0]
        nature_rows = self._conn.execute(
            "SELECT retraction_nature, COUNT(*) AS cnt FROM retractions GROUP BY retraction_nature ORDER BY cnt DESC"
        ).fetchall()
        author_entries = self._conn.execute("SELECT COUNT(*) FROM retraction_authors").fetchone()[0]
        inst_entries = self._conn.execute("SELECT COUNT(*) FROM retraction_institutions").fetchone()[0]
        return {
            "db_path": str(self.db_path),
            "db_size_mb": round(self.db_path.stat().st_size / (1024 * 1024), 2),
            "total_records": total,
            "distinct_original_dois": distinct_orig_dois,
            "distinct_retraction_dois": distinct_retr_dois,
            "author_index_rows": author_entries,
            "institution_index_rows": inst_entries,
            "by_nature": {r["retraction_nature"]: r["cnt"] for r in nature_rows},
            "metadata": meta,
        }

    # --- (a) Target paper & batch DOI/PMID/Title lookups ---

    def batch_lookup_dois(self, dois: Iterable[str]) -> dict[str, PaperRetractionStatus]:
        """Batch lookup normalized DOIs against both OriginalPaperDOI and RetractionDOI."""
        raw_list = list(dois)
        norm_map: dict[str, list[str]] = {}
        for raw in raw_list:
            nd = normalize_doi(raw)
            if nd:
                norm_map.setdefault(nd, []).append(raw)

        unique_norms = list(norm_map.keys())
        orig_hits: dict[str, list[RetractionRecord]] = {}
        retr_hits: dict[str, list[RetractionRecord]] = {}

        chunk_size = 450
        for i in range(0, len(unique_norms), chunk_size):
            chunk = unique_norms[i : i + chunk_size]
            placeholders = ",".join("?" for _ in chunk)

            cur = self._conn.execute(
                f"SELECT * FROM retractions WHERE original_doi_norm IN ({placeholders})",
                chunk,
            )
            for row in cur.fetchall():
                rec = _row_to_record(row)
                if rec.original_doi:
                    orig_hits.setdefault(rec.original_doi, []).append(rec)

            # Check RetractionDOI for any not already matched on OriginalPaperDOI
            remaining = [d for d in chunk if d not in orig_hits]
            if remaining:
                p2 = ",".join("?" for _ in remaining)
                cur2 = self._conn.execute(
                    f"SELECT * FROM retractions WHERE retraction_doi_norm IN ({p2})",
                    remaining,
                )
                for row in cur2.fetchall():
                    rec = _row_to_record(row)
                    if rec.retraction_doi:
                        retr_hits.setdefault(rec.retraction_doi, []).append(rec)

        results: dict[str, PaperRetractionStatus] = {}
        for raw in raw_list:
            nd = normalize_doi(raw)
            if nd and nd in orig_hits:
                results[raw] = _summarize_records(nd, orig_hits[nd], matched_by="original_doi")
            elif nd and nd in retr_hits:
                results[raw] = _summarize_records(nd, retr_hits[nd], matched_by="retraction_doi")
            else:
                results[raw] = PaperRetractionStatus(query=nd or raw, matched=False)
        return results

    def lookup_doi(self, doi: str) -> PaperRetractionStatus:
        return self.batch_lookup_dois([doi]).get(doi, PaperRetractionStatus(query=doi, matched=False))

    def batch_lookup_pmids(self, pmids: Iterable[str]) -> dict[str, PaperRetractionStatus]:
        raw_list = list(pmids)
        norm_map: dict[str, list[str]] = {}
        for raw in raw_list:
            np = normalize_pmid(raw)
            if np:
                norm_map.setdefault(np, []).append(raw)

        unique_norms = list(norm_map.keys())
        hits: dict[str, list[RetractionRecord]] = {}
        chunk_size = 450
        for i in range(0, len(unique_norms), chunk_size):
            chunk = unique_norms[i : i + chunk_size]
            placeholders = ",".join("?" for _ in chunk)
            cur = self._conn.execute(
                f"SELECT * FROM retractions WHERE original_pmid IN ({placeholders})",
                chunk,
            )
            for row in cur.fetchall():
                rec = _row_to_record(row)
                if rec.original_pmid:
                    hits.setdefault(rec.original_pmid, []).append(rec)

        results: dict[str, PaperRetractionStatus] = {}
        for raw in raw_list:
            np = normalize_pmid(raw)
            if np and np in hits:
                results[raw] = _summarize_records(np, hits[np], matched_by="pmid")
            else:
                results[raw] = PaperRetractionStatus(query=np or str(raw), matched=False)
        return results

    def lookup_title(self, title: str, fuzzy: bool = True, min_score: float = 92.0) -> PaperRetractionStatus:
        """Exact normalized title lookup with optional FTS5 + rapidfuzz fallback."""
        tnorm = normalize_text_for_match(title)
        if len(tnorm) < 15:
            return PaperRetractionStatus(query=title, matched=False)

        cur = self._conn.execute("SELECT * FROM retractions WHERE title_norm = ?", (tnorm,))
        rows = cur.fetchall()
        if rows:
            return _summarize_records(title, [_row_to_record(r) for r in rows], matched_by="title_exact")

        if not fuzzy:
            return PaperRetractionStatus(query=title, matched=False)

        # Build safe FTS5 query from the 6 longest significant words
        tokens = [w for w in tnorm.split() if len(w) >= 4]
        if len(tokens) < 3:
            return PaperRetractionStatus(query=title, matched=False)
        top_tokens = sorted(set(tokens), key=len, reverse=True)[:6]
        fts_query = " AND ".join(f'"{t}"' for t in top_tokens)
        try:
            cand_rows = self._conn.execute(
                """
                SELECT r.* FROM retractions r
                JOIN retractions_fts f ON r.record_id = f.rowid
                WHERE retractions_fts MATCH ?
                LIMIT 25
                """,
                (f"title:({fts_query})",),
            ).fetchall()
        except sqlite3.OperationalError:
            return PaperRetractionStatus(query=title, matched=False)

        matched_recs: list[RetractionRecord] = []
        for r in cand_rows:
            cand_norm = r["title_norm"] or ""
            score = fuzz.ratio(tnorm, cand_norm)
            if score >= min_score:
                matched_recs.append(_row_to_record(r))
        if matched_recs:
            return _summarize_records(title, matched_recs, matched_by="title_fuzzy")
        return PaperRetractionStatus(query=title, matched=False)

    def check_target_paper(
        self,
        doi: Optional[str] = None,
        pmid: Optional[str] = None,
        title: Optional[str] = None,
    ) -> PaperRetractionStatus:
        """(a) Check if a target paper itself is retracted or has an Expression of Concern."""
        if doi:
            st = self.lookup_doi(doi)
            if st.matched:
                return st
        if pmid:
            st = self.batch_lookup_pmids([pmid]).get(pmid)
            if st and st.matched:
                return st
        if title:
            st = self.lookup_title(title, fuzzy=True)
            if st.matched:
                return st
        return PaperRetractionStatus(query=doi or pmid or title or "", matched=False)

    # --- (b) Batch reference check ---

    def check_references(
        self,
        references: list[dict[str, Any]],
        citing_pub_date: Optional[str] = None,
        fuzzy_title_fallback: bool = True,
    ) -> dict[str, Any]:
        """(b) Batch check a list of references against Retraction Watch.

        Each reference dict may contain keys: `ref_id`, `doi`, `pmid`, `title`.
        Computes whether each retracted reference was retracted *before* or *after*
        the citing paper's publication date.
        """
        citing_iso = parse_date_to_iso(citing_pub_date)
        dois = [r["doi"] for r in references if r.get("doi")]
        pmids = [str(r["pmid"]) for r in references if r.get("pmid")]

        doi_results = self.batch_lookup_dois(dois) if dois else {}
        pmid_results = self.batch_lookup_pmids(pmids) if pmids else {}

        flagged: list[dict[str, Any]] = []
        counts = {
            "total_references": len(references),
            "retracted_total": 0,
            "retracted_before_citing": 0,
            "retracted_after_citing": 0,
            "retracted_date_unknown": 0,
            "expression_of_concern_total": 0,
            "reinstated_total": 0,
        }

        for idx, ref in enumerate(references):
            ref_id = ref.get("ref_id", f"ref_{idx + 1}")
            st: Optional[PaperRetractionStatus] = None
            if ref.get("doi") and ref["doi"] in doi_results and doi_results[ref["doi"]].matched:
                st = doi_results[ref["doi"]]
            elif ref.get("pmid") and str(ref["pmid"]) in pmid_results and pmid_results[str(ref["pmid"])].matched:
                st = pmid_results[str(ref["pmid"])]
            elif fuzzy_title_fallback and ref.get("title"):
                cand = self.lookup_title(ref["title"], fuzzy=True)
                if cand.matched:
                    st = cand

            if not st or not st.matched:
                continue

            if st.effective_status == "reinstated":
                counts["reinstated_total"] += 1
                continue

            if st.effective_status == "correction":
                continue

            timing = "date_unknown"
            if citing_iso and st.earliest_retraction_date:
                if st.earliest_retraction_date < citing_iso:
                    timing = "retracted_before_citing"
                else:
                    timing = "retracted_after_citing"

            if st.is_retracted:
                counts["retracted_total"] += 1
                if timing == "retracted_before_citing":
                    counts["retracted_before_citing"] += 1
                elif timing == "retracted_after_citing":
                    counts["retracted_after_citing"] += 1
                else:
                    counts["retracted_date_unknown"] += 1
            elif st.is_expression_of_concern:
                counts["expression_of_concern_total"] += 1

            flagged.append(
                {
                    "ref_id": ref_id,
                    "doi": normalize_doi(ref.get("doi")),
                    "pmid": normalize_pmid(ref.get("pmid")),
                    "title": ref.get("title"),
                    "matched_by": st.matched_by,
                    "effective_status": st.effective_status,
                    "earliest_retraction_date": st.earliest_retraction_date,
                    "citing_pub_date": citing_iso,
                    "timing_relation": timing,
                    "reasons": st.reasons,
                    "records": st.records,
                }
            )

        return {
            "citing_pub_date": citing_iso,
            "summary": counts,
            "flagged_references": flagged,
        }

    # --- (c) Author & Institution prior retraction lookups ---

    def lookup_author(
        self,
        author_name: str,
        institution_hint: Optional[str] = None,
        limit: int = 100,
    ) -> dict[str, Any]:
        """(c) Check whether an author has prior retractions/EoCs.

        Supports both 'First Last' and 'Last, First' queries, plus optional
        institution keyword filtering to reduce homonym collisions.
        """
        raw = (author_name or "").strip()
        if not raw:
            return {"query": author_name, "match_count": 0, "records": []}

        variants: set[str] = set()
        norm = normalize_person_name(raw)
        if norm:
            variants.add(norm)
        if "," in raw:
            parts = [p.strip() for p in raw.split(",", 1)]
            flipped = normalize_person_name(f"{parts[1]} {parts[0]}")
            if flipped:
                variants.add(flipped)
        else:
            toks = norm.split()
            if len(toks) == 2:
                variants.add(f"{toks[1]} {toks[0]}")

        placeholders = ",".join("?" for _ in variants)
        rows = self._conn.execute(
            f"""
            SELECT DISTINCT r.*
            FROM retractions r
            JOIN retraction_authors a ON r.record_id = a.record_id
            WHERE a.author_norm IN ({placeholders})
            ORDER BY r.retraction_date_iso DESC
            LIMIT ?
            """,
            (*variants, limit * 5 if institution_hint else limit),
        ).fetchall()

        records = [_row_to_record(r) for r in rows]

        if institution_hint:
            hint_tokens = [
                t
                for t in normalize_text_for_match(institution_hint).split()
                if len(t) >= 3 and t not in {"university", "college", "institute", "hospital", "school", "department", "center", "centre", "the", "and", "for"}
            ]
            if not hint_tokens:
                hint_tokens = [t for t in normalize_text_for_match(institution_hint).split() if len(t) >= 3]
            if hint_tokens:
                filtered: list[RetractionRecord] = []
                for rec in records:
                    inst_norm = normalize_text_for_match(rec.institution)
                    if any(tok in inst_norm for tok in hint_tokens):
                        filtered.append(rec)
                records = filtered[:limit]
        else:
            records = records[:limit]

        retraction_cnt = sum(1 for r in records if _normalize_nature(r.retraction_nature) == "retraction")
        eoc_cnt = sum(1 for r in records if _normalize_nature(r.retraction_nature) == "expression_of_concern")
        distinct_papers = len({r.original_doi or r.title.lower() for r in records})

        return {
            "query": author_name,
            "institution_hint": institution_hint,
            "variants_checked": sorted(variants),
            "record_count": len(records),
            "distinct_paper_count": distinct_papers,
            "retraction_count": retraction_cnt,
            "expression_of_concern_count": eoc_cnt,
            "records": [r.to_dict() for r in records],
        }

    def lookup_institution(
        self,
        institution_query: str,
        country_hint: Optional[str] = None,
        limit: int = 100,
    ) -> dict[str, Any]:
        """(c) Look up prior retractions associated with an institution via FTS5."""
        qnorm = normalize_text_for_match(institution_query)
        tokens = [t for t in qnorm.split() if len(t) >= 2]
        if not tokens:
            return {"query": institution_query, "record_count": 0, "records": []}

        fts_expr = " AND ".join(f'"{t}"' for t in tokens[:8])
        sql = """
            SELECT r.*
            FROM retractions r
            JOIN retractions_fts f ON r.record_id = f.rowid
            WHERE retractions_fts MATCH ?
        """
        params: list[Any] = [f"institution:({fts_expr})"]
        if country_hint:
            sql += " AND lower(r.country) LIKE ?"
            params.append(f"%{country_hint.strip().lower()}%")

        # Total matching count
        count_sql = f"SELECT COUNT(*) FROM ({sql})"
        total_matches = self._conn.execute(count_sql, params).fetchone()[0]

        sql += " ORDER BY r.retraction_date_iso DESC LIMIT ?"
        params.append(limit)
        rows = self._conn.execute(sql, params).fetchall()
        records = [_row_to_record(r) for r in rows]

        return {
            "query": institution_query,
            "country_hint": country_hint,
            "total_matching_records": total_matches,
            "returned_records": len(records),
            "records": [r.to_dict() for r in records],
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Crossref Retraction Watch SQLite Indexer & Query CLI")
    data_dir = resolve_default_data_dir()
    parser.add_argument("--csv", type=Path, default=data_dir / "retraction_watch.csv", help="Path to Retraction Watch CSV")
    parser.add_argument("--db", type=Path, default=data_dir / "retraction_watch.sqlite", help="Path to SQLite DB")
    parser.add_argument("--url", default=OFFICIAL_RW_CSV_URL, help="Download URL for Retraction Watch CSV")
    parser.add_argument("--download", action="store_true", help="Download latest Retraction Watch CSV")
    parser.add_argument("--build", action="store_true", help="Build/rebuild SQLite database from CSV")
    parser.add_argument("--stats", action="store_true", help="Print DB statistics")
    parser.add_argument("--doi", action="append", help="Look up one or more DOIs")
    parser.add_argument("--author", help="Look up prior retractions for an author")
    parser.add_argument("--institution", help="Look up prior retractions for an institution")
    parser.add_argument("--inst-hint", help="Optional institution filter for --author")
    args = parser.parse_args()

    if args.download:
        print(f"Downloading Retraction Watch CSV from {args.url} -> {args.csv} ...")
        download_retraction_watch_csv(args.csv, url=args.url)
        print(f"Downloaded: {args.csv} ({args.csv.stat().st_size:,} bytes)")

    if args.build:
        res = build_retraction_db(args.csv, args.db, source_url=args.url)
        print(json.dumps(res, indent=2, ensure_ascii=False))

    if args.stats or args.doi or args.author or args.institution:
        with RetractionWatchDB(args.db) as db:
            if args.stats:
                print(json.dumps(db.stats(), indent=2, ensure_ascii=False))
            if args.doi:
                t0 = time.perf_counter()
                res = {k: v.to_dict() for k, v in db.batch_lookup_dois(args.doi).items()}
                ms = round((time.perf_counter() - t0) * 1000, 3)
                print(json.dumps({"latency_ms": ms, "results": res}, indent=2, ensure_ascii=False))
            if args.author:
                print(json.dumps(db.lookup_author(args.author, institution_hint=args.inst_hint), indent=2, ensure_ascii=False))
            if args.institution:
                print(json.dumps(db.lookup_institution(args.institution), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
