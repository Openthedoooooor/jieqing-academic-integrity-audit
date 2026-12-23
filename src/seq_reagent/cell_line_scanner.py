#!/usr/bin/env python3
"""ICLAC Register of Misidentified Cell Lines Forensic Scanner.

Scans paper text / methods / supplementary documents against the local normalized
ICLAC Register (v14 JSON/SQLite), handling case/hyphen/space/O-vs-0 variations
(e.g. BEL-7402/BEL7402, L-02/LO2/HL-7702, SMMC-7721, BGC-823, MGC-803, SGC-7901,
HEp-2, KB) while applying strict token-boundary and context-aware false-positive
guards so short acronyms (e.g. '5 kb DNA', 'NF-kB', numbers like '222') NEVER
trigger false alarms.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional, Pattern, Set, Tuple

DEFAULT_ICLAC_JSON = "/home/auditor/data4/paper_audit/blast_db/iclac_register.json"

# Strong biological cell-culture context keywords required for short or ambiguous names
CELL_CONTEXT_RE = re.compile(
    r"(?:\b(?:cell\s*lines?|cells?|subline|cultured?|culture\s+medium|seeded|passaged|confluen\w*|"
    r"ATCC|CCTCC|DSMZ|ECACC|JCRB|Cell\s+Bank|Chinese\s+Academy\s+of\s+Sciences|"
    r"DMEM|RPMI[\-\s]?1640|MEM|F12|FBS|fetal\s+bovine\s+serum|penicillin|streptomycin|"
    r"transfect\w*|xenograft|nude\s+mice|tumor\s+cells?|cancer\s+cells?|normal\s+hepatic|"
    r"hepatoma|hepatocellular|gastric|cervical|carcinoma|adenocarcinoma|melanoma|sarcoma|"
    r"leukemia|lymphoma|glioma|glioblastoma|epithelial|endothelial|fibroblast|immortalized)\b|"
    r"细胞系|细胞株|细胞培养|传代|癌细胞|肝癌|胃癌|宫颈癌|转染|培养基|胎牛血清)",
    re.I,
)

# Explicit author disclosure / meta-science discussion context (reduces severity if author already knows)
DISCLOSURE_CONTEXT_RE = re.compile(
    r"(?:\b(?:misidentif\w*|cross[-\s]?contaminat\w*|contaminated\s+with|ICLAC|Cellosaurus|"
    r"HeLa\s+contaminat\w*|known\s+to\s+be\s+(?:HeLa|contaminated|misidentified)|"
    r"authentic\s+stock|STR\s+profil\w*\s+(?:revealed|showed|indicated)\s+contamination)\b|"
    r"交叉污染|误认细胞|错误鉴定)",
    re.I,
)

# Exclusions for 'KB' (kilobase / NF-kB / I-kB)
KB_FALSE_CONTEXT_RE = re.compile(
    r"(?:NF[-\s]?[κkK][Bb]|I[κkK][Bb]|\d+(?:\.\d+)?\s*k[bB]\b|\bk[bB]\s*(?:bp|DNA|RNA|fragment|band|ladder|marker|plasmid|vector|amplicon|product|transcript|deletion|insertion|region|upstream|downstream|promoter|intron|exon|/s|ps)\b)",
    re.I,
)

# v1.1 calibration guards: authentic HEK-293 / HEK293T cells & antibody/reagent catalog numbers (e.g. MA1-21315)
HEK293_SUFFIX_RE = re.compile(r"^[\-\s]?293", re.I)
HEK293_NEARBY_RE = re.compile(r"\bHEK[\-\s]?293[A-Za-z0-9\-]*\b", re.I)
CATALOG_SUFFIX_RE = re.compile(r"^[\-_]\d{3,}")
ANTIBODY_REAGENT_CONTEXT_RE = re.compile(
    r"\b(?:antibod(?:y|ies)|cat(?:alog)?\.?\s*(?:no\.?|#)?|Thermo\s*Fisher|Invitrogen|Sigma|"
    r"Abcam|Cell\s+Signaling|CST|Santa\s+Cruz|Proteintech|BioLegend|BD\s+Biosciences|"
    r"dilution|1:\d{2,4}|stained\s+overnight|primary\s+antibod|secondary\s+antibod)\b",
    re.I,
)
ADJACENT_CELL_NOUN_RE = re.compile(r"\b(?:cells?|cell\s+lines?|sublines?)\b", re.I)

# Common English words or lab tokens that collide with real ICLAC names
AMBIGUOUS_ENGLISH_OR_LAB_TOKENS: Set[str] = {
    "WISH", "KB", "EJ", "H4", "M1", "A2", "B6", "C3", "E2", "F2", "G2", "H7", "K1",
    "L2", "N1", "P1", "R1", "S1", "T1", "U2", "W2", "PACE", "FLOW", "ROSE", "BONE",
    "TANK", "BARK", "HERO", "DUKE", "INT", "CHANG", "LIVER", "BRAIN", "COLON", "LUNG",
    "OVARY", "SKIN", "BLOOD", "HEART", "KIDNEY", "TRUST", "SMART", "START", "POINT",
    "PRIME", "STAGE", "GRADE", "MOUSE", "HUMAN", "CLONE", "STOCK", "LINES", "CELLS",
    "BE", "CA", "CH", "CL", "CO", "CS", "DB", "DC", "DE", "DL", "DM", "EC", "EL", "EM",
    "ES", "FA", "FB", "FC", "FE", "FL", "FM", "GA", "GB", "GC", "GE", "GL", "GM", "GS",
    "HA", "HB", "HC", "HD", "HE", "HF", "HG", "HH", "HI", "HL", "HM", "HN", "HO", "HP",
    "HR", "HS", "HT", "HU", "IB", "IC", "IG", "IM", "IN", "IP", "IS", "IT", "JA", "JB",
    "JC", "JD", "JE", "JH", "JM", "JN", "JR", "JS", "JT", "JU", "KA", "KC", "KD", "KE",
    "KF", "KG", "KH", "KI", "KJ", "KK", "KL", "KM", "KN", "KO", "KP", "KR", "KS", "KT",
    "KU", "KV", "KW", "KY", "LA", "LB", "LC", "LD", "LE", "LF", "LG", "LH", "LI", "LK",
    "LL", "LM", "LN", "LO", "LP", "LR", "LS", "LT", "LU", "LV", "LW", "LY", "MA", "MB",
    "MC", "MD", "ME", "MF", "MG", "MH", "MI", "MJ", "MK", "ML", "MM", "MN", "MO", "MP",
    "MR", "MS", "MT", "MU", "MV", "MW", "MY", "NA", "NB", "NC", "ND", "NE", "NF", "NG",
    "NH", "NI", "NJ", "NK", "NL", "NM", "NN", "NO", "NP", "NR", "NS", "NT", "NU", "NV",
    "NW", "NY", "OA", "OB", "OC", "OD", "OE", "OF", "OG", "OH", "OI", "OK", "OL", "OM",
    "ON", "OP", "OR", "OS", "OT", "OU", "OV", "OW", "PA", "PB", "PC", "PD", "PE", "PF",
    "PG", "PH", "PI", "PJ", "PK", "PL", "PM", "PN", "PO", "PP", "PR", "PS", "PT", "PU",
    "PV", "PW", "PY", "RA", "RB", "RC", "RD", "RE", "RF", "RG", "RH", "RI", "RJ", "RK",
    "RL", "RM", "RN", "RO", "RP", "RR", "RS", "RT", "RU", "RV", "RW", "RY", "SA", "SB",
    "SC", "SD", "SE", "SF", "SG", "SH", "SI", "SJ", "SK", "SL", "SM", "SN", "SO", "SP",
    "SR", "SS", "ST", "SU", "SV", "SW", "SY", "TA", "TB", "TC", "TD", "TE", "TF", "TG",
    "TH", "TI", "TJ", "TK", "TL", "TM", "TN", "TO", "TP", "TR", "TS", "TT", "TU", "TV",
    "TW", "TY", "UA", "UB", "UC", "UD", "UE", "UF", "UG", "UH", "UI", "UK", "UL", "UM",
    "UN", "UP", "UR", "US", "UT", "UV", "UW", "VA", "VB", "VC", "VD", "VE", "VF", "VG",
    "VH", "VI", "VL", "VM", "VN", "VO", "VP", "VR", "VS", "VT", "VU", "WA", "WB", "WC",
    "WD", "WE", "WF", "WG", "WH", "WI", "WK", "WL", "WM", "WN", "WO", "WP", "WR", "WS",
    "WT", "WU", "WV", "WW", "WY", "YA", "YB", "YC", "YD", "YE", "YF", "YG", "YH", "YI",
    "YK", "YL", "YM", "YN", "YO", "YP", "YR", "YS", "YT", "YU", "YV", "YW", "ZA", "ZB",
    "ZC", "ZD", "ZE", "ZF", "ZG", "ZH", "ZI", "ZK", "ZL", "ZM", "ZN", "ZO", "ZP", "ZR",
    "ZS", "ZT", "ZU", "ZV", "ZW", "ZY",
    # Also biological gene/protein/reagent collisions
    "HES", "Hela", "GFP", "B16", "293", "3T3", "CHO", "COS", "RAW", "MDCK",
    "T1", "T2", "T3", "T4", "M2", "M3", "M4", "B1", "B2", "C1", "C2", "A1", "A3", "A4",
    "N2", "D1", "D2", "E1", "F1", "G1", "H1", "H2", "H3", "K2", "L1", "L3", "P2", "S2",
    "U1", "W1", "CL1", "CL2", "GM1", "HS1", "HS2", "PC1", "PC2", "ST1", "ST2", "TS1",
    "MT1", "MT2", "MT3", "CA1", "CA2", "CA3", "PA1", "PA2", "NOI", "RAM", "RPM", "SEM",
    "SD", "SE", "CI", "OR", "HR", "RR", "OS", "DFS", "PFS", "PBS", "FBS", "PCR", "DNA",
    "RNA", "STR", "SNP", "CNV", "WES", "WGS", "GEO", "SRA", "TCGA", "GO", "KEGG", "ELISA",
    "FACS", "IHC", "WB", "IF", "HE", "IP", "CHIP", "MTT", "EDU", "TUNEL", "DAPI", "FITC",
    "CCK8", "DMSO", "EDTA", "TRIS", "SDS", "PAGE", "BSA", "RPMI", "DMEM", "MEM", "HBSS",
    "ATP", "ADP", "AMP", "GTP", "GDP", "NAD", "NADH", "FAD", "ROS", "NOS", "COX", "LOX",
    "SOD", "CAT", "GSH", "MDA", "ALT", "AST", "ALP", "GGT", "LDH", "CK", "BUN", "CRE",
    "HDL", "LDL", "VLDL", "BMI", "SBP", "DBP", "ECG", "EEG", "MRI", "CT", "PET", "SPECT",
    "HIV", "HBV", "HCV", "HPV", "EBV", "CMV", "HSV", "RSV", "SARS", "MERS", "ZIKA",
    "IL1", "IL2", "IL4", "IL6", "IL8", "IL10", "IL12", "IL17", "TNF", "IFN", "TGF", "EGF",
    "FGF", "NGF", "PDGF", "VEGF", "IGF", "HGF", "CSF", "EPO", "TPO", "GDF", "BMP", "WNT",
    "SHH", "NOTCH", "MAPK", "ERK", "JNK", "AKT", "MTOR", "AMPK", "PKA", "PKB", "PKC",
    "STAT", "JAK", "NFKB", "AP1", "CREB", "MYC", "FOS", "JUN", "RAS", "RAF", "MEK", "SRC",
    "ABL", "BTK", "SYK", "LCK", "FYN", "YES", "LYN", "HCK", "FGR", "BLK", "PI3K", "PTEN",
    "TP53", "P53", "P21", "P27", "P16", "RB1", "ATM", "ATR", "CHK1", "CHK2", "BRCA1", "BRCA2",
    "BCL2", "BAX", "BAK", "BAD", "BID", "BIM", "PUMA", "NOXA", "MCL1", "XIAP", "CASP",
    "CD3", "CD4", "CD8", "CD14", "CD19", "CD20", "CD25", "CD28", "CD31", "CD34", "CD44",
    "CD45", "CD56", "CD68", "CD80", "CD86", "CD133", "PD1", "PDL1", "CTLA4", "TIM3", "LAG3",
    "HLA", "MHC", "TCR", "BCR", "IGG", "IGM", "IGA", "IGE", "IGD", "TLR", "NLR", "RIG",
    "STING", "CGAS", "NLRP3", "ASC", "GSDMD", "GPX4", "SLC", "ABC", "CYP", "UGT", "SULT",
    "MMP", "TIMP", "ADAM", "ICAM", "VCAM", "PECAM", "SELE", "SELP", "SELL", "ITGA", "ITGB",
    "COL1", "COL2", "COL3", "COL4", "FN1", "LN1", "VTN", "SPP1", "POSTN", "TNC", "THBS1",
    "KRT", "VIM", "DES", "GFAP", "NES", "SOX2", "OCT4", "NANOG", "KLF4", "LIN28", "SALL4",
    "FOXP3", "GATA3", "TBET", "RORGT", "BCL6", "IRF4", "PRDM1", "PAX5", "EBF1", "TCF1",
    "LEF1", "ZEB1", "ZEB2", "SNAI1", "SNAI2", "TWIST", "CDH1", "CDH2", "TJP1", "OCLN", "CLDN",
    "HIF1", "HIF2", "VHL", "PHD", "FIH", "EPAS1", "ARNT", "NRF2", "KEAP1", "HO1", "NQO1",
    "PERK", "IRE1", "ATF4", "ATF6", "XBP1", "CHOP", "BIP", "GRP78", "HSP70", "HSP90", "HSP27",
    "LC3", "P62", "ATG5", "ATG7", "BECN1", "ULK1", "PINK1", "PRKN", "DRP1", "MFN1", "MFN2",
    "OPA1", "TFAM", "PGC1", "SIRT1", "SIRT3", "HDAC", "HAT", "DNMT", "TET1", "TET2", "EZH2",
    "SUZ12", "EED", "KMT2", "KDM", "METTL3", "METTL14", "WTAP", "FTO", "ALKBH5", "YTHDF",
    "DROSHA", "DGCR8", "DICER", "AGO2", "XPO5", "TRBP", "PACT", "ADAR1", "APOBEC",
    "HUVEC", "PBMC", "MSC", "ESC", "IPSC", "NSC", "HSC", "DC", "NK", "TREG", "TH1", "TH2",
    "TH17", "MDSC", "CAF", "TAM", "TAN", "TIL", "CTC", "CSC", "EV", "EXO", "MV",
    "USA", "UK", "EU", "CN", "JP", "KR", "DE", "FR", "IT", "ES", "CA", "AU", "NZ", "CH",
    "SE", "NO", "DK", "FI", "NL", "BE", "AT", "PL", "CZ", "HU", "RU", "IN", "BR", "MX",
    "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC",
    "MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN",
    "FIG", "TAB", "REF", "EQ", "SEC", "APP", "SUP", "VOL", "NO", "PP", "ED", "ET", "AL",
    "VS", "IE", "EG", "CF", "NB", "PS", "ETC", "NA", "ND", "NS", "NT", "NR",
    "MAX", "MIN", "AVG", "STD", "VAR", "COV", "COR", "AUC", "ROC", "PRC", "FDR", "FWER",
    "ANOVA", "MANOVA", "ANCOVA", "PCA", "TSNE", "UMAP", "SVM", "CNN", "RNN", "LSTM", "GAN",
    "LLM", "GPT", "BERT", "CLIP", "YOLO", "SIFT", "RANSAC", "NCC", "SSIM", "PSNR", "MSE",
    "RMSE", "MAE", "MAPE", "R2", "AIC", "BIC", "MLE", "MAP", "MCMC", "EM", "SGD", "ADAM",
    "CPU", "GPU", "TPU", "RAM", "ROM", "SSD", "HDD", "USB", "LAN", "WAN", "HTTP", "HTTPS",
    "FTP", "SSH", "API", "REST", "JSON", "XML", "HTML", "CSS", "SQL", "CSV", "TSV", "PDF",
    "DOCX", "XLSX", "PNG", "JPG", "JPEG", "TIFF", "SVG", "EPS", "BAM", "SAM", "VCF", "BED",
    "GTF", "GFF", "FASTA", "FASTQ", "BLAST", "BWA", "STAR", "HISAT", "BOWTIE", "SALMON",
}


@dataclass
class CellLineHit:
    canonical_name: str
    matched_text: str
    registration_id: str
    iclac_table: str                  # "no_authentic_stock" | "authentic_stock_known"
    cellosaurus_ac: str
    claimed_species: str
    claimed_cell_type: str
    contaminating_cell_line: str
    actual_species: str
    actual_cell_type: str
    contaminant_cellosaurus_ac: str
    pubmed_id: str
    reported_by: str
    occurrence_count: int
    has_cell_context: bool
    disclosed_by_author: bool
    tier: str                         # "L2" | "L3"
    confidence: float
    source_file: str
    context_snippets: List[str] = field(default_factory=list)
    summary_zh: str = ""


def _build_variant_regex(variant: str) -> Tuple[Pattern[str], str]:
    """Compile a boundary-safe regex for a cell line variant and classify strictness mode.

    Modes:
      - 'numeric': purely digits (e.g. '222', '183') -> must appear directly adjacent to 'cell(s)' / 'cell line'
      - 'strict_kb': exact uppercase 'KB' with cell context and negative guard against 'kb' / 'NF-kB'
      - 'context_required': short (<=4 alnum) or ambiguous word -> requires cell-culture context within +-150 chars
      - 'distinctive': >=5 alnum containing both letters & digits (e.g. SMMC-7721, BEL-7402, BGC-823)
    """
    v = variant.strip()
    norm = re.sub(r"[^A-Za-z0-9]", "", v)
    up_norm = norm.upper()

    if up_norm == "KB":
        # Strictly uppercase KB only!
        pat = re.compile(r"(?<![A-Za-z0-9\-])KB(?![A-Za-z0-9\-])")
        return pat, "strict_kb"

    if up_norm == "HEK":
        # v1.1 calibration: never match authentic HEK-293 / HEK293T / HEK 293 cells as ICLAC-00063 ('HEK')
        pat = re.compile(r"(?<![A-Za-z0-9\-])HEK(?![\-\s]?293|[A-Za-z0-9])")
        return pat, "strict_hek"

    if norm.isdigit():
        pat = re.compile(
            rf"(?:\bcell\s+lines?\s+{re.escape(v)}\b|\b{re.escape(v)}\s+(?:cell\s+lines?|cells?)\b)",
            re.I,
        )
        return pat, "numeric"

    # Build hyphen/space-tolerant pattern between letter/digit groups
    # e.g., "BEL-7402" -> "BEL[\-\s]?7402", "L-02" -> "L[\-\s]?[0O]2"
    parts = re.split(r"[\-\s_/]+", v)
    escaped_parts = []
    for p in parts:
        if not p:
            continue
        ep = re.escape(p)
        escaped_parts.append(ep)
    if len(escaped_parts) > 1:
        body = r"[\-\s]?".join(escaped_parts)
    else:
        # Allow optional hyphen/space at letter<->digit boundary for single-token variants like "BEL7402" or "SMMC7721"
        body = re.escape(v)
        m_split = re.match(r"^([A-Za-z]{2,})(\d{2,}[A-Za-z]?)$", v)
        if m_split:
            body = rf"{re.escape(m_split.group(1))}[\-\s]?{re.escape(m_split.group(2))}"

    # Special O/0 equivalence for L-02 / LO2
    if up_norm in ("L02", "LO2"):
        body = r"L[\-\s]?[0O]2"

    # Determine strictness
    has_letter = bool(re.search(r"[A-Za-z]", norm))
    has_digit = bool(re.search(r"\d", norm))

    if len(norm) <= 4 or up_norm in AMBIGUOUS_ENGLISH_OR_LAB_TOKENS or (has_letter and not has_digit and len(norm) <= 8):
        mode = "context_required"
        # Short tokens require exact or case-preserved match where appropriate (e.g. WISH uppercase, L-02/LO2)
        flags = 0 if (len(norm) <= 3 and v.isupper()) else re.I
    else:
        mode = "distinctive"
        flags = re.I

    pat = re.compile(rf"(?<![A-Za-z0-9]){body}(?![A-Za-z0-9])", flags)
    return pat, mode


class ICLACScanner:
    """Scans scientific text against the local normalized ICLAC Register."""

    def __init__(self, iclac_json_path: str = DEFAULT_ICLAC_JSON):
        if not os.path.isfile(iclac_json_path):
            raise FileNotFoundError(f"ICLAC register JSON not found: {iclac_json_path}")
        with open(iclac_json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.source_file = data.get("source_file", os.path.basename(iclac_json_path))
        self.records: List[Dict[str, Any]] = data.get("records", [])
        self._compiled: List[Tuple[Dict[str, Any], str, Pattern[str], str]] = []
        self._compile_patterns()

    def _compile_patterns(self) -> None:
        # Skip overly dangerous 1-char or pure-punctuation names; index all >=2 char variants
        seen_pat: Set[Tuple[str, str]] = set()
        for rec in self.records:
            cid = rec.get("registration_id") or rec.get("canonical_name")
            for v in rec.get("variants", []):
                v_clean = v.strip()
                norm = re.sub(r"[^A-Za-z0-9]", "", v_clean)
                if len(norm) < 2:
                    continue
                # Skip ultra-short 2-char tokens except 'KB' (which has custom strict_kb guard)
                if len(norm) == 2 and norm.upper() != "KB":
                    continue
                # Skip if exact collision with major non-cell-line abbreviations like PCR/DNA/RNA/PBS/GFP/TP53
                if norm.upper() in AMBIGUOUS_ENGLISH_OR_LAB_TOKENS and norm.upper() not in ("KB", "WISH", "L02", "LO2"):
                    # Only skip if purely alphabetic common lab/gene token; numeric-containing ones like T24 still get context_required
                    if not re.search(r"\d", norm):
                        continue
                key = (cid, norm.upper())
                if key in seen_pat:
                    continue
                seen_pat.add(key)
                pat, mode = _build_variant_regex(v_clean)
                self._compiled.append((rec, v_clean, pat, mode))

    def scan_text(self, text: str, source_file: str = "<text>") -> List[CellLineHit]:
        """Scan a single text string for ICLAC misidentified cell lines."""
        if not text or len(text) < 4:
            return []

        # Aggregate hits by registration_id / canonical_name
        agg: Dict[str, Dict[str, Any]] = {}

        for rec, variant, pat, mode in self._compiled:
            for m in pat.finditer(text):
                s, e = m.start(), m.end()
                matched_str = m.group(0)
                ctx_narrow = text[max(0, s - 160):min(len(text), e + 160)]
                ctx_wide = text[max(0, s - 260):min(len(text), e + 260)]

                if mode == "strict_kb":
                    # Must NOT be kilobase or NF-kB / I-kB
                    local_kb = text[max(0, s - 20):min(len(text), e + 30)]
                    if KB_FALSE_CONTEXT_RE.search(local_kb):
                        continue
                    if not CELL_CONTEXT_RE.search(ctx_narrow):
                        continue
                elif mode == "strict_hek":
                    # Must NOT be HEK-293 / HEK293T or shortened reference in a HEK-293 paragraph
                    if HEK293_SUFFIX_RE.match(text[e:min(len(text), e + 12)]):
                        continue
                    if HEK293_NEARBY_RE.search(ctx_wide):
                        continue
                    if not CELL_CONTEXT_RE.search(ctx_narrow):
                        continue
                    if not ADJACENT_CELL_NOUN_RE.search(text[max(0, s - 30):min(len(text), e + 30)]):
                        continue
                elif mode == "context_required":
                    # v1.1 calibration: reject catalog numbers (e.g. ThermoFisher MA1-21315) & antibody contexts
                    if CATALOG_SUFFIX_RE.match(text[e:min(len(text), e + 12)]):
                        continue
                    if not CELL_CONTEXT_RE.search(ctx_narrow):
                        continue
                    if ANTIBODY_REAGENT_CONTEXT_RE.search(text[max(0, s - 120):min(len(text), e + 80)]):
                        if not ADJACENT_CELL_NOUN_RE.search(text[max(0, s - 25):min(len(text), e + 25)]):
                            continue
                    # Extra guard for WISH: avoid lowercase English verb/noun "wish"
                    if variant.upper() == "WISH" and matched_str != "WISH":
                        continue
                elif mode == "distinctive":
                    # Guard against grant numbers / catalog numbers / postal codes if zero bio context anywhere near
                    # For highly distinctive names (e.g. SMMC-7721, BEL-7402, BGC-823), allow even in short tables
                    local_pre = text[max(0, s - 30):s]
                    if re.search(r"(?:grant|fund|project|patent|catalog|cat\.?\s*no|zip|doi|issn|isbn)\s*[:#]?\s*$", local_pre, re.I):
                        continue

                has_cell_ctx = bool(CELL_CONTEXT_RE.search(ctx_narrow))
                disclosed = bool(DISCLOSURE_CONTEXT_RE.search(ctx_wide))
                snippet = ctx_narrow.replace("\n", " ").strip()
                snippet = re.sub(r"\s+", " ", snippet)

                reg_key = rec.get("registration_id") or rec.get("canonical_name")
                if reg_key not in agg:
                    agg[reg_key] = {
                        "rec": rec,
                        "matched_texts": [],
                        "spans": set(),
                        "has_cell_context": False,
                        "disclosed_by_author": False,
                        "snippets": [],
                    }
                entry = agg[reg_key]
                # Deduplicate overlapping span hits from multiple variants of same record
                if any(abs(s - prev_s) < 5 for prev_s in entry["spans"]):
                    continue
                entry["spans"].add(s)
                entry["matched_texts"].append(matched_str)
                entry["has_cell_context"] = entry["has_cell_context"] or has_cell_ctx
                entry["disclosed_by_author"] = entry["disclosed_by_author"] or disclosed
                if len(entry["snippets"]) < 4:
                    entry["snippets"].append(snippet[:260])

        hits: List[CellLineHit] = []
        for entry in agg.values():
            rec = entry["rec"]
            table = rec.get("iclac_table", "no_authentic_stock")
            disclosed = entry["disclosed_by_author"]
            has_ctx = entry["has_cell_context"]

            # Severity tiering aligned with Phase 1 taxonomy & scientific rigor:
            # Table 1 (no authentic stock exists, e.g. SMMC-7721/BEL-7402 = HeLa) used uncritically -> L2
            # Table 2 (authentic stock exists) or explicitly disclosed by author -> L3
            if table == "no_authentic_stock" and not disclosed:
                tier = "L2"
                conf = 0.96 if has_ctx else 0.88
            else:
                tier = "L3"
                conf = 0.80 if has_ctx else 0.70

            cname = rec.get("canonical_name", "")
            matched_disp = entry["matched_texts"][0]
            contam = rec.get("contaminating_cell_line", "Unknown")
            claimed_type = rec.get("claimed_cell_type", "")
            actual_type = rec.get("actual_cell_type", "")
            table_zh = "Table 1（无已知真实原始株）" if table == "no_authentic_stock" else "Table 2（存在部分真实株但高风险交叉污染）"
            disc_note = "（注：上下文检测到作者提及污染/鉴定背景，建议核实）" if disclosed else "（文中未见对该细胞系交叉污染的明确说明）"

            summary_zh = (
                f"检测到 ICLAC 登记误认/交叉污染细胞系 `{cname}`（文中写作 `{matched_disp}`，共出现 {len(entry['spans'])} 次；"
                f"登记号 {rec.get('registration_id', '')}，{table_zh}）："
                f"常被误用作「{claimed_type}」，实际已被证实为 `{contam}`（{actual_type}）污染/替代{disc_note}。"
            )

            hits.append(
                CellLineHit(
                    canonical_name=cname,
                    matched_text=matched_disp,
                    registration_id=rec.get("registration_id", ""),
                    iclac_table=table,
                    cellosaurus_ac=rec.get("cellosaurus_ac", ""),
                    claimed_species=rec.get("claimed_species", ""),
                    claimed_cell_type=claimed_type,
                    contaminating_cell_line=contam,
                    actual_species=rec.get("actual_species", ""),
                    actual_cell_type=actual_type,
                    contaminant_cellosaurus_ac=rec.get("contaminant_cellosaurus_ac", ""),
                    pubmed_id=rec.get("pubmed_id", ""),
                    reported_by=rec.get("reported_by", ""),
                    occurrence_count=len(entry["spans"]),
                    has_cell_context=has_ctx,
                    disclosed_by_author=disclosed,
                    tier=tier,
                    confidence=conf,
                    source_file=source_file,
                    context_snippets=entry["snippets"],
                    summary_zh=summary_zh,
                )
            )

        hits.sort(key=lambda h: (0 if h.tier == "L2" else 1, -h.occurrence_count, h.canonical_name))
        return hits

    def scan_file_texts(self, file_texts: Dict[str, str]) -> List[CellLineHit]:
        """Scan a mapping of {filepath: text} and merge hits per cell line."""
        all_hits: List[CellLineHit] = []
        for fp, txt in file_texts.items():
            all_hits.extend(self.scan_text(txt, source_file=fp))
        return all_hits


def main() -> None:
    parser = argparse.ArgumentParser(description="Scan text or paper files for ICLAC misidentified cell lines.")
    parser.add_argument("inputs", nargs="+", help="Text/PDF/DOCX/XLSX files to scan.")
    parser.add_argument("--iclac-json", default=DEFAULT_ICLAC_JSON)
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    from extract_sequences import extract_from_inputs

    scanner = ICLACScanner(args.iclac_json)
    _, file_texts, _ = extract_from_inputs(args.inputs, gene_db=None)
    hits = scanner.scan_file_texts(file_texts)
    payload = {
        "iclac_source": scanner.source_file,
        "files_scanned": list(file_texts.keys()),
        "total_hits": len(hits),
        "hits": [asdict(h) for h in hits],
    }
    s = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(s)
    else:
        print(s)


if __name__ == "__main__":
    main()
