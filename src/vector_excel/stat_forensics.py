"""
Statistical & Numerical Integrity Forensic Suite.

Implements fast vectorized Python versions of:
1. GRIM (Granularity-Related Inconsistency of Means — Brown & Heathers, 2017)
2. GRIMMER (Standard Deviation granularity consistency — Anaya, 2016; Allard, 2018),
   supporting BOTH sample SD (ddof=1, n-1) and population SD (ddof=0, n) conventions.
3. DEBIT (Descriptive Binary Test — Heathers & Brown, 2019), supporting both ddof=1 & 0.
4. statcheck (Nuijten et al., 2016): regex extraction of t(df), F(df1,df2), chi2(df),
   r(df), and z test statistics from paper text -> rounding-aware exact p-value
   recomputation -> flagging arithmetic inconsistencies & gross significance flips.
5. Carlisle-Stouffer-Fisher (CSF) RCT Table 1 baseline uniformity check.
6. Terminal-digit uniformity chi-square test & constant-CV anomaly flag
   (STRICTLY tagged L3 triage only!).
"""

from __future__ import annotations

import math
import re
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

import numpy as np
from scipy import stats

if __package__ in (None, ""):
    import sys as _sys
    from pathlib import Path as _Path

    _sys.path.insert(0, str(_Path(__file__).resolve().parent.parent))
    __package__ = "vector_excel"

from .schema import ForensicFinding, sort_findings, summarize_findings

ENGINE_NAME = "stat_forensics"


def infer_decimal_places(val: Union[str, float, int], default_dp: int = 2) -> int:
    """Infer reported decimal places from string representation when available."""
    if isinstance(val, str):
        s = val.strip()
        if "e" in s.lower():
            s = s.lower().split("e", 1)[0]
        if "." in s:
            return len(s.split(".", 1)[1])
        return 0
    return default_dp


# ---------------------------------------------------------------------------
# 1. GRIM (Vectorized + Scalar)
# ---------------------------------------------------------------------------


def grim_test_vectorized(
    means: Sequence[float] | np.ndarray,
    ns: Sequence[int] | np.ndarray,
    dps: Union[int, Sequence[int], np.ndarray] = 2,
    items: Union[int, Sequence[int], np.ndarray] = 1,
) -> Dict[str, np.ndarray]:
    """
    Vectorized GRIM consistency test for integer-scale means.

    Returns dict of NumPy arrays:
    - testable: bool array (True iff n * items < 10**dp)
    - consistent: bool array (True if GRIM-consistent or non-testable)
    - nearest_sum: int64 array of closest integer sum S
    - nearest_mean: float64 array of closest possible true mean S / (n * items)
    - min_error: float64 array of |S / (n * items) - reported_mean|
    """
    m_arr = np.asarray(means, dtype=np.float64)
    n_arr = np.asarray(ns, dtype=np.int64)
    dp_arr = np.broadcast_to(np.asarray(dps, dtype=np.int64), m_arr.shape).copy()
    it_arr = np.broadcast_to(np.asarray(items, dtype=np.int64), m_arr.shape).copy()

    n_eff = np.maximum(1, n_arr * it_arr)
    granularity_limit = np.power(10.0, dp_arr)
    testable = (n_arr >= 1) & (n_eff < granularity_limit)

    half_step = 0.5 * np.power(10.0, -dp_arr.astype(np.float64))
    nearest_sum = np.rint(m_arr * n_eff).astype(np.int64)
    nearest_mean = nearest_sum / n_eff.astype(np.float64)
    min_err = np.abs(nearest_mean - m_arr)

    # Allow 1e-11 numerical tolerance at half-way ties (covers half-up, half-down, half-even)
    consistent = (~testable) | (min_err <= (half_step + 1e-11))
    return {
        "testable": testable,
        "consistent": consistent,
        "nearest_sum": nearest_sum,
        "nearest_mean": nearest_mean,
        "min_error": min_err,
    }


def grim_test(
    mean: Union[float, str],
    n: int,
    dp: Optional[int] = None,
    items: int = 1,
) -> Dict[str, Any]:
    """Scalar GRIM test with rich diagnostic output."""
    dp_use = infer_decimal_places(mean, default_dp=2) if dp is None else int(dp)
    m_val = float(mean)
    res = grim_test_vectorized([m_val], [int(n)], [dp_use], [int(items)])
    n_eff = max(1, int(n) * int(items))
    nearest_s = int(res["nearest_sum"][0])
    return {
        "test": "GRIM",
        "mean": m_val,
        "n": int(n),
        "dp": dp_use,
        "items": int(items),
        "n_eff": n_eff,
        "testable": bool(res["testable"][0]),
        "consistent": bool(res["consistent"][0]),
        "nearest_valid_sum": nearest_s,
        "nearest_valid_mean": round(float(res["nearest_mean"][0]), dp_use + 4),
        "nearest_rounded_mean": round(float(res["nearest_mean"][0]), dp_use),
        "min_error": float(res["min_error"][0]),
    }


# ---------------------------------------------------------------------------
# 2. GRIMMER (Exact Allard Parity-Constrained Algorithm, ddof=1 & ddof=0)
# ---------------------------------------------------------------------------


