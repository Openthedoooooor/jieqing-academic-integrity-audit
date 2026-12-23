#!/usr/bin/env python3
"""
M10 Step 4: Local blastn-short against Human+Mouse RefSeq RNA DB
with official NCBI HGNC/MGI gene_info alias resolution and strict 0% FP gates.
"""
import gzip
import json
import os
import re
import subprocess
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

BASE = Path.home() / "audit_M10_blast_w7"
DB_DIR = BASE / "db"
RES_DIR = BASE / "results"
OLIGOS_PATH = RES_DIR / "extracted_oligos_m10.jsonl"
BLAST_DB = str(DB_DIR / "hm_refseq_rna")
BLASTN = "/biotools/blast/bin/blastn"

SKIP_ASSAYS = {"ChIP", "bisulfite", "circRNA", "mutagenesis", "cloning", "miRNA", "sgRNA", "genomic_other"}
NC_RE = re.compile(r"^(?:si|sh|sg)?[-_\s]*(?:nc|negative\s*control|non[- ]?target(?:ing)?|scrambl\w*|ctrl|control|nt)$", re.I)
NON_GENE_LABELS = {
    "HUMAN", "MOUSE", "RAT", "FORWARD", "REVERSE", "PRIMER", "PRIMERS", "GENE", "NAME",
    "SYMBOL", "TARGET", "SEQUENCE", "GAPDH-F", "GAPDH-R", "BETA-ACTIN", "B-ACTIN",
    "INTERNAL CONTROL", "HOUSEKEEPING", "REFERENCE", "SHRNA", "SIRNA", "QPCR", "RT-QPCR",
    "GFP", "EGFP", "RFP", "YFP", "LUC", "LUCIFERASE", "LACZ", "CAS9", "MCHERRY", "FLAG",
    "HIS", "GST", "HA", "MYC-TAG", "V5", "M13", "T7", "SP6", "U6", "18S", "28S", "5S",
    "RNU6", "RNU6B", "U6SNRNA", "18SRRNA", "18S RRNA",
}


def load_gene_info(gz_path):
    """
    Returns:
      alias_to_officials: dict[UPPER_ALIAS, set[UPPER_OFFICIAL_SYMBOL]]
      official_set: set[UPPER_OFFICIAL_SYMBOL]
      symbol_to_type: dict[UPPER_OFFICIAL_SYMBOL, gene_type]
    """
    alias_to_off = defaultdict(set)
    officials = set()
    sym_type = {}
    with gzip.open(gz_path, "rt", encoding="utf-8", errors="ignore") as f:
        header = f.readline()
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 12:
                continue
            sym = parts[2].strip().upper()
            syns = parts[4].strip()
            gtype = parts[9].strip()
            sym_hgnc = parts[10].strip().upper()
            if not sym or sym == "-":
                continue
            officials.add(sym)
            alias_to_off[sym].add(sym)
            sym_type[sym] = gtype
            if sym_hgnc and sym_hgnc != "-":
                alias_to_off[sym_hgnc].add(sym)
            if syns and syns != "-":
                for s in syns.split("|"):
                    su = s.strip().upper()
                    if su and su != "-":
                        alias_to_off[su].add(sym)
            # Also add hyphen-stripped alias for e.g. PD-L1 <-> PDL1, IL-6 <-> IL6, TNF-a <-> TNFA
            nosym = re.sub(r"[-_\s]", "", sym)
            if nosym and nosym != sym:
                alias_to_off[nosym].add(sym)
    return alias_to_off, officials, sym_type


