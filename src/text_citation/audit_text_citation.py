"""Unified CLI for Phase 2 Text, Citation, Retraction Watch & Papermill Radar Auditing.

Subcommands:
  - db        : Download/build/inspect the local Crossref Retraction Watch SQLite DB.
  - paper     : Run full text + citation + retraction audit on a PDF or JATS XML manuscript.
  - citations : Run reference extraction & multi-API citation verification.
  - scan      : Run PPS tortured phrases & hard LLM prompt-leakage scanner.
  - author    : Run OpenAlex strict author disambiguation & objective triage profiler.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any, Optional

try:
    from .author_profiler import OpenAlexAuthorProfiler
    from .citation_verifier import CitationVerifier
    from .retraction_db import (
        OFFICIAL_RW_CSV_URL,
        RetractionWatchDB,
        build_retraction_db,
        download_retraction_watch_csv,
    )
    from .tortured_ai_scanner import TorturedAIScanner
    from .utils import (
        LEVEL_L1,
        LEVEL_L2,
        LEVEL_L3,
        extract_text_from_jats,
        extract_text_from_pdf,
        normalize_doi,
        resolve_default_cache_dir,
        resolve_default_data_dir,
    )
except ImportError:  # pragma: no cover
    from author_profiler import OpenAlexAuthorProfiler
    from citation_verifier import CitationVerifier
    from retraction_db import (
        OFFICIAL_RW_CSV_URL,
        RetractionWatchDB,
        build_retraction_db,
        download_retraction_watch_csv,
    )
    from tortured_ai_scanner import TorturedAIScanner
    from utils import (
        LEVEL_L1,
        LEVEL_L2,
        LEVEL_L3,
        extract_text_from_jats,
        extract_text_from_pdf,
        normalize_doi,
        resolve_default_cache_dir,
        resolve_default_data_dir,
    )


def audit_paper_file(
    input_path: str | Path,
    doi: Optional[str] = None,
    pmid: Optional[str] = None,
    title: Optional[str] = None,
    citing_pub_date: Optional[str] = None,
    rw_db_path: str | Path | None = None,
    pps_json_path: str | Path | None = None,
    cache_path: str | Path | None = None,
    skip_citation_api: bool = False,
) -> dict[str, Any]:
    """Run integrated target-retraction, citation-verification, and tortured/LLM text audit."""
    t0 = time.perf_counter()
    p = Path(input_path)
    if not p.exists():
        raise FileNotFoundError(f"Input file not found: {p}")

    data_dir = resolve_default_data_dir()
    rw_path = Path(rw_db_path) if rw_db_path else (data_dir / "retraction_watch.sqlite")

    # 1. Extract article text & metadata
    article_meta: dict[str, str] = {}
    if p.suffix.lower() in {".xml", ".nxml", ".jats"}:
        article_meta = extract_text_from_jats(p)
        full_text = article_meta["full_text"]
        doi = doi or article_meta.get("doi") or None
        pmid = pmid or article_meta.get("pmid") or None
        title = title or article_meta.get("title") or None
        citing_pub_date = citing_pub_date or article_meta.get("pub_date") or None
    elif p.suffix.lower() == ".pdf":
        full_text = extract_text_from_pdf(p)
    else:
        full_text = p.read_text(encoding="utf-8", errors="replace")

    all_flags: list[dict[str, Any]] = []

    # 2. Target Paper Retraction Watch Status
    target_retraction: Optional[dict[str, Any]] = None
    if rw_path.exists():
        with RetractionWatchDB(rw_path) as rw_db:
            st = rw_db.check_target_paper(doi=doi, pmid=pmid, title=title)
            target_retraction = st.to_dict()
            if st.matched and st.is_retracted:
                all_flags.append(
                    {
                        "module": "retraction_db",
                        "level": LEVEL_L1,
                        "code": "TARGET_PAPER_RETRACTED",
                        "message": f"Target paper is already retracted in Retraction Watch (date={st.earliest_retraction_date}).",
                        "evidence": {
                            "doi": normalize_doi(doi),
                            "matched_by": st.matched_by,
                            "reasons": st.reasons,
                        },
                    }
                )
            elif st.matched and st.is_expression_of_concern:
                all_flags.append(
                    {
                        "module": "retraction_db",
                        "level": LEVEL_L2,
                        "code": "TARGET_PAPER_EOC",
                        "message": f"Target paper has an Expression of Concern in Retraction Watch (date={st.earliest_retraction_date}).",
                        "evidence": {"doi": normalize_doi(doi), "reasons": st.reasons},
                    }
                )

    # 3. Tortured Phrases & Hard LLM Prompt-Leakage Scan
    scanner = TorturedAIScanner(pps_json_path=pps_json_path)
    text_scan = scanner.scan_text(full_text, title=title)
    for f in text_scan.get("flags") or []:
        all_flags.append({"module": "tortured_ai_scanner", **f})

    # 4. Citation & Reference Verification (for PDF / JATS XML / JSON)
    citation_report: Optional[dict[str, Any]] = None
    if not skip_citation_api and p.suffix.lower() in {".pdf", ".xml", ".nxml", ".jats"}:
        with CitationVerifier(retraction_db_path=rw_path, cache_path=cache_path) as verifier:
            citation_report = verifier.verify_file(p, citing_pub_date=citing_pub_date)
        for ref in citation_report.get("references") or []:
            for f in ref.get("flags") or []:
                all_flags.append(
                    {
                        "module": "citation_verifier",
                        "ref_id": ref["ref_id"],
                        **f,
                    }
                )

    l1_cnt = sum(1 for f in all_flags if f["level"] == LEVEL_L1)
    l2_cnt = sum(1 for f in all_flags if f["level"] == LEVEL_L2)
    l3_cnt = sum(1 for f in all_flags if f["level"] == LEVEL_L3)

    return {
        "input_file": str(p),
        "paper_metadata": {
            "doi": normalize_doi(doi),
            "pmid": pmid,
            "title": title,
            "citing_pub_date": citing_pub_date,
        },
        "elapsed_seconds": round(time.perf_counter() - t0, 3),
        "unified_summary": {
            "total_flags": len(all_flags),
            "l1_flags": l1_cnt,
            "l2_flags": l2_cnt,
            "l3_flags": l3_cnt,
            "highest_severity": LEVEL_L1 if l1_cnt else (LEVEL_L2 if l2_cnt else (LEVEL_L3 if l3_cnt else "CLEAN")),
        },
        "flags": all_flags,
        "target_retraction": target_retraction,
        "text_scan": text_scan,
        "citation_verification": citation_report,
    }


def _write_output(data: dict[str, Any], out_path: Optional[Path]) -> None:
    payload = json.dumps(data, indent=2, ensure_ascii=False)
    if out_path:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload, encoding="utf-8")
        print(f"Saved report to {out_path}")
    else:
        print(payload)


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="audit_text_citation",
        description="Unified Text, Citation, Retraction Watch & Papermill Radar CLI",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    data_dir = resolve_default_data_dir()

    # Subcommand: db
    p_db = sub.add_parser("db", help="Manage local Crossref Retraction Watch SQLite database")
    p_db.add_argument("--csv", type=Path, default=data_dir / "retraction_watch.csv")
    p_db.add_argument("--db", type=Path, default=data_dir / "retraction_watch.sqlite")
    p_db.add_argument("--url", default=OFFICIAL_RW_CSV_URL)
    p_db.add_argument("--download", action="store_true")
    p_db.add_argument("--build", action="store_true")
    p_db.add_argument("--stats", action="store_true")
    p_db.add_argument("--doi", action="append")

    # Subcommand: paper
    p_paper = sub.add_parser("paper", help="Full text + citation + retraction audit on a PDF or JATS XML")
    p_paper.add_argument("--input", type=Path, required=True)
    p_paper.add_argument("--doi", default=None)
    p_paper.add_argument("--pmid", default=None)
    p_paper.add_argument("--title", default=None)
    p_paper.add_argument("--citing-date", default=None)
    p_paper.add_argument("--rw-db", type=Path, default=None)
    p_paper.add_argument("--pps-json", type=Path, default=None)
    p_paper.add_argument("--cache", type=Path, default=None)
    p_paper.add_argument("--skip-citation-api", action="store_true")
    p_paper.add_argument("--out", type=Path, default=None)

    # Subcommand: citations
    p_cit = sub.add_parser("citations", help="Verify references from PDF/JATS/JSON or direct DOIs")
    p_cit.add_argument("--input", type=Path, default=None)
    p_cit.add_argument("--doi", action="append")
    p_cit.add_argument("--citing-date", default=None)
    p_cit.add_argument("--rw-db", type=Path, default=None)
    p_cit.add_argument("--cache", type=Path, default=None)
    p_cit.add_argument("--out", type=Path, default=None)

    # Subcommand: scan
    p_scan = sub.add_parser("scan", help="Scan text/PDF/JATS for PPS tortured phrases & LLM leftovers")
    p_scan.add_argument("--input", type=Path, default=None)
    p_scan.add_argument("--text", default=None)
    p_scan.add_argument("--title", default=None)
    p_scan.add_argument("--pps-json", type=Path, default=None)
    p_scan.add_argument("--no-meta-exempt", action="store_true")
    p_scan.add_argument("--out", type=Path, default=None)

    # Subcommand: author
    p_auth = sub.add_parser("author", help="Disambiguate & profile a scholar via OpenAlex + RW DB")
    p_auth.add_argument("--name", required=True)
    p_auth.add_argument("--institution", default=None)
    p_auth.add_argument("--orcid", default=None)
    p_auth.add_argument("--doi", default=None)
    p_auth.add_argument("--subject", default=None)
    p_auth.add_argument("--coauthor", action="append")
    p_auth.add_argument("--email", action="append")
    p_auth.add_argument("--rw-db", type=Path, default=None)
    p_auth.add_argument("--out", type=Path, default=None)

    args = parser.parse_args()

    if args.command == "db":
        out: dict[str, Any] = {}
        if args.download:
            download_retraction_watch_csv(args.csv, url=args.url)
            out["downloaded_csv"] = str(args.csv)
        if args.build:
            out["build"] = build_retraction_db(args.csv, args.db, source_url=args.url)
        if args.stats or args.doi:
            with RetractionWatchDB(args.db) as db:
                if args.stats:
                    out["stats"] = db.stats()
                if args.doi:
                    out["doi_lookup"] = {k: v.to_dict() for k, v in db.batch_lookup_dois(args.doi).items()}
        _write_output(out, None)

    elif args.command == "paper":
        rep = audit_paper_file(
            input_path=args.input,
            doi=args.doi,
            pmid=args.pmid,
            title=args.title,
            citing_pub_date=args.citing_date,
            rw_db_path=args.rw_db,
            pps_json_path=args.pps_json,
            cache_path=args.cache,
            skip_citation_api=args.skip_citation_api,
        )
        _write_output(rep, args.out)

    elif args.command == "citations":
        with CitationVerifier(retraction_db_path=args.rw_db, cache_path=args.cache) as verifier:
            if args.input:
                rep = verifier.verify_file(args.input, citing_pub_date=args.citing_date)
            elif args.doi:
                refs = [{"ref_id": f"doi_{i+1}", "doi": d} for i, d in enumerate(args.doi)]
                rep = verifier.verify_references(refs, citing_pub_date=args.citing_date)
            else:
                parser.error("citations requires --input or --doi")
                return
        _write_output(rep, args.out)

    elif args.command == "scan":
        scanner = TorturedAIScanner(pps_json_path=args.pps_json)
        if args.input:
            rep = scanner.scan_file(args.input, respect_meta_science_exemption=not args.no_meta_exempt)
        elif args.text is not None:
            rep = scanner.scan_text(args.text, title=args.title, respect_meta_science_exemption=not args.no_meta_exempt)
        else:
            parser.error("scan requires --input or --text")
            return
        _write_output(rep, args.out)

    elif args.command == "author":
        with OpenAlexAuthorProfiler(retraction_db_path=args.rw_db) as profiler:
            rep = profiler.profile_author(
                name=args.name,
                institution=args.institution,
                orcid=args.orcid,
                known_doi=args.doi,
                subject_hint=args.subject,
                coauthor_hints=args.coauthor,
                known_emails=args.email,
            )
        _write_output(rep, args.out)


if __name__ == "__main__":
    main()