def _grimmer_check_ddof(
    valid_sums: List[int],
    sd: float,
    n: int,
    dp_sd: int,
    ddof: int,
) -> Tuple[bool, Optional[int], Optional[float]]:
    """Check if any valid integer sum S admits a parity-valid integer sum-of-squares SS."""
    denom = n - ddof
    if denom <= 0 or sd < 0:
        return False, None, None

    half_sd = 0.5 * (10.0 ** (-dp_sd))
    sd_lo = max(0.0, sd - half_sd - 1e-11)
    sd_hi = sd + half_sd + 1e-11

    for S in valid_sums:
        q, r = divmod(S, n)
        ss_min = (n - r) * (q * q) + r * ((q + 1) * (q + 1))
        s2_over_n = (S * S) / float(n)

        ss_lo_f = denom * (sd_lo * sd_lo) + s2_over_n
        ss_hi_f = denom * (sd_hi * sd_hi) + s2_over_n

        ss_lo = max(ss_min, int(math.ceil(ss_lo_f - 1e-9)))
        ss_hi = int(math.floor(ss_hi_f + 1e-9))

        # Parity theorem: sum(x_i^2) === sum(x_i) (mod 2) for all integer x_i
        if (ss_lo & 1) != (S & 1):
            ss_lo += 1

        if ss_lo <= ss_hi:
            # Verify at ss_lo (or ss_lo+2 if borderline)
            for ss_cand in (ss_lo, min(ss_hi, ss_lo + 2)):
                if (ss_cand & 1) != (S & 1) or ss_cand < ss_min:
                    continue
                var_cand = (ss_cand - s2_over_n) / float(denom)
                if var_cand < -1e-12:
                    continue
                sd_cand = math.sqrt(max(0.0, var_cand))
                if abs(sd_cand - sd) <= half_sd + 1e-11:
                    return True, ss_cand, sd_cand

    return False, None, None


def grimmer_test(
    mean: Union[float, str],
    sd: Union[float, str],
    n: int,
    dp_mean: Optional[int] = None,
    dp_sd: Optional[int] = None,
    ddof: Union[int, str] = "both",
) -> Dict[str, Any]:
    """
    Exact GRIMMER test for integer-valued variable (mean, sd, n).
    Supports ddof=1 (sample SD, n-1), ddof=0 (population SD, n), or ddof='both'.
    """
    dp_m = infer_decimal_places(mean, default_dp=2) if dp_mean is None else int(dp_mean)
    dp_s = infer_decimal_places(sd, default_dp=2) if dp_sd is None else int(dp_sd)
    m_val = float(mean)
    sd_val = float(sd)
    n_int = int(n)

    half_m = 0.5 * (10.0 ** (-dp_m))
    s_lo = int(math.ceil((m_val - half_m - 1e-11) * n_int))
    s_hi = int(math.floor((m_val + half_m + 1e-11) * n_int))
    valid_sums = [s for s in range(s_lo, s_hi + 1) if abs(s / float(n_int) - m_val) <= half_m + 1e-11]

    if not valid_sums:
        return {
            "test": "GRIMMER",
            "mean": m_val,
            "sd": sd_val,
            "n": n_int,
            "dp_mean": dp_m,
            "dp_sd": dp_s,
            "grim_passed": False,
            "consistent_sample_sd": False,
            "consistent_pop_sd": False,
            "consistent": False,
            "reason": "grim_failed",
        }

    ok_1, ss_1, sd_1 = _grimmer_check_ddof(valid_sums, sd_val, n_int, dp_s, ddof=1)
    ok_0, ss_0, sd_0 = _grimmer_check_ddof(valid_sums, sd_val, n_int, dp_s, ddof=0)

    if ddof == 1:
        overall = ok_1
    elif ddof == 0:
        overall = ok_0
    else:
        overall = ok_1 or ok_0

    return {
        "test": "GRIMMER",
        "mean": m_val,
        "sd": sd_val,
        "n": n_int,
        "dp_mean": dp_m,
        "dp_sd": dp_s,
        "ddof_mode": ddof,
        "grim_passed": True,
        "consistent_sample_sd": ok_1,
        "consistent_pop_sd": ok_0,
        "consistent": overall,
        "matched_ss_sample": ss_1,
        "matched_sd_sample": round(sd_1, dp_s + 4) if sd_1 is not None else None,
        "matched_ss_pop": ss_0,
        "matched_sd_pop": round(sd_0, dp_s + 4) if sd_0 is not None else None,
        "reason": "ok" if overall else "no_parity_valid_sum_of_squares",
    }


def grimmer_test_batch(
    means: Sequence[float],
    sds: Sequence[float],
    ns: Sequence[int],
    dp_mean: int = 2,
    dp_sd: int = 2,
    ddof: Union[int, str] = "both",
) -> List[Dict[str, Any]]:
    return [
        grimmer_test(m, s, int(n), dp_mean=dp_mean, dp_sd=dp_sd, ddof=ddof)
        for m, s, n in zip(means, sds, ns)
    ]


# ---------------------------------------------------------------------------
# 3. DEBIT (Binary Variable Mean/SD Consistency, Vectorized + Scalar)
# ---------------------------------------------------------------------------


