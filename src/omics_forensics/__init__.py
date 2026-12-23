"""High-Throughput Sequencing & Multi-Omics Forensics Toolkit (Phase 2).

Canonical source package for automated paper data integrity auditing across:
- Public omics repository accession & metadata auditing (GEO/SRA/ENA/PRIDE/GSA/MTBLS)
- FASTQ header instrument fingerprinting, Read ID overlap, & sourmash MinHash deduplication
- Alignment-free human genotype verification via NGSCheckMate (R1)
- Expression & proteomics matrix forensics (non-integer counts, duplicate/shifted columns,
  biological sex verification, and TCGA cohort size sanity checks)
- Unified JSON + Chinese HTML forensics report orchestration
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List

__version__ = "1.0.0"

SEVERITY_ORDER = {"L1": 0, "L2": 1, "L3": 2, "INFO": 3}

SEVERITY_LABELS_ZH = {
    "L1": "L1 高确定性客观异常",
    "L2": "L2 中高度可疑（需核原始数据）",
    "L3": "L3 风险预警信号",
    "INFO": "INFO 信息记录",
}


@dataclass
class ForensicFinding:
    """Standardized finding structure shared across all omics forensics modules."""

    module: str
    severity: str  # "L1", "L2", "L3", "INFO"
    code: str
    title_zh: str
    detail_zh: str
    evidence: Dict[str, Any] = field(default_factory=dict)
    finding_id: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sort_findings(findings: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return sorted(
        findings,
        key=lambda f: (
            SEVERITY_ORDER.get(f.get("severity", "INFO"), 99),
            f.get("module", ""),
            f.get("code", ""),
        ),
    )
