#!/usr/bin/env python3
"""Stage 4: Deep Forensic Manual-Grade Verification of All Wave-1 & Wave-2 Candidate Anomalies.

Runs on R2 to inspect every flagged matrix, every overdue private GEO accession,
and the Wave-2 shared sequences (PRJNA1006367 vs PRJNA1050310) at raw data granularity
so that ZERO false positives are reported as L1/L2.
"""

from __future__ import annotations

import gzip
import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd
import requests
from scipy import stats

BASE_DIR = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt")
RES_DIR = BASE_DIR / "results"
META_DIR = BASE_DIR / "metadata"
FQ_DIR = BASE_DIR / "sra" / "fastq_samples"

HEADERS = {"User-Agent": "JieqingGeoSraAudit/1.0 (scientific-integrity-research)"}


def verify_shared_sra_reads() -> Dict[str, Any]:
    """Inspect exact shared 150bp sequences between PRJNA1006367 (SRR25667423) and PRJNA1050310 (SRR27154011)."""
    p1 = FQ_DIR / "SRR25667423_sample_50000.fastq.gz"
    p2 = FQ_DIR / "SRR27154011_sample_50000.fastq.gz"
    if not (p1.exists() and p2.exists()):
        return {"status": "missing_files"}

    c1: Counter = Counter()
    c2: Counter = Counter()
    for p, cnt in ((p1, c1), (p2, c2)):
        with gzip.open(p, "rt", encoding="utf-8", errors="replace") as fh:
            for i, line in enumerate(fh):
                if i % 4 == 1:
                    cnt[line.strip().upper()] += 1

    shared = set(c1.keys()) & set(c2.keys())
    # Rank by combined abundance
    top_shared = sorted(shared, key=lambda s: -(c1[s] + c2[s]))[:20]
    # Check Illumina TruSeq / poly-A / common adapter motifs
    truseq_adapter = "AGATCGGAAGAGC"
    nextera_adapter = "CTGTCTCTTATA"
    n_truseq = sum(1 for s in shared if truseq_adapter in s)
    n_nextera = sum(1 for s in shared if nextera_adapter in s)
    n_polya = sum(1 for s in shared if "AAAAAAAAAAAA" in s or "TTTTTTTTTTTT" in s)
    n_polyg = sum(1 for s in shared if "GGGGGGGGGGGG" in s)

    # Check if they start at identical positions of highly abundant transcripts (e.g. mtDNA/rRNA/hemoglobin)
    examples = [
        {
            "seq_prefix_80": s[:80],
            "len": len(s),
            "count_SRR25667423": c1[s],
            "count_SRR27154011": c2[s],
            "has_truseq": truseq_adapter in s,
        }
        for s in top_shared[:10]
    ]
    return {
        "pair": "SRR25667423 (PRJNA1006367) vs SRR27154011 (PRJNA1050310)",
        "unique_seqs_1": len(c1),
        "unique_seqs_2": len(c2),
        "shared_exact_unique_seqs": len(shared),
        "shared_reads_in_1": sum(c1[s] for s in shared),
        "shared_reads_in_2": sum(c2[s] for s in shared),
        "shared_with_truseq_adapter": n_truseq,
        "shared_with_nextera_adapter": n_nextera,
        "shared_with_polyA_T": n_polya,
        "shared_with_polyG": n_polyg,
        "top_10_shared_examples": examples,
    }


