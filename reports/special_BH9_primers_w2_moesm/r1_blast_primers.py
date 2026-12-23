import json, gzip, os, re, subprocess, collections, csv

WORKDIR = os.path.expanduser("~/audit_BH9_primers_w2_moesm")
DB = os.path.expanduser("~/audit_M10_blast_w7/db/hm_refseq_rna")
HS_GI = os.path.expanduser("~/audit_M10_blast_w7/db/Homo_sapiens.gene_info.gz")
MM_GI = os.path.expanduser("~/audit_M10_blast_w7/db/Mus_musculus.gene_info.gz")

def load_aliases(path):
    alias2canon = {}
    canon2aliases = collections.defaultdict(set)
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
        header = f.readline()
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 5:
                continue
            sym = parts[2].upper()
            syns = [s.upper() for s in parts[4].split("|") if s and s != "-"]
            canon2aliases[sym].add(sym)
            alias2canon.setdefault(sym, set()).add(sym)
            for s in syns:
                canon2aliases[sym].add(s)
                alias2canon.setdefault(s, set()).add(sym)
    return alias2canon, canon2aliases

print("Loading gene_info aliases...")
hs_a2c, hs_c2a = load_aliases(HS_GI)
mm_a2c, mm_c2a = load_aliases(MM_GI)
print(f"Loaded HS aliases={len(hs_a2c)}, MM aliases={len(mm_a2c)}")

def extract_symbol_from_title(title):
    # RefSeq RNA titles look like: "Homo sapiens ... (GENE), mRNA" or "Mus musculus ... (Gene), transcript variant ..."
    m = re.findall(r"\(([A-Za-z0-9\-_]+)\)", title)
    if m:
        return m[-1].upper()
    return ""

def run_blast_batch(records, out_prefix, threads=6):
    fa_path = os.path.join(WORKDIR, f"{out_prefix}.fa")
    tsv_path = os.path.join(WORKDIR, f"{out_prefix}.blast.tsv")
    with open(fa_path, "w") as f:
        for i, r in enumerate(records):
            seq = re.sub(r"[^ACGTacgt]", "", r["seq"]).upper()
            if 15 <= len(seq) <= 100:
                f.write(f">q{i}\n{seq}\n")
    cmd = [
        "/biotools/blast/bin/blastn",
        "-task", "blastn-short",
        "-db", DB,
        "-query", fa_path,
        "-out", tsv_path,
        "-outfmt", "6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen sstrand stitle",
        "-max_target_seqs", "25",
        "-evalue", "10",
        "-num_threads", str(threads),
    ]
    print(f"Running blastn-short for {out_prefix} ({len(records)} queries)...")
    subprocess.run(cmd, check=True)
    # Parse hits
    hits_by_q = collections.defaultdict(list)
    with open(tsv_path) as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 15:
                continue
            qid = p[0]
            hits_by_q[qid].append({
                "sseqid": p[1],
                "pident": float(p[2]),
                "length": int(p[3]),
                "mismatch": int(p[4]),
                "gapopen": int(p[5]),
                "qstart": int(p[6]),
                "qend": int(p[7]),
                "sstart": int(p[8]),
                "send": int(p[9]),
                "evalue": float(p[10]),
                "bitscore": float(p[11]),
                "qlen": int(p[12]),
                "sstrand": p[13],
                "stitle": p[14],
                "gene": extract_symbol_from_title(p[14]),
            })
    return hits_by_q

def check_symbol_match(label, hit_genes):
    # extract candidate tokens from label
    toks = [t.upper() for t in re.findall(r"[A-Za-z][A-Za-z0-9\-]{1,15}", label or "")]
    label_canons = set()
    for t in toks:
        label_canons.add(t)
        label_canons |= hs_a2c.get(t, set())
        label_canons |= mm_a2c.get(t, set())
    for g in hit_genes:
        if not g:
            continue
        g_canons = {g} | hs_a2c.get(g, set()) | mm_a2c.get(g, set())
        if label_canons & g_canons:
            return True, list(label_canons & g_canons)[:3]
    return False, []

def analyze_json(in_json, out_prefix):
    with open(in_json) as f:
        data = json.load(f)
    if isinstance(data, dict):
        # flatten
        records = []
        for k, v in data.items():
            if isinstance(v, list):
                for item in v:
                    if isinstance(item, dict) and "seq" in item:
                        records.append(item)
    else:
        records = [r for r in data if isinstance(r, dict) and "seq" in r]
    hits_by_q = run_blast_batch(records, out_prefix)
    results = []
    suspicious = []
    for i, r in enumerate(records):
        qid = f"q{i}"
        qhits = hits_by_q.get(qid, [])
        # Keep near-perfect hits: length >= qlen-2 and mismatch <= 1 and gapopen == 0
        perfect = [h for h in qhits if h["length"] >= max(16, h["qlen"] - 2) and h["mismatch"] <= 1 and h["gapopen"] == 0]
        exact = [h for h in perfect if h["pident"] == 100.0 and h["length"] == h["qlen"]]
        top_genes = sorted({h["gene"] for h in (exact or perfect) if h["gene"]})
        top_titles = sorted({h["stitle"][:120] for h in (exact or perfect)})[:5]
        ctx = r.get("ctx") or r.get("context") or ""
        label = r.get("label") or r.get("gene") or r.get("name") or ctx[:100]
        matched, via = check_symbol_match(label, top_genes)
        status = "NO_EXACT_RNA_HIT"
        if exact or perfect:
            if matched:
                status = "MATCH"
            else:
                # Try wider context if available
                matched_ctx, via_ctx = check_symbol_match(ctx, top_genes)
                if matched_ctx:
                    status = "MATCH_CTX"
                    via = via_ctx
                else:
                    status = "MISMATCH_CANDIDATE"
        rec = {
            "qid": qid,
            "file": r.get("file", r.get("pdf", r.get("source", ""))),
            "page": r.get("page", ""),
            "label": label,
            "seq": r.get("seq", ""),
            "n_exact": len(exact),
            "n_perfect": len(perfect),
            "top_genes": top_genes[:10],
            "top_titles": top_titles,
            "status": status,
            "matched_via": via,
            "ctx": ctx[:220],
        }
        results.append(rec)
        if status == "MISMATCH_CANDIDATE":
            suspicious.append(rec)
    out_json = os.path.join(WORKDIR, "out", f"{out_prefix}_summary.json")
    out_csv = os.path.join(WORKDIR, "out", f"{out_prefix}_mismatches.csv")
    with open(out_json, "w") as f:
        json.dump({
            "total": len(results),
            "status_counts": dict(collections.Counter(x["status"] for x in results)),
            "mismatches": suspicious,
        }, f, indent=2)
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["qid","file","page","label","seq","n_exact","n_perfect","top_genes","top_titles","status","ctx"])
        w.writeheader()
        for s in suspicious:
            row = dict(s)
            row["top_genes"] = ";".join(row["top_genes"])
            row["top_titles"] = " | ".join(row["top_titles"])
            row.pop("matched_via", None)
            w.writerow(row)
    print(f"[{out_prefix}] total={len(results)} counts={dict(collections.Counter(x['status'] for x in results))}")
    for s in suspicious[:30]:
        print(f"  CANDIDATE {s['qid']} {s['file']} p{s['page']} | seq={s['seq']} | genes={s['top_genes'][:5]} | label={s['label'][:60]}")

if __name__ == "__main__":
    import sys
    analyze_json(sys.argv[1], sys.argv[2])
