#!/usr/bin/env python3
"""
excel_formula_rng_hunter.py
---------------------------
Ultra-deep ZIP/XML + openpyxl + xlrd + CSV/TSV forensic scanner for:
  - Detector F1 (L1 Smoking Gun): RNG & inverse-CDF formula leaks inside raw OOXML
    <f> tags, shared formulas, definedNames, calcChain.xml, or literal CSV cells.
  - Detector F2 (L1/L2): Suspicious cross-cell fabrication formulas (hardcoded additive
    or multiplicative perturbation of sibling measurements, tweaked stats formulas,
    external workbook links, and formula cached-value <v> contradictions).
  - Detector F3 (L1/L2): Hidden/veryHidden sheets, hidden rows/cols carrying numeric
    payloads, cell/threaded comments with tampering keywords, and docProps provenance.
  - Detector F4 (L1/L2): Post-Paste "Copy + Random Jitter" detector (box-uniform diff/ratio
    kurtosis & range/std bounds, discrete RANDBETWEEN grid quantization) and Constant-CV
    fabrication detector across experimental replicate groups.

Author: Agent 11 (Formula-Leak, RNG-Fabrication & Synthetic-Omics Fraud Hunter)
"""

from __future__ import annotations

import ast
import csv
import gzip
import json
import math
import os
import re
import warnings
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from scipy import stats

try:
    import openpyxl
except ImportError:
    openpyxl = None

try:
    import xlrd
except ImportError:
    xlrd = None

warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=RuntimeWarning)

# ---------------------------------------------------------------------------
# Data structures
# ---------------------------------------------------------------------------

SEVERITY_RANK = {
    "L1_SMOKING_GUN": 3,
    "L2_NEEDS_INSPECTION": 2,
    "INFO_BENIGN": 1,
    "INFO": 0,
}


@dataclass
class Finding:
    detector: str            # F1_RNG_FORMULA, F2a_PERTURB_FORMULA, F2b_STAT_TWEAK, F2c_EXT_LINK, F2d_CACHE_MISMATCH, F3_HIDDEN, F3_COMMENT, F4a_JITTER_CLONE, F4b_CONSTANT_CV
    severity: str            # L1_SMOKING_GUN, L2_NEEDS_INSPECTION, INFO_BENIGN
    file: str
    sheet: str
    location: str            # e.g. "C4", "C2:C15", "col_B vs col_C"
    summary: str
    evidence: Dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Regex patterns & Excel utilities
# ---------------------------------------------------------------------------

COL_ROW_RE = re.compile(r"^\$?([A-Za-z]{1,3})\$?(\d+)$")
CELL_REF_IN_FORMULA_RE = re.compile(
    r"(?:(?:'[^']+'|[A-Za-z0-9_.\u4e00-\u9fff]+)!)?\$?([A-Za-z]{1,3})\$?(\d+)(?!\s*\()"
)
RANGE_REF_RE = re.compile(
    r"(?:(?:'([^']+)'|([A-Za-z0-9_.\u4e00-\u9fff]+))!)?\$?([A-Za-z]{1,3})\$?(\d+):\$?([A-Za-z]{1,3})\$?(\d+)"
)
FUNC_CALL_RE = re.compile(r"\b(?:_xlfn\.|_xlws\.)?([A-Z][A-Z0-9_.]+)\s*\(", re.IGNORECASE)

# Detector F1: direct RNG functions
RNG_DIRECT_RE = re.compile(
    r"\b(?:_xlfn\.|_xlws\.)?(RAND|RANDBETWEEN|RANDARRAY)\s*\(", re.IGNORECASE
)
# Detector F1: inverse distribution functions
INV_DIST_RE = re.compile(
    r"\b(?:_xlfn\.|_xlws\.)?"
    r"(NORM\.?INV|NORMS\.?INV|NORM\.S\.INV|LOGNORM\.?INV|T\.?INV(?:\.2T)?|"
    r"BETA\.?INV|GAMMA\.?INV|F\.?INV(?:\.RT)?|CHI(?:SQ)?\.?INV(?:\.RT)?|BINOM\.?INV)\s*\(",
    re.IGNORECASE,
)

# Legitimate CI alpha literals inside T.INV / NORM.S.INV
CI_ALPHA_RE = re.compile(
    r"(?:T\.?INV(?:\.2T)?|NORM\.?S\.?INV|NORMSINV)\s*\(\s*"
    r"(?:0?\.05|0?\.025|0?\.01|0?\.005|0?\.95|0?\.975|0?\.99|0?\.995|1\s*-\s*0?\.05(?:/2)?)",
    re.IGNORECASE,
)

# External workbook link regex inside formulas
EXT_LINK_RE = re.compile(
    r"(\[[^\]]+\.(?:xlsx?|xlsm|xlsb|csv)\]|'[^']*\[[^\]]+\][^']*'|[A-Za-z]:\\[^'\"]+\.(?:xlsx?|xlsm)|file:///[^'\"]+)",
    re.IGNORECASE,
)
EXT_BRACKET_INDEX_RE = re.compile(r"\[\d+\][A-Za-z0-9_ ]+!")

# Benign Excel functions
BENIGN_FUNCS = {
    "AVERAGE", "AVERAGEA", "AVERAGEIF", "AVERAGEIFS",
    "STDEV", "STDEVA", "STDEV.S", "STDEV.P", "STDEVP",
    "VAR", "VARA", "VAR.S", "VAR.P", "VARP",
    "SUM", "SUMIF", "SUMIFS", "SUMPRODUCT", "SUMSQ", "SUBTOTAL", "AGGREGATE",
    "MEDIAN", "MIN", "MINIFS", "MAX", "MAXIFS", "COUNT", "COUNTA", "COUNTIF", "COUNTIFS", "COUNTBLANK",
    "PERCENTILE", "PERCENTILE.INC", "PERCENTILE.EXC", "QUARTILE", "QUARTILE.INC", "QUARTILE.EXC",
    "RANK", "RANK.EQ", "RANK.AVG", "LARGE", "SMALL", "MODE", "MODE.SNGL", "FREQUENCY",
    "CORREL", "PEARSON", "RSQ", "SLOPE", "INTERCEPT", "FORECAST", "FORECAST.LINEAR", "TREND", "LINEST", "STEYX",
    "TTEST", "T.TEST", "FTEST", "F.TEST", "CHITEST", "CHISQ.TEST", "ZTEST", "Z.TEST",
    "CONFIDENCE", "CONFIDENCE.T", "CONFIDENCE.NORM", "T.DIST", "T.DIST.2T", "NORM.DIST", "NORM.S.DIST",
    "GEOMEAN", "HARMEAN", "TRIMMEAN", "DEVSQ", "AVEDEV", "SKEW", "KURT", "STANDARDIZE",
    "SQRT", "ABS", "ROUND", "ROUNDUP", "ROUNDDOWN", "MROUND", "INT", "TRUNC", "CEILING", "FLOOR", "SIGN", "MOD",
    "POWER", "EXP", "LN", "LOG", "LOG10", "LOG2", "PI", "SIN", "COS", "TAN", "ASIN", "ACOS", "ATAN", "ATAN2",
    "RADIANS", "DEGREES", "PRODUCT", "QUOTIENT", "FACT", "COMBIN",
    "IF", "IFS", "IFERROR", "IFNA", "ISNA", "ISERROR", "ISBLANK", "ISNUMBER", "ISTEXT", "AND", "OR", "NOT", "TRUE", "FALSE",
    "INDEX", "MATCH", "VLOOKUP", "HLOOKUP", "XLOOKUP", "LOOKUP", "OFFSET", "INDIRECT", "CHOOSE", "TRANSPOSE",
    "ROW", "ROWS", "COLUMN", "COLUMNS", "ADDRESS", "AREAS",
    "LEN", "LEFT", "RIGHT", "MID", "CONCAT", "CONCATENATE", "TEXTJOIN", "TEXT", "VALUE", "TRIM", "CLEAN",
    "SUBSTITUTE", "REPLACE", "FIND", "SEARCH", "UPPER", "LOWER", "PROPER", "EXACT", "REPT", "CHAR", "CODE",
    "UNIQUE", "FILTER", "SORT", "SORTBY", "SEQUENCE", "LET", "LAMBDA",
    "DATE", "YEAR", "MONTH", "DAY", "HOUR", "MINUTE", "SECOND", "DATEDIF", "TODAY", "NOW",
    "NA", "ERROR.TYPE", "CELL", "INFO", "N", "T",
}

STAT_FUNCS_RE = re.compile(
    r"\b(?:_xlfn\.)?(AVERAGE|MEDIAN|STDEV(?:\.[SP]|P|A)?|VAR(?:\.[SP]|P|A)?|TTEST|T\.TEST|SEM)\s*\(",
    re.IGNORECASE,
)

# Tampering comment keywords (English + Chinese)
COMMENT_SUSPICIOUS_RE = re.compile(
    r"(?:\brand(?:om|between)?\b|\bfake\b|\bfabricat|\bmake\s+up\b|\bmade\s+up\b|"
    r"\btweak|\badjust(?:ed|ment)?\b|\bmodify|\bmodified\b|\bbump\b|\bfudge\b|"
    r"\bmanipulat|\boutlier|\bremove(?:d)?\s+(?:point|sample|replicate|outlier|data)|\bdelete(?:d)?\s+(?:point|sample|replicate|outlier)|"
    r"\bp\s*[<≤]\s*0\.05|\bmake\s+(?:it\s+)?sig(?:nificant)?|\bartificial|\bsynthetic|\bjitter|"
    r"造假|编造|伪造|篡改|改数据|修改数据|改一下|微调|调一下|调大|调小|凑显著|凑p值|随机生成|随机数|删掉异常|剔除异常|假数据)",
    re.IGNORECASE,
)

COMMENT_SMOKING_RE = re.compile(
    r"(?:\brand(?:between|array)?\b|\bfake\s+data|\bfabricat|\bfudge\b|\bmake\s+it\s+sig|"
    r"造假|伪造|编造|篡改|假数据|凑显著|凑p值|随机生成)",
    re.IGNORECASE,
)

AXIS_HEADER_RE = re.compile(
    r"(?:^|\b)(?:time|day|days|hour|hours|hr|hrs|min|mins|sec|secs|week|weeks|month|year|"
    r"conc|concentration|dose|dosage|dilution|cycle|cycles|frame|index|idx|id|no\.?|num|number|"
    r"step|bin|pos|position|coord|wavelength|nm|mz|m/z|rt|retention|temp|temperature|voltage|mv|hz|freq|age|bp|kb|mb)(?:\b|$)",
    re.IGNORECASE,
)

# Standard unit-conversion multipliers that are completely benign
STANDARD_MULT_FACTORS = {
    -1.0, 1.0, 2.0, 0.5, 4.0, 0.25, 10.0, 0.1, 100.0, 0.01,
    1000.0, 0.001, 1e4, 1e-4, 1e5, 1e-5, 1e6, 1e-6, 1e9, 1e-9,
    24.0, 60.0, 3600.0, 1.0 / 60.0, 1.0 / 24.0, 1.0 / 3600.0,
    7.0, 12.0, 30.0, 365.0, 180.0, math.pi, 2.0 * math.pi,
    1.96, 2.576, 3.0, 1.0 / 3.0,
}

STANDARD_ADD_OFFSETS = {
    0.0, 1.0, -1.0, 100.0, -100.0, 273.15, -273.15, 273.0, -273.0, 32.0, -32.0, 0.5, -0.5,
}


def col_to_idx(col_str: str) -> int:
    idx = 0
    for ch in col_str.upper():
        idx = idx * 26 + (ord(ch) - ord("A") + 1)
    return idx


def idx_to_col(idx: int) -> str:
    res = []
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        res.append(chr(ord("A") + rem))
    return "".join(reversed(res))


def parse_cell_ref(ref: str) -> Optional[Tuple[int, int]]:
    m = COL_ROW_RE.match(ref.strip())
    if not m:
        return None
    return col_to_idx(m.group(1)), int(m.group(2))


def translate_shared_formula(formula: str, base_ref: str, target_ref: str) -> str:
    """Translate relative cell references in a shared Excel formula from base_ref to target_ref."""
    b = parse_cell_ref(base_ref)
    t = parse_cell_ref(target_ref)
    if not b or not t or b == t:
        return formula
    dc = t[0] - b[0]
    dr = t[1] - b[1]

    # Match optional sheet prefix + cell reference not followed by '('
    token_re = re.compile(
        r"(\"[^\"]*\")|"
        r"((?:(?:'[^']+'|[A-Za-z0-9_.\u4e00-\u9fff]+)!)?)"
        r"(\$?)([A-Za-z]{1,3})(\$?)(\d+)(?!\s*\()"
    )

    def _repl(m: re.Match) -> str:
        if m.group(1) is not None:
            return m.group(1)  # string literal untouched
        prefix, abs_c, col_s, abs_r, row_s = m.group(2), m.group(3), m.group(4), m.group(5), m.group(6)
        c_idx = col_to_idx(col_s)
        r_idx = int(row_s)
        if not abs_c:
            c_idx = max(1, c_idx + dc)
        if not abs_r:
            r_idx = max(1, r_idx + dr)
        return f"{prefix}{abs_c}{idx_to_col(c_idx)}{abs_r}{r_idx}"

    return token_re.sub(_repl, formula)


def is_close_to_any(val: float, candidates: set, tol: float = 1e-4) -> bool:
    for c in candidates:
        if abs(val - c) <= tol * max(1.0, abs(c)):
            return True
    return False


# ---------------------------------------------------------------------------
# Safe deterministic Excel formula evaluator (for Detector F2d)
# ---------------------------------------------------------------------------

NON_DETERMINISTIC_OR_COMPLEX_RE = re.compile(
    r"\b(?:_xlfn\.)?(?:RAND|RANDBETWEEN|RANDARRAY|NOW|TODAY|OFFSET|INDIRECT|VLOOKUP|HLOOKUP|XLOOKUP|"
    r"INDEX|MATCH|SUMIF|SUMIFS|COUNTIF|COUNTIFS|AVERAGEIF|AVERAGEIFS|SUBTOTAL|AGGREGATE|"
    r"IF|IFS|IFERROR|IFNA|CHOOSE|TTEST|T\.TEST|FTEST|F\.TEST|CORREL|SLOPE|INTERCEPT|FORECAST|TREND|"
    r"LINEST|RANK|LARGE|SMALL|PERCENTILE|QUARTILE|TEXT|VALUE|CONCAT|LEFT|RIGHT|MID|SUBSTITUTE|"
    r"UNIQUE|FILTER|SORT|LET|LAMBDA|DATE|YEAR|MONTH|DAY|CELL|INFO|SUMPRODUCT|MODE|FREQUENCY|"
    r"T\.INV|NORM\.INV|NORM\.S\.INV|CONFIDENCE)\s*\(",
    re.IGNORECASE,
)


