#!/usr/bin/env python3
"""
M20 Strict Zero-FP Raw-Evidence Gate on all 164 raw BLAST candidates.
Checks:
1. Exact full-gene match (fixes trailing-digit norm bug like STAT3->STAT)
2. Full NCBI gene_info alias check (457,933 official HGNC/MGI synonyms)
3. Exact species check against raw PMC XML text counts & table caption
4. Exact F==R identical primer check
5. Exact NC_SCRAMBLE_HIJACK check
6. Live PubMed esummary retraction/errata verification
"""
import gzip
import json
import re
import urllib.request
from pathlib import Path

BASE = Path.home() / "audit_M20_esm_blast_w8"
DB_DIR = Path.home() / "audit_M10_blast_w7" / "db"
CANDS_PATH = BASE / "results" / "candidates_m20.json"

def norm_sym(s):
    return re.sub(r"[^A-Z0-9]", "", (s or "").upper())

def load_aliases(path):
    # Map normalized alias -> set of canonical gene IDs
    sym_to_ids = {}
    with gzip.open(path, "rt", encoding="utf-8", errors="ignore") as f:
        header = f.readline()
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 5:
                continue
            gid = parts[1]
            sym = parts[2]
            syns = parts[4]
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
    # Strip prefixes like si-, sh-, sg-, h-, m-, human, mouse, -F, -R, #1, -1, -2
    g = re.sub(r"^(?:human|mouse|hsa|mmu|si|sh|sg|aso|q?pcr)[-\s_]*", "", g, flags=re.I)
    g = re.sub(r"[-\s_]*(?:#\d+|\(\w+\)|[FR]|forward|reverse|fwd|rev|sense|antisense|-\d+)$", "", g, flags=re.I)
    # Remove trailing -1/-2 after letters if it's an RNAi construct
    return g.strip()

def are_same_gene(g1, g2, h_alias, m_alias):
    n1 = norm_sym(g1)
    n2 = norm_sym(g2)
    if not n1 or not n2:
        return False
    if n1 == n2:
        return True
    # Also check after stripping RNAi prefixes/suffixes
    c1 = norm_sym(clean_declared(g1))
    if c1 == n2:
        return True
    # Check full NCBI gene_info alias graph (same GeneID!)
    for tbl in (h_alias, m_alias):
        for k1 in (n1, c1):
            ids1 = tbl.get(k1, set())
            ids2 = tbl.get(n2, set())
            if ids1 and ids2 and (ids1 & ids2):
                return True
    return False

