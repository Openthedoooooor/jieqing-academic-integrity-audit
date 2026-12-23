#!/usr/bin/env python3
"""HGNC + MGI + NCBI Gene Alias & Ortholog Resolver backed by SQLite.

Ensures historic gene aliases (e.g. TP53/p53, MAPK1/ERK2, ACTB/beta-actin,
CD274/PD-L1, PTGS2/COX-2) never trigger false positives in Seek & Blastn audits.
"""

from __future__ import annotations

import os
import re
import sqlite3
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Set, Tuple

GREEK_MAP = {
    "α": "A",
    "Α": "A",
    "β": "B",
    "Β": "B",
    "γ": "G",
    "Γ": "G",
    "δ": "D",
    "Δ": "D",
    "ε": "E",
    "Ε": "E",
    "ζ": "Z",
    "η": "H",
    "θ": "T",
    "κ": "K",
    "Κ": "K",
    "λ": "L",
    "Λ": "L",
    "μ": "M",
    "Μ": "M",
    "ν": "N",
    "ξ": "X",
    "π": "P",
    "ρ": "R",
    "σ": "S",
    "τ": "T",
    "ω": "O",
}

GREEK_WORD_MAP = [
    (re.compile(r"\balpha\b", re.I), "A"),
    (re.compile(r"\bbeta\b", re.I), "B"),
    (re.compile(r"\bgamma\b", re.I), "G"),
    (re.compile(r"\bdelta\b", re.I), "D"),
    (re.compile(r"\bkappa\b", re.I), "K"),
]

