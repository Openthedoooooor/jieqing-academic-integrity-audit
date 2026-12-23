#!/usr/bin/env python3
"""
Cluster C172 Companion Scanner:
  1. Strict ICLAC v14 Table-1 with C172 false-positive exclusions:
     - EXCLUDES: WISH, NCI-H\\d+, KB-R\\d+, L02/L-02 RNA-seq sample-ID FPs
     - Flags adjacent FALSE ATCC / STR authentication claims
  2. Within-paper RCT / Clinical XML Table Row Cloning detector
     - Detects identical >=4-numeric-cell rows appearing under distinct labels/subgroups
  3. Checks JATS XML for zero-error completeness and extracts title/journal/abstract context.
"""
import collections
import json
import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(os.path.expanduser("~/audit_C172_tcm_big4"))
COHORTS_PATH = BASE / "cohorts_C172.json"
RES_DIR = BASE / "results"
RES_DIR.mkdir(parents=True, exist_ok=True)

# Strict ICLAC v14 Table-1 list — explicitly EXCLUDING WISH, NCI-H\d+, KB-R\d+!
ICLAC_PATTERNS = [
    (re.compile(r"\bSGC[- ]?7901\b"), "SGC-7901", "HeLa derivative (gastric cancer misID)"),
    (re.compile(r"\bBGC[- ]?823\b"), "BGC-823", "HeLa derivative (gastric cancer misID)"),
    (re.compile(r"\bMGC[- ]?803\b"), "MGC-803", "HeLa derivative (gastric cancer misID)"),
    (re.compile(r"\bMKN[- ]?28\b"), "MKN-28", "MKN-74 derivative (gastric cancer misID)"),
    (re.compile(r"\bBEL[- ]?7402\b"), "BEL-7402", "HeLa derivative (HCC misID)"),
    (re.compile(r"\bBEL[- ]?7404\b"), "BEL-7404", "HeLa derivative (HCC misID)"),
    (re.compile(r"\bSMMC[- ]?7721\b"), "SMMC-7721", "HeLa derivative (HCC misID)"),
    (re.compile(r"\bHL[- ]?7702\b"), "HL-7702", "HeLa derivative (normal liver misID)"),
    (re.compile(r"\bQSG[- ]?7701\b"), "QSG-7701", "HeLa derivative (normal liver misID)"),
    (re.compile(r"\bEca[- ]?109\b"), "Eca-109", "HeLa derivative (ESCC misID)"),
    (re.compile(r"\bHO[- ]?8910\b"), "HO-8910", "HeLa derivative (ovarian cancer misID)"),
    (re.compile(r"\bCNE[- ]?2\b"), "CNE-2", "HeLa derivative (NPC misID)"),
    (re.compile(r"\bCNE[- ]?1\b"), "CNE-1", "HeLa derivative (NPC misID)"),
    (re.compile(r"\bHEp[- ]?2\b"), "HEp-2", "HeLa derivative (laryngeal carcinoma misID)"),
    (re.compile(r"\bChang\s+[Ll]iver\b"), "Chang liver", "HeLa derivative (normal liver misID)"),
    # KB only when clearly a cell line and NOT KB-R\d+ chemical inhibitor (e.g. KB-R7943)
    (re.compile(r"\bKB\b(?!\s*[-–]\s*R\d+)(?=\s+(?:cells?|cell\s+line|xenograft|culture))"), "KB", "HeLa derivative (oral carcinoma misID)"),
    # L-02 / LO2 / L02 handled with special RNA-seq sample-ID filter below
    (re.compile(r"\bL[- ]?02\b|\bLO2\b"), "L-02/LO2", "HeLa derivative (normal liver misID)"),
]