def expand_range_values(
    sheet_name: str,
    c1: str, r1: str, c2: str, r2: str,
    all_sheets_vals: Dict[str, Dict[str, Any]],
) -> Optional[List[float]]:
    ic1, ir1 = col_to_idx(c1), int(r1)
    ic2, ir2 = col_to_idx(c2), int(r2)
    if ic1 > ic2:
        ic1, ic2 = ic2, ic1
    if ir1 > ir2:
        ir1, ir2 = ir2, ir1
    if (ic2 - ic1 + 1) * (ir2 - ir1 + 1) > 10000:
        return None
    sdict = all_sheets_vals.get(sheet_name)
    if sdict is None:
        return None
    vals: List[float] = []
    for r in range(ir1, ir2 + 1):
        for c in range(ic1, ic2 + 1):
            ref = f"{idx_to_col(c)}{r}"
            v = sdict.get(ref)
            if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                vals.append(float(v))
    return vals


def safe_eval_excel_formula(
    formula: str,
    current_sheet: str,
    all_sheets_vals: Dict[str, Dict[str, Any]],
) -> Optional[float]:
    """
    Safely evaluates deterministic numeric Excel formulas (arithmetic + basic math/stat funcs)
    using AST validation. Returns None if formula uses unsupported constructs or missing/non-numeric refs.
    """
    expr = formula.strip()
    if expr.startswith("="):
        expr = expr[1:].strip()
    if not expr or len(expr) > 400:
        return None
    # Strip _xlfn. prefixes
    expr = re.sub(r"\b(?:_xlfn\.|_xlws\.)", "", expr, flags=re.IGNORECASE)
    # Skip external links, strings, array braces, booleans, comparisons, or complex functions
    if any(ch in expr for ch in ['"', "{", "}", "[", "]", ";", "<", ">", "=", "&", "%"]):
        return None
    if NON_DETERMINISTIC_OR_COMPLEX_RE.search(expr):
        return None

    # First replace ranges like Sheet1!A1:A10 or A1:B5 with __RANGE_k__ placeholders
    range_env: Dict[str, List[float]] = {}
    range_idx = [0]

    def _repl_range(m: re.Match) -> str:
        sh = m.group(1) or m.group(2) or current_sheet
        vals = expand_range_values(sh, m.group(3), m.group(4), m.group(5), m.group(6), all_sheets_vals)
        if vals is None:
            raise ValueError("unresolvable range")
        key = f"__RNG_{range_idx[0]}__"
        range_idx[0] += 1
        range_env[key] = vals
        return key

    try:
        expr2 = RANGE_REF_RE.sub(_repl_range, expr)
    except ValueError:
        return None

    # Replace single cell references with numeric values
    single_cell_re = re.compile(
        r"(?:(?:'([^']+)'|([A-Za-z0-9_.\u4e00-\u9fff]+))!)?\$?([A-Za-z]{1,3})\$?(\d+)(?!\s*\()"
    )
    val_env: Dict[str, float] = {}
    val_idx = [0]

    def _repl_cell(m: re.Match) -> str:
        full = m.group(0)
        if full.startswith("__RNG_"):
            return full
        sh = m.group(1) or m.group(2) or current_sheet
        col_s, row_s = m.group(3).upper(), m.group(4)
        # Guard against Excel scientific notation like 1E5 (single letter E preceded by digit handled by regex? wait: E5 alone could match)
        # Ensure it's not preceded by digit in expr2
        start = m.start()
        if start > 0 and expr2[start - 1].isdigit():
            return full
        sdict = all_sheets_vals.get(sh)
        if sdict is None:
            raise ValueError("missing sheet")
        ref = f"{col_s}{row_s}"
        if ref not in sdict:
            # Blank cell: could be 0 in Excel, or intentionally empty -> skip to avoid false mismatch!
            raise ValueError("blank cell")
        v = sdict[ref]
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v):
            raise ValueError("non-numeric ref")
        key = f"__VAL_{val_idx[0]}__"
        val_idx[0] += 1
        val_env[key] = float(v)
        return key

    try:
        expr3 = single_cell_re.sub(_repl_cell, expr2)
    except ValueError:
        return None

    # Replace ^ with ** and normalize dotted Excel function names (STDEV.S -> STDEV_S)
    expr3 = expr3.replace("^", "**")
    expr3 = re.sub(r"\b([A-Za-z][A-Za-z0-9_]*)\.([A-Za-z0-9_]+)\s*\(", r"\1_\2(", expr3)

    # Flatten helper for functions
    def _flat(*args: Any) -> List[float]:
        out: List[float] = []
        for a in args:
            if isinstance(a, list):
                out.extend(a)
            elif isinstance(a, (int, float)) and math.isfinite(a):
                out.append(float(a))
        return out

    def _sum(*args):
        f = _flat(*args)
        return float(sum(f))

    def _avg(*args):
        f = _flat(*args)
        if not f:
            raise ValueError("empty")
        return float(sum(f) / len(f))

    def _stdev_s(*args):
        f = _flat(*args)
        if len(f) < 2:
            raise ValueError("n<2")
        return float(np.std(f, ddof=1))

    def _stdev_p(*args):
        f = _flat(*args)
        if len(f) < 1:
            raise ValueError("empty")
        return float(np.std(f, ddof=0))

    def _var_s(*args):
        f = _flat(*args)
        if len(f) < 2:
            raise ValueError("n<2")
        return float(np.var(f, ddof=1))

    def _var_p(*args):
        f = _flat(*args)
        if len(f) < 1:
            raise ValueError("empty")
        return float(np.var(f, ddof=0))

    def _median(*args):
        f = _flat(*args)
        if not f:
            raise ValueError("empty")
        return float(np.median(f))

    def _min(*args):
        f = _flat(*args)
        if not f:
            raise ValueError("empty")
        return float(min(f))

    def _max(*args):
        f = _flat(*args)
        if not f:
            raise ValueError("empty")
        return float(max(f))

    def _count(*args):
        return float(len(_flat(*args)))

    def _log(x, base=10.0):
        return float(math.log(x, base))

    def _round(x, digits=0):
        return float(round(x, int(digits)))

    funcs = {
        "SUM": _sum,
        "AVERAGE": _avg,
        "STDEV": _stdev_s,
        "STDEV_S": _stdev_s,
        "STDEVA": _stdev_s,
        "STDEV_P": _stdev_p,
        "STDEVP": _stdev_p,
        "VAR": _var_s,
        "VAR_S": _var_s,
        "VAR_P": _var_p,
        "VARP": _var_p,
        "MEDIAN": _median,
        "MIN": _min,
        "MAX": _max,
        "COUNT": _count,
        "COUNTA": _count,
        "SQRT": lambda x: float(math.sqrt(x)),
        "ABS": lambda x: float(abs(x)),
        "LN": lambda x: float(math.log(x)),
        "LOG10": lambda x: float(math.log10(x)),
        "LOG2": lambda x: float(math.log2(x)),
        "LOG": _log,
        "EXP": lambda x: float(math.exp(x)),
        "POWER": lambda x, y: float(math.pow(x, y)),
        "ROUND": _round,
        "PI": lambda: math.pi,
        "GEOMEAN": lambda *a: float(stats.gmean(_flat(*a))),
        "PRODUCT": lambda *a: float(np.prod(_flat(*a))),
    }

    # Upper-case function identifiers safely in AST
    try:
        tree = ast.parse(expr3, mode="eval")
    except SyntaxError:
        return None

    allowed_nodes = (
        ast.Expression, ast.BinOp, ast.UnaryOp, ast.Call, ast.Name, ast.Constant,
        ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.UAdd, ast.USub, ast.Load,
    )

    def _eval_node(node: ast.AST) -> Any:
        if not isinstance(node, allowed_nodes):
            raise ValueError(f"disallowed node {type(node)}")
        if isinstance(node, ast.Expression):
            return _eval_node(node.body)
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
                return float(node.value)
            raise ValueError("non-numeric constant")
        if isinstance(node, ast.Name):
            if node.id in val_env:
                return val_env[node.id]
            if node.id in range_env:
                return range_env[node.id]
            raise ValueError(f"unknown name {node.id}")
        if isinstance(node, ast.UnaryOp):
            operand = _eval_node(node.operand)
            if isinstance(node.op, ast.UAdd):
                return +operand
            if isinstance(node.op, ast.USub):
                return -operand
            raise ValueError("bad unary")
        if isinstance(node, ast.BinOp):
            left = _eval_node(node.left)
            right = _eval_node(node.right)
            if isinstance(left, list) or isinstance(right, list):
                raise ValueError("array binop")
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                if right == 0:
                    raise ValueError("div0")
                return left / right
            if isinstance(node.op, ast.Pow):
                if abs(right) > 100:
                    raise ValueError("huge pow")
                return left ** right
            raise ValueError("bad binop")
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ValueError("complex call")
            fname = node.func.id.upper()
            if fname not in funcs:
                raise ValueError(f"unknown func {fname}")
            args = [_eval_node(a) for a in node.args]
            return funcs[fname](*args)
        raise ValueError("fallthrough")

    try:
        res = _eval_node(tree)
        if isinstance(res, (int, float)) and math.isfinite(res):
            return float(res)
    except Exception:
        return None
    return None


# ---------------------------------------------------------------------------
# Formula classification (Detectors F1 & F2)
# ---------------------------------------------------------------------------

