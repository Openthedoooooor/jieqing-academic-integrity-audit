"""
Source Data Excel (.xlsx/.xlsm) & CSV/TSV Forensic Auditor.

Modeled after the April 2025 Nature PubPeer Source Data discovery (Nicholas Brown &
Elisabeth Bik: >=4 contiguous duplicate floats and +0.2/+0.3 constant-offset copies).

Capabilities:
1. Direct OOXML ZIP/XML parsing (docProps/core.xml, docProps/app.xml, xl/workbook.xml,
   xl/worksheets/sheet*.xml, xl/sharedStrings.xml) + openpyxl cross-check:
   - Exact raw IEEE 754 floating-point strings from XML <v> (not display-rounded).
   - Author / lastModifiedBy / created / modified metadata & timestamp anomaly checks.
   - Hidden / veryHidden sheets, hidden rows & columns containing non-empty data.
   - Deterministic Excel formula re-evaluation vs cached <v> discrepancy detection (L1).
   - Hardcoded literal overrides embedded inside formula columns (L2).
2. 3-Tier Numerical Sequence Duplication Detector (across columns, sheets, workbooks):
   - Tier 1: Exact contiguous float sequence duplicates (length >= 4, tol 1e-9).
   - Tier 2: First-difference constant-offset duplicates (diff(A) == diff(B), tol 1e-6 -> B = A + c).
   - Tier 3: Linear-scaled duplicates (B = a*A + b, |r| > 0.9999, length >= 5, non-monotonic).
   - Smart False-Positive Filters excluding monotonic time/dose/wavelength/index axes,
     arithmetic/geometric progressions, small/monotonic integer counts {0,1,2,3...},
     constant arrays, and normalized 1.0 baseline columns.
"""

from __future__ import annotations

import csv
import math
import re
import statistics
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import openpyxl
from openpyxl.utils import column_index_from_string, get_column_letter

if __package__ in (None, ""):
    import sys as _sys

    _sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = "vector_excel"

from .schema import ForensicFinding, sort_findings, summarize_findings

ENGINE_NAME = "excel_forensics"

# Axis-like headers (only used together with monotonicity + coarse grid check)
_AXIS_HEADER_RE = re.compile(
    r"^\s*(?:"
    r"time|t\b|hour|hours|hr|hrs|min|mins|minute|minutes|sec|secs|second|seconds|"
    r"day|days|week|weeks|month|months|year|years|age|"
    r"conc|concentration|dose|dosage|dilution|molarity|"
    r"wavelength|lambda|wavenumber|raman\s*shift|shift|2\s*theta|2theta|theta|angle|ppm|m/z|mz|"
    r"rt|retention\s*time|temp|temperature|voltage|potential|current|freq|frequency|"
    r"index|idx|id|no\.?|number|step|bin|cycle|frame|pixel|slice|depth|distance|position|"
    r"x|x[\s_-]*axis|sample\s*(?:id|no|num|#)"
    r")(?:\s*[\(\[（].*[\)\]）])?\s*$",
    re.IGNORECASE,
)

# Formula normalization keywords (e.g., =B2/$B$2 or =B2*100)
_NORM_HEADER_RE = re.compile(
    r"(?:norm|normalized|relative|fold|ratio|percent|%|scaled|index|baseline|log2|log10)",
    re.IGNORECASE,
)

# Suspicious third-party / template metadata strings (strictly L3/L2 triage)
_SUSPICIOUS_META_RE = re.compile(
    r"(?:paper\s*mill|ghost\s*writ|fake|fabricat|template\s*user|auto[\s_-]*gen|"
    r"editing\s*service|medjaden|letpub|enago|editage)",
    re.IGNORECASE,
)

_CELL_REF_RE = re.compile(r"^([A-Z]+)(\d+)$")


@dataclass
class CellRecord:
    row: int
    col: int
    coord: str
    raw_value_str: Optional[str] = None
    float_value: Optional[float] = None
    text_value: Optional[str] = None
    formula: Optional[str] = None
    is_shared_formula: bool = False
    cell_type: str = ""
    num_fmt: Optional[str] = None


@dataclass
class NumericSegment:
    workbook_name: str
    workbook_path: str
    sheet_name: str
    is_hidden_sheet: bool
    col: int
    col_letter: str
    header: str
    rows: List[int]
    values: np.ndarray
    raw_strings: List[str]
    has_formulas: List[bool]
    formulas: List[Optional[str]]
    orientation: str = "col"  # "col" (vertical) | "row" (horizontal)
    cols: List[int] = field(default_factory=list)

    @property
    def seg_id(self) -> str:
        if self.orientation == "row":
            c0 = get_column_letter(self.cols[0]) if self.cols else self.col_letter
            return f"{self.workbook_name}::{self.sheet_name}::ROW{self.rows[0]}::{c0}"
        return f"{self.workbook_name}::{self.sheet_name}::{self.col_letter}::{self.rows[0]}"

    def cell_range(self, start_idx: int, end_idx_excl: int) -> str:
        if self.orientation == "row" and self.cols:
            c1 = get_column_letter(self.cols[start_idx])
            c2 = get_column_letter(self.cols[end_idx_excl - 1])
            r = self.rows[start_idx]
            return f"{self.sheet_name}!{c1}{r}:{c2}{r}"
        r1 = self.rows[start_idx]
        r2 = self.rows[end_idx_excl - 1]
        return f"{self.sheet_name}!{self.col_letter}{r1}:{self.col_letter}{r2}"


def _strip_ns(tag: str) -> str:
    if "}" in tag:
        return tag.split("}", 1)[1]
    return tag