def debit_test(
    mean: Union[float, str],
    sd: Union[float, str],
    n: int,
    dp_mean: Optional[int] = None,
    dp_sd: Optional[int] = None,
    ddof: Union[int, str] = "both",
) -> Dict[str, Any]:
    """
    DEBIT consistency check for binary {0, 1} variables.
    Since x_i^2 = x_i, integer count k = sum(x_i) in [0, n] uniquely fixes both mean and SD.
    """
    dp_m = infer_decimal_places(mean, default_dp=2) if dp_mean is None else int(dp_mean)
    dp_s = infer_decimal_places(sd, default_dp=2) if dp_sd is None else int(dp_sd)
    m_val = float(mean)
    sd_val = float(sd)
    n_int = int(n)

    if n_int < 2 or m_val < -1e-9 or m_val > 1.0 + 1e-9 or sd_val < 0:
        return {
            "test": "DEBIT",
            "mean": m_val,
            "sd": sd_val,
            "n": n_int,
            "consistent_sample_sd": False,
            "consistent_pop_sd": False,
            "consistent": False,
            "reason": "out_of_binary_domain",
        }

    half_m = 0.5 * (10.0 ** (-dp_m))
    half_s = 0.5 * (10.0 ** (-dp_s))
    k_lo = max(0, int(math.ceil((m_val - half_m - 1e-11) * n_int)))
    k_hi = min(n_int, int(math.floor((m_val + half_m + 1e-11) * n_int)))

    ks = np.arange(k_lo, k_hi + 1, dtype=np.float64)
    if len(ks) == 0:
        return {
            "test": "DEBIT",
            "mean": m_val,
            "sd": sd_val,
            "n": n_int,
            "consistent_sample_sd": False,
            "consistent_pop_sd": False,
            "consistent": False,
            "reason": "no_valid_binary_count_k",
        }

    p_hat = ks / float(n_int)
    valid_m = np.abs(p_hat - m_val) <= (half_m + 1e-11)
    ks = ks[valid_m]
    if len(ks) == 0:
        return {
            "test": "DEBIT",
            "mean": m_val,
            "sd": sd_val,
            "n": n_int,
            "consistent_sample_sd": False,
            "consistent_pop_sd": False,
            "consistent": False,
            "reason": "no_valid_binary_count_k",
        }

    sd_sample = np.sqrt(ks * (n_int - ks) / float(n_int * (n_int - 1)))
    sd_pop = np.sqrt(ks * (n_int - ks) / float(n_int * n_int))

    ok_1 = bool(np.any(np.abs(sd_sample - sd_val) <= (half_s + 1e-11)))
    ok_0 = bool(np.any(np.abs(sd_pop - sd_val) <= (half_s + 1e-11)))

    if ddof == 1:
        overall = ok_1
    elif ddof == 0:
        overall = ok_0
    else:
        overall = ok_1 or ok_0

    best_idx = int(np.argmin(np.abs(sd_sample - sd_val)))
    return {
        "test": "DEBIT",
        "mean": m_val,
        "sd": sd_val,
        "n": n_int,
        "dp_mean": dp_m,
        "dp_sd": dp_s,
        "consistent_sample_sd": ok_1,
        "consistent_pop_sd": ok_0,
        "consistent": overall,
        "expected_sd_sample_nearest": round(float(sd_sample[best_idx]), dp_s + 4),
        "expected_sd_pop_nearest": round(float(sd_pop[best_idx]), dp_s + 4),
        "nearest_k": int(ks[best_idx]),
    }


def debit_test_batch(
    means: Sequence[float],
    sds: Sequence[float],
    ns: Sequence[int],
    dp_mean: int = 2,
    dp_sd: int = 2,
    ddof: Union[int, str] = "both",
) -> List[Dict[str, Any]]:
    return [
        debit_test(m, s, int(n), dp_mean=dp_mean, dp_sd=dp_sd, ddof=ddof)
        for m, s, n in zip(means, sds, ns)
    ]


# ---------------------------------------------------------------------------
# 4. statcheck (Regex Extraction & Exact p-value Recomputation)
# ---------------------------------------------------------------------------

_P_CLAUSE = (
    r"[,;\s]+[pP]\s*([=<>≤≥])\s*"
    r"(\d*\.?\d+(?:\s*(?:[eE]\s*[+-]?\d+|[×xX]\s*10\s*\^?\s*[+-]?\d+))?)"
)

_STAT_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    (
        "t",
        re.compile(
            r"(?<![A-Za-z])t\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*([+-]?\d*\.?\d+)" + _P_CLAUSE,
            re.IGNORECASE,
        ),
    ),
    (
        "t_df",
        re.compile(
            r"(?<![A-Za-z])t\s*=\s*([+-]?\d*\.?\d+)\s*[,;\s]+df\s*=\s*(\d+(?:\.\d+)?)" + _P_CLAUSE,
            re.IGNORECASE,
        ),
    ),
    (
        "F",
        re.compile(
            r"(?<![A-Za-z])F\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*([+-]?\d*\.?\d+)"
            + _P_CLAUSE,
            re.IGNORECASE,
        ),
    ),
    (
        "chi2",
        re.compile(
            r"(?:χ\s*2|χ²|chi[\s-]*square[d]?|chi2|(?<![A-Za-z])X\s*2|(?<![A-Za-z])X²)"
            r"\s*\(\s*(\d+(?:\.\d+)?)(?:\s*,\s*[Nn]\s*=\s*\d+)?\s*\)\s*=\s*([+-]?\d*\.?\d+)"
            + _P_CLAUSE,
            re.IGNORECASE,
        ),
    ),
    (
        "r",
        re.compile(
            r"(?<![A-Za-z])r\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*([+-]?\d*\.?\d+)" + _P_CLAUSE,
            re.IGNORECASE,
        ),
    ),
    (
        "z",
        re.compile(
            r"(?<![A-Za-z/])[zZ]\s*=\s*([+-]?\d*\.?\d+)" + _P_CLAUSE,
        ),
    ),
]


def _normalize_stat_text(text: str) -> str:
    s = text.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
    s = s.replace("\u00a0", " ").replace("\u2009", " ").replace("\u202f", " ")
    s = re.sub(r"\s+", " ", s)
    return s


def _parse_p_str(p_raw: str) -> Tuple[Optional[float], int]:
    s = p_raw.strip().replace(" ", "")
    m_pow = re.fullmatch(r"(\d*\.?\d+)[×xX]10\^?([+-]?\d+)", s)
    if m_pow:
        val = float(m_pow.group(1)) * (10.0 ** int(m_pow.group(2)))
        return val, max(4, abs(int(m_pow.group(2))) + 2)
    try:
        val = float(s)
        if not math.isfinite(val) or val < 0.0 or val > 1.0:
            return None, 3
        if "e" in s.lower():
            exp = abs(int(s.lower().split("e", 1)[1]))
            return val, max(4, exp + 2)
        dp = len(s.split(".", 1)[1]) if "." in s else 0
        return val, dp
    except ValueError:
        return None, 3