def classify_formula(
    formula: str,
    sheet: str,
    cell_ref: str,
    file_path: str,
    all_sheets_vals: Dict[str, Dict[str, Any]],
    sheet_headers: Dict[int, str],
    sheet_formulas_by_col: Dict[int, List[Tuple[int, str]]],
) -> Tuple[str, Optional[Finding]]:
    """
    Returns (category, optional Finding).
    Categories: 'L1_RNG', 'L1_PERTURB', 'L1_STAT_TWEAK', 'L2_PERTURB', 'L2_EXT_LINK', 'BENIGN'
    """
    raw = formula.strip()
    clean = raw[1:].strip() if raw.startswith("=") else raw
    clean_no_prefix = re.sub(r"\b(?:_xlfn\.|_xlws\.)", "", clean, flags=re.IGNORECASE)

    # ---- F1: Direct RNG functions ----
    m_rng = RNG_DIRECT_RE.search(clean)
    if m_rng:
        return "L1_RNG", Finding(
            detector="F1_RNG_FORMULA",
            severity="L1_SMOKING_GUN",
            file=file_path,
            sheet=sheet,
            location=cell_ref,
            summary=f"Direct random-number generator formula leak: ={clean}",
            evidence={"formula": raw, "matched_function": m_rng.group(1).upper()},
        )

    # ---- F1: Inverse distribution functions ----
    m_inv = INV_DIST_RE.search(clean)
    if m_inv:
        fname = m_inv.group(1).upper()
        # Allow legitimate 95%/99% CI critical values like T.INV.2T(0.05, df) * STDEV(...) / SQRT(...)
        if CI_ALPHA_RE.search(clean_no_prefix):
            return "BENIGN", None
        # Otherwise flag! NORM.INV / LOGNORM.INV / BETA.INV / GAMMA.INV with cell ref or non-CI args
        sev = "L1_SMOKING_GUN" if any(k in fname for k in ("NORM", "BETA", "GAMMA")) else "L2_NEEDS_INSPECTION"
        return "L1_RNG", Finding(
            detector="F1_RNG_FORMULA",
            severity=sev,
            file=file_path,
            sheet=sheet,
            location=cell_ref,
            summary=f"Inverse-distribution sampling formula leak ({fname}): ={clean}",
            evidence={"formula": raw, "matched_function": fname},
        )

    # ---- F2c: External workbook path leak ----
    m_ext = EXT_LINK_RE.search(clean) or EXT_BRACKET_INDEX_RE.search(clean)
    if m_ext:
        return "L2_EXT_LINK", Finding(
            detector="F2c_EXT_LINK",
            severity="L2_NEEDS_INSPECTION",
            file=file_path,
            sheet=sheet,
            location=cell_ref,
            summary=f"External workbook reference leaked in formula: ={clean}",
            evidence={"formula": raw, "matched_link": m_ext.group(0)},
        )

    # ---- F2b: Hardcoded constant tweaks applied to summary statistics ----
    m_stat = STAT_FUNCS_RE.search(clean_no_prefix)
    if m_stat:
        stat_fn = m_stat.group(1).upper()
        # Check for additive/subtractive hardcoded tweak outside the stat call: e.g. AVERAGE(A2:A4)+0.35
        # Strip inside of parentheses to inspect top-level arithmetic attached to the stat call
        m_add_tweak = re.search(
            r"(?:AVERAGE|MEDIAN|STDEV(?:\.[SP]|P|A)?|VAR(?:\.[SP]|P|A)?)\s*\([^()]+\)\s*([+\-])\s*(\d+(?:\.\d+)?)\b",
            clean_no_prefix,
            re.IGNORECASE,
        )
        if m_add_tweak:
            const_val = float(m_add_tweak.group(2))
            if const_val != 0.0 and not is_close_to_any(const_val, {1.0, 100.0, 273.15}):
                # Ensure it's not part of a larger normalization like (AVERAGE(A2:A4)-0.05)/...
                # Still suspicious if subtracting an arbitrary hardcoded baseline or adding offset to mean!
                return "L1_STAT_TWEAK", Finding(
                    detector="F2b_STAT_TWEAK",
                    severity="L1_SMOKING_GUN",
                    file=file_path,
                    sheet=sheet,
                    location=cell_ref,
                    summary=f"Hardcoded constant offset ({m_add_tweak.group(1)}{m_add_tweak.group(2)}) applied to {stat_fn}: ={clean}",
                    evidence={"formula": raw, "stat_function": stat_fn, "operator": m_add_tweak.group(1), "constant": const_val},
                )

        # Check for multiplicative/divisive tweak on STDEV / VAR: e.g. STDEV(A2:A4)*0.5
        m_sd_tweak = re.search(
            r"(STDEV(?:\.[SP]|P|A)?|VAR(?:\.[SP]|P|A)?)\s*\(([^()]+)\)\s*([*/])\s*(\d+(?:\.\d+)?)\b",
            clean_no_prefix,
            re.IGNORECASE,
        )
        if m_sd_tweak:
            fn_name = m_sd_tweak.group(1).upper()
            arg_str = m_sd_tweak.group(2)
            op = m_sd_tweak.group(3)
            k = float(m_sd_tweak.group(4))
            # Check if k is legitimately sqrt(n) for SEM (e.g. STDEV(A2:A4)/1.732) or 100 for %CV or 1.96 for 95% CI
            is_legit_sem_or_scale = False
            if op == "*" and is_close_to_any(k, {100.0, 1.96, 2.0, 2.576, 3.0, 1000.0, 0.01, 0.001}):
                is_legit_sem_or_scale = True
            if op == "/":
                # Check range size n; if k ≈ sqrt(n), that's SEM!
                mr = RANGE_REF_RE.search(arg_str)
                if mr:
                    ic1, ir1 = col_to_idx(mr.group(3)), int(mr.group(4))
                    ic2, ir2 = col_to_idx(mr.group(5)), int(mr.group(6))
                    n_cells = (abs(ic2 - ic1) + 1) * (abs(ir2 - ir1) + 1)
                    if n_cells > 1 and abs(k - math.sqrt(n_cells)) <= 0.03 * math.sqrt(n_cells):
                        is_legit_sem_or_scale = True
                if is_close_to_any(k, {100.0, 1000.0}):
                    is_legit_sem_or_scale = True
            if not is_legit_sem_or_scale and k != 1.0:
                sev = "L1_SMOKING_GUN" if (op == "*" and 0.05 <= k < 0.99) or (op == "/" and 1.01 < k < 20.0) else "L2_NEEDS_INSPECTION"
                return "L1_STAT_TWEAK", Finding(
                    detector="F2b_STAT_TWEAK",
                    severity=sev,
                    file=file_path,
                    sheet=sheet,
                    location=cell_ref,
                    summary=f"Hardcoded scaling ({op}{k}) on dispersion metric {fn_name}: ={clean}",
                    evidence={"formula": raw, "stat_function": fn_name, "operator": op, "constant": k},
                )

        # Check for hardcoded literal number injected inside AVERAGE(A2:A4, 15.2)
        m_avg_inject = re.search(
            r"\b(AVERAGE|STDEV(?:\.[SP]|P|A)?|MEDIAN)\s*\(([^()]*[A-Z]+\d+[^()]*,\s*-?\d+(?:\.\d+)?)\s*\)",
            clean_no_prefix,
            re.IGNORECASE,
        )
        if m_avg_inject:
            return "L2_PERTURB", Finding(
                detector="F2b_STAT_TWEAK",
                severity="L2_NEEDS_INSPECTION",
                file=file_path,
                sheet=sheet,
                location=cell_ref,
                summary=f"Hardcoded literal value mixed into {m_avg_inject.group(1)} range: ={clean}",
                evidence={"formula": raw},
            )

        # Otherwise, if all functions are benign stats, treat as benign
        funcs_used = {m.upper() for m in FUNC_CALL_RE.findall(clean_no_prefix)}
        if funcs_used.issubset(BENIGN_FUNCS):
            return "BENIGN", None

    # ---- F2a: Suspicious cross-cell hardcoded perturbation (e.g. =B2+0.25, =B2*1.05, =B2-0.13) ----
    # Match simple binary/affine perturbation of a single cell reference with NO benign wrapping function
    # Pattern 1: =Cell [+-] const   or   =const [+-] Cell
    # Pattern 2: =Cell [*/] const   or   =const * Cell
    # Pattern 3: =Cell * const1 [+-] const2
    cell_tok = r"(?:(?:'[^']+'|[A-Za-z0-9_.\u4e00-\u9fff]+)!)?\$?([A-Za-z]{1,3})\$?(\d+)"
    num_tok = r"(\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)"

    m_add_sub = re.match(rf"^\s*{cell_tok}\s*([+\-])\s*{num_tok}\s*$", clean_no_prefix)
    m_mul_div = re.match(rf"^\s*{cell_tok}\s*([*/])\s*{num_tok}\s*$", clean_no_prefix)
    m_const_mul = re.match(rf"^\s*{num_tok}\s*\*\s*{cell_tok}\s*$", clean_no_prefix)
    m_affine = re.match(rf"^\s*{cell_tok}\s*\*\s*{num_tok}\s*([+\-])\s*{num_tok}\s*$", clean_no_prefix)

    parsed_self = parse_cell_ref(cell_ref)
    if parsed_self and (m_add_sub or m_mul_div or m_const_mul or m_affine):
        self_col, self_row = parsed_self
        header_txt = sheet_headers.get(self_col, "")

        if m_add_sub:
            ref_col_s, ref_row_s, op, const_s = m_add_sub.group(1), m_add_sub.group(2), m_add_sub.group(3), m_add_sub.group(4)
            ref_col, ref_row = col_to_idx(ref_col_s), int(ref_row_s)
            cval = float(const_s)
            if cval == 0.0 or is_close_to_any(cval, STANDARD_ADD_OFFSETS):
                return "BENIGN", None

            # Exclude monotonic axis / index progression in same column (e.g. A3 = A2 + 5) or same row (B1 = A1 + 5)
            is_same_col_seq = (ref_col == self_col and ref_row == self_row - 1)
            is_same_row_seq = (ref_row == self_row and ref_col == self_col - 1)
            if is_same_col_seq or is_same_row_seq:
                # Check if header looks like axis OR if multiple consecutive cells share the exact same constant step
                col_forms = sheet_formulas_by_col.get(self_col, [])
                same_step_count = sum(
                    1 for _, f in col_forms
                    if re.search(rf"[+\-]\s*{re.escape(const_s)}\s*$", f.strip())
                )
                if AXIS_HEADER_RE.search(header_txt) or same_step_count >= 3:
                    return "BENIGN", None
                # Also if cval is a clean integer step (1, 2, 5, 10, 15, 20, 25, 30, 50, 100, 0.5, 0.2, 0.25, 0.1) in a sequence
                if is_same_col_seq and cval in {2.0, 3.0, 4.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 50.0, 60.0, 0.1, 0.2, 0.25}:
                    return "BENIGN", None

            # Cross-column or cross-row sibling perturbation (e.g. C2 = B2 + 0.25): HIGHLY SUSPICIOUS!
            # Check if column has varying constants (classic hand-tweaked replicates!) vs identical constant
            col_forms = sheet_formulas_by_col.get(self_col, [])
            distinct_consts = set()
            for _, f in col_forms:
                mm = re.search(r"[+\-]\s*(\d+(?:\.\d+)?)\s*$", f.strip())
                if mm:
                    distinct_consts.add(mm.group(1))
            if ref_col != self_col and ref_row == self_row:
                # Sibling column cell tweaked by hardcoded constant!
                sev = "L1_SMOKING_GUN" if (len(distinct_consts) >= 2 or len(col_forms) <= 3 or not (cval == int(cval) and cval >= 10)) else "L2_NEEDS_INSPECTION"
                return ("L1_PERTURB" if sev == "L1_SMOKING_GUN" else "L2_PERTURB"), Finding(
                    detector="F2a_PERTURB_FORMULA",
                    severity=sev,
                    file=file_path,
                    sheet=sheet,
                    location=cell_ref,
                    summary=f"Cross-cell hardcoded additive perturbation of sibling measurement ({ref_col_s}{ref_row_s}{op}{const_s}): ={clean}",
                    evidence={
                        "formula": raw,
                        "source_ref": f"{ref_col_s}{ref_row_s}",
                        "operator": op,
                        "constant": cval,
                        "distinct_constants_in_col": len(distinct_consts),
                    },
                )
            elif not is_same_col_seq and not is_same_row_seq:
                return "L2_PERTURB", Finding(
                    detector="F2a_PERTURB_FORMULA",
                    severity="L2_NEEDS_INSPECTION",
                    file=file_path,
                    sheet=sheet,
                    location=cell_ref,
                    summary=f"Non-sequential hardcoded additive perturbation: ={clean}",
                    evidence={"formula": raw, "source_ref": f"{ref_col_s}{ref_row_s}", "operator": op, "constant": cval},
                )

        if m_mul_div or m_const_mul:
            if m_mul_div:
                ref_col_s, ref_row_s, op, const_s = m_mul_div.group(1), m_mul_div.group(2), m_mul_div.group(3), m_mul_div.group(4)
            else:
                const_s, ref_col_s, ref_row_s = m_const_mul.group(1), m_const_mul.group(2), m_const_mul.group(3)
                op = "*"
            ref_col, ref_row = col_to_idx(ref_col_s), int(ref_row_s)
            k = float(const_s)
            eff_k = k if op == "*" else (1.0 / k if k != 0 else 0.0)
            if is_close_to_any(k, STANDARD_MULT_FACTORS) or is_close_to_any(eff_k, STANDARD_MULT_FACTORS):
                return "BENIGN", None

            # Exclude geometric serial dilution sequences (A3 = A2 * 0.5 or A2 / 2 or A2 * 3 in same col/row)
            is_same_col_seq = (ref_col == self_col and ref_row == self_row - 1)
            is_same_row_seq = (ref_row == self_row and ref_col == self_col - 1)
            if (is_same_col_seq or is_same_row_seq) and (AXIS_HEADER_RE.search(header_txt) or k in {2, 3, 4, 5, 10, 0.5, 0.2, 0.25, 0.33, 0.333}):
                return "BENIGN", None

            # Check if near-1 perturbation factor (0.70 <= eff_k <= 1.35, eff_k != 1.0): classic fabrication like *1.03, *1.05, *0.96!
            col_forms = sheet_formulas_by_col.get(self_col, [])
            distinct_factors = set()
            for _, f in col_forms:
                mm = re.search(r"[*/]\s*(\d+(?:\.\d+)?)\s*$", f.strip())
                if mm:
                    distinct_factors.add(mm.group(1))
            near_one = (0.70 <= eff_k <= 1.35) and abs(eff_k - 1.0) >= 0.002
            if near_one and (ref_col != self_col or ref_row != self_row):
                # Highly suspicious near-1 multiplier on another sample cell!
                sev = "L1_SMOKING_GUN" if (len(distinct_factors) >= 2 or len(col_forms) <= 5 or (0.80 <= eff_k <= 1.25)) else "L2_NEEDS_INSPECTION"
                return ("L1_PERTURB" if sev == "L1_SMOKING_GUN" else "L2_PERTURB"), Finding(
                    detector="F2a_PERTURB_FORMULA",
                    severity=sev,
                    file=file_path,
                    sheet=sheet,
                    location=cell_ref,
                    summary=f"Cross-cell hardcoded near-1 multiplicative perturbation ({ref_col_s}{ref_row_s}{op}{const_s}): ={clean}",
                    evidence={
                        "formula": raw,
                        "source_ref": f"{ref_col_s}{ref_row_s}",
                        "operator": op,
                        "factor": k,
                        "effective_multiplier": round(eff_k, 6),
                        "distinct_factors_in_col": len(distinct_factors),
                    },
                )
            # If varying hardcoded arbitrary factors across rows in same col -> also suspicious!
            if len(distinct_factors) >= 3 and len(col_forms) >= 3:
                return "L2_PERTURB", Finding(
                    detector="F2a_PERTURB_FORMULA",
                    severity="L2_NEEDS_INSPECTION",
                    file=file_path,
                    sheet=sheet,
                    location=cell_ref,
                    summary=f"Non-uniform hardcoded multiplicative scaling ({ref_col_s}{ref_row_s}{op}{const_s}): ={clean}",
                    evidence={"formula": raw, "factor": k, "distinct_factors_in_col": len(distinct_factors)},
                )

        if m_affine:
            # Uniform affine transform across a whole column is often a standard curve (y = m*x + b);
            # flag ONLY if distinct constants vary across cells in the same column!
            col_forms = sheet_formulas_by_col.get(self_col, [])
            distinct_aff = {re.sub(r"\d+", "#", f.strip()) for _, f in col_forms}
            const_pairs = set()
            for _, f in col_forms:
                mm = re.search(r"\*\s*(\d+(?:\.\d+)?)\s*([+\-])\s*(\d+(?:\.\d+)?)", f)
                if mm:
                    const_pairs.add((mm.group(1), mm.group(2), mm.group(3)))
            if len(const_pairs) >= 2:
                return "L2_PERTURB", Finding(
                    detector="F2a_PERTURB_FORMULA",
                    severity="L2_NEEDS_INSPECTION",
                    file=file_path,
                    sheet=sheet,
                    location=cell_ref,
                    summary=f"Inconsistent per-row hardcoded affine adjustment: ={clean}",
                    evidence={"formula": raw, "distinct_affine_params": len(const_pairs)},
                )

    return "BENIGN", None


# ---------------------------------------------------------------------------
# Detector F4: Post-Paste Jitter-Clone & Constant-CV Fabrication
# ---------------------------------------------------------------------------

def _is_monotonic_or_index(arr: np.ndarray) -> bool:
    if len(arr) < 4:
        return True
    diffs = np.diff(arr)
    # Strictly monotonic (increasing or decreasing)
    if np.all(diffs >= -1e-12) or np.all(diffs <= 1e-12):
        return True
    # Near-monotonic sequence (e.g. axis/time/dose with Spearman |r| >= 0.96)
    try:
        r, _ = stats.spearmanr(np.arange(len(arr)), arr)
        if math.isfinite(r) and abs(r) >= 0.96:
            return True
    except Exception:
        pass
    # Integer ID/index sequence (small consecutive integers)
    if np.all(np.abs(arr - np.round(arr)) < 1e-9):
        u = np.unique(arr)
        if len(u) == len(arr) and np.max(np.abs(np.diff(np.sort(u)))) <= 2:
            return True
    return False


def _decimal_precision_score(arr: np.ndarray) -> float:
    """Fraction of values with >= 2 meaningful decimal places (continuous float measurement)."""
    cnt = 0
    for v in arr:
        if abs(v - round(v, 1)) > 1e-6:
            cnt += 1
    return cnt / max(1, len(arr))


