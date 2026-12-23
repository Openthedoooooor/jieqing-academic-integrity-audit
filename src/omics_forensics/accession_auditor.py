#!/usr/bin/env python3
"""Public Omics Repository Accession & Metadata Auditor (R2 Module).

Extracts sequencing and multi-omics repository accessions from paper text/XML
(GEO, SRA, ENA, DDBJ, BioProject, GSA/NGDC, PRIDE, MetaboLights) and audits them
against live public APIs (NCBI E-utilities, GEO SOFT brief, ENA Portal API,
PRIDE REST API v2, MetaboLights API, NGDC/GSA) to verify:
  1. Existence and public release status (flagging dead/fake or private/embargoed IDs).
  2. Sample count, organism(s), library strategy, sequencing/MS instrument model,
     and public release date compared against paper claims.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
from xml.etree import ElementTree as ET

import requests

try:
    from . import ForensicFinding, sort_findings, utc_now_iso
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from __init__ import ForensicFinding, sort_findings, utc_now_iso  # type: ignore

USER_AGENT = "PaperIntegrityAudit-OmicsForensics/1.0 (scientific-data-verification)"

ACCESSION_PATTERNS: List[Tuple[str, str]] = [
    ("GEO_SERIES", r"\bGSE\d{2,}\b"),
    ("GEO_SAMPLE", r"\bGSM\d{2,}\b"),
    ("SRA_STUDY", r"\b[SED]RP\d{6,}\b"),
    ("SRA_RUN", r"\b[SED]RR\d{5,}\b"),
    ("BIOPROJECT_NCBI", r"\bPRJNA\d{3,}\b"),
    ("BIOPROJECT_ENA", r"\bPRJEB\d{3,}\b"),
    ("BIOPROJECT_DDBJ", r"\bPRJDB\d{3,}\b"),
    ("NGDC_BIOPROJECT", r"\bPRJCA\d{4,}\b"),
    ("NGDC_GSA", r"\bCRA\d{4,}\b"),
    ("PRIDE", r"\bPXD\d{4,}\b"),
    ("METABOLIGHTS", r"\bMTBLS\d{2,}\b"),
]

COMBINED_ACCESSION_RE = re.compile(
    r"\b("
    r"GSE\d{2,}|GSM\d{2,}|"
    r"[SED]RP\d{6,}|[SED]RR\d{5,}|"
    r"PRJNA\d{3,}|PRJEB\d{3,}|PRJDB\d{3,}|"
    r"PRJCA\d{4,}|CRA\d{4,}|"
    r"PXD\d{4,}|MTBLS\d{2,}"
    r")\b",
    flags=re.IGNORECASE,
)

# Common organism synonym normalization for low-FPR comparison
ORGANISM_ALIASES: Dict[str, str] = {
    "human": "homo sapiens",
    "homo sapiens": "homo sapiens",
    "mouse": "mus musculus",
    "mice": "mus musculus",
    "mus musculus": "mus musculus",
    "rat": "rattus norvegicus",
    "rattus norvegicus": "rattus norvegicus",
    "zebrafish": "danio rerio",
    "danio rerio": "danio rerio",
    "fruit fly": "drosophila melanogaster",
    "drosophila": "drosophila melanogaster",
    "drosophila melanogaster": "drosophila melanogaster",
    "yeast": "saccharomyces cerevisiae",
    "saccharomyces cerevisiae": "saccharomyces cerevisiae",
    "arabidopsis": "arabidopsis thaliana",
    "arabidopsis thaliana": "arabidopsis thaliana",
    "e. coli": "escherichia coli",
    "escherichia coli": "escherichia coli",
    "c. elegans": "caenorhabditis elegans",
    "caenorhabditis elegans": "caenorhabditis elegans",
    "monkey": "macaca mulatta",
    "rhesus macaque": "macaca mulatta",
    "macaca mulatta": "macaca mulatta",
    "pig": "sus scrofa",
    "sus scrofa": "sus scrofa",
}


def classify_accession(acc: str) -> str:
    acc_u = acc.upper()
    for repo_type, pattern in ACCESSION_PATTERNS:
        if re.fullmatch(pattern.replace(r"\b", ""), acc_u):
            return repo_type
    return "UNKNOWN"


def normalize_organism(name: str) -> str:
    cleaned = re.sub(r"\s+", " ", (name or "").strip().lower())
    cleaned = re.sub(r"\([^)]*\)", "", cleaned).strip()
    return ORGANISM_ALIASES.get(cleaned, cleaned)


def extract_text_from_file(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="ignore")
    if path.suffix.lower() in {".xml", ".nxml", ".jats"}:
        try:
            root = ET.fromstring(raw)
            return " ".join(t.strip() for t in root.itertext() if t and t.strip())
        except ET.ParseError:
            # Strip XML tags with regex fallback
            return re.sub(r"<[^>]+>", " ", raw)
    return raw


def extract_accessions(text: str, context_chars: int = 80) -> List[Dict[str, Any]]:
    """Extract unique omics repository accessions and surrounding context snippets."""
    found: Dict[str, Dict[str, Any]] = {}
    for m in COMBINED_ACCESSION_RE.finditer(text):
        acc = m.group(1).upper()
        start = max(0, m.start() - context_chars)
        end = min(len(text), m.end() + context_chars)
        snippet = re.sub(r"\s+", " ", text[start:end]).strip()
        if acc not in found:
            found[acc] = {
                "accession": acc,
                "repository_type": classify_accession(acc),
                "mention_count": 1,
                "contexts": [snippet],
            }
        else:
            found[acc]["mention_count"] += 1
            if len(found[acc]["contexts"]) < 3 and snippet not in found[acc]["contexts"]:
                found[acc]["contexts"].append(snippet)
    return list(found.values())


class AccessionAuditor:
    """Live API auditor for GEO, SRA/ENA, BioProject, PRIDE, GSA, and MetaboLights."""

    def __init__(
        self,
        timeout: int = 20,
        ncbi_delay: float = 0.35,
        ncbi_api_key: Optional[str] = None,
        max_retries: int = 3,
    ) -> None:
        self.timeout = timeout
        self.ncbi_delay = ncbi_delay
        self.ncbi_api_key = ncbi_api_key
        self.max_retries = max_retries
        self._last_ncbi_call = 0.0
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json"})

    def _throttle_ncbi(self) -> None:
        elapsed = time.monotonic() - self._last_ncbi_call
        delay = 0.12 if self.ncbi_api_key else self.ncbi_delay
        if elapsed < delay:
            time.sleep(delay - elapsed)
        self._last_ncbi_call = time.monotonic()

    def _get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        is_ncbi: bool = False,
        accept: str = "application/json",
    ) -> requests.Response:
        params = dict(params or {})
        if is_ncbi and self.ncbi_api_key:
            params["api_key"] = self.ncbi_api_key
        headers = {"Accept": accept}
        last_exc: Optional[Exception] = None
        for attempt in range(self.max_retries):
            if is_ncbi:
                self._throttle_ncbi()
            try:
                resp = self.session.get(url, params=params, headers=headers, timeout=self.timeout)
                if resp.status_code in (429, 500, 502, 503, 504):
                    time.sleep(min(2.0 ** attempt, 6.0))
                    continue
                return resp
            except requests.RequestException as exc:
                last_exc = exc
                time.sleep(min(1.5 * (attempt + 1), 5.0))
        if last_exc:
            raise last_exc
        raise RuntimeError(f"Failed GET after {self.max_retries} retries: {url}")

    def audit_accession(self, accession: str) -> Dict[str, Any]:
        acc = accession.strip().upper()
        repo_type = classify_accession(acc)
        base: Dict[str, Any] = {
            "accession": acc,
            "repository_type": repo_type,
            "exists": False,
            "is_public": False,
            "status": "unknown",
            "title": None,
            "sample_count": None,
            "run_count": None,
            "organisms": [],
            "library_strategies": [],
            "instrument_models": [],
            "release_date": None,
            "submission_date": None,
            "linked_bioproject": None,
            "linked_runs_sample": [],
            "api_sources": [],
            "errors": [],
        }
        try:
            if repo_type in ("GEO_SERIES", "GEO_SAMPLE"):
                return self._audit_geo(acc, base)
            if repo_type in (
                "BIOPROJECT_NCBI",
                "BIOPROJECT_ENA",
                "BIOPROJECT_DDBJ",
                "SRA_STUDY",
                "SRA_RUN",
            ):
                return self._audit_sra_ena_bioproject(acc, repo_type, base)
            if repo_type == "PRIDE":
                return self._audit_pride(acc, base)
            if repo_type == "METABOLIGHTS":
                return self._audit_metabolights(acc, base)
            if repo_type in ("NGDC_BIOPROJECT", "NGDC_GSA"):
                return self._audit_ngdc(acc, repo_type, base)
            base["status"] = "unsupported_accession_format"
            return base
        except Exception as exc:
            base["status"] = "api_error"
            base["errors"].append(str(exc))
            return base

    def _audit_geo(self, acc: str, rec: Dict[str, Any]) -> Dict[str, Any]:
        # 1) Query GEO brief SOFT text (authoritative distinction between public, private/embargoed, and nonexistent)
        geo_url = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"
        resp = self._get(
            geo_url,
            params={"acc": acc, "targ": "self", "form": "text", "view": "brief"},
            is_ncbi=True,
            accept="text/plain",
        )
        rec["api_sources"].append("ncbi_geo_acc_cgi")
        body = resp.text or ""
        lower_body = body.lower()

        if "could not find a public or private accession" in lower_body or resp.status_code == 404:
            rec["exists"] = False
            rec["is_public"] = False
            rec["status"] = "not_found"
            return rec

        if "is currently private" in lower_body or "scheduled to be released" in lower_body:
            rec["exists"] = True
            rec["is_public"] = False
            rec["status"] = "private_embargoed"
            m_rel = re.search(r"released on\s+([A-Za-z]+\s+\d{1,2},\s+\d{4})", body, re.I)
            if m_rel:
                rec["release_date"] = m_rel.group(1)
            return rec

        # Parse SOFT lines
        samples: List[str] = []
        organisms: set[str] = set()
        strategies: set[str] = set()
        platforms: set[str] = set()
        bioprojects: List[str] = []
        srp_ids: List[str] = []
        for line in body.splitlines():
            if not line.startswith("!"):
                continue
            if "=" not in line:
                continue
            key, val = [p.strip() for p in line.split("=", 1)]
            if key in ("!Series_title", "!Sample_title") and not rec["title"]:
                rec["title"] = val
            elif key in ("!Series_status", "!Sample_status"):
                if val.lower().startswith("public"):
                    rec["exists"] = True
                    rec["is_public"] = True
                    rec["status"] = "public"
                    m_dt = re.search(r"Public on\s+(.+)$", val, re.I)
                    if m_dt:
                        rec["release_date"] = m_dt.group(1).strip()
            elif key in ("!Series_submission_date", "!Sample_submission_date"):
                rec["submission_date"] = val
            elif key == "!Series_sample_id":
                samples.append(val)
            elif key in ("!Series_sample_organism", "!Sample_organism_ch1", "!Sample_organism_ch2"):
                if val:
                    organisms.add(val)
            elif key in ("!Series_type", "!Sample_library_strategy", "!Sample_type"):
                if val:
                    strategies.add(val)
            elif key in ("!Series_platform_id", "!Sample_platform_id", "!Sample_instrument_model"):
                if val:
                    platforms.add(val)
            elif key in ("!Series_relation", "!Sample_relation"):
                m_bp = re.search(r"(PRJNA\d+|PRJEB\d+)", val, re.I)
                if m_bp:
                    bioprojects.append(m_bp.group(1).upper())
                m_srp = re.search(r"([SED]RP\d+)", val, re.I)
                if m_srp:
                    srp_ids.append(m_srp.group(1).upper())

        if samples:
            rec["sample_count"] = len(set(samples))
        elif acc.startswith("GSM") and rec["exists"]:
            rec["sample_count"] = 1

        # 2) Enrich with NCBI E-utilities GDS summary (gets accurate sample count, taxon, PDAT)
        try:
            esearch = self._get(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                params={"db": "gds", "term": f"{acc}[ACCN]", "retmode": "json", "retmax": 5},
                is_ncbi=True,
            )
            if esearch.ok:
                idlist = esearch.json().get("esearchresult", {}).get("idlist", [])
                if idlist:
                    esum = self._get(
                        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
                        params={"db": "gds", "id": ",".join(idlist), "retmode": "json"},
                        is_ncbi=True,
                    )
                    if esum.ok:
                        rec["api_sources"].append("ncbi_eutils_gds")
                        result = esum.json().get("result", {})
                        for uid in idlist:
                            doc = result.get(uid, {})
                            if str(doc.get("accession", "")).upper() == acc:
                                rec["exists"] = True
                                rec["is_public"] = True
                                rec["status"] = "public"
                                if not rec["title"] and doc.get("title"):
                                    rec["title"] = doc["title"]
                                if rec["sample_count"] is None and doc.get("n_samples") is not None:
                                    rec["sample_count"] = int(doc["n_samples"])
                                if doc.get("taxon"):
                                    for t in str(doc["taxon"]).split(";"):
                                        if t.strip():
                                            organisms.add(t.strip())
                                if doc.get("gdstype"):
                                    for g in str(doc["gdstype"]).split(";"):
                                        if g.strip():
                                            strategies.add(g.strip())
                                if not rec["release_date"] and doc.get("pdat"):
                                    rec["release_date"] = doc["pdat"]
                                if doc.get("bioproject"):
                                    bioprojects.append(str(doc["bioproject"]).upper())
                                break
        except Exception as exc:
            rec["errors"].append(f"gds_enrich_warning: {exc}")

        if bioprojects:
            rec["linked_bioproject"] = bioprojects[0]
            # Try ENA enrichment for exact sequencing instrument model & SRA run count
            try:
                ena_runs = self._query_ena_read_runs(bioprojects[0], limit=2000)
                if ena_runs:
                    rec["api_sources"].append("ena_portal_via_bioproject")
                    self._merge_ena_runs(rec, ena_runs, overwrite_sample_count=False)
            except Exception as exc:
                rec["errors"].append(f"ena_enrich_warning: {exc}")

        rec["organisms"] = sorted(set(rec["organisms"]) | organisms)
        rec["library_strategies"] = sorted(set(rec["library_strategies"]) | strategies)
        if not rec["instrument_models"] and platforms:
            rec["instrument_models"] = sorted(platforms)
        if rec["exists"] and rec["status"] == "unknown":
            rec["status"] = "public" if rec["is_public"] else "private_embargoed"
        return rec

    def _query_ena_read_runs(self, accession: str, limit: int = 5000) -> List[Dict[str, Any]]:
        url = "https://www.ebi.ac.uk/ena/portal/api/filereport"
        fields = ",".join(
            [
                "run_accession",
                "sample_accession",
                "experiment_accession",
                "study_accession",
                "secondary_study_accession",
                "scientific_name",
                "library_strategy",
                "library_layout",
                "instrument_platform",
                "instrument_model",
                "read_count",
                "first_public",
                "study_title",
            ]
        )
        resp = self._get(
            url,
            params={
                "accession": accession,
                "result": "read_run",
                "fields": fields,
                "format": "json",
                "limit": limit,
            },
        )
        if resp.status_code == 200 and resp.text.strip():
            data = resp.json()
            if isinstance(data, list):
                return data
        return []

    def _query_ena_study(self, accession: str) -> List[Dict[str, Any]]:
        url = "https://www.ebi.ac.uk/ena/portal/api/filereport"
        resp = self._get(
            url,
            params={
                "accession": accession,
                "result": "study",
                "fields": "study_accession,secondary_study_accession,study_title,first_public,center_name",
                "format": "json",
                "limit": 10,
            },
        )
        if resp.status_code == 200 and resp.text.strip():
            data = resp.json()
            if isinstance(data, list):
                return data
        return []

    def _merge_ena_runs(
        self, rec: Dict[str, Any], runs: List[Dict[str, Any]], overwrite_sample_count: bool = True
    ) -> None:
        if not runs:
            return
        rec["exists"] = True
        rec["is_public"] = True
        rec["status"] = "public"
        rec["run_count"] = len(runs)
        sample_ids = {r.get("sample_accession") for r in runs if r.get("sample_accession")}
        if overwrite_sample_count or rec["sample_count"] is None:
            rec["sample_count"] = len(sample_ids) if sample_ids else len(runs)

        org_counts = Counter(r.get("scientific_name") for r in runs if r.get("scientific_name"))
        strat_counts = Counter(r.get("library_strategy") for r in runs if r.get("library_strategy"))
        inst_counts = Counter(r.get("instrument_model") for r in runs if r.get("instrument_model"))

        rec["organisms"] = sorted(set(rec["organisms"]) | set(org_counts.keys()))
        rec["library_strategies"] = sorted(set(rec["library_strategies"]) | set(strat_counts.keys()))
        rec["instrument_models"] = sorted(set(rec["instrument_models"]) | set(inst_counts.keys()))
        rec["organism_breakdown"] = dict(org_counts)
        rec["strategy_breakdown"] = dict(strat_counts)
        rec["instrument_breakdown"] = dict(inst_counts)

        dates = sorted(r["first_public"] for r in runs if r.get("first_public"))
        if dates and not rec["release_date"]:
            rec["release_date"] = dates[0]
        if dates:
            rec["release_date_range"] = {"earliest": dates[0], "latest": dates[-1]}

        if not rec["title"]:
            for r in runs:
                if r.get("study_title"):
                    rec["title"] = r["study_title"]
                    break
        if not rec["linked_bioproject"]:
            for r in runs:
                sa = r.get("study_accession", "")
                if sa.startswith("PRJ"):
                    rec["linked_bioproject"] = sa
                    break
        rec["linked_runs_sample"] = [r["run_accession"] for r in runs[:20] if r.get("run_accession")]

    def _audit_sra_ena_bioproject(
        self, acc: str, repo_type: str, rec: Dict[str, Any]
    ) -> Dict[str, Any]:
        # 1) Query ENA Portal API read_run endpoint (fast, rich structured JSON)
        ena_runs = self._query_ena_read_runs(acc)
        if ena_runs:
            rec["api_sources"].append("ena_portal_read_run")
            self._merge_ena_runs(rec, ena_runs, overwrite_sample_count=True)
        else:
            # Check ENA study endpoint (e.g., BioProject exists with assembly/study but 0 read runs)
            ena_studies = self._query_ena_study(acc)
            if ena_studies:
                rec["api_sources"].append("ena_portal_study")
                st = ena_studies[0]
                rec["exists"] = True
                rec["is_public"] = True
                rec["status"] = "public_no_sra_runs"
                rec["title"] = st.get("study_title")
                rec["release_date"] = st.get("first_public")
                rec["run_count"] = 0
                rec["sample_count"] = 0

        # 2) Cross-check NCBI E-utilities (authoritative for BioProject / SRA)
        if repo_type.startswith("BIOPROJECT"):
            esearch = self._get(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                params={"db": "bioproject", "term": f"{acc}[PRJA]", "retmode": "json", "retmax": 5},
                is_ncbi=True,
            )
            rec["api_sources"].append("ncbi_eutils_bioproject")
            if esearch.ok:
                idlist = esearch.json().get("esearchresult", {}).get("idlist", [])
                if idlist:
                    esum = self._get(
                        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
                        params={"db": "bioproject", "id": idlist[0], "retmode": "json"},
                        is_ncbi=True,
                    )
                    if esum.ok:
                        doc = esum.json().get("result", {}).get(idlist[0], {})
                        if str(doc.get("project_acc", "")).upper() == acc:
                            rec["exists"] = True
                            rec["is_public"] = True
                            if rec["status"] == "unknown":
                                rec["status"] = "public_no_sra_runs"
                            if not rec["title"]:
                                rec["title"] = doc.get("project_title") or doc.get("project_name")
                            if doc.get("organism_name") and doc["organism_name"] not in rec["organisms"]:
                                rec["organisms"].append(doc["organism_name"])
                            if not rec["release_date"] and doc.get("registration_date"):
                                rec["release_date"] = str(doc["registration_date"])[:10]
                            rec["linked_bioproject"] = acc
                elif not rec["exists"]:
                    rec["exists"] = False
                    rec["is_public"] = False
                    rec["status"] = "not_found"
        else:
            # SRA_STUDY / SRA_RUN
            if not rec["exists"]:
                esearch = self._get(
                    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                    params={"db": "sra", "term": f"{acc}[ACCN]", "retmode": "json", "retmax": 20},
                    is_ncbi=True,
                )
                rec["api_sources"].append("ncbi_eutils_sra")
                if esearch.ok:
                    idlist = esearch.json().get("esearchresult", {}).get("idlist", [])
                    if idlist:
                        rec["exists"] = True
                        rec["is_public"] = True
                        rec["status"] = "public"
                        rec["run_count"] = len(idlist)
                    else:
                        rec["exists"] = False
                        rec["is_public"] = False
                        rec["status"] = "not_found"

        return rec

    def _audit_pride(self, acc: str, rec: Dict[str, Any]) -> Dict[str, Any]:
        url = f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}"
        resp = self._get(url)
        rec["api_sources"].append("pride_rest_v2")
        if resp.status_code == 404:
            # PXD accessions may be hosted by iProX / MassIVE / jPOST / PeptideAtlas in ProteomeXchange!
            px_url = "https://proteomecentral.proteomexchange.org/cgi/GetDataset"
            try:
                px_resp = self._get(px_url, params={"ID": acc, "outputMode": "JSON"}, accept="*/*")
                rec["api_sources"].append("proteomexchange_central")
                if px_resp.status_code == 200 and px_resp.text.strip().startswith("{"):
                    pdata = px_resp.json()
                    rec["exists"] = True
                    rec["is_public"] = True
                    rec["status"] = "public"
                    rec["title"] = pdata.get("title")
                    # Parse species, instruments, dates, hosting partner
                    orgs: Set[str] = set()
                    for sp in pdata.get("species", []) or []:
                        for t in sp.get("terms", []) or []:
                            if "scientific name" in str(t.get("name", "")).lower() and t.get("value"):
                                orgs.add(str(t["value"]))
                    insts: Set[str] = set()
                    for ins in pdata.get("instruments", []) or []:
                        if ins.get("name"):
                            insts.add(str(ins["name"]))
                    rec["organisms"] = sorted(orgs)
                    rec["instrument_models"] = sorted(insts)
                    rec["library_strategies"] = ["Proteomics (ProteomeXchange partner)"]
                    for pdate in pdata.get("publicationDates", []) or []:
                        if pdate.get("value"):
                            rec["release_date"] = str(pdate["value"])[:10]
                            break
                    links = [str(l.get("value", "")) for l in (pdata.get("fullDatasetLinks", []) or [])]
                    rec["hosting_links"] = links[:3]
                    return rec
                body_l = (px_resp.text or "").lower()
                if "has not yet been released" in body_l or "not yet released" in body_l or "embargo" in body_l:
                    rec["exists"] = True
                    rec["is_public"] = False
                    rec["status"] = "private_embargoed"
                    rec["unreleased_detail"] = px_resp.text.strip()[:240]
                    return rec
            except Exception as exc:
                rec["errors"].append(f"px_central_warning: {exc}")
                rec["status"] = "api_error"
                return rec
            rec["exists"] = False
            rec["is_public"] = False
            rec["status"] = "not_found"
            return rec
        if resp.status_code in (401, 403):
            rec["exists"] = True
            rec["is_public"] = False
            rec["status"] = "private_embargoed"
            return rec
        if not resp.ok:
            rec["status"] = "api_error"
            rec["errors"].append(f"HTTP {resp.status_code}")
            return rec

        data = resp.json()
        rec["exists"] = True
        rec["is_public"] = True
        rec["status"] = "public"
        rec["title"] = data.get("title")
        rec["release_date"] = data.get("publicationDate")
        rec["submission_date"] = data.get("submissionDate")

        organisms = [
            o.get("name") for o in data.get("organisms", []) if isinstance(o, dict) and o.get("name")
        ]
        instruments = [
            i.get("name") for i in data.get("instruments", []) if isinstance(i, dict) and i.get("name")
        ]
        exp_types = [
            e.get("name")
            for e in data.get("experimentTypes", [])
            if isinstance(e, dict) and e.get("name")
        ]
        rec["organisms"] = sorted(set(organisms))
        rec["instrument_models"] = sorted(set(instruments))
        rec["library_strategies"] = sorted(set(exp_types))
        rec["pride_doi"] = data.get("doi")
        rec["affiliations"] = data.get("affiliations", [])

        # Fetch exact file count from PRIDE v2 /files/count endpoint (fast scalar response)
        try:
            f_resp = self._get(
                f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}/files/count",
                accept="*/*",
            )
            if f_resp.ok and f_resp.text.strip().isdigit():
                total_files = int(f_resp.text.strip())
                rec["run_count"] = total_files
                rec["sample_count"] = total_files
        except Exception as exc:
            rec["errors"].append(f"pride_files_warning: {exc}")
        return rec

    def _audit_metabolights(self, acc: str, rec: Dict[str, Any]) -> Dict[str, Any]:
        url = f"https://www.ebi.ac.uk/metabolights/ws/studies/public/study/{acc}"
        resp = self._get(url)
        rec["api_sources"].append("metabolights_ws")
        if resp.status_code == 404:
            rec["exists"] = False
            rec["is_public"] = False
            rec["status"] = "not_found"
            return rec
        if resp.status_code in (401, 403):
            rec["exists"] = True
            rec["is_public"] = False
            rec["status"] = "private_embargoed"
            return rec
        if resp.ok:
            data = resp.json()
            rec["exists"] = True
            rec["is_public"] = True
            rec["status"] = "public"
            mtbls = data.get("content", data) if isinstance(data, dict) else {}
            rec["title"] = mtbls.get("title")
            rec["release_date"] = mtbls.get("publicReleaseDate")
            rec["submission_date"] = mtbls.get("submissionDate")
            orgs = mtbls.get("organism", [])
            if isinstance(orgs, list):
                rec["organisms"] = sorted(
                    {o.get("organismName", "") for o in orgs if isinstance(o, dict) and o.get("organismName")}
                )
        else:
            rec["status"] = "api_error"
            rec["errors"].append(f"HTTP {resp.status_code}")
        return rec

    def _audit_ngdc(self, acc: str, repo_type: str, rec: Dict[str, Any]) -> Dict[str, Any]:
        if repo_type == "NGDC_BIOPROJECT":
            url = f"https://ngdc.cncb.ac.cn/bioproject/browse/{acc}"
        else:
            url = f"https://ngdc.cncb.ac.cn/gsa/browse/{acc}"
        resp = self._get(url, accept="text/html")
        rec["api_sources"].append("ngdc_cncb_web")
        body = resp.text or ""
        lower_body = body.lower()
        if resp.status_code == 404 or "no record found" in lower_body or "does not exist" in lower_body:
            rec["exists"] = False
            rec["is_public"] = False
            rec["status"] = "not_found"
            return rec
        if resp.ok:
            if "controlled" in lower_body or "unreleased" in lower_body or "private" in lower_body:
                rec["exists"] = True
                rec["is_public"] = False
                rec["status"] = "private_embargoed"
            elif acc.lower() in lower_body:
                rec["exists"] = True
                rec["is_public"] = True
                rec["status"] = "public"
                m_title = re.search(r"<title>(.*?)</title>", body, re.I | re.S)
                if m_title:
                    rec["title"] = re.sub(r"\s+", " ", m_title.group(1)).strip()
            else:
                rec["status"] = "not_found"
        else:
            rec["status"] = "api_error"
            rec["errors"].append(f"HTTP {resp.status_code}")
        return rec

    def audit_many(
        self,
        accessions: List[str],
        claimed_metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Audit a list of accessions and compare against optional paper-claimed metadata."""
        unique_accs = list(dict.fromkeys(a.strip().upper() for a in accessions if a.strip()))
        records = [self.audit_accession(acc) for acc in unique_accs]
        findings = evaluate_accession_findings(records, claimed_metadata or {})
        return {
            "module": "accession_auditor",
            "generated_at": utc_now_iso(),
            "total_accessions": len(records),
            "summary": {
                "public": sum(1 for r in records if r["status"].startswith("public")),
                "private_embargoed": sum(1 for r in records if r["status"] == "private_embargoed"),
                "not_found": sum(1 for r in records if r["status"] == "not_found"),
                "api_error": sum(1 for r in records if r["status"] == "api_error"),
            },
            "records": records,
            "findings": sort_findings([f.to_dict() for f in findings]),
        }