# Common biomedical prose aliases that may not appear verbatim in HGNC/MGI tables
CURATED_COMMON_ALIASES: Dict[str, Tuple[str, str]] = {
    # alias_norm -> (human_official, mouse_official)
    "BACTIN": ("ACTB", "Actb"),
    "BETAACTIN": ("ACTB", "Actb"),
    "ACTINB": ("ACTB", "Actb"),
    "ACTINBETA": ("ACTB", "Actb"),
    "P53": ("TP53", "Trp53"),
    "TP53": ("TP53", "Trp53"),
    "TRP53": ("TP53", "Trp53"),
    "ERK1": ("MAPK3", "Mapk3"),
    "ERK2": ("MAPK1", "Mapk1"),
    "P44MAPK": ("MAPK3", "Mapk3"),
    "P42MAPK": ("MAPK1", "Mapk1"),
    "P38": ("MAPK14", "Mapk14"),
    "P38MAPK": ("MAPK14", "Mapk14"),
    "JNK1": ("MAPK8", "Mapk8"),
    "JNK2": ("MAPK9", "Mapk9"),
    "P21": ("CDKN1A", "Cdkn1a"),
    "WAF1": ("CDKN1A", "Cdkn1a"),
    "CIP1": ("CDKN1A", "Cdkn1a"),
    "P27": ("CDKN1B", "Cdkn1b"),
    "P16": ("CDKN2A", "Cdkn2a"),
    "P16INK4A": ("CDKN2A", "Cdkn2a"),
    "ECADHERIN": ("CDH1", "Cdh1"),
    "ECAD": ("CDH1", "Cdh1"),
    "NCADHERIN": ("CDH2", "Cdh2"),
    "NCAD": ("CDH2", "Cdh2"),
    "ASMA": ("ACTA2", "Acta2"),
    "ALPHASMA": ("ACTA2", "Acta2"),
    "PDL1": ("CD274", "Cd274"),
    "B7H1": ("CD274", "Cd274"),
    "PD1": ("PDCD1", "Pdcd1"),
    "CTLA4": ("CTLA4", "Ctla4"),
    "INOS": ("NOS2", "Nos2"),
    "ENOS": ("NOS3", "Nos3"),
    "COX2": ("PTGS2", "Ptgs2"),
    "COX1": ("PTGS1", "Ptgs1"),
    "TNFA": ("TNF", "Tnf"),
    "TNFALPHA": ("TNF", "Tnf"),
    "IL1B": ("IL1B", "Il1b"),
    "IL1BETA": ("IL1B", "Il1b"),
    "IL1A": ("IL1A", "Il1a"),
    "IFNG": ("IFNG", "Ifng"),
    "IFNGAMMA": ("IFNG", "Ifng"),
    "TGFB1": ("TGFB1", "Tgfb1"),
    "TGFBETA1": ("TGFB1", "Tgfb1"),
    "HIF1A": ("HIF1A", "Hif1a"),
    "HIF1ALPHA": ("HIF1A", "Hif1a"),
    "NFKB": ("NFKB1", "Nfkb1"),
    "NFKAPPAB": ("NFKB1", "Nfkb1"),
    "NFKBP65": ("RELA", "Rela"),
    "P65": ("RELA", "Rela"),
    "IKBA": ("NFKBIA", "Nfkbia"),
    "IKAPPABA": ("NFKBIA", "Nfkbia"),
    "CMYC": ("MYC", "Myc"),
    "BCL2": ("BCL2", "Bcl2"),
    "BCLXL": ("BCL2L1", "Bcl2l1"),
    "CASPASE3": ("CASP3", "Casp3"),
    "CASPASE8": ("CASP8", "Casp8"),
    "CASPASE9": ("CASP9", "Casp9"),
    "CASPASE1": ("CASP1", "Casp1"),
    "CLEAVEDCASPASE3": ("CASP3", "Casp3"),
    "KI67": ("MKI67", "Mki67"),
    "HER2": ("ERBB2", "Erbb2"),
    "NEU": ("ERBB2", "Erbb2"),
    "VEGF": ("VEGFA", "Vegfa"),
    "BCATENIN": ("CTNNB1", "Ctnnb1"),
    "BETACATENIN": ("CTNNB1", "Ctnnb1"),
    "SNAIL": ("SNAI1", "Snai1"),
    "SNAIL1": ("SNAI1", "Snai1"),
    "SLUG": ("SNAI2", "Snai2"),
    "LC3B": ("MAP1LC3B", "Map1lc3b"),
    "LC3": ("MAP1LC3B", "Map1lc3b"),
    "P62": ("SQSTM1", "Sqstm1"),
    "BECLIN1": ("BECN1", "Becn1"),
    "CYCLIND1": ("CCND1", "Ccnd1"),
    "CYCLINE1": ("CCNE1", "Ccne1"),
    "CYCLINB1": ("CCNB1", "Ccnb1"),
    "GAPD": ("GAPDH", "Gapdh"),
    "GAPDH": ("GAPDH", "Gapdh"),
    "TUBULIN": ("TUBA1A", "Tuba1a"),
    "ATUBULIN": ("TUBA1A", "Tuba1a"),
    "BTUBULIN": ("TUBB", "Tubb5"),
    "OCT4": ("POU5F1", "Pou5f1"),
    "C-MYC": ("MYC", "Myc"),
    "C-JUN": ("JUN", "Jun"),
    "CJUN": ("JUN", "Jun"),
    "C-FOS": ("FOS", "Fos"),
    "CFOS": ("FOS", "Fos"),
    "NRF2": ("NFE2L2", "Nfe2l2"),
    "HO1": ("HMOX1", "Hmox1"),
    "ZO1": ("TJP1", "Tjp1"),
    "MCP1": ("CCL2", "Ccl2"),
    "SDF1": ("CXCL12", "Cxcl12"),
    "RANKL": ("TNFSF11", "Tnfsf11"),
    "OPG": ("TNFRSF11B", "Tnfrsf11b"),
    "PERK": ("EIF2AK3", "Eif2ak3"),
    "GRP78": ("HSPA5", "Hspa5"),
    "BIP": ("HSPA5", "Hspa5"),
    "CHOP": ("DDIT3", "Ddit3"),
    "IRE1A": ("ERN1", "Ern1"),
    "AMPKA": ("PRKAA1", "Prkaa1"),
    "AMPK": ("PRKAA1", "Prkaa1"),
    "GSK3B": ("GSK3B", "Gsk3b"),
    "GSK3BETA": ("GSK3B", "Gsk3b"),
    "NLRP3": ("NLRP3", "Nlrp3"),
    "GSDMD": ("GSDMD", "Gsdmd"),
    "GPX4": ("GPX4", "Gpx4"),
    "XCT": ("SLC7A11", "Slc7a11"),
    "ACSL4": ("ACSL4", "Acsl4"),
    "STING": ("STING1", "Sting1"),
    "TMEM173": ("STING1", "Sting1"),
    "CGAS": ("CGAS", "Cgas"),
    "MB21D1": ("CGAS", "Cgas"),
    "YAP": ("YAP1", "Yap1"),
    "TAZ": ("WWTR1", "Wwtr1"),
    "U6": ("RNU6-1", "Rnu6"),
    "18S": ("RNA18SN5", "Rn18s"),
    "18SRRNA": ("RNA18SN5", "Rn18s"),
}