def _is_low_cardinality(arr: np.ndarray) -> bool:
    return len(np.unique(np.round(arr, 6))) < max(5, int(0.45 * len(arr)))


SUMMARY_OR_AXIS_COL_RE = re.compile(
    r"(?:^|[\s_(])(?:mean|average|avg|median|sd|std|sem|stdev|var|cv|total|sum|min|max|"
    r"time|sec|mins|hour|day|frame|index|id|x[\-_]?axis|wavelength|distance|position|temp)(?:[\s_)]|$)",
    re.IGNORECASE,
)


def _white_noise_independence(vec: np.ndarray) -> Tuple[float, float]:
    """
    Returns (abs_lag1_autocorr, abs_spearman_with_index).
    True i.i.d. RNG jitter has both near 0; smooth diverging curves have lag-1 autocorr ~0.75-0.999!
    """
    n = len(vec)
    if n < 6 or np.std(vec) < 1e-12:
        return 1.0, 1.0
    try:
        ac1 = float(np.corrcoef(vec[:-1], vec[1:])[0, 1])
        if not math.isfinite(ac1):
            ac1 = 0.0
    except Exception:
        ac1 = 0.0
    try:
        sp, _ = stats.spearmanr(np.arange(n), vec)
        if not math.isfinite(sp):
            sp = 0.0
    except Exception:
        sp = 0.0
    return abs(ac1), abs(sp)


def detect_post_paste_jitter_and_cv(
    columns: List[Tuple[str, np.ndarray]],
    file_path: str,
    sheet_name: str,
    axis_label: str = "col",
) -> List[Finding]:
    """
    Runs Detector F4a (pairwise copy+jitter / discrete RANDBETWEEN grid),
    Detector F4b (constant-CV fabrication across replicate groups), and
    Detector F4c (exact constant-offset B = A + c & exact block duplication across both
    vertical columns AND horizontal GraphPad Prism rows!).
    """
    findings: List[Finding] = []
    if len(columns) < 2:
        return findings

    # Filter candidate measurement series (non-monotonic, length >= 6, non-constant, non-summary)
    valid_cols: List[Tuple[int, str, np.ndarray]] = []
    for idx, (cname, arr) in enumerate(columns):
        if axis_label == "col" and SUMMARY_OR_AXIS_COL_RE.search(cname):
            continue
        finite_mask = np.isfinite(arr)
        if np.sum(finite_mask) < 6:
            continue
        vals = arr[finite_mask]
        if np.std(vals) < 1e-10:
            continue
        if _is_monotonic_or_index(vals):
            continue
        if _is_low_cardinality(vals):
            continue
        valid_cols.append((idx, cname, arr))

    # Cap pairwise comparisons if sheet has hundreds of series (use correlation prefilter)
    pairs_to_test: List[Tuple[int, int]] = []
    m_cols = len(valid_cols)
    if m_cols <= 80:
        for i in range(m_cols):
            for j in range(i + 1, m_cols):
                pairs_to_test.append((i, j))
    else:
        max_len = max(len(c[2]) for c in valid_cols)
        mat = np.zeros((max_len, m_cols), dtype=float)
        for j, (_, _, arr) in enumerate(valid_cols):
            a = np.full(max_len, np.nan)
            a[: len(arr)] = arr
            med = np.nanmedian(a)
            a = np.where(np.isfinite(a), a, med if math.isfinite(med) else 0.0)
            mat[:, j] = a
        stds = np.std(mat, axis=0)
        stds[stds == 0] = 1.0
        zmat = (mat - np.mean(mat, axis=0)) / stds
        corr = (zmat.T @ zmat) / max_len
        cand_pairs: List[Tuple[float, int, int]] = []
        for i in range(m_cols):
            for j in range(i + 1, m_cols):
                if corr[i, j] > 0.94:
                    cand_pairs.append((float(corr[i, j]), i, j))
        cand_pairs.sort(reverse=True)
        pairs_to_test = [(i, j) for _, i, j in cand_pairs[:3000]]

    # ---- F4a & F4c: Pairwise Constant-Offset / Exact Block / Copy + Random Jitter ----
    f4a_hits = 0
    f4c_hits = 0
    for i, j in pairs_to_test:
        if f4a_hits >= 30 and f4c_hits >= 30:
            break
        _, name_a, raw_a = valid_cols[i]
        _, name_b, raw_b = valid_cols[j]
        L = min(len(raw_a), len(raw_b))
        a = raw_a[:L]
        b = raw_b[:L]
        mask = np.isfinite(a) & np.isfinite(b)
        a = a[mask]
        b = b[mask]
        n = len(a)
        if n < 6:
            continue
        if _is_monotonic_or_index(a) or _is_monotonic_or_index(b):
            continue

        prec_a = _decimal_precision_score(a)
        prec_b = _decimal_precision_score(b)
        std_a = float(np.std(a, ddof=1))
        std_b = float(np.std(b, ddof=1))
        if std_a < 1e-9 or std_b < 1e-9:
            continue

        diff = b - a
        # ---- Check 0 (F4c): Exact Constant-Offset Clone (B = A + c, c != 0) or Contiguous Offset Block ----
        # Catches GraphPad Prism horizontal row-offset blocks (-38, -40, -20, +/-26, +100) AND vertical col-offset blocks!
        if f4c_hits < 30:
            rounded_diffs = np.round(diff, 6)
            # Find the most frequent exact difference value (or contiguous run of identical non-zero diff)
            best_run_len = 0
            best_run_val = 0.0
            best_run_start = 0
            cur_len = 1
            for k_idx in range(1, n):
                if abs(rounded_diffs[k_idx] - rounded_diffs[k_idx - 1]) < 1e-5:
                    cur_len += 1
                    if cur_len > best_run_len:
                        best_run_len = cur_len
                        best_run_val = float(rounded_diffs[k_idx])
                        best_run_start = k_idx - cur_len + 1
                else:
                    cur_len = 1
            if best_run_len >= 6 and abs(best_run_val) > 1e-5:
                sub_a = a[best_run_start : best_run_start + best_run_len]
                # Require non-monotonic, non-constant, non-trivial varied values in the matched block!
                if (
                    len(np.unique(np.round(sub_a, 5))) >= max(5, int(0.65 * best_run_len))
                    and not _is_monotonic_or_index(sub_a)
                    and float(np.std(np.diff(sub_a))) > 1e-5
                ):
                    findings.append(Finding(
                        detector="F4c_CONST_OFFSET_CLONE",
                        severity="L1_SMOKING_GUN",
                        file=file_path,
                        sheet=sheet_name,
                        location=f"[{axis_label}] {name_a} vs {name_b} (run={best_run_len}/{n})",
                        summary=(
                            f"Exact constant-offset clone ({axis_label}-oriented): {name_b} = {name_a} "
                            f"{'+' if best_run_val >= 0 else ''}{best_run_val:g} across {best_run_len} consecutive varied points"
                        ),
                        evidence={
                            "orientation": axis_label,
                            "series_a": name_a, "series_b": name_b,
                            "offset": round(best_run_val, 6),
                            "matched_run_len": int(best_run_len),
                            "total_overlap": int(n),
                            "sample_a": [round(float(x), 4) for x in sub_a[:8]],
                            "sample_b": [round(float(x), 4) for x in b[best_run_start : best_run_start + min(8, best_run_len)]],
                        },
                    ))
                    f4c_hits += 1
                    continue

        nonzero_diff = np.abs(diff) > 1e-12
        frac_equal = float(np.mean(~nonzero_diff))

        # Skip trivially identical series here (S1a handles exact full clones on columns; check exact horizontal row clones with >= 8 varied floats!)
        if frac_equal >= 0.95:
            if axis_label == "row" and f4c_hits < 30 and n >= 8 and len(np.unique(np.round(a, 5))) >= max(6, int(0.7 * n)) and prec_a >= 0.5:
                findings.append(Finding(
                    detector="F4c_CONST_OFFSET_CLONE",
                    severity="L1_SMOKING_GUN",
                    file=file_path,
                    sheet=sheet_name,
                    location=f"[row] {name_a} vs {name_b} (exact={n})",
                    summary=f"Exact horizontal row duplication: {name_a} and {name_b} share {n} identical continuous values",
                    evidence={
                        "orientation": "row", "series_a": name_a, "series_b": name_b,
                        "offset": 0.0, "matched_run_len": int(n),
                        "sample_a": [round(float(x), 5) for x in a[:8]],
                    },
                ))
                f4c_hits += 1
            continue

        std_diff = float(np.std(diff, ddof=1))
        rel_diff_std = std_diff / std_a

        # Check 1: Discrete RANDBETWEEN integer/grid step added to high-precision float column!
        # E.g. A has >=3 decimal places, yet B - A is exact integers or exact 0.1/0.01 grid!
        if n >= 8 and prec_a >= 0.7 and np.mean(np.abs(a - np.round(a, 2)) > 1e-5) >= 0.6:
            diff_is_int = np.mean(np.abs(diff - np.round(diff)) < 1e-7) >= 0.95
            diff_is_tenth = np.mean(np.abs(diff * 10 - np.round(diff * 10)) < 1e-6) >= 0.95
            if (diff_is_int or diff_is_tenth) and rel_diff_std < 0.25 and std_diff > 1e-9:
                u_diffs = np.unique(np.round(diff, 4))
                if 3 <= len(u_diffs) <= max(25, int(0.8 * n)):
                    findings.append(Finding(
                        detector="F4a_JITTER_CLONE",
                        severity="L1_SMOKING_GUN",
                        file=file_path,
                        sheet=sheet_name,
                        location=f"{name_a} vs {name_b}",
                        summary=(
                            f"Discrete RANDBETWEEN grid jitter on high-precision floats: "
                            f"{name_b} - {name_a} lies on exact {'integer' if diff_is_int else '0.1'} grid "
                            f"(n={n}, rel_std={rel_diff_std:.4f})"
                        ),
                        evidence={
                            "col_a": name_a, "col_b": name_b, "n": n,
                            "rel_diff_std": round(rel_diff_std, 5),
                            "unique_diffs": len(u_diffs),
                            "sample_diffs": [round(float(x), 5) for x in diff[:8]],
                        },
                    ))
                    f4a_hits += 1
                    continue

        # Check 2: Multiplicative box-uniform jitter: B ≈ A * (1 + U(-eps, eps))
        nz_mask = np.abs(a) > 1e-6
        if np.sum(nz_mask) >= 6:
            a_nz = a[nz_mask]
            b_nz = b[nz_mask]
            ratio = b_nz / a_nz
            n_r = len(ratio)
            mean_r = float(np.mean(ratio))
            std_r = float(np.std(ratio, ddof=1))
            mean_a = float(np.mean(a_nz))
            cv_a = float(np.std(a_nz, ddof=1) / abs(mean_a)) if abs(mean_a) > 1e-9 else 0.0
            try:
                corr_ab = float(np.corrcoef(a_nz, b_nz)[0, 1])
                if not math.isfinite(corr_ab):
                    corr_ab = 0.0
            except Exception:
                corr_ab = 0.0

            if abs(mean_r) > 1e-6 and std_r > 1e-9 and cv_a > 1e-6:
                cv_r = std_r / abs(mean_r)
                # Signal-to-noise coupling gate: eliminates independent low-variance columns (e.g. MD distances 4.3±0.06 vs 4.7±0.07)
                # and weakly-coupled log2 circadian tables!
                snr_ratio = cv_r / cv_a
                if (
                    0.75 <= mean_r <= 1.35
                    and cv_r < 0.04
                    and corr_ab >= 0.92
                    and snr_ratio < 0.25
                    and prec_a >= 0.5
                    and prec_b >= 0.5
                ):
                    kurt_r = float(stats.kurtosis(ratio, fisher=True))
                    rng_std_r = float((np.max(ratio) - np.min(ratio)) / std_r)
                    if kurt_r < -0.75 and rng_std_r < 3.70:
                        ac1_r, sp_r = _white_noise_independence(ratio)
                        uniq_r_frac = len(np.unique(np.round(ratio, 6))) / n_r
                        if uniq_r_frac >= 0.65 and ac1_r < 0.40 and sp_r < 0.45:
                            r_lo, r_hi = float(np.min(ratio)), float(np.max(ratio))
                            span = r_hi - r_lo
                            outer_frac = float(np.mean((ratio <= r_lo + 0.1 * span) | (ratio >= r_hi - 0.1 * span))) if span > 0 else 0.0
                            ks_unif_p = float(stats.kstest((ratio - r_lo) / span, "uniform").pvalue) if span > 0 else 0.0
                            shapiro_p = float(stats.shapiro(ratio).pvalue) if 6 <= n_r <= 5000 else 1.0
                            bonf_alpha = 0.05 / max(1, min(len(pairs_to_test), 200))
                            if (
                                n_r >= 15
                                and cv_r < 0.035
                                and corr_ab >= 0.96
                                and snr_ratio < 0.18
                                and kurt_r < -0.95
                                and rng_std_r < 3.60
                                and outer_frac >= 0.12
                                and ac1_r < 0.35
                                and sp_r < 0.40
                                and ks_unif_p > 0.05
                                and (
                                    shapiro_p < max(0.005, bonf_alpha)
                                    or (corr_ab >= 0.985 and snr_ratio < 0.12 and kurt_r < -1.05 and shapiro_p < 0.15)
                                )
                            ):
                                findings.append(Finding(
                                    detector="F4a_JITTER_CLONE",
                                    severity="L1_SMOKING_GUN",
                                    file=file_path,
                                    sheet=sheet_name,
                                    location=f"[{axis_label}] {name_a} vs {name_b}",
                                    summary=(
                                        f"Post-paste multiplicative box-uniform jitter clone ({axis_label}): "
                                        f"ratio={mean_r:.4f}±{std_r:.4f} (CV={cv_r:.4f}, r={corr_ab:.4f}, CV_r/CV_A={snr_ratio:.3f}), "
                                        f"kurtosis={kurt_r:.3f}, range/std={rng_std_r:.2f}, ac1={ac1_r:.2f}, n={n_r}"
                                    ),
                                    evidence={
                                        "mode": "multiplicative_uniform", "orientation": axis_label,
                                        "col_a": name_a, "col_b": name_b, "n": n_r,
                                        "corr_ab": round(corr_ab, 5), "cv_a": round(cv_a, 5), "snr_ratio": round(snr_ratio, 5),
                                        "mean_ratio": round(mean_r, 6), "std_ratio": round(std_r, 6),
                                        "cv_ratio": round(cv_r, 6), "excess_kurtosis": round(kurt_r, 4),
                                        "range_over_std": round(rng_std_r, 4),
                                        "outer_10pct_frac": round(outer_frac, 4),
                                        "lag1_autocorr": round(ac1_r, 4),
                                        "spearman_index": round(sp_r, 4),
                                        "ks_uniform_p": round(ks_unif_p, 4),
                                        "shapiro_normal_p": round(shapiro_p, 4),
                                        "min_ratio": round(r_lo, 6), "max_ratio": round(r_hi, 6),
                                    },
                                ))
                                f4a_hits += 1
                                continue
                            elif n_r >= 10 and cv_r < 0.03 and corr_ab >= 0.94 and snr_ratio < 0.22 and kurt_r < -0.90 and rng_std_r < 3.58 and outer_frac >= 0.14 and ac1_r < 0.35:
                                findings.append(Finding(
                                    detector="F4a_JITTER_CLONE",
                                    severity="L2_NEEDS_INSPECTION",
                                    file=file_path,
                                    sheet=sheet_name,
                                    location=f"[{axis_label}] {name_a} vs {name_b}",
                                    summary=(
                                        f"Suspected multiplicative jitter clone ({axis_label}, n={n_r}): "
                                        f"CV(ratio)={cv_r:.4f}, r={corr_ab:.4f}, kurtosis={kurt_r:.3f}, range/std={rng_std_r:.2f}, ac1={ac1_r:.2f}"
                                    ),
                                    evidence={
                                        "mode": "multiplicative_uniform_small_n", "orientation": axis_label,
                                        "col_a": name_a, "col_b": name_b, "n": n_r,
                                        "corr_ab": round(corr_ab, 5), "snr_ratio": round(snr_ratio, 5),
                                        "cv_ratio": round(cv_r, 6), "excess_kurtosis": round(kurt_r, 4),
                                        "range_over_std": round(rng_std_r, 4),
                                        "outer_10pct_frac": round(outer_frac, 4),
                                        "lag1_autocorr": round(ac1_r, 4),
                                    },
                                ))
                                f4a_hits += 1
                                continue

        # Check 3: Additive box-uniform jitter: B = A + U(-d, d)
        if rel_diff_std < 0.08 and std_diff > 1e-9 and prec_a >= 0.5 and prec_b >= 0.5:
            try:
                corr_ab_d = float(np.corrcoef(a, b)[0, 1])
                if not math.isfinite(corr_ab_d):
                    corr_ab_d = 0.0
            except Exception:
                corr_ab_d = 0.0
            if corr_ab_d >= 0.95:
                kurt_d = float(stats.kurtosis(diff, fisher=True))
                rng_std_d = float((np.max(diff) - np.min(diff)) / std_diff)
                if kurt_d < -0.75 and rng_std_d < 3.70:
                    ac1_d, sp_d = _white_noise_independence(diff)
                    uniq_d_frac = len(np.unique(np.round(diff, 6))) / n
                    if uniq_d_frac >= 0.65 and ac1_d < 0.40 and sp_d < 0.45:
                        d_lo, d_hi = float(np.min(diff)), float(np.max(diff))
                        d_span = d_hi - d_lo
                        outer_d = float(np.mean((diff <= d_lo + 0.1 * d_span) | (diff >= d_hi - 0.1 * d_span))) if d_span > 0 else 0.0
                        ks_unif_d = float(stats.kstest((diff - d_lo) / d_span, "uniform").pvalue) if d_span > 0 else 0.0
                        shapiro_d = float(stats.shapiro(diff).pvalue) if 6 <= n <= 5000 else 1.0
                        bonf_alpha_d = 0.05 / max(1, min(len(pairs_to_test), 200))
                        if (
                            n >= 15
                            and corr_ab_d >= 0.985
                            and rel_diff_std < 0.06
                            and kurt_d < -0.95
                            and rng_std_d < 3.60
                            and outer_d >= 0.14
                            and ac1_d < 0.35
                            and sp_d < 0.40
                            and ks_unif_d > 0.05
                            and (shapiro_d < max(0.005, bonf_alpha_d) or (kurt_d < -1.10 and shapiro_d < 0.12))
                        ):
                            findings.append(Finding(
                                detector="F4a_JITTER_CLONE",
                                severity="L1_SMOKING_GUN",
                                file=file_path,
                                sheet=sheet_name,
                                location=f"[{axis_label}] {name_a} vs {name_b}",
                                summary=(
                                    f"Post-paste additive box-uniform jitter clone ({axis_label}): "
                                    f"std(diff)/std(A)={rel_diff_std:.4f}, r={corr_ab_d:.4f}, kurtosis={kurt_d:.3f}, "
                                    f"range/std={rng_std_d:.2f}, ac1={ac1_d:.2f}, n={n}"
                                ),
                                evidence={
                                    "mode": "additive_uniform", "orientation": axis_label,
                                    "col_a": name_a, "col_b": name_b, "n": n,
                                    "corr_ab": round(corr_ab_d, 5),
                                    "rel_diff_std": round(rel_diff_std, 6),
                                    "excess_kurtosis": round(kurt_d, 4),
                                    "range_over_std": round(rng_std_d, 4),
                                    "outer_10pct_frac": round(outer_d, 4),
                                    "lag1_autocorr": round(ac1_d, 4),
                                    "spearman_index": round(sp_d, 4),
                                    "ks_uniform_p": round(ks_unif_d, 4),
                                    "shapiro_normal_p": round(shapiro_d, 4),
                                    "min_diff": round(d_lo, 6), "max_diff": round(d_hi, 6),
                                },
                            ))
                            f4a_hits += 1
                            continue
                        elif n >= 10 and corr_ab_d >= 0.96 and kurt_d < -0.90 and rng_std_d < 3.58 and outer_d >= 0.14 and ac1_d < 0.35:
                            findings.append(Finding(
                                detector="F4a_JITTER_CLONE",
                                severity="L2_NEEDS_INSPECTION",
                                file=file_path,
                                sheet=sheet_name,
                                location=f"[{axis_label}] {name_a} vs {name_b}",
                                summary=(
                                    f"Suspected additive jitter clone ({axis_label}, n={n}): "
                                    f"std(diff)/std(A)={rel_diff_std:.4f}, r={corr_ab_d:.4f}, kurtosis={kurt_d:.3f}, range/std={rng_std_d:.2f}, ac1={ac1_d:.2f}"
                                ),
                                evidence={
                                    "mode": "additive_uniform_small_n", "orientation": axis_label,
                                    "col_a": name_a, "col_b": name_b, "n": n,
                                    "corr_ab": round(corr_ab_d, 5),
                                    "rel_diff_std": round(rel_diff_std, 6),
                                    "excess_kurtosis": round(kurt_d, 4),
                                    "range_over_std": round(rng_std_d, 4),
                                    "lag1_autocorr": round(ac1_d, 4),
                                },
                            ))
                            f4a_hits += 1
                            continue

    # ---- F4b: Constant-CV Fabrication across Experimental Groups ----
    # Case A: Rows are experimental groups, and columns (3..6 cols) are replicates!
    # We test contiguous horizontal windows of 3..6 numeric columns with >= 10 complete positive rows.
    # Also Case B: Columns are experimental groups (>= 10 cols), and rows (3..6 rows) are replicates!
    def _check_constant_cv_matrix(mat: np.ndarray, orientation: str, loc_label: str) -> Optional[Finding]:
        # mat shape: (n_groups, n_reps), n_groups >= 10, 3 <= n_reps <= 8
        n_groups, n_reps = mat.shape
        if n_groups < 10 or n_reps < 3 or n_reps > 8:
            return None
        means = np.mean(mat, axis=1)
        stds = np.std(mat, axis=1, ddof=1)
        valid = (means > 1e-4) & (stds > 1e-9) & np.all(mat > 0, axis=1)
        if np.sum(valid) < 10:
            return None
        means = means[valid]
        stds = stds[valid]
        sub_mat = mat[valid]
        # Require non-trivial dynamic range across groups (avoid constant calibration rows)
        if np.max(means) / max(1e-9, np.min(means)) < 1.3:
            return None
        # Require continuous floats (not integer counts like 1,2,3)
        if _decimal_precision_score(sub_mat.ravel()) < 0.5:
            return None

        cvs = stds / means
        mean_cv = float(np.mean(cvs))
        std_cv = float(np.std(cvs, ddof=1))
        if not (0.005 <= mean_cv <= 0.30):
            return None
        cv_of_cvs = std_cv / mean_cv

        # Theoretical minimum CV of sample SD under i.i.d. Normal with EXACT constant true CV!
        # For df = n_reps - 1, E[chi_df] = sqrt(2) * Gamma((df+1)/2) / Gamma(df/2)
        df = n_reps - 1
        e_chi = math.sqrt(2.0) * math.gamma((df + 1) / 2.0) / math.gamma(df / 2.0)
        var_chi = df - e_chi * e_chi
        theo_cv_of_sd = math.sqrt(max(1e-9, var_chi)) / e_chi

        # Check pooled normalized residuals (x_ij / mean_i - 1) for box-uniformity too
        rel_res = (sub_mat / means[:, None] - 1.0).ravel()
        kurt_res = float(stats.kurtosis(rel_res, fisher=True))

        # Impossible tight clustering of CVs: cv_of_cvs < 0.30 * theo_cv_of_sd (e.g. < 0.15 for n=3!)
        if cv_of_cvs < min(0.16, 0.32 * theo_cv_of_sd) and len(cvs) >= 10:
            sev = "L1_SMOKING_GUN" if (cv_of_cvs < 0.10 and len(cvs) >= 12) or (cv_of_cvs < 0.15 and kurt_res < -0.75) else "L2_NEEDS_INSPECTION"
            return Finding(
                detector="F4b_CONSTANT_CV",
                severity=sev,
                file=file_path,
                sheet=sheet_name,
                location=loc_label,
                summary=(
                    f"Unnaturally constant replicate CV% across {len(cvs)} groups ({orientation}, n_rep={n_reps}): "
                    f"mean_CV={mean_cv*100:.2f}%, CV-of-CVs={cv_of_cvs:.3f} vs Normal-minimum {theo_cv_of_sd:.3f}"
                ),
                evidence={
                    "orientation": orientation,
                    "n_groups": int(len(cvs)),
                    "n_reps": int(n_reps),
                    "mean_cv": round(mean_cv, 5),
                    "std_cv": round(std_cv, 5),
                    "cv_of_cvs": round(cv_of_cvs, 4),
                    "theoretical_normal_min_cv_of_cvs": round(theo_cv_of_sd, 4),
                    "pooled_residual_kurtosis": round(kurt_res, 4),
                    "sample_cvs_pct": [round(float(x) * 100, 3) for x in cvs[:10]],
                },
            )
        return None

    # Orientation A: columns are replicates (3..6 cols), rows are groups (>= 10)
    if 3 <= len(columns) <= 8:
        max_len = min(len(c[1]) for c in columns)
        if max_len >= 10:
            mat = np.column_stack([c[1][:max_len] for c in columns])
            complete = np.all(np.isfinite(mat), axis=1)
            if np.sum(complete) >= 10:
                f_cv = _check_constant_cv_matrix(mat[complete], "rows_as_groups", f"cols({columns[0][0]}..{columns[-1][0]})")
                if f_cv:
                    findings.append(f_cv)

    # Orientation B: columns are groups (>= 10 cols), rows are replicates (3..6 rows)
    if len(columns) >= 10:
        row_lens = [len(c[1]) for c in columns]
        min_rows = min(row_lens)
        if 3 <= min_rows <= 8:
            mat = np.vstack([c[1][:min_rows] for c in columns])  # shape (n_cols, n_rows)
            complete = np.all(np.isfinite(mat), axis=1)
            if np.sum(complete) >= 10:
                f_cv = _check_constant_cv_matrix(mat[complete], "cols_as_groups", f"rows(1..{min_rows}) across {len(columns)} cols")
                if f_cv:
                    findings.append(f_cv)

    return findings