def _parse_year(date_str: Optional[str]) -> Optional[int]:
    if not date_str:
        return None
    m = re.search(r"(19|20)\d{2}", str(date_str))
    return int(m.group(0)) if m else None


def evaluate_accession_findings(
    records: List[Dict[str, Any]],
    claimed_metadata: Dict[str, Any],
) -> List[ForensicFinding]:
    """Compare verified repository metadata against claimed paper metadata."""
    findings: List[ForensicFinding] = []
    per_acc_claims: Dict[str, Dict[str, Any]] = {
        k.upper(): v for k, v in (claimed_metadata.get("per_accession") or {}).items()
    }

    for idx, rec in enumerate(records, start=1):
        acc = rec["accession"]
        status = rec["status"]
        claim = dict(claimed_metadata)
        claim.pop("per_accession", None)
        if acc in per_acc_claims:
            claim.update(per_acc_claims[acc])

        if status == "not_found":
            findings.append(
                ForensicFinding(
                    finding_id=f"ACC-{idx:03d}-NF",
                    module="accession_auditor",
                    severity="L1",
                    code="ACCESSION_NOT_FOUND",
                    title_zh=f"登录号 {acc} 在官方公共数据库中不存在",
                    detail_zh=(
                        f"经官方接口（{', '.join(rec['api_sources'])}）核验，论文引用的登录号 {acc}"
                        f"（类型 {rec['repository_type']}）返回不存在/无效记录，属于高度可疑的无效或虚构数据登录号。"
                    ),
                    evidence={"accession": acc, "repository_type": rec["repository_type"], "api_sources": rec["api_sources"]},
                )
            )
            continue

        if status == "private_embargoed":
            findings.append(
                ForensicFinding(
                    finding_id=f"ACC-{idx:03d}-PRV",
                    module="accession_auditor",
                    severity="L2",
                    code="ACCESSION_PRIVATE_OR_EMBARGOED",
                    title_zh=f"登录号 {acc} 处于未公开/保密限制状态",
                    detail_zh=(
                        f"登录号 {acc} 虽已登记但尚未公开释放（预计释放日期：{rec.get('release_date') or '未披露'}），"
                        "无法核验原始数据与论文结果的一致性。"
                    ),
                    evidence={"accession": acc, "release_date": rec.get("release_date")},
                )
            )
            continue

        if status == "api_error":
            findings.append(
                ForensicFinding(
                    finding_id=f"ACC-{idx:03d}-ERR",
                    module="accession_auditor",
                    severity="INFO",
                    code="API_QUERY_FAILED",
                    title_zh=f"登录号 {acc} 接口查询异常（非违规判定）",
                    detail_zh=f"查询 {acc} 时遇到网络或接口错误：{'; '.join(rec.get('errors', []))}，建议稍后重试。",
                    evidence={"accession": acc, "errors": rec.get("errors", [])},
                )
            )
            continue

        if status == "public_no_sra_runs" and claim.get("claimed_sample_count", 0) > 0:
            findings.append(
                ForensicFinding(
                    finding_id=f"ACC-{idx:03d}-EMPTY",
                    module="accession_auditor",
                    severity="L2",
                    code="PUBLIC_PROJECT_NO_READ_RUNS",
                    title_zh=f"项目 {acc} 已公开但未检索到任何原始测序 Run",
                    detail_zh=(
                        f"论文声称包含 {claim.get('claimed_sample_count')} 个样本，但 {acc} 在 ENA/SRA 中公开测序 Run 数为 0。"
                    ),
                    evidence={"accession": acc, "claimed_sample_count": claim.get("claimed_sample_count"), "run_count": 0},
                )
            )

        # Claimed organism comparison
        claimed_orgs = claim.get("claimed_organisms") or (
            [claim["claimed_organism"]] if claim.get("claimed_organism") else []
        )
        if claimed_orgs and rec.get("organisms"):
            claimed_norm = {normalize_organism(o) for o in claimed_orgs if o}
            actual_norm = {normalize_organism(o) for o in rec["organisms"] if o}
            # Match if any claimed organism appears as substring or exact match in actual organisms
            matched = any(
                (c == a or c in a or a in c) for c in claimed_norm for a in actual_norm
            )
            if not matched:
                findings.append(
                    ForensicFinding(
                        finding_id=f"ACC-{idx:03d}-ORG",
                        module="accession_auditor",
                        severity="L1",
                        code="ORGANISM_MISMATCH",
                        title_zh=f"登录号 {acc} 实际物种与论文声称物种矛盾",
                        detail_zh=(
                            f"论文声称物种为 {claimed_orgs}，但官方库 {acc} 登记物种为 {rec['organisms']}，存在严重物种不符。"
                        ),
                        evidence={
                            "accession": acc,
                            "claimed_organisms": claimed_orgs,
                            "actual_organisms": rec["organisms"],
                        },
                    )
                )

        # Claimed sample count comparison
        claimed_n = claim.get("claimed_sample_count")
        actual_n = rec.get("sample_count")
        if claimed_n is not None and actual_n is not None and claimed_n > 0:
            diff_ratio = abs(actual_n - claimed_n) / float(claimed_n)
            if actual_n == 0 or diff_ratio >= 0.50:
                sev = "L1" if actual_n == 0 else "L2"
                findings.append(
                    ForensicFinding(
                        finding_id=f"ACC-{idx:03d}-CNT",
                        module="accession_auditor",
                        severity=sev,
                        code="SAMPLE_COUNT_MISMATCH",
                        title_zh=f"登录号 {acc} 公开样本数与论文声称差异显著",
                        detail_zh=(
                            f"论文声称样本数为 {claimed_n}，官方库 {acc} 实测样本数为 {actual_n}（差异比例 {diff_ratio:.1%}）。"
                        ),
                        evidence={
                            "accession": acc,
                            "claimed_sample_count": claimed_n,
                            "actual_sample_count": actual_n,
                            "diff_ratio": round(diff_ratio, 4),
                        },
                    )
                )
            elif diff_ratio >= 0.15:
                findings.append(
                    ForensicFinding(
                        finding_id=f"ACC-{idx:03d}-CNT",
                        module="accession_auditor",
                        severity="L3",
                        code="SAMPLE_COUNT_MINOR_DISCREPANCY",
                        title_zh=f"登录号 {acc} 公开样本数与论文声称存在轻度出入",
                        detail_zh=(
                            f"论文声称样本数 {claimed_n}，官方库实测 {actual_n}（差异 {diff_ratio:.1%}），建议核对是否存在质控剔除或亚组分析。"
                        ),
                        evidence={
                            "accession": acc,
                            "claimed_sample_count": claimed_n,
                            "actual_sample_count": actual_n,
                            "diff_ratio": round(diff_ratio, 4),
                        },
                    )
                )

        # Claimed library strategy comparison
        claimed_strat = claim.get("claimed_library_strategy")
        if claimed_strat and rec.get("library_strategies"):
            c_low = re.sub(r"[^a-z0-9]", "", claimed_strat.lower())
            actual_lows = [re.sub(r"[^a-z0-9]", "", s.lower()) for s in rec["library_strategies"]]
            if not any(c_low in a or a in c_low for a in actual_lows):
                findings.append(
                    ForensicFinding(
                        finding_id=f"ACC-{idx:03d}-STRAT",
                        module="accession_auditor",
                        severity="L2",
                        code="LIBRARY_STRATEGY_MISMATCH",
                        title_zh=f"登录号 {acc} 测序建库策略与论文描述不符",
                        detail_zh=(
                            f"论文声称建库类型为 {claimed_strat}，但官方库 {acc} 登记为 {rec['library_strategies']}。"
                        ),
                        evidence={
                            "accession": acc,
                            "claimed_library_strategy": claimed_strat,
                            "actual_library_strategies": rec["library_strategies"],
                        },
                    )
                )

        # Claimed instrument comparison
        claimed_inst = claim.get("claimed_instrument")
        if claimed_inst and rec.get("instrument_models"):
            c_tokens = set(re.findall(r"[a-z0-9]+", claimed_inst.lower())) - {"illumina", "thermo", "scientific", "system"}
            matched_inst = False
            for inst in rec["instrument_models"]:
                a_tokens = set(re.findall(r"[a-z0-9]+", inst.lower()))
                if c_tokens and (c_tokens.issubset(a_tokens) or len(c_tokens & a_tokens) >= max(1, len(c_tokens) - 1)):
                    matched_inst = True
                    break
            if not matched_inst:
                findings.append(
                    ForensicFinding(
                        finding_id=f"ACC-{idx:03d}-INST",
                        module="accession_auditor",
                        severity="L2",
                        code="INSTRUMENT_MISMATCH",
                        title_zh=f"登录号 {acc} 测序/质谱仪器型号与论文描述不符",
                        detail_zh=(
                            f"论文声称平台为 {claimed_inst}，官方库 {acc} 实测登记仪器为 {rec['instrument_models']}。"
                        ),
                        evidence={
                            "accession": acc,
                            "claimed_instrument": claimed_inst,
                            "actual_instrument_models": rec["instrument_models"],
                        },
                    )
                )

        # Release date vs claimed recruitment/study year anomaly
        rel_year = _parse_year(rec.get("release_date"))
        claimed_start_year = claim.get("claimed_collection_start_year")
        if rel_year and claimed_start_year and rel_year < int(claimed_start_year):
            findings.append(
                ForensicFinding(
                    finding_id=f"ACC-{idx:03d}-DATE",
                    module="accession_auditor",
                    severity="L1",
                    code="RELEASE_DATE_PRECEDES_COLLECTION",
                    title_zh=f"登录号 {acc} 公开时间早于论文声称的样本采集起始年份",
                    detail_zh=(
                        f"官方库 {acc} 首次公开年份为 {rel_year}（{rec.get('release_date')}），"
                        f"早于论文声称的样本采集起始年份 {claimed_start_year}，提示可能挪用既往公共数据冒充自测队列。"
                    ),
                    evidence={
                        "accession": acc,
                        "actual_release_date": rec.get("release_date"),
                        "claimed_collection_start_year": claimed_start_year,
                    },
                )
            )

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract and verify GEO/SRA/ENA/BioProject/GSA/PRIDE/MetaboLights accessions against live APIs."
    )
    parser.add_argument("--text-file", type=str, help="Paper text/XML/HTML file to scan for accessions.")
    parser.add_argument("--accessions", nargs="*", default=[], help="Explicit accession IDs to audit.")
    parser.add_argument("--claims-json", type=str, help="Optional JSON file containing claimed paper metadata.")
    parser.add_argument("--out-json", type=str, help="Output path for structured JSON audit report.")
    parser.add_argument("--timeout", type=int, default=20, help="HTTP timeout seconds (default: 20).")
    args = parser.parse_args()

    extracted: List[Dict[str, Any]] = []
    acc_list: List[str] = list(args.accessions)

    if args.text_file:
        text = extract_text_from_file(Path(args.text_file))
        extracted = extract_accessions(text)
        acc_list.extend(item["accession"] for item in extracted)

    claims: Dict[str, Any] = {}
    if args.claims_json:
        claims = json.loads(Path(args.claims_json).read_text(encoding="utf-8"))

    auditor = AccessionAuditor(timeout=args.timeout)
    result = auditor.audit_many(acc_list, claimed_metadata=claims)
    result["extracted_mentions"] = extracted

    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if args.out_json:
        out_path = Path(args.out_json)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload, encoding="utf-8")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
