#!/usr/bin/env python3
"""
Method Wave M19 - Step 3:
Local blastn-short against M10's Human+Mouse RefSeq RNA DB (410,262 transcripts)
with official NCBI HGNC/MGI gene_info alias resolution (457,933 aliases).
Runs strictly with --num_threads 6 on R1.
Outputs:
  - results/blast_summary_m19.json (exact per-region oligo & unit counts)
  - results/blind_candidates_m19.json (STRIPPED of region/country/author/journal/DOI/PMCID for 100% blind adjudication!)
  - results/unblind_key_m19.json (sealed mapping blind_id -> full metadata)
"""
import gzip
import json
import random
import re
import subprocess
import time
from collections import defaultdict
from pathlib import Path

BASE = Path.home() / "audit_M19_global_blast_rct"
M10_DB_DIR = Path.home() / "audit_M10_blast_w7" / "db"
RES_DIR = BASE / "results"
RES_DIR.mkdir(parents=True, exist_ok=True)
OLIGOS_PATH = RES_DIR / "extracted_oligos_m19.jsonl"
BLAST_DB = str(M10_DB_DIR / "hm_refseq_rna")
BLASTN = "/biotools/blast/bin/blastn"

SKIP_ASSAYS = {"ChIP", "bisulfite", "circRNA", "mutagenesis", "cloning", "miRNA", "sgRNA", "genomic_other"}
NC_RE = re.compile(r"^(?:si|sh|sg)?[-_\s]*(?:nc|negative\s*control|non[- ]?target(?:ing)?|scrambl\w*|ctrl|control|nt)$", re.I)
NON_GENE_LABELS = {
    "HUMAN", "MOUSE", "RAT", "FORWARD", "REVERSE", "PRIMER", "PRIMERS", "GENE", "NAME",
    "SYMBOL", "TARGET", "SEQUENCE", "GAPDH-F", "GAPDH-R", "BETA-ACTIN", "B-ACTIN",
    "INTERNAL CONTROL", "HOUSEKEEPING", "REFERENCE", "SHRNA", "SIRNA", "QPCR", "RT-QPCR",
    "GFP", "EGFP", "RFP", "YFP", "LUC", "LUCIFERASE", "LACZ", "CAS9", "MCHERRY", "FLAG",
    "HIS", "GST", "HA", "MYC-TAG", "V5", "M13", "T7", "SP6", "U6", "18S", "28S", "5S",
    "RNU6", "RNU6B", "U6SNRNA", "18SRRNA", "18S RRNA", "ACTB", "B2M", "HPRT",
}


def load_gene_info(gz_path):
    alias_to_off = defaultdict(set)
    officials = set()
    with gzip.open(gz_path, "rt", encoding="utf-8", errors="ignore") as f:
        f.readline()
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 12:
                continue
            sym = parts[2].strip().upper()
            syns = parts[4].strip()
            sym_hgnc = parts[10].strip().upper()
            if not sym or sym == "-":
                continue
            officials.add(sym)
            alias_to_off[sym].add(sym)
            if sym_hgnc and sym_hgnc != "-":
                alias_to_off[sym_hgnc].add(sym)
            if syns and syns != "-":
                for s in syns.split("|"):
                    su = s.strip().upper()
                    if su and su != "-":
                        alias_to_off[su].add(sym)
            nosym = re.sub(r"[-_\s]", "", sym)
            if nosym and nosym != sym:
                alias_to_off[nosym].add(sym)
    return alias_to_off, officials


def normalize_gene_label(raw):
    if not raw:
        return "", False
    s = raw.strip()
    if NC_RE.match(s) or re.search(r"\b(negative\s*control|non[- ]?target|scrambl\w*|sh[-_]?nc|si[-_]?nc|sh[-_]?ctrl|si[-_]?ctrl)\b", s, re.I):
        return s, True
    s = re.sub(r"\([^)]*\)", "", s).strip()
    s = re.sub(r"^(?:human|mouse|murine|rat|qpcr|rt[- ]?qpcr)\s*[:\-_]?\s*", "", s, flags=re.I)
    s = re.sub(r"^(?:si|sh|sg|hsa|mmu|rno)[-_]\s*", "", s, flags=re.I)
    s = re.sub(r"^(?:si|sh|sg)(?=[A-Z][A-Za-z0-9]{1,})", "", s)
    s = re.sub(r"^(?:h|m|r)[-_](?=[A-Za-z0-9]{2,})", "", s)
    s = re.sub(r"^(?:h|m)(?=[A-Z]{2,}[A-Za-z0-9\-]*$)", "", s)
    s = re.sub(r"[-_\s]+(?:forward|reverse|fwd|rev|sense|antisense|primer|qpcr|f|r|seq\d*|set\d*)$", "", s, flags=re.I)
    s = re.sub(r"[-_#\s]*(?:\d{1}|1|2|3|4|5)$", lambda m: m.group(0) if len(s) <= 4 else "", s)
    s = s.strip(" -_:;,.#*†‡")
    s = s.replace("β-", "B").replace("β", "B").replace("α-", "A").replace("α", "A").replace("γ-", "G").replace("κ", "K")
    return s.upper(), False


