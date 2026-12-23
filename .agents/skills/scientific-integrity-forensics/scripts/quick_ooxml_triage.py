#!/usr/bin/env python3
"""
quick_ooxml_triage.py — Fast, zero-bloat Source Data Excel (.xlsx/.zip) forensic pre-screener.
Part of the `scientific-integrity-forensics` Antigravity Skill.

Screens a directory of .xlsx (and optionally unpacks .zip) files for:
  1. OOXML comments / threadedComments (AI confessions, author notes)
  2. docProps/core.xml metadata (creator, lastModifiedBy, openpyxl / OpenAI tags)
  3. Suspicious live <f> fabrication formulas (+const, *const, AVERAGE(cell, literal))
  4. ImageJ / Fiji IntDen != RawIntDen internal consistency breaks
  5. High-precision (>=4 dp) exact cross-column clones & decimal-tail-locked integer shifts
  6. Same-folder before/after double-upload workbook diffs

Usage:
  python quick_ooxml_triage.py <target_dir> --out triage_report.json
"""

from __future__ import annotations

import argparse
import collections
import json
import math
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

# Suspicious live fabrication formula regexes (conservative — always verify manually!)
RE_MAGIC_OFFSET = re.compile(
    r"^[A-Z]{1,3}\d+\s*[\+\-]\s*\d+(\.\d+)?$", re.IGNORECASE
)
RE_MAGIC_SCALE = re.compile(
    r"^[A-Z]{1,3}\d+\s*\*\s*(0\.\d{3,}|[1-9]\d*\.\d{2,})$", re.IGNORECASE
)
RE_AVG_LITERAL = re.compile(
    r"AVERAGE\s*\([^)]*,\s*-?\d+(\.\d+)?\s*\)", re.IGNORECASE
)
AI_COMMENT_KEYWORDS = (
    "合成", "教学", "模拟", "虚构", "造假", "重算", "改用均值", "异常数据",
    "synthetic", "teaching purpose", "fake", "fabricat", "chatgpt", "openai",
    "claude", "标错", "p_fdr", "调一下", "微调"
)