def normalize_gene_label(raw):
    """Clean raw table label into candidate gene symbol + flags."""
    if not raw:
        return "", False
    s = raw.strip()
    if NC_RE.match(s) or re.search(r"\b(negative\s*control|non[- ]?target|scrambl\w*|sh[-_]?nc|si[-_]?nc|sh[-_]?ctrl|si[-_]?ctrl)\b", s, re.I):
        return s, True
    # Strip parenthetical notes like "(human)", "(mouse)", "(qPCR)", "(#1)"
    s = re.sub(r"\([^)]*\)", "", s).strip()
    # Strip leading prefixes: h-, m-, r-, si-, sh-, sg-, hsa-, mmu-, qPCR
    s = re.sub(r"^(?:human|mouse|murine|rat|qpcr|rt[- ]?qpcr)\s*[:\-_]?\s*", "", s, flags=re.I)
    s = re.sub(r"^(?:si|sh|sg|hsa|mmu|rno)[-_]\s*", "", s, flags=re.I)
    s = re.sub(r"^(?:si|sh|sg)(?=[A-Z][A-Za-z0-9]{1,})", "", s)
    s = re.sub(r"^(?:h|m|r)[-_](?=[A-Za-z0-9]{2,})", "", s)
    s = re.sub(r"^(?:h|m)(?=[A-Z]{2,}[A-Za-z0-9\-]*$)", "", s)
    # Strip trailing assay/replicate suffixes: -F, -R, _1, #1, -seq1, forward, reverse
    s = re.sub(r"[-_\s]+(?:forward|reverse|fwd|rev|sense|antisense|primer|qpcr|f|r|seq\d*|set\d*)$", "", s, flags=re.I)
    s = re.sub(r"[-_#\s]*(?:\d{1}|1|2|3|4|5)$", lambda m: m.group(0) if len(s) <= 4 else "", s)
    s = s.strip(" -_:;,.#*†‡")
    # Common Greek letters
    s = s.replace("β-", "B").replace("β", "B").replace("α-", "A").replace("α", "A").replace("γ-", "G").replace("κ", "K")
    return s.upper(), False


def resolve_gene_officials(gene_norm, alias_h, alias_m):
    """Return (set_of_human_officials, set_of_mouse_officials)."""
    if not gene_norm or len(gene_norm) < 2:
        return set(), set()
    gn_nodash = re.sub(r"[-_\s]", "", gene_norm)
    oh = set(alias_h.get(gene_norm, set())) | set(alias_h.get(gn_nodash, set()))
    om = set(alias_m.get(gene_norm, set())) | set(alias_m.get(gn_nodash, set()))
    # Cross-species uppercase/titlecase match is already handled since keys are UPPER
    return oh, om


def parse_refseq_title(stitle):
    """
    Extract (species, gene_symbol, is_coding_nm) from RefSeq RNA title.
    Example: 'Homo sapiens tumor protein p53 (TP53), transcript variant 1, mRNA'
    """
    sp = "unknown"
    if "Homo sapiens" in stitle:
        sp = "human"
    elif "Mus musculus" in stitle:
        sp = "mouse"
    # Extract last parenthetical gene symbol before comma
    m = re.search(r"\(([A-Za-z0-9\-_\.]+)\)\s*(?:,|$)", stitle)
    gene = m.group(1).upper() if m else ""
    if not gene:
        m2 = re.search(r"\(([A-Za-z0-9\-_\.]+)\)", stitle)
        if m2:
            gene = m2.group(1).upper()
    return sp, gene


def run_blast_short(unique_seqs, out_tsv, threads=6):
    fa_path = RES_DIR / "queries_m10.fna"
    seq_to_id = {}
    id_to_seq = {}
    with open(fa_path, "w", encoding="utf-8") as f:
        for idx, seq in enumerate(sorted(unique_seqs)):
            qid = f"Q{idx:06d}"
            seq_to_id[seq] = qid
            id_to_seq[qid] = seq
            f.write(f">{qid}\n{seq}\n")

    print(f"Running blastn-short on {len(unique_seqs)} unique oligos (--num_threads {threads})...", flush=True)
    t0 = time.time()
    cmd = [
        BLASTN,
        "-task", "blastn-short",
        "-db", BLAST_DB,
        "-query", str(fa_path),
        "-out", str(out_tsv),
        "-num_threads", str(threads),
        "-word_size", "7",
        "-evalue", "1000",
        "-max_target_seqs", "40",
        "-dust", "no",
        "-soft_masking", "false",
        "-outfmt", "6 qseqid sacc sstrand qlen length nident mismatch qstart qend sstart send stitle",
    ]
    subprocess.run(cmd, check=True)
    print(f"BLAST finished in {time.time()-t0:.1f}s -> {out_tsv}", flush=True)
    return seq_to_id