# ---------------------------------------------------------------------------
# Detector F5 (SEQ6: Cyclic 6-Digit Keyboard-Run Decimals) &
# Detector F6 (Symmetric Rounded Triplicate Offset: Rep2=Rep1+δ, Rep3=Rep1-δ)
# ---------------------------------------------------------------------------

CYCLIC_SEQ6_RUNS = tuple(
    ["".join(str((start + k) % 10) for k in range(6)) for start in range(10)]
    + ["".join(str((start - k) % 10) for k in range(6)) for start in range(10)]
)
CYCLIC_SEQ7_RUNS = tuple(
    ["".join(str((start + k) % 10) for k in range(7)) for start in range(10)]
    + ["".join(str((start - k) % 10) for k in range(7)) for start in range(10)]
)

CI_OR_STAT_HDR_RE = re.compile(
    r"(?:^|[\s_(])(?:mean|basemean|average|avg|median|sd|std|sem|stdev|ci|lower|upper|min|max|bound|err|error|plus|minus|range|q1|q3|iqr)(?:[\s_)]|$)",
    re.IGNORECASE,
)


def _sheet_is_rational_81_grid(raw_num_cells: List[Tuple[str, str, float]]) -> bool:
    """
    Because 1/81 = 0.012345679..., 80/81 = 0.987654321..., and 25/162 = 0.15432098...,
    an assay table whose values are all integer counts divided by 81 or 162 naturally produces
    cyclic 6-digit decimals. Check at the SHEET level: if >= 35% of fractional float cells in
    the sheet lie on an exact k/81 or k/162 rational lattice, the sheet is a rational assay grid.
    """
    frac_vals = [fv for _, s, fv in raw_num_cells if "." in s and "e" not in s.lower() and math.isfinite(fv)]
    if len(frac_vals) < 15:
        return False
    sample = frac_vals[:400]
    for denom in (81, 162, 243, 324, 405, 486):
        hits = sum(1 for v in sample if abs(v * denom - round(v * denom)) < 2e-4)
        if hits / len(sample) >= 0.35:
            return True
    return False


