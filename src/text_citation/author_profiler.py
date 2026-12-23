"""OpenAlex Author Disambiguation & Objective Triage Risk Profiler.

Designed specifically to prevent Chinese romanization homonym collisions (e.g., 'Wei Zhang',
'Li Wang') when profiling scholars from OpenAlex, using:
  1. Direct ORCID lookup (highest certainty)
  2. Direct Known-DOI anchor lookup (resolves exact OpenAlex Author ID from a known paper)
  3. Institution ROR + OpenAlex Institution ID filtering
  4. Subject domain & co-author consistency scoring + explicit ambiguity guard

Once disambiguated, computes an objective Triage Risk Profile (strictly L3 prioritization
signals, never standalone misconduct accusations):
  - Annual publication velocity (peak year, 3-year average, career timeline)
  - Retraction count in own works (OpenAlex `is_retracted` + local `retraction_watch.sqlite`)
  - Frequent co-authors' retraction counts (queried by exact disambiguated OpenAlex Author IDs)
  - Open-Access & PMC (`PMCID`) availability counts (auditability for Phase 4 full-text/image pipeline)
  - Non-institutional / free-webmail email domains if present in affiliation metadata or inputs
"""

from __future__ import annotations

import argparse
import json
import os
import re
import time
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote

import requests
from rapidfuzz import fuzz

try:
    from .citation_verifier import APISQLiteCache
    from .retraction_db import RetractionWatchDB
    from .utils import (
        DEFAULT_MAILTO,
        DEFAULT_USER_AGENT,
        LEVEL_L3,
        extract_surname,
        normalize_doi,
        normalize_person_name,
        normalize_text_for_match,
        resolve_default_cache_dir,
        resolve_default_data_dir,
    )
except ImportError:  # pragma: no cover
    from citation_verifier import APISQLiteCache
    from retraction_db import RetractionWatchDB
    from utils import (
        DEFAULT_MAILTO,
        DEFAULT_USER_AGENT,
        LEVEL_L3,
        extract_surname,
        normalize_doi,
        normalize_person_name,
        normalize_text_for_match,
        resolve_default_cache_dir,
        resolve_default_data_dir,
    )

OPENALEX_API = "https://api.openalex.org"

FREE_WEBMAIL_DOMAINS: frozenset[str] = frozenset(
    {
        "163.com",
        "126.com",
        "qq.com",
        "foxmail.com",
        "sina.com",
        "sina.cn",
        "sohu.com",
        "yeah.net",
        "139.com",
        "189.cn",
        "aliyun.com",
        "gmail.com",
        "googlemail.com",
        "hotmail.com",
        "outlook.com",
        "live.com",
        "msn.com",
        "yahoo.com",
        "yahoo.com.cn",
        "icloud.com",
        "proton.me",
        "protonmail.com",
        "aol.com",
        "yandex.ru",
        "mail.ru",
    }
)

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
ORCID_RE = re.compile(r"(\d{4}-\d{4}-\d{4}-\d{3}[0-9X])", re.IGNORECASE)


def normalize_orcid(raw: Optional[str]) -> Optional[str]:
    if not raw:
        return None
    m = ORCID_RE.search(raw.strip())
    if not m:
        return None
    return f"https://orcid.org/{m.group(1).upper()}"


def short_oa_id(oa_url: Optional[str]) -> Optional[str]:
    if not oa_url:
        return None
    return oa_url.rstrip("/").split("/")[-1]


def _name_match_score(query_name: str, cand_name: str) -> float:
    """Compare author display names handling 'First Last' vs 'Last First' Chinese romanization."""
    qn = normalize_person_name(query_name)
    cn = normalize_person_name(cand_name)
    if not qn or not cn:
        return 0.0
    if qn == cn:
        return 100.0
    qtoks = qn.split()
    ctoks = cn.split()
    if sorted(qtoks) == sorted(ctoks):
        return 98.0
    return float(fuzz.token_sort_ratio(qn, cn))