def _parse_iso_dt(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    s = value.strip()
    if not s:
        return None
    try:
        if s.endswith("Z"):
            s = s[:-1] + "+00:00"
        dt = datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except ValueError:
        for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y-%m-%d %H:%M:%S"):
            try:
                return datetime.strptime(value.strip(), fmt).replace(tzinfo=timezone.utc)
            except ValueError:
                continue
    return None


def _parse_coord(coord: str) -> Optional[Tuple[int, int]]:
    m = _CELL_REF_RE.match(coord.upper())
    if not m:
        return None
    col_idx = column_index_from_string(m.group(1))
    row_idx = int(m.group(2))
    return row_idx, col_idx


def _try_float(s: Optional[str]) -> Optional[float]:
    if s is None:
        return None
    st = s.strip()
    if not st:
        return None
    try:
        val = float(st)
        if math.isfinite(val):
            return val
        return None
    except ValueError:
        return None


def _decimal_places_from_str(s: str) -> int:
    st = s.strip().lower()
    if "e" in st:
        mantissa = st.split("e", 1)[0]
        if "." in mantissa:
            return len(mantissa.split(".", 1)[1].rstrip("0"))
        return 0
    if "." in st:
        frac = st.split(".", 1)[1]
        return len(frac.rstrip("0"))
    return 0


def _has_ieee754_artifact(raw_str: str) -> bool:
    """Detect telltale IEEE 754 float-addition precision artifacts like 1.2000000000000002."""
    st = raw_str.strip()
    if "." not in st or "e" in st.lower():
        return False
    frac = st.split(".", 1)[1]
    if len(frac) < 12:
        return False
    return bool(re.search(r"(?:0000000+[1-9]|9999999+[0-8])$", frac))


# ---------------------------------------------------------------------------
# Direct OOXML ZIP/XML Parser + openpyxl cross-check
# ---------------------------------------------------------------------------


def _parse_xlsx_xml(xlsx_path: Path) -> Dict[str, Any]:
    """Directly parse .xlsx as ZIP/XML to preserve raw IEEE-754 strings and structural tags."""
    result: Dict[str, Any] = {
        "file_path": str(xlsx_path),
        "file_name": xlsx_path.name,
        "core_metadata": {},
        "app_metadata": {},
        "sheets": [],  # list of sheet dicts
    }

    with zipfile.ZipFile(xlsx_path, "r") as zf:
        names = set(zf.namelist())

        # 1. docProps/core.xml
        if "docProps/core.xml" in names:
            root = ET.fromstring(zf.read("docProps/core.xml"))
            core: Dict[str, str] = {}
            for child in root:
                tag = _strip_ns(child.tag)
                if child.text and child.text.strip():
                    core[tag] = child.text.strip()
            result["core_metadata"] = core

        # 2. docProps/app.xml
        if "docProps/app.xml" in names:
            root = ET.fromstring(zf.read("docProps/app.xml"))
            app: Dict[str, str] = {}
            for child in root:
                tag = _strip_ns(child.tag)
                if child.text and child.text.strip():
                    app[tag] = child.text.strip()
            result["app_metadata"] = app

        # 3. xl/sharedStrings.xml
        shared_strings: List[str] = []
        if "xl/sharedStrings.xml" in names:
            ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in ss_root:
                if _strip_ns(si.tag) != "si":
                    continue
                parts: List[str] = []
                for elem in si.iter():
                    if _strip_ns(elem.tag) == "t" and elem.text is not None:
                        parts.append(elem.text)
                shared_strings.append("".join(parts))

        # 4. xl/_rels/workbook.xml.rels
        rid_to_target: Dict[str, str] = {}
        if "xl/_rels/workbook.xml.rels" in names:
            rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            for rel in rels_root:
                if _strip_ns(rel.tag) != "Relationship":
                    continue
                rid = rel.attrib.get("Id", "")
                target = rel.attrib.get("Target", "")
                if target.startswith("/"):
                    target = target.lstrip("/")
                elif not target.startswith("xl/"):
                    target = "xl/" + target
                rid_to_target[rid] = target

        # 5. xl/workbook.xml
        sheet_specs: List[Dict[str, Any]] = []
        if "xl/workbook.xml" in names:
            wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
            for elem in wb_root.iter():
                if _strip_ns(elem.tag) == "sheet":
                    rid = ""
                    for k, v in elem.attrib.items():
                        if k.endswith("}id") or k == "r:id" or k == "id":
                            rid = v
                    sheet_specs.append(
                        {
                            "name": elem.attrib.get("name", "Sheet"),
                            "sheet_id": elem.attrib.get("sheetId", ""),
                            "state": elem.attrib.get("state", "visible"),
                            "target": rid_to_target.get(rid, ""),
                        }
                    )

        # 6. Parse each worksheet XML
        for spec in sheet_specs:
            target = spec["target"]
            sheet_info: Dict[str, Any] = {
                "name": spec["name"],
                "state": spec["state"],
                "target": target,
                "hidden_rows": set(),
                "hidden_cols": set(),
                "cells": {},  # (row, col) -> CellRecord
            }
            if target not in names:
                result["sheets"].append(sheet_info)
                continue

            ws_root = ET.fromstring(zf.read(target))
            shared_formula_masters: Dict[str, str] = {}

            for elem in ws_root:
                tag = _strip_ns(elem.tag)
                if tag == "cols":
                    for col_el in elem:
                        if _strip_ns(col_el.tag) == "col" and col_el.attrib.get("hidden") in ("1", "true"):
                            cmin = int(col_el.attrib.get("min", "0"))
                            cmax = int(col_el.attrib.get("max", str(cmin)))
                            # Cap pathological Excel max-column hide (e.g. cols 20..16384 empty)
                            for c_idx in range(cmin, min(cmax, 500) + 1):
                                sheet_info["hidden_cols"].add(c_idx)
                elif tag == "sheetData":
                    for row_el in elem:
                        if _strip_ns(row_el.tag) != "row":
                            continue
                        row_num = int(row_el.attrib.get("r", "0"))
                        if row_el.attrib.get("hidden") in ("1", "true"):
                            sheet_info["hidden_rows"].add(row_num)
                        col_cursor = 0
                        for c_el in row_el:
                            if _strip_ns(c_el.tag) != "c":
                                continue
                            coord = c_el.attrib.get("r", "")
                            parsed = _parse_coord(coord) if coord else None
                            if parsed is not None:
                                r_idx, c_idx = parsed
                                col_cursor = c_idx
                            else:
                                col_cursor += 1
                                r_idx, c_idx = row_num, col_cursor
                                coord = f"{get_column_letter(c_idx)}{r_idx}"

                            c_type = c_el.attrib.get("t", "")
                            raw_v: Optional[str] = None
                            formula_text: Optional[str] = None
                            is_shared_f = False
                            inline_text: Optional[str] = None

                            for child in c_el:
                                ctag = _strip_ns(child.tag)
                                if ctag == "v" and child.text is not None:
                                    raw_v = child.text
                                elif ctag == "f":
                                    ftype = child.attrib.get("t", "")
                                    si = child.attrib.get("si")
                                    if child.text and child.text.strip():
                                        formula_text = "=" + child.text.strip().lstrip("=")
                                        if ftype == "shared" and si is not None:
                                            shared_formula_masters[si] = formula_text
                                            is_shared_f = True
                                    elif ftype == "shared" and si is not None:
                                        is_shared_f = True
                                        formula_text = shared_formula_masters.get(
                                            si, f"=SHARED_FORMULA({si})"
                                        )
                                elif ctag == "is":
                                    t_parts = [
                                        t_el.text
                                        for t_el in child.iter()
                                        if _strip_ns(t_el.tag) == "t" and t_el.text
                                    ]
                                    inline_text = "".join(t_parts)

                            rec = CellRecord(
                                row=r_idx,
                                col=c_idx,
                                coord=coord,
                                raw_value_str=raw_v,
                                formula=formula_text,
                                is_shared_formula=is_shared_f,
                                cell_type=c_type,
                            )
                            if c_type == "s" and raw_v is not None:
                                try:
                                    rec.text_value = shared_strings[int(raw_v)]
                                except (ValueError, IndexError):
                                    rec.text_value = raw_v
                            elif c_type == "inlineStr":
                                rec.text_value = inline_text
                            elif c_type == "str":
                                rec.text_value = raw_v
                            elif c_type in ("", "n"):
                                rec.float_value = _try_float(raw_v)
                            elif c_type == "b":
                                rec.text_value = "TRUE" if raw_v == "1" else "FALSE"
                            elif c_type == "e":
                                rec.text_value = raw_v

                            sheet_info["cells"][(r_idx, c_idx)] = rec

            result["sheets"].append(sheet_info)

    # Cross-check with openpyxl to enrich number formats and resolved formulas
    # Skip expensive full-DOM dual reload on massive omics sheets (>20k cells) since XML already parsed all raw values/formulas
    total_parsed_cells = sum(len(s["cells"]) for s in result["sheets"])
    if total_parsed_cells <= 20000:
        try:
            wb_f = openpyxl.load_workbook(xlsx_path, data_only=False)
            wb_v = openpyxl.load_workbook(xlsx_path, data_only=True)
            sheets_by_name = {s["name"]: s for s in result["sheets"]}
            for sname in wb_f.sheetnames:
                ws_f = wb_f[sname]
                ws_v = wb_v[sname]
                sdict = sheets_by_name.get(sname)
                if sdict is None:
                    continue
                if ws_f.sheet_state != "visible" and sdict["state"] == "visible":
                    sdict["state"] = ws_f.sheet_state
                for (r_idx, c_idx), rec in sdict["cells"].items():
                    cell_f = ws_f.cell(row=r_idx, column=c_idx)
                    rec.num_fmt = getattr(cell_f, "number_format", None)
                    if isinstance(cell_f.value, str) and cell_f.value.startswith("="):
                        if not rec.formula or rec.formula.startswith("=SHARED_FORMULA"):
                            rec.formula = cell_f.value
                    # If raw XML lacked float_value but openpyxl cached value has one
                    if rec.float_value is None and rec.text_value is None:
                        val_v = ws_v.cell(row=r_idx, column=c_idx).value
                        if isinstance(val_v, (int, float)) and not isinstance(val_v, bool):
                            if math.isfinite(float(val_v)):
                                rec.float_value = float(val_v)
                                if rec.raw_value_str is None:
                                    rec.raw_value_str = repr(val_v)
            wb_f.close()
            wb_v.close()
        except Exception:
            # XML parse already succeeded; openpyxl enrichment is best-effort
            pass

    return result


def _parse_csv_file(csv_path: Path) -> Dict[str, Any]:
    """Parse CSV or TSV file into the same workbook/sheet representation."""
    raw_text = csv_path.read_text(encoding="utf-8-sig", errors="replace")
    sample = raw_text[:8192]
    delimiter = "\t" if csv_path.suffix.lower() == ".tsv" else ","
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=",\t;")
        delimiter = dialect.delimiter
    except csv.Error:
        pass

    cells: Dict[Tuple[int, int], CellRecord] = {}
    reader = csv.reader(raw_text.splitlines(), delimiter=delimiter)
    for r_idx, row_vals in enumerate(reader, start=1):
        for c_idx, token in enumerate(row_vals, start=1):
            st = token.strip()
            if not st:
                continue
            coord = f"{get_column_letter(c_idx)}{r_idx}"
            fval = _try_float(st)
            rec = CellRecord(
                row=r_idx,
                col=c_idx,
                coord=coord,
                raw_value_str=st,
                float_value=fval,
                text_value=None if fval is not None else st,
                cell_type="n" if fval is not None else "s",
            )
            cells[(r_idx, c_idx)] = rec

    return {
        "file_path": str(csv_path),
        "file_name": csv_path.name,
        "core_metadata": {},
        "app_metadata": {},
        "sheets": [
            {
                "name": csv_path.stem,
                "state": "visible",
                "target": str(csv_path),
                "hidden_rows": set(),
                "hidden_cols": set(),
                "cells": cells,
            }
        ],
    }


# ---------------------------------------------------------------------------
# Safe Deterministic Excel Formula Evaluator (for Formula vs Cache checks)
# ---------------------------------------------------------------------------

_RANGE_REF_RE = re.compile(
    r"(?:(?:'([^']+)'|([A-Za-z0-9_.-]+))!)?\$?([A-Z]+)\$?(\d+):\$?([A-Z]+)\$?(\d+)"
)
_SINGLE_REF_RE = re.compile(
    r"(?:(?:'([^']+)'|([A-Za-z0-9_.-]+))!)?\$?([A-Z]+)\$?(\d+)"
)