# Known housekeeping genes (legitimately reused across many papers)
HOUSEKEEPING_GENES: Set[str] = {
    "GAPDH",
    "ACTB",
    "B2M",
    "HPRT1",
    "RPLP0",
    "RPL13A",
    "RPS18",
    "TBP",
    "PPIA",
    "YWHAZ",
    "TUBB",
    "TUBA1A",
    "TUBA1B",
    "UBC",
    "HMBS",
    "SDHA",
    "PGK1",
    "GUSB",
    "RNU6-1",
    "RNU6",
    "RNA18SN5",
    "RN18S",
    "18S",
    "U6",
}

# Common non-gene English words / lab abbreviations to ignore when scanning prose
NON_GENE_STOPWORDS: Set[str] = {
    "PCR", "QPCR", "RT", "RTPCR", "QRT", "CDNA", "MRNA", "DNA", "RNA", "SIRNA",
    "SHRNA", "SGRNA", "GRNA", "MIRNA", "LNCRNA", "CIRCRNA", "NC", "CTRL",
    "CONTROL", "MOCK", "SCRAMBLE", "SCRAMBLED", "BLANK", "WT", "KO", "KD", "OE",
    "PBS", "FBS", "DMEM", "RPMI", "DMSO", "BSA", "SDS", "PAGE", "EDTA", "TRIS",
    "HEPES", "DAPI", "FITC", "PE", "APC", "GFP", "EGFP", "RFP", "MCHERRY", "LUC",
    "FLAG", "HA", "HIS", "GST", "MYC-TAG", "FORWARD", "REVERSE", "SENSE",
    "ANTISENSE", "PRIMER", "PRIMERS", "SEQUENCE", "SEQUENCES", "GENE", "GENES",
    "TARGET", "SPECIES", "HUMAN", "MOUSE", "MICE", "MURINE", "RAT", "LENGTH",
    "SIZE", "AMPLICON", "PRODUCT", "TEMP", "TM", "GC", "PAIR", "TABLE", "FIGURE",
    "FIG", "REF", "NOTE", "TYPE", "NAME", "ID", "NO", "NUM", "METHOD", "METHODS",
    "RESULT", "RESULTS", "DATA", "CELL", "CELLS", "LINE", "LINES", "TISSUE",
    "GROUP", "SAMPLE", "SAMPLES", "TOTAL", "MEAN", "SD", "SEM", "VALUE",
    "MIN", "MAX", "HOUR", "HOURS", "DAY", "DAYS", "WEEK", "WEEKS", "AND", "FOR",
    "THE", "WITH", "FROM", "THAT", "THIS", "WERE", "WAS", "ARE", "NOT", "ALL",
    "USE", "USED", "USING", "ASSAY", "KIT", "BUFFER", "WELL", "PLATE", "TUBE",
    "REAL", "TIME", "STEP", "CYCLE", "CYCLES", "SYBR", "GREEN", "TAQMAN",
    "PROBE", "PROBES", "OLIGO", "OLIGOS", "SET", "LEFT", "RIGHT", "UP", "DOWN",
    "HIGH", "LOW", "PLUS", "MINUS", "BP", "KB", "NT", "NM", "MM", "ML", "UL",
    "UG", "MG", "NG", "PM", "UM", "PH", "OD", "UV", "IR", "MS", "LC", "WB",
    "IF", "IHC", "HE", "IP", "COIP", "CHIP", "RIP", "EMSA", "FACS", "ELISA",
    "MTT", "CCK8", "EDU", "TUNEL", "ANNEXIN", "PI", "STR", "ATCC", "NCBI",
    "GEO", "SRA", "TCGA", "GO", "KEGG", "GSEA", "ROC", "AUC", "OS", "DFS",
    "PFS", "HR", "CI", "OR", "RR", "BMI", "AGE", "SEX", "MALE", "FEMALE",
}


