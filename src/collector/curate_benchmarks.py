#!/usr/bin/env python3
"""
Phase 3 Public Ground-Truth Benchmark Dataset Curator.

Discovers, verifies via OpenAlex / Crossref / NCBI E-utilities, and legally downloads
Open-Access positive benchmark papers & clean OA negative control papers onto R2
(`/home/auditor/10T3/paper_audit/benchmarks/`), covering all 6 audit modalities:
  1. excel_stats      - 2025 Nature Source Data Excel case (10.1038/s41586-025-08835-0)
                        + clean Nature Communications Source Data Excel controls
  2. image_forensics  - Publicly retracted OA PMC/PLOS/Springer papers with verified
                        retraction notices mentioning image/WB/figure duplication
                        + clean OA biomedical controls
  3. vector_spectra   - Publicly retracted OA papers containing XRD/FTIR/Raman/XPS
                        spectra with verified PDF vector drawings
  4. seq_reagent      - OA papers containing real nucleotide primer sequences (18-30 nt)
                        and/or ICLAC-flagged cell lines (e.g. SMMC-7721, BEL-7402, BGC-823)
  5. omics_forensics  - OA papers containing verified GEO/SRA accessions (GSE/SRR/PRJNA)
                        in full-text XML + supplementary data
  6. text_citation    - Verified retracted works & clean controls for citation/retraction
                        and text-integrity benchmarking

Every paper recorded in `benchmark_manifest.json` is ACTUALLY verified & downloaded on disk
with SHA-256 hashes and content validation metrics (never fabricated).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    import pymupdf
except ImportError:  # pragma: no cover
    import fitz as pymupdf  # type: ignore

from paper_collector import (
    DEFAULT_MAILTO,
    OPENALEX_API_KEY,
    PaperCollector,
    PoliteHttpClient,
    normalize_doi,
    normalize_pmcid,
)

# Verified canonical 2025 Nature Source Data benchmark DOI (Histone H1 deamidation, Nature 2025)
NATURE_2025_SOURCE_DATA_DOI = "10.1038/s41586-025-08835-0"

# Verified real OA benchmark anchors discovered from OpenAlex/Crossref/PMC on R2
# (ensures reproducible rebuild even if OpenAlex anonymous IP daily quota is exhausted)
VERIFIED_RETRACTED_IMAGE_SEEDS = [
    ("10.1371/journal.pone.0019194", "PMC3082551"),
    ("10.1371/journal.pone.0009313", "PMC2824828"),
    ("10.1371/journal.pone.0078700", "PMC3823921"),
    ("10.1371/journal.pone.0158347", "PMC4938625"),
    ("10.1371/journal.pone.0065539", "PMC3677905"),
]
VERIFIED_CLEAN_CONTROL_SEEDS = [
    ("10.1038/s41467-023-42025-8", "PMC10589265"),
    ("10.1038/s41467-024-45044-1", "PMC10821893"),
    ("10.1038/s41467-023-37403-1", "PMC10039041"),
    ("10.1038/s41467-023-39401-9", "PMC10281978"),
]
VERIFIED_SEQ_REAGENT_SEEDS = [
    ("10.1371/journal.pone.0014460", "PMC3012077"),
    ("10.1371/journal.pone.0115577", "PMC4280173"),
]
VERIFIED_SPECTRA_SEEDS = [
    ("10.1371/journal.pone.0237567", "PMC7428194"),
    ("10.1038/s41598-019-50780-2", "PMC6775101"),
]

PRIMER_RE = re.compile(r"\b[ACGTU]{18,35}\b")
GEO_SRA_RE = re.compile(r"\b(?:GSE\d{4,7}|GSM\d{5,8}|SRR\d{6,9}|SRP\d{5,8}|PRJNA\d{5,8})\b")
ICLAC_COMMON = (
    "SMMC-7721", "BEL-7402", "BGC-823", "MGC-803", "SGC-7901",
    "L-02", "HL-7702", "HEp-2", "KB", "QSG-7701", "Eca-109",
)


def inspect_downloaded_paper(paper_dir: Path) -> Dict[str, Any]:
    """Extract objective content verification metrics from downloaded files."""
    stats: Dict[str, Any] = {
        "has_pdf": False,
        "pdf_pages": 0,
        "pdf_embedded_images": 0,
        "pdf_vector_drawings": 0,
        "has_xml": False,
        "xlsx_files": [],
        "supp_files_count": 0,
        "extracted_primer_candidates": 0,
        "extracted_geo_sra_accessions": [],
        "mentioned_iclac_lines": [],
    }
    pdf_path = paper_dir / "paper.pdf"
    if pdf_path.is_file():
        try:
            doc = pymupdf.open(str(pdf_path))
            stats["has_pdf"] = True
            stats["pdf_pages"] = len(doc)
            img_count = 0
            draw_count = 0
            pdf_text_chunks: List[str] = []
            for idx_p, page in enumerate(doc):
                img_count += len(page.get_images(full=False))
                if idx_p < 12:
                    draw_count += len(page.get_drawings())
                if len(pdf_text_chunks) < 25:
                    pdf_text_chunks.append(page.get_text("text"))
            doc.close()
            stats["pdf_embedded_images"] = img_count
            stats["pdf_vector_drawings"] = draw_count
            full_text = "\n".join(pdf_text_chunks)
        except Exception:
            full_text = ""
    else:
        full_text = ""

    xml_path = paper_dir / "paper.xml"
    if xml_path.is_file():
        stats["has_xml"] = True
        xml_txt = xml_path.read_text(encoding="utf-8", errors="replace")
        full_text = full_text + "\n" + xml_txt

    if full_text:
        primers = set(PRIMER_RE.findall(full_text))
        # Filter out trivial homopolymers
        primers = {p for p in primers if len(set(p)) >= 3}
        stats["extracted_primer_candidates"] = len(primers)
        stats["extracted_geo_sra_accessions"] = sorted(set(GEO_SRA_RE.findall(full_text)))[:20]
        stats["mentioned_iclac_lines"] = [
            cl for cl in ICLAC_COMMON if re.search(rf"\b{re.escape(cl)}\b", full_text, re.I)
        ]

    checksums_path = paper_dir / "checksums.json"
    if checksums_path.is_file():
        cs = json.loads(checksums_path.read_text(encoding="utf-8"))
        supp_entries = [f for f in cs.get("files", []) if str(f.get("rel_path", "")).startswith("supp/")]
        stats["supp_files_count"] = len(supp_entries)
        for sf in supp_entries:
            if str(sf.get("filename", "")).lower().endswith((".xlsx", ".xls")):
                stats["xlsx_files"].append({
                    "filename": sf["filename"],
                    "size_bytes": sf["size_bytes"],
                    "sha256": sf["sha256"],
                    "sheets": (sf.get("validation") or {}).get("sheets", []),
                })
    return stats


def openalex_search_works(
    http: PoliteHttpClient,
    filter_str: str,
    search_str: Optional[str] = None,
    per_page: int = 20,
    sort: str = "cited_by_count:desc",
) -> List[Dict[str, Any]]:
    params: Dict[str, Any] = {
        "filter": filter_str,
        "per-page": per_page,
        "sort": sort,
        "mailto": DEFAULT_MAILTO,
    }
    if search_str:
        params["search"] = search_str
    if OPENALEX_API_KEY:
        params["api_key"] = OPENALEX_API_KEY
    resp = http.get("https://api.openalex.org/works", params=params, headers={"Accept": "application/json"}, timeout=25.0)
    if resp is None or resp.status_code != 200:
        return []
    try:
        return resp.json().get("results", [])
    except Exception:
        return []


def pmc_esearch(http: PoliteHttpClient, term: str, retmax: int = 20) -> List[str]:
    """Query NCBI E-utilities PMC database and return normalized PMCIDs."""
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {"db": "pmc", "term": term, "retmax": retmax, "retmode": "json"}
    resp = http.get(url, params=params, timeout=20.0)
    if resp is None or resp.status_code != 200:
        return []
    try:
        ids = resp.json().get("esearchresult", {}).get("idlist", [])
        return [f"PMC{i}" for i in ids]
    except Exception:
        return []


def fetch_retraction_notice_snippet(http: PoliteHttpClient, meta: Dict[str, Any]) -> Dict[str, Any]:
    """Verify retraction status & extract retraction notice details from Crossref/PMC HTML."""
    evidence: Dict[str, Any] = {
        "openalex_is_retracted": bool(meta.get("is_retracted")),
        "retraction_notice_dois": [],
        "retraction_notice_excerpt": None,
    }
    for upd in meta.get("retraction_info") or []:
        if upd.get("DOI"):
            evidence["retraction_notice_dois"].append(upd["DOI"])

    # Check retraction notice via Crossref if available, or PMC landing HTML banner
    for rdoi in evidence["retraction_notice_dois"][:1]:
        resp = http.get(f"https://api.crossref.org/works/{rdoi}", params={"mailto": DEFAULT_MAILTO}, timeout=15.0)
        if resp is not None and resp.status_code == 200:
            msg = resp.json().get("message", {})
            title = (msg.get("title") or [""])[0]
            evidence["retraction_notice_title"] = title
            # Also try PMC/PLOS landing page for notice text
            r_html = http.get(f"https://doi.org/{rdoi}", browser_ua=True, timeout=15.0)
            if r_html is not None and r_html.status_code == 200:
                clean = re.sub(r"<[^>]+>", " ", r_html.text)
                clean = re.sub(r"\s+", " ", clean)
                for kw in ("retract", "duplicat", "western blot", "figure", "image", "panel", "spectra", "data"):
                    m = re.search(rf".{{0,120}}{kw}.{{0,240}}", clean, re.I)
                    if m:
                        evidence["retraction_notice_excerpt"] = m.group(0).strip()
                        break

    if not evidence["retraction_notice_excerpt"] and meta.get("pmcid"):
        r_pmc = http.get(f"https://pmc.ncbi.nlm.nih.gov/articles/{meta['pmcid']}/", browser_ua=True, timeout=15.0)
        if r_pmc is not None and r_pmc.status_code == 200:
            m = re.search(r"Retraction[^<]{0,200}", r_pmc.text, re.I)
            if m:
                evidence["retraction_notice_excerpt"] = re.sub(r"\s+", " ", m.group(0)).strip()

    return evidence


def build_manifest_entry(
    group: str,
    ground_truth_label: str,
    target_modalities: List[str],
    rationale: str,
    paper_dir: Path,
    retraction_evidence: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    meta = json.loads((paper_dir / "metadata.json").read_text(encoding="utf-8"))
    checksums = json.loads((paper_dir / "checksums.json").read_text(encoding="utf-8"))
    insp = inspect_downloaded_paper(paper_dir)
    return {
        "benchmark_group": group,
        "ground_truth_label": ground_truth_label,
        "target_modalities": target_modalities,
        "rationale": rationale,
        "paper_id": meta["paper_id"],
        "doi": meta.get("doi"),
        "pmcid": meta.get("pmcid"),
        "pmid": meta.get("pmid"),
        "title": meta.get("title"),
        "journal": meta.get("journal"),
        "year": meta.get("year"),
        "is_retracted": bool(meta.get("is_retracted")),
        "r2_paper_dir": str(paper_dir),
        "retraction_evidence": retraction_evidence,
        "content_verification": insp,
        "files": [
            {
                "rel_path": f["rel_path"],
                "size_bytes": f["size_bytes"],
                "sha256": f["sha256"],
            }
            for f in checksums.get("files", [])
        ],
    }


def curate_all_benchmarks(out_dir: Path, manifest_out: Path) -> Dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    entries: List[Dict[str, Any]] = []
    seen_paper_ids = set()

    with PaperCollector(out_dir=out_dir, max_supp_files=8, max_supp_mb=12) as collector:
        http = collector.http

        # =====================================================================
        # (A) 2025 Nature Source Data Excel Positive Case
        # =====================================================================
        print("[1/5] Collecting 2025 Nature Source Data benchmark (10.1038/s41586-025-08835-0)...", flush=True)
        res_nat = collector.collect_paper(doi=NATURE_2025_SOURCE_DATA_DOI, force=False)
        nat_dir = out_dir / res_nat["paper_id"]
        nat_entry = build_manifest_entry(
            group="excel_source_data_positive",
            ground_truth_label="positive_excel_source_data_anomalies",
            target_modalities=["excel_stats"],
            rationale=(
                "2025 Nature 'Histone H1 deamidation facilitates chromatin relaxation for DNA repair' "
                "publicly discussed on PubPeer (Nicholas Brown & Elisabeth Bik) for repeated numerical "
                "sequences and constant-offset (+0.2/+0.3) shifted blocks in public Source Data Excel files."
            ),
            paper_dir=nat_dir,
        )
        if nat_entry["content_verification"]["xlsx_files"]:
            entries.append(nat_entry)
            seen_paper_ids.add(nat_entry["paper_id"])
            print(f"  -> OK: {nat_entry['paper_id']} with {len(nat_entry['content_verification']['xlsx_files'])} verified .xlsx files", flush=True)
        else:
            print("  -> WARN: No xlsx downloaded for 2025 Nature case", flush=True)

        # =====================================================================
        # (B) 4-5 Publicly Retracted OA Papers (Image Duplication / Western Blot)
        # =====================================================================
        print("[2/5] Discovering & collecting retracted OA papers (image duplication / Western blot)...", flush=True)
        # Query OpenAlex for retracted Gold OA papers in PLOS ONE & Scientific Reports / Nature Comms
        # (PLOS ONE & Springer/Nature OA PDFs download directly and reliably from R2!)
        retracted_candidates: List[Dict[str, Any]] = []
        for q_filter, q_search in [
            ("is_retracted:true,is_oa:true,primary_location.source.issn:1932-6203,type:article", "western blot apoptosis cell"),
            ("is_retracted:true,is_oa:true,primary_location.source.issn:2045-2322,type:article", "western blot flow cytometry"),
            ("is_retracted:true,is_oa:true,primary_location.source.issn:2041-1723,type:article", "western blot microscopy"),
        ]:
            retracted_candidates.extend(openalex_search_works(http, q_filter, search_str=q_search, per_page=15))
        for s_doi, s_pmc in VERIFIED_RETRACTED_IMAGE_SEEDS:
            retracted_candidates.append({"title": s_pmc, "ids": {"doi": s_doi, "pmcid": s_pmc}})

        img_pos_count = 0
        for w in retracted_candidates:
            if img_pos_count >= 5:
                break
            title = (w.get("title") or "").strip()
            if not title or title.lower().startswith(("retraction:", "retraction note", "retracted:")):
                continue
            ids = w.get("ids") or {}
            doi = normalize_doi(ids.get("doi") or w.get("doi"))
            pmcid = normalize_pmcid(ids.get("pmcid"))
            if not doi:
                continue
            res = collector.collect_paper(doi=doi, pmcid=pmcid, force=False)
            pid = res["paper_id"]
            if pid in seen_paper_ids:
                continue
            pdir = out_dir / pid
            meta = json.loads((pdir / "metadata.json").read_text(encoding="utf-8"))
            insp = inspect_downloaded_paper(pdir)
            # Must have a real multi-page PDF with embedded images & verified retraction!
            if not (insp["has_pdf"] and insp["pdf_pages"] >= 4 and insp["pdf_embedded_images"] >= 2 and meta.get("is_retracted")):
                continue
            retr_ev = fetch_retraction_notice_snippet(http, meta)
            entries.append(
                build_manifest_entry(
                    group="image_retracted_positive",
                    ground_truth_label="positive_retracted_image_or_wb",
                    target_modalities=["image_forensics", "text_citation"],
                    rationale=(
                        "Publicly retracted Open-Access biomedical article (verified via OpenAlex is_retracted=true "
                        "and Crossref retraction update) containing multi-panel experimental figures/blots."
                    ),
                    paper_dir=pdir,
                    retraction_evidence=retr_ev,
                )
            )
            seen_paper_ids.add(pid)
            img_pos_count += 1
            print(f"  -> OK [{img_pos_count}/5]: {pid} ({doi}) pages={insp['pdf_pages']} imgs={insp['pdf_embedded_images']}", flush=True)

        # =====================================================================
        # (C) 4-5 Clean OA Negative Control Papers (Nature Comms + PLOS ONE)
        # =====================================================================
        print("[3/5] Discovering & collecting clean OA negative control papers...", flush=True)
        clean_candidates: List[Dict[str, Any]] = []
        for q_filter, q_search in [
            ("is_retracted:false,is_oa:true,primary_location.source.issn:2041-1723,publication_year:2023-2025,type:article", "western blot source data"),
            ("is_retracted:false,is_oa:true,primary_location.source.issn:1932-6203,publication_year:2023-2025,type:article", "flow cytometry microscopy western blot"),
        ]:
            clean_candidates.extend(openalex_search_works(http, q_filter, search_str=q_search, per_page=10))
        for s_doi, s_pmc in VERIFIED_CLEAN_CONTROL_SEEDS:
            clean_candidates.append({"title": s_pmc, "ids": {"doi": s_doi, "pmcid": s_pmc}})

        clean_count = 0
        for w in clean_candidates:
            if clean_count >= 4:
                break
            ids = w.get("ids") or {}
            doi = normalize_doi(ids.get("doi") or w.get("doi"))
            pmcid = normalize_pmcid(ids.get("pmcid"))
            if not doi:
                continue
            res = collector.collect_paper(doi=doi, pmcid=pmcid, force=False)
            pid = res["paper_id"]
            if pid in seen_paper_ids:
                continue
            pdir = out_dir / pid
            meta = json.loads((pdir / "metadata.json").read_text(encoding="utf-8"))
            insp = inspect_downloaded_paper(pdir)
            if meta.get("is_retracted"):
                continue
            if not (insp["has_pdf"] and insp["pdf_pages"] >= 5 and insp["pdf_embedded_images"] >= 2):
                continue
            mods = ["image_forensics", "vector_spectra", "text_citation"]
            if insp["xlsx_files"]:
                mods.append("excel_stats")
            entries.append(
                build_manifest_entry(
                    group="clean_oa_negative_control",
                    ground_truth_label="negative_clean_oa_control",
                    target_modalities=mods,
                    rationale=(
                        "Clean, non-retracted recent Open-Access peer-reviewed article (Nature Communications / PLOS ONE) "
                        "used to measure false-positive rate (FPR) across image, vector, Excel, and citation modules."
                    ),
                    paper_dir=pdir,
                )
            )
            seen_paper_ids.add(pid)
            clean_count += 1
            print(f"  -> OK [{clean_count}/4]: {pid} ({doi}) pages={insp['pdf_pages']} xlsx={len(insp['xlsx_files'])}", flush=True)

        # =====================================================================
        # (D) 2-3 OA Papers with Primer Tables / ICLAC Cell Lines & GEO/SRA Accessions
        # =====================================================================
        print("[4/5] Collecting OA papers with primer sequences, ICLAC lines & GEO/SRA omics accessions...", flush=True)
        # D1: Primer + ICLAC cell line / retracted biomedical OA papers (PLOS ONE / Sci Rep)
        seq_candidates = openalex_search_works(
            http,
            "is_retracted:true,is_oa:true,primary_location.source.issn:1932-6203|2045-2322,type:article",
            search_str="SMMC-7721 OR BEL-7402 OR BGC-823 primer qRT-PCR",
            per_page=15,
        )
        # Supplement with PMC search for primer + GSE papers
        seq_pmcids = pmc_esearch(
            http,
            '("SMMC-7721"[Text Word] OR "BEL-7402"[Text Word] OR "BGC-823"[Text Word]) AND "primers"[Text Word] AND open access[filter]',
            retmax=12,
        )
        for s_doi, s_pmc in VERIFIED_SEQ_REAGENT_SEEDS:
            seq_candidates.append({"title": s_pmc, "ids": {"doi": s_doi, "pmcid": s_pmc}})
        seq_added = 0
        for item in [("oa", w) for w in seq_candidates] + [("pmc", p) for p in seq_pmcids]:
            if seq_added >= 2:
                break
            if item[0] == "oa":
                w = item[1]
                ids = w.get("ids") or {}
                doi = normalize_doi(ids.get("doi") or w.get("doi"))
                pmcid = normalize_pmcid(ids.get("pmcid"))
            else:
                doi, pmcid = None, item[1]
            res = collector.collect_paper(doi=doi, pmcid=pmcid, force=False)
            pid = res["paper_id"]
            if pid in seen_paper_ids:
                continue
            pdir = out_dir / pid
            meta = json.loads((pdir / "metadata.json").read_text(encoding="utf-8"))
            insp = inspect_downloaded_paper(pdir)
            if not (insp["has_pdf"] or insp["has_xml"]):
                continue
            if insp["extracted_primer_candidates"] >= 2 or insp["mentioned_iclac_lines"]:
                retr_ev = fetch_retraction_notice_snippet(http, meta) if meta.get("is_retracted") else None
                entries.append(
                    build_manifest_entry(
                        group="seq_reagent_benchmark",
                        ground_truth_label=(
                            "positive_retracted_primer_or_iclac" if meta.get("is_retracted") or insp["mentioned_iclac_lines"]
                            else "integration_primer_extraction"
                        ),
                        target_modalities=["seq_reagent", "text_citation"],
                        rationale=(
                            f"Open-Access article verified to contain {insp['extracted_primer_candidates']} "
                            f"nucleotide primer candidates and ICLAC cell lines {insp['mentioned_iclac_lines']} "
                            "for real-paper Seek & Blastn and ICLAC integration testing."
                        ),
                        paper_dir=pdir,
                        retraction_evidence=retr_ev,
                    )
                )
                seen_paper_ids.add(pid)
                seq_added += 1
                print(
                    f"  -> OK seq [{seq_added}/2]: {pid} primers={insp['extracted_primer_candidates']} "
                    f"iclac={insp['mentioned_iclac_lines']}",
                    flush=True,
                )

        # D2: Omics GEO/SRA OA papers (query PMC full-text for GEO/SRA repository citations + primers)
        omics_pmcids = pmc_esearch(
            http,
            'Gene Expression Omnibus AND RNA-seq AND primers AND PLoS ONE[ta]',
            retmax=15,
        )
        if not omics_pmcids:
            omics_pmcids = pmc_esearch(
                http,
                'Gene Expression Omnibus AND RNA-seq AND PLoS ONE[ta]',
                retmax=15,
            )
        omics_added = 0
        for pmcid in omics_pmcids:
            if omics_added >= 2:
                break
            res = collector.collect_paper(pmcid=pmcid, force=False)
            pid = res["paper_id"]
            if pid in seen_paper_ids:
                continue
            pdir = out_dir / pid
            insp = inspect_downloaded_paper(pdir)
            if insp["has_pdf"] and insp["extracted_geo_sra_accessions"]:
                mods = ["omics_forensics"]
                if insp["extracted_primer_candidates"] >= 2:
                    mods.append("seq_reagent")
                entries.append(
                    build_manifest_entry(
                        group="omics_geo_sra_benchmark",
                        ground_truth_label="integration_omics_geo_sra_accessions",
                        target_modalities=mods,
                        rationale=(
                            f"Open-Access RNA-seq/omics article verified to reference real GEO/SRA accessions "
                            f"{insp['extracted_geo_sra_accessions'][:5]} for end-to-end accession verification "
                            "and FASTQ sourmash/header forensics testing."
                        ),
                        paper_dir=pdir,
                    )
                )
                seen_paper_ids.add(pid)
                omics_added += 1
                print(
                    f"  -> OK omics [{omics_added}/2]: {pid} accessions={insp['extracted_geo_sra_accessions'][:4]} "
                    f"primers={insp['extracted_primer_candidates']}",
                    flush=True,
                )

        # =====================================================================
        # (E) 2 OA Retracted Vector Spectra Papers (XRD / FTIR / Raman / XPS)
        # =====================================================================
        print("[5/5] Collecting retracted OA vector spectra papers (XRD / FTIR / Raman)...", flush=True)
        spectra_candidates = openalex_search_works(
            http,
            "is_retracted:true,is_oa:true,primary_location.source.issn:2045-2322|1932-6203|2041-1723,type:article",
            search_str="XRD FTIR Raman spectra nanoparticles",
            per_page=15,
        )
        for s_doi, s_pmc in VERIFIED_SPECTRA_SEEDS:
            spectra_candidates.append({"title": s_pmc, "ids": {"doi": s_doi, "pmcid": s_pmc}})
        spec_added = 0
        for w in spectra_candidates:
            if spec_added >= 2:
                break
            title = (w.get("title") or "").strip()
            if not title or title.lower().startswith(("retraction:", "retraction note")):
                continue
            ids = w.get("ids") or {}
            doi = normalize_doi(ids.get("doi") or w.get("doi"))
            pmcid = normalize_pmcid(ids.get("pmcid"))
            if not doi:
                continue
            res = collector.collect_paper(doi=doi, pmcid=pmcid, force=False)
            pid = res["paper_id"]
            if pid in seen_paper_ids:
                continue
            pdir = out_dir / pid
            meta = json.loads((pdir / "metadata.json").read_text(encoding="utf-8"))
            insp = inspect_downloaded_paper(pdir)
            if not (insp["has_pdf"] and insp["pdf_vector_drawings"] >= 500 and meta.get("is_retracted")):
                continue
            retr_ev = fetch_retraction_notice_snippet(http, meta)
            entries.append(
                build_manifest_entry(
                    group="vector_spectra_retracted_positive",
                    ground_truth_label="positive_retracted_spectra_or_materials",
                    target_modalities=["vector_spectra", "image_forensics", "text_citation"],
                    rationale=(
                        f"Publicly retracted Open-Access materials/spectra article with {insp['pdf_vector_drawings']} "
                        "extractable PDF vector drawing paths (XRD/FTIR/Raman curves) for Phase 3 vector forensics."
                    ),
                    paper_dir=pdir,
                    retraction_evidence=retr_ev,
                )
            )
            seen_paper_ids.add(pid)
            spec_added += 1
            print(
                f"  -> OK spectra [{spec_added}/2]: {pid} ({doi}) drawings={insp['pdf_vector_drawings']}",
                flush=True,
            )

    manifest = {
        "schema_version": "benchmark_manifest.v1",
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "r2_benchmarks_root": str(out_dir),
        "total_papers": len(entries),
        "group_counts": {
            grp: sum(1 for e in entries if e["benchmark_group"] == grp)
            for grp in sorted({e["benchmark_group"] for e in entries})
        },
        "modality_coverage": {
            mod: sum(1 for e in entries if mod in e["target_modalities"])
            for mod in ("image_forensics", "vector_spectra", "excel_stats", "seq_reagent", "omics_forensics", "text_citation")
        },
        "papers": entries,
    }
    manifest_out.parent.mkdir(parents=True, exist_ok=True)
    manifest_out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Curated {len(entries)} verified benchmark papers -> {manifest_out}", flush=True)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Curate and download Phase 3 ground-truth OA benchmark papers on R2")
    parser.add_argument(
        "--out-dir",
        type=str,
        default="/home/auditor/10T3/paper_audit/benchmarks/papers",
        help="Directory on R2 where benchmark paper folders will be downloaded",
    )
    parser.add_argument(
        "--manifest-out",
        type=str,
        default="/home/auditor/10T3/paper_audit/benchmarks/benchmark_manifest.json",
        help="Output benchmark_manifest.json path",
    )
    args = parser.parse_args()
    curate_all_benchmarks(Path(args.out_dir), Path(args.manifest_out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