def resolve_gene_officials(gene_norm, alias_h, alias_m):
    if not gene_norm or len(gene_norm) < 2:
        return set(), set()
    gn_nodash = re.sub(r"[-_\s]", "", gene_norm)
    oh = set(alias_h.get(gene_norm, set())) | set(alias_h.get(gn_nodash, set()))
    om = set(alias_m.get(gene_norm, set())) | set(alias_m.get(gn_nodash, set()))
    return oh, om


def parse_refseq_title(stitle):
    sp = "unknown"
    if "Homo sapiens" in stitle:
        sp = "human"
    elif "Mus musculus" in stitle:
        sp = "mouse"
    m = re.search(r"\(([A-Za-z0-9\-_\.]+)\)\s*(?:,|$)", stitle)
    gene = m.group(1).upper() if m else ""
    if not gene:
        m2 = re.search(r"\(([A-Za-z0-9\-_\.]+)\)", stitle)
        if m2:
            gene = m2.group(1).upper()
    return sp, gene


def run_blast_short(unique_seqs, out_tsv, threads=6):
    fa_path = RES_DIR / "queries_m19.fna"
    seq_to_id = {}
    with open(fa_path, "w", encoding="utf-8") as f:
        for idx, seq in enumerate(sorted(unique_seqs)):
            qid = f"Q{idx:06d}"
            seq_to_id[seq] = qid
            f.write(f">{qid}\n{seq}\n")
    print(f"Running blastn-short on {len(unique_seqs)} unique oligos (--num_threads {threads})...", flush=True)
    t0 = time.time()
    cmd = [
        BLASTN, "-task", "blastn-short", "-db", BLAST_DB,
        "-query", str(fa_path), "-out", str(out_tsv),
        "-num_threads", str(threads), "-word_size", "7",
        "-evalue", "1000", "-max_target_seqs", "40",
        "-dust", "no", "-soft_masking", "false",
        "-outfmt", "6 qseqid sacc sstrand qlen length nident mismatch qstart qend sstart send stitle",
    ]
    subprocess.run(cmd, check=True)
    print(f"BLAST finished in {time.time()-t0:.1f}s -> {out_tsv}", flush=True)
    return seq_to_id