def _strip_ns(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def _dec_places(val_str: str) -> int:
    s = val_str.strip()
    if "e" in s.lower():
        return 6
    if "." not in s:
        return 0
    frac = s.split(".", 1)[1].rstrip("0")
    return len(frac)


def _parse_shared_strings(zf: zipfile.ZipFile) -> list[str]:
    if "xl/sharedStrings.xml" not in zf.namelist():
        return []
    root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
    out: list[str] = []
    for si in root:
        if _strip_ns(si.tag) != "si":
            continue
        texts = [el.text or "" for el in si.iter() if _strip_ns(el.tag) == "t"]
        out.append("".join(texts))
    return out


def _extract_core_props(zf: zipfile.ZipFile) -> dict[str, str]:
    info: dict[str, str] = {}
    if "docProps/core.xml" in zf.namelist():
        try:
            root = ET.fromstring(zf.read("docProps/core.xml"))
            for child in root:
                tag = _strip_ns(child.tag)
                if child.text and tag in ("creator", "lastModifiedBy", "created", "modified"):
                    info[tag] = child.text.strip()
        except Exception:
            pass
    if "docProps/app.xml" in zf.namelist():
        try:
            root = ET.fromstring(zf.read("docProps/app.xml"))
            for child in root:
                tag = _strip_ns(child.tag)
                if child.text and tag == "Application":
                    info["Application"] = child.text.strip()
        except Exception:
            pass
    return info


def _extract_comments(zf: zipfile.ZipFile) -> list[dict[str, Any]]:
    hits: list[dict[str, Any]] = []
    for name in zf.namelist():
        low = name.lower()
        if not (low.startswith("xl/comments") or low.startswith("xl/threadedcomments")):
            continue
        if not low.endswith(".xml"):
            continue
        try:
            root = ET.fromstring(zf.read(name))
            for elem in root.iter():
                tag = _strip_ns(elem.tag)
                if tag in ("comment", "threadedComment"):
                    ref = elem.attrib.get("ref", "")
                    text = "".join(
                        (t.text or "") for t in elem.iter() if _strip_ns(t.tag) in ("t", "text")
                    ).strip()
                    if not text:
                        continue
                    flagged = any(k in text.lower() for k in AI_COMMENT_KEYWORDS)
                    hits.append({
                        "xml": name,
                        "ref": ref,
                        "flagged_keyword": flagged,
                        "text": text[:300],
                    })
        except Exception:
            continue
    return hits


def _col_row(cell_ref: str) -> tuple[str, int]:
    m = re.match(r"^([A-Z]+)(\d+)$", cell_ref)
    if not m:
        return "", 0
    return m.group(1), int(m.group(2))


def audit_xlsx(path: Path) -> dict[str, Any]:
    res: dict[str, Any] = {
        "file": str(path),
        "valid_ooxml": False,
        "core_props": {},
        "comments": [],
        "suspicious_formulas": [],
        "imagej_contradictions": [],
        "exact_or_offset_clones": [],
        "_cell_fingerprint": {},
    }
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            if not any(n.startswith("xl/worksheets/sheet") for n in names):
                return res
            res["valid_ooxml"] = True
            res["core_props"] = _extract_core_props(zf)
            res["comments"] = _extract_comments(zf)
            shared = _parse_shared_strings(zf)

            sheet_files = sorted(
                n for n in names if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")
            )
            fp_map: dict[tuple[str, str], float] = {}

            for sf in sheet_files:
                try:
                    root = ET.fromstring(zf.read(sf))
                except Exception:
                    continue
                cols_num: dict[str, list[tuple[int, float, int, str]]] = collections.defaultdict(list)
                rows_raw: dict[int, dict[str, str]] = collections.defaultdict(dict)

                for c in root.iter():
                    if _strip_ns(c.tag) != "c":
                        continue
                    ref = c.attrib.get("r", "")
                    col, row = _col_row(ref)
                    if not col:
                        continue
                    ctype = c.attrib.get("t", "")
                    f_el = None
                    v_el = None
                    for ch in c:
                        t = _strip_ns(ch.tag)
                        if t == "f":
                            f_el = ch
                        elif t == "v":
                            v_el = ch
                    if f_el is not None and f_el.text:
                        ftxt = f_el.text.strip()
                        if (
                            RE_MAGIC_OFFSET.match(ftxt)
                            or RE_MAGIC_SCALE.match(ftxt)
                            or RE_AVG_LITERAL.search(ftxt)
                        ):
                            if len(res["suspicious_formulas"]) < 25:
                                res["suspicious_formulas"].append({
                                    "sheet": sf, "ref": ref, "formula": ftxt,
                                    "cached_v": v_el.text if v_el is not None else None,
                                })
                    if v_el is None or v_el.text is None:
                        continue
                    raw_v = v_el.text.strip()
                    if ctype == "s":
                        try:
                            sval = shared[int(raw_v)]
                            rows_raw[row][col] = sval
                        except Exception:
                            pass
                    elif ctype in ("", "n"):
                        try:
                            fval = float(raw_v)
                            if math.isfinite(fval):
                                dp = _dec_places(raw_v)
                                cols_num[col].append((row, fval, dp, f_el.text if f_el is not None else ""))
                                rows_raw[row][col] = raw_v
                                if dp >= 4 and len(fp_map) < 5000:
                                    fp_map[(sf, ref)] = round(fval, 7)
                        except ValueError:
                            pass

                # ImageJ IntDen vs RawIntDen check
                for hdr_row, rdict in rows_raw.items():
                    low_map = {v.strip().lower(): k for k, v in rdict.items() if isinstance(v, str)}
                    if "intden" in low_map and "rawintden" in low_map:
                        c_int = low_map["intden"]
                        c_raw = low_map["rawintden"]
                        eq_cnt, diff_rows = 0, []
                        for rr in sorted(rows_raw):
                            if rr <= hdr_row:
                                continue
                            try:
                                vi = float(rows_raw[rr].get(c_int, ""))
                                vr = float(rows_raw[rr].get(c_raw, ""))
                            except ValueError:
                                continue
                            if abs(vi - vr) <= 1e-3 * max(1.0, abs(vr)):
                                eq_cnt += 1
                            else:
                                diff_rows.append({"row": rr, "IntDen": vi, "RawIntDen": vr, "delta": vi - vr})
                        total_ij = eq_cnt + len(diff_rows)
                        if total_ij >= 6 and eq_cnt / total_ij >= 0.75 and 1 <= len(diff_rows) <= 5:
                            res["imagej_contradictions"].append({
                                "sheet": sf, "header_row": hdr_row,
                                "equal_rows": eq_cnt, "total_rows": total_ij,
                                "outliers": diff_rows,
                            })

                # High-precision zero-formula exact clones & constant-offset tail locks across columns
                col_keys = sorted(cols_num.keys())
                col_maps = {
                    ck: {r: (v, dp, f) for (r, v, dp, f) in cols_num[ck]}
                    for ck in col_keys
                }
                for i in range(len(col_keys)):
                    for j in range(i + 1, len(col_keys)):
                        c1, c2 = col_keys[i], col_keys[j]
                        m1, m2 = col_maps[c1], col_maps[c2]
                        common = sorted(set(m1) & set(m2))
                        if len(common) < 4:
                            continue
                        hp_exact = 0
                        tail_lock_shifts: list[float] = []
                        for rr in common:
                            v1, dp1, f1 = m1[rr]
                            v2, dp2, f2 = m2[rr]
                            if f1 or f2:
                                continue
                            if dp1 >= 4 and dp2 >= 4:
                                if abs(v1 - v2) < 1e-9:
                                    hp_exact += 1
                                else:
                                    d = v2 - v1
                                    if abs(d - round(d)) < 1e-5 and abs(round(d)) >= 1:
                                        tail_lock_shifts.append(round(d))
                        if hp_exact >= 5 or len(tail_lock_shifts) >= 5:
                            if len(res["exact_or_offset_clones"]) < 20:
                                res["exact_or_offset_clones"].append({
                                    "sheet": sf,
                                    "col_a": c1,
                                    "col_b": c2,
                                    "common_rows": len(common),
                                    "hp_exact_zero_formula": hp_exact,
                                    "tail_locked_int_shifts": tail_lock_shifts[:12],
                                })

            res["_cell_fingerprint"] = fp_map
    except Exception as exc:
        res["error"] = str(exc)
    return res


def main() -> None:
    ap = argparse.ArgumentParser(description="Fast OOXML forensic pre-screener.")
    ap.add_argument("target_dir", type=Path, help="Folder containing .xlsx files")
    ap.add_argument("--out", type=Path, default=Path("ooxml_triage.json"), help="Output JSON path")
    args = ap.parse_args()

    files = sorted(args.target_dir.rglob("*.xlsx"))
    results = [audit_xlsx(p) for p in files]

    # Same-folder before/after double-upload diff detector
    double_upload_alerts: list[dict[str, Any]] = []
    by_dir: dict[Path, list[dict[str, Any]]] = collections.defaultdict(list)
    for r in results:
        if r["valid_ooxml"] and r["_cell_fingerprint"]:
            by_dir[Path(r["file"]).parent].append(r)
    for parent, group in by_dir.items():
        if len(group) < 2:
            continue
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                a, b = group[i], group[j]
                fa, fb = a["_cell_fingerprint"], b["_cell_fingerprint"]
                shared_k = set(fa) & set(fb)
                if len(shared_k) < 30:
                    continue
                same = sum(1 for k in shared_k if abs(fa[k] - fb[k]) < 1e-6)
                diff = len(shared_k) - same
                same_ratio = same / len(shared_k)
                if 0.65 <= same_ratio < 0.995 and 3 <= diff <= 200:
                    double_upload_alerts.append({
                        "dir": str(parent),
                        "file_a": Path(a["file"]).name,
                        "file_b": Path(b["file"]).name,
                        "shared_hp_cells": len(shared_k),
                        "identical_cells": same,
                        "edited_cells": diff,
                        "same_ratio": round(same_ratio, 4),
                    })

    # Strip internal fingerprints before serializing
    for r in results:
        r.pop("_cell_fingerprint", None)

    summary = {
        "scanned_xlsx_count": len(files),
        "valid_ooxml_count": sum(1 for r in results if r["valid_ooxml"]),
        "files_with_comments": sum(1 for r in results if r["comments"]),
        "files_with_flagged_comments": sum(
            1 for r in results if any(c["flagged_keyword"] for c in r["comments"])
        ),
        "files_with_suspicious_formulas": sum(1 for r in results if r["suspicious_formulas"]),
        "files_with_imagej_contradictions": sum(1 for r in results if r["imagej_contradictions"]),
        "files_with_clone_or_offset_alerts": sum(1 for r in results if r["exact_or_offset_clones"]),
        "double_upload_diff_alerts": double_upload_alerts,
        "results": [
            r for r in results
            if r["comments"] or r["suspicious_formulas"] or r["imagej_contradictions"]
            or r["exact_or_offset_clones"] or "openpyxl" in str(r["core_props"]).lower()
            or "openai" in str(r["core_props"]).lower()
        ],
    }
    args.out.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