# Reject FP contexts
FP_NCI_RE = re.compile(r"\bNCI[- ]?H\d+", re.I)
FP_KBR_RE = re.compile(r"\bKB[-–]?R\d+", re.I)
FP_L02_RNASEQ_RE = re.compile(
    r"\b(?:L02|L-02|LO2)[-_](?:rep|s\d+|r\d+|\d+)|(?:sample|accession|specimen|patient|group|cluster|cohort|id|sra|geo|gse|gsm)s?\s*[:=]?\s*(?:L02|LO2)\b|\b(?:L02|LO2)\b\s*[,;]\s*L0[134]",
    re.I,
)
CELL_LINE_CTX_RE = re.compile(
    r"cell\s+line|hepatocyt|liver\s+cell|normal\s+liver|cultured|medium|dmem|rpmi|fbs|atcc|str\s+(?:profil|authenticat|verif)|procell|cellcook|beina|ibcas|cctcc|passag",
    re.I,
)
ATCC_STR_CLAIM_RE = re.compile(
    r"STR\s+(?:profil\w*|authenticat\w*|verif\w*|identif\w*|analysis)|short\s+tandem\s+repeat|authenticated\s+by\s+(?:STR|ATCC)|mycoplasma[- ]free|free\s+of\s+misidentif|ICLAC|ATCC\s*\(",
    re.I,
)
NEGATION_CTX_RE = re.compile(
    r"not\s+use|avoid|exclude|misidentif|contaminated\s+with|known\s+to\s+be\s+a\s+HeLa|replaced\s+by|no\s+ICLAC",
    re.I,
)


def extract_text(elem):
    return re.sub(r"\s+", " ", "".join(elem.itertext())).strip() if elem is not None else ""


def find_xml_path(pmcid):
    for cand in [
        BASE / "xmls" / f"{pmcid}.xml",
        BASE / "downloads" / pmcid / f"{pmcid}.xml",
        BASE / "downloads" / f"{pmcid}.xml",
    ]:
        if cand.exists() and cand.stat().st_size > 200:
            return cand
    # fallback glob
    hits = list(BASE.rglob(f"{pmcid}.xml"))
    return hits[0] if hits else None


def scan_iclac(full_text, body_text):
    hits = []
    # Remove NCI-H\d+ and KB-R\d+ tokens from text copy for safety
    safe_body = FP_NCI_RE.sub(" [EXCL_NCI] ", body_text)
    safe_body = FP_KBR_RE.sub(" [EXCL_KBR] ", safe_body)

    for rx, label, desc in ICLAC_PATTERNS:
        matches = list(rx.finditer(safe_body))
        if not matches:
            continue
        valid_snips = []
        skipped_fp = 0
        for m in matches:
            s = max(0, m.start() - 120)
            e = min(len(safe_body), m.end() + 120)
            ctx = safe_body[s:e]
            # Extra L02 RNA-seq sample-ID guard
            if label == "L-02/LO2":
                if FP_L02_RNASEQ_RE.search(ctx) and not re.search(r"\bL[- ]?02\s+cells?\b|\bLO2\s+cells?\b|\bnormal\s+(?:human\s+)?liver\s+cell", ctx, re.I):
                    skipped_fp += 1
                    continue
                if not CELL_LINE_CTX_RE.search(ctx):
                    skipped_fp += 1
                    continue
            # Check if mention is merely warning against ICLAC / citing another paper's warning
            if NEGATION_CTX_RE.search(ctx):
                continue
            valid_snips.append(ctx[:240])
        if valid_snips:
            # Check for false ATCC / STR claim anywhere in full text (Methods usually)
            atcc_hits = [mm.group(0) for mm in ATCC_STR_CLAIM_RE.finditer(full_text)]
            hits.append({
                "cell_line": label,
                "iclac_desc": desc,
                "valid_mentions": len(valid_snips),
                "skipped_fp_mentions": skipped_fp,
                "false_atcc_str_claim": bool(atcc_hits),
                "atcc_str_evidence": sorted(set(atcc_hits))[:5],
                "sample_context": valid_snips[0],
            })
    return hits


