"""Text, Citation, Retraction Watch DB, and Papermill Radar Toolkit (Phase 2).

Modules:
- retraction_db: Local Crossref Retraction Watch SQLite indexer & batch lookup engine.
- citation_verifier: PDF/JATS reference extractor and Crossref/DataCite/OpenAlex/PubMed verifier.
- tortured_ai_scanner: PPS tortured-phrase Aho-Corasick scanner + hard LLM prompt-leakage detector.
- author_profiler: OpenAlex strict author disambiguation & objective triage risk profiler.
- audit_text_citation: Unified CLI orchestrating all modules.
"""

__version__ = "1.0.0"