def normalize_gene_token(raw: str) -> str:
    """Normalize gene token for alias lookup: uppercase, Greek->Latin, strip punctuation."""
    s = raw.strip()
    for g, lat in GREEK_MAP.items():
        s = s.replace(g, lat)
    for pat, repl in GREEK_WORD_MAP:
        s = pat.sub(repl, s)
    s = s.upper()
    s = re.sub(r"[^A-Z0-9]", "", s)
    return s


def strip_reagent_affixes(raw: str) -> Tuple[str, Optional[str], Optional[str]]:
    """Strip common primer/siRNA/species prefixes and suffixes.

    Returns (cleaned_gene, species_hint, role_hint).
    """
    s = raw.strip()
    species_hint: Optional[str] = None
    role_hint: Optional[str] = None

    # Explicit species words in label
    if re.search(r"\b(human|homo\s+sapiens|hsa)\b", s, re.I):
        species_hint = "human"
        s = re.sub(r"\b(human|homo\s+sapiens|hsa)\b", " ", s, flags=re.I)
    elif re.search(r"\b(mouse|mice|murine|mus\s+musculus|mmu)\b", s, re.I):
        species_hint = "mouse"
        s = re.sub(r"\b(mouse|mice|murine|mus\s+musculus|mmu)\b", " ", s, flags=re.I)

    # Role suffixes / prefixes
    if re.search(r"(?:^|[\s_\-(])(si|siRNA)[\s_\-]", s, re.I) or re.match(r"^si[-_]?[A-Z]", s):
        role_hint = "sirna"
        s = re.sub(r"^(?:siRNA|si)[-_:\s]+", "", s, flags=re.I)
        s = re.sub(r"^si(?=[A-Z0-9]{2,})", "", s)
    elif re.search(r"(?:^|[\s_\-(])(sh|shRNA)[\s_\-]", s, re.I) or re.match(r"^sh[-_]?[A-Z]", s):
        role_hint = "shrna"
        s = re.sub(r"^(?:shRNA|sh)[-_:\s]+", "", s, flags=re.I)
        s = re.sub(r"^sh(?=[A-Z0-9]{2,})", "", s)
    elif re.search(r"(?:^|[\s_\-(])(sg|sgRNA|gRNA)[\s_\-]", s, re.I) or re.match(r"^sg[-_]?[A-Z]", s):
        role_hint = "sgrna"
        s = re.sub(r"^(?:sgRNA|gRNA|sg)[-_:\s]+", "", s, flags=re.I)
        s = re.sub(r"^sg(?=[A-Z0-9]{2,})", "", s)

    # Forward/Reverse suffixes
    if re.search(r"[\s_\-(]+(forward|fwd|sense|upstream|F|FP|F1|F2)[\s)\]]*$", s, re.I):
        if role_hint is None:
            role_hint = "forward"
        s = re.sub(r"[\s_\-(]+(forward|fwd|sense|upstream|F|FP|F1|F2)[\s)\]]*$", "", s, flags=re.I)
    elif re.search(r"[\s_\-(]+(reverse|rev|antisense|downstream|R|RP|R1|R2)[\s)\]]*$", s, re.I):
        if role_hint is None:
            role_hint = "reverse"
        s = re.sub(r"[\s_\-(]+(reverse|rev|antisense|downstream|R|RP|R1|R2)[\s)\]]*$", "", s, flags=re.I)

    # Oligo clone index suffixes like #1, #2, -1, -2 ONLY when explicitly marked with # or _si1
    s = re.sub(r"[#]\d+$", "", s)
    s = re.sub(r"[\s_\-]+(?:primer|oligo|probe|seq|sequence|mRNA|cDNA|qPCR|RT-qPCR)\b", "", s, flags=re.I)
    s = s.strip(" -_:;()[].,")

    # Compact species prefix: hGAPDH / hu-GAPDH / mActb / ms-Actb
    m_pref = re.match(r"^(hu|hs|h)[-_\s]?([A-Z][A-Za-z0-9\-]{1,})$", s)
    if m_pref and species_hint is None:
        species_hint = "human"
        s = m_pref.group(2)
    else:
        m_pref = re.match(r"^(ms|mm|m)[-_\s]?([A-Z][A-Za-z0-9\-]{1,})$", s)
        if m_pref and species_hint is None:
            species_hint = "mouse"
            s = m_pref.group(2)

    return s.strip(" -_:;()[].,"), species_hint, role_hint