class _SafeFormulaEvaluator:
    """Evaluates common deterministic numeric Excel formulas against cached sheet values."""

    def __init__(self, sheets_by_name: Dict[str, Dict[str, Any]], current_sheet: str) -> None:
        self.sheets = sheets_by_name
        self.current_sheet = current_sheet

    def _get_cell_num(self, sheet_name: str, row: int, col: int) -> Optional[float]:
        sdict = self.sheets.get(sheet_name)
        if sdict is None:
            return None
        rec: Optional[CellRecord] = sdict["cells"].get((row, col))
        if rec is None:
            return 0.0  # Excel treats blank cell in arithmetic as 0
        return rec.float_value

    def _get_range_nums(
        self, sheet_name: str, r1: int, c1: int, r2: int, c2: int
    ) -> Optional[List[float]]:
        sdict = self.sheets.get(sheet_name)
        if sdict is None:
            return None
        r_lo, r_hi = min(r1, r2), max(r1, r2)
        c_lo, c_hi = min(c1, c2), max(c1, c2)
        if (r_hi - r_lo + 1) * (c_hi - c_lo + 1) > 10000:
            return None
        vals: List[float] = []
        cells = sdict["cells"]
        for r in range(r_lo, r_hi + 1):
            for c in range(c_lo, c_hi + 1):
                rec = cells.get((r, c))
                if rec is not None and rec.float_value is not None:
                    vals.append(rec.float_value)
        return vals

    def evaluate(self, formula: str) -> Optional[float]:
        expr = formula.strip()
        if not expr.startswith("="):
            return None
        expr = expr[1:].strip()
        if not expr or expr.startswith("SHARED_FORMULA"):
            return None
        # Skip volatile/unsupported functions
        if re.search(
            r"\b(?:RAND|RANDBETWEEN|NOW|TODAY|OFFSET|INDIRECT|IF|IFERROR|VLOOKUP|"
            r"HLOOKUP|INDEX|MATCH|SUMIF|COUNTIF|AVERAGEIF|TEXT|CONCAT)\b",
            expr,
            re.IGNORECASE,
        ):
            return None
        try:
            val = self._eval_expr(expr)
            if val is not None and math.isfinite(val):
                return val
            return None
        except Exception:
            return None

    def _split_top_args(self, arg_str: str) -> List[str]:
        args: List[str] = []
        depth = 0
        cur: List[str] = []
        for ch in arg_str:
            if ch == "(":
                depth += 1
                cur.append(ch)
            elif ch == ")":
                depth -= 1
                cur.append(ch)
            elif ch == "," and depth == 0:
                args.append("".join(cur).strip())
                cur = []
            else:
                cur.append(ch)
        if cur:
            args.append("".join(cur).strip())
        return args

    def _eval_func(self, name: str, arg_str: str) -> Optional[float]:
        fn = name.upper()
        raw_args = self._split_top_args(arg_str)
        nums: List[float] = []
        for a in raw_args:
            rm = _RANGE_REF_RE.fullmatch(a)
            if rm:
                sname = rm.group(1) or rm.group(2) or self.current_sheet
                c1 = column_index_from_string(rm.group(3))
                r1 = int(rm.group(4))
                c2 = column_index_from_string(rm.group(5))
                r2 = int(rm.group(6))
                rvals = self._get_range_nums(sname, r1, c1, r2, c2)
                if rvals is None:
                    return None
                nums.extend(rvals)
            else:
                v = self._eval_expr(a)
                if v is None:
                    return None
                nums.append(v)

        if fn == "SUM":
            return float(sum(nums))
        if fn in ("AVERAGE", "AVG", "MEAN"):
            return float(sum(nums) / len(nums)) if nums else None
        if fn == "MIN":
            return float(min(nums)) if nums else None
        if fn == "MAX":
            return float(max(nums)) if nums else None
        if fn == "COUNT":
            return float(len(nums))
        if fn == "MEDIAN":
            return float(statistics.median(nums)) if nums else None
        if fn in ("STDEV", "STDEV.S"):
            return float(statistics.stdev(nums)) if len(nums) >= 2 else None
        if fn in ("STDEVP", "STDEV.P"):
            return float(statistics.pstdev(nums)) if len(nums) >= 1 else None
        if fn in ("VAR", "VAR.S"):
            return float(statistics.variance(nums)) if len(nums) >= 2 else None
        if fn in ("VARP", "VAR.P"):
            return float(statistics.pvariance(nums)) if len(nums) >= 1 else None
        if fn == "ABS" and len(nums) == 1:
            return abs(nums[0])
        if fn == "SQRT" and len(nums) == 1 and nums[0] >= 0:
            return math.sqrt(nums[0])
        if fn == "LN" and len(nums) == 1 and nums[0] > 0:
            return math.log(nums[0])
        if fn == "LOG10" and len(nums) == 1 and nums[0] > 0:
            return math.log10(nums[0])
        if fn == "LOG" and len(nums) in (1, 2) and nums[0] > 0:
            base = nums[1] if len(nums) == 2 else 10.0
            return math.log(nums[0], base)
        if fn == "EXP" and len(nums) == 1:
            return math.exp(nums[0])
        if fn == "POWER" and len(nums) == 2:
            return math.pow(nums[0], nums[1])
        if fn == "ROUND" and len(nums) == 2:
            return round(nums[0], int(round(nums[1])))
        return None

    def _eval_expr(self, expr: str) -> Optional[float]:
        # Replace innermost function calls iteratively
        s = expr.strip()
        func_pat = re.compile(r"([A-Za-z][A-Za-z0-9_.]*)\(([^()]*)\)")
        for _ in range(20):
            m = func_pat.search(s)
            if not m:
                break
            val = self._eval_func(m.group(1), m.group(2))
            if val is None:
                return None
            s = s[: m.start()] + f"({repr(val)})" + s[m.end() :]

        # Must not contain remaining range colons
        if ":" in s:
            return None

        # Replace single cell references with numeric values
        def _repl_cell(match: re.Match[str]) -> str:
            sname = match.group(1) or match.group(2) or self.current_sheet
            c = column_index_from_string(match.group(3))
            r = int(match.group(4))
            val = self._get_cell_num(sname, r, c)
            if val is None:
                raise ValueError("Non-numeric cell ref")
            return f"({repr(val)})"

        s = _SINGLE_REF_RE.sub(_repl_cell, s)
        s = s.replace("^", "**")

        # Strict whitelist of arithmetic characters
        if not re.fullmatch(r"[0-9eE.+\-*/()\s]+", s):
            return None
        val = eval(s, {"__builtins__": {}}, {})  # noqa: S307 (whitelisted numeric AST only)
        if isinstance(val, (int, float)) and math.isfinite(float(val)):
            return float(val)
        return None


# ---------------------------------------------------------------------------
# Smart False-Positive Filters & Sequence Analysis
# ---------------------------------------------------------------------------


def is_benign_sequence(
    values: np.ndarray,
    raw_strings: Optional[Sequence[str]] = None,
    header: str = "",
) -> Tuple[bool, str]:
    """
    Determine whether a numeric sequence is structurally benign (index/time/dose/wavelength
    axis, arithmetic/geometric progression, small/monotonic integer counts, constant or
    normalized 1.0 baseline) and should be excluded from duplication alerts.
    """
    n = len(values)
    if n < 4:
        return True, "too_short"

    # 1. Constant / near-constant or overflow-scale extreme floats
    if not bool(np.all(np.isfinite(values))) or float(np.max(np.abs(values))) > 1e100:
        return True, "non_finite_or_extreme_scale"
    ptp = float(np.ptp(values))
    scale = max(1.0, float(np.max(np.abs(values))))
    if ptp <= 1e-9 * scale:
        return True, "constant_or_normalized_baseline"

    # 2. Fewer than 3 distinct values (binary indicators, repeated 0/1 flags, etc.)
    if len(np.unique(np.round(values, 9))) < 3:
        return True, "low_cardinality"

    diffs = np.diff(values)
    is_mono_inc = bool(np.all(diffs >= -1e-12))
    is_mono_dec = bool(np.all(diffs <= 1e-12))
    is_monotonic = is_mono_inc or is_mono_dec

    # 3. Uniform arithmetic progression (0,1,2,3; 0,0.5,1.0,1.5; 400,410,420,430; etc.)
    if is_monotonic:
        mean_d = abs(float(np.mean(diffs)))
        if float(np.std(diffs)) <= 1e-6 * max(1.0, mean_d):
            return True, "uniform_arithmetic_axis"

    # 4. Geometric / log-spaced progression (0.1,1,10,100; 1,2,4,8,16; serial dilutions)
    if is_monotonic and (bool(np.all(values > 0)) or bool(np.all(values < 0))):
        ratios = values[1:] / values[:-1]
        mean_r = abs(float(np.mean(ratios)))
        if float(np.std(ratios)) <= 1e-4 * max(1.0, mean_r):
            return True, "geometric_progression_axis"

    # 4b. Periodic tiled experimental dose/time/grid headers (e.g. [0, 1.2, 2.4, 3.6, 0, 1.2, 2.4, 3.6]
    #     or 5-pt slice [0, 1.2, 2.4, 3.6, 0] repeated across gel lanes / replicate blocks)
    uniq_rounded = np.unique(np.round(values, 6))
    if len(uniq_rounded) <= 5:
        clean_2dp = bool(np.all(np.abs(values * 100.0 - np.round(values * 100.0)) <= 1e-6))
        if clean_2dp:
            for period in range(2, min(6, n)):
                if bool(np.all(np.abs(values[period:] - values[:-period]) <= 1e-6 * scale)):
                    cycle = values[:period]
                    cdiff = np.diff(cycle)
                    if len(cdiff) == 0 or bool(np.all(cdiff >= -1e-12)) or bool(np.all(cdiff <= 1e-12)):
                        return True, "periodic_tiled_axis"

    # 5. Integer counts & monotonic integer grids (e.g. {0,1,2,3...} or 0,1,2,4,8,12,24)
    #    Note: cap small_integer_counts guard to short sequences (n < 12) so genuine long shifted
    #    integer arrays (e.g. 49-cell -38 constant-offset block in 2025 Nature) are NOT suppressed!
    all_int = bool(np.all(np.abs(values - np.round(values)) <= 1e-9))
    if all_int:
        if is_monotonic:
            return True, "monotonic_integer_axis"
        if n < 12 and float(np.min(values)) >= 0 and float(np.max(values)) <= 50 and ptp <= 25:
            return True, "small_integer_counts"

    # 6. Explicitly labeled monotonic axis with clean rounded step values
    if is_monotonic and header and _AXIS_HEADER_RE.match(header.strip()):
        # Verify values look like clean experimental grid points (<= 2 decimal places)
        clean_grid = bool(np.all(np.abs(values * 100.0 - np.round(values * 100.0)) <= 1e-6))
        if clean_grid:
            return True, "labeled_monotonic_axis"

    return False, ""


def is_non_monotonic(values: np.ndarray) -> bool:
    """Return True iff sequence has at least one genuine direction reversal."""
    if len(values) < 3:
        return False
    diffs = np.diff(values)
    ptp = float(np.ptp(values))
    if ptp <= 1e-12:
        return False
    eps = 1e-9 * max(1.0, ptp)
    has_up = bool(np.any(diffs > eps))
    has_down = bool(np.any(diffs < -eps))
    return has_up and has_down


def _formula_references_other(seg_a: NumericSegment, sa: int, ea: int, seg_b: NumericSegment, sb: int, eb: int) -> bool:
    """Check if one segment consists of explicit formulas referencing the other segment (e.g. normalization)."""
    if seg_a.workbook_name != seg_b.workbook_name:
        return False
    a_forms = [f for f in seg_a.formulas[sa:ea] if f]
    b_forms = [f for f in seg_b.formulas[sb:eb] if f]
    if seg_a.orientation == "row" or seg_b.orientation == "row":
        if len(b_forms) >= (eb - sb) * 0.8:
            row_pat = re.compile(rf"\$?[A-Z]+\$?{seg_a.rows[sa]}\b", re.IGNORECASE)
            if sum(1 for f in b_forms if row_pat.search(f)) >= (eb - sb) * 0.8:
                return True
        if len(a_forms) >= (ea - sa) * 0.8:
            row_pat = re.compile(rf"\$?[A-Z]+\$?{seg_b.rows[sb]}\b", re.IGNORECASE)
            if sum(1 for f in a_forms if row_pat.search(f)) >= (ea - sa) * 0.8:
                return True
        return False
    if len(b_forms) >= (eb - sb) * 0.8:
        col_pat = re.compile(rf"\$?{seg_a.col_letter}\$?\d+", re.IGNORECASE)
        if sum(1 for f in b_forms if col_pat.search(f)) >= (eb - sb) * 0.8:
            return True
    if len(a_forms) >= (ea - sa) * 0.8:
        col_pat = re.compile(rf"\$?{seg_b.col_letter}\$?\d+", re.IGNORECASE)
        if sum(1 for f in a_forms if col_pat.search(f)) >= (ea - sa) * 0.8:
            return True
    return False


