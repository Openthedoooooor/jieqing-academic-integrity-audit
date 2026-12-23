#!/usr/bin/env python3
"""Phase A: Discover all public GEO (GSE*) & SRA (PRJNA*/SRP*) datasets for Clusters C1-C7 + SD-L2-01.

Reads existing Wave-1 caches (read-only) AND queries NCBI PubMed / PMC / GEO / ENA live for
seed DOIs, NSFC Jieqing grants, and PI names so zero datasets are missed.
Writes exclusively to `/home/auditor/10T3/paper_audit/sweep_omics_clusters_C1_C7/`.
"""

from __future__ import annotations

import json
import re
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

import requests

OMICS_R2 = Path("/home/auditor/10T3/paper_audit/omics_r2")
SWEEP_CACHE = Path("/home/auditor/10T3/paper_audit/sweep_omics_jieqing/cache")
OUT_DIR = Path("/home/auditor/10T3/paper_audit/sweep_omics_clusters_C1_C7")

if str(OMICS_R2) not in sys.path:
    sys.path.insert(0, str(OMICS_R2))
import accession_auditor  # type: ignore

USER_AGENT = "PaperIntegrityAudit-Wave2ClusterOmics/1.0"

CLUSTERS: Dict[str, Dict[str, Any]] = {
    "C1": {
        "label": "C1: Wuhan Univ (Xiaoping Miao / Jianbo Tian)",
        "seed_dois": ["10.1038/s41467-026-70222-8", "10.1038/s43018-025-01031-z"],
        "grants": ["81925032", "82025030"],
        "pi_queries": ["Xiaoping Miao", "Jianbo Tian"],
        "seed_accessions": [],
    },
    "C2": {
        "label": "C2: Shandong Univ (Yingying Qin / Zi-Jiang Chen)",
        "seed_dois": ["10.1038/s43587-025-00927-w"],
        "grants": ["82125014"],
        "pi_queries": ["Yingying Qin", "Zi-Jiang Chen"],
        "seed_accessions": [],
    },
    "C3": {
        "label": "C3: XJTU 1st Affil Hosp (Lei Li)",
        "seed_dois": ["10.1038/s41556-025-01610-3"],
        "grants": ["81925028"],
        "pi_queries": ["Lei Li"],
        "seed_accessions": [],
    },
    "C4": {
        "label": "C4: Zhejiang Univ (Aifu Lin / Tianhua Zhou)",
        "seed_dois": ["10.1038/s42255-022-00616-7"],
        "grants": [],
        "pi_queries": ["Aifu Lin", "Tianhua Zhou"],
        "seed_accessions": [],
    },
    "C5": {
        "label": "C5: Nanfang Hosp SMU (Lili Zhou / Lei Zheng)",
        "seed_dois": [],
        "grants": ["82225010", "82025024"],
        "pi_queries": ["Lili Zhou", "Lei Zheng"],
        "seed_accessions": ["GSE252060"],
    },
    "C6_Jiang": {
        "label": "C6: Tsinghua Univ (Peng Jiang)",
        "seed_dois": [],
        "grants": ["82125030"],
        "pi_queries": ["Peng Jiang"],
        "seed_accessions": [],
    },
    "C6_Wang": {
        "label": "C6: CAS CEMPS (Ertao Wang)",
        "seed_dois": [],
        "grants": ["31825003", "32425001"],
        "pi_queries": ["Ertao Wang"],
        "seed_accessions": [],
    },
    "C7_Xie": {
        "label": "C7: Central South Univ (Hui Xie)",
        "seed_dois": [],
        "grants": ["82125023"],
        "pi_queries": ["Hui Xie"],
        "seed_accessions": [],
    },
    "C7_Chen": {
        "label": "C7: HUST (Lili Chen)",
        "seed_dois": [],
        "grants": ["31725011"],
        "pi_queries": ["Lili Chen"],
        "seed_accessions": [],
    },
    "C7_Hu": {
        "label": "C7: Zhejiang Univ (Xinyang Hu)",
        "seed_dois": [],
        "grants": ["82225004"],
        "pi_queries": ["Xinyang Hu"],
        "seed_accessions": [],
    },
    "C7_Xu": {
        "label": "C7: SYSUCC (Rui-Hua Xu)",
        "seed_dois": [],
        "grants": ["82425048"],
        "pi_queries": ["Rui-Hua Xu", "Ruihua Xu"],
        "seed_accessions": [],
    },
    "SD_L2_01": {
        "label": "SD-L2-01: Zhujiang Hosp SMU (Hongwei Zhou)",
        "seed_dois": ["10.1038/s41591-024-03405-9"],
        "grants": ["81925026"],
        "pi_queries": ["Hongwei Zhou"],
        "seed_accessions": [],
    },
}