def load_blast_hits(out_tsv):
    """Returns dict[qid, list[hit_dict]] sorted by best end-to-end mismatch."""
    hits = defaultdict(list)
    with open(out_tsv, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 12:
                continue
            qid, sacc, sstrand = parts[0], parts[1], parts[2]
            qlen = int(parts[3])
            aln_len = int(parts[4])
            nident = int(parts[5])
            mm_total = qlen - nident  # end-to-end mismatches!
            if mm_total > 5:
                continue
            stitle = parts[11]
            sp, gene = parse_refseq_title(stitle)
            if not gene:
                continue
            is_curated = sacc.startswith(("NM_", "NR_"))
            is_coding = sacc.startswith(("NM_", "XM_"))
            hits[qid].append({
                "sacc": sacc,
                "sstrand": sstrand,
                "qlen": qlen,
                "nident": nident,
                "mm": mm_total,
                "species": sp,
                "gene": gene,
                "is_curated": is_curated,
                "is_coding": is_coding,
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
    """Conservative paralog/family guard to keep 0% FP."""
    if not g1 or not g2:
        return False
    a, b = g1.upper(), g2.upper()
    if a == b:
        return True
    # Strip digits/hyphens to check root
    ra = re.sub(r"[\-\d]+$", "", a)
    rb = re.sub(r"[\-\d]+$", "", b)
    if len(ra) >= 3 and ra == rb:
        return True
    if a.startswith(b) or b.startswith(a):
        return True
    # Common big gene families
    for fam in ("HLA", "HIST", "KRT", "CYP", "UGT", "ZNF", "PCDH", "COL", "MMP", "HOX", "SOX", "CXCL", "CCL", "IL", "TNF", "S100", "HSP", "TUB", "ACT", "MYH", "ATP", "SLC", "RPL", "RPS"):
        if a.startswith(fam) and b.startswith(fam):
            return True
    return False


def main():
    print("Loading official NCBI gene_info (Human + Mouse)...", flush=True)
    alias_h, off_h, _ = load_gene_info(DB_DIR / "Homo_sapiens.gene_info.gz")
    alias_m, off_m, _ = load_gene_info(DB_DIR / "Mus_musculus.gene_info.gz")
    print(f"  Human officials={len(off_h)}, aliases={len(alias_h)}; Mouse officials={len(off_m)}, aliases={len(alias_m)}", flush=True)

    records = []
    with open(OLIGOS_PATH, "r", encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
    print(f"Loaded {len(records)} extracted oligo units.", flush=True)

    # Filter to testable assays (skip ChIP, bisulfite, cloning, circRNA, etc.)
    testable = [r for r in records if r["assay_type"] not in SKIP_ASSAYS]
    unique_seqs = set()
    for r in testable:
        for k in ("fwd_seq", "rev_seq", "target_seq"):
            if r.get(k):
                unique_seqs.add(r[k])
    print(f"Testable units: {len(testable)} (skipped {len(records)-len(testable)} special/genomic assays); unique oligos={len(unique_seqs)}", flush=True)

    blast_tsv = RES_DIR / "blast_hm_refseq_m10.tsv"
    if not blast_tsv.exists() or blast_tsv.stat().st_size == 0:
        seq_to_id = run_blast_short(unique_seqs, blast_tsv, threads=6)
    else:
        print(f"Reusing existing BLAST output: {blast_tsv}", flush=True)
        seq_to_id = {s: f"Q{idx:06d}" for idx, s in enumerate(sorted(unique_seqs))}
    hits = load_blast_hits(blast_tsv)
    print(f"Parsed BLAST hits for {len(hits)}/{len(unique_seqs)} oligos.", flush=True)

    candidates = []
    oligos_blasted = 0
    for r in testable:
        f_seq = r.get("fwd_seq", "")
        r_seq = r.get("rev_seq", "")
        t_seq = r.get("target_seq", "")
        oligos_blasted += (1 if f_seq else 0) + (1 if r_seq else 0) + (1 if t_seq else 0)

        gene_norm, is_nc = normalize_gene_label(r["gene_raw"])
        if gene_norm in NON_GENE_LABELS:
            continue

        # 1. SAME_STRAND_IDENTICAL_FR (unamplifiable verbatim F==R)
        if f_seq and r_seq and f_seq == r_seq and r["assay_type"] == "qPCR":
            candidates.append({
                **r,
                "defect_type": "SAME_STRAND_IDENTICAL_FR",
                "confidence": "HIGH",
                "evidence": f"F == R verbatim identical 20+nt sequence: {f_seq}",
                "gene_norm": gene_norm,
            })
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
                candidates.append({
                    **r,
                    "defect_type": "NC_SCRAMBLE_HIJACK",
                    "confidence": "CHECK_NT",
                    "evidence": f"Claimed NC '{r['gene_raw']}' matches 0-mm curated mRNA {top['species']} {top['gene']} ({top['sacc']})",
                    "target_hit": top,
                    "gene_norm": gene_norm,
                })
            continue

        # Resolve claimed gene to official HGNC/MGI symbols
        oh, om = resolve_gene_officials(gene_norm, alias_h, alias_m)
        all_off = oh | om
        if not all_off:
            # Cannot verify gene symbol confidently (might be lncRNA/novel/unparsed label) -> skip to guarantee 0% FP
            continue

        # Also expand official symbols across species by matching uppercased name
        expanded_off = set(all_off)

        # Helper to evaluate a single oligo
        def eval_oligo(seq):
            if not seq:
                return None, None, None
            qh = hits.get(seq_to_id.get(seq, ""), [])
            best_any = qh[0] if qh else None
            best_claim = best_hit_for_gene_set(qh, expanded_off)
            best_claim_h = best_hit_for_gene_set(qh, expanded_off, "human")
            best_claim_m = best_hit_for_gene_set(qh, expanded_off, "mouse")
            return best_any, best_claim, (best_claim_h, best_claim_m, qh)

        if f_seq and r_seq and r["assay_type"] == "qPCR":
            f_any, f_cl, (f_h, f_m, f_all) = eval_oligo(f_seq)
            r_any, r_cl, (r_h, r_m, r_all) = eval_oligo(r_seq)

            # 3. SAME_STRAND_PAIR (+/+ or -/- on SAME transcript, no valid +/- pair)
            f_by_acc = {h["sacc"]: h["sstrand"] for h in f_all if h["mm"] <= 1 and h["gene"] in expanded_off}
            r_by_acc = {h["sacc"]: h["sstrand"] for h in r_all if h["mm"] <= 1 and h["gene"] in expanded_off}
            shared_accs = set(f_by_acc.keys()) & set(r_by_acc.keys())
            if shared_accs:
                has_valid_opp = any(f_by_acc[a] != r_by_acc[a] for a in shared_accs)
                if not has_valid_opp:
                    a0 = sorted(shared_accs)[0]
                    candidates.append({
                        **r,
                        "defect_type": "SAME_STRAND_PAIR",
                        "confidence": "HIGH",
                        "evidence": f"Both F & R align ({f_by_acc[a0]}/{r_by_acc[a0]}) on SAME strand of {a0} ({gene_norm})",
                        "gene_norm": gene_norm,
                        "f_hit": f_any,
                        "r_hit": r_any,
                    })
                    continue

            # 4. WRONG_TARGET_GENE (both F and R hit unrelated gene 0-1mm & >=5mm off claimed!)
            f_wrong = f_any and f_any["mm"] <= 1 and f_any["is_coding"] and (f_cl is None or f_cl["mm"] >= 5) and not any(same_gene_family(f_any["gene"], cg) for cg in expanded_off)
            r_wrong = r_any and r_any["mm"] <= 1 and r_any["is_coding"] and (r_cl is None or r_cl["mm"] >= 5) and not any(same_gene_family(r_any["gene"], cg) for cg in expanded_off)
            if f_wrong and r_wrong:
                # Both F and R point to unrelated gene(s)
                if f_any["gene"] == r_any["gene"]:
                    candidates.append({
                        **r,
                        "defect_type": "WRONG_TARGET_GENE_BOTH_FR",
                        "confidence": "HIGH",
                        "evidence": f"BOTH F & R match unrelated {f_any['species']} {f_any['gene']} ({f_any['sacc']}, mm={f_any['mm']}/{r_any['mm']}); >=5mm/no-hit to claimed {gene_norm}",
                        "gene_norm": gene_norm,
                        "f_hit": f_any,
                        "r_hit": r_any,
                    })
                    continue
                else:
                    candidates.append({
                        **r,
                        "defect_type": "WRONG_TARGET_GENE_SPLIT",
                        "confidence": "CHECK_NT",
                        "evidence": f"F->{f_any['species']} {f_any['gene']} (mm={f_any['mm']}), R->{r_any['species']} {r_any['gene']} (mm={r_any['mm']}); neither hits {gene_norm}",
                        "gene_norm": gene_norm,
                        "f_hit": f_any,
                        "r_hit": r_any,
                    })
                    continue

            # 5. CROSS_SPECIES_SWAP (explicit species declared, BOTH F and R match wrong species 0mm & >=5mm off declared species!)
            decl_sp = r.get("species", "unknown")
            if decl_sp == "human":
                if (f_m and f_m["mm"] == 0 and (f_h is None or f_h["mm"] >= 5)) and (r_m and r_m["mm"] == 0 and (r_h is None or r_h["mm"] >= 5)):
                    candidates.append({
                        **r,
                        "defect_type": "CROSS_SPECIES_SWAP",
                        "confidence": "HIGH",
                        "evidence": f"Declared HUMAN {gene_norm}, but BOTH F & R are 0-mm MOUSE {f_m['gene']} ({f_m['sacc']}) with >=5mm to human",
                        "gene_norm": gene_norm,
                        "f_hit": f_m,
                        "r_hit": r_m,
                    })
                    continue
            elif decl_sp == "mouse":
                if (f_h and f_h["mm"] == 0 and (f_m is None or f_m["mm"] >= 5)) and (r_h and r_h["mm"] == 0 and (r_m is None or r_m["mm"] >= 5)):
                    candidates.append({
                        **r,
                        "defect_type": "CROSS_SPECIES_SWAP",
                        "confidence": "HIGH",
                        "evidence": f"Declared MOUSE {gene_norm}, but BOTH F & R are 0-mm HUMAN {f_h['gene']} ({f_h['sacc']}) with >=5mm to mouse",
                        "gene_norm": gene_norm,
                        "f_hit": f_h,
                        "r_hit": r_h,
                    })
                    continue

            # 6. NON_BINDING_SYNTHETIC (both F and R completely miss ALL RefSeq transcripts within <=4mm)
            if (f_any is None or f_any["mm"] >= 5) and (r_any is None or r_any["mm"] >= 5):
                candidates.append({
                    **r,
                    "defect_type": "NON_BINDING_CANDIDATE",
                    "confidence": "CHECK_NT",
                    "evidence": f"Both F & R fail to align to ANY Human/Mouse RefSeq RNA within <=4mm for {gene_norm}",
                    "gene_norm": gene_norm,
                })
                continue

        # Single-oligo assays (shRNA / siRNA)
        elif t_seq and r["assay_type"] in ("shRNA", "siRNA"):
            t_any, t_cl, (t_h, t_m, _) = eval_oligo(t_seq)
            if t_any and t_any["mm"] == 0 and t_any["is_curated"] and t_any["is_coding"]:
                if (t_cl is None or t_cl["mm"] >= 5) and not any(same_gene_family(t_any["gene"], cg) for cg in expanded_off):
                    candidates.append({
                        **r,
                        "defect_type": "WRONG_TARGET_GENE_RNAI",
                        "confidence": "HIGH",
                        "evidence": f"{r['assay_type']} for {gene_norm} is 0-mm exact match to unrelated curated mRNA {t_any['species']} {t_any['gene']} ({t_any['sacc']}); >=5mm/no-hit to {gene_norm}",
                        "gene_norm": gene_norm,
                        "t_hit": t_any,
                    })
                    continue
            decl_sp = r.get("species", "unknown")
            if decl_sp == "human" and t_m and t_m["mm"] == 0 and (t_h is None or t_h["mm"] >= 5):
                candidates.append({
                    **r,
                    "defect_type": "CROSS_SPECIES_SWAP_RNAI",
                    "confidence": "CHECK_NT",
                    "evidence": f"Declared HUMAN {r['assay_type']} {gene_norm}, but 0-mm MOUSE {t_m['gene']} ({t_m['sacc']}) with >=5mm to human",
                    "gene_norm": gene_norm,
                    "t_hit": t_m,
                })
            elif decl_sp == "mouse" and t_h and t_h["mm"] == 0 and (t_m is None or t_m["mm"] >= 5):
                candidates.append({
                    **r,
                    "defect_type": "CROSS_SPECIES_SWAP_RNAI",
                    "confidence": "CHECK_NT",
                    "evidence": f"Declared MOUSE {r['assay_type']} {gene_norm}, but 0-mm HUMAN {t_h['gene']} ({t_h['sacc']}) with >=5mm to mouse",
                    "gene_norm": gene_norm,
                    "t_hit": t_h,
                })

    out_path = RES_DIR / "candidates_m10.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(candidates, f, ensure_ascii=False, indent=2)

    by_type = defaultdict(int)
    for c in candidates:
        by_type[c["defect_type"]] += 1
    summary = {
        "testable_units": len(testable),
        "unique_oligos_blasted": len(unique_seqs),
        "total_oligos_blasted_instances": oligos_blasted,
        "total_candidates": len(candidates),
        "candidates_by_type": dict(sorted(by_type.items(), key=lambda x: -x[1])),
    }
    with open(RES_DIR / "blast_summary_m10.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print("\nBLAST TRIAGE DONE:", json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