def _extract_numeric_segments(parsed_workbooks: List[Dict[str, Any]]) -> List[NumericSegment]:
    """Extract contiguous numeric column segments from all sheets of all workbooks."""
    segments: List[NumericSegment] = []
    for wb in parsed_workbooks:
        wb_name = wb["file_name"]
        wb_path = wb["file_path"]
        for sheet in wb["sheets"]:
            sname = sheet["name"]
            is_hidden_sheet = sheet["state"] != "visible"
            cells: Dict[Tuple[int, int], CellRecord] = sheet["cells"]
            by_col: Dict[int, List[CellRecord]] = defaultdict(list)
            for rec in cells.values():
                by_col[rec.col].append(rec)

            for col_idx, col_cells in sorted(by_col.items()):
                col_cells.sort(key=lambda r: r.row)
                col_letter = get_column_letter(col_idx)
                row_map = {r.row: r for r in col_cells}

                # Walk rows and build contiguous numeric segments
                cur_rows: List[int] = []
                cur_vals: List[float] = []
                cur_raws: List[str] = []
                cur_has_f: List[bool] = []
                cur_forms: List[Optional[str]] = []

                def _flush() -> None:
                    if len(cur_vals) >= 4:
                        # Find nearest string header within 5 rows above start
                        start_r = cur_rows[0]
                        header_parts: List[str] = []
                        for hr in range(max(1, start_r - 5), start_r):
                            hrec = row_map.get(hr)
                            if hrec is not None and hrec.text_value:
                                header_parts.append(hrec.text_value.strip())
                        header = " | ".join(header_parts[-2:]) if header_parts else ""
                        segments.append(
                            NumericSegment(
                                workbook_name=wb_name,
                                workbook_path=wb_path,
                                sheet_name=sname,
                                is_hidden_sheet=is_hidden_sheet,
                                col=col_idx,
                                col_letter=col_letter,
                                header=header,
                                rows=list(cur_rows),
                                values=np.asarray(cur_vals, dtype=np.float64),
                                raw_strings=list(cur_raws),
                                has_formulas=list(cur_has_f),
                                formulas=list(cur_forms),
                            )
                        )
                    cur_rows.clear()
                    cur_vals.clear()
                    cur_raws.clear()
                    cur_has_f.clear()
                    cur_forms.clear()

                prev_row = -10
                for rec in col_cells:
                    if rec.float_value is not None:
                        if cur_rows and rec.row > prev_row + 1:
                            _flush()
                        cur_rows.append(rec.row)
                        cur_vals.append(rec.float_value)
                        cur_raws.append(rec.raw_value_str if rec.raw_value_str is not None else repr(rec.float_value))
                        cur_has_f.append(rec.formula is not None)
                        cur_forms.append(rec.formula)
                        prev_row = rec.row
                    else:
                        if cur_rows:
                            _flush()
                        prev_row = rec.row
                _flush()

    return segments


def _extract_horizontal_row_segments(parsed_workbooks: List[Dict[str, Any]]) -> List[NumericSegment]:
    """
    Extract contiguous horizontal numeric row segments (len >= 4) from all sheets.
    Catches GraphPad Prism / biomedical replicate tables where experimental groups
    are laid out horizontally across rows (e.g., 2025 Nature MOESM5/6/7/13 & Supp Fig 8).
    """
    segments: List[NumericSegment] = []
    for wb in parsed_workbooks:
        wb_name = wb["file_name"]
        wb_path = wb["file_path"]
        for sheet in wb["sheets"]:
            sname = sheet["name"]
            is_hidden_sheet = sheet["state"] != "visible"
            cells: Dict[Tuple[int, int], CellRecord] = sheet["cells"]
            by_row: Dict[int, List[CellRecord]] = defaultdict(list)
            for rec in cells.values():
                by_row[rec.row].append(rec)

            for row_idx, row_cells in sorted(by_row.items()):
                if len(row_cells) > 2000:
                    continue
                row_cells.sort(key=lambda r: r.col)
                col_map = {r.col: r for r in row_cells}

                cur_cols: List[int] = []
                cur_vals: List[float] = []
                cur_raws: List[str] = []
                cur_has_f: List[bool] = []
                cur_forms: List[Optional[str]] = []

                def _flush_row() -> None:
                    if len(cur_vals) >= 4:
                        start_c = cur_cols[0]
                        header_parts: List[str] = []
                        # Left-of-row label within 3 columns
                        for hc in range(max(1, start_c - 3), start_c):
                            hrec = col_map.get(hc)
                            if hrec is not None and hrec.text_value:
                                header_parts.append(hrec.text_value.strip())
                            elif hrec is not None and hrec.float_value is not None and hc == 1:
                                header_parts.append(str(hrec.raw_value_str or hrec.float_value))
                        # Optional group title 1-2 rows above start_c
                        for hr in range(max(1, row_idx - 2), row_idx):
                            grec = cells.get((hr, start_c))
                            if grec is not None and grec.text_value:
                                header_parts.insert(0, grec.text_value.strip())
                                break
                        header = " | ".join(header_parts[-2:]) if header_parts else ""
                        segments.append(
                            NumericSegment(
                                workbook_name=wb_name,
                                workbook_path=wb_path,
                                sheet_name=sname,
                                is_hidden_sheet=is_hidden_sheet,
                                col=start_c,
                                col_letter=get_column_letter(start_c),
                                header=header,
                                rows=[row_idx] * len(cur_vals),
                                values=np.asarray(cur_vals, dtype=np.float64),
                                raw_strings=list(cur_raws),
                                has_formulas=list(cur_has_f),
                                formulas=list(cur_forms),
                                orientation="row",
                                cols=list(cur_cols),
                            )
                        )
                    cur_cols.clear()
                    cur_vals.clear()
                    cur_raws.clear()
                    cur_has_f.clear()
                    cur_forms.clear()

                prev_col = -10
                for rec in row_cells:
                    if rec.float_value is not None:
                        if cur_cols and rec.col > prev_col + 1:
                            _flush_row()
                        cur_cols.append(rec.col)
                        cur_vals.append(rec.float_value)
                        cur_raws.append(rec.raw_value_str if rec.raw_value_str is not None else repr(rec.float_value))
                        cur_has_f.append(rec.formula is not None)
                        cur_forms.append(rec.formula)
                        prev_col = rec.col
                    else:
                        if cur_cols:
                            _flush_row()
                        prev_col = rec.col
                _flush_row()

    return segments


# ---------------------------------------------------------------------------
# Structural / Metadata / Formula Audits
# ---------------------------------------------------------------------------