def detect_seq6_keyboard_runs(
    raw_num_cells: List[Tuple[str, str, float]],
    file_path: str,
    sheet_name: str,
) -> List[Finding]:
    """
    Detector F5 (SEQ6): Flags panels/sheets where multiple continuous float cells contain
    6+ cyclic ascending/descending keyboard digit runs (012345..901234, 987654..098765)
    in their fractional digits (excluding rational k/81 or k/162 assay grids).
    """
    if _sheet_is_rational_81_grid(raw_num_cells):
        return []
    hits: List[Dict[str, Any]] = []
    seq7_hits: List[Dict[str, Any]] = []
    for ref, raw_s, fval in raw_num_cells:
        if not math.isfinite(fval):
            continue
        s = raw_s.strip()
        if "." not in s or "e" in s.lower():
            continue
        frac = s.split(".", 1)[1]
        if len(frac) < 6:
            continue
        matched7 = next((run for run in CYCLIC_SEQ7_RUNS if run in frac), None)
        matched6 = next((run for run in CYCLIC_SEQ6_RUNS if run in frac), None)
        if matched7:
            seq7_hits.append({"cell": ref, "raw": s, "run": matched7})
        if matched6:
            hits.append({"cell": ref, "raw": s, "run": matched6})

    findings: List[Finding] = []
    # Deduplicate identical numeric values copied in same sheet? Keep unique (cell) AND count unique values!
    uniq_vals = {h["raw"] for h in hits}
    if len(hits) >= 3 or len(seq7_hits) >= 2:
        sev = "L1_SMOKING_GUN" if (len(uniq_vals) >= 3 or len(seq7_hits) >= 2) else "L2_NEEDS_INSPECTION"
        findings.append(Finding(
            detector="F5_SEQ6_KEYBOARD_RUN",
            severity=sev,
            file=file_path,
            sheet=sheet_name,
            location=",".join(h["cell"] for h in hits[:8]),
            summary=(
                f"Cyclic 6+ digit keyboard-run decimals detected in {len(hits)} cell(s) "
                f"({len(uniq_vals)} distinct values, {len(seq7_hits)} 7-digit runs): "
                + "; ".join(f"{h['cell']}={h['raw']} [{h['run']}]" for h in hits[:5])
            ),
            evidence={
                "total_hits": len(hits),
                "unique_values": len(uniq_vals),
                "seq7_hits": len(seq7_hits),
                "samples": hits[:15],
            },
        ))
    elif len(hits) == 2 and len(uniq_vals) == 2:
        findings.append(Finding(
            detector="F5_SEQ6_KEYBOARD_RUN",
            severity="L2_NEEDS_INSPECTION",
            file=file_path,
            sheet=sheet_name,
            location=",".join(h["cell"] for h in hits),
            summary=(
                f"Two distinct float cells contain cyclic 6-digit keyboard runs: "
                + "; ".join(f"{h['cell']}={h['raw']} [{h['run']}]" for h in hits)
            ),
            evidence={"total_hits": 2, "unique_values": 2, "samples": hits},
        ))
    return findings


def detect_symmetric_triplicate_offsets(
    num_cols: Dict[int, Dict[int, float]],
    headers: Dict[int, str],
    file_path: str,
    sheet_name: str,
    tol: float = 2e-4,
) -> List[Finding]:
    """
    Detector F6 (SYM_TRIPLICATE): Flags replicate triplicates across >= 4 doses/conditions
    where Rep_high - Rep_mid ≈ Rep_mid - Rep_low ≈ δ (within tol=2e-4), especially when δ is
    constant across doses (e.g. Rep2 = Rep1 + δ, Rep3 = Rep1 - δ), checking BOTH:
      - Vertical blocks: 3 adjacent columns across >= 4 rows
      - Horizontal blocks: 3 adjacent rows across >= 4 columns
    """
    findings: List[Finding] = []
    if not num_cols:
        return findings

    def _eval_triplets(triplets: List[Tuple[str, float, float, float]], loc_prefix: str, ori: str) -> Optional[Finding]:
        # Each triplet: (label, v1, v2, v3)
        sym_items: List[Dict[str, Any]] = []
        for lbl, v1, v2, v3 in triplets:
            s_vals = sorted((v1, v2, v3))
            lo, mid, hi = s_vals[0], s_vals[1], s_vals[2]
            d1 = mid - lo
            d2 = hi - mid
            # Must have non-zero spread AND continuous float precision (>= 2 decimals in at least one value, not pure small integers)
            if d1 <= 1e-4 or d2 <= 1e-4:
                continue
            # Exclude exact integer triplets like (10, 12, 14) or 1-decimal tiny rounding steps like (1.1, 1.2, 1.3)
            if all(abs(x - round(x, 1)) < 1e-6 for x in (lo, mid, hi)):
                continue
            asym = abs(d1 - d2)
            if asym <= tol:
                delta = 0.5 * (d1 + d2)
                # Guard against arithmetic grid steps (e.g. dose/time axes)
                sym_items.append({
                    "loc": lbl, "vals": [round(v1, 6), round(v2, 6), round(v3, 6)],
                    "mid": round(mid, 6), "delta": round(delta, 6), "asym": round(asym, 7),
                })

        if len(sym_items) < 4:
            return None

        # Verify the centers (`mid`) are NOT an arithmetic/constant sequence (exclude linear grids!)
        mids = np.array([it["mid"] for it in sym_items])
        if np.std(mids) < 1e-5 or len(np.unique(np.round(mids, 4))) < 3:
            return None
        if len(mids) >= 4 and np.std(np.diff(mids)) < 1e-5:
            return None

        deltas = np.array([it["delta"] for it in sym_items])
        # Check for clusters of constant δ (within 5e-4) across >= 4 conditions!
        best_cluster: List[Dict[str, Any]] = []
        for d_ref in deltas:
            cl = [it for it in sym_items if abs(it["delta"] - d_ref) <= 5e-4]
            if len(cl) > len(best_cluster):
                best_cluster = cl

        if len(best_cluster) >= 4:
            d_med = float(np.median([it["delta"] for it in best_cluster]))
            # Exclude clean round 1-decimal constant grid steps like 0.5, 1.0, 2.0, 5.0, 10.0 on grids
            return Finding(
                detector="F6_SYM_TRIPLICATE_OFFSET",
                severity="L1_SMOKING_GUN",
                file=file_path,
                sheet=sheet_name,
                location=f"[{ori}] {loc_prefix} ({len(best_cluster)}/{len(triplets)} conditions)",
                summary=(
                    f"Symmetric constant-offset triplicate fabrication ({ori}): "
                    f"Rep2≈Rep1+δ, Rep3≈Rep1-δ with constant δ={d_med:.5f} (tol={tol}) across {len(best_cluster)} conditions"
                ),
                evidence={
                    "mode": "constant_delta_symmetric_triplicate",
                    "orientation": ori,
                    "constant_delta": round(d_med, 6),
                    "matched_conditions": len(best_cluster),
                    "total_conditions": len(triplets),
                    "samples": best_cluster[:8],
                },
            )
        # Also check >= 5 exact-symmetric continuous float triplicates (even with varying δ — e.g. reconstructed mean ± SD!)
        # Require high-precision floats (>= 3 decimal places in values!) so 2-decimal rounding ties don't false-positive!
        hi_prec = [
            it for it in sym_items
            if sum(1 for x in it["vals"] if abs(x - round(x, 2)) > 1e-5) >= 2 and it["asym"] <= 1e-4
        ]
        if len(hi_prec) >= 5 and (len(hi_prec) / max(1, len(triplets))) >= 0.50:
            return Finding(
                detector="F6_SYM_TRIPLICATE_OFFSET",
                severity="L1_SMOKING_GUN" if len(hi_prec) >= 6 else "L2_NEEDS_INSPECTION",
                file=file_path,
                sheet=sheet_name,
                location=f"[{ori}] {loc_prefix} ({len(hi_prec)}/{len(triplets)} conditions)",
                summary=(
                    f"Exact symmetric continuous-float triplicates ({ori}): "
                    f"|Rep_hi - Rep_mid - (Rep_mid - Rep_lo)| <= 1e-4 across {len(hi_prec)}/{len(triplets)} conditions"
                ),
                evidence={
                    "mode": "exact_symmetric_triplicate",
                    "orientation": ori,
                    "matched_conditions": len(hi_prec),
                    "total_conditions": len(triplets),
                    "samples": hi_prec[:8],
                },
            )
        return None

    # 1. Vertical sliding window of 3 adjacent columns (c, c+1, c+2)
    col_ids = sorted(num_cols.keys())
    col_set = set(col_ids)
    used_cols: set = set()
    for ci in col_ids:
        if ci in used_cols:
            continue
        if (ci + 1) not in col_set or (ci + 2) not in col_set:
            continue
        # Exclude stat/CI header triplets (e.g. Mean, Mean-SD, Mean+SD)
        hdrs = [headers.get(c, "") for c in (ci, ci + 1, ci + 2)]
        if any(CI_OR_STAT_HDR_RE.search(h) for h in hdrs):
            continue
        common_rows = sorted(set(num_cols[ci].keys()) & set(num_cols[ci + 1].keys()) & set(num_cols[ci + 2].keys()))
        if len(common_rows) < 4 or len(common_rows) > 500:
            continue
        trips = [(f"R{r}", num_cols[ci][r], num_cols[ci + 1][r], num_cols[ci + 2][r]) for r in common_rows]
        f = _eval_triplets(trips, f"cols {idx_to_col(ci)}:{idx_to_col(ci+2)}", "col_triplicate")
        if f:
            findings.append(f)
            used_cols.update((ci, ci + 1, ci + 2))

    # 2. Horizontal sliding window of 3 adjacent rows (r, r+1, r+2) across >= 4 cols
    all_rows = sorted({r for cm in num_cols.values() for r in cm.keys()})
    row_to_cols: Dict[int, Dict[int, float]] = defaultdict(dict)
    for ci, cm in num_cols.items():
        for r, v in cm.items():
            row_to_cols[r][ci] = v
    row_set = set(all_rows)
    used_rows: set = set()
    for r in all_rows[:300]:
        if r in used_rows:
            continue
        if (r + 1) not in row_set or (r + 2) not in row_set:
            continue
        common_c = sorted(set(row_to_cols[r].keys()) & set(row_to_cols[r + 1].keys()) & set(row_to_cols[r + 2].keys()))
        if len(common_c) < 4 or len(common_c) > 200:
            continue
        trips = [(idx_to_col(c), row_to_cols[r][c], row_to_cols[r + 1][c], row_to_cols[r + 2][c]) for c in common_c]
        f = _eval_triplets(trips, f"rows {r}:{r+2}", "row_triplicate")
        if f:
            findings.append(f)
            used_rows.update((r, r + 1, r + 2))

    return findings


# ---------------------------------------------------------------------------
# Deep OOXML (.xlsx / .xlsm) Scanner
# ---------------------------------------------------------------------------

NS_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_PKG_REL = "http://schemas.openxmlformats.org/package/2006/relationships"


def _strip_ns(tag: str) -> str:
    return tag.split("}", 1)[1] if "}" in tag else tag


def _parse_xlsx_shared_strings(zf: zipfile.ZipFile) -> List[str]:
    if "xl/sharedStrings.xml" not in zf.namelist():
        return []
    out: List[str] = []
    try:
        root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
        for si in root:
            if _strip_ns(si.tag) != "si":
                continue
            parts = []
            for elem in si.iter():
                if _strip_ns(elem.tag) == "t" and elem.text:
                    parts.append(elem.text)
            out.append("".join(parts))
    except Exception:
        pass
    return out


def _parse_docprops(zf: zipfile.ZipFile) -> Dict[str, Any]:
    meta: Dict[str, Any] = {}
    for prop_path in ("docProps/core.xml", "docProps/app.xml"):
        if prop_path not in zf.namelist():
            continue
        try:
            root = ET.fromstring(zf.read(prop_path))
            for elem in root:
                key = _strip_ns(elem.tag)
                if elem.text and elem.text.strip():
                    meta[key] = elem.text.strip()
        except Exception:
            pass
    return meta


