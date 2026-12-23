#!/usr/bin/env python3
"""
Target Academic Cohort Builder with Strict Author/ROR Disambiguation
and Cross-Paper Intra-Lab Grouping.

Input: CSV or JSON seed list of researchers with fields:
  - chinese_name (optional)
  - english_name (e.g. "Wei Zhang" or "Zhang Wei")
  - institution (English/Chinese institution name, e.g. "Peking University")
  - title_or_department (optional, used for topic/disambiguation scoring)
  - orcid (optional, highest-confidence anchor)
  - known_doi (optional, single DOI or semicolon-separated DOIs for exact anchor)

Output: Disambiguated cohort manifest JSON containing:
  - `researchers`: per-researcher disambiguated `author_id`, `ror_id`, `works_count`,
    `disambiguation_confidence`, `disambiguation_method`, `oa_works_list`
  - `lab_groups`: cross-paper grouping by corresponding author / lab (OpenAlex ID + ROR)
    with year span & paper list so Phase 4 image & omics engines can directly run
    cross-year intra-lab duplication checks.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import urllib.parse
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from paper_collector import (
    DEFAULT_MAILTO,
    OPENALEX_API_KEY,
    PoliteHttpClient,
    make_paper_id,
    normalize_doi,
    normalize_pmcid,
    normalize_pmid,
)


def _norm_name_tokens(name: str) -> List[str]:
    clean = re.sub(r"[^a-zA-Z0-9\s-]", " ", name or "").lower()
    clean = clean.replace("-", " ")
    return [t for t in clean.split() if t]


def _name_match_score(query_name: str, candidate_name: str) -> float:
    """Order-invariant token similarity handling Chinese 'Last First' vs 'First Last'."""
    q_toks = _norm_name_tokens(query_name)
    c_toks = _norm_name_tokens(candidate_name)
    if not q_toks or not c_toks:
        return 0.0
    if q_toks == c_toks:
        return 1.0
    if sorted(q_toks) == sorted(c_toks):
        return 0.96
    # Check joined given name (e.g. "Ming-Hui" -> "minghui" vs "ming hui")
    q_joined = "".join(sorted(q_toks))
    c_joined = "".join(sorted(c_toks))
    if q_joined == c_joined:
        return 0.94
    q_set, c_set = set(q_toks), set(c_toks)
    inter = len(q_set & c_set)
    union = len(q_set | c_set)
    # Also allow initial match for given name if family name matches
    if inter >= 1 and (q_toks[-1] in c_set or q_toks[0] in c_set):
        return max(inter / union, 0.55)
    return inter / union


def _normalize_orcid(raw: Optional[str]) -> Optional[str]:
    if not raw:
        return None
    m = re.search(r"(\d{4}-\d{4}-\d{4}-\d{3}[\dX])", raw.strip(), re.I)
    return m.group(1).upper() if m else None


class TargetCohortBuilder:
    """Strictly disambiguates academic cohorts via OpenAlex and builds intra-lab groups."""

    def __init__(self, mailto: str = DEFAULT_MAILTO, timeout: float = 25.0) -> None:
        self.mailto = mailto
        self.http = PoliteHttpClient(timeout=timeout, mailto=mailto)
        self._inst_cache: Dict[str, Optional[Dict[str, Any]]] = {}

    def close(self) -> None:
        self.http.close()

    def __enter__(self) -> "TargetCohortBuilder":
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()

    def _oa_get(self, path: str, params: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        url = path if path.startswith("http") else f"https://api.openalex.org{path}"
        p = dict(params or {})
        p["mailto"] = self.mailto
        if OPENALEX_API_KEY:
            p["api_key"] = OPENALEX_API_KEY
        resp = self.http.get(url, params=p, headers={"Accept": "application/json"}, timeout=25.0)
        if resp is not None and resp.status_code == 200:
            try:
                return resp.json()
            except Exception:
                return None
        return None

    def resolve_institution(self, institution_name: str) -> Optional[Dict[str, Any]]:
        """Resolve an institution name to its canonical OpenAlex Institution ID and ROR ID (with ROR v2 fallback)."""
        key = (institution_name or "").strip()
        if not key:
            return None
        if key in self._inst_cache:
            return self._inst_cache[key]
        data = self._oa_get("/institutions", {"search": key, "per-page": 5})
        best = None
        if data and data.get("results"):
            results = data["results"]
            key_low = key.lower()
            for r in results:
                dn = (r.get("display_name") or "").lower()
                acronyms = [a.lower() for a in (r.get("display_name_acronyms") or [])]
                alts = [a.lower() for a in (r.get("display_name_alternatives") or [])]
                if key_low == dn or key_low in acronyms or key_low in alts:
                    best = r
                    break
            if best is None:
                best = results[0]
        if best:
            resolved: Optional[Dict[str, Any]] = {
                "openalex_id": best.get("id"),
                "short_id": (best.get("id") or "").split("/")[-1],
                "ror_id": best.get("ror"),
                "display_name": best.get("display_name"),
                "country_code": best.get("country_code"),
            }
        else:
            resolved = self._resolve_institution_ror_v2(key)
        self._inst_cache[key] = resolved
        return resolved

    def _resolve_institution_ror_v2(self, institution_name: str) -> Optional[Dict[str, Any]]:
        """Fallback institution resolution via official ROR v2 public API."""
        resp = self.http.get(
            "https://api.ror.org/v2/organizations",
            params={"query": institution_name},
            headers={"Accept": "application/json"},
            timeout=15.0,
        )
        if resp is None or resp.status_code != 200:
            return None
        try:
            items = resp.json().get("items") or []
            if not items:
                return None
            top = items[0]
            names = top.get("names") or []
            disp = next((n.get("value") for n in names if "ror_display" in (n.get("types") or [])), None)
            if not disp and names:
                disp = names[0].get("value")
            locs = top.get("locations") or []
            cc = ((locs[0].get("geonames_details") or {}).get("country_code")) if locs else None
            return {
                "openalex_id": None,
                "short_id": None,
                "ror_id": top.get("id"),
                "display_name": disp or institution_name,
                "country_code": cc,
            }
        except Exception:
            return None

    def _fallback_orcid_and_crossref(
        self,
        english_name: str,
        orcid: Optional[str],
        known_dois: List[str],
        inst_info: Optional[Dict[str, Any]],
        max_works: int,
    ) -> Optional[Tuple[Dict[str, Any], float, str, List[Dict[str, Any]]]]:
        """Resilient fallback via ORCID Public API + Crossref API when OpenAlex quota is exhausted."""
        works_out: List[Dict[str, Any]] = []
        author_id: Optional[str] = None
        display_name = english_name
        method = "crossref_author_fallback"
        conf = 0.80

        if orcid:
            r_person = self.http.get(
                f"https://pub.orcid.org/v3.0/{orcid}/person",
                headers={"Accept": "application/json"},
                timeout=15.0,
            )
            if r_person is not None and r_person.status_code == 200:
                p = r_person.json().get("name") or {}
                gn = ((p.get("given-names") or {}).get("value") or "").strip()
                fn = ((p.get("family-name") or {}).get("value") or "").strip()
                if gn or fn:
                    display_name = f"{gn} {fn}".strip()
            r_works = self.http.get(
                f"https://pub.orcid.org/v3.0/{orcid}/works",
                headers={"Accept": "application/json"},
                timeout=20.0,
            )
            if r_works is not None and r_works.status_code == 200:
                author_id = f"ORCID:{orcid}"
                method = "orcid_public_api_fallback"
                conf = 0.99
                for grp in (r_works.json().get("group") or [])[:max_works]:
                    summaries = grp.get("work-summary") or []
                    ws = summaries[0] if summaries else {}
                    title = (((ws.get("title") or {}).get("title") or {}).get("value")) or ""
                    journal = ((ws.get("journal-title") or {}).get("value")) or None
                    pub_yr = ((ws.get("publication-date") or {}).get("year") or {}).get("value")
                    year = int(pub_yr) if pub_yr and str(pub_yr).isdigit() else None
                    doi = None
                    all_eids = list((grp.get("external-ids") or {}).get("external-id") or [])
                    all_eids.extend((ws.get("external-ids") or {}).get("external-id") or [])
                    for eid in all_eids:
                        if (eid.get("external-id-type") or "").lower() == "doi":
                            doi = normalize_doi(eid.get("external-id-value"))
                            if doi:
                                break
                    if not doi:
                        continue
                    works_out.append({
                        "paper_id": make_paper_id(doi, None, None),
                        "openalex_work_id": None,
                        "doi": doi,
                        "pmcid": None,
                        "pmid": None,
                        "title": title,
                        "journal": journal,
                        "year": year,
                        "is_oa": True,
                        "oa_status": "orcid_listed",
                        "oa_pdf_url": None,
                        "oa_landing_url": f"https://doi.org/{doi}",
                        "is_retracted": False,
                        "is_corresponding_target": True,
                        "corresponding_author_ids": [author_id],
                        "corresponding_author_names": [display_name],
                        "corresponding_rors": [inst_info["ror_id"]] if (inst_info and inst_info.get("ror_id")) else [],
                    })

        if not works_out:
            # Verify via known DOI anchor + Crossref author works query
            anchor_verified = False
            for kd in known_dois:
                nd = normalize_doi(kd)
                if not nd:
                    continue
                rc = self.http.get(f"https://api.crossref.org/works/{urllib.parse.quote(nd, safe='')}", params={"mailto": self.mailto}, timeout=15.0)
                if rc is not None and rc.status_code == 200:
                    msg = rc.json().get("message") or {}
                    for a in msg.get("author") or []:
                        aname = f"{a.get('given', '')} {a.get('family', '')}".strip()
                        if _name_match_score(english_name, aname) >= 0.55:
                            anchor_verified = True
                            display_name = aname
                            if a.get("ORCID"):
                                orcid = _normalize_orcid(a["ORCID"])
                            break
            r_cr = self.http.get(
                "https://api.crossref.org/works",
                params={"query.author": display_name, "rows": min(max_works, 20), "mailto": self.mailto},
                headers={"Accept": "application/json"},
                timeout=20.0,
            )
            if r_cr is not None and r_cr.status_code == 200:
                items = (r_cr.json().get("message") or {}).get("items") or []
                author_id = f"ORCID:{orcid}" if orcid else f"CR:{re.sub(r'[^a-z0-9]+', '_', display_name.lower()).strip('_')}"
                method = "crossref_known_doi_fallback" if anchor_verified else "crossref_author_fallback"
                conf = 0.92 if anchor_verified else 0.78
                for it in items:
                    doi = normalize_doi(it.get("DOI"))
                    if not doi:
                        continue
                    # Ensure target author actually appears in item authors
                    matched = any(
                        _name_match_score(display_name, f"{a.get('given', '')} {a.get('family', '')}".strip()) >= 0.65
                        for a in (it.get("author") or [])
                    )
                    if not matched:
                        continue
                    dp = (it.get("issued") or {}).get("date-parts") or [[]]
                    yr = dp[0][0] if dp and dp[0] else None
                    works_out.append({
                        "paper_id": make_paper_id(doi, None, None),
                        "openalex_work_id": None,
                        "doi": doi,
                        "pmcid": None,
                        "pmid": None,
                        "title": (it.get("title") or [""])[0],
                        "journal": (it.get("container-title") or [None])[0],
                        "year": yr,
                        "is_oa": bool(it.get("license")),
                        "oa_status": "crossref_resolved",
                        "oa_pdf_url": next((lk.get("URL") for lk in (it.get("link") or []) if "pdf" in (lk.get("content-type") or "").lower()), None),
                        "oa_landing_url": it.get("URL") or f"https://doi.org/{doi}",
                        "is_retracted": any("retract" in str(u.get("type", "")).lower() for u in (it.get("updated-by") or [])),
                        "is_corresponding_target": True,
                        "corresponding_author_ids": [author_id],
                        "corresponding_author_names": [display_name],
                        "corresponding_rors": [inst_info["ror_id"]] if (inst_info and inst_info.get("ror_id")) else [],
                    })
                    if len(works_out) >= max_works:
                        break

        if not author_id:
            return None
        synth_author = {
            "id": author_id,
            "display_name": display_name,
            "orcid": f"https://orcid.org/{orcid}" if orcid else None,
            "works_count": len(works_out),
            "cited_by_count": None,
            "summary_stats": {},
            "last_known_institutions": [inst_info] if inst_info else [],
        }
        return synth_author, conf, method, works_out

    def _disambiguate_by_orcid(self, orcid: str) -> Optional[Tuple[Dict[str, Any], float, str]]:
        data = self._oa_get(f"/authors/https://orcid.org/{orcid}")
        if data and data.get("id"):
            return data, 1.0, "exact_orcid"
        return None

    def _disambiguate_by_known_doi(
        self, known_doi: str, english_name: str
    ) -> Optional[Tuple[Dict[str, Any], float, str]]:
        doi = normalize_doi(known_doi)
        if not doi:
            return None
        work = self._oa_get(f"/works/https://doi.org/{urllib.parse.quote(doi, safe='/')}")
        if not work:
            return None
        best_aid = None
        best_score = 0.0
        for auth in work.get("authorships") or []:
            a = auth.get("author") or {}
            cand_name = a.get("display_name") or auth.get("raw_author_name") or ""
            sc = _name_match_score(english_name, cand_name)
            if sc > best_score and a.get("id"):
                best_score = sc
                best_aid = a["id"]
        if best_aid and best_score >= 0.55:
            short_id = best_aid.split("/")[-1]
            author_obj = self._oa_get(f"/authors/{short_id}")
            if author_obj and author_obj.get("id"):
                return author_obj, round(min(0.99, 0.85 + 0.14 * best_score), 3), f"known_doi_anchor:{doi}"
        return None

    def _disambiguate_by_name_and_institution(
        self,
        english_name: str,
        inst_info: Optional[Dict[str, Any]],
        title_or_department: str = "",
    ) -> Tuple[Optional[Dict[str, Any]], float, str, List[str]]:
        warnings: List[str] = []
        candidates: List[Dict[str, Any]] = []

        if inst_info and inst_info.get("short_id"):
            # First search strictly filtered by affiliation institution ID
            d1 = self._oa_get(
                "/authors",
                {
                    "search": english_name,
                    "filter": f"affiliations.institution.id:{inst_info['short_id']}",
                    "per-page": 10,
                },
            )
            if d1 and d1.get("results"):
                candidates.extend(d1["results"])

        if not candidates:
            d2 = self._oa_get("/authors", {"search": english_name, "per-page": 10})
            if d2 and d2.get("results"):
                candidates.extend(d2["results"])
                if inst_info:
                    warnings.append("no_direct_institution_filter_hit_fallback_global_search")

        if not candidates:
            return None, 0.0, "unmatched", ["no_openalex_author_candidates"]

        dept_tokens = set(_norm_name_tokens(title_or_department))
        scored: List[Tuple[float, Dict[str, Any]]] = []

        for cand in candidates:
            dn = cand.get("display_name") or ""
            alt_names = cand.get("display_name_alternatives") or []
            name_sc = max([_name_match_score(english_name, dn)] + [_name_match_score(english_name, a) for a in alt_names])

            # Check institution match (current & historical affiliations)
            inst_match = 0.0
            if inst_info:
                target_id = inst_info.get("openalex_id")
                target_ror = inst_info.get("ror_id")
                for lk in cand.get("last_known_institutions") or []:
                    if (target_id and lk.get("id") == target_id) or (target_ror and lk.get("ror") == target_ror):
                        inst_match = 1.0
                        break
                if inst_match == 0.0:
                    for aff in cand.get("affiliations") or []:
                        ai = aff.get("institution") or {}
                        if (target_id and ai.get("id") == target_id) or (target_ror and ai.get("ror") == target_ror):
                            inst_match = 0.85
                            break

            # Topic / department match bonus
            topic_bonus = 0.0
            if dept_tokens:
                cand_topics = " ".join((t.get("display_name") or "") for t in (cand.get("topics") or [])[:8])
                t_toks = set(_norm_name_tokens(cand_topics))
                if dept_tokens & t_toks:
                    topic_bonus = 0.08

            works_n = cand.get("works_count") or 0
            productivity_tiebreak = min(0.05, works_n / 4000.0)

            total = 0.52 * name_sc + 0.35 * inst_match + topic_bonus + productivity_tiebreak
            scored.append((round(total, 4), cand))

        scored.sort(key=lambda x: (-x[0], -(x[1].get("works_count") or 0)))
        top_score, top_cand = scored[0]
        if len(scored) > 1 and (top_score - scored[1][0]) < 0.06:
            warnings.append(
                f"close_homonym_ambiguity: top1={top_cand.get('id')}({top_score}) vs "
                f"top2={scored[1][1].get('id')}({scored[1][0]}) — recommend adding ORCID or known_doi"
            )
        if inst_info and top_score < 0.65:
            warnings.append("low_disambiguation_confidence_verify_manually")

        return top_cand, min(0.95, top_score), "name_institution_scoring", warnings

    def fetch_author_oa_works(
        self,
        author_short_id: str,
        max_works: int = 50,
        only_oa: bool = True,
        min_year: Optional[int] = None,
    ) -> List[Dict[str, Any]]:
        """Retrieve author's works from OpenAlex with OA PDF/PMCID/DOI and corresponding author info."""
        filters = [f"author.id:{author_short_id}"]
        if only_oa:
            filters.append("is_oa:true")
        if min_year:
            filters.append(f"publication_year:>={min_year}")

        works_out: List[Dict[str, Any]] = []
        per_page = min(max_works, 100)
        page = 1
        while len(works_out) < max_works:
            data = self._oa_get(
                "/works",
                {
                    "filter": ",".join(filters),
                    "sort": "publication_year:desc",
                    "per-page": per_page,
                    "page": page,
                },
            )
            if not data or not data.get("results"):
                break
            batch = data["results"]
            for w in batch:
                ids = w.get("ids") or {}
                doi = normalize_doi(ids.get("doi") or w.get("doi"))
                pmcid = normalize_pmcid(ids.get("pmcid"))
                pmid = normalize_pmid(ids.get("pmid"))
                best_oa = w.get("best_oa_location") or {}
                src = (w.get("primary_location") or {}).get("source") or {}

                corr_ids: List[str] = []
                corr_names: List[str] = []
                corr_rors: List[str] = []
                is_corr_target = False
                last_author_fallback: Optional[Tuple[str, str, Optional[str]]] = None

                for auth in w.get("authorships") or []:
                    a = auth.get("author") or {}
                    aid = (a.get("id") or "").split("/")[-1]
                    aname = a.get("display_name") or auth.get("raw_author_name") or ""
                    ror = None
                    for inst in auth.get("institutions") or []:
                        if inst.get("ror"):
                            ror = inst["ror"]
                            break
                    if aid:
                        last_author_fallback = (aid, aname, ror)
                    if auth.get("is_corresponding"):
                        if aid:
                            corr_ids.append(aid)
                            if aid == author_short_id:
                                is_corr_target = True
                        if aname:
                            corr_names.append(aname)
                        if ror:
                            corr_rors.append(ror)

                if not corr_ids and last_author_fallback:
                    corr_ids.append(last_author_fallback[0])
                    corr_names.append(last_author_fallback[1])
                    if last_author_fallback[2]:
                        corr_rors.append(last_author_fallback[2])
                    if last_author_fallback[0] == author_short_id:
                        is_corr_target = True

                works_out.append({
                    "paper_id": make_paper_id(doi, pmcid, pmid),
                    "openalex_work_id": w.get("id"),
                    "doi": doi,
                    "pmcid": pmcid,
                    "pmid": pmid,
                    "title": w.get("title") or w.get("display_name"),
                    "journal": src.get("display_name"),
                    "year": w.get("publication_year"),
                    "is_oa": bool((w.get("open_access") or {}).get("is_oa")),
                    "oa_status": (w.get("open_access") or {}).get("oa_status"),
                    "oa_pdf_url": best_oa.get("pdf_url"),
                    "oa_landing_url": best_oa.get("landing_page_url"),
                    "is_retracted": bool(w.get("is_retracted")),
                    "is_corresponding_target": is_corr_target,
                    "corresponding_author_ids": corr_ids,
                    "corresponding_author_names": corr_names,
                    "corresponding_rors": corr_rors,
                })
                if len(works_out) >= max_works:
                    break
            if len(batch) < per_page:
                break
            page += 1

        return works_out

    def build_cohort(
        self,
        seeds: List[Dict[str, Any]],
        max_works_per_author: int = 40,
        only_oa: bool = True,
        min_year: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Disambiguate all seed researchers and construct cross-paper lab groups."""
        researchers_out: List[Dict[str, Any]] = []
        lab_buckets: Dict[str, Dict[str, Any]] = {}

        for idx, seed in enumerate(seeds):
            cn_name = (seed.get("chinese_name") or "").strip()
            en_name = (seed.get("english_name") or seed.get("name") or "").strip()
            inst_raw = (seed.get("institution") or "").strip()
            dept = (seed.get("title_or_department") or seed.get("department") or "").strip()
            orcid = _normalize_orcid(seed.get("orcid"))
            known_dois = [
                d.strip()
                for d in re.split(r"[;,\s]+", str(seed.get("known_doi") or seed.get("known_dois") or ""))
                if d.strip()
            ]

            inst_info = self.resolve_institution(inst_raw) if inst_raw else None
            author_obj: Optional[Dict[str, Any]] = None
            confidence = 0.0
            method = "unmatched"
            warnings: List[str] = []

            if orcid:
                hit = self._disambiguate_by_orcid(orcid)
                if hit:
                    author_obj, confidence, method = hit

            if author_obj is None and known_dois:
                for kd in known_dois:
                    hit = self._disambiguate_by_known_doi(kd, en_name)
                    if hit:
                        author_obj, confidence, method = hit
                        break

            fallback_works: Optional[List[Dict[str, Any]]] = None
            if author_obj is None and en_name:
                author_obj, confidence, method, warnings = self._disambiguate_by_name_and_institution(
                    en_name, inst_info, dept
                )

            if author_obj is None and (orcid or known_dois or en_name):
                fb = self._fallback_orcid_and_crossref(en_name, orcid, known_dois, inst_info, max_works_per_author)
                if fb is not None:
                    author_obj, confidence, method, fallback_works = fb
                    warnings.append("openalex_unavailable_used_orcid_crossref_ror_fallback")

            if author_obj is None:
                researchers_out.append({
                    "seed_index": idx,
                    "seed": seed,
                    "resolved": False,
                    "disambiguation_confidence": 0.0,
                    "disambiguation_method": method,
                    "warnings": warnings or ["author_not_found"],
                    "oa_works_list": [],
                })
                continue

            short_aid = (author_obj.get("id") or "").split("/")[-1]
            # Extract best ROR from author's last_known_institutions or seed institution
            author_ror = None
            author_inst_name = None
            lk_insts = author_obj.get("last_known_institutions") or []
            if lk_insts:
                author_ror = lk_insts[0].get("ror") or lk_insts[0].get("ror_id")
                author_inst_name = lk_insts[0].get("display_name")
            if not author_ror and inst_info:
                author_ror = inst_info.get("ror_id")
                author_inst_name = author_inst_name or inst_info.get("display_name")

            oa_works = (
                fallback_works
                if fallback_works is not None
                else self.fetch_author_oa_works(
                    short_aid, max_works=max_works_per_author, only_oa=only_oa, min_year=min_year
                )
            )
            # If OpenAlex /works list endpoint returned empty (e.g. anonymous IP daily quota exhausted)
            # but author has works, automatically fall back to ORCID Public API + Crossref using resolved ORCID!
            if not oa_works and (author_obj.get("works_count") or 0) > 0:
                resolved_orcid = _normalize_orcid(author_obj.get("orcid")) or orcid
                fb_inst = {"ror_id": author_ror, "display_name": author_inst_name} if author_ror else inst_info
                fb = self._fallback_orcid_and_crossref(
                    author_obj.get("display_name") or en_name,
                    resolved_orcid,
                    known_dois,
                    fb_inst,
                    max_works_per_author,
                )
                if fb is not None and fb[3]:
                    oa_works = fb[3]
                    # Preserve canonical OpenAlex author_id as corresponding lab key
                    for w in oa_works:
                        w["corresponding_author_ids"] = [short_aid]
                        w["corresponding_author_names"] = [author_obj.get("display_name") or en_name]
                        if author_ror:
                            w["corresponding_rors"] = [author_ror]
                    warnings.append("openalex_works_list_quota_fallback_to_orcid_crossref")

            summary_stats = author_obj.get("summary_stats") or {}
            record = {
                "seed_index": idx,
                "chinese_name": cn_name or None,
                "english_name": en_name,
                "title_or_department": dept or None,
                "resolved": True,
                "author_id": short_aid,
                "openalex_url": author_obj.get("id"),
                "display_name": author_obj.get("display_name"),
                "orcid": author_obj.get("orcid"),
                "ror_id": author_ror,
                "institution_name": author_inst_name or inst_raw or None,
                "works_count": author_obj.get("works_count", 0),
                "cited_by_count": author_obj.get("cited_by_count", 0),
                "h_index": summary_stats.get("h_index"),
                "disambiguation_confidence": confidence,
                "disambiguation_method": method,
                "warnings": warnings,
                "oa_works_count": len(oa_works),
                "retracted_works_in_oa": sum(1 for w in oa_works if w.get("is_retracted")),
                "oa_works_list": oa_works,
            }
            researchers_out.append(record)

            # Group works by canonical corresponding author / lab for cross-year intra-lab checks
            for w in oa_works:
                c_ids = w.get("corresponding_author_ids") or [short_aid]
                c_names = w.get("corresponding_author_names") or [record["display_name"] or en_name]
                c_rors = w.get("corresponding_rors") or ([author_ror] if author_ror else [])
                lab_aid = c_ids[0]
                lab_name = c_names[0] if c_names else lab_aid
                lab_ror = c_rors[0] if c_rors else author_ror
                lab_key = f"{lab_aid}__{(lab_ror or 'no_ror').split('/')[-1]}"

                if lab_key not in lab_buckets:
                    lab_buckets[lab_key] = {
                        "lab_group_id": lab_key,
                        "corresponding_author_id": lab_aid,
                        "corresponding_author_name": lab_name,
                        "ror_id": lab_ror,
                        "seed_researchers": set(),
                        "works_by_paper_id": {},
                    }
                lab_buckets[lab_key]["seed_researchers"].add(short_aid)
                lab_buckets[lab_key]["works_by_paper_id"][w["paper_id"]] = w

        # Finalize lab_groups sorted by number of papers (highest cross-year reuse screening priority first)
        lab_groups: List[Dict[str, Any]] = []
        for g in lab_buckets.values():
            works_sorted = sorted(
                g["works_by_paper_id"].values(),
                key=lambda x: (x.get("year") or 0, x["paper_id"]),
            )
            years = [w["year"] for w in works_sorted if isinstance(w.get("year"), int)]
            n = len(works_sorted)
            lab_groups.append({
                "lab_group_id": g["lab_group_id"],
                "corresponding_author_id": g["corresponding_author_id"],
                "corresponding_author_name": g["corresponding_author_name"],
                "ror_id": g["ror_id"],
                "seed_researcher_ids": sorted(g["seed_researchers"]),
                "paper_count": n,
                "cross_paper_pair_count": n * (n - 1) // 2,
                "year_span": [min(years), max(years)] if years else [],
                "paper_ids": [w["paper_id"] for w in works_sorted],
                "dois": [w["doi"] for w in works_sorted if w.get("doi")],
                "pmcids": [w["pmcid"] for w in works_sorted if w.get("pmcid")],
            })
        lab_groups.sort(key=lambda x: (-x["paper_count"], x["lab_group_id"]))

        return {
            "schema_version": "cohort_manifest.v1",
            "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "total_seeds": len(seeds),
            "resolved_researchers": sum(1 for r in researchers_out if r.get("resolved")),
            "total_unique_oa_papers": len({w["paper_id"] for r in researchers_out for w in r.get("oa_works_list", [])}),
            "total_lab_groups": len(lab_groups),
            "researchers": researchers_out,
            "lab_groups": lab_groups,
        }


def load_seed_list(path: Path) -> List[Dict[str, Any]]:
    """Load researcher seed list from JSON or CSV."""
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, list):
            return data
        if isinstance(data, dict) and isinstance(data.get("researchers"), list):
            return data["researchers"]
        raise ValueError(f"Unsupported JSON seed format in {path}")
    rows: List[Dict[str, Any]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            rows.append({k.strip(): (v.strip() if isinstance(v, str) else v) for k, v in row.items() if k})
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Target Academic Cohort Builder (OpenAlex disambiguation + lab grouping)")
    parser.add_argument("--seed", type=str, required=True, help="Input CSV or JSON seed list of researchers")
    parser.add_argument("--out", type=str, required=True, help="Output cohort manifest JSON path")
    parser.add_argument("--max-works", type=int, default=40, help="Max OA works per researcher")
    parser.add_argument("--include-closed", action="store_true", help="Include non-OA works as well")
    parser.add_argument("--min-year", type=int, default=None, help="Minimum publication year filter")
    args = parser.parse_args()

    seeds = load_seed_list(Path(args.seed))
    with TargetCohortBuilder() as builder:
        manifest = builder.build_cohort(
            seeds,
            max_works_per_author=args.max_works,
            only_oa=not args.include_closed,
            min_year=args.min_year,
        )

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[OK] Cohort built: {manifest['resolved_researchers']}/{manifest['total_seeds']} resolved, "
        f"{manifest['total_unique_oa_papers']} unique OA papers, "
        f"{manifest['total_lab_groups']} lab groups -> {out_path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