def _audit_workbook_structure(
    wb: Dict[str, Any],
    submission_date: Optional[str],
    counter: List[int],
) -> List[ForensicFinding]:
    findings: List[ForensicFinding] = []
    wb_name = wb["file_name"]
    core = wb.get("core_metadata", {})
    app = wb.get("app_metadata", {})

    def _next_id(prefix: str) -> str:
        counter[0] += 1
        return f"EXL-{prefix}-{counter[0]:03d}"

    # 1. Metadata & timestamp checks
    created_dt = _parse_iso_dt(core.get("created"))
    modified_dt = _parse_iso_dt(core.get("modified"))
    sub_dt = _parse_iso_dt(submission_date)

    if created_dt and modified_dt and modified_dt < created_dt:
        findings.append(
            ForensicFinding(
                finding_id=_next_id("META"),
                tier="L2",
                engine=ENGINE_NAME,
                category="excel_timestamp_inversion",
                title=f"Metadata timestamp inversion in {wb_name}",
                summary_zh=(
                    f"工作簿 {wb_name} 元数据修改时间（{core.get('modified')}）早于创建时间"
                    f"（{core.get('created')}），存在时间戳异常或人为改写痕迹。"
                ),
                location={"file": wb_name, "xml_part": "docProps/core.xml"},
                metrics={"created": core.get("created"), "modified": core.get("modified")},
                evidence={"core_metadata": core, "app_metadata": app},
            )
        )

    if sub_dt and modified_dt and (modified_dt - sub_dt).total_seconds() > 86400:
        days_after = round((modified_dt - sub_dt).total_seconds() / 86400.0, 2)
        findings.append(
            ForensicFinding(
                finding_id=_next_id("META"),
                tier="L2",
                engine=ENGINE_NAME,
                category="excel_post_submission_modification",
                title=f"Source Data modified {days_after} days after submission date",
                summary_zh=(
                    f"工作簿 {wb_name} 的最后修改时间（{core.get('modified')}）晚于提供基准日期"
                    f"（{submission_date}）约 {days_after} 天，需核查是否为审稿后补改或元数据异常。"
                ),
                location={"file": wb_name, "xml_part": "docProps/core.xml"},
                metrics={
                    "submission_date": submission_date,
                    "modified": core.get("modified"),
                    "days_after": days_after,
                },
                evidence={"core_metadata": core},
            )
        )

    meta_blob = " | ".join(
        str(v)
        for v in (
            core.get("creator", ""),
            core.get("lastModifiedBy", ""),
            app.get("Company", ""),
            core.get("title", ""),
        )
        if v
    )
    if meta_blob and _SUSPICIOUS_META_RE.search(meta_blob):
        findings.append(
            ForensicFinding(
                finding_id=_next_id("META"),
                tier="L3",
                engine=ENGINE_NAME,
                category="excel_suspicious_metadata_token",
                title=f"Suspicious template/third-party metadata token in {wb_name}",
                summary_zh=(
                    f"工作簿 {wb_name} 的作者/机构元数据中检测到疑似第三方模板或外部服务关键词"
                    f"（{meta_blob}），建议作为 L3 线索核查来源。"
                ),
                location={"file": wb_name, "xml_part": "docProps/core.xml"},
                metrics={"matched_blob": meta_blob},
                evidence={"core_metadata": core, "app_metadata": app},
                triage_only=True,
            )
        )

    sheets_by_name = {s["name"]: s for s in wb["sheets"]}

    # 2. Hidden sheets, hidden rows/cols with real data, formula mismatches, hardcoded overrides
    for sheet in wb["sheets"]:
        sname = sheet["name"]
        state = sheet["state"]
        cells: Dict[Tuple[int, int], CellRecord] = sheet["cells"]

        if state != "visible":
            non_empty = len(cells)
            num_cells = sum(1 for c in cells.values() if c.float_value is not None)
            findings.append(
                ForensicFinding(
                    finding_id=_next_id("HID"),
                    tier="L2",
                    engine=ENGINE_NAME,
                    category="excel_hidden_sheet",
                    title=f"Hidden worksheet '{sname}' ({state}) in {wb_name}",
                    summary_zh=(
                        f"工作簿 {wb_name} 存在隐藏工作表「{sname}」（状态：{state}），"
                        f"内含 {non_empty} 个非空单元格（其中数值单元格 {num_cells} 个），"
                        f"须核查是否残留原始数据或未公开实验记录。"
                    ),
                    location={"file": wb_name, "sheet": sname, "state": state},
                    metrics={
                        "sheet_state": state,
                        "non_empty_cells": non_empty,
                        "numeric_cells": num_cells,
                    },
                    evidence={
                        "sample_cells": [
                            {"coord": r.coord, "raw": r.raw_value_str or r.text_value, "formula": r.formula}
                            for r in list(cells.values())[:10]
                        ]
                    },
                )
            )

        # Hidden rows containing non-empty data
        hidden_rows_with_data = sorted(
            {rec.row for rec in cells.values() if rec.row in sheet["hidden_rows"]}
        )
        if hidden_rows_with_data:
            findings.append(
                ForensicFinding(
                    finding_id=_next_id("HROW"),
                    tier="L2",
                    engine=ENGINE_NAME,
                    category="excel_hidden_rows_with_data",
                    title=f"{len(hidden_rows_with_data)} hidden non-empty rows in {wb_name}::{sname}",
                    summary_zh=(
                        f"工作表 {wb_name}::{sname} 存在 {len(hidden_rows_with_data)} 个包含非空数据的隐藏行"
                        f"（行号：{hidden_rows_with_data[:15]}），需核查是否隐藏异常/阴性数据点。"
                    ),
                    location={"file": wb_name, "sheet": sname, "hidden_rows": hidden_rows_with_data[:50]},
                    metrics={"hidden_row_count": len(hidden_rows_with_data)},
                )
            )

        # Hidden columns containing non-empty data
        hidden_cols_with_data = sorted(
            {rec.col for rec in cells.values() if rec.col in sheet["hidden_cols"]}
        )
        if hidden_cols_with_data:
            col_letters = [get_column_letter(c) for c in hidden_cols_with_data]
            findings.append(
                ForensicFinding(
                    finding_id=_next_id("HCOL"),
                    tier="L2",
                    engine=ENGINE_NAME,
                    category="excel_hidden_cols_with_data",
                    title=f"{len(hidden_cols_with_data)} hidden non-empty columns in {wb_name}::{sname}",
                    summary_zh=(
                        f"工作表 {wb_name}::{sname} 存在 {len(hidden_cols_with_data)} 个包含非空数据的隐藏列"
                        f"（列标：{col_letters[:15]}），需核查是否隐藏辅助计算或原始样本数据。"
                    ),
                    location={"file": wb_name, "sheet": sname, "hidden_cols": col_letters[:50]},
                    metrics={"hidden_col_count": len(hidden_cols_with_data)},
                )
            )

        # Formula vs cached value discrepancies
        evaluator = _SafeFormulaEvaluator(sheets_by_name, sname)
        for rec in cells.values():
            if rec.formula and rec.float_value is not None and not rec.is_shared_formula:
                recalc = evaluator.evaluate(rec.formula)
                if recalc is not None:
                    diff = abs(recalc - rec.float_value)
                    tol = max(1e-5, 1e-4 * max(abs(recalc), abs(rec.float_value)))
                    if diff > tol:
                        findings.append(
                            ForensicFinding(
                                finding_id=_next_id("FMM"),
                                tier="L1",
                                engine=ENGINE_NAME,
                                category="excel_formula_cache_mismatch",
                                title=f"Formula vs cached value mismatch at {sname}!{rec.coord}",
                                summary_zh=(
                                    f"单元格 {wb_name}::{sname}!{rec.coord} 的公式（{rec.formula}）"
                                    f"重算结果为 {recalc:.6g}，但 XML 缓存值显示为 {rec.raw_value_str}"
                                    f"（偏差 {diff:.6g}），存在极高确定性的公式缓存不一致异常。"
                                ),
                                location={"file": wb_name, "sheet": sname, "coord": rec.coord},
                                metrics={
                                    "cached_value": rec.float_value,
                                    "recalculated_value": recalc,
                                    "abs_diff": diff,
                                },
                                evidence={
                                    "formula": rec.formula,
                                    "raw_cached_str": rec.raw_value_str,
                                },
                            )
                        )

        # Hardcoded literal overrides inside formula columns
        by_col: Dict[int, List[CellRecord]] = defaultdict(list)
        for rec in cells.values():
            if rec.float_value is not None:
                by_col[rec.col].append(rec)

        for col_idx, col_recs in by_col.items():
            col_recs.sort(key=lambda r: r.row)
            # Group into contiguous blocks (gap <= 1)
            blocks: List[List[CellRecord]] = []
            cur: List[CellRecord] = []
            for r in col_recs:
                if cur and r.row > cur[-1].row + 1:
                    blocks.append(cur)
                    cur = []
                cur.append(r)
            if cur:
                blocks.append(cur)

            for blk in blocks:
                if len(blk) < 5:
                    continue
                f_recs = [r for r in blk if r.formula is not None]
                h_recs = [r for r in blk if r.formula is None]
                if len(f_recs) < 4 or not h_recs:
                    continue
                frac = len(f_recs) / len(blk)
                if frac < 0.65 or len(h_recs) > max(2, int(0.30 * len(blk))):
                    continue
                # Exclude legitimate recurrence seed (e.g. first row hardcoded, second row references it)
                filtered_h: List[CellRecord] = []
                for hr in h_recs:
                    if hr.row == blk[0].row and len(blk) > 1 and blk[1].formula:
                        if re.search(rf"\$?{get_column_letter(col_idx)}\$?{hr.row}\b", blk[1].formula):
                            continue
                    filtered_h.append(hr)
                for hr in filtered_h:
                    neighbor_f = next((r.formula for r in f_recs if abs(r.row - hr.row) <= 2), f_recs[0].formula)
                    findings.append(
                        ForensicFinding(
                            finding_id=_next_id("OVR"),
                            tier="L2",
                            engine=ENGINE_NAME,
                            category="excel_hardcoded_override",
                            title=f"Hardcoded value inside formula column at {sname}!{hr.coord}",
                            summary_zh=(
                                f"公式列 {wb_name}::{sname} 第 {get_column_letter(col_idx)} 列（共 {len(blk)} 格中 "
                                f"{len(f_recs)} 格含公式，典型如 {neighbor_f}）在单元格 {hr.coord} 处突变为硬编码数值 "
                                f"{hr.raw_value_str}，疑似人工覆写单个异常点。"
                            ),
                            location={
                                "file": wb_name,
                                "sheet": sname,
                                "coord": hr.coord,
                                "column": get_column_letter(col_idx),
                            },
                            metrics={
                                "block_length": len(blk),
                                "formula_cells_in_block": len(f_recs),
                                "hardcoded_value": hr.float_value,
                            },
                            evidence={
                                "raw_value": hr.raw_value_str,
                                "neighbor_formula": neighbor_f,
                            },
                        )
                    )

    return findings


# ---------------------------------------------------------------------------
# 3-Tier Numerical Sequence Duplication Detector
# ---------------------------------------------------------------------------


def _pair_overlaps(
    seg_a: int,
    sa: int,
    ea: int,
    seg_b: int,
    sb: int,
    eb: int,
    covered_by_pair: Dict[Tuple[int, int], List[Tuple[int, int, int, int]]],
    thresh: float = 0.6,
) -> bool:
    """O(1)-bucketed check if (seg_a[sa:ea], seg_b[sb:eb]) is already covered."""
    key = (seg_a, seg_b) if seg_a <= seg_b else (seg_b, seg_a)
    existing = covered_by_pair.get(key)
    if not existing:
        return False
    if seg_a <= seg_b:
        a0, a1, b0, b1 = sa, ea, sb, eb
    else:
        a0, a1, b0, b1 = sb, eb, sa, ea
    la = max(1, a1 - a0)
    lb = max(1, b1 - b0)
    for x_s1, x_e1, x_s2, x_e2 in existing:
        ov1 = max(0, min(a1, x_e1) - max(a0, x_s1))
        ov2 = max(0, min(b1, x_e2) - max(b0, x_s2))
        if ov1 / la >= thresh and ov2 / lb >= thresh:
            return True
    return False


def _record_covered(
    seg_a: int,
    sa: int,
    ea: int,
    seg_b: int,
    sb: int,
    eb: int,
    covered_by_pair: Dict[Tuple[int, int], List[Tuple[int, int, int, int]]],
) -> None:
    if seg_a <= seg_b:
        covered_by_pair[(seg_a, seg_b)].append((sa, ea, sb, eb))
    else:
        covered_by_pair[(seg_b, seg_a)].append((sb, eb, sa, ea))