class OpenAlexAuthorProfiler:
    """Strict author disambiguation and objective triage risk profiler powered by OpenAlex + RW DB."""

    def __init__(
        self,
        retraction_db_path: str | Path | None = None,
        cache_path: str | Path | None = None,
        mailto: str = DEFAULT_MAILTO,
        timeout_seconds: float = 20.0,
    ) -> None:
        self.mailto = mailto
        self.api_key = os.environ.get("OPENALEX_API_KEY")
        self.timeout_seconds = timeout_seconds
        self.headers = {"User-Agent": f"PaperDataIntegrityAudit/1.0 (mailto:{mailto})"}
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        self.cache = APISQLiteCache(cache_path or (resolve_default_cache_dir() / "citation_cache.sqlite"))

        rw_path = Path(retraction_db_path) if retraction_db_path else resolve_default_data_dir() / "retraction_watch.sqlite"
        self.rw_db: Optional[RetractionWatchDB] = RetractionWatchDB(rw_path) if rw_path.exists() else None

    def close(self) -> None:
        self.session.close()
        self.cache.close()
        if self.rw_db is not None:
            self.rw_db.close()

    def __enter__(self) -> "OpenAlexAuthorProfiler":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()

    def _oa_get(self, path: str, params: Optional[dict[str, Any]] = None) -> tuple[int, dict[str, Any]]:
        url = path if path.startswith("http") else f"{OPENALEX_API}/{path.lstrip('/')}"
        req_params = dict(params or {})
        req_params.setdefault("mailto", self.mailto)
        if self.api_key:
            req_params["api_key"] = self.api_key

        cache_key = f"{url}?{json.dumps(sorted((k, str(v)) for k, v in req_params.items() if k != 'api_key'))}"
        cached = self.cache.get("openalex", cache_key)
        if cached is not None:
            return cached

        for attempt in range(3):
            try:
                resp = self.session.get(url, params=req_params, timeout=self.timeout_seconds)
                if resp.status_code == 429 or resp.status_code >= 500:
                    time.sleep(0.8 * (2**attempt))
                    continue
                payload = resp.json() if resp.content else {}
                if not isinstance(payload, dict):
                    payload = {"data": payload}
                self.cache.set("openalex", cache_key, resp.status_code, payload)
                return resp.status_code, payload
            except requests.RequestException:
                time.sleep(0.8 * (2**attempt))
        return 0, {}

    # -------------------------------------------------------------------------
    # Step (a): Strict Author Disambiguation
    # -------------------------------------------------------------------------

    def resolve_institution(self, institution_name: str) -> list[dict[str, Any]]:
        """Resolve an institution name to canonical OpenAlex Institution IDs + ROR IDs."""
        status, data = self._oa_get(
            "institutions",
            params={
                "search": institution_name,
                "per-page": 5,
                "select": "id,ror,display_name,country_code,type,works_count,display_name_acronyms,display_name_alternatives",
            },
        )
        if status != 200:
            return []
        results = data.get("results") or []
        out = []
        for inst in results:
            out.append(
                {
                    "openalex_id": inst.get("id"),
                    "short_id": short_oa_id(inst.get("id")),
                    "ror": inst.get("ror"),
                    "display_name": inst.get("display_name"),
                    "country_code": inst.get("country_code"),
                    "type": inst.get("type"),
                    "works_count": inst.get("works_count", 0),
                }
            )
        return out

    def _resolve_via_orcid(self, orcid: str) -> Optional[dict[str, Any]]:
        norm_orcid = normalize_orcid(orcid)
        if not norm_orcid:
            return None
        status, data = self._oa_get(f"authors/{quote(norm_orcid, safe='')}")
        if status == 200 and data.get("id"):
            return data
        return None

    def _resolve_via_known_doi(self, doi: str, author_name: str) -> Optional[dict[str, Any]]:
        nd = normalize_doi(doi)
        if not nd:
            return None
        status, work = self._oa_get(f"works/https://doi.org/{quote(nd, safe='')}")
        if status != 200 or not work.get("authorships"):
            return None
        best_id = None
        best_score = 0.0
        for au in work.get("authorships") or []:
            aobj = au.get("author") or {}
            cand_name = aobj.get("display_name") or au.get("raw_author_name") or ""
            score = _name_match_score(author_name, cand_name)
            if score > best_score and aobj.get("id"):
                best_score = score
                best_id = aobj["id"]
        if best_id and best_score >= 70.0:
            st_a, author_obj = self._oa_get(f"authors/{short_oa_id(best_id)}")
            if st_a == 200 and author_obj.get("id"):
                return author_obj
        return None

    def _score_candidate(
        self,
        cand: dict[str, Any],
        author_name: str,
        target_inst_ids: set[str],
        target_rors: set[str],
        subject_hint: Optional[str] = None,
        coauthor_hints: Optional[list[str]] = None,
    ) -> dict[str, Any]:
        score = 0.0
        reasons: list[str] = []

        disp = cand.get("display_name") or ""
        alt_names = cand.get("display_name_alternatives") or []
        best_name_sim = max(
            [_name_match_score(author_name, disp)] + [_name_match_score(author_name, a) for a in alt_names]
        )
        if best_name_sim >= 95:
            score += 25.0
            reasons.append(f"exact_name_match({best_name_sim:.0f})")
        elif best_name_sim >= 80:
            score += 15.0
            reasons.append(f"close_name_match({best_name_sim:.0f})")

        # Institution ROR / ID match
        last_insts = cand.get("last_known_institutions") or []
        all_affs = [a.get("institution") or {} for a in (cand.get("affiliations") or [])]
        last_ids = {short_oa_id(i.get("id")) for i in last_insts if i.get("id")}
        last_rors = {i.get("ror") for i in last_insts if i.get("ror")}
        aff_ids = {short_oa_id(i.get("id")) for i in all_affs if i.get("id")}
        aff_rors = {i.get("ror") for i in all_affs if i.get("ror")}

        if (last_ids & target_inst_ids) or (last_rors & target_rors):
            score += 30.0
            reasons.append("current_institution_ror_match")
        elif (aff_ids & target_inst_ids) or (aff_rors & target_rors):
            score += 20.0
            reasons.append("historical_institution_ror_match")
        elif target_inst_ids:
            score -= 10.0
            reasons.append("institution_mismatch")

        # ORCID verified profile bonus
        if cand.get("orcid"):
            score += 10.0
            reasons.append("has_orcid")

        # Subject domain consistency
        topics = [t.get("display_name", "") for t in (cand.get("topics") or [])[:10]]
        fields = [
            (t.get("field") or {}).get("display_name", "")
            for t in (cand.get("topics") or [])[:10]
        ]
        domains = [
            (t.get("domain") or {}).get("display_name", "")
            for t in (cand.get("topics") or [])[:10]
        ]
        topic_blob = normalize_text_for_match(" ".join(topics + fields + domains))

        subject_matched = None
        if subject_hint:
            hint_toks = [t for t in normalize_text_for_match(subject_hint).split() if len(t) >= 3]
            if hint_toks:
                hits = [t for t in hint_toks if t in topic_blob]
                if hits:
                    score += 25.0
                    subject_matched = True
                    reasons.append(f"subject_domain_match({','.join(hits[:4])})")
                else:
                    score -= 15.0
                    subject_matched = False
                    reasons.append("subject_domain_mismatch")

        # Co-author consistency (only fetch recent 25 works if coauthor hints supplied)
        coauthor_matches: list[str] = []
        if coauthor_hints and cand.get("id"):
            aid = short_oa_id(cand["id"])
            st_w, wdata = self._oa_get(
                "works",
                params={
                    "filter": f"authorships.author.id:{aid}",
                    "per-page": 25,
                    "sort": "cited_by_count:desc",
                    "select": "id,authorships",
                },
            )
            if st_w == 200:
                co_names: set[str] = set()
                for w in wdata.get("results") or []:
                    for au in w.get("authorships") or []:
                        cn = (au.get("author") or {}).get("display_name") or ""
                        if cn:
                            co_names.add(normalize_person_name(cn))
                for hint in coauthor_hints:
                    hnorm = normalize_person_name(hint)
                    if any(_name_match_score(hnorm, cn) >= 85 for cn in co_names):
                        coauthor_matches.append(hint)
                if coauthor_matches:
                    score += min(30.0, 15.0 * len(coauthor_matches))
                    reasons.append(f"coauthor_match({','.join(coauthor_matches[:3])})")
                else:
                    score -= 10.0
                    reasons.append("no_coauthor_overlap")

        # Modest tie-breaker for active publication profile (capped so it never overwhelms domain/coauthor)
        works_cnt = int(cand.get("works_count") or 0)
        if works_cnt >= 20:
            score += 5.0
        elif works_cnt <= 2:
            score -= 5.0

        return {
            "openalex_id": cand.get("id"),
            "short_id": short_oa_id(cand.get("id")),
            "display_name": disp,
            "orcid": cand.get("orcid"),
            "works_count": works_cnt,
            "cited_by_count": int(cand.get("cited_by_count") or 0),
            "h_index": (cand.get("summary_stats") or {}).get("h_index"),
            "last_known_institutions": [
                {
                    "id": i.get("id"),
                    "ror": i.get("ror"),
                    "display_name": i.get("display_name"),
                    "country_code": i.get("country_code"),
                }
                for i in last_insts[:3]
            ],
            "top_topics": topics[:5],
            "score": round(score, 2),
            "reasons": reasons,
            "subject_matched": subject_matched,
            "coauthor_matches": coauthor_matches,
            "_raw": cand,
        }

    def disambiguate_author(
        self,
        name: str,
        institution: Optional[str] = None,
        orcid: Optional[str] = None,
        known_doi: Optional[str] = None,
        subject_hint: Optional[str] = None,
        coauthor_hints: Optional[list[str]] = None,
    ) -> dict[str, Any]:
        """Strictly disambiguate an author to a single OpenAlex Author ID (or report ambiguity)."""
        # 1. Exact ORCID resolution
        if orcid:
            author_obj = self._resolve_via_orcid(orcid)
            if author_obj:
                return {
                    "matched": True,
                    "disambiguation_method": "orcid_exact",
                    "disambiguation_confidence": "high",
                    "homonym_collision_warning": False,
                    "selected_author": self._summarize_author_obj(author_obj),
                    "resolved_institutions": [],
                    "candidates_evaluated": 1,
                    "top_candidates": [],
                    "_raw_author": author_obj,
                }

        # 2. Exact Known-DOI anchor resolution
        if known_doi:
            author_obj = self._resolve_via_known_doi(known_doi, name)
            if author_obj:
                return {
                    "matched": True,
                    "disambiguation_method": "known_doi_anchor",
                    "disambiguation_confidence": "high",
                    "homonym_collision_warning": False,
                    "selected_author": self._summarize_author_obj(author_obj),
                    "resolved_institutions": [],
                    "candidates_evaluated": 1,
                    "top_candidates": [],
                    "_raw_author": author_obj,
                }

        # 3. Institution ROR + Name + Subject + Co-author disambiguation
        resolved_insts = self.resolve_institution(institution) if institution else []
        target_inst_ids = {i["short_id"] for i in resolved_insts[:2] if i.get("short_id")}
        target_rors = {i["ror"] for i in resolved_insts[:2] if i.get("ror")}

        # Build query variants (standard order + reversed 2-token Chinese romanization)
        name_queries = [name.strip()]
        toks = name.strip().split()
        if len(toks) == 2:
            rev = f"{toks[1]} {toks[0]}"
            if rev.lower() != name.strip().lower():
                name_queries.append(rev)

        raw_candidates: dict[str, dict[str, Any]] = {}
        if target_inst_ids:
            inst_filter = "|".join(sorted(target_inst_ids))
            for nq in name_queries:
                st, data = self._oa_get(
                    "authors",
                    params={
                        "filter": f"display_name.search:{nq},affiliations.institution.id:{inst_filter}",
                        "per-page": 15,
                        "sort": "works_count:desc",
                    },
                )
                if st == 200:
                    for a in data.get("results") or []:
                        if a.get("id"):
                            raw_candidates[a["id"]] = a
        else:
            st, data = self._oa_get(
                "authors",
                params={"search": name.strip(), "per-page": 15, "sort": "works_count:desc"},
            )
            if st == 200:
                for a in data.get("results") or []:
                    if a.get("id"):
                        raw_candidates[a["id"]] = a

        if not raw_candidates:
            return {
                "matched": False,
                "disambiguation_method": "institution_name_search",
                "disambiguation_confidence": "none",
                "homonym_collision_warning": False,
                "selected_author": None,
                "resolved_institutions": resolved_insts,
                "candidates_evaluated": 0,
                "top_candidates": [],
                "_raw_author": None,
            }

        scored = [
            self._score_candidate(
                cand,
                author_name=name,
                target_inst_ids=target_inst_ids,
                target_rors=target_rors,
                subject_hint=subject_hint,
                coauthor_hints=coauthor_hints,
            )
            for cand in raw_candidates.values()
        ]
        scored.sort(key=lambda c: (c["score"], c["works_count"]), reverse=True)

        top = scored[0]
        runner_up = scored[1] if len(scored) > 1 else None
        gap = (top["score"] - runner_up["score"]) if runner_up else 999.0

        # Detect Chinese homonym collision risk (e.g., multiple active Wei Zhangs at same university)
        homonym_warning = False
        if runner_up and runner_up["works_count"] >= 10 and gap < 15.0:
            homonym_warning = True

        if homonym_warning:
            confidence = "ambiguous"
        elif top["score"] >= 55.0 and (gap >= 15.0 or (runner_up and runner_up["works_count"] <= 5)):
            confidence = "high"
        elif top["score"] >= 40.0:
            confidence = "medium"
        else:
            confidence = "ambiguous"

        public_candidates = [{k: v for k, v in c.items() if k != "_raw"} for c in scored[:5]]
        return {
            "matched": True,
            "disambiguation_method": "institution_ror_scoring",
            "disambiguation_confidence": confidence,
            "homonym_collision_warning": homonym_warning,
            "selected_author": self._summarize_author_obj(top["_raw"]),
            "selected_score": top["score"],
            "selected_reasons": top["reasons"],
            "resolved_institutions": resolved_insts[:3],
            "candidates_evaluated": len(scored),
            "top_candidates": public_candidates,
            "_raw_author": top["_raw"],
        }

    @staticmethod
    def _summarize_author_obj(author_obj: dict[str, Any]) -> dict[str, Any]:
        return {
            "openalex_id": author_obj.get("id"),
            "short_id": short_oa_id(author_obj.get("id")),
            "display_name": author_obj.get("display_name"),
            "orcid": author_obj.get("orcid"),
            "works_count": int(author_obj.get("works_count") or 0),
            "cited_by_count": int(author_obj.get("cited_by_count") or 0),
            "h_index": (author_obj.get("summary_stats") or {}).get("h_index"),
            "i10_index": (author_obj.get("summary_stats") or {}).get("i10_index"),
            "last_known_institutions": [
                {
                    "id": i.get("id"),
                    "ror": i.get("ror"),
                    "display_name": i.get("display_name"),
                    "country_code": i.get("country_code"),
                }
                for i in (author_obj.get("last_known_institutions") or [])[:5]
            ],
            "top_topics": [
                {
                    "name": t.get("display_name"),
                    "field": (t.get("field") or {}).get("display_name"),
                    "count": t.get("count"),
                }
                for t in (author_obj.get("topics") or [])[:8]
            ],
        }

    # -------------------------------------------------------------------------
    # Step (b): Objective Triage Risk Profile
    # -------------------------------------------------------------------------

    def profile_author(
        self,
        name: str,
        institution: Optional[str] = None,
        orcid: Optional[str] = None,
        known_doi: Optional[str] = None,
        subject_hint: Optional[str] = None,
        coauthor_hints: Optional[list[str]] = None,
        known_emails: Optional[list[str]] = None,
        max_works_sample: int = 100,
    ) -> dict[str, Any]:
        """Disambiguate scholar and compute their objective L3 Triage Risk Profile."""
        t0 = time.perf_counter()
        disamb = self.disambiguate_author(
            name=name,
            institution=institution,
            orcid=orcid,
            known_doi=known_doi,
            subject_hint=subject_hint,
            coauthor_hints=coauthor_hints,
        )
        raw_author = disamb.pop("_raw_author", None)
        if not disamb["matched"] or raw_author is None:
            return {
                "query": {"name": name, "institution": institution, "orcid": orcid, "known_doi": known_doi},
                "disambiguation": disamb,
                "triage_profile": None,
                "elapsed_seconds": round(time.perf_counter() - t0, 3),
            }

        aid = short_oa_id(raw_author["id"])
        assert aid is not None

        # 1. Annual Publication Velocity (career-wide from counts_by_year)
        counts_by_year = sorted(
            [
                {"year": int(x["year"]), "works_count": int(x.get("works_count", 0))}
                for x in (raw_author.get("counts_by_year") or [])
                if x.get("year")
            ],
            key=lambda x: x["year"],
        )
        peak_entry = max(counts_by_year, key=lambda x: x["works_count"], default={"year": None, "works_count": 0})
        recent_3 = counts_by_year[-3:] if counts_by_year else []
        recent_3_avg = round(sum(x["works_count"] for x in recent_3) / len(recent_3), 2) if recent_3 else 0.0

        # 2. Fetch sample of recent works (1 request up to 100 works; fast & budget-friendly!)
        st_w, wdata = self._oa_get(
            "works",
            params={
                "filter": f"authorships.author.id:{aid}",
                "per-page": min(max_works_sample, 200),
                "sort": "publication_year:desc",
                "select": "id,doi,ids,title,publication_year,is_retracted,open_access,best_oa_location,authorships",
            },
        )
        works = wdata.get("results") or [] if st_w == 200 else []

        # 3. Exact OpenAlex retracted count for this disambiguated Author ID (1 call)
        st_ret, ret_data = self._oa_get(
            "works",
            params={
                "filter": f"authorships.author.id:{aid},is_retracted:true",
                "per-page": 50,
                "select": "id,doi,title,publication_year",
            },
        )
        oa_retracted_count = int((ret_data.get("meta") or {}).get("count", 0)) if st_ret == 200 else 0
        oa_retracted_works = [
            {
                "openalex_id": w.get("id"),
                "doi": normalize_doi(w.get("doi")),
                "title": w.get("title"),
                "year": w.get("publication_year"),
                "source": "openalex",
            }
            for w in (ret_data.get("results") or [])
        ]

        # Cross-check sampled work DOIs against local Retraction Watch SQLite DB
        rw_retracted_works: list[dict[str, Any]] = []
        rw_eoc_works: list[dict[str, Any]] = []
        sample_dois = [normalize_doi(w.get("doi")) for w in works if normalize_doi(w.get("doi"))]
        if self.rw_db is not None and sample_dois:
            rw_map = self.rw_db.batch_lookup_dois(sample_dois)
            for doi_str, st_rw in rw_map.items():
                if not st_rw.matched:
                    continue
                item = {
                    "doi": doi_str,
                    "effective_status": st_rw.effective_status,
                    "earliest_retraction_date": st_rw.earliest_retraction_date,
                    "reasons": st_rw.reasons,
                    "source": "retraction_watch_db",
                }
                if st_rw.is_retracted:
                    rw_retracted_works.append(item)
                elif st_rw.is_expression_of_concern:
                    rw_eoc_works.append(item)

        # Deduplicated own retraction count across OpenAlex + RW DB
        own_retr_dois = {w["doi"] for w in oa_retracted_works if w.get("doi")} | {
            w["doi"] for w in rw_retracted_works if w.get("doi")
        }
        own_retraction_count = max(oa_retracted_count, len(own_retr_dois))

        # 4. Frequent Co-authors & their Retraction Counts (1 single grouped OpenAlex call!)
        coauthor_counts: Counter[str] = Counter()
        coauthor_names: dict[str, str] = {}
        extracted_emails: set[str] = set(known_emails or [])

        oa_sample_count = 0
        pmc_sample_count = 0
        pdf_sample_count = 0
        sample_pmcids: list[str] = []

        for w in works:
            oa_info = w.get("open_access") or {}
            if oa_info.get("is_oa"):
                oa_sample_count += 1
            ids_obj = w.get("ids") or {}
            pmcid = ids_obj.get("pmcid")
            if pmcid:
                pmc_sample_count += 1
                if len(sample_pmcids) < 20:
                    sample_pmcids.append(pmcid.rstrip("/").split("/")[-1])
            best_loc = w.get("best_oa_location") or {}
            if best_loc.get("pdf_url"):
                pdf_sample_count += 1

            for au in w.get("authorships") or []:
                aobj = au.get("author") or {}
                cid = short_oa_id(aobj.get("id"))
                if cid and cid != aid:
                    coauthor_counts[cid] += 1
                    if cid not in coauthor_names and aobj.get("display_name"):
                        coauthor_names[cid] = aobj["display_name"]
                # Scan affiliation strings for emails if present
                for aff_str in au.get("raw_affiliation_strings") or []:
                    for m in EMAIL_RE.finditer(aff_str):
                        extracted_emails.add(m.group(0).lower())

        top_coauthors_raw = [(cid, cnt) for cid, cnt in coauthor_counts.most_common(15) if cnt >= 2]
        coauthor_retr_map: dict[str, int] = {}
        if top_coauthors_raw:
            co_ids_pipe = "|".join(cid for cid, _ in top_coauthors_raw)
            st_cr, cr_data = self._oa_get(
                "works",
                params={
                    "filter": f"authorships.author.id:{co_ids_pipe},is_retracted:true",
                    "group_by": "authorships.author.id",
                },
            )
            if st_cr == 200:
                for grp in cr_data.get("group_by") or []:
                    gid = short_oa_id(grp.get("key"))
                    if gid:
                        coauthor_retr_map[gid] = int(grp.get("count", 0))

        frequent_coauthors = [
            {
                "openalex_id": f"https://openalex.org/{cid}",
                "short_id": cid,
                "display_name": coauthor_names.get(cid, ""),
                "coauthored_works_in_sample": cnt,
                "retracted_works_count": coauthor_retr_map.get(cid, 0),
            }
            for cid, cnt in top_coauthors_raw
        ]
        coauthors_with_retractions = [c for c in frequent_coauthors if c["retracted_works_count"] > 0]

        # 5. Aggregate OA & PMC availability across ALL works of this author (fast meta.count queries)
        st_oa_all, oa_all_data = self._oa_get(
            "works",
            params={"filter": f"authorships.author.id:{aid},open_access.is_oa:true", "per-page": 1},
        )
        total_oa_works = int((oa_all_data.get("meta") or {}).get("count", oa_sample_count)) if st_oa_all == 200 else oa_sample_count

        st_pmc_all, pmc_all_data = self._oa_get(
            "works",
            params={"filter": f"authorships.author.id:{aid},has_pmcid:true", "per-page": 1},
        )
        total_pmc_works = int((pmc_all_data.get("meta") or {}).get("count", pmc_sample_count)) if st_pmc_all == 200 else pmc_sample_count

        total_works = max(int(raw_author.get("works_count") or 0), len(works))

        # 6. Email domain classification
        email_details: list[dict[str, Any]] = []
        free_webmail_emails: list[str] = []
        for em in sorted(extracted_emails):
            m = EMAIL_RE.search(em)
            if not m:
                continue
            domain = m.group(1).lower()
            is_free = domain in FREE_WEBMAIL_DOMAINS
            email_details.append({"email": em, "domain": domain, "is_free_webmail": is_free})
            if is_free:
                free_webmail_emails.append(em)

        # 7. Objective L3 Triage Signals (strictly prioritization, never misconduct accusations)
        triage_signals: list[dict[str, Any]] = []
        if disamb["homonym_collision_warning"]:
            triage_signals.append(
                {
                    "level": LEVEL_L3,
                    "code": "AUTHOR_DISAMBIGUATION_AMBIGUOUS",
                    "message": (
                        "Multiple active OpenAlex author profiles match this name and institution; "
                        "supply ORCID, known DOI, subject_hint, or coauthor_hints to lock identity."
                    ),
                }
            )
        if own_retraction_count > 0:
            triage_signals.append(
                {
                    "level": LEVEL_L3,
                    "code": "PRIOR_OWN_RETRACTIONS",
                    "message": f"Author has {own_retraction_count} retracted work(s) across OpenAlex / Retraction Watch.",
                    "count": own_retraction_count,
                }
            )
        if rw_eoc_works:
            triage_signals.append(
                {
                    "level": LEVEL_L3,
                    "code": "PRIOR_OWN_EOC",
                    "message": f"Author has {len(rw_eoc_works)} Expression(s) of Concern in Retraction Watch.",
                    "count": len(rw_eoc_works),
                }
            )
        if coauthors_with_retractions:
            triage_signals.append(
                {
                    "level": LEVEL_L3,
                    "code": "FREQUENT_COAUTHOR_RETRACTIONS",
                    "message": (
                        f"{len(coauthors_with_retractions)} of top {len(frequent_coauthors)} frequent co-authors "
                        f"have prior retracted works."
                    ),
                    "count": len(coauthors_with_retractions),
                }
            )
        if peak_entry["works_count"] >= 30:
            triage_signals.append(
                {
                    "level": LEVEL_L3,
                    "code": "HIGH_PUBLICATION_VELOCITY",
                    "message": (
                        f"Peak annual output reached {peak_entry['works_count']} works in {peak_entry['year']} "
                        f"(3-year avg: {recent_3_avg}/yr). Contextual triage metric only; large labs naturally publish at high volume."
                    ),
                }
            )
        if free_webmail_emails:
            triage_signals.append(
                {
                    "level": LEVEL_L3,
                    "code": "NON_INSTITUTIONAL_EMAIL_DOMAINS",
                    "message": (
                        f"Detected {len(free_webmail_emails)} non-institutional/free webmail address(es) in metadata. "
                        "Weak contextual triage signal only."
                    ),
                    "emails": free_webmail_emails,
                }
            )

        profile = {
            "disclaimer": (
                "All metrics below are objective bibliometric triage signals (L3) for audit prioritization only. "
                "They do NOT constitute evidence of research misconduct."
            ),
            "publication_velocity": {
                "total_works_count": total_works,
                "peak_annual_works": peak_entry["works_count"],
                "peak_year": peak_entry["year"],
                "recent_3yr_avg_works": recent_3_avg,
                "works_by_year": counts_by_year,
            },
            "retraction_history": {
                "own_retraction_count": own_retraction_count,
                "openalex_retracted_count": oa_retracted_count,
                "rw_db_sample_retracted_count": len(rw_retracted_works),
                "rw_db_sample_eoc_count": len(rw_eoc_works),
                "own_retracted_works": oa_retracted_works + [
                    w for w in rw_retracted_works if w["doi"] not in {x.get("doi") for x in oa_retracted_works}
                ],
                "own_eoc_works": rw_eoc_works,
                "frequent_coauthors_checked": len(frequent_coauthors),
                "frequent_coauthors_with_retractions_count": len(coauthors_with_retractions),
                "frequent_coauthors_with_retractions": coauthors_with_retractions,
                "top_frequent_coauthors": frequent_coauthors[:10],
            },
            "open_access_availability": {
                "total_oa_works": total_oa_works,
                "oa_ratio": round(total_oa_works / total_works, 4) if total_works > 0 else 0.0,
                "total_pmc_works": total_pmc_works,
                "pmc_ratio": round(total_pmc_works / total_works, 4) if total_works > 0 else 0.0,
                "sampled_works_count": len(works),
                "sampled_pdf_url_count": pdf_sample_count,
                "sample_pmcids": sample_pmcids,
            },
            "email_metadata": {
                "emails_found_count": len(email_details),
                "free_webmail_count": len(free_webmail_emails),
                "emails": email_details,
            },
            "triage_signals": triage_signals,
        }

        return {
            "query": {
                "name": name,
                "institution": institution,
                "orcid": orcid,
                "known_doi": known_doi,
                "subject_hint": subject_hint,
                "coauthor_hints": coauthor_hints,
            },
            "disambiguation": disamb,
            "triage_profile": profile,
            "elapsed_seconds": round(time.perf_counter() - t0, 3),
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="OpenAlex Author Disambiguation & Triage Risk Profiler")
    parser.add_argument("--name", required=True, help="Scholar name (e.g., 'Yigong Shi')")
    parser.add_argument("--institution", help="Institution name (e.g., 'Tsinghua University')")
    parser.add_argument("--orcid", help="Optional ORCID (e.g., '0000-0003-2030-168X')")
    parser.add_argument("--doi", help="Optional known paper DOI for exact author anchor")
    parser.add_argument("--subject", help="Optional subject domain hint (e.g., 'structural biology')")
    parser.add_argument("--coauthor", action="append", help="Optional known co-author name(s)")
    parser.add_argument("--email", action="append", help="Optional known correspondence email(s)")
    parser.add_argument("--rw-db", type=Path, default=None, help="Path to retraction_watch.sqlite")
    parser.add_argument("--out", type=Path, default=None, help="Optional output JSON report path")
    args = parser.parse_args()

    with OpenAlexAuthorProfiler(retraction_db_path=args.rw_db) as profiler:
        report = profiler.profile_author(
            name=args.name,
            institution=args.institution,
            orcid=args.orcid,
            known_doi=args.doi,
            subject_hint=args.subject,
            coauthor_hints=args.coauthor,
            known_emails=args.email,
        )

    out_str = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(out_str, encoding="utf-8")
        print(f"Saved author profile to {args.out}")
    else:
        print(out_str)


if __name__ == "__main__":
    main()