STUDY_ACC_RE = re.compile(r"\b(GSE\d{2,}|PRJNA\d{3,}|PRJEB\d{3,}|PRJDB\d{3,}|[SED]RP\d{6,})\b", re.I)


class ResilientHTTP:
    def __init__(self, delay: float = 0.45) -> None:
        self.delay = delay
        self._last = 0.0
        self.s = self._make()

    def _make(self) -> requests.Session:
        s = requests.Session()
        s.headers.update({"User-Agent": USER_AGENT})
        return s

    def get(self, url: str, params: Any = None, timeout: int = 25, delay: Optional[float] = None) -> requests.Response:
        w = self.delay if delay is None else delay
        last_err: Optional[Exception] = None
        for attempt in range(5):
            dt = time.monotonic() - self._last
            if dt < w:
                time.sleep(w - dt)
            self._last = time.monotonic()
            try:
                r = self.s.get(url, params=params, timeout=timeout)
                if r.status_code in (429, 500, 502, 503, 504):
                    time.sleep(min(2.0 ** (attempt + 1), 12.0))
                    continue
                return r
            except requests.RequestException as e:
                last_err = e
                try:
                    self.s.close()
                except Exception:
                    pass
                self.s = self._make()
                time.sleep(min(2.0 * (attempt + 1), 10.0))
        raise last_err or RuntimeError(f"GET failed: {url}")


def fetch_geo_soft_metadata(http: ResilientHTTP, gse: str) -> Dict[str, Any]:
    """Fetch GEO series SOFT brief + GSM sample metadata + supplementary file URLs + linked BioProject/SRP."""
    r = http.get(
        "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi",
        params={"acc": gse, "targ": "self", "form": "text", "view": "brief"},
    )
    txt = r.text or ""
    if "could not find a public or private accession" in txt.lower():
        return {"accession": gse, "status": "not_found"}
    if "is currently private" in txt.lower():
        return {"accession": gse, "status": "private_embargoed"}

    title = ""
    status = "public"
    release_date = ""
    summary = []
    organisms: Set[str] = set()
    series_types: Set[str] = set()
    supp_files: List[str] = []
    bioprojects: List[str] = []
    srps: List[str] = []
    gsms: List[str] = []
    pmids: List[str] = []

    for line in txt.splitlines():
        if not line.startswith("!") or "=" not in line:
            continue
        k, v = [x.strip() for x in line.split("=", 1)]
        if k == "!Series_title":
            title = v
        elif k == "!Series_status":
            release_date = v
        elif k == "!Series_summary":
            summary.append(v)
        elif k == "!Series_type":
            series_types.add(v)
        elif k == "!Series_sample_organism":
            organisms.add(v)
        elif k == "!Series_supplementary_file":
            if v and v.upper() != "NONE":
                supp_files.append(v)
        elif k == "!Series_sample_id":
            gsms.append(v)
        elif k == "!Series_pubmed_id":
            pmids.append(v)
        elif k == "!Series_relation":
            m_bp = re.search(r"(PRJNA\d+|PRJEB\d+)", v, re.I)
            if m_bp:
                bioprojects.append(m_bp.group(1).upper())
            m_srp = re.search(r"([SED]RP\d{6,})", v, re.I)
            if m_srp:
                srps.append(m_srp.group(1).upper())

    # Fetch GSM sample brief metadata (titles, source, sex/gender/donor characteristics)
    gsm_records: Dict[str, Dict[str, Any]] = {}
    if len(gsms) <= 250:
        r_gsm = http.get(
            "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi",
            params={"acc": gse, "targ": "gsm", "form": "text", "view": "brief"},
            timeout=35,
        )
        cur_gsm = None
        for line in (r_gsm.text or "").splitlines():
            if line.startswith("^SAMPLE = "):
                cur_gsm = line.split("=", 1)[1].strip()
                gsm_records[cur_gsm] = {"gsm": cur_gsm, "title": "", "source": "", "characteristics": [], "organism": ""}
            elif cur_gsm and line.startswith("!") and "=" in line:
                k, v = [x.strip() for x in line.split("=", 1)]
                if k == "!Sample_title":
                    gsm_records[cur_gsm]["title"] = v
                elif k == "!Sample_source_name_ch1":
                    gsm_records[cur_gsm]["source"] = v
                elif k == "!Sample_organism_ch1":
                    gsm_records[cur_gsm]["organism"] = v
                    organisms.add(v)
                elif k.startswith("!Sample_characteristics"):
                    gsm_records[cur_gsm]["characteristics"].append(v)
                elif k == "!Sample_supplementary_file" and v and v.upper() != "NONE":
                    # Track GSM-level supp files only if no series-level matrices exist
                    pass

    return {
        "accession": gse,
        "status": status,
        "title": title,
        "release_date": release_date,
        "organisms": sorted(organisms),
        "series_types": sorted(series_types),
        "sample_count": len(gsms),
        "pmids": sorted(set(pmids)),
        "linked_bioprojects": sorted(set(bioprojects)),
        "linked_srps": sorted(set(srps)),
        "supplementary_files": supp_files,
        "gsm_samples": gsm_records,
        "summary": " ".join(summary)[:400],
    }