def _compute_p_interval(
    test_type: str,
    val: float,
    dp_stat: int,
    df1: Optional[float] = None,
    df2: Optional[float] = None,
) -> Tuple[float, float, float, Optional[float], Optional[float]]:
    """
    Compute (p_exact, p_lo, p_hi, p_one_tailed, p_one_tailed_lo) across rounding
    uncertainty of the reported test statistic: val ± 0.5 * 10^(-dp_stat).
    """
    half = 0.5 * (10.0 ** (-dp_stat))
    if test_type == "t":
        assert df1 is not None
        av = abs(val)
        v_lo, v_hi = max(0.0, av - half), av + half
        p_ex = float(2.0 * stats.t.sf(av, df1))
        p_lo = float(2.0 * stats.t.sf(v_hi, df1))
        p_hi = float(min(1.0, 2.0 * stats.t.sf(v_lo, df1)))
        return p_ex, p_lo, p_hi, 0.5 * p_ex, 0.5 * p_lo

    if test_type == "F":
        assert df1 is not None and df2 is not None
        v_lo, v_hi = max(0.0, val - half), val + half
        p_ex = float(stats.f.sf(max(0.0, val), df1, df2))
        p_lo = float(stats.f.sf(v_hi, df1, df2))
        p_hi = float(stats.f.sf(v_lo, df1, df2))
        return p_ex, p_lo, p_hi, None, None

    if test_type == "chi2":
        assert df1 is not None
        v_lo, v_hi = max(0.0, val - half), val + half
        p_ex = float(stats.chi2.sf(max(0.0, val), df1))
        p_lo = float(stats.chi2.sf(v_hi, df1))
        p_hi = float(stats.chi2.sf(v_lo, df1))
        return p_ex, p_lo, p_hi, None, None

    if test_type == "r":
        assert df1 is not None
        ar = abs(val)
        if ar >= 1.0:
            return 0.0, 0.0, 0.0, 0.0, 0.0
        r_lo = max(0.0, ar - half)
        r_hi = min(0.9999999, ar + half)

        def _r_to_p(rv: float) -> float:
            t_v = rv * math.sqrt(df1 / max(1e-15, 1.0 - rv * rv))
            return float(2.0 * stats.t.sf(t_v, df1))

        p_ex = _r_to_p(ar)
        p_lo = _r_to_p(r_hi)
        p_hi = min(1.0, _r_to_p(r_lo))
        return p_ex, p_lo, p_hi, 0.5 * p_ex, 0.5 * p_lo

    if test_type == "z":
        av = abs(val)
        v_lo, v_hi = max(0.0, av - half), av + half
        p_ex = float(2.0 * stats.norm.sf(av))
        p_lo = float(2.0 * stats.norm.sf(v_hi))
        p_hi = float(min(1.0, 2.0 * stats.norm.sf(v_lo)))
        return p_ex, p_lo, p_hi, 0.5 * p_ex, 0.5 * p_lo

    raise ValueError(f"Unsupported test_type: {test_type}")


def run_statcheck(text: str, alpha: float = 0.05) -> List[Dict[str, Any]]:
    """Extract statistical test strings from paper text and recompute exact p-values."""
    norm = _normalize_stat_text(text)
    results: List[Dict[str, Any]] = []
    seen_spans: List[Tuple[int, int]] = []

    for test_type, pat in _STAT_PATTERNS:
        for m in pat.finditer(norm):
            span = (m.start(), m.end())
            if any(not (span[1] <= s[0] or span[0] >= s[1]) for s in seen_spans):
                continue

            if test_type == "F":
                df1, df2 = float(m.group(1)), float(m.group(2))
                stat_raw, op, p_raw = m.group(3), m.group(4), m.group(5)
                eff_type = "F"
            elif test_type == "t_df":
                stat_raw, df1, df2 = m.group(1), float(m.group(2)), None
                op, p_raw = m.group(3), m.group(4)
                eff_type = "t"
            elif test_type == "z":
                df1, df2 = None, None
                stat_raw, op, p_raw = m.group(1), m.group(2), m.group(3)
                eff_type = "z"
            else:
                df1, df2 = float(m.group(1)), None
                stat_raw, op, p_raw = m.group(2), m.group(3), m.group(4)
                eff_type = test_type

            try:
                stat_val = float(stat_raw)
            except ValueError:
                continue
            if eff_type in ("t", "chi2", "r") and (df1 is None or df1 <= 0):
                continue
            if eff_type == "F" and (df1 is None or df2 is None or df1 <= 0 or df2 <= 0):
                continue
            if eff_type == "r" and abs(stat_val) > 1.0:
                continue

            p_rep, dp_p = _parse_p_str(p_raw)
            if p_rep is None:
                continue
            seen_spans.append(span)

            dp_stat = infer_decimal_places(stat_raw, default_dp=2)
            p_ex, p_lo, p_hi, p_1t, p_1t_lo = _compute_p_interval(eff_type, stat_val, dp_stat, df1, df2)
            half_p = 0.5 * (10.0 ** (-dp_p))

            # Rounding-aware consistency check
            if op == "=":
                rep_lo = max(0.0, p_rep - half_p - 1e-9)
                rep_hi = min(1.0, p_rep + half_p + 1e-9)
                consistent = not (p_hi < rep_lo or p_lo > rep_hi)
            elif op in ("<", "≤"):
                consistent = p_lo <= p_rep + 1e-9
            else:  # ">", "≥"
                consistent = p_hi >= p_rep - 1e-9

            # Gross significance flip (decision error at alpha=0.05)
            rep_sig = (op in ("<", "≤") and p_rep <= alpha + 1e-12) or (op == "=" and p_rep < alpha)
            rep_nonsig = (op in (">", "≥") and p_rep >= alpha - 1e-12) or (op == "=" and p_rep >= alpha)
            comp_nonsig = p_lo >= alpha
            comp_sig = p_hi < alpha
            decision_error = (rep_sig and comp_nonsig) or (rep_nonsig and comp_sig)

            one_tailed_explains = False
            if not consistent and p_1t is not None and p_1t_lo is not None:
                p_1t_hi = min(1.0, 0.5 * p_hi)
                if op == "=":
                    one_tailed_explains = not (p_1t_hi < max(0.0, p_rep - half_p - 1e-9) or p_1t_lo > min(1.0, p_rep + half_p + 1e-9))
                elif op in ("<", "≤"):
                    one_tailed_explains = p_1t_lo <= p_rep + 1e-9
                else:
                    one_tailed_explains = p_1t_hi >= p_rep - 1e-9

            ctx_start = max(0, span[0] - 40)
            ctx_end = min(len(norm), span[1] + 40)
            results.append(
                {
                    "raw_match": m.group(0),
                    "context": norm[ctx_start:ctx_end],
                    "test_type": eff_type,
                    "df1": df1,
                    "df2": df2,
                    "stat_value": stat_val,
                    "p_operator": op,
                    "p_reported": p_rep,
                    "p_recomputed": round(p_ex, 6),
                    "p_recomputed_interval": [round(p_lo, 6), round(p_hi, 6)],
                    "p_one_tailed": round(p_1t, 6) if p_1t is not None else None,
                    "abs_p_diff": round(abs(p_ex - p_rep), 6),
                    "consistent": consistent,
                    "decision_error": decision_error,
                    "one_tailed_explains": one_tailed_explains,
                }
            )

    return results