def scan_xlsx(file_path: str) -> Dict[str, Any]:
    findings: List[Finding] = []
    stats_summary: Dict[str, Any] = {
        "file": file_path,
        "format": Path(file_path).suffix.lower(),
        "sheets": [],
        "total_formulas": 0,
        "benign_formulas": 0,
        "suspicious_formulas": 0,
        "rng_formulas": 0,
        "cache_mismatches": 0,
        "comments_total": 0,
        "hidden_sheets": 0,
        "external_links": [],
        "calc_chain_cells": 0,
        "doc_props": {},
        "error": None,
    }

    try:
        zf = zipfile.ZipFile(file_path, "r")
    except Exception as e:
        stats_summary["error"] = f"zip_open_failed: {e}"
        return {"stats": stats_summary, "findings": []}

    with zf:
        names = set(zf.namelist())
        stats_summary["doc_props"] = _parse_docprops(zf)
        shared_strings = _parse_xlsx_shared_strings(zf)

        # ---- Parse calcChain.xml ----
        if "xl/calcChain.xml" in names:
            try:
                cc_root = ET.fromstring(zf.read("xl/calcChain.xml"))
                stats_summary["calc_chain_cells"] = sum(1 for el in cc_root if _strip_ns(el.tag) == "c")
            except Exception:
                pass

        # ---- Parse external links ----
        for nm in sorted(names):
            if nm.startswith("xl/externalLinks/_rels/") and nm.endswith(".rels"):
                try:
                    rel_root = ET.fromstring(zf.read(nm))
                    for rel in rel_root:
                        tgt = rel.attrib.get("Target", "")
                        if tgt:
                            stats_summary["external_links"].append(tgt)
                            findings.append(Finding(
                                detector="F2c_EXT_LINK",
                                severity="L2_NEEDS_INSPECTION",
                                file=file_path,
                                sheet="(workbook)",
                                location=nm,
                                summary=f"External workbook dependency link embedded: {tgt}",
                                evidence={"target": tgt, "rel_file": nm},
                            ))
                except Exception:
                    pass

        # ---- Parse workbook.xml & rels (sheet names, visibility, definedNames, calcPr) ----
        sheet_entries: List[Dict[str, str]] = []
        rel_map: Dict[str, str] = {}
        if "xl/_rels/workbook.xml.rels" in names:
            try:
                rroot = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                for rel in rroot:
                    rid = rel.attrib.get("Id", "")
                    tgt = rel.attrib.get("Target", "")
                    if rid and tgt:
                        tgt_clean = tgt.lstrip("/")
                        if not tgt_clean.startswith("xl/"):
                            tgt_clean = "xl/" + tgt_clean
                        rel_map[rid] = tgt_clean
            except Exception:
                pass

        calc_mode = "auto"
        if "xl/workbook.xml" in names:
            try:
                wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
                for el in wb_root.iter():
                    tag = _strip_ns(el.tag)
                    if tag == "sheet":
                        sname = el.attrib.get("name", "Sheet")
                        state = el.attrib.get("state", "visible")
                        rid = el.attrib.get(f"{{{NS_REL}}}id", "")
                        target = rel_map.get(rid, "")
                        sheet_entries.append({"name": sname, "state": state, "target": target})
                    elif tag == "definedName":
                        dname = el.attrib.get("name", "")
                        dtext = (el.text or "").strip()
                        if dtext and RNG_DIRECT_RE.search(dtext):
                            findings.append(Finding(
                                detector="F1_RNG_FORMULA",
                                severity="L1_SMOKING_GUN",
                                file=file_path,
                                sheet="(definedName)",
                                location=dname,
                                summary=f"RNG formula hidden in workbook definedName '{dname}': {dtext}",
                                evidence={"defined_name": dname, "formula": dtext},
                            ))
                            stats_summary["rng_formulas"] += 1
                    elif tag == "calcPr":
                        calc_mode = el.attrib.get("calcMode", "auto")
            except Exception:
                pass
        stats_summary["calc_mode"] = calc_mode

        # Fallback if workbook.xml didn't map targets
        if not sheet_entries:
            for nm in sorted(names):
                if re.match(r"xl/worksheets/sheet\d+\.xml$", nm):
                    sheet_entries.append({"name": Path(nm).stem, "state": "visible", "target": nm})

        # Map sheet xml -> comments xml via worksheet rels
        sheet_comment_files: Dict[str, List[str]] = defaultdict(list)
        for se in sheet_entries:
            tgt = se["target"]
            if not tgt:
                continue
            rels_path = f"xl/worksheets/_rels/{Path(tgt).name}.rels"
            if rels_path in names:
                try:
                    rr = ET.fromstring(zf.read(rels_path))
                    for rel in rr:
                        rtgt = rel.attrib.get("Target", "")
                        if "comment" in rtgt.lower():
                            resolved = os.path.normpath(os.path.join("xl/worksheets", rtgt)).replace("\\", "/")
                            sheet_comment_files[se["name"]].append(resolved)
                except Exception:
                    pass

        # Also catch any unmapped comment files
        seen_comment_files = {cf for cfs in sheet_comment_files.values() for cf in cfs}
        for nm in sorted(names):
            if ("comments" in nm.lower() and nm.endswith(".xml") and "_rels" not in nm and nm not in seen_comment_files):
                sheet_comment_files["(unmapped)"].append(nm)

        # ---- Detector F3: Parse all comments & threadedComments ----
        for sname, cfiles in sheet_comment_files.items():
            for cf in cfiles:
                if cf not in names:
                    continue
                try:
                    croot = ET.fromstring(zf.read(cf))
                    authors: List[str] = []
                    for el in croot.iter():
                        if _strip_ns(el.tag) == "author" and el.text:
                            authors.append(el.text.strip())
                    # Legacy comments
                    for el in croot.iter():
                        t = _strip_ns(el.tag)
                        if t == "comment":
                            ref = el.attrib.get("ref", "?")
                            aid = el.attrib.get("authorId")
                            author = authors[int(aid)] if (aid and aid.isdigit() and int(aid) < len(authors)) else ""
                            text_parts = [sub.text for sub in el.iter() if _strip_ns(sub.tag) == "t" and sub.text]
                            ctext = "".join(text_parts).strip()
                            if ctext:
                                stats_summary["comments_total"] += 1
                                if COMMENT_SMOKING_RE.search(ctext):
                                    sev = "L1_SMOKING_GUN"
                                elif COMMENT_SUSPICIOUS_RE.search(ctext):
                                    sev = "L2_NEEDS_INSPECTION"
                                else:
                                    sev = "INFO_BENIGN"
                                if sev != "INFO_BENIGN":
                                    findings.append(Finding(
                                        detector="F3_COMMENT",
                                        severity=sev,
                                        file=file_path,
                                        sheet=sname,
                                        location=ref,
                                        summary=f"Suspicious cell comment by '{author}': {ctext[:160]}",
                                        evidence={"author": author, "text": ctext[:500]},
                                    ))
                        elif t == "threadedComment":
                            ref = el.attrib.get("ref", "?")
                            text_parts = [sub.text for sub in el.iter() if _strip_ns(sub.tag) == "text" and sub.text]
                            ctext = "".join(text_parts).strip()
                            if ctext:
                                stats_summary["comments_total"] += 1
                                if COMMENT_SMOKING_RE.search(ctext):
                                    sev = "L1_SMOKING_GUN"
                                elif COMMENT_SUSPICIOUS_RE.search(ctext):
                                    sev = "L2_NEEDS_INSPECTION"
                                else:
                                    sev = "INFO_BENIGN"
                                if sev != "INFO_BENIGN":
                                    findings.append(Finding(
                                        detector="F3_COMMENT",
                                        severity=sev,
                                        file=file_path,
                                        sheet=sname,
                                        location=ref,
                                        summary=f"Suspicious threaded comment: {ctext[:160]}",
                                        evidence={"text": ctext[:500]},
                                    ))
                except Exception:
                    pass

        # ---- Pass 1 over worksheets: collect cell values, formulas (expanding shared), hidden rows/cols ----
        all_sheets_vals: Dict[str, Dict[str, Any]] = {}
        all_sheets_formulas: Dict[str, List[Dict[str, Any]]] = {}
        all_sheets_headers: Dict[str, Dict[int, str]] = {}
        all_sheets_num_cols: Dict[str, Dict[int, Dict[int, float]]] = {}
        all_sheets_raw_nums: Dict[str, List[Tuple[str, str, float]]] = {}

        for se in sheet_entries:
            sname = se["name"]
            state = se["state"]
            tgt = se["target"]
            stats_summary["sheets"].append({"name": sname, "state": state})
            if not tgt or tgt not in names:
                continue

            s_vals: Dict[str, Any] = {}
            s_forms: List[Dict[str, Any]] = []
            s_headers: Dict[int, str] = {}
            s_num_cols: Dict[int, Dict[int, float]] = defaultdict(dict)
            s_raw_nums: List[Tuple[str, str, float]] = []
            shared_master: Dict[str, Tuple[str, str]] = {}

            hidden_cols: set = set()
            hidden_rows: set = set()
            hidden_numeric_cells = 0
            total_numeric_cells = 0

            try:
                ws_root = ET.fromstring(zf.read(tgt))
            except Exception:
                continue

            # Parse hidden cols
            for el in ws_root.iter():
                tag = _strip_ns(el.tag)
                if tag == "col":
                    if el.attrib.get("hidden") in ("1", "true", "True"):
                        cmin = int(el.attrib.get("min", "0"))
                        cmax = int(el.attrib.get("max", "0"))
                        for ci in range(cmin, min(cmax + 1, cmin + 500)):
                            hidden_cols.add(ci)
                elif tag == "row":
                    rnum = int(el.attrib.get("r", "0") or "0")
                    is_hrow = el.attrib.get("hidden") in ("1", "true", "True")
                    if is_hrow and rnum > 0:
                        hidden_rows.add(rnum)
                    for c_el in el:
                        if _strip_ns(c_el.tag) != "c":
                            continue
                        cref = c_el.attrib.get("r", "")
                        ctype = c_el.attrib.get("t", "n")
                        parsed = parse_cell_ref(cref)
                        if not parsed:
                            continue
                        ci, ri = parsed

                        f_el = None
                        v_el = None
                        is_el = None
                        for child in c_el:
                            ct = _strip_ns(child.tag)
                            if ct == "f":
                                f_el = child
                            elif ct == "v":
                                v_el = child
                            elif ct == "is":
                                is_el = child

                        # Parse value
                        val: Any = None
                        if ctype == "s" and v_el is not None and v_el.text and v_el.text.isdigit():
                            idx_ss = int(v_el.text)
                            if 0 <= idx_ss < len(shared_strings):
                                val = shared_strings[idx_ss]
                        elif ctype == "inlineStr" and is_el is not None:
                            val = "".join(t.text for t in is_el.iter() if _strip_ns(t.tag) == "t" and t.text)
                        elif ctype in ("str", "e"):
                            val = v_el.text if v_el is not None else None
                        elif ctype == "b":
                            val = (v_el.text == "1") if v_el is not None else None
                        else:
                            if v_el is not None and v_el.text is not None:
                                try:
                                    fval = float(v_el.text)
                                    if math.isfinite(fval):
                                        val = fval
                                        total_numeric_cells += 1
                                        s_num_cols[ci][ri] = fval
                                        if f_el is None:
                                            s_raw_nums.append((cref, v_el.text, fval))
                                        if is_hrow or (ci in hidden_cols):
                                            hidden_numeric_cells += 1
                                except ValueError:
                                    val = v_el.text

                        if val is not None:
                            s_vals[cref] = val
                            # Capture first non-empty string near top of column as header
                            if isinstance(val, str) and ri <= 5 and ci not in s_headers:
                                s_headers[ci] = val.strip()

                        # Parse formula (including shared formula expansion)
                        if f_el is not None:
                            ftype = f_el.attrib.get("t", "normal")
                            si = f_el.attrib.get("si")
                            ftext = (f_el.text or "").strip()
                            if ftype == "shared" and si is not None:
                                if ftext:
                                    shared_master[si] = (cref, ftext)
                                elif si in shared_master:
                                    base_ref, base_form = shared_master[si]
                                    ftext = translate_shared_formula(base_form, base_ref, cref)
                            if ftext:
                                s_forms.append({
                                    "ref": cref,
                                    "col": ci,
                                    "row": ri,
                                    "formula": ftext,
                                    "ftype": ftype,
                                    "cached_val": val,
                                    "ctype": ctype,
                                })

            all_sheets_vals[sname] = s_vals
            all_sheets_formulas[sname] = s_forms
            all_sheets_headers[sname] = s_headers
            all_sheets_num_cols[sname] = s_num_cols
            all_sheets_raw_nums[sname] = s_raw_nums

            # ---- Detector F3: Hidden / veryHidden sheet & hidden rows/cols ----
            if state in ("hidden", "veryHidden"):
                stats_summary["hidden_sheets"] += 1
                if total_numeric_cells >= 5 or len(s_forms) > 0 or state == "veryHidden":
                    findings.append(Finding(
                        detector="F3_HIDDEN_SHEET",
                        severity="L2_NEEDS_INSPECTION",
                        file=file_path,
                        sheet=sname,
                        location="(entire sheet)",
                        summary=f"Workbook contains {state} sheet '{sname}' with {total_numeric_cells} numeric cells and {len(s_forms)} formulas",
                        evidence={"state": state, "numeric_cells": total_numeric_cells, "formula_cells": len(s_forms)},
                    ))
            elif hidden_numeric_cells >= 8:
                findings.append(Finding(
                    detector="F3_HIDDEN_ROWS_COLS",
                    severity="L2_NEEDS_INSPECTION",
                    file=file_path,
                    sheet=sname,
                    location=f"hidden_rows={len(hidden_rows)}, hidden_cols={len(hidden_cols)}",
                    summary=f"Sheet '{sname}' hides {hidden_numeric_cells} numeric payload cells in hidden rows/columns",
                    evidence={
                        "hidden_numeric_cells": hidden_numeric_cells,
                        "hidden_rows_count": len(hidden_rows),
                        "hidden_cols_count": len(hidden_cols),
                        "sample_hidden_rows": sorted(list(hidden_rows))[:15],
                        "sample_hidden_cols": [idx_to_col(c) for c in sorted(list(hidden_cols))[:15]],
                    },
                ))

        # ---- Pass 2: Classify every formula (F1, F2a/b/c) & check cached-value contradiction (F2d) ----
        for sname, s_forms in all_sheets_formulas.items():
            if not s_forms:
                continue
            forms_by_col: Dict[int, List[Tuple[int, str]]] = defaultdict(list)
            for fm in s_forms:
                forms_by_col[fm["col"]].append((fm["row"], fm["formula"]))

            f2_col_findings: Dict[Tuple[str, int], List[Finding]] = defaultdict(list)
            cache_mismatches_sheet: List[Finding] = []

            for fm in s_forms:
                stats_summary["total_formulas"] += 1
                cat, finding = classify_formula(
                    formula=fm["formula"],
                    sheet=sname,
                    cell_ref=fm["ref"],
                    file_path=file_path,
                    all_sheets_vals=all_sheets_vals,
                    sheet_headers=all_sheets_headers[sname],
                    sheet_formulas_by_col=forms_by_col,
                )
                if cat == "L1_RNG":
                    stats_summary["rng_formulas"] += 1
                    stats_summary["suspicious_formulas"] += 1
                    if finding:
                        findings.append(finding)
                elif cat != "BENIGN":
                    stats_summary["suspicious_formulas"] += 1
                    if finding:
                        # Group repetitive per-column F2 findings cleanly while preserving exact first cells
                        f2_col_findings[(finding.detector, fm["col"])].append(finding)
                else:
                    stats_summary["benign_formulas"] += 1

                # ---- Detector F2d: Cached value <v> contradiction ----
                cached_v = fm["cached_val"]
                if (
                    cat != "L1_RNG"
                    and isinstance(cached_v, (int, float))
                    and not isinstance(cached_v, bool)
                    and math.isfinite(cached_v)
                    and fm["ftype"] != "array"
                ):
                    expected_v = safe_eval_excel_formula(fm["formula"], sname, all_sheets_vals)
                    if expected_v is not None and math.isfinite(expected_v):
                        abs_err = abs(expected_v - cached_v)
                        scale = max(abs(expected_v), abs(cached_v), 1e-12)
                        rel_err = abs_err / scale
                        if abs_err > 1e-3 and rel_err > 0.015:
                            stats_summary["cache_mismatches"] += 1
                            cache_mismatches_sheet.append(Finding(
                                detector="F2d_CACHE_MISMATCH",
                                severity="L1_SMOKING_GUN" if calc_mode != "manual" else "L2_NEEDS_INSPECTION",
                                file=file_path,
                                sheet=sname,
                                location=fm["ref"],
                                summary=(
                                    f"Formula cached value <v> contradicts formula result: "
                                    f"={fm['formula']} evaluates to {expected_v:.6g} but cached <v>={cached_v:.6g} "
                                    f"(rel_err={rel_err*100:.2f}%, calcMode={calc_mode})"
                                ),
                                evidence={
                                    "formula": "=" + fm["formula"],
                                    "expected_val": round(expected_v, 8),
                                    "cached_val": round(cached_v, 8),
                                    "rel_err": round(rel_err, 6),
                                    "calc_mode": calc_mode,
                                },
                            ))

            # Emit grouped F2 findings (keep up to 10 individual examples per col/detector, summarize if >10)
            for (det, ci), flist in f2_col_findings.items():
                if len(flist) <= 5:
                    findings.extend(flist)
                else:
                    # Emit consolidated finding with exact range + sample cells
                    top_sev = max(flist, key=lambda x: SEVERITY_RANK.get(x.severity, 0)).severity
                    sample_cells = [
                        {"cell": f.location, "formula": f.evidence.get("formula", "")}
                        for f in flist[:8]
                    ]
                    findings.append(Finding(
                        detector=det,
                        severity=top_sev,
                        file=file_path,
                        sheet=sname,
                        location=f"{flist[0].location}:{flist[-1].location} ({len(flist)} cells)",
                        summary=f"{len(flist)} cells in col {idx_to_col(ci)} flagged by {det}; first: {flist[0].summary}",
                        evidence={
                            "count": len(flist),
                            "first_cell": flist[0].location,
                            "last_cell": flist[-1].location,
                            "samples": sample_cells,
                        },
                    ))

            # Emit cache mismatches (cap per sheet to avoid flooding if stale calcMode)
            if len(cache_mismatches_sheet) <= 10:
                findings.extend(cache_mismatches_sheet)
            else:
                # If dozens of cells mismatch in a workbook, check if stale calculation vs selective tamper
                findings.append(Finding(
                    detector="F2d_CACHE_MISMATCH",
                    severity="L2_NEEDS_INSPECTION",
                    file=file_path,
                    sheet=sname,
                    location=f"{cache_mismatches_sheet[0].location}..{cache_mismatches_sheet[-1].location} ({len(cache_mismatches_sheet)} cells)",
                    summary=(
                        f"{len(cache_mismatches_sheet)} formula cells have cached <v> diverging from re-evaluation "
                        f"(possible stale workbook calc or bulk XML override; calcMode={calc_mode})"
                    ),
                    evidence={
                        "count": len(cache_mismatches_sheet),
                        "samples": [asdict(x) for x in cache_mismatches_sheet[:6]],
                    },
                ))

        # ---- Pass 3b: Detectors F5 (SEQ6 Keyboard Runs) & F6 (Symmetric Triplicate Offsets) ----
        for sname in all_sheets_num_cols.keys():
            raw_nums = all_sheets_raw_nums.get(sname, [])
            if raw_nums:
                findings.extend(detect_seq6_keyboard_runs(raw_nums, file_path, sname))
            num_cols = all_sheets_num_cols.get(sname, {})
            if num_cols:
                findings.extend(detect_symmetric_triplicate_offsets(num_cols, all_sheets_headers.get(sname, {}), file_path, sname))

        # ---- Pass 3: Detector F4 (Post-Paste Jitter, Constant-Offset & Constant-CV) on BOTH Columns AND Rows ----
        for sname, num_cols in all_sheets_num_cols.items():
            if len(num_cols) < 2:
                continue
            # Align columns by common row indices!
            all_rows = sorted({r for col_map in num_cols.values() for r in col_map.keys()})
            if len(all_rows) < 2:
                continue
            row_to_pos = {r: idx for idx, r in enumerate(all_rows)}
            col_indices = sorted(num_cols.keys())
            col_arrays: List[Tuple[str, np.ndarray]] = []
            for ci in col_indices:
                cmap = num_cols[ci]
                if len(cmap) < 3:
                    continue
                arr = np.full(len(all_rows), np.nan, dtype=float)
                for r, v in cmap.items():
                    arr[row_to_pos[r]] = v
                hdr = all_sheets_headers[sname].get(ci, "")
                cname = f"{idx_to_col(ci)}({hdr[:24]})" if hdr else f"Col_{idx_to_col(ci)}"
                col_arrays.append((cname, arr))
            if len(col_arrays) >= 2 and len(all_rows) >= 3:
                findings.extend(detect_post_paste_jitter_and_cv(col_arrays, file_path, sname, axis_label="col"))

            # Horizontal Row-Oriented Scan (GraphPad Prism frequently arranges groups/replicates along rows!)
            if len(col_indices) >= 6:
                col_to_pos = {ci: idx for idx, ci in enumerate(col_indices)}
                row_arrays: List[Tuple[str, np.ndarray]] = []
                s_vals_map = all_sheets_vals.get(sname, {})
                for r in all_rows[:250]:  # cap for huge omics tables; GraphPad Prism sheets are <=250 rows
                    arr = np.full(len(col_indices), np.nan, dtype=float)
                    cnt = 0
                    for ci in col_indices:
                        v = num_cols[ci].get(r)
                        if v is not None:
                            arr[col_to_pos[ci]] = v
                            cnt += 1
                    if cnt >= 6:
                        # Try left-most string label on this row (cols A..C)
                        rlbl = ""
                        for lc in ("A", "B", "C"):
                            lv = s_vals_map.get(f"{lc}{r}")
                            if isinstance(lv, str) and lv.strip():
                                rlbl = lv.strip()[:24]
                                break
                        rname = f"Row_{r}({rlbl})" if rlbl else f"Row_{r}"
                        row_arrays.append((rname, arr))
                if len(row_arrays) >= 2:
                    findings.extend(detect_post_paste_jitter_and_cv(row_arrays, file_path, sname, axis_label="row"))

    return {"stats": stats_summary, "findings": [asdict(f) for f in findings]}


