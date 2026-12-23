#!/usr/bin/env python3
"""Strict 0% FP triage & raw-context dump for ALL candidates in a BLAST results dir."""
import gzip
import json
import re
import sys
import urllib.request
from pathlib import Path

DB_DIR = Path.home() / "audit_M10_blast_w7" / "db"


def norm_sym(s):
    return re.sub(r"[^A-Z0-9]", "", (s or "").upper())


def load_aliases(path):
    sym_to_ids = {}
    with gzip.open(path, "rt", encoding="utf-8", errors="ignore") as f:
        f.readline()
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 5:
                continue
            gid, sym, syns = parts[1], parts[2], parts[4]
            if sym and sym != "-":
                sym_to_ids.setdefault(norm_sym(sym), set()).add(gid)
            if syns and syns != "-":
                for al in syns.split("|"):
                    al = al.strip()
                    if al:
                        sym_to_ids.setdefault(norm_sym(al), set()).add(gid)
    return sym_to_ids


def clean_declared(gene_raw):
    g = (gene_raw or "").strip()
    g = re.sub(r"^(?:human|mouse|hsa|mmu|si|sh|sg|aso|q?pcr)[-\s_]*", "", g, flags=re.I)
    g = re.sub(r"[-\s_]*(?:#\d+|\(\w+\)|[FR]|forward|reverse|fwd|rev|sense|antisense|-\d+)$", "", g, flags=re.I)
    return g.strip()


def are_same_gene(g1, g2, h_alias, m_alias):
    n1, n2 = norm_sym(g1), norm_sym(g2)
    if not n1 or not n2:
        return False
    if n1 == n2:
        return True
    c1 = norm_sym(clean_declared(g1))
    if c1 == n2:
        return True
    for tbl in (h_alias, m_alias):
        for k1 in (n1, c1):
            ids1, ids2 = tbl.get(k1, set()), tbl.get(n2, set())
            if ids1 and ids2 and (ids1 & ids2):
                return True
    return False


def pubmed_status(pmids):
    pmids = [str(p) for p in sorted(set(pmids)) if p and str(p).isdigit()]
    if not pmids:
        return {}
    out = {}
    for i in range(0, len(pmids), 50):
        chunk = ",".join(pmids[i : i + 50])
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={chunk}&retmode=json"
        try:
            raw = urllib.request.urlopen(url, timeout=20).read()
            j = json.loads(raw.decode("utf-8", errors="ignore"))["result"]
            for p in pmids[i : i + 50]:
                rec = j.get(p, {})
                pt = rec.get("pubtype", [])
                refs = rec.get("references", [])
                retracted = any("Retracted" in x or "Retraction" in x for x in pt) or any(
                    r.get("reftype", "").lower() in ("retraction in", "retracted in") for r in refs
                )
                erratum = any(r.get("reftype", "").lower() in ("erratum in", "corrigendum in", "update in", "expression of concern in") for r in refs)
                out[p] = {"pubtype": pt, "retracted": retracted, "erratum": erratum}
        except Exception as e:
            print(f"PubMed esummary err: {e}", flush=True)
    return out