def fetch_ena_runs(http: ResilientHTTP, accession: str, limit: int = 200) -> List[Dict[str, Any]]:
    fields = (
        "run_accession,sample_accession,experiment_accession,study_accession,secondary_study_accession,"
        "sample_alias,sample_title,experiment_title,scientific_name,library_strategy,library_layout,"
        "instrument_model,read_count,fastq_ftp,fastq_bytes,first_public"
    )
    r = http.get(
        "https://www.ebi.ac.uk/ena/portal/api/filereport",
        params={"accession": accession, "result": "read_run", "fields": fields, "format": "json", "limit": limit},
        delay=0.25,
    )
    if r.status_code == 200 and r.text.strip().startswith("["):
        return r.json()
    return []


def lookup_doi_and_pmc_accessions(http: ResilientHTTP, doi: str) -> Dict[str, Any]:
    """Resolve a DOI to PMID, PMCID, elink GDS, and PMC full-text accessions."""
    r = http.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
        params={"db": "pubmed", "term": f"{doi}[DOI]", "retmode": "json"},
    )
    pmids = r.json().get("esearchresult", {}).get("idlist", []) if r.ok else []
    if not pmids:
        return {"doi": doi, "pmid": None, "pmcid": None, "accessions": []}
    pmid = pmids[0]
    # esummary for PMCID & title
    rs = http.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
        params={"db": "pubmed", "id": pmid, "retmode": "json"},
    )
    doc = rs.json().get("result", {}).get(pmid, {}) if rs.ok else {}
    pmcid = ""
    for aid in doc.get("articleids", []) or []:
        if aid.get("idtype") == "pmc":
            pmcid = str(aid.get("value") or "").upper()
            if pmcid and not pmcid.startswith("PMC"):
                pmcid = "PMC" + pmcid

    accs: Set[str] = set()
    # elink pubmed -> gds
    el = http.get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi",
        params={"dbfrom": "pubmed", "db": "gds", "id": pmid, "retmode": "json"},
    )
    if el.ok:
        for ls in el.json().get("linksets", []):
            for ldb in ls.get("linksetdbs") or []:
                for uid in ldb.get("links") or []:
                    u = str(uid)
                    if u.startswith("200") and len(u) >= 8:
                        accs.add(f"GSE{int(u) - 200000000}")

    # PMC efetch XML if PMCID available
    if pmcid:
        rx = http.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
            params={"db": "pmc", "id": pmcid.replace("PMC", ""), "retmode": "xml"},
            timeout=35,
        )
        if rx.ok and len(rx.text) > 500:
            cleaned = re.sub(r"<ref-list\b.*?</ref-list>", " ", rx.text, flags=re.I | re.S)
            # Only scan Data Availability + Methods + Body (prefer Data Availability!)
            for m in STUDY_ACC_RE.finditer(cleaned):
                accs.add(m.group(1).upper())

    return {
        "doi": doi,
        "pmid": pmid,
        "pmcid": pmcid,
        "title": doc.get("title", ""),
        "journal": doc.get("fulljournalname", ""),
        "pubdate": doc.get("pubdate", ""),
        "accessions": sorted(accs),
    }


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    http = ResilientHTTP(delay=0.45)

    # 1) Load Wave-1 caches (read-only!)
    stage1 = json.loads((SWEEP_CACHE / "stage1_papers.json").read_text(encoding="utf-8"))
    elink = json.loads((SWEEP_CACHE / "stage2a_elink.json").read_text(encoding="utf-8"))
    pmc = json.loads((SWEEP_CACHE / "stage2b_pmc.json").read_text(encoding="utf-8"))["by_pmcid"]
    gds_sum = elink.get("gds_uid_summary", {})
    pmid_to_gds = elink.get("pmid_to_gds_uids", {})

    # Map every PMID in Wave-1 to its study-level GEO/SRA/BioProject accessions (own deposited/elink preferred!)
    w1_pmid_accs: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for pmid, p in stage1.items():
        for a in p.get("local_accessions", []):
            if STUDY_ACC_RE.fullmatch(a["accession"]):
                w1_pmid_accs[pmid].append({"accession": a["accession"], "role": a.get("claim_role", "local"), "src": "local", "ctx": a.get("context", "")[:160]})
        for uid in pmid_to_gds.get(pmid, []):
            info = gds_sum.get(uid)
            if info and info.get("accession") and STUDY_ACC_RE.fullmatch(info["accession"]):
                w1_pmid_accs[pmid].append({"accession": info["accession"], "role": "elink_official", "src": "elink", "ctx": f"elink: {info.get('title','')[:120]}"})
        pmcid = p.get("pmcid", "")
        if pmcid and pmcid in pmc:
            for a in pmc[pmcid].get("accessions", []):
                if STUDY_ACC_RE.fullmatch(a["accession"]):
                    w1_pmid_accs[pmid].append({"accession": a["accession"], "role": a.get("claim_role", "pmc"), "src": "pmc", "ctx": a.get("context", "")[:160]})

    cluster_inventory: Dict[str, Any] = {}
    all_gses_to_fetch: Dict[str, Set[str]] = defaultdict(set)  # gse -> set(clusters)
    all_sra_studies: Dict[str, Set[str]] = defaultdict(set)    # prjna/srp -> set(clusters)

    for cid, cfg in CLUSTERS.items():
        print(f"\n=== Discovering {cfg['label']} ===")
        matched_papers: Dict[str, Dict[str, Any]] = {}
        seed_doi_set = {d.lower() for d in cfg["seed_dois"]}
        grant_set = set(cfg["grants"])

        # A) Search Wave-1 3,151 cohort by grant or seed DOI (and Aifu Lin / Tianhua Zhou by PI name for C4!)
        for pmid, p in stage1.items():
            p_grants = set(p.get("nsfc_jieqing_grants") or [])
            p_doi = (p.get("doi") or "").lower()
            p_pis = " ".join(p.get("pi_names") or []).lower()
            hit_reason = None
            if p_doi and p_doi in seed_doi_set:
                hit_reason = f"seed_doi:{p_doi}"
            elif grant_set and (p_grants & grant_set):
                hit_reason = f"grant:{','.join(sorted(p_grants & grant_set))}"
            elif cid == "C4" and ("aifu lin" in p_pis or "tianhua zhou" in p_pis):
                hit_reason = "pi_name:C4"
            if hit_reason:
                accs = w1_pmid_accs.get(pmid, [])
                # Keep deposited_own_data / elink_official / mentioned_body (skip obvious secondary_public_reuse unless seed DOI!)
                kept = [
                    x for x in accs
                    if x["role"] != "secondary_public_reuse" or hit_reason.startswith("seed_doi")
                ]
                if kept or hit_reason.startswith("seed_doi"):
                    matched_papers[pmid] = {
                        "pmid": pmid,
                        "pmcid": p.get("pmcid", ""),
                        "doi": p.get("doi", ""),
                        "pub_year": p.get("pub_year"),
                        "journal": p.get("journal", ""),
                        "primary_pi": p.get("primary_pi", ""),
                        "title": p.get("title", ""),
                        "hit_reason": hit_reason,
                        "accessions": kept,
                    }

        # B) Explicitly query NCBI for EVERY seed DOI (even if outside Wave-1 JSONL!)
        for doi in cfg["seed_dois"]:
            if any((mp.get("doi") or "").lower() == doi.lower() and mp.get("accessions") for mp in matched_papers.values()):
                continue
            info = lookup_doi_and_pmc_accessions(http, doi)
            print(f"  Seed DOI lookup {doi} -> PMID={info['pmid']} PMCID={info['pmcid']} accs={info['accessions']}")
            if info["pmid"]:
                pmid = info["pmid"]
                existing_accs = matched_papers.get(pmid, {}).get("accessions", [])
                seen_a = {x["accession"] for x in existing_accs}
                for a in info["accessions"]:
                    if a not in seen_a:
                        existing_accs.append({"accession": a, "role": "seed_paper_live", "src": "seed_doi_lookup", "ctx": ""})
                matched_papers[pmid] = {
                    "pmid": pmid,
                    "pmcid": info["pmcid"] or "",
                    "doi": doi,
                    "pub_year": info["pubdate"][:4],
                    "journal": info["journal"],
                    "primary_pi": cfg["pi_queries"][0] if cfg["pi_queries"] else "",
                    "title": info["title"],
                    "hit_reason": f"seed_doi:{doi}",
                    "accessions": existing_accs,
                }

        # C) Also search NCBI PubMed for C4 Aifu Lin / Tianhua Zhou recent omics papers linked to GDS if few found!
        if cid == "C4" and sum(len(mp["accessions"]) for mp in matched_papers.values()) < 3:
            for pi in cfg["pi_queries"]:
                r_p = http.get(
                    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                    params={"db": "pubmed", "term": f'"{pi}"[Author] AND "Zhejiang"[Affiliation] AND ("RNA-seq"[All Fields] OR "GEO"[All Fields] OR "GSE"[All Fields] OR "transcriptome"[All Fields])', "retmode": "json", "retmax": 15},
                )
                idlist = r_p.json().get("esearchresult", {}).get("idlist", []) if r_p.ok else []
                if idlist:
                    el = http.get(
                        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi",
                        params=[("dbfrom", "pubmed"), ("db", "gds"), ("retmode", "json")] + [("id", x) for x in idlist],
                    )
                    if el.ok:
                        for ls in el.json().get("linksets", []):
                            spmid = str((ls.get("ids") or [""])[0])
                            gse_ids = []
                            for ldb in ls.get("linksetdbs") or []:
                                for u in ldb.get("links") or []:
                                    if str(u).startswith("200") and len(str(u)) >= 8:
                                        gse_ids.append(f"GSE{int(u) - 200000000}")
                            if gse_ids and spmid not in matched_papers:
                                matched_papers[spmid] = {
                                    "pmid": spmid, "pmcid": "", "doi": "", "pub_year": "", "journal": "",
                                    "primary_pi": pi, "title": f"(PubMed GDS linked {pi})",
                                    "hit_reason": f"pubmed_pi_gds:{pi}",
                                    "accessions": [{"accession": g, "role": "elink_official", "src": "pubmed_pi_gds", "ctx": ""} for g in sorted(set(gse_ids))],
                                }

        # D) Register seed accessions & all discovered accessions
        cluster_accs: Set[str] = set(cfg["seed_accessions"])
        for mp in matched_papers.values():
            for a in mp["accessions"]:
                cluster_accs.add(a["accession"])

        for acc in sorted(cluster_accs):
            if acc.startswith("GSE"):
                all_gses_to_fetch[acc].add(cid)
            else:
                all_sra_studies[acc].add(cid)

        cluster_inventory[cid] = {
            "label": cfg["label"],
            "grants": cfg["grants"],
            "seed_dois": cfg["seed_dois"],
            "papers_count": len(matched_papers),
            "papers": list(matched_papers.values()),
            "unique_accessions": sorted(cluster_accs),
        }
        print(f"  -> {len(matched_papers)} papers | {len(cluster_accs)} unique GEO/SRA accessions: {sorted(cluster_accs)[:12]}")

    # 2) Fetch GEO SOFT metadata (supplementary files + GSM clinical metadata + linked PRJNA/SRP) for ALL discovered GSEs!
    print(f"\n=== Fetching GEO SOFT metadata for {len(all_gses_to_fetch)} unique GSE series ===")
    geo_metadata: Dict[str, Dict[str, Any]] = {}
    for idx, (gse, cset) in enumerate(sorted(all_gses_to_fetch.items()), start=1):
        meta = fetch_geo_soft_metadata(http, gse)
        meta["clusters"] = sorted(cset)
        geo_metadata[gse] = meta
        for bp in meta.get("linked_bioprojects", []):
            all_sra_studies[bp].update(cset)
        for srp in meta.get("linked_srps", []):
            all_sra_studies[srp].update(cset)
        print(
            f"  [{idx}/{len(all_gses_to_fetch)}] {gse} ({','.join(sorted(cset))}) | status={meta.get('status')} "
            f"| n={meta.get('sample_count')} | supp={len(meta.get('supplementary_files', []))} "
            f"| BP={meta.get('linked_bioprojects', [])} | org={meta.get('organisms', [])[:2]}"
        )

    # 3) Query ENA Portal API for ALL linked PRJNA/PRJEB/SRP studies to enumerate SRR runs & FASTQ FTP URLs!
    print(f"\n=== Querying ENA Portal API for {len(all_sra_studies)} BioProject/SRP studies ===")
    ena_studies: Dict[str, Dict[str, Any]] = {}
    for idx, (sacc, cset) in enumerate(sorted(all_sra_studies.items()), start=1):
        runs = fetch_ena_runs(http, sacc, limit=150)
        if runs:
            ena_studies[sacc] = {
                "accession": sacc,
                "clusters": sorted(cset),
                "run_count": len(runs),
                "organisms": sorted({r.get("scientific_name", "") for r in runs if r.get("scientific_name")}),
                "strategies": sorted({r.get("library_strategy", "") for r in runs if r.get("library_strategy")}),
                "instruments": sorted({r.get("instrument_model", "") for r in runs if r.get("instrument_model")}),
                "runs_with_fastq": sum(1 for r in runs if r.get("fastq_ftp")),
                "runs": runs,
            }
            print(
                f"  [{idx}/{len(all_sra_studies)}] {sacc} ({','.join(sorted(cset))}) | runs={len(runs)} "
                f"| fq={ena_studies[sacc]['runs_with_fastq']} | {ena_studies[sacc]['strategies'][:2]} | {ena_studies[sacc]['organisms'][:2]}"
            )
        else:
            ena_studies[sacc] = {"accession": sacc, "clusters": sorted(cset), "run_count": 0, "runs": []}

    out_payload = {
        "clusters": cluster_inventory,
        "geo_metadata": geo_metadata,
        "ena_studies": ena_studies,
        "totals": {
            "total_unique_gses": len(geo_metadata),
            "public_gses_with_supp_files": sum(1 for g in geo_metadata.values() if g.get("supplementary_files")),
            "total_sra_studies_with_runs": sum(1 for s in ena_studies.values() if s.get("run_count", 0) > 0),
            "total_ena_runs_discovered": sum(s.get("run_count", 0) for s in ena_studies.values()),
        },
    }
    out_file = OUT_DIR / "phaseA_cluster_discovery.json"
    out_file.write_text(json.dumps(out_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nPHASE A COMPLETE -> {out_file}")
    print("TOTALS:", json.dumps(out_payload["totals"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