def load_blast_hits(out_tsv):
    hits = defaultdict(list)
    with open(out_tsv, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 12:
                continue
            qid, sacc, sstrand = parts[0], parts[1], parts[2]
            qlen = int(parts[3])
            nident = int(parts[5])
            mm_total = qlen - nident
            if mm_total > 5:
                continue
            stitle = parts[11]
            sp, gene = parse_refseq_title(stitle)
            if not gene:
                continue
            hits[qid].append({
                "sacc": sacc, "sstrand": sstrand, "qlen": qlen,
                "nident": nident, "mm": mm_total, "species": sp,
                "gene": gene,
                "is_curated": sacc.startswith(("NM_", "NR_")),
                "is_coding": sacc.startswith(("NM_", "XM_")),
                "stitle": stitle[:140],
            })
    for qid in hits:
        hits[qid].sort(key=lambda h: (h["mm"], 0 if h["is_curated"] else 1, 0 if h["is_coding"] else 1))
    return hits


def best_hit_for_gene_set(hit_list, gene_set, sp_filter=None):
    best = None
    for h in hit_list:
        if sp_filter and h["species"] != sp_filter:
            continue
        if h["gene"] in gene_set:
            if best is None or h["mm"] < best["mm"]:
                best = h
    return best


def same_gene_family(g1, g2):
    if not g1 or not g2:
        return False
    a, b = g1.upper(), g2.upper()
    if a == b:
        return True
    ra = re.sub(r"[\-\d]+$", "", a)
    rb = re.sub(r"[\-\d]+$", "", b)
    if len(ra) >= 3 and ra == rb:
        return True
    if a.startswith(b) or b.startswith(a):
        return True
    for fam in ("HLA", "HIST", "KRT", "CYP", "UGT", "ZNF", "PCDH", "COL", "MMP", "HOX", "SOX", "CXCL", "CCL", "IL", "TNF", "S100", "HSP", "TUB", "ACT", "MYH", "ATP", "SLC", "RPL", "RPS"):
        if a.startswith(fam) and b.startswith(fam):
            return True
    return False


def main():
    print("Loading NCBI gene_info (Human + Mouse) from M10 DB...", flush=True)
    alias_h, off_h = load_gene_info(M10_DB_DIR / "Homo_sapiens.gene_info.gz")
    alias_m, off_m = load_gene_info(M10_DB_DIR / "Mus_musculus.gene_info.gz")
    print(f"  Human officials={len(off_h)}, aliases={len(alias_h)}; Mouse officials={len(off_m)}, aliases={len(alias_m)}", flush=True)

    records = [json.loads(line) for line in open(OLIGOS_PATH, encoding="utf-8")]
    testable = [r for r in records if r["assay_type"] not in SKIP_ASSAYS]
    unique_seqs = {r[k] for r in testable for k in ("fwd_seq", "rev_seq", "target_seq") if r.get(k)}

    blast_tsv = RES_DIR / "blast_hm_refseq_m19.tsv"
    if not blast_tsv.exists() or blast_tsv.stat().st_size == 0:
        seq_to_id = run_blast_short(unique_seqs, blast_tsv, threads=6)
    else:
        seq_to_id = {s: f"Q{idx:06d}" for idx, s in enumerate(sorted(unique_seqs))}
    hits = load_blast_hits(blast_tsv)
    print(f"Parsed BLAST hits for {len(hits)}/{len(unique_seqs)} unique oligos.", flush=True)

    raw_candidates = []
    oligos_by_region = defaultdict(int)
    units_by_region = defaultdict(int)
    for r in testable:
        reg = r["region"]
        units_by_region[reg] += 1
        f_seq, r_seq, t_seq = r.get("fwd_seq", ""), r.get("rev_seq", ""), r.get("target_seq", "")
        oligos_by_region[reg] += (1 if f_seq else 0) + (1 if r_seq else 0) + (1 if t_seq else 0)

        gene_norm, is_nc = normalize_gene_label(r["gene_raw"])
        if gene_norm in NON_GENE_LABELS and not (f_seq and r_seq and f_seq == r_seq):
            continue

        # 1. SAME_STRAND_IDENTICAL_FR
        if f_seq and r_seq and f_seq == r_seq and r["assay_type"] == "qPCR":
            raw_candidates.append({**r, "defect_type": "SAME_STRAND_IDENTICAL_FR", "confidence": "HIGH",
                                   "evidence": f"F == R verbatim identical sequence ({len(f_seq)} nt): {f_seq}", "gene_norm": gene_norm})
            continue

        # 2. NC_SCRAMBLE_HIJACK
        if is_nc:
            probe_seq = t_seq or f_seq or r_seq
            if not probe_seq:
                continue
            qh = hits.get(seq_to_id.get(probe_seq, ""), [])
            exact_coding = [h for h in qh if h["mm"] == 0 and h["is_curated"] and h["is_coding"]]
            if exact_coding:
                top = exact_coding[0]
                raw_candidates.append({**r, "defect_type": "NC_SCRAMBLE_HIJACK", "confidence": "CHECK_NT",
                                       "evidence": f"Claimed NC '{r['gene_raw']}' 0-mm exact match to curated mRNA {top['species']} {top['gene']} ({top['sacc']})",
                                       "target_hit": top, "gene_norm": gene_norm})
            continue

        oh, om = resolve_gene_officials(gene_norm, alias_h, alias_m)
        expanded_off = oh | om
        if not expanded_off:
            continue

        def eval_oligo(seq):
            if not seq:
                return None, None, (None, None, [])
            qh = hits.get(seq_to_id.get(seq, ""), [])
            return (qh[0] if qh else None), best_hit_for_gene_set(qh, expanded_off), (
                best_hit_for_gene_set(qh, expanded_off, "human"),
                best_hit_for_gene_set(qh, expanded_off, "mouse"),
                qh,
            )

        if f_seq and r_seq and r["assay_type"] == "qPCR":
            f_any, f_cl, (f_h, f_m, f_all) = eval_oligo(f_seq)
            r_any, r_cl, (r_h, r_m, r_all) = eval_oligo(r_seq)

            # 3. SAME_STRAND_PAIR
            f_by_acc = {h["sacc"]: h["sstrand"] for h in f_all if h["mm"] <= 1 and h["gene"] in expanded_off}
            r_by_acc = {h["sacc"]: h["sstrand"] for h in r_all if h["mm"] <= 1 and h["gene"] in expanded_off}
            shared_accs = set(f_by_acc.keys()) & set(r_by_acc.keys())
            if shared_accs and not any(f_by_acc[a] != r_by_acc[a] for a in shared_accs):
                a0 = sorted(shared_accs)[0]
                raw_candidates.append({**r, "defect_type": "SAME_STRAND_PAIR", "confidence": "HIGH",
                                       "evidence": f"Both F & R align ({f_by_acc[a0]}/{r_by_acc[a0]}) on SAME strand of {a0} ({gene_norm})",
                                       "gene_norm": gene_norm, "f_hit": f_any, "r_hit": r_any})
                continue

            # 4. WRONG_TARGET_GENE_BOTH_FR / SPLIT
            f_wrong = f_any and f_any["mm"] <= 1 and f_any["is_coding"] and (f_cl is None or f_cl["mm"] >= 5) and not any(same_gene_family(f_any["gene"], cg) for cg in expanded_off)
            r_wrong = r_any and r_any["mm"] <= 1 and r_any["is_coding"] and (r_cl is None or r_cl["mm"] >= 5) and not any(same_gene_family(r_any["gene"], cg) for cg in expanded_off)
            if f_wrong and r_wrong:
                dt = "WRONG_TARGET_GENE_BOTH_FR" if f_any["gene"] == r_any["gene"] else "WRONG_TARGET_GENE_SPLIT"
                raw_candidates.append({**r, "defect_type": dt, "confidence": "HIGH" if f_any["gene"] == r_any["gene"] else "CHECK_NT",
                                       "evidence": f"F->{f_any['species']} {f_any['gene']} ({f_any['sacc']}, mm={f_any['mm']}), R->{r_any['species']} {r_any['gene']} ({r_any['sacc']}, mm={r_any['mm']}); >=5mm/no-hit to claimed {gene_norm}",
                                       "gene_norm": gene_norm, "f_hit": f_any, "r_hit": r_any})
                continue

            # 5. CROSS_SPECIES_SWAP
            decl_sp = r.get("species", "unknown")
            if decl_sp == "human" and (f_m and f_m["mm"] == 0 and (f_h is None or f_h["mm"] >= 5)) and (r_m and r_m["mm"] == 0 and (r_h is None or r_h["mm"] >= 5)):
                raw_candidates.append({**r, "defect_type": "CROSS_SPECIES_SWAP", "confidence": "HIGH",
                                       "evidence": f"Declared HUMAN {gene_norm}, BOTH F & R are 0-mm MOUSE {f_m['gene']} ({f_m['sacc']}) with >=5mm to human",
                                       "gene_norm": gene_norm, "f_hit": f_m, "r_hit": r_m})
                continue
            elif decl_sp == "mouse" and (f_h and f_h["mm"] == 0 and (f_m is None or f_m["mm"] >= 5)) and (r_h and r_h["mm"] == 0 and (r_m is None or r_m["mm"] >= 5)):
                raw_candidates.append({**r, "defect_type": "CROSS_SPECIES_SWAP", "confidence": "HIGH",
                                       "evidence": f"Declared MOUSE {gene_norm}, BOTH F & R are 0-mm HUMAN {f_h['gene']} ({f_h['sacc']}) with >=5mm to mouse",
                                       "gene_norm": gene_norm, "f_hit": f_h, "r_hit": r_h})
                continue

            # 6. NON_BINDING_CANDIDATE
            if (f_any is None or f_any["mm"] >= 5) and (r_any is None or r_any["mm"] >= 5):
                raw_candidates.append({**r, "defect_type": "NON_BINDING_CANDIDATE", "confidence": "CHECK_NT",
                                       "evidence": f"Both F & R fail to align to ANY Human/Mouse RefSeq RNA within <=4mm for {gene_norm}",
                                       "gene_norm": gene_norm})
                continue

        elif t_seq and r["assay_type"] in ("shRNA", "siRNA"):
            t_any, t_cl, (t_h, t_m, _) = eval_oligo(t_seq)
            if t_any and t_any["mm"] == 0 and t_any["is_curated"] and t_any["is_coding"]:
                if (t_cl is None or t_cl["mm"] >= 5) and not any(same_gene_family(t_any["gene"], cg) for cg in expanded_off):
                    raw_candidates.append({**r, "defect_type": "WRONG_TARGET_GENE_RNAI", "confidence": "HIGH",
                                           "evidence": f"{r['assay_type']} for {gene_norm} is 0-mm exact match to unrelated curated mRNA {t_any['species']} {t_any['gene']} ({t_any['sacc']}); >=5mm/no-hit to {gene_norm}",
                                           "gene_norm": gene_norm, "t_hit": t_any})
                    continue
            decl_sp = r.get("species", "unknown")
            if decl_sp == "human" and t_m and t_m["mm"] == 0 and (t_h is None or t_h["mm"] >= 5):
                raw_candidates.append({**r, "defect_type": "CROSS_SPECIES_SWAP_RNAI", "confidence": "CHECK_NT",
                                       "evidence": f"Declared HUMAN {r['assay_type']} {gene_norm}, 0-mm MOUSE {t_m['gene']} ({t_m['sacc']}) with >=5mm to human",
                                       "gene_norm": gene_norm, "t_hit": t_m})
            elif decl_sp == "mouse" and t_h and t_h["mm"] == 0 and (t_m is None or t_m["mm"] >= 5):
                raw_candidates.append({**r, "defect_type": "CROSS_SPECIES_SWAP_RNAI", "confidence": "CHECK_NT",
                                       "evidence": f"Declared MOUSE {r['assay_type']} {gene_norm}, 0-mm HUMAN {t_h['gene']} ({t_h['sacc']}) with >=5mm to mouse",
                                       "gene_norm": gene_norm, "t_hit": t_h})

    # SHUFFLE & BLIND ALL CANDIDATES (strip region, country, author, journal, doi, pmid, pmcid!)
    rng = random.Random(9919)
    rng.shuffle(raw_candidates)
    blind_list = []
    unblind_key = {}
    for i, c in enumerate(raw_candidates, 1):
        bid = f"M19-B{i:04d}"
        blind_list.append({
            "blind_id": bid,
            "defect_type": c["defect_type"],
            "confidence": c["confidence"],
            "assay_type": c["assay_type"],
            "species": c["species"],
            "paper_species": c.get("paper_species", "unknown"),
            "gene_raw": c["gene_raw"],
            "gene_norm": c["gene_norm"],
            "fwd_seq": c.get("fwd_seq", ""),
            "rev_seq": c.get("rev_seq", ""),
            "target_seq": c.get("target_seq", ""),
            "source_channel": c["source_channel"],
            "caption": c.get("caption", ""),
            "evidence": c["evidence"],
            "f_hit": c.get("f_hit"),
            "r_hit": c.get("r_hit"),
            "t_hit": c.get("t_hit"),
            "target_hit": c.get("target_hit"),
        })
        unblind_key[bid] = {
            "pmcid": c["pmcid"], "pmid": c.get("pmid", ""), "doi": c.get("doi", ""),
            "year": c.get("year", ""), "journal": c.get("journal", ""),
            "region": c["region"], "country": c.get("country", ""),
            "last_author": c.get("last_author", ""),
        }

    (RES_DIR / "blind_candidates_m19.json").write_text(json.dumps(blind_list, indent=2, ensure_ascii=False), encoding="utf-8")
    (RES_DIR / "unblind_key_m19.json").write_text(json.dumps(unblind_key, indent=2, ensure_ascii=False), encoding="utf-8")

    by_type = defaultdict(int)
    for c in raw_candidates:
        by_type[c["defect_type"]] += 1
    summary = {
        "testable_units_total": len(testable),
        "testable_units_by_region": dict(units_by_region),
        "unique_oligos_blasted": len(unique_seqs),
        "total_oligo_instances_by_region": dict(oligos_by_region),
        "total_blind_candidates": len(blind_list),
        "candidates_by_type": dict(sorted(by_type.items(), key=lambda x: -x[1])),
    }
    (RES_DIR / "blast_summary_m19.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("\nBLIND BLAST TRIAGE DONE:", json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