def main():
    base = Path(sys.argv[1])
    tag = sys.argv[2]
    cands_path = base / "results" / f"candidates_{tag}.json"
    manifest_name = sys.argv[3] if len(sys.argv) > 3 else f"manifest_{tag}.json"
    manifest = {m["pmcid"]: m for m in json.loads((base / manifest_name).read_text(encoding="utf-8"))}

    h_alias = load_aliases(DB_DIR / "Homo_sapiens.gene_info.gz")
    m_alias = load_aliases(DB_DIR / "Mus_musculus.gene_info.gz")
    cands = json.loads(cands_path.read_text(encoding="utf-8"))
    print(f"=== Triaging {len(cands)} candidates from {cands_path} ===", flush=True)

    pm_stat = pubmed_status([manifest.get(c["pmcid"], {}).get("pmid", "") for c in cands])

    survivors = []
    rejected = []
    for idx, c in enumerate(cands, 1):
        pmc = c["pmcid"]
        m = manifest.get(pmc, {})
        pmid = str(m.get("pmid", ""))
        dt = c.get("defect_type", "")
        g_raw = c.get("gene_raw", "")
        fh = c.get("f_hit") or {}
        rh = c.get("r_hit") or {}
        f_gene = fh.get("gene", "") if isinstance(fh, dict) else ""
        r_gene = rh.get("gene", "") if isinstance(rh, dict) else ""
        f_sp = fh.get("species", "") if isinstance(fh, dict) else ""
        r_sp = rh.get("species", "") if isinstance(rh, dict) else ""
        ev = c.get("evidence", "")
        m_ev = re.search(r"0-mm\s+(?:HUMAN|MOUSE)\s+([A-Za-z0-9\-]+)", ev)
        ev_gene = m_ev.group(1) if m_ev else ""

        status = "KEEP_CHECK"
        reason = ""
        if dt == "SAME_STRAND_IDENTICAL_FR":
            if c.get("fwd_seq") and c.get("rev_seq") and c["fwd_seq"].strip().upper() == c["rev_seq"].strip().upper():
                status = "STRONG_L1_CAND"
                reason = "verbatim F==R"
            else:
                status = "REJECT"
                reason = "not identical"
        elif dt == "NC_SCRAMBLE_HIJACK":
            status = "STRONG_L1_CAND"
            reason = "NC_SCRAMBLE_HIJACK"
        elif dt in ("WRONG_TARGET_GENE_BOTH_FR", "WRONG_TARGET_GENE_SPLIT", "WRONG_TARGET_GENE_RNAI"):
            hit_genes = [x for x in (f_gene, r_gene, ev_gene) if x]
            if hit_genes and any(are_same_gene(g_raw, hg, h_alias, m_alias) for hg in hit_genes):
                status = "REJECT"
                reason = f"HGNC/MGI alias match ({g_raw} == {hit_genes})"
            else:
                status = "STRONG_L1_CAND" if dt in ("WRONG_TARGET_GENE_BOTH_FR", "WRONG_TARGET_GENE_RNAI") else "CHECK_L2"
                reason = f"non-alias gene mismatch ({g_raw} -> {hit_genes})"
        elif dt in ("CROSS_SPECIES_SWAP", "CROSS_SPECIES_SWAP_RNAI"):
            status = "CHECK_SPECIES"
            reason = f"label_sp={c.get('species_label','')} vs hit={f_sp}/{r_sp}"

        rec = {
            "idx": idx,
            "status": status,
            "reason": reason,
            "defect_type": dt,
            "pmcid": pmc,
            "pmid": pmid,
            "doi": m.get("doi", ""),
            "year": m.get("year", ""),
            "journal": m.get("journal", ""),
            "author_role": m.get("author_role", ""),
            "pi": m.get("corresponding_author", ""),
            "inst": m.get("institution", "")[:120],
            "retracted": pm_stat.get(pmid, {}).get("retracted", None),
            "erratum": pm_stat.get(pmid, {}).get("erratum", None),
            "source_channel": c.get("source_channel", ""),
            "source_ref": c.get("source_ref", ""),
            "assay": c.get("assay", ""),
            "gene_raw": g_raw,
            "species_label": c.get("species_label", ""),
            "fwd_seq": c.get("fwd_seq", ""),
            "rev_seq": c.get("rev_seq", ""),
            "target_seq": c.get("target_seq", ""),
            "f_hit": fh,
            "r_hit": rh,
            "evidence": ev,
        }
        if status == "REJECT":
            rejected.append(rec)
        else:
            survivors.append(rec)

    out_path = base / "results" / f"triage_{tag}.json"
    out_path.write_text(json.dumps({"survivors": survivors, "rejected": rejected}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Survivors: {len(survivors)}, Rejected (alias/exact): {len(rejected)}", flush=True)
    for r in survivors:
        if r["status"] in ("STRONG_L1_CAND", "CHECK_L2"):
            print(f"\n[{r['status']}] {r['defect_type']} | {r['pmcid']} (PMID {r['pmid']}, {r['year']}, {r['journal']}, role={r['author_role']}, ret={r['retracted']}, err={r['erratum']})")
            print(f"  src={r['source_channel']} {r['source_ref']} | gene={r['gene_raw']} | sp_lbl={r['species_label']}")
            print(f"  F={r['fwd_seq']} | R={r['rev_seq']} | T={r['target_seq']}")
            print(f"  ev={r['evidence'][:220]}")
    print(f"\n--- Cross-species candidates ({sum(1 for r in survivors if r['status']=='CHECK_SPECIES')}) ---")
    for r in survivors:
        if r["status"] == "CHECK_SPECIES":
            print(f"  [SP] {r['pmcid']} ({r['year']} {r['journal']} role={r['author_role']} ret={r['retracted']}) | {r['gene_raw']} sp_lbl={r['species_label']} | src={r['source_channel']} {r['source_ref']} | {r['evidence'][:140]}")


if __name__ == "__main__":
    main()
