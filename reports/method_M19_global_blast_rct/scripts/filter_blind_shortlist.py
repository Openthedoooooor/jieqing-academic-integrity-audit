#!/usr/bin/env python3
"""
Strict BLIND artifact filter (NO unblinding! Reads ONLY blind_candidates_m19.json).
Separates obvious normalizer/parser FPs (e.g. CD206->CD20, >F_EU-Kov FASTA headers,
bacterial piaB/lytA) from genuine candidates requiring RAW XML/ESM table verification on R1.
"""
import json
import re
from collections import Counter

p = r"d:\coding\论文审查\reports\method_M19_global_blast_rct\work\blind_candidates_m19.json"
cands = json.load(open(p, encoding="utf-8"))

# Also check if gene_raw matches hit gene after simple cleaning (catches trailing-digit stripping bug!)
def norm_raw_strict(s):
    s = re.sub(r"\([^)]*\)", "", s or "").strip()
    s = re.sub(r"^(?:human|mouse|murine|rat|si|sh|sg|hsa|mmu|rno)[-_:\s]+", "", s, flags=re.I)
    s = re.sub(r"^(?:si|sh|sg)(?=[A-Z][A-Za-z0-9]{1,})", "", s)
    s = re.sub(r"[-_\s]+(?:forward|reverse|fwd|rev|sense|antisense|f|r)$", "", s, flags=re.I)
    s = re.sub(r"[^A-Za-z0-9]", "", s).upper()
    return s

# Known exact common aliases to double-check blindly
EXTRA_ALIASES = {
    "CD206": "MRC1", "MCP1": "CCL2", "INOS": "NOS2", "PDL1": "CD274", "PD1": "PDCD1",
    "TNFA": "TNF", "IL1B": "IL1B", "IL6": "IL6", "P65": "RELA", "P53": "TP53",
    "LC3B": "MAP1LC3B", "IBA1": "AIF1", "ALP": "ALPL", "BTRCP2": "FBXW11",
    "BACTIN": "ACTB", "TMEM173": "STING1", "NKG2D": "KLRK1", "ID12": "ID1",
    "IF3": "IRF3", "HO1": "HMOX1", "NRF2": "NFE2L2", "ZO1": "TJP1", "ECAD": "CDH1",
    "ECADHERIN": "CDH1", "NCAD": "CDH2", "NCADHERIN": "CDH2", "ASMA": "ACTA2",
    "VEGFA": "VEGFA", "TGFB1": "TGFB1", "COX2": "PTGS2", "SOD2": "SOD2",
    "ARG1": "ARG1", "CD163": "CD163", "CD68": "CD68", "CD86": "CD86", "CD80": "CD80",
    "CASP1": "CASP1", "CASP3": "CASP3", "CASP8": "CASP8", "CASP9": "CASP9",
    "COL1A1": "COL1A1", "COL2A1": "COL2A1", "COL3A1": "COL3A1", "MMP2": "MMP2", "MMP9": "MMP9",
    "CCND1": "CCND1", "CDK2": "CDK2", "CDK4": "CDK4", "CDKN1A": "CDKN1A", "P21": "CDKN1A",
    "CDKN2A": "CDKN2A", "P16": "CDKN2A", "GPX4": "GPX4", "SLC7A11": "SLC7A11",
    "NLRP3": "NLRP3", "GSDMD": "GSDMD", "STAT1": "STAT1", "STAT2": "STAT2", "STAT3": "STAT3", "STAT4": "STAT4",
    "SIVA1": "SIVA1", "GCLC": "GCLC", "GCLM": "GCLM", "HMOX1": "HMOX1",
    "SOCS1": "SOCS1", "SOCS3": "SOCS3", "GATA3": "GATA3", "GATA4": "GATA4",
    "TNFSF10": "TNFSF10", "MAP2": "MAP2", "UTP15": "UTP15", "TCF7": "TCF7",
}

def matches_gene(raw, hit_gene):
    nr = norm_raw_strict(raw)
    hg = re.sub(r"[^A-Za-z0-9]", "", (hit_gene or "")).upper()
    if not nr or not hg:
        return False
    if nr == hg:
        return True
    if EXTRA_ALIASES.get(nr) == hg:
        return True
    # Strip leading H/M species prefix
    if len(nr) >= 4 and nr[0] in ("H", "M", "R") and nr[1:] == hg:
        return True
    return False

shortlist = []
auto_rejected = Counter()

for c in cands:
    bid = c["blind_id"]
    dt = c["defect_type"]
    gr = c["gene_raw"]

    # Skip FASTA/sequencing headers in Suppl_Table_S1/S2
    if gr.startswith(">") or gr in ("CD565109", "C4-2B", "LNCaP", "piaB", "lytA"):
        auto_rejected["non_qpcr_or_fasta_parser_fp"] += 1
        continue
    # Skip non-mRNA bacterial / reagent tables we already know are false F==R from single-seq layout
    if "Reagents and tools table" in c["caption"] or "Primers and probes used in this study" in c["caption"]:
        auto_rejected["single_col_reagent_parser_fp"] += 1
        continue

    if dt == "WRONG_TARGET_GENE_BOTH_FR":
        fg = (c.get("f_hit") or {}).get("gene", "")
        rg = (c.get("r_hit") or {}).get("gene", "")
        if matches_gene(gr, fg) and matches_gene(gr, rg):
            auto_rejected["digit_strip_or_alias_match"] += 1
            continue
        shortlist.append(c)
    elif dt == "WRONG_TARGET_GENE_RNAI":
        tg = (c.get("t_hit") or {}).get("gene", "")
        if matches_gene(gr, tg):
            auto_rejected["digit_strip_or_alias_match"] += 1
            continue
        shortlist.append(c)
    elif dt in ("CROSS_SPECIES_SWAP", "CROSS_SPECIES_SWAP_RNAI", "SAME_STRAND_PAIR", "NC_SCRAMBLE_HIJACK", "SAME_STRAND_IDENTICAL_FR"):
        shortlist.append(c)
    elif dt == "NON_BINDING_CANDIDATE":
        shortlist.append(c)

print("Auto-rejected (blind):", dict(auto_rejected))
print(f"Remaining shortlist for RAW XML/ESM verification on R1: {len(shortlist)}")
print("Shortlist by type:", Counter(c["defect_type"] for c in shortlist))

out = r"d:\coding\论文审查\reports\method_M19_global_blast_rct\work\blind_shortlist_m19.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(shortlist, f, indent=2, ensure_ascii=False)

print("\n--- SHORTLIST WRONG_TARGET_GENE_BOTH_FR ---")
for c in shortlist:
    if c["defect_type"] == "WRONG_TARGET_GENE_BOTH_FR":
        print(f"{c['blind_id']} | {c['source_channel']} | sp={c['species']}/{c['paper_species']} | {c['gene_raw']!r} | {c['evidence']}")
print("\n--- SHORTLIST NON_BINDING_CANDIDATE (first 35) ---")
for c in shortlist:
    if c["defect_type"] == "NON_BINDING_CANDIDATE":
        print(f"{c['blind_id']} | {c['source_channel']} | sp={c['species']}/{c['paper_species']} | {c['gene_raw']!r} | F={c['fwd_seq']} R={c['rev_seq']} | cap={c['caption'][:60]!r}")
