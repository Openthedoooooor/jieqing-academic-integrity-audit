#!/usr/bin/env python3
"""
Standalone, zero-dependency Python 3 verifier for the 6 Bo Huang sequence papers
(Papers 03, 05, 10, 13, 17, 19) using official Ensembl REST API (GRCh38/GRCm39
genomic DNA ±10 kb flanking + full gene body) and NCBI RefSeq E-utilities.

Also prints direct clickable NCBI Primer-BLAST & NCBI Nucleotide URLs for human review.
No third-party packages required (uses only Python stdlib).

Usage:
    python3 verify_6_sequences_via_ncbi_api.py
    python3 verify_6_sequences_via_ncbi_api.py --urls-only
"""
import argparse
import json
import time
import urllib.parse
import urllib.request

ENSEMBL = "https://rest.ensembl.org"
NCBI_ESUM = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
NCBI_EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"

CASES = [
    ("03_hTPC1_si2",    "siRNA",   "human", "TPCN1",   "TPCN2",    "NM_139075.4",    "GCAGAACAUGCGUGCGUUU",     ""),
    ("03_h_ACTB",       "RT-qPCR", "human", "ACTB",    "ACTN1",    "NM_001102.4",    "CCACCCTCTCGGAGATCAAG",    "TCCCTTCGCTTCTGAGTTAGG"),
    ("03_h_SIGLEC15",   "RT-qPCR", "human", "SIGLEC15","Siglec15", "NM_001101038.2", "CAGCACCGAGATGTTGACGA",    "ACGATCGCTATGAGAGTCGC"),
    ("05_h_NANOG",      "RT-qPCR", "human", "NANOG",   "NANOGNB",  "NM_001145465.1", "TCCCGAGAAAAGATTAGTCAGCA", "AGTGGGGCACCTGTTTAACTT"),
    ("05_h_GAPDH",      "RT-qPCR", "human", "GAPDH",   "Gapdhs",   "NM_001290631.1", "AATGGATTTGGACGCATTGGT",   "TTTGCACTGGTACGTGTTGAT"),
    ("10_m_Fli1",       "RT-qPCR", "mouse", "Fli1",    "Runx1",    "NM_001111021.2", "ATGGACGGGACTATTAAGGAGG",  "GCAACTTGTGGCGGATTTGTA"),
    ("13_m_Aldh1a1",    "RT-qPCR", "mouse", "Aldh1a1", "ALDH1A1",  "NM_000689.5",    "CGGGAAAAGCAATCTGAAGAGGG", "GATGCGGCTATACAACACTGGC"),
    ("13_m_Sox2",       "RT-qPCR", "mouse", "Sox2",    "SOX2",     "NM_003106.4",    "GCTACAGCATGATGCAGGACCA",  "TCTGCGAGCTGGTCATGGAGTT"),
    ("13_m_Nanog",      "RT-qPCR", "mouse", "Nanog",   "NANOG",    "NM_001297698.2", "CTCCAACATCCTGAACCTCAGC",  "CGTCACACCATTGCTATTCTTCG"),
    ("13_m_Oct34",      "RT-qPCR", "mouse", "Pou5f1",  "POU5F1",   "NM_001173531.3", "CCTGAAGCAGAAGAGGATCACC",  "AAAGCGGCAGATGGTCGTTTGG"),
    ("13_m_Klf4",       "RT-qPCR", "mouse", "Klf4",    "KLF4",     "NM_001314052.2", "CATCTCAAGGCACACCTGCGAA",  "TCGGTCGCATTTTTGGCACTGG"),
    ("13_m_Actb_CTRL",  "RT-qPCR", "mouse", "Actb",    "Actb",     "NM_007393.5",    "GGCTGTATTCCCCTCCATCG",    "CCAGTTGGTAACAATGCCATGT"),
    ("17_h_TGFB1",      "RT-PCR",  "human", "TGFB1",   "BMP7",     "NM_001719.3",    "ACGCCGCCTACTACTGTGAGGG",  "AGGACGGAGATGGCATTGAGCTGCG"),
    ("19_m_Cxcl1",      "RT-qPCR", "mouse", "Cxcl1",   "Cxcl15",   "NM_011339.2",    "CAAGGCTGGTCCATGCTCC",     "TGCTATCACTTCCTTTCTGTTGC"),
]

def revcomp(s: str) -> str:
    return s.upper().replace("U", "T").translate(str.maketrans("ACGTN", "TGCAN"))[::-1]