@dataclass
class GeneResolution:
    raw: str
    cleaned: str
    human_symbols: Set[str]
    mouse_symbols: Set[str]
    species_hint: Optional[str]
    role_hint: Optional[str]
    known: bool

    @property
    def all_symbols_upper(self) -> Set[str]:
        return {s.upper() for s in self.human_symbols} | {s.upper() for s in self.mouse_symbols}


class GeneAliasDB:
    """Fast SQLite-backed gene nomenclature & alias resolver for Human (HGNC+NCBI) and Mouse (MGI+NCBI)."""

    def __init__(self, sqlite_path: str):
        if not os.path.isfile(sqlite_path):
            raise FileNotFoundError(f"Gene alias SQLite DB not found: {sqlite_path}")
        self.sqlite_path = sqlite_path
        self._conn = sqlite3.connect(f"file:{sqlite_path}?mode=ro", uri=True)
        self._conn.row_factory = sqlite3.Row
        self._cache: Dict[str, GeneResolution] = {}
        self._ensg_cache: Dict[str, Tuple[str, str]] = {}
        self._official_upper: Set[str] = set()
        self._alias_upper_all: Set[str] = set()
        self._load_fast_sets()

    def _load_fast_sets(self) -> None:
        cur = self._conn.cursor()
        for row in cur.execute("SELECT symbol_upper FROM genes"):
            self._official_upper.add(row[0])
        for row in cur.execute("SELECT alias_upper FROM aliases"):
            self._alias_upper_all.add(row[0])
        for k in CURATED_COMMON_ALIASES:
            self._alias_upper_all.add(k)

    def close(self) -> None:
        self._conn.close()

    def lookup_ensembl(self, ensg_id: str) -> Optional[Tuple[str, str]]:
        """Map ENSG.../ENSMUSG... (with or without version) to (species, official_symbol)."""
        if not ensg_id:
            return None
        base = ensg_id.split(".")[0].strip()
        if base in self._ensg_cache:
            return self._ensg_cache[base]
        cur = self._conn.cursor()
        row = cur.execute(
            "SELECT species, official_symbol FROM genes WHERE ensembl_id = ? LIMIT 1",
            (base,),
        ).fetchone()
        if row:
            val = (row["species"], row["official_symbol"])
            self._ensg_cache[base] = val
            return val
        return None

    def _query_exact_or_norm(self, token: str) -> Tuple[Set[str], Set[str]]:
        human_syms: Set[str] = set()
        mouse_syms: Set[str] = set()
        if not token:
            return human_syms, mouse_syms

        up = token.strip().upper()
        norm = normalize_gene_token(token)

        if norm in CURATED_COMMON_ALIASES:
            h, m = CURATED_COMMON_ALIASES[norm]
            human_syms.add(h)
            mouse_syms.add(m)

        cur = self._conn.cursor()
        # 1. Exact official symbol match (highest priority)
        rows = cur.execute(
            "SELECT species, official_symbol FROM genes WHERE symbol_upper = ?",
            (up,),
        ).fetchall()
        for r in rows:
            if r["species"] == "human":
                human_syms.add(r["official_symbol"])
            elif r["species"] == "mouse":
                mouse_syms.add(r["official_symbol"])

        # 2. Exact alias match
        rows = cur.execute(
            "SELECT species, official_symbol FROM aliases WHERE alias_upper = ?",
            (up,),
        ).fetchall()
        for r in rows:
            if r["species"] == "human":
                human_syms.add(r["official_symbol"])
            elif r["species"] == "mouse":
                mouse_syms.add(r["official_symbol"])

        # 3. Normalized punctuation/Greek-stripped match (only if >=3 chars to avoid noise)
        if len(norm) >= 3:
            rows = cur.execute(
                "SELECT species, official_symbol FROM aliases WHERE alias_norm = ?",
                (norm,),
            ).fetchall()
            for r in rows:
                if r["species"] == "human":
                    human_syms.add(r["official_symbol"])
                elif r["species"] == "mouse":
                    mouse_syms.add(r["official_symbol"])

        # 4. Expand via ortholog table (so TP53 <-> Trp53, etc. stay linked)
        if human_syms and not mouse_syms:
            for hs in list(human_syms):
                for r in cur.execute(
                    "SELECT mouse_symbol FROM orthologs WHERE human_symbol = ?", (hs,)
                ).fetchall():
                    mouse_syms.add(r[0])
        if mouse_syms and not human_syms:
            for ms in list(mouse_syms):
                for r in cur.execute(
                    "SELECT human_symbol FROM orthologs WHERE mouse_symbol = ?", (ms,)
                ).fetchall():
                    human_syms.add(r[0])

        return human_syms, mouse_syms

    def resolve_gene(self, raw_name: str) -> GeneResolution:
        """Resolve any raw gene name/label (including prefixes/aliases) to canonical official symbols."""
        key = raw_name.strip()
        if key in self._cache:
            return self._cache[key]

        cleaned, sp_hint, role_hint = strip_reagent_affixes(key)

        # First try raw stripped token if different (protects real genes starting with h/m)
        raw_basic = key.strip(" -_:;()[].,")
        h_raw, m_raw = self._query_exact_or_norm(raw_basic)
        h_clean, m_clean = self._query_exact_or_norm(cleaned)

        # If raw_basic itself was an official symbol (e.g. "HIF1A", "MAPK1"), don't lose it to prefix stripping
        if raw_basic.upper() in self._official_upper:
            human_syms = h_raw | h_clean
            mouse_syms = m_raw | m_clean
            if sp_hint and raw_basic == key and raw_basic[0].isupper():
                sp_hint = None
        else:
            human_syms = h_clean if (h_clean or m_clean) else h_raw
            mouse_syms = m_clean if (h_clean or m_clean) else m_raw

        # Handle trailing numeric oligo suffix like "TP53-1" or "GAPDH_2" if unresolved
        if not (human_syms or mouse_syms):
            m_idx = re.match(r"^([A-Za-z][A-Za-z0-9\-]{1,})[-_\s]+(\d{1,2})$", cleaned)
            if m_idx:
                h2, m2 = self._query_exact_or_norm(m_idx.group(1))
                if h2 or m2:
                    cleaned = m_idx.group(1)
                    human_syms, mouse_syms = h2, m2

        res = GeneResolution(
            raw=raw_name,
            cleaned=cleaned or raw_basic,
            human_symbols=human_syms,
            mouse_symbols=mouse_syms,
            species_hint=sp_hint,
            role_hint=role_hint,
            known=bool(human_syms or mouse_syms),
        )
        self._cache[key] = res
        return res

    def is_known_gene_token(self, token: str) -> bool:
        """Fast check for whether a prose token is a real HGNC/MGI gene symbol or curated alias."""
        t = token.strip(" -_:;()[].,'\"")
        if len(t) < 2 or len(t) > 25:
            return False
        up = t.upper()
        if up in NON_GENE_STOPWORDS:
            return False
        if up.isdigit():
            return False
        if up in self._official_upper:
            return True
        norm = normalize_gene_token(t)
        if norm in CURATED_COMMON_ALIASES:
            return True
        if len(up) >= 3 and up in self._alias_upper_all:
            return True
        return False

    def is_housekeeping(self, gene_name: str) -> bool:
        if not gene_name:
            return False
        res = self.resolve_gene(gene_name)
        if res.cleaned.upper() in HOUSEKEEPING_GENES:
            return True
        return bool(res.all_symbols_upper & HOUSEKEEPING_GENES)

    def is_pseudogene_of(self, hit_symbol: str, claimed_res: GeneResolution) -> bool:
        """Detect processed pseudogene hits like GAPDHP14 for GAPDH or ACTBP2 for ACTB."""
        if not hit_symbol:
            return False
        hu = hit_symbol.upper()
        candidates = claimed_res.all_symbols_upper | {claimed_res.cleaned.upper()}
        for c in candidates:
            if len(c) >= 3 and re.match(rf"^{re.escape(c)}P\d+$", hu):
                return True
            if len(c) >= 3 and re.match(rf"^{re.escape(c)}-PS\d+$", hu):
                return True
        return False

    def is_same_gene(
        self,
        claimed_raw: str,
        hit_symbol: str,
        hit_ensg: Optional[str] = None,
        hit_species: Optional[str] = None,
    ) -> Tuple[bool, str]:
        """Determine whether a BLAST transcript hit matches the claimed target gene.

        Returns (matched: bool, match_reason: str).
        Handles HGNC/MGI official symbols, previous symbols, aliases, Ensembl IDs,
        and human-mouse ortholog equivalence (species mismatch is evaluated separately).
        """
        if not claimed_raw or not hit_symbol:
            return False, "empty"

        claimed_res = self.resolve_gene(claimed_raw)
        hit_clean = hit_symbol.strip()
        hit_up = hit_clean.upper()

        # 1. Exact direct match
        if claimed_res.cleaned.upper() == hit_up or claimed_raw.strip().upper() == hit_up:
            return True, "exact_symbol"

        # 2. Resolve hit gene via Ensembl ID and symbol
        hit_syms_upper: Set[str] = {hit_up}
        if hit_ensg:
            ensg_hit = self.lookup_ensembl(hit_ensg)
            if ensg_hit:
                hit_syms_upper.add(ensg_hit[1].upper())
        hit_res = self.resolve_gene(hit_clean)
        hit_syms_upper |= hit_res.all_symbols_upper

        # 3. Canonical intersection (covers aliases, previous symbols, and orthologs like TP53<->Trp53)
        claimed_syms_upper = claimed_res.all_symbols_upper | {claimed_res.cleaned.upper()}
        overlap = claimed_syms_upper & hit_syms_upper
        if overlap:
            if hit_up in claimed_res.all_symbols_upper:
                return True, f"alias_or_ortholog({sorted(overlap)[0]})"
            return True, f"canonical_overlap({sorted(overlap)[0]})"

        # 4. Normalized punctuation match (e.g. HLA-A vs HLAA, RNU6-1 vs RNU6)
        c_norm = normalize_gene_token(claimed_res.cleaned)
        h_norm = normalize_gene_token(hit_clean)
        if len(c_norm) >= 3 and c_norm == h_norm:
            return True, "normalized_symbol"

        # 5. Family/isoform prefix edge case for ambiguous short prose labels (e.g. "AKT" -> AKT1/2/3, "ERK" -> MAPK1/3)
        if c_norm in {"AKT", "PKB"} and hit_up in {"AKT1", "AKT2", "AKT3"}:
            return True, "gene_family_alias(AKT)"
        if c_norm == "ERK" and hit_up in {"MAPK1", "MAPK3"}:
            return True, "gene_family_alias(ERK)"
        if c_norm == "JNK" and hit_up in {"MAPK8", "MAPK9", "MAPK10"}:
            return True, "gene_family_alias(JNK)"
        if c_norm in {"NFKB", "NFKAPPAB"} and hit_up in {"NFKB1", "NFKB2", "RELA", "RELB", "REL"}:
            return True, "gene_family_alias(NFKB)"
        if c_norm == "PI3K" and hit_up.startswith("PIK3"):
            return True, "gene_family_alias(PI3K)"

        return False, "mismatch"
