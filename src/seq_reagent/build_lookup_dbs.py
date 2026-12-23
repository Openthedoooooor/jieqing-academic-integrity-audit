#!/usr/bin/env python3
"""Build normalized SQLite & JSON lookup databases from official reference files.

Reads from <db_dir>/raw/:
  - hgnc_complete_set.tsv               (Official HGNC human gene symbols + prev + aliases)
  - Homo_sapiens.gene_info.gz           (Official NCBI human gene synonyms)
  - Mus_musculus.gene_info.gz           (Official NCBI/MGI mouse gene symbols + synonyms)
  - MRK_List2.rpt                       (Official MGI mouse marker symbols + synonyms)
  - Cross-Contaminations_v14_distribution.xlsx (Official ICLAC v14 Register)

Produces in <db_dir>/:
  - gene_aliases.sqlite
  - gene_aliases_stats.json
  - iclac_register.json
  - iclac_register.sqlite
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import os
import re
import sqlite3
import sys
from datetime import datetime, timezone
from typing import Dict, List, Optional, Set, Tuple

import openpyxl

from gene_alias_db import CURATED_COMMON_ALIASES, normalize_gene_token


# Well-known spelling variants (e.g. O vs 0, space/hyphen drops) for top ICLAC lines
EXTRA_CELL_LINE_SYNONYMS: Dict[str, List[str]] = {
    "L-02": ["LO2", "L02", "L-O2", "HL-7702", "HL7702", "HL 7702"],
    "HL-7702": ["L-02", "LO2", "L02", "L-O2", "HL7702"],
    "SMMC-7721": ["SMMC7721", "SMMC 7721"],
    "BEL-7402": ["BEL7402", "BEL 7402"],
    "BEL-7404": ["BEL7404", "BEL 7404"],
    "BEL-7405": ["BEL7405", "BEL 7405"],
    "BGC-823": ["BGC823", "BGC 823"],
    "MGC-803": ["MGC803", "MGC 803"],
    "SGC-7901": ["SGC7901", "SGC 7901"],
    "QGY-7701": ["QGY7701", "QGY 7701"],
    "QGY-7703": ["QGY7703", "QGY 7703"],
    "QSG-7701": ["QSG7701", "QSG 7701"],
    "HEp-2": ["HEP2", "Hep-2", "HEp2", "Hep 2"],
    "ECV304": ["ECV-304", "ECV 304"],
    "ECV-304": ["ECV304", "ECV 304"],
    "Eca-109": ["ECA109", "Eca109", "EC109", "EC-109"],
    "INT 407": ["INT-407", "INT407", "Intestine 407", "Intestine-407"],
    "Intestine 407": ["INT-407", "INT407", "INT 407"],
    "Chang liver": ["Chang-liver", "Chang Liver", "CCL-13"],
    "MDA-MB-435": ["MDAMB435", "MDA-MB435", "MDA MB 435"],
    "MDA-MB-435S": ["MDAMB435S", "MDA-MB435S"],
}


def build_gene_alias_db(db_dir: str) -> Dict[str, int]:
    raw_dir = os.path.join(db_dir, "raw")
    sqlite_path = os.path.join(db_dir, "gene_aliases.sqlite")
    tmp_path = sqlite_path + ".tmp"
    if os.path.exists(tmp_path):
        os.remove(tmp_path)

    conn = sqlite3.connect(tmp_path)
    cur = conn.cursor()
    cur.executescript(
        """
        PRAGMA journal_mode = OFF;
        PRAGMA synchronous = OFF;
        CREATE TABLE genes (
            species TEXT NOT NULL,
            official_symbol TEXT NOT NULL,
            symbol_upper TEXT NOT NULL,
            authority_id TEXT,
            ensembl_id TEXT,
            ncbi_gene_id TEXT,
            status TEXT,
            name TEXT
        );
        CREATE TABLE aliases (
            species TEXT NOT NULL,
            alias_upper TEXT NOT NULL,
            alias_norm TEXT NOT NULL,
            official_symbol TEXT NOT NULL,
            alias_type TEXT NOT NULL
        );
        CREATE TABLE orthologs (
            human_symbol TEXT NOT NULL,
            mouse_symbol TEXT NOT NULL
        );
        """
    )

    genes_rows: List[Tuple] = []
    alias_set: Set[Tuple[str, str, str, str, str]] = set()
    human_official_by_upper: Dict[str, str] = {}
    mouse_official_by_upper: Dict[str, str] = {}

    def add_alias(species: str, alias_raw: str, official_symbol: str, alias_type: str) -> None:
        a = alias_raw.strip().strip('"').strip("'")
        if not a or a == "-":
            return
        up = a.upper()
        norm = normalize_gene_token(a)
        if not norm:
            return
        alias_set.add((species, up, norm, official_symbol, alias_type))

    # 1. Official HGNC complete set
    hgnc_path = os.path.join(raw_dir, "hgnc_complete_set.tsv")
    n_hgnc = 0
    if os.path.isfile(hgnc_path):
        with open(hgnc_path, "r", encoding="utf-8", errors="replace") as f:
            reader = csv.DictReader(f, delimiter="\t")
            for row in reader:
                sym = (row.get("Approved symbol") or "").strip()
                if not sym:
                    continue
                status = (row.get("Status") or "Approved").strip()
                hgnc_id = (row.get("HGNC ID") or "").strip()
                ensg = (row.get("Ensembl gene ID") or "").strip().split(".")[0]
                ncbi_id = (row.get("NCBI Gene ID") or "").strip()
                name = (row.get("Approved name") or "").strip()
                genes_rows.append(("human", sym, sym.upper(), hgnc_id, ensg, ncbi_id, status, name))
                if status == "Approved":
                    human_official_by_upper[sym.upper()] = sym
                add_alias("human", sym, sym, "hgnc_official")
                for prev in re.split(r"[,|;]+", row.get("Previous symbols") or ""):
                    if prev.strip():
                        add_alias("human", prev, sym, "hgnc_previous")
                for al in re.split(r"[,|;]+", row.get("Alias symbols") or ""):
                    if al.strip():
                        add_alias("human", al, sym, "hgnc_alias")
                n_hgnc += 1

    # 2. NCBI Homo_sapiens.gene_info.gz (adds extra NCBI synonyms like p53, ERK2, etc.)
    ncbi_h_path = os.path.join(raw_dir, "Homo_sapiens.gene_info.gz")
    n_ncbi_h = 0
    if os.path.isfile(ncbi_h_path):
        with gzip.open(ncbi_h_path, "rt", encoding="utf-8", errors="replace") as f:
            header = f.readline().lstrip("#").strip().split("\t")
            idx = {h: i for i, h in enumerate(header)}
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) < 12:
                    continue
                sym = parts[idx["Symbol"]].strip()
                auth_sym = parts[idx["Symbol_from_nomenclature_authority"]].strip()
                official = auth_sym if (auth_sym and auth_sym != "-") else sym
                if not official or official == "-":
                    continue
                if official.upper() not in human_official_by_upper:
                    ensg = ""
                    for x in parts[idx["dbXrefs"]].split("|"):
                        if x.startswith("Ensembl:"):
                            ensg = x.split(":", 1)[1].split(".")[0]
                            break
                    genes_rows.append(
                        (
                            "human",
                            official,
                            official.upper(),
                            "",
                            ensg,
                            parts[idx["GeneID"]].strip(),
                            "NCBI",
                            parts[idx["description"]].strip(),
                        )
                    )
                    human_official_by_upper[official.upper()] = official
                add_alias("human", sym, official, "ncbi_symbol")
                syns = parts[idx["Synonyms"]].strip()
                if syns and syns != "-":
                    for s in syns.split("|"):
                        add_alias("human", s, official, "ncbi_synonym")
                n_ncbi_h += 1

    # 3. NCBI Mus_musculus.gene_info.gz (authoritative MGI symbol + synonyms + Ensembl ID)
    ncbi_m_path = os.path.join(raw_dir, "Mus_musculus.gene_info.gz")
    n_ncbi_m = 0
    if os.path.isfile(ncbi_m_path):
        with gzip.open(ncbi_m_path, "rt", encoding="utf-8", errors="replace") as f:
            header = f.readline().lstrip("#").strip().split("\t")
            idx = {h: i for i, h in enumerate(header)}
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) < 12:
                    continue
                sym = parts[idx["Symbol"]].strip()
                auth_sym = parts[idx["Symbol_from_nomenclature_authority"]].strip()
                official = auth_sym if (auth_sym and auth_sym != "-") else sym
                if not official or official == "-":
                    continue
                mgi_id = ""
                ensg = ""
                for x in parts[idx["dbXrefs"]].split("|"):
                    if x.startswith("MGI:MGI:"):
                        mgi_id = x[4:]
                    elif x.startswith("MGI:"):
                        mgi_id = x
                    elif x.startswith("Ensembl:"):
                        ensg = x.split(":", 1)[1].split(".")[0]
                genes_rows.append(
                    (
                        "mouse",
                        official,
                        official.upper(),
                        mgi_id,
                        ensg,
                        parts[idx["GeneID"]].strip(),
                        "MGI/NCBI",
                        parts[idx["description"]].strip(),
                    )
                )
                mouse_official_by_upper[official.upper()] = official
                add_alias("mouse", official, official, "mgi_official")
                if sym != official:
                    add_alias("mouse", sym, official, "ncbi_symbol")
                syns = parts[idx["Synonyms"]].strip()
                if syns and syns != "-":
                    for s in syns.split("|"):
                        add_alias("mouse", s, official, "ncbi_synonym")
                n_ncbi_m += 1

    # 4. Official MGI MRK_List2.rpt (adds full MGI synonyms)
    mgi_path = os.path.join(raw_dir, "MRK_List2.rpt")
    n_mgi = 0
    if os.path.isfile(mgi_path):
        with open(mgi_path, "r", encoding="utf-8", errors="replace") as f:
            header_line = f.readline().rstrip("\n").split("\t")
            col = {h.strip(): i for i, h in enumerate(header_line)}
            sym_i = col.get("Marker Symbol", 6)
            status_i = col.get("Status", 7)
            name_i = col.get("Marker Name", 8)
            type_i = col.get("Marker Type", 9)
            syn_i = col.get("Marker Synonyms (pipe-separated)", 11)
            mgi_i = col.get("MGI Accession ID", 0)
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) <= sym_i:
                    continue
                mtype = parts[type_i] if len(parts) > type_i else ""
                if mtype and mtype not in ("Gene", "Pseudogene"):
                    continue
                sym = parts[sym_i].strip()
                if not sym:
                    continue
                status = parts[status_i].strip() if len(parts) > status_i else "O"
                if sym.upper() not in mouse_official_by_upper and status == "O":
                    genes_rows.append(
                        (
                            "mouse",
                            sym,
                            sym.upper(),
                            parts[mgi_i].strip() if len(parts) > mgi_i else "",
                            "",
                            "",
                            "MGI",
                            parts[name_i].strip() if len(parts) > name_i else "",
                        )
                    )
                    mouse_official_by_upper[sym.upper()] = sym
                add_alias("mouse", sym, sym, "mgi_official")
                if len(parts) > syn_i and parts[syn_i].strip():
                    for s in parts[syn_i].split("|"):
                        add_alias("mouse", s, sym, "mgi_synonym")
                n_mgi += 1

    # 5. Curated common biomedical aliases
    for norm_key, (h_sym, m_sym) in CURATED_COMMON_ALIASES.items():
        add_alias("human", norm_key, h_sym, "curated_biomed")
        add_alias("mouse", norm_key, m_sym, "curated_biomed")

    # 6. Build human <-> mouse ortholog table (case-insensitive symbol matches + curated non-identical pairs)
    ortholog_pairs: Set[Tuple[str, str]] = set()
    for up, h_sym in human_official_by_upper.items():
        if up in mouse_official_by_upper:
            ortholog_pairs.add((h_sym, mouse_official_by_upper[up]))
    for _, (h_sym, m_sym) in CURATED_COMMON_ALIASES.items():
        ortholog_pairs.add((h_sym, m_sym))
    # Explicit classic non-identical human-mouse ortholog pairs
    explicit_orthologs = [
        ("TP53", "Trp53"),
        ("TP63", "Trp63"),
        ("TP73", "Trp73"),
        ("IL8", "Cxcl15"),
        ("CXCL8", "Cxcl15"),
        ("HLA-A", "H2-K1"),
        ("HLA-B", "H2-D1"),
        ("HLA-DRA", "H2-Ea"),
        ("ADGRE1", "Adgre1"),
        ("EMR1", "Adgre1"),
        ("F4/80", "Adgre1"),
        ("TUBB", "Tubb5"),
        ("RNA18SN5", "Rn18s"),
        ("RNU6-1", "Rnu6"),
    ]
    for h_sym, m_sym in explicit_orthologs:
        ortholog_pairs.add((h_sym, m_sym))

    cur.executemany(
        "INSERT INTO genes VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        genes_rows,
    )
    cur.executemany(
        "INSERT INTO aliases VALUES (?, ?, ?, ?, ?)",
        list(alias_set),
    )
    cur.executemany(
        "INSERT INTO orthologs VALUES (?, ?)",
        list(ortholog_pairs),
    )

    cur.executescript(
        """
        CREATE INDEX idx_genes_sym_up ON genes(symbol_upper);
        CREATE INDEX idx_genes_ensg ON genes(ensembl_id);
        CREATE INDEX idx_aliases_up ON aliases(alias_upper);
        CREATE INDEX idx_aliases_norm ON aliases(alias_norm);
        CREATE INDEX idx_ortho_h ON orthologs(human_symbol);
        CREATE INDEX idx_ortho_m ON orthologs(mouse_symbol);
        """
    )
    conn.commit()
    conn.close()
    os.replace(tmp_path, sqlite_path)

    stats = {
        "built_at": datetime.now(timezone.utc).isoformat(),
        "hgnc_rows": n_hgnc,
        "ncbi_human_rows": n_ncbi_h,
        "ncbi_mouse_rows": n_ncbi_m,
        "mgi_marker_rows": n_mgi,
        "total_gene_rows": len(genes_rows),
        "total_alias_rows": len(alias_set),
        "total_ortholog_pairs": len(ortholog_pairs),
        "human_official_unique": len(human_official_by_upper),
        "mouse_official_unique": len(mouse_official_by_upper),
        "sqlite_bytes": os.path.getsize(sqlite_path),
    }
    with open(os.path.join(db_dir, "gene_aliases_stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)
    return stats


def _extract_iclac_variants(raw_name: str) -> Tuple[str, List[str]]:
    """Split ICLAC cell line label like 'KB-3-1 (KB derivative)' or '207 (EU-2)' into primary + synonyms."""
    s = str(raw_name).strip()
    variants: List[str] = []
    # Separate parenthetical note
    m = re.match(r"^([^\(]+?)\s*\(([^\)]+)\)\s*$", s)
    if m:
        primary = m.group(1).strip()
        paren = m.group(2).strip()
        variants.append(primary)
        # Keep parenthetical tokens if they look like synonym names rather than prose notes
        if not re.search(
            r"\b(derivative|subline|clone|strain|previously|formerly|see|note|variant|resistant|transfected|mutant|parental|also known)\b",
            paren,
            re.I,
        ):
            for tok in re.split(r"[,;/]+", paren):
                t = tok.strip()
                if len(t) >= 2:
                    variants.append(t)
    else:
        primary = s
        variants.append(primary)

    # Also handle slash-separated dual names like "HL-7702 / L-02"
    if " / " in primary:
        for tok in primary.split(" / "):
            t = tok.strip()
            if t and t not in variants:
                variants.append(t)

    # Add curated extra synonyms (e.g. LO2/L02/HL-7702 for L-02)
    for key_check in list(variants):
        if key_check in EXTRA_CELL_LINE_SYNONYMS:
            for syn in EXTRA_CELL_LINE_SYNONYMS[key_check]:
                if syn not in variants:
                    variants.append(syn)

    # Deduplicate preserving order
    seen: Set[str] = set()
    uniq: List[str] = []
    for v in variants:
        v_clean = v.strip()
        if v_clean and v_clean.upper() not in seen:
            seen.add(v_clean.upper())
            uniq.append(v_clean)
    return primary, uniq


def build_iclac_db(db_dir: str) -> Dict[str, int]:
    raw_dir = os.path.join(db_dir, "raw")
    xlsx_candidates = [
        f for f in os.listdir(raw_dir) if f.lower().startswith("cross-contaminations") and f.lower().endswith(".xlsx")
    ]
    if not xlsx_candidates:
        raise FileNotFoundError(f"ICLAC Excel file not found in {raw_dir}")
    xlsx_path = os.path.join(raw_dir, sorted(xlsx_candidates)[-1])

    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    records: List[Dict] = []

    sheet_map = [
        ("Table 1", "no_authentic_stock"),
        ("Table 2", "authentic_stock_known"),
    ]

    for sheet_substr, category in sheet_map:
        matching_sheets = [s for s in wb.sheetnames if sheet_substr.lower() in s.lower()]
        if not matching_sheets:
            continue
        ws = wb[matching_sheets[0]]
        header_idx: Optional[Dict[str, int]] = None
        for row in ws.iter_rows(values_only=True):
            if not row or all(c is None for c in row):
                continue
            first = str(row[0]).strip() if row[0] is not None else ""
            if header_idx is None:
                if first.lower() == "misidentified cell line":
                    header_idx = {str(c).strip(): i for i, c in enumerate(row) if c is not None}
                continue
            # Data row
            if not first or first.lower().startswith("table "):
                continue

            def get_col(col_prefix: str) -> str:
                for h, i in header_idx.items():
                    if h.lower().startswith(col_prefix.lower()) and i < len(row) and row[i] is not None:
                        return str(row[i]).strip()
                return ""

            raw_name = first
            primary, variants = _extract_iclac_variants(raw_name)
            rec = {
                "raw_name": raw_name,
                "canonical_name": primary,
                "variants": variants,
                "registration_id": get_col("Registration ID"),
                "iclac_table": category,
                "claimed_species": get_col("Claimed Species"),
                "claimed_cell_type": get_col("Claimed Cell Type"),
                "cellosaurus_ac": get_col("Misidentified Cell Line, Cellosaurus"),
                "contaminating_cell_line": get_col("Contaminating Cell Line"),
                "actual_species": get_col("Actual Species"),
                "actual_cell_type": get_col("Actual Cell Type"),
                "contaminant_cellosaurus_ac": get_col("Contaminating Cell Line, Cellosaurus"),
                "authentic_stock_location": get_col("Authentic Stock Location") if category == "authentic_stock_known" else "",
                "reported_by": get_col("Misidentification Reported By"),
                "pubmed_id": get_col("Reference PubMed ID"),
                "notes": get_col("Notes"),
            }
            records.append(rec)

    wb.close()

    # Save normalized JSON
    json_path = os.path.join(db_dir, "iclac_register.json")
    payload = {
        "source_file": os.path.basename(xlsx_path),
        "built_at": datetime.now(timezone.utc).isoformat(),
        "total_entries": len(records),
        "table1_no_authentic_stock": sum(1 for r in records if r["iclac_table"] == "no_authentic_stock"),
        "table2_authentic_stock_known": sum(1 for r in records if r["iclac_table"] == "authentic_stock_known"),
        "records": records,
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    # Save normalized SQLite lookup table
    sqlite_path = os.path.join(db_dir, "iclac_register.sqlite")
    tmp_path = sqlite_path + ".tmp"
    if os.path.exists(tmp_path):
        os.remove(tmp_path)
    conn = sqlite3.connect(tmp_path)
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE cell_lines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            registration_id TEXT,
            canonical_name TEXT NOT NULL,
            raw_name TEXT NOT NULL,
            iclac_table TEXT NOT NULL,
            claimed_species TEXT,
            claimed_cell_type TEXT,
            cellosaurus_ac TEXT,
            contaminating_cell_line TEXT,
            actual_species TEXT,
            actual_cell_type TEXT,
            contaminant_cellosaurus_ac TEXT,
            authentic_stock_location TEXT,
            reported_by TEXT,
            pubmed_id TEXT,
            notes TEXT
        );
        CREATE TABLE cell_line_keys (
            cell_line_id INTEGER NOT NULL,
            variant_display TEXT NOT NULL,
            norm_key TEXT NOT NULL,
            FOREIGN KEY(cell_line_id) REFERENCES cell_lines(id)
        );
        """
    )
    for rec in records:
        cur.execute(
            """
            INSERT INTO cell_lines (
                registration_id, canonical_name, raw_name, iclac_table,
                claimed_species, claimed_cell_type, cellosaurus_ac,
                contaminating_cell_line, actual_species, actual_cell_type,
                contaminant_cellosaurus_ac, authentic_stock_location,
                reported_by, pubmed_id, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                rec["registration_id"],
                rec["canonical_name"],
                rec["raw_name"],
                rec["iclac_table"],
                rec["claimed_species"],
                rec["claimed_cell_type"],
                rec["cellosaurus_ac"],
                rec["contaminating_cell_line"],
                rec["actual_species"],
                rec["actual_cell_type"],
                rec["contaminant_cellosaurus_ac"],
                rec["authentic_stock_location"],
                rec["reported_by"],
                rec["pubmed_id"],
                rec["notes"],
            ),
        )
        cid = cur.lastrowid
        seen_k: Set[str] = set()
        for v in rec["variants"]:
            nk = re.sub(r"[^A-Z0-9]", "", v.upper())
            if nk and nk not in seen_k:
                seen_k.add(nk)
                cur.execute(
                    "INSERT INTO cell_line_keys (cell_line_id, variant_display, norm_key) VALUES (?, ?, ?)",
                    (cid, v, nk),
                )
    cur.execute("CREATE INDEX idx_iclac_norm_key ON cell_line_keys(norm_key);")
    conn.commit()
    conn.close()
    os.replace(tmp_path, sqlite_path)

    return {
        "source_file": os.path.basename(xlsx_path),
        "total_entries": len(records),
        "table1_no_authentic_stock": payload["table1_no_authentic_stock"],
        "table2_authentic_stock_known": payload["table2_authentic_stock_known"],
        "json_bytes": os.path.getsize(json_path),
        "sqlite_bytes": os.path.getsize(sqlite_path),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Build HGNC/MGI gene alias DB and ICLAC register DB.")
    parser.add_argument(
        "--db-dir",
        default="/home/auditor/data4/paper_audit/blast_db",
        help="Path to blast_db directory containing raw/ reference files.",
    )
    args = parser.parse_args()

    print(f"[build_lookup_dbs] Building gene alias SQLite DB in {args.db_dir} ...")
    gene_stats = build_gene_alias_db(args.db_dir)
    print(json.dumps({"gene_alias_db": gene_stats}, indent=2))

    print(f"[build_lookup_dbs] Building ICLAC Register JSON + SQLite DB in {args.db_dir} ...")
    iclac_stats = build_iclac_db(args.db_dir)
    print(json.dumps({"iclac_register": iclac_stats}, indent=2))


if __name__ == "__main__":
    main()
