"""
Shared forensic finding schema and helpers for Phase 2 Vector/Excel/Stat audit engines.

Evidence Tiers (aligned with Phase 1 Fraud Taxonomy Report):
- L1: High-certainty objective technical anomaly (mathematically/physically extremely
      improbable by chance; requires visual/raw-data evidence bundle & dual human review).
- L2: Medium-high suspicion requiring raw-data verification (e.g., hidden sheets/rows,
      hardcoded formula overrides, GRIM/GRIMMER/DEBIT/statcheck arithmetic discrepancies,
      moderate residual correlations, flat segments).
- L3: Statistical triage / prioritization signal ONLY (e.g., terminal-digit non-uniformity,
      constant-CV anomaly, moderate Table 1 imbalance). Never standalone misconduct evidence.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

SCHEMA_VERSION = "1.0"
TIER_ORDER = {"L1": 0, "L2": 1, "L3": 2, "INFO": 3}


@dataclass
class ForensicFinding:
    finding_id: str
    tier: str  # "L1", "L2", "L3"
    engine: str  # "excel_forensics", "pdf_vector_spectra", "stat_forensics"
    category: str  # machine-readable subtype, e.g. "excel_tier2_offset_duplicate"
    title: str
    summary_zh: str
    location: Dict[str, Any] = field(default_factory=dict)
    metrics: Dict[str, Any] = field(default_factory=dict)
    evidence: Dict[str, Any] = field(default_factory=dict)
    evidence_plot: Optional[str] = None
    triage_only: bool = False

    def __post_init__(self) -> None:
        if self.tier not in ("L1", "L2", "L3"):
            raise ValueError(f"Invalid tier {self.tier!r}; must be L1, L2, or L3")
        if self.tier == "L3":
            self.triage_only = True

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def sort_findings(findings: List[ForensicFinding]) -> List[ForensicFinding]:
    return sorted(
        findings,
        key=lambda f: (
            TIER_ORDER.get(f.tier, 99),
            f.engine,
            f.category,
            f.finding_id,
        ),
    )


def summarize_findings(findings: List[ForensicFinding]) -> Dict[str, Any]:
    counts_by_tier = {"L1": 0, "L2": 0, "L3": 0}
    counts_by_engine: Dict[str, int] = {}
    counts_by_category: Dict[str, int] = {}
    for f in findings:
        counts_by_tier[f.tier] = counts_by_tier.get(f.tier, 0) + 1
        counts_by_engine[f.engine] = counts_by_engine.get(f.engine, 0) + 1
        counts_by_category[f.category] = counts_by_category.get(f.category, 0) + 1

    if counts_by_tier["L1"] > 0:
        overall_risk = "HIGH_L1"
    elif counts_by_tier["L2"] > 0:
        overall_risk = "MEDIUM_L2"
    elif counts_by_tier["L3"] > 0:
        overall_risk = "LOW_L3_TRIAGE"
    else:
        overall_risk = "CLEAN"

    return {
        "total_findings": len(findings),
        "counts_by_tier": counts_by_tier,
        "counts_by_engine": counts_by_engine,
        "counts_by_category": counts_by_category,
        "overall_risk_level": overall_risk,
    }


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _json_default(obj: Any) -> Any:
    if isinstance(obj, Path):
        return str(obj)
    if hasattr(obj, "item"):  # numpy scalar
        return obj.item()
    if hasattr(obj, "tolist"):  # numpy array
        return obj.tolist()
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def dump_json(data: Dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2, default=_json_default)