# ---------------------------------------------------------------------------
# 5. Carlisle-Stouffer-Fisher (CSF) Baseline Table 1 Uniformity Check for RCTs
# ---------------------------------------------------------------------------


def carlisle_stouffer_fisher_test(
    variables: Sequence[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Evaluate RCT Table 1 baseline balance uniformity using Carlisle-Stouffer-Fisher (CSF).

    Input `variables`: list of dicts, each:
      {"name": "Age", "groups": [{"mean": 54.2, "sd": 8.1, "n": 40}, {"mean": 54.3, "sd": 8.2, "n": 40}, ...]}
    """
    per_var: List[Dict[str, Any]] = []
    p_vals: List[float] = []

    for var in variables:
        vname = str(var.get("name", f"var_{len(per_var)+1}"))
        groups = var.get("groups") or []
        if len(groups) < 2:
            continue
        means = np.asarray([float(g["mean"]) for g in groups], dtype=np.float64)
        sds = np.asarray([float(g["sd"]) for g in groups], dtype=np.float64)
        ns = np.asarray([int(g["n"]) for g in groups], dtype=np.int64)
        k = len(groups)
        N = int(np.sum(ns))
        if N <= k or np.any(ns < 2) or np.any(sds <= 0):
            continue

        grand_mean = float(np.sum(ns * means) / float(N))
        ss_between = float(np.sum(ns * ((means - grand_mean) ** 2)))
        ss_within = float(np.sum((ns - 1) * (sds ** 2)))
        ms_between = ss_between / float(k - 1)
        ms_within = ss_within / float(N - k)
        if ms_within <= 1e-15:
            continue
        f_stat = ms_between / ms_within
        p_val = float(stats.f.sf(f_stat, k - 1, N - k))
        p_clip = float(np.clip(p_val, 1e-15, 1.0 - 1e-15))
        p_vals.append(p_clip)
        per_var.append(
            {
                "name": vname,
                "k_groups": k,
                "total_n": N,
                "f_stat": round(f_stat, 6),
                "p_value": round(p_val, 6),
            }
        )

    m = len(p_vals)
    if m < 2:
        return {
            "test": "Carlisle-Stouffer-Fisher",
            "n_variables": m,
            "testable": False,
            "anomalous": False,
            "per_variable": per_var,
        }

    pa = np.asarray(p_vals, dtype=np.float64)
    # Stouffer Z: z_i = Phi^{-1}(1 - p_i); z < 0 => p near 1 (too similar); z > 0 => p near 0 (too different)
    zs = stats.norm.isf(pa)
    z_stouffer = float(np.sum(zs) / math.sqrt(m))
    p_stouffer_too_similar = float(stats.norm.cdf(z_stouffer))
    p_stouffer_too_different = float(stats.norm.sf(z_stouffer))
    p_stouffer_two_sided = float(min(1.0, 2.0 * min(p_stouffer_too_similar, p_stouffer_too_different)))

    # Fisher combined tests (standard for too-different, inverted for too-similar)
    chi2_diff = float(-2.0 * np.sum(np.log(pa)))
    p_fisher_too_different = float(stats.chi2.sf(chi2_diff, df=2 * m))
    chi2_sim = float(-2.0 * np.sum(np.log(1.0 - pa)))
    p_fisher_too_similar = float(stats.chi2.sf(chi2_sim, df=2 * m))

    ks_res = stats.kstest(pa, "uniform")
    p_min = min(p_stouffer_two_sided, p_fisher_too_similar, p_fisher_too_different)

    if p_stouffer_too_similar < p_stouffer_too_different:
        direction = "too_similar_overbalanced"
    else:
        direction = "too_different_imbalanced"

    anomalous = (m >= 5) and (p_min < 0.01)
    return {
        "test": "Carlisle-Stouffer-Fisher",
        "n_variables": m,
        "testable": True,
        "anomalous": anomalous,
        "direction": direction,
        "mean_p": round(float(np.mean(pa)), 5),
        "median_p": round(float(np.median(pa)), 5),
        "stouffer_z": round(z_stouffer, 4),
        "p_stouffer_too_similar": p_stouffer_too_similar,
        "p_stouffer_too_different": p_stouffer_too_different,
        "p_stouffer_two_sided": p_stouffer_two_sided,
        "p_fisher_too_similar": p_fisher_too_similar,
        "p_fisher_too_different": p_fisher_too_different,
        "ks_stat": round(float(ks_res.statistic), 5),
        "p_ks_uniform": float(ks_res.pvalue),
        "min_combined_p": p_min,
        "per_variable": per_var,
    }


# ---------------------------------------------------------------------------
# 6. Terminal-Digit Uniformity Chi-Square & Constant-CV Anomaly (L3 TRIAGE ONLY)
# ---------------------------------------------------------------------------

_MEAN_SD_RE = re.compile(
    r"(?<![A-Za-z0-9.])(\d+\.\d+)\s*(?:±|\+/-|\+-)\s*(\d+\.\d+)(?![A-Za-z0-9.])"
)


def extract_mean_sd_pairs_from_text(text: str) -> List[Tuple[float, float, str, str]]:
    """Extract (mean, sd, mean_str, sd_str) pairs written as `mean ± sd` or `mean +/- sd`."""
    norm = _normalize_stat_text(text)
    pairs: List[Tuple[float, float, str, str]] = []
    for m in _MEAN_SD_RE.finditer(norm):
        ms, ss = m.group(1), m.group(2)
        try:
            mv, sv = float(ms), float(ss)
            if math.isfinite(mv) and math.isfinite(sv) and sv > 0 and mv > 0:
                pairs.append((mv, sv, ms, ss))
        except ValueError:
            continue
    return pairs


def terminal_digit_uniformity_test(
    raw_number_strings: Sequence[str],
    min_count: int = 25,
    alpha: float = 0.01,
) -> Dict[str, Any]:
    """
    Chi-square uniformity test on rightmost reported decimal digit (0-9).
    Strictly L3 triage signal only!
    """
    digits: List[int] = []
    for s in raw_number_strings:
        st = s.strip()
        if not st or "e" in st.lower() or "." not in st:
            continue
        frac = st.split(".", 1)[1]
        if frac and frac[-1].isdigit():
            digits.append(int(frac[-1]))

    n = len(digits)
    if n < min_count:
        return {
            "test": "terminal_digit_chi2",
            "n_numbers": n,
            "testable": False,
            "flagged_l3": False,
            "triage_only": True,
        }

    counts = np.bincount(np.asarray(digits, dtype=np.int64), minlength=10)
    expected = np.full(10, n / 10.0, dtype=np.float64)
    chi2_res = stats.chisquare(counts, f_exp=expected)
    p_val = float(chi2_res.pvalue)
    chi2_stat = float(chi2_res.statistic)

    return {
        "test": "terminal_digit_chi2",
        "n_numbers": n,
        "testable": True,
        "digit_counts": {str(d): int(counts[d]) for d in range(10)},
        "chi2_stat": round(chi2_stat, 4),
        "p_value": p_val,
        "flagged_l3": bool(p_val < alpha),
        "triage_only": True,
    }


def constant_cv_anomaly_test(
    mean_sd_pairs: Sequence[Tuple[float, float]],
    min_pairs: int = 6,
) -> Dict[str, Any]:
    """
    Detect abnormally uniform Coefficient of Variation (CV = SD / |mean|) across
    reported mean ± SD measurements (e.g. fabricated SD = 0.10 * mean).
    Strictly L3 triage signal only!
    """
    cvs: List[float] = []
    sds_list: List[float] = []
    for m, sd in mean_sd_pairs:
        if abs(m) > 1e-9 and sd > 0:
            cvs.append(abs(sd) / abs(m))
            sds_list.append(abs(sd))

    n = len(cvs)
    if n < min_pairs:
        return {
            "test": "constant_cv_anomaly",
            "n_pairs": n,
            "testable": False,
            "flagged_l3": False,
            "triage_only": True,
        }

    arr = np.asarray(cvs, dtype=np.float64)
    cv_mean = float(np.mean(arr))
    cv_std = float(np.std(arr, ddof=1)) if n > 1 else 0.0
    cv_med = float(np.median(arr))
    q25, q75 = np.percentile(arr, [25, 75])
    iqr = float(q75 - q25)

    rel_std = cv_std / max(cv_mean, 1e-12)
    rel_iqr = iqr / max(cv_med, 1e-12)

    # Max fraction of CVs falling within a narrow ±0.005 absolute band
    max_band_cnt = max(int(np.sum(np.abs(arr - c) <= 0.005)) for c in arr)
    max_band_frac = max_band_cnt / float(n)

    flagged = bool((rel_std < 0.06) or (rel_iqr < 0.06) or (n >= 8 and max_band_frac >= 0.70))
    return {
        "test": "constant_cv_anomaly",
        "n_pairs": n,
        "testable": True,
        "cv_mean": round(cv_mean, 5),
        "cv_median": round(cv_med, 5),
        "cv_std": round(cv_std, 5),
        "cv_rel_std": round(rel_std, 5),
        "cv_rel_iqr": round(rel_iqr, 5),
        "max_narrow_band_fraction": round(max_band_frac, 4),
        "flagged_l3": flagged,
        "triage_only": True,
    }


# ---------------------------------------------------------------------------
# Public Unified Statistical Audit Orchestrator
# ---------------------------------------------------------------------------


def audit_statistics(
    text: Optional[str] = None,
    grim_cases: Optional[Sequence[Dict[str, Any]]] = None,
    grimmer_cases: Optional[Sequence[Dict[str, Any]]] = None,
    debit_cases: Optional[Sequence[Dict[str, Any]]] = None,
    table1_variables: Optional[Sequence[Dict[str, Any]]] = None,
    raw_number_strings: Optional[Sequence[str]] = None,
    mean_sd_pairs: Optional[Sequence[Tuple[float, float]]] = None,
) -> Dict[str, Any]:
    """Run all applicable statistical forensic checks and emit standardized L1/L2/L3 findings."""
    findings: List[ForensicFinding] = []
    idx = 0

    def _next_id(prefix: str) -> str:
        nonlocal idx
        idx += 1
        return f"STAT-{prefix}-{idx:03d}"

    # 1. GRIM
    grim_results: List[Dict[str, Any]] = []
    for i, c in enumerate(grim_cases or []):
        r = grim_test(
            mean=c["mean"],
            n=int(c["n"]),
            dp=c.get("dp"),
            items=int(c.get("items", 1)),
        )
        r["label"] = c.get("label", f"grim_{i+1}")
        grim_results.append(r)
        if r["testable"] and not r["consistent"]:
            findings.append(
                ForensicFinding(
                    finding_id=_next_id("GRIM"),
                    tier="L2",
                    engine=ENGINE_NAME,
                    category="stat_grim_inconsistency",
                    title=f"GRIM failure ({r['label']}): mean={r['mean']} impossible for n={r['n']}",
                    summary_zh=(
                        f"GRIM 均值颗粒度检验不一致（{r['label']}）：样本量 n={r['n']}（items={r['items']}）"
                        f"的整型量表无法产生报告均值 {r['mean']}（最近可能整型总和为 {r['nearest_valid_sum']}，"
                        f"对应均值 {r['nearest_valid_mean']}）。"
                    ),
                    location={"label": r["label"]},
                    metrics=r,
                )
            )

    # 2. GRIMMER
    grimmer_results: List[Dict[str, Any]] = []
    for i, c in enumerate(grimmer_cases or []):
        r = grimmer_test(
            mean=c["mean"],
            sd=c["sd"],
            n=int(c["n"]),
            dp_mean=c.get("dp_mean"),
            dp_sd=c.get("dp_sd"),
            ddof=c.get("ddof", "both"),
        )
        r["label"] = c.get("label", f"grimmer_{i+1}")
        grimmer_results.append(r)
        if not r["consistent"]:
            findings.append(
                ForensicFinding(
                    finding_id=_next_id("GRMR"),
                    tier="L2",
                    engine=ENGINE_NAME,
                    category="stat_grimmer_inconsistency",
                    title=f"GRIMMER failure ({r['label']}): mean={r['mean']}, SD={r['sd']} impossible for n={r['n']}",
                    summary_zh=(
                        f"GRIMMER 标准差颗粒度检验不一致（{r['label']}）：在 n={r['n']}、均值 {r['mean']} "
                        f"条件下，报告标准差 SD={r['sd']} 在样本标准差（n-1）及总体标准差（n）口径下"
                        f"均无法由整型数据构成（原因：{r['reason']}）。"
                    ),
                    location={"label": r["label"]},
                    metrics=r,
                )
            )

    # 3. DEBIT
    debit_results: List[Dict[str, Any]] = []
    for i, c in enumerate(debit_cases or []):
        r = debit_test(
            mean=c["mean"],
            sd=c["sd"],
            n=int(c["n"]),
            dp_mean=c.get("dp_mean"),
            dp_sd=c.get("dp_sd"),
            ddof=c.get("ddof", "both"),
        )
        r["label"] = c.get("label", f"debit_{i+1}")
        debit_results.append(r)
        if not r["consistent"]:
            findings.append(
                ForensicFinding(
                    finding_id=_next_id("DEBT"),
                    tier="L2",
                    engine=ENGINE_NAME,
                    category="stat_debit_inconsistency",
                    title=f"DEBIT failure ({r['label']}): binary mean={r['mean']}, SD={r['sd']} (n={r['n']})",
                    summary_zh=(
                        f"DEBIT 二分类均值/标准差一致性检验失败（{r['label']}）：样本量 n={r['n']}、"
                        f"均值 {r['mean']} 的二分类变量理论 SD 应接近 {r.get('expected_sd_sample_nearest')}，"
                        f"与报告值 SD={r['sd']} 存在数学矛盾。"
                    ),
                    location={"label": r["label"]},
                    metrics=r,
                )
            )

    # 4. statcheck on text
    statcheck_results: List[Dict[str, Any]] = []
    if text:
        statcheck_results = run_statcheck(text)
        for sc in statcheck_results:
            if sc["consistent"]:
                continue
            if sc["decision_error"] and not sc["one_tailed_explains"]:
                # Gross significance flip (e.g. reported p=0.012 vs true p=0.1582)
                tier = "L1" if sc["abs_p_diff"] >= 0.05 else "L2"
                cat = "stat_statcheck_decision_error"
                one_tail_val = sc["p_one_tailed"]
                one_tail_note = f"（单尾 p = {one_tail_val:.5f}）" if one_tail_val is not None else ""
                summary_zh = (
                    f"statcheck 检测到显著性方向反转（重大决策错误）：原文报告「{sc['raw_match']}」，"
                    f"精确重算双尾 p = {sc['p_recomputed']:.5f}{one_tail_note}，"
                    f"显著性结论（α=0.05）发生根本反转（偏差 Δp = {sc['abs_p_diff']:.4f}）。"
                )
            elif sc["abs_p_diff"] >= 0.005 or sc["decision_error"]:
                tier = "L2"
                cat = "stat_statcheck_p_mismatch"
                summary_zh = (
                    f"statcheck 检测到统计量与 p 值算术不符：原文报告「{sc['raw_match']}」，"
                    f"重算双尾 p = {sc['p_recomputed']:.5f}（区间 {sc['p_recomputed_interval']}）"
                    f"{'（注：可能为单尾检验）' if sc['one_tailed_explains'] else ''}。"
                )
            else:
                continue

            findings.append(
                ForensicFinding(
                    finding_id=_next_id("SCHK"),
                    tier=tier,
                    engine=ENGINE_NAME,
                    category=cat,
                    title=f"statcheck {'GROSS DECISION ERROR' if sc['decision_error'] else 'mismatch'}: {sc['raw_match']} (true p={sc['p_recomputed']:.4f})",
                    summary_zh=summary_zh,
                    location={"raw_expression": sc["raw_match"], "context": sc["context"]},
                    metrics=sc,
                )
            )

    # 5. Carlisle-Stouffer-Fisher (CSF) Table 1
    csf_result: Optional[Dict[str, Any]] = None
    if table1_variables:
        csf_result = carlisle_stouffer_fisher_test(table1_variables)
        if csf_result.get("anomalous"):
            p_min = float(csf_result["min_combined_p"])
            n_vars = int(csf_result["n_variables"])
            tier = "L2" if (p_min < 1e-4 and n_vars >= 8) else "L3"
            dir_zh = (
                "基线各组过于一致/过度均衡（违背随机化抽样分布）"
                if csf_result["direction"] == "too_similar_overbalanced"
                else "基线各组显著失衡"
            )
            findings.append(
                ForensicFinding(
                    finding_id=_next_id("CSF"),
                    tier=tier,
                    engine=ENGINE_NAME,
                    category="stat_carlisle_table1_anomaly",
                    title=f"Carlisle-Stouffer-Fisher RCT Table 1 anomaly ({csf_result['direction']}, p={p_min:.2e})",
                    summary_zh=(
                        f"RCT 基线表（Table 1，共 {n_vars} 个连续变量）Carlisle-Stouffer-Fisher 均匀性检验提示"
                        f"「{dir_zh}」：Stouffer Z = {csf_result['stouffer_z']:.3f}（双尾 p = "
                        f"{csf_result['p_stouffer_two_sided']:.3e}），Fisher 同质性 p = "
                        f"{csf_result['p_fisher_too_similar']:.3e}，平均 p 值 = {csf_result['mean_p']:.3f}。"
                    ),
                    location={"table": "RCT_Table_1", "n_variables": n_vars},
                    metrics={k: v for k, v in csf_result.items() if k != "per_variable"},
                    evidence={"per_variable": csf_result["per_variable"]},
                    triage_only=(tier == "L3"),
                )
            )

    # 6. Terminal-digit uniformity & Constant-CV (STRICTLY L3 TRIAGE ONLY!)
    extracted_pairs = extract_mean_sd_pairs_from_text(text) if text else []
    combined_pairs: List[Tuple[float, float]] = list(mean_sd_pairs or [])
    combined_pairs.extend((m, s) for m, s, _, _ in extracted_pairs)

    combined_raw_nums: List[str] = list(raw_number_strings or [])
    for _, _, ms, ss in extracted_pairs:
        combined_raw_nums.extend([ms, ss])

    td_result = terminal_digit_uniformity_test(combined_raw_nums)
    if td_result.get("flagged_l3"):
        findings.append(
            ForensicFinding(
                finding_id=_next_id("TDIG"),
                tier="L3",
                engine=ENGINE_NAME,
                category="stat_terminal_digit_non_uniformity",
                title=f"L3 Triage: Terminal-digit non-uniformity (chi2={td_result['chi2_stat']}, p={td_result['p_value']:.2e})",
                summary_zh=(
                    f"【仅 L3 风险分诊】对 {td_result['n_numbers']} 个连续浮点观测值执行末位数字均匀性卡方检验："
                    f"χ² = {td_result['chi2_stat']:.2f}，p = {td_result['p_value']:.3e}，末位数字分布偏离均匀分布。"
                    f"注意：该指标绝不单独作为违规证据，仅用于提高原始数据人工核查优先级。"
                ),
                location={"scope": "continuous_measurements"},
                metrics=td_result,
                triage_only=True,
            )
        )

    cv_result = constant_cv_anomaly_test(combined_pairs)
    if cv_result.get("flagged_l3"):
        findings.append(
            ForensicFinding(
                finding_id=_next_id("CCV"),
                tier="L3",
                engine=ENGINE_NAME,
                category="stat_constant_cv_anomaly",
                title=f"L3 Triage: Constant-CV anomaly (median CV={cv_result['cv_median']:.4f}, rel_std={cv_result['cv_rel_std']:.4f})",
                summary_zh=(
                    f"【仅 L3 风险分诊】对 {cv_result['n_pairs']} 组均值±标准差计算变异系数（CV=SD/Mean），"
                    f"发现各组 CV 高度恒定（中位 CV = {cv_result['cv_median']:.4f}，相对离散度仅 "
                    f"{cv_result['cv_rel_std']*100:.2f}%，窄带集中率 {cv_result['max_narrow_band_fraction']*100:.1f}%）。"
                    f"提示存在固定比例生成标准差的风险，仅作 L3 优先级分诊。"
                ),
                location={"scope": "mean_sd_pairs"},
                metrics=cv_result,
                triage_only=True,
            )
        )

    findings = sort_findings(findings)
    return {
        "engine": ENGINE_NAME,
        "grim_results": grim_results,
        "grimmer_results": grimmer_results,
        "debit_results": debit_results,
        "statcheck_results": statcheck_results,
        "csf_result": csf_result,
        "terminal_digit_result": td_result,
        "constant_cv_result": cv_result,
        "summary": summarize_findings(findings),
        "findings": [f.to_dict() for f in findings],
        "_finding_objects": findings,
    }