def _detect_3tier_duplicates(
    segments: List[NumericSegment],
    counter: List[int],
    min_len_t12: int = 4,
    min_len_t3: int = 5,
    t1_tol: float = 1e-9,
    t2_tol: float = 1e-6,
    t3_r_thresh: float = 0.9999,
) -> List[ForensicFinding]:
    findings: List[ForensicFinding] = []
    covered_pairs: Dict[Tuple[int, int], List[Tuple[int, int, int, int]]] = defaultdict(list)
    max_per_tier = 600

    def _next_id(prefix: str) -> str:
        counter[0] += 1
        return f"EXL-{prefix}-{counter[0]:03d}"

    # Filter out extreme-overflow segments or giant omics gene-matrix columns (>1500 rows)
    # from sliding-window matching so Source Data tables audit in milliseconds.
    scan_segments = [
        seg for seg in segments
        if len(seg.values) <= 1500 and bool(np.all(np.isfinite(seg.values))) and float(np.max(np.abs(seg.values))) < 1e100
    ]
    segments = scan_segments

    # ------------------------------------------------------------------
    # TIER 1: Exact Contiguous Float Sequence Duplicates (length >= 4)
    # ------------------------------------------------------------------
    t1_buckets: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)
    for s_idx, seg in enumerate(segments):
        vals = seg.values
        n = len(vals)
        if n < min_len_t12:
            continue
        for i in range(n - min_len_t12 + 1):
            w = vals[i : i + min_len_t12]
            if float(np.ptp(w)) <= 1e-9 * max(1.0, float(np.max(np.abs(w)))):
                continue
            key = tuple(int(round(x * 1e6)) for x in w)
            t1_buckets[key].append((s_idx, i))

    t1_seen: set[Tuple[int, int, int, int, int]] = set()
    t1_hits_added = 0
    for hits in t1_buckets.values():
        if t1_hits_added >= max_per_tier:
            break
        if len(hits) < 2 or len(hits) > 200:
            # >200 identical 4-tuples is typically a template/placeholder repeated everywhere
            continue
        for idx1 in range(len(hits)):
            if t1_hits_added >= max_per_tier:
                break
            s1, i1 = hits[idx1]
            v1 = segments[s1].values
            for idx2 in range(idx1 + 1, len(hits)):
                if t1_hits_added >= max_per_tier:
                    break
                s2, i2 = hits[idx2]
                if s1 == s2 and abs(i1 - i2) < min_len_t12:
                    continue
                v2 = segments[s2].values
                if float(np.max(np.abs(v1[i1 : i1 + min_len_t12] - v2[i2 : i2 + min_len_t12]))) > t1_tol:
                    continue
                # Greedily extend left and right
                a_start, b_start = i1, i2
                a_end, b_end = i1 + min_len_t12, i2 + min_len_t12
                while a_start > 0 and b_start > 0 and abs(v1[a_start - 1] - v2[b_start - 1]) <= t1_tol:
                    if s1 == s2 and a_start - 1 == b_end - 1:
                        break
                    a_start -= 1
                    b_start -= 1
                while a_end < len(v1) and b_end < len(v2) and abs(v1[a_end] - v2[b_end]) <= t1_tol:
                    if s1 == s2 and a_end == b_start:
                        break
                    a_end += 1
                    b_end += 1

                # Canonical order
                if (s1, a_start) > (s2, b_start):
                    s1c, a_sc, a_ec, s2c, b_sc, b_ec = s2, b_start, b_end, s1, a_start, a_end
                else:
                    s1c, a_sc, a_ec, s2c, b_sc, b_ec = s1, a_start, a_end, s2, b_start, b_end

                run_len = a_ec - a_sc
                canon_key = (s1c, a_sc, s2c, b_sc, run_len)
                if canon_key in t1_seen:
                    continue
                t1_seen.add(canon_key)

                seg_a, seg_b = segments[s1c], segments[s2c]
                run_a = seg_a.values[a_sc:a_ec]
                benign_a, _ = is_benign_sequence(run_a, seg_a.raw_strings[a_sc:a_ec], seg_a.header)
                benign_b, _ = is_benign_sequence(seg_b.values[b_sc:b_ec], seg_b.raw_strings[b_sc:b_ec], seg_b.header)
                if benign_a or benign_b:
                    continue

                if _pair_overlaps(s1c, a_sc, a_ec, s2c, b_sc, b_ec, covered_pairs):
                    continue
                _record_covered(s1c, a_sc, a_ec, s2c, b_sc, b_ec, covered_pairs)
                t1_hits_added += 1

                formula_linked = _formula_references_other(seg_a, a_sc, a_ec, seg_b, b_sc, b_ec)
                raw_exact_matches = sum(
                    1
                    for ra, rb in zip(seg_a.raw_strings[a_sc:a_ec], seg_b.raw_strings[b_sc:b_ec])
                    if ra == rb
                )
                max_dp = max(_decimal_places_from_str(r) for r in seg_a.raw_strings[a_sc:a_ec])
                tier = "L2" if formula_linked else ("L1" if (max_dp >= 2 or run_len >= 5) else "L2")

                range_a = f"{seg_a.workbook_name}::{seg_a.cell_range(a_sc, a_ec)}"
                range_b = f"{seg_b.workbook_name}::{seg_b.cell_range(b_sc, b_ec)}"
                findings.append(
                    ForensicFinding(
                        finding_id=_next_id("T1"),
                        tier=tier,
                        engine=ENGINE_NAME,
                        category="excel_tier1_exact_duplicate",
                        title=f"Tier-1 exact {run_len}-value duplicate: {seg_a.cell_range(a_sc, a_ec)} == {seg_b.cell_range(b_sc, b_ec)}",
                        summary_zh=(
                            f"检测到连续 {run_len} 个浮点数值完全重合（Tier 1 精确重复）："
                            f"{range_a}（表头：{seg_a.header or '无'}）与 {range_b}（表头：{seg_b.header or '无'}），"
                            f"其中 {raw_exact_matches}/{run_len} 格 XML 原始 IEEE-754 字符串逐字节一致"
                            f"{'（注：含直接引用公式）' if formula_linked else ''}。"
                        ),
                        location={
                            "range_a": range_a,
                            "range_b": range_b,
                            "header_a": seg_a.header,
                            "header_b": seg_b.header,
                            "orientation": seg_a.orientation,
                            "cross_sheet": seg_a.sheet_name != seg_b.sheet_name,
                            "cross_workbook": seg_a.workbook_name != seg_b.workbook_name,
                        },
                        metrics={
                            "length": run_len,
                            "max_abs_diff": float(np.max(np.abs(run_a - seg_b.values[b_sc:b_ec]))),
                            "raw_ieee754_exact_matches": raw_exact_matches,
                            "max_decimal_places": max_dp,
                            "formula_linked": formula_linked,
                        },
                        evidence={
                            "raw_values_a": seg_a.raw_strings[a_sc:a_ec][:12],
                            "raw_values_b": seg_b.raw_strings[b_sc:b_ec][:12],
                        },
                    )
                )

    # ------------------------------------------------------------------
    # TIER 2: First-Difference Constant-Offset Duplicates (B = A + c)
    # ------------------------------------------------------------------
    # Use coarse bin 1e-3 with boundary neighbor hashing so tol=1e-6 has zero boundary misses.
    diff_len = min_len_t12 - 1  # 3 diffs for 4 contiguous values
    bin_scale = 1000.0  # bin width 1e-3 >> tol 1e-6
    t2_buckets: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)

    for s_idx, seg in enumerate(segments):
        vals = seg.values
        if len(vals) < min_len_t12:
            continue
        diffs = np.diff(vals)
        for i in range(len(vals) - min_len_t12 + 1):
            dw = diffs[i : i + diff_len]
            # Reject constant / uniform arithmetic diff windows immediately
            if float(np.std(dw)) <= 1e-6 * max(1.0, float(np.mean(np.abs(dw)))):
                continue
            # Build primary bin key + neighbor keys if within 5*tol of a half-bin boundary
            choices: List[List[int]] = []
            for d in dw:
                scaled = float(d) * bin_scale
                b0 = int(math.floor(scaled + 0.5))
                frac_dist_to_half = abs((scaled - math.floor(scaled)) - 0.5)
                if frac_dist_to_half < 0.15:  # covers relative float rounding up to 1.5e-4 near bin boundary
                    b_alt = b0 + 1 if (scaled - b0) >= 0 else b0 - 1
                    choices.append([b0, b_alt])
                else:
                    choices.append([b0])

            # Cartesian product (typically 1 key, at most 8 near boundaries)
            keys: List[Tuple[int, ...]] = [()]
            for ch in choices:
                keys = [k + (c,) for k in keys for c in ch]
            for k in keys:
                t2_buckets[k].append((s_idx, i))

    t2_seen: set[Tuple[int, int, int, int, int]] = set()
    t2_hits_added = 0
    for hits in t2_buckets.values():
        if t2_hits_added >= max_per_tier:
            break
        if len(hits) < 2 or len(hits) > 200:
            continue
        # Deduplicate hits inside the same bucket
        unique_hits = list(dict.fromkeys(hits))
        for idx1 in range(len(unique_hits)):
            if t2_hits_added >= max_per_tier:
                break
            s1, i1 = unique_hits[idx1]
            v1 = segments[s1].values
            for idx2 in range(idx1 + 1, len(unique_hits)):
                if t2_hits_added >= max_per_tier:
                    break
                s2, i2 = unique_hits[idx2]
                if s1 == s2 and abs(i1 - i2) < min_len_t12:
                    continue
                v2 = segments[s2].values
                w1 = v1[i1 : i1 + min_len_t12]
                w2 = v2[i2 : i2 + min_len_t12]
                pair_scale = max(1.0, float(np.max(np.abs(w1))), float(np.max(np.abs(w2))))
                eff_t2_tol = max(t2_tol, 5e-7 * pair_scale)
                if float(np.max(np.abs(np.diff(w1) - np.diff(w2)))) > eff_t2_tol:
                    continue
                offset = float(np.median(w2 - w1))
                if abs(offset) <= eff_t2_tol:
                    continue  # exact duplicate -> Tier 1
                if float(np.max(np.abs((w2 - w1) - offset))) > eff_t2_tol:
                    continue

                # Extend left & right maintaining constant offset within eff_t2_tol
                a_start, b_start = i1, i2
                a_end, b_end = i1 + min_len_t12, i2 + min_len_t12
                while a_start > 0 and b_start > 0:
                    if s1 == s2 and a_start - 1 == b_end - 1:
                        break
                    if abs((v2[b_start - 1] - v1[a_start - 1]) - offset) <= eff_t2_tol:
                        a_start -= 1
                        b_start -= 1
                    else:
                        break
                while a_end < len(v1) and b_end < len(v2):
                    if s1 == s2 and a_end == b_start:
                        break
                    if abs((v2[b_end] - v1[a_end]) - offset) <= eff_t2_tol:
                        a_end += 1
                        b_end += 1
                    else:
                        break

                if (s1, a_start) > (s2, b_start):
                    s1c, a_sc, a_ec, s2c, b_sc, b_ec = s2, b_start, b_end, s1, a_start, a_end
                    offset_c = -offset
                else:
                    s1c, a_sc, a_ec, s2c, b_sc, b_ec = s1, a_start, a_end, s2, b_start, b_end
                    offset_c = offset

                run_len = a_ec - a_sc
                canon_key = (s1c, a_sc, s2c, b_sc, run_len)
                if canon_key in t2_seen:
                    continue
                t2_seen.add(canon_key)

                seg_a, seg_b = segments[s1c], segments[s2c]
                run_a = seg_a.values[a_sc:a_ec]
                run_b = seg_b.values[b_sc:b_ec]
                benign_a, _ = is_benign_sequence(run_a, seg_a.raw_strings[a_sc:a_ec], seg_a.header)
                benign_b, _ = is_benign_sequence(run_b, seg_b.raw_strings[b_sc:b_ec], seg_b.header)
                if benign_a or benign_b:
                    continue

                # Verify diff itself has genuine variation & scale-aware tolerance
                # (eliminates tiny 1e-7 p-value columns whose diffs trivially fall within 1e-6!)
                std_da = float(np.std(np.diff(run_a)))
                std_a = float(np.std(run_a))
                if std_da <= 1e-5 or std_da <= 1e-6 * max(1.0, float(np.mean(np.abs(np.diff(run_a))))):
                    continue

                max_diff_res = float(np.max(np.abs(np.diff(run_a) - np.diff(run_b))))
                max_off_res = float(np.max(np.abs((run_b - run_a) - offset_c)))
                run_scale = max(1.0, float(np.max(np.abs(run_a))), float(np.max(np.abs(run_b))))
                run_eff_tol = max(t2_tol, 5e-7 * run_scale)
                if max_diff_res > min(run_eff_tol, 1e-4 * std_da) or max_off_res > min(run_eff_tol, 1e-4 * max(1e-9, std_a)):
                    continue
                if abs(offset_c) < max(run_eff_tol, 1e-3 * std_a):
                    continue

                # v1.1 calibration guard: integer-only AND coarse 1-decimal Tier-2 offset sequences require length >= 6
                # (prevents accidental 4-5 pt integer count collisions in wide biomedical tables)
                all_int_pair = bool(
                    np.all(np.abs(run_a - np.round(run_a)) <= 1e-9)
                    and np.all(np.abs(run_b - np.round(run_b)) <= 1e-9)
                )
                coarse_1dp = bool(
                    np.all(np.abs(run_a * 10.0 - np.round(run_a * 10.0)) <= 1e-6)
                    and np.all(np.abs(run_b * 10.0 - np.round(run_b * 10.0)) <= 1e-6)
                )
                if (all_int_pair or coarse_1dp) and run_len < 6:
                    continue

                if _pair_overlaps(s1c, a_sc, a_ec, s2c, b_sc, b_ec, covered_pairs):
                    continue
                _record_covered(s1c, a_sc, a_ec, s2c, b_sc, b_ec, covered_pairs)
                t2_hits_added += 1

                ieee_artifacts_b = sum(1 for r in seg_b.raw_strings[b_sc:b_ec] if _has_ieee754_artifact(r))
                formula_linked = _formula_references_other(seg_a, a_sc, a_ec, seg_b, b_sc, b_ec)

                range_a = f"{seg_a.workbook_name}::{seg_a.cell_range(a_sc, a_ec)}"
                range_b = f"{seg_b.workbook_name}::{seg_b.cell_range(b_sc, b_ec)}"
                sign_str = f"+{offset_c:.6g}" if offset_c >= 0 else f"{offset_c:.6g}"

                findings.append(
                    ForensicFinding(
                        finding_id=_next_id("T2"),
                        tier="L1",
                        engine=ENGINE_NAME,
                        category="excel_tier2_offset_duplicate",
                        title=f"Tier-2 constant-offset ({sign_str}) duplicate ({run_len} pts): {seg_a.cell_range(a_sc, a_ec)} vs {seg_b.cell_range(b_sc, b_ec)}",
                        summary_zh=(
                            f"检测到一阶差分完全一致的恒定偏移复制序列（Tier 2，类似 2025 Nature Source Data 模式）："
                            f"{range_b}（表头：{seg_b.header or '无'}）= {range_a}（表头：{seg_a.header or '无'}）"
                            f" {sign_str}，连续 {run_len} 点最大偏移残差仅 {max_off_res:.2e}"
                            f"{f'，且检出 {ieee_artifacts_b} 处 IEEE-754 浮点加减尾数特征' if ieee_artifacts_b else ''}。"
                        ),
                        location={
                            "range_a": range_a,
                            "range_b": range_b,
                            "header_a": seg_a.header,
                            "header_b": seg_b.header,
                            "orientation": seg_a.orientation,
                            "cross_sheet": seg_a.sheet_name != seg_b.sheet_name,
                            "cross_workbook": seg_a.workbook_name != seg_b.workbook_name,
                        },
                        metrics={
                            "length": run_len,
                            "constant_offset": offset_c,
                            "max_first_diff_residual": max_diff_res,
                            "max_offset_residual": max_off_res,
                            "ieee754_artifact_count_b": ieee_artifacts_b,
                            "formula_linked": formula_linked,
                        },
                        evidence={
                            "raw_values_a": seg_a.raw_strings[a_sc:a_ec][:12],
                            "raw_values_b": seg_b.raw_strings[b_sc:b_ec][:12],
                            "pointwise_deltas": [round(float(b - a), 9) for a, b in zip(run_a[:12], run_b[:12])],
                        },
                    )
                )

    # ------------------------------------------------------------------
    # TIER 3: Linear-Scaled Duplicates (B = a*A + b, |r| > 0.9999, len >= 5, non-monotonic)
    # ------------------------------------------------------------------
    cand_meta: List[Tuple[int, int]] = []  # (seg_idx, start_i)
    cand_z: List[np.ndarray] = []

    for s_idx, seg in enumerate(segments):
        vals = seg.values
        if len(vals) < min_len_t3:
            continue
        for i in range(len(vals) - min_len_t3 + 1):
            w = vals[i : i + min_len_t3]
            if not is_non_monotonic(w):
                continue
            benign, _ = is_benign_sequence(w, seg.raw_strings[i : i + min_len_t3], seg.header)
            if benign:
                continue
            std_w = float(np.std(w))
            if std_w <= 1e-12:
                continue
            z = (w - float(np.mean(w))) / std_w
            # Canonicalize sign so |r| maps to positive dot product
            for zv in z:
                if abs(zv) > 1e-6:
                    if zv < 0:
                        z = -z
                    break
            cand_meta.append((s_idx, i))
            cand_z.append(z)

    if len(cand_z) >= 2:
        Z = np.asarray(cand_z, dtype=np.float64)
        M = len(cand_z)
        seed_pairs: List[Tuple[int, int]] = []

        if M <= 15000:
            # Exact chunked BLAS cosine similarity
            chunk = 1024
            for start in range(0, M, chunk):
                end = min(M, start + chunk)
                sims = (Z[start:end] @ Z.T) / float(min_len_t3)
                rows_h, cols_h = np.where(sims > t3_r_thresh)
                for r_off, c_idx in zip(rows_h.tolist(), cols_h.tolist()):
                    r_idx = start + r_off
                    if c_idx > r_idx:
                        seed_pairs.append((r_idx, c_idx))
        else:
            # Dual-grid LSH fallback for massive multi-workbook scans
            for shift in (0.0, 0.5):
                lsh: Dict[Tuple[int, ...], List[int]] = defaultdict(list)
                for idx_m in range(M):
                    key = tuple(int(math.floor(v * 10.0 + shift)) for v in Z[idx_m])
                    lsh[key].append(idx_m)
                for bucket in lsh.values():
                    if len(bucket) < 2 or len(bucket) > 200:
                        continue
                    for p1 in range(len(bucket)):
                        for p2 in range(p1 + 1, len(bucket)):
                            u, v = bucket[p1], bucket[p2]
                            r_val = float(np.dot(Z[u], Z[v]) / float(min_len_t3))
                            if r_val > t3_r_thresh:
                                seed_pairs.append((min(u, v), max(u, v)))

        t3_seen: set[Tuple[int, int, int, int, int]] = set()
        t3_hits_added = 0
        for u, v in seed_pairs[:20000]:
            if t3_hits_added >= max_per_tier:
                break
            s1, i1 = cand_meta[u]
            s2, i2 = cand_meta[v]
            if s1 == s2 and abs(i1 - i2) < min_len_t3:
                continue
            v1 = segments[s1].values
            v2 = segments[s2].values
            w1 = v1[i1 : i1 + min_len_t3]
            w2 = v2[i2 : i2 + min_len_t3]

            # Exact OLS fit B = a*A + b
            slope, intercept = np.polyfit(w1, w2, 1)
            slope = float(slope)
            intercept = float(intercept)
            if not (1e-6 < abs(slope) < 1e6):
                continue

            # Greedily extend left and right while maintaining linear fit & |r| > thresh
            a_start, b_start = i1, i2
            a_end, b_end = i1 + min_len_t3, i2 + min_len_t3
            std_b = max(1e-9, float(np.std(w2)))
            pt_tol = max(1e-5, 0.005 * std_b)

            while a_start > 0 and b_start > 0:
                if s1 == s2 and a_start - 1 == b_end - 1:
                    break
                pred = slope * v1[a_start - 1] + intercept
                if abs(v2[b_start - 1] - pred) <= pt_tol:
                    cand_a = v1[a_start - 1 : a_end]
                    cand_b = v2[b_start - 1 : b_end]
                    r_ext = float(np.corrcoef(cand_a, cand_b)[0, 1])
                    if abs(r_ext) > t3_r_thresh:
                        a_start -= 1
                        b_start -= 1
                        continue
                break

            while a_end < len(v1) and b_end < len(v2):
                if s1 == s2 and a_end == b_start:
                    break
                pred = slope * v1[a_end] + intercept
                if abs(v2[b_end] - pred) <= pt_tol:
                    cand_a = v1[a_start : a_end + 1]
                    cand_b = v2[b_start : b_end + 1]
                    r_ext = float(np.corrcoef(cand_a, cand_b)[0, 1])
                    if abs(r_ext) > t3_r_thresh:
                        a_end += 1
                        b_end += 1
                        continue
                break

            if (s1, a_start) > (s2, b_start):
                s1c, a_sc, a_ec, s2c, b_sc, b_ec = s2, b_start, b_end, s1, a_start, a_end
            else:
                s1c, a_sc, a_ec, s2c, b_sc, b_ec = s1, a_start, a_end, s2, b_start, b_end

            run_len = a_ec - a_sc
            canon_key = (s1c, a_sc, s2c, b_sc, run_len)
            if canon_key in t3_seen:
                continue
            t3_seen.add(canon_key)

            seg_a, seg_b = segments[s1c], segments[s2c]
            run_a = seg_a.values[a_sc:a_ec]
            run_b = seg_b.values[b_sc:b_ec]

            if not (is_non_monotonic(run_a) and is_non_monotonic(run_b)):
                continue
            benign_a, _ = is_benign_sequence(run_a, seg_a.raw_strings[a_sc:a_ec], seg_a.header)
            benign_b, _ = is_benign_sequence(run_b, seg_b.raw_strings[b_sc:b_ec], seg_b.header)
            if benign_a or benign_b:
                continue

            # Refit on full maximal run
            slope_f, intercept_f = np.polyfit(run_a, run_b, 1)
            slope_f, intercept_f = float(slope_f), float(intercept_f)
            r_final = float(np.corrcoef(run_a, run_b)[0, 1])
            if abs(r_final) <= t3_r_thresh:
                continue

            # Exclude slope == 1 (already covered by Tier 1 / Tier 2)
            if abs(slope_f - 1.0) <= 1e-4:
                continue

            residuals = run_b - (slope_f * run_a + intercept_f)
            rmse = float(np.sqrt(np.mean(residuals ** 2)))
            max_res = float(np.max(np.abs(residuals)))
            std_b_run = float(np.std(run_b))
            if std_b_run <= 1e-9 or max_res > 2e-3 * std_b_run:
                continue

            # Leave-one-out anti-leverage check: rejects single-outlier spikes (e.g. p-values / FPKM)
            # where 1 huge value drives Pearson r > 0.9999 while the remaining points are uncorrelated!
            loo_min_r = 1.0
            check_idx = list(range(len(run_a))) if len(run_a) <= 12 else [
                int(np.argmax(np.abs(run_a - np.median(run_a)))),
                int(np.argmax(np.abs(run_b - np.median(run_b)))),
                0,
                len(run_a) - 1,
            ]
            for drop_k in set(check_idx):
                sub_a = np.delete(run_a, drop_k)
                sub_b = np.delete(run_b, drop_k)
                if float(np.std(sub_a)) <= 1e-12 or float(np.std(sub_b)) <= 1e-12:
                    loo_min_r = 0.0
                    break
                r_sub = abs(float(np.corrcoef(sub_a, sub_b)[0, 1]))
                if not math.isfinite(r_sub):
                    loo_min_r = 0.0
                    break
                loo_min_r = min(loo_min_r, r_sub)
            if loo_min_r < 0.995:
                continue

            if _pair_overlaps(s1c, a_sc, a_ec, s2c, b_sc, b_ec, covered_pairs):
                continue
            _record_covered(s1c, a_sc, a_ec, s2c, b_sc, b_ec, covered_pairs)
            t3_hits_added += 1

            formula_linked = _formula_references_other(seg_a, a_sc, a_ec, seg_b, b_sc, b_ec)
            norm_like = formula_linked and (
                bool(_NORM_HEADER_RE.search(seg_a.header))
                or bool(_NORM_HEADER_RE.search(seg_b.header))
                or abs(intercept_f) <= 1e-6
            )
            if norm_like:
                # Legitimate explicit formula normalization (e.g. =B2/$B$2 or =B2*100)
                continue

            tier = "L2" if formula_linked else ("L1" if abs(r_final) > 0.99995 else "L2")
            range_a = f"{seg_a.workbook_name}::{seg_a.cell_range(a_sc, a_ec)}"
            range_b = f"{seg_b.workbook_name}::{seg_b.cell_range(b_sc, b_ec)}"
            sign_b = f"+ {intercept_f:.6g}" if intercept_f >= 0 else f"- {abs(intercept_f):.6g}"

            findings.append(
                ForensicFinding(
                    finding_id=_next_id("T3"),
                    tier=tier,
                    engine=ENGINE_NAME,
                    category="excel_tier3_linear_duplicate",
                    title=f"Tier-3 linear-scaled duplicate (r={r_final:.6f}, {run_len} pts): {seg_a.cell_range(a_sc, a_ec)} vs {seg_b.cell_range(b_sc, b_ec)}",
                    summary_zh=(
                        f"检测到非单调数值序列存在极高精度线性缩放关系（Tier 3）："
                        f"{range_b}（表头：{seg_b.header or '无'}）≈ {slope_f:.6g} × {range_a}（表头：{seg_a.header or '无'}）"
                        f" {sign_b}，连续 {run_len} 点皮尔逊相关系数 r = {r_final:.6f}（最大拟合残差 {max_res:.2e}）。"
                    ),
                    location={
                        "range_a": range_a,
                        "range_b": range_b,
                        "header_a": seg_a.header,
                        "header_b": seg_b.header,
                        "cross_sheet": seg_a.sheet_name != seg_b.sheet_name,
                        "cross_workbook": seg_a.workbook_name != seg_b.workbook_name,
                    },
                    metrics={
                        "length": run_len,
                        "slope": slope_f,
                        "intercept": intercept_f,
                        "pearson_r": r_final,
                        "rmse": rmse,
                        "max_abs_residual": max_res,
                        "formula_linked": formula_linked,
                    },
                    evidence={
                        "raw_values_a": seg_a.raw_strings[a_sc:a_ec][:12],
                        "raw_values_b": seg_b.raw_strings[b_sc:b_ec][:12],
                    },
                )
            )

    return findings