# ---------------------------------------------------------------------------
# Legacy .xls Scanner (via xlrd)
# ---------------------------------------------------------------------------

def scan_xls(file_path: str) -> Dict[str, Any]:
    findings: List[Finding] = []
    stats_summary: Dict[str, Any] = {
        "file": file_path,
        "format": ".xls",
        "sheets": [],
        "total_formulas": 0,
        "hidden_sheets": 0,
        "error": None,
    }
    if xlrd is None:
        stats_summary["error"] = "xlrd_not_installed"
        return {"stats": stats_summary, "findings": []}

    # Also do a raw binary string scan for RNG function names (BIFF formulas store function tokens,
    # while external/add-in names or literal formula strings can appear in binary streams)
    try:
        wb = xlrd.open_workbook(file_path, formatting_info=False)
    except Exception as e:
        stats_summary["error"] = f"xlrd_open_failed: {e}"
        return {"stats": stats_summary, "findings": []}

    for sh in wb.sheets():
        vis = getattr(sh, "visibility", 0)
        state = {0: "visible", 1: "hidden", 2: "veryHidden"}.get(vis, str(vis))
        stats_summary["sheets"].append({"name": sh.name, "state": state})
        if vis in (1, 2):
            stats_summary["hidden_sheets"] += 1
            findings.append(Finding(
                detector="F3_HIDDEN_SHEET",
                severity="L2_NEEDS_INSPECTION",
                file=file_path,
                sheet=sh.name,
                location="(entire sheet)",
                summary=f"Legacy .xls contains {state} sheet '{sh.name}' ({sh.nrows}x{sh.ncols})",
                evidence={"state": state, "nrows": sh.nrows, "ncols": sh.ncols},
            ))

        col_arrays: List[Tuple[str, np.ndarray]] = []
        for c in range(sh.ncols):
            vals = np.full(sh.nrows, np.nan, dtype=float)
            hdr = ""
            n_num = 0
            for r in range(sh.nrows):
                cell = sh.cell(r, c)
                if cell.ctype == xlrd.XL_CELL_NUMBER:
                    vals[r] = float(cell.value)
                    n_num += 1
                elif cell.ctype == xlrd.XL_CELL_TEXT:
                    txt = str(cell.value).strip()
                    if r < 5 and not hdr and txt:
                        hdr = txt
                    if txt.startswith("=") and RNG_DIRECT_RE.search(txt):
                        findings.append(Finding(
                            detector="F1_RNG_FORMULA",
                            severity="L1_SMOKING_GUN",
                            file=file_path,
                            sheet=sh.name,
                            location=f"{idx_to_col(c+1)}{r+1}",
                            summary=f"Literal RNG formula text found in .xls cell: {txt}",
                            evidence={"formula": txt},
                        ))
            if n_num >= 3:
                cname = f"{idx_to_col(c+1)}({hdr[:24]})" if hdr else f"Col_{idx_to_col(c+1)}"
                col_arrays.append((cname, vals))
        findings.extend(detect_post_paste_jitter_and_cv(col_arrays, file_path, sh.name))

    return {"stats": stats_summary, "findings": [asdict(f) for f in findings]}


# ---------------------------------------------------------------------------
# CSV / TSV Scanner
# ---------------------------------------------------------------------------

def scan_delimited(file_path: str) -> Dict[str, Any]:
    findings: List[Finding] = []
    stats_summary: Dict[str, Any] = {
        "file": file_path,
        "format": Path(file_path).suffix.lower(),
        "rows": 0,
        "numeric_cols": 0,
        "error": None,
    }
    try:
        opener = gzip.open if file_path.endswith(".gz") else open
        with opener(file_path, "rt", encoding="utf-8", errors="replace") as fh:
            lines = []
            for _ in range(5000):
                ln = fh.readline()
                if not ln:
                    break
                if ln.startswith("#") or ln.startswith("!"):
                    continue
                lines.append(ln)
        if len(lines) < 4:
            return {"stats": stats_summary, "findings": []}

        # Detect delimiter
        sample = "".join(lines[:20])
        delim = "\t" if (file_path.endswith((".tsv", ".tsv.gz")) or sample.count("\t") > sample.count(",")) else ","
        reader = list(csv.reader(lines, delimiter=delim))
        if not reader:
            return {"stats": stats_summary, "findings": []}

        max_cols = max(len(r) for r in reader[:50])
        if max_cols < 2 or max_cols > 2000:
            return {"stats": stats_summary, "findings": []}

        headers = reader[0]
        data_rows = reader[1:]
        stats_summary["rows"] = len(data_rows)

        # Scan for literal leaked Excel RNG formulas exported to CSV/TSV
        for r_idx, row in enumerate(data_rows[:1000], start=2):
            for c_idx, cell in enumerate(row):
                if cell.startswith("=") and RNG_DIRECT_RE.search(cell):
                    findings.append(Finding(
                        detector="F1_RNG_FORMULA",
                        severity="L1_SMOKING_GUN",
                        file=file_path,
                        sheet="(csv)",
                        location=f"R{r_idx}C{c_idx+1}",
                        summary=f"Literal RNG formula leaked into delimited text file: {cell}",
                        evidence={"formula": cell},
                    ))

        # Parse numeric columns
        col_arrays: List[Tuple[str, np.ndarray]] = []
        n_rows = len(data_rows)
        for c in range(max_cols):
            arr = np.full(n_rows, np.nan, dtype=float)
            n_num = 0
            for r_i, row in enumerate(data_rows):
                if c >= len(row):
                    continue
                s = row[c].strip()
                if not s:
                    continue
                try:
                    v = float(s)
                    if math.isfinite(v):
                        arr[r_i] = v
                        n_num += 1
                except ValueError:
                    pass
            if n_num >= max(3, int(0.4 * min(n_rows, 50))):
                hdr = headers[c].strip() if c < len(headers) else f"Col_{c+1}"
                col_arrays.append((hdr[:32] or f"Col_{c+1}", arr))

        stats_summary["numeric_cols"] = len(col_arrays)
        findings.extend(detect_post_paste_jitter_and_cv(col_arrays, file_path, "(delimited)"))
    except Exception as e:
        stats_summary["error"] = f"delimited_parse_failed: {e}"

    return {"stats": stats_summary, "findings": [asdict(f) for f in findings]}


# ---------------------------------------------------------------------------
# Unified Entrypoint
# ---------------------------------------------------------------------------

def scan_file(file_path: str) -> Dict[str, Any]:
    p = file_path.lower()
    if p.endswith((".xlsx", ".xlsm")):
        return scan_xlsx(file_path)
    if p.endswith(".xls"):
        return scan_xls(file_path)
    if p.endswith((".csv", ".tsv", ".csv.gz", ".tsv.gz", ".txt")):
        return scan_delimited(file_path)
    return {"stats": {"file": file_path, "error": "unsupported_extension"}, "findings": []}


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser(description="Excel/Tabular Formula-Leak & RNG Fabrication Forensic Hunter")
    ap.add_argument("targets", nargs="+", help="Files or directories to scan")
    ap.add_argument("--out", default="", help="Optional JSON output file")
    args = ap.parse_args()

    files: List[str] = []
    exts = (".xlsx", ".xlsm", ".xls", ".csv", ".tsv")
    for t in args.targets:
        tp = Path(t)
        if tp.is_file():
            files.append(str(tp))
        elif tp.is_dir():
            for root, dirs, fnames in os.walk(tp):
                dirs[:] = [d for d in dirs if d not in ("venv", ".venv", "__pycache__", ".git", "site-packages")]
                for fn in fnames:
                    if fn.lower().endswith(exts):
                        files.append(os.path.join(root, fn))

    results = []
    for fp in sorted(set(files)):
        results.append(scan_file(fp))

    summary = {
        "files_scanned": len(results),
        "l1_findings": sum(1 for r in results for f in r["findings"] if f["severity"] == "L1_SMOKING_GUN"),
        "l2_findings": sum(1 for r in results for f in r["findings"] if f["severity"] == "L2_NEEDS_INSPECTION"),
        "results": results,
    }
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(summary, fh, indent=2, ensure_ascii=False)
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, indent=2))


if __name__ == "__main__":
    main()