def primer_blast_url(fseq: str, rseq: str, organism: str) -> str:
    org = "Homo sapiens" if organism == "human" else "Mus musculus"
    params = {
        "PRIMER_LEFT_INPUT": fseq.upper().replace("U", "T"),
        "PRIMER_RIGHT_INPUT": rseq.upper().replace("U", "T"),
        "ORGANISM": org,
        "PRIMER_SPECIFICITY_DATABASE": "refseq_rna",
        "SEARCHMODE": "1",
    }
    return "https://www.ncbi.nlm.nih.gov/tools/primer-blast/index.cgi?" + urllib.parse.urlencode(params)

def fetch_ncbi_fasta(acc: str) -> str:
    url = f"{NCBI_EFETCH}?db=nuccore&id={urllib.parse.quote(acc)}&rettype=fasta&retmode=text"
    req = urllib.request.Request(url, headers={"User-Agent": "BH-BLAST-VERIFY/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        lines = resp.read().decode("utf-8", errors="ignore").splitlines()
    return "".join(ln.strip() for ln in lines if not ln.startswith(">")).upper()

def exact_align(seq: str, oligo: str):
    q = oligo.upper().replace("U", "T")
    if not q:
        return None
    p = seq.find(q)
    if p != -1:
        return ("+", p + 1, p + len(q))
    rc = revcomp(q)
    p = seq.find(rc)
    if p != -1:
        return ("-", p + len(q), p + 1)
    return None

def check_ensembl_genomic(species: str, symbol: str, fseq: str, rseq: str, flank: int = 10000):
    lu = f"{ENSEMBL}/lookup/symbol/{species}/{urllib.parse.quote(symbol)}?expand=0"
    req = urllib.request.Request(lu, headers={"Accept": "application/json", "User-Agent": "BH-BLAST-VERIFY/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        meta = json.loads(resp.read().decode("utf-8"))
    chrom, s, e = meta["seq_region_name"], meta["start"], meta["end"]
    rs, re_ = max(1, s - flank), e + flank
    surl = f"{ENSEMBL}/sequence/region/{species}/{chrom}:{rs}..{re_}:1"
    sreq = urllib.request.Request(surl, headers={"Accept": "text/plain", "User-Agent": "BH-BLAST-VERIFY/1.0"})
    with urllib.request.urlopen(sreq, timeout=20) as resp:
        genomic = resp.read().decode("utf-8", errors="ignore").upper().strip()
    fh = exact_align(genomic, fseq)
    rh = exact_align(genomic, rseq) if rseq else None
    return f"chr{chrom}:{s}-{e}", fh is not None, rh is not None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--urls-only", action="store_true", help="Print clickable NCBI Primer-BLAST URLs only")
    args = ap.parse_args()

    print("=" * 96)
    print("BH-BLAST-VERIFY: Independent NCBI RefSeq + Ensembl GRCh38/GRCm39 Reproducibility Script")
    print("=" * 96)
    for cid, atype, claimed_sp, claimed_gene, actual_gene, actual_acc, fseq, rseq in CASES:
        print(f"\n[{cid}] ({atype}) Claimed: {claimed_sp} {claimed_gene} | Actual RefSeq: {actual_acc} ({actual_gene})")
        if rseq:
            print(f"  NCBI Primer-BLAST ({claimed_sp}): {primer_blast_url(fseq, rseq, claimed_sp)}")
        else:
            print(f"  NCBI Nucleotide: https://www.ncbi.nlm.nih.gov/nuccore/{actual_acc}")
        if args.urls_only:
            continue
        try:
            refseq = fetch_ncbi_fasta(actual_acc)
            fa = exact_align(refseq, fseq)
            ra = exact_align(refseq, rseq) if rseq else None
            amp = None
            if fa and ra and fa[0] != ra[0]:
                coords = [fa[1], fa[2], ra[1], ra[2]]
                amp = max(coords) - min(coords) + 1
            print(f"  RefSeq {actual_acc} EXACT match: F={fa} R={ra} amplicon_bp={amp}")
        except Exception as e:
            print(f"  RefSeq fetch error: {e}")
        try:
            locus, f_ok, r_ok = check_ensembl_genomic(claimed_sp, claimed_gene, fseq, rseq)
            print(f"  Claimed gDNA ({locus} ±10kb) EXACT match: F={f_ok} R={r_ok if rseq else 'N/A'}")
        except Exception as e:
            print(f"  Ensembl gDNA check error: {e}")
        time.sleep(0.25)

if __name__ == "__main__":
    main()