def deep_inspect_matrix_flags() -> List[Dict[str, Any]]:
    w1_path = RES_DIR / "wave1_matrix_forensics.json"
    if not w1_path.exists():
        return []
    w1 = json.loads(w1_path.read_text(encoding="utf-8"))
    deep_reports: List[Dict[str, Any]] = []

    for m in w1.get("matrix_audits", []):
        flags = m.get("flags", [])
        if not flags:
            continue
        non_date_flags = [f for f in flags if not f.startswith("EXCEL_DATE_GENES")]
        rec: Dict[str, Any] = {
            "gse": m["gse"],
            "filename": m["filename"],
            "flags": flags,
            "non_date_flags": non_date_flags,
            "scale_info": m.get("scale_info", {}),
            "geo_organisms": m.get("geo_organisms", {}),
            "geo_data_processing": m.get("geo_data_processing", []),
            "papers": m.get("papers", []),
            "sample_cols": m.get("load_meta", {}).get("sample_cols", [])[:30],
            "excel_date_genes": m.get("excel_date_genes", {}),
            "xlsx_audit": m.get("xlsx_audit"),
            "sex_audit": m.get("sex_audit"),
        }

        if non_date_flags:
            # Deeply load the actual file on disk to inspect every flagged column pair & raw values!
            p = Path(m["local_path"])
            pa = m.get("pairwise_audit", {})
            rec["pairwise_details"] = {
                "exact_duplicate_pairs": pa.get("exact_duplicate_pairs", []),
                "linear_offset_pairs": pa.get("linear_offset_pairs", []),
                "near_duplicate_pairs": pa.get("near_duplicate_pairs", []),
                "jitter_candidates": pa.get("jitter_candidates", []),
            }
            if p.exists():
                try:
                    # Re-load via pandas for raw spot-check
                    low = p.name.lower()
                    if low.endswith(".xlsx"):
                        sh = m.get("load_meta", {}).get("selected_sheet", 0)
                        df = pd.read_excel(p, sheet_name=sh, nrows=30000, engine="openpyxl")
                    else:
                        sep = "," if (low.endswith(".csv") or low.endswith(".csv.gz")) else "\t"
                        df = pd.read_csv(p, sep=sep, low_memory=False, nrows=65000, on_bad_lines="skip")
                    rec["raw_head_cols"] = [str(c) for c in df.columns[:20]]
                    rec["raw_first_5_rows"] = df.head(5).astype(str).to_dict(orient="records")

                    # For any near_dup / exact_dup / linear / jitter pair, compute detailed distribution stats!
                    pair_checks = []
                    all_flagged_pairs = (
                        pa.get("exact_duplicate_pairs", [])
                        + pa.get("linear_offset_pairs", [])
                        + pa.get("near_duplicate_pairs", [])
                        + pa.get("jitter_candidates", [])
                    )
                    for pr in all_flagged_pairs[:10]:
                        ci, cj = pr["col_i"], pr["col_j"]
                        if ci in df.columns and cj in df.columns:
                            a = pd.to_numeric(df[ci], errors="coerce").to_numpy(dtype=np.float64)
                            b = pd.to_numeric(df[cj], errors="coerce").to_numpy(dtype=np.float64)
                            ok = np.isfinite(a) & np.isfinite(b)
                            a, b = a[ok], b[ok]
                            nz = (a > 0) & (b > 0)
                            hi = (a > 10) & (b > 10)
                            rho_all = float(stats.spearmanr(a, b).statistic) if a.size > 10 else None
                            rho_nz = float(stats.spearmanr(a[nz], b[nz]).statistic) if np.sum(nz) > 10 else None
                            # Exclude top 5 highest genes to test if Pearson r_raw was outlier-driven!
                            if a.size > 50:
                                order = np.argsort(a + b)[:-10]
                                r_no_top10 = float(np.corrcoef(a[order], b[order])[0, 1])
                            else:
                                r_no_top10 = None
                            l2r = np.log2(b[hi] / a[hi]) if np.sum(hi) >= 100 else np.array([])
                            diff_hi = (b[hi] - a[hi]) if np.sum(hi) >= 100 else np.array([])
                            exact_eq_hi = float(np.mean(np.abs(b[hi] - a[hi]) < 1e-6)) if np.sum(hi) >= 100 else None
                            pair_checks.append(
                                {
                                    "col_i": ci,
                                    "col_j": cj,
                                    "n_valid": int(a.size),
                                    "n_both_pos": int(np.sum(nz)),
                                    "n_both_gt10": int(np.sum(hi)),
                                    "spearman_all": round(rho_all, 6) if rho_all is not None else None,
                                    "spearman_pos": round(rho_nz, 6) if rho_nz is not None else None,
                                    "pearson_no_top10_genes": round(r_no_top10, 6) if r_no_top10 is not None else None,
                                    "exact_equal_frac_gt10": round(exact_eq_hi, 5) if exact_eq_hi is not None else None,
                                    "l2r_median": round(float(np.median(l2r)), 5) if l2r.size else None,
                                    "l2r_iqr": round(float(np.percentile(l2r, 75) - np.percentile(l2r, 25)), 5) if l2r.size else None,
                                    "l2r_kurtosis": round(float(stats.kurtosis(l2r, fisher=True)), 4) if l2r.size else None,
                                    "l2r_p05_p95": [round(float(np.percentile(l2r, 5)), 4), round(float(np.percentile(l2r, 95)), 4)] if l2r.size else None,
                                    "sample_10_pairs_gt10": [
                                        [round(float(x), 4), round(float(y), 4)]
                                        for x, y in zip(a[hi][:10], b[hi][:10])
                                    ] if np.sum(hi) >= 10 else [],
                                }
                            )
                    rec["deep_pair_checks"] = pair_checks
                except Exception as exc:
                    rec["deep_load_error"] = str(exc)
        deep_reports.append(rec)
    return deep_reports