# ---------------------------------------------------------------------------
# Public Entry Point
# ---------------------------------------------------------------------------


def audit_excel_files(
    paths: Sequence[str | Path],
    submission_date: Optional[str] = None,
    min_len_t12: int = 4,
    min_len_t3: int = 5,
    t1_tol: float = 1e-9,
    t2_tol: float = 1e-6,
    t3_r_thresh: float = 0.9999,
) -> Dict[str, Any]:
    """
    Audit one or more Source Data Excel (.xlsx/.xlsm) and/or CSV/TSV files jointly
    (supporting intra-sheet, cross-sheet, and cross-workbook 3-tier duplication checks).
    """
    parsed_workbooks: List[Dict[str, Any]] = []
    parse_errors: List[Dict[str, str]] = []

    for p in paths:
        fp = Path(p)
        if not fp.exists():
            parse_errors.append({"file": str(fp), "error": "File not found"})
            continue
        ext = fp.suffix.lower()
        try:
            if ext in (".xlsx", ".xlsm"):
                parsed_workbooks.append(_parse_xlsx_xml(fp))
            elif ext in (".csv", ".tsv", ".txt"):
                parsed_workbooks.append(_parse_csv_file(fp))
            else:
                parse_errors.append({"file": str(fp), "error": f"Unsupported extension: {ext}"})
        except Exception as exc:
            parse_errors.append({"file": str(fp), "error": str(exc)})

    counter = [0]
    findings: List[ForensicFinding] = []
    workbook_summaries: List[Dict[str, Any]] = []

    for wb in parsed_workbooks:
        findings.extend(_audit_workbook_structure(wb, submission_date, counter))
        workbook_summaries.append(
            {
                "file_name": wb["file_name"],
                "file_path": wb["file_path"],
                "core_metadata": wb["core_metadata"],
                "app_metadata": wb["app_metadata"],
                "sheets": [
                    {
                        "name": s["name"],
                        "state": s["state"],
                        "non_empty_cells": len(s["cells"]),
                        "numeric_cells": sum(1 for c in s["cells"].values() if c.float_value is not None),
                        "formula_cells": sum(1 for c in s["cells"].values() if c.formula is not None),
                        "hidden_rows_with_data": len(
                            {r.row for r in s["cells"].values() if r.row in s["hidden_rows"]}
                        ),
                        "hidden_cols_with_data": len(
                            {r.col for r in s["cells"].values() if r.col in s["hidden_cols"]}
                        ),
                    }
                    for s in wb["sheets"]
                ],
            }
        )

    col_segments = _extract_numeric_segments(parsed_workbooks)
    row_segments = _extract_horizontal_row_segments(parsed_workbooks)
    findings.extend(
        _detect_3tier_duplicates(
            segments=col_segments,
            counter=counter,
            min_len_t12=min_len_t12,
            min_len_t3=min_len_t3,
            t1_tol=t1_tol,
            t2_tol=t2_tol,
            t3_r_thresh=t3_r_thresh,
        )
    )
    findings.extend(
        _detect_3tier_duplicates(
            segments=row_segments,
            counter=counter,
            min_len_t12=min_len_t12,
            min_len_t3=min_len_t3,
            t1_tol=t1_tol,
            t2_tol=t2_tol,
            t3_r_thresh=t3_r_thresh,
        )
    )

    # Collect raw non-benign numeric strings for optional L3 terminal-digit triage
    non_benign_raw_numbers: List[str] = []
    for seg in col_segments:
        benign, _ = is_benign_sequence(seg.values, seg.raw_strings, seg.header)
        if not benign:
            non_benign_raw_numbers.extend(seg.raw_strings)

    findings = sort_findings(findings)
    return {
        "engine": ENGINE_NAME,
        "files_audited": [wb["file_name"] for wb in parsed_workbooks],
        "parse_errors": parse_errors,
        "workbook_summaries": workbook_summaries,
        "numeric_segments_scanned": len(col_segments) + len(row_segments),
        "col_segments_scanned": len(col_segments),
        "row_segments_scanned": len(row_segments),
        "non_benign_raw_numbers_count": len(non_benign_raw_numbers),
        "non_benign_raw_numbers_sample": non_benign_raw_numbers[:2000],
        "summary": summarize_findings(findings),
        "findings": [f.to_dict() for f in findings],
        "_finding_objects": findings,
    }


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description="Source Data Excel/CSV Forensic Auditor")
    parser.add_argument("files", nargs="+", help="One or more .xlsx/.xlsm/.csv/.tsv files")
    parser.add_argument("--submission-date", default=None, help="Optional YYYY-MM-DD baseline date")
    parser.add_argument("--out-json", default=None, help="Optional JSON output path")
    args = parser.parse_args()

    res = audit_excel_files(args.files, submission_date=args.submission_date)
    res.pop("_finding_objects", None)
    if args.out_json:
        Path(args.out_json).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        print(json.dumps(res["summary"], ensure_ascii=False, indent=2))