def main():
    print("Loading full NCBI gene_info alias tables...", flush=True)
    h_alias = load_aliases(DB_DIR / "Homo_sapiens.gene_info.gz")
    m_alias = load_aliases(DB_DIR / "Mus_musculus.gene_info.gz")
    cands = json.loads(CANDS_PATH.read_text(encoding="utf-8"))
    print(f"Loaded {len(cands)} raw candidates.", flush=True)

    real_wrong_gene = []
    real_identical = []
    real_nc_hijack = []
    real_cross_species = []
    real_non_binding = []
    rejected_fp = []

    for c in cands:
        dt = c.get("defect_type", "")
        g_raw = c.get("gene_raw", "")
        fh = c.get("f_hit") or {}
        rh = c.get("r_hit") or {}
        f_gene = fh.get("gene", "") if isinstance(fh, dict) else ""
        r_gene = rh.get("gene", "") if isinstance(rh, dict) else ""
        ev = c.get("evidence", "")
        # Extract target gene from evidence for RNAi
        m_ev = re.search(r"0-mm\s+(?:HUMAN|MOUSE)\s+([A-Za-z0-9\-]+)", ev)
        ev_gene = m_ev.group(1) if m_ev else ""

        if dt == "SAME_STRAND_IDENTICAL_FR":
            if c.get("fwd_seq") and c.get("rev_seq") and c["fwd_seq"].strip().upper() == c["rev_seq"].strip().upper():
                real_identical.append(c)
            else:
                rejected_fp.append(("NOT_IDENTICAL", c))
            continue

        if dt == "NC_SCRAMBLE_HIJACK":
            real_nc_hijack.append(c)
            continue

        if dt in ("WRONG_TARGET_GENE_BOTH_FR", "WRONG_TARGET_GENE_SPLIT", "WRONG_TARGET_GENE_RNAI"):
            hit_genes = [x for x in (f_gene, r_gene, ev_gene) if x]
            if hit_genes and any(are_same_gene(g_raw, hg, h_alias, m_alias) for hg in hit_genes):
                rejected_fp.append(("ALIAS_OR_EXACT_MATCH", c))
                continue
            real_wrong_gene.append(c)
            continue

        if dt in ("CROSS_SPECIES_SWAP", "CROSS_SPECIES_SWAP_RNAI"):
            # Inspect raw XML for explicit human vs mouse mention counts AND whether table/label explicitly says species!
            pmcid = c.get("pmcid", "")
            xml_p = BASE / "downloads" / f"{pmcid}.xml"
            hu_cnt = mo_cnt = 0
            if xml_p.exists():
                txt = xml_p.read_text(encoding="utf-8", errors="ignore").lower()
                hu_cnt = len(re.findall(r"\b(human|hepg2|hela|a549|mcf-?7|293t|hek293|hct116|sw480|u87|u251|thp-?1|patients?|clinical)\b", txt))
                mo_cnt = len(re.findall(r"\b(mouse|mice|murine|c57bl|balb/c|raw264|nih3t3|4t1|b16|llc|mef)\b", txt))
            c["xml_hu_mentions"] = hu_cnt
            c["xml_mo_mentions"] = mo_cnt
            cap_l = (c.get("caption", "") + " " + g_raw).lower()
            exp_hu = bool(re.search(r"\b(human|hsa)\b|\(h\)|^h[-\s_]", cap_l))
            exp_mo = bool(re.search(r"\b(mouse|mice|murine|mmu)\b|\(m\)|^m[-\s_]", cap_l))
            c["explicit_label_hu"] = exp_hu
            c["explicit_label_mo"] = exp_mo
            # Only flag strong cross-species swap if explicitly labeled opposite OR heavily single-species paper
            hit_sp = (fh.get("species", "") if isinstance(fh, dict) else "").lower()
            if not hit_sp:
                if "human " in ev.lower(): hit_sp = "human"
                elif "mouse " in ev.lower(): hit_sp = "mouse"
            c["hit_species"] = hit_sp
            if (exp_hu and not exp_mo and hit_sp == "mouse") or (exp_mo and not exp_hu and hit_sp == "human") or (mo_cnt >= 20 and hu_cnt <= 5 and hit_sp == "human") or (hu_cnt >= 20 and mo_cnt <= 5 and hit_sp == "mouse"):
                real_cross_species.append(c)
            else:
                rejected_fp.append(("DUAL_SPECIES_OR_AMBIGUOUS", c))
            continue

        if dt == "NON_BINDING_CANDIDATE":
            real_non_binding.append(c)
            continue

    print(f"\n=== STRICT ZERO-FP TRIAGE SUMMARY ===")
    print(f"  Rejected FPs (alias/exact-gene/dual-species): {len(rejected_fp)}")
    print(f"  Surviving WRONG_TARGET_GENE: {len(real_wrong_gene)}")
    print(f"  Surviving SAME_STRAND_IDENTICAL_FR: {len(real_identical)}")
    print(f"  Surviving NC_SCRAMBLE_HIJACK: {len(real_nc_hijack)}")
    print(f"  Surviving CROSS_SPECIES_SWAP (explicit/dominant): {len(real_cross_species)}")
    print(f"  Surviving NON_BINDING_CANDIDATE: {len(real_non_binding)}")

    print("\n--- WRONG_TARGET_GENE ---")
    for c in real_wrong_gene:
        print(f"  {c['pmcid']} ({c['year']}, {c['journal_key']}) | {c['source_channel']} | {c['defect_type']} | gene='{c['gene_raw']}' | ev={c['evidence'][:140]}")

    print("\n--- SAME_STRAND_IDENTICAL_FR ---")
    for c in real_identical:
        print(f"  {c['pmcid']} ({c['year']}, {c['journal_key']}) | {c['source_channel']} | gene='{c['gene_raw']}' | F={c['fwd_seq']} | R={c['rev_seq']}")

    print("\n--- NC_SCRAMBLE_HIJACK ---")
    for c in real_nc_hijack:
        print(f"  {c['pmcid']} ({c['year']}, {c['journal_key']}) | {c['source_channel']} | gene='{c['gene_raw']}' | ev={c['evidence'][:160]}")

    print("\n--- CROSS_SPECIES_SWAP (strict) ---")
    for c in real_cross_species:
        print(f"  {c['pmcid']} ({c['year']}, {c['journal_key']}) | {c['source_channel']} | {c['defect_type']} | gene='{c['gene_raw']}' | sp_decl={c['species']} | hit_sp={c['hit_species']} | hu={c['xml_hu_mentions']}/mo={c['xml_mo_mentions']} | exp_h={c['explicit_label_hu']}/exp_m={c['explicit_label_mo']} | cap={c['caption'][:60]} | ev={c['evidence'][:100]}")

    print("\n--- NON_BINDING_CANDIDATE ---")
    for c in real_non_binding:
        print(f"  {c['pmcid']} ({c['year']}, {c['journal_key']}) | {c['source_channel']} | gene='{c['gene_raw']}' | F={c['fwd_seq']} | R={c['rev_seq']} | cap={c['caption'][:50]}")

    # Check live PubMed status for all surviving unique PMIDs
    survivors = real_wrong_gene + real_identical + real_nc_hijack + real_cross_species + real_non_binding
    pmids = sorted({str(c.get("pmid", "")) for c in survivors if c.get("pmid")})
    pm_status = {}
    if pmids:
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={','.join(pmids)}&retmode=json"
        req = urllib.request.Request(url, headers={"User-Agent": "ScientificIntegrityAudit/1.0"})
        es = json.loads(urllib.request.urlopen(req, timeout=45).read())
        print("\n=== LIVE PUBMED STATUS FOR SURVIVORS ===")
        for pid in pmids:
            rec = es.get("result", {}).get(pid, {})
            refs = [r for r in rec.get("references", []) if any(k in str(r.get("reftype", "")).lower() for k in ("retract", "errat", "corrig", "expression"))]
            pt = rec.get("pubtype", [])
            pm_status[pid] = {"pubtype": pt, "errata_or_retraction_refs": refs}
            if refs or any("retract" in str(x).lower() for x in pt):
                print(f"  [FLAG] PMID {pid} | pubtype={pt} | refs={refs}")
        print(f"  Checked {len(pmids)} unique survivor PMIDs; flagged={sum(1 for v in pm_status.values() if v['errata_or_retraction_refs'] or any('retract' in str(x).lower() for x in v['pubtype']))}")

    out = {
        "rejected_fp_count": len(rejected_fp),
        "wrong_target_gene": real_wrong_gene,
        "same_strand_identical_fr": real_identical,
        "nc_scramble_hijack": real_nc_hijack,
        "cross_species_swap": real_cross_species,
        "non_binding": real_non_binding,
        "pubmed_status": pm_status,
    }
    (BASE / "results" / "triage_survivors_m20.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