def verify_embargo_papers_full_authors() -> List[Dict[str, Any]]:
    """Fetch full PubMed author/affiliation/grant details and eutils GDS status for the overdue private GSEs."""
    w1g_path = RES_DIR / "wave1_geo_metadata_audit.json"
    if not w1g_path.exists():
        return []
    w1g = json.loads(w1g_path.read_text(encoding="utf-8"))
    verified = []
    for flag in w1g.get("embargo_or_dead_flags", []):
        gse = flag["accession"]
        pmid = flag["papers"][0]["pmid"] if flag.get("papers") else ""
        # Check NCBI eutils GDS search (sanctioned API: returns 0 if private/not public!)
        try:
            r_gds = requests.get(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                params={"db": "gds", "term": f"{gse}[ACCN]", "retmode": "json"},
                headers=HEADERS,
                timeout=20,
            )
            gds_count = r_gds.json().get("esearchresult", {}).get("count", "?")
        except Exception as e:
            gds_count = f"err:{e}"

        # Check full PubMed record for exact author list & affiliations
        authors = []
        grants = []
        abstract = ""
        if pmid:
            try:
                from xml.etree import ElementTree as ET
                r_pm = requests.get(
                    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                    params={"db": "pubmed", "id": pmid, "retmode": "xml"},
                    headers=HEADERS,
                    timeout=20,
                )
                root = ET.fromstring(r_pm.content)
                for au in root.findall(".//AuthorList/Author"):
                    ln = "".join(au.find("LastName").itertext()) if au.find("LastName") is not None else ""
                    fn = "".join(au.find("ForeName").itertext()) if au.find("ForeName") is not None else ""
                    affs = [" ".join("".join(a.itertext()).split()) for a in au.findall("AffiliationInfo/Affiliation")]
                    authors.append({"name": f"{fn} {ln}".strip(), "affiliations": affs})
                for g in root.findall(".//GrantList/Grant"):
                    gid = "".join(g.find("GrantID").itertext()) if g.find("GrantID") is not None else ""
                    ag = "".join(g.find("Agency").itertext()) if g.find("Agency") is not None else ""
                    grants.append({"id": gid, "agency": ag})
                abstract = " ".join("".join(ab.itertext()).strip() for ab in root.findall(".//Abstract/AbstractText"))
            except Exception:
                pass
        verified.append(
            {
                **flag,
                "eutils_gds_public_count": gds_count,
                "full_authors": authors,
                "all_grants": grants,
                "abstract": abstract[:1200],
            }
        )
    return verified


def main() -> None:
    out = {
        "shared_sra_reads_check": verify_shared_sra_reads(),
        "embargo_verified": verify_embargo_papers_full_authors(),
        "matrix_flagged_deep_checks": deep_inspect_matrix_flags(),
    }
    out_path = RES_DIR / "stage4_deep_verification.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved deep verification to {out_path}", flush=True)
    print("\n=== SHARED SRA READS CHECK ===")
    print(json.dumps(out["shared_sra_reads_check"], indent=2, ensure_ascii=False))
    print(f"\n=== MATRIX FLAGS VERIFIED: {len(out['matrix_flagged_deep_checks'])} ===")
    for item in out["matrix_flagged_deep_checks"]:
        if item["non_date_flags"]:
            print(f"  * {item['gse']} | {item['filename']} | {item['flags']}")
            for pc in item.get("deep_pair_checks", []):
                print(
                    f"      pair {pc['col_i']} vs {pc['col_j']}: spearman_pos={pc['spearman_pos']} "
                    f"pearson_no_top10={pc['pearson_no_top10_genes']} exact_eq_gt10={pc['exact_equal_frac_gt10']} "
                    f"l2r_iqr={pc['l2r_iqr']} l2r_kurt={pc['l2r_kurtosis']}"
                )


if __name__ == "__main__":
    main()