NUM_TOKEN_RE = re.compile(r"-?\d+(?:\.\d+)?")


def scan_xml_row_cloning(root):
    clones = []
    for tw in root.findall(".//table-wrap"):
        label = extract_text(tw.find("label")) or "Table"
        caption = extract_text(tw.find("caption"))[:200]
        rows_seen = collections.defaultdict(list)
        for tr in tw.findall(".//tbody/tr"):
            cells = [extract_text(td) for td in tr.findall("./td") + tr.findall("./th")]
            if len(cells) < 4:
                continue
            row_name = cells[0].strip()
            vals = cells[1:]
            # Build numeric signature of >=4 multi-digit/decimal numbers
            nums = []
            for v in vals:
                ns = NUM_TOKEN_RE.findall(v.replace(",", ""))
                if ns:
                    nums.append(",".join(ns))
            sig = "|".join(nums)
            non_trivial_digits = sum(len(re.sub(r"\D", "", x)) for x in nums)
            has_decimal = any("." in x for x in nums)
            if len(nums) >= 4 and non_trivial_digits >= 10 and has_decimal:
                # Ignore rows of identical zeros/100s/blanks
                if len(set(nums)) <= 1:
                    continue
                rows_seen[sig].append((row_name, vals[:6]))
        for sig, group in rows_seen.items():
            # Distinct row labels only (avoid repeated identical headers)
            distinct_labels = {g[0].lower() for g in group if g[0]}
            if len(group) >= 2 and len(distinct_labels) >= 2:
                clones.append({
                    "table": label,
                    "caption": caption,
                    "count": len(group),
                    "rows": [{"label": g[0], "vals": g[1]} for g in group[:4]],
                    "sig_preview": sig[:120],
                })
    return clones


def main():
    cohorts = json.loads(COHORTS_PATH.read_text(encoding="utf-8"))
    out = {}
    totals = collections.Counter()

    for hub_id, info in cohorts["hubs"].items():
        hub_hits = {"iclac": [], "rct_row_clone": [], "xml_missing": 0, "xml_scanned": 0}
        for p in info["papers"]:
            pmc = p["pmcid"]
            xp = find_xml_path(pmc)
            if not xp:
                hub_hits["xml_missing"] += 1
                continue
            try:
                root = ET.parse(xp).getroot()
            except Exception:
                hub_hits["xml_missing"] += 1
                continue
            hub_hits["xml_scanned"] += 1
            totals["xml_scanned"] += 1

            full_text = extract_text(root)
            body_el = root.find(".//body")
            body_text = extract_text(body_el) if body_el is not None else full_text

            ic = scan_iclac(full_text, body_text)
            if ic:
                totals["iclac_papers"] += 1
                hub_hits["iclac"].append({
                    "pmcid": pmc,
                    "pmid": p["pmid"],
                    "doi": p["doi"],
                    "year": p["year"],
                    "journal": p["journal"],
                    "pi_name": p["pi_name"],
                    "title": p["title"][:160],
                    "hits": ic,
                })

            rc = scan_xml_row_cloning(root)
            if rc:
                totals["rct_clone_papers"] += 1
                hub_hits["rct_row_clone"].append({
                    "pmcid": pmc,
                    "pmid": p["pmid"],
                    "doi": p["doi"],
                    "year": p["year"],
                    "journal": p["journal"],
                    "pi_name": p["pi_name"],
                    "title": p["title"][:160],
                    "clones": rc[:5],
                })
        out[hub_id] = hub_hits
        print(f"{hub_id}: xml={hub_hits['xml_scanned']}, missing={hub_hits['xml_missing']}, iclac_papers={len(hub_hits['iclac'])}, rct_clone_papers={len(hub_hits['rct_row_clone'])}", flush=True)

    summary = {"totals": dict(totals), "hubs": out}
    out_path = RES_DIR / "c172_companion_iclac_rct.json"
    out_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {out_path}", flush=True)


if __name__ == "__main__":
    main()
