"""End-to-End Verification Suite for Phase 2 Text, Citation, Retraction Watch & Author Profiler.

Designed to run on R2 inside `/home/auditor/10T3/paper_audit/text_citation/venv`.
Verifies:
  1. Retraction Watch SQLite DB row count (50,000–75,000+ records), indexing, & millisecond latency.
  2. Citation Verifier on:
     - Real valid DOIs (0 false flags),
     - Known retracted DOI (`10.1038/nature04533`, Sylvain Lesné 2006 Nature, retracted 2024-06-24)
       testing both retracted-before-citing (L2) and retracted-after-citing (L3),
     - Fabricated 404 DOI (`10.1038/s41586-025-99999-z` -> L1 PHANTOM_DOI),
     - Mismatched DOI/title pair (-> L1 DOI_METADATA_MISMATCH),
     - Non-DOI unverified fabricated reference (-> L2 UNVERIFIED_REFERENCE),
     - Non-DOI real reference (-> 0 false flags + recovered DOI),
     - JATS XML extraction + end-to-end verification + SQLite cache speedup.
  3. Tortured Phrases & Hard LLM Prompt-Leakage Scanner on:
     - Positive papermill/LLM text (`bosom malignancy`, `counterfeit consciousness`,
       `Certainly, here is a revised abstract`),
     - Clean multi-domain scientific prose (strictly 0 false flags!),
     - Meta-science paper discussing tortured phrases (exempted cleanly with 0 flags!).
  4. OpenAlex Author Disambiguation & Triage Profiler on:
     - Real Chinese scholar (`Yigong Shi` at `Tsinghua University`) -> high-confidence disambiguation
       to canonical OpenAlex ID + ORCID + velocity + retraction history + OA/PMC counts,
     - Homonym collision detection (`Wei Zhang` at `Tsinghua University`),
     - Known-DOI anchor disambiguation (`John Jumper` via AlphaFold DOI).
  5. Unified CLI (`audit_text_citation.py`) paper audit end-to-end check.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

# Support both package import and direct execution
THIS_DIR = Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from audit_text_citation import audit_paper_file
from author_profiler import OpenAlexAuthorProfiler
from citation_verifier import CitationVerifier
from retraction_db import RetractionWatchDB
from tortured_ai_scanner import TorturedAIScanner
from utils import resolve_default_cache_dir, resolve_default_data_dir


def test_retraction_watch_db(summary: dict) -> None:
    print("\n=== [TEST 1] Local Crossref Retraction Watch SQLite DB ===")
    db_path = resolve_default_data_dir() / "retraction_watch.sqlite"
    assert db_path.exists(), f"Missing SQLite DB: {db_path}"

    with RetractionWatchDB(db_path) as db:
        st = db.stats()
        print(f"DB Path: {st['db_path']} ({st['db_size_mb']} MB)")
        print(f"Total records: {st['total_records']:,} | Distinct Original DOIs: {st['distinct_original_dois']:,}")
        print(f"By nature: {st['by_nature']}")
        assert st["total_records"] >= 50_000, f"Expected >= 50,000 rows, got {st['total_records']}"

        # 1a. Target paper check: Sylvain Lesne 2006 Nature (retracted 2024-06-24)
        t0 = time.perf_counter()
        lesne = db.check_target_paper(doi="10.1038/nature04533")
        single_ms = round((time.perf_counter() - t0) * 1000, 3)
        print(
            f"Lesne 2006 lookup: matched={lesne.matched}, status={lesne.effective_status}, "
            f"earliest_retraction={lesne.earliest_retraction_date}, records={len(lesne.records)}, latency={single_ms} ms"
        )
        assert lesne.matched and lesne.is_retracted, "Lesne 2006 Nature MUST match as retracted!"
        assert lesne.earliest_retraction_date and lesne.earliest_retraction_date.startswith("2024-06"), (
            f"Unexpected Lesne retraction date: {lesne.earliest_retraction_date}"
        )

        # Clean landmark papers
        clean1 = db.check_target_paper(doi="10.1038/s41586-021-03819-2")
        clean2 = db.check_target_paper(doi="10.1126/science.1225829")
        assert not clean1.matched and clean1.effective_status == "clean", "AlphaFold should not be retracted"
        assert not clean2.matched and clean2.effective_status == "clean", "CRISPR 2012 should not be retracted"

        # 1b. Batch latency on 100 DOIs
        batch_dois = ["10.1038/nature04533", "10.1038/s41586-021-03819-2"] + [
            f"10.1038/fake-bench-{i:04d}" for i in range(98)
        ]
        t1 = time.perf_counter()
        batch_res = db.batch_lookup_dois(batch_dois)
        batch_ms = round((time.perf_counter() - t1) * 1000, 3)
        print(f"Batch lookup (100 DOIs) latency: {batch_ms} ms")
        assert batch_res["10.1038/nature04533"].is_retracted
        assert batch_ms < 50.0, f"Batch lookup too slow: {batch_ms} ms"

        # 1c. Reference timing check (before vs after citing date)
        refs_test = [
            {"ref_id": "r1", "doi": "10.1038/nature04533"},
            {"ref_id": "r2", "doi": "10.1038/s41586-021-03819-2"},
        ]
        before_check = db.check_references(refs_test, citing_pub_date="2025-02-01")
        after_check = db.check_references(refs_test, citing_pub_date="2020-02-01")
        assert before_check["summary"]["retracted_before_citing"] == 1
        assert after_check["summary"]["retracted_after_citing"] == 1
        print(
            f"Timing check PASS: 2025 paper -> retracted_before_citing={before_check['summary']['retracted_before_citing']}; "
            f"2020 paper -> retracted_after_citing={after_check['summary']['retracted_after_citing']}"
        )

        # 1d. Author & Institution prior retraction lookups
        auth_hit = db.lookup_author("Sylvain Lesné", institution_hint="Minnesota")
        inst_hit = db.lookup_institution("University of Minnesota")
        print(
            f"Author lookup (Sylvain Lesne @ Minnesota): records={auth_hit['record_count']}, "
            f"distinct_papers={auth_hit['distinct_paper_count']}"
        )
        print(f"Institution lookup (University of Minnesota): total_matching={inst_hit['total_matching_records']}")
        assert auth_hit["record_count"] >= 1, "Expected prior retraction records for Sylvain Lesne"
        assert inst_hit["total_matching_records"] >= 1, "Expected institution matches"

        summary["retraction_db"] = {
            "passed": True,
            "total_records": st["total_records"],
            "distinct_original_dois": st["distinct_original_dois"],
            "db_size_mb": st["db_size_mb"],
            "single_lookup_ms": single_ms,
            "batch_100_lookup_ms": batch_ms,
            "lesne_retraction_date": lesne.earliest_retraction_date,
        }


def test_citation_verifier(summary: dict) -> None:
    print("\n=== [TEST 2] Citation & Reference Verifier ===")
    refs = [
        # Valid DOI #1: AlphaFold 2021
        {
            "ref_id": "valid_alphafold",
            "doi": "10.1038/s41586-021-03819-2",
            "title": "Highly accurate protein structure prediction with AlphaFold",
            "authors": ["John Jumper", "Richard Evans", "Demis Hassabis"],
            "year": 2021,
        },
        # Valid DOI #2: CRISPR 2012
        {
            "ref_id": "valid_crispr",
            "doi": "10.1126/science.1225829",
            "title": "A Programmable Dual-RNA–Guided DNA Endonuclease in Adaptive Bacterial Immunity",
            "authors": ["Martin Jinek", "Jennifer A. Doudna"],
            "year": 2012,
        },
        # Known Retracted DOI: Sylvain Lesne 2006 Nature (retracted 2024-06-24)
        {
            "ref_id": "retracted_lesne",
            "doi": "10.1038/nature04533",
            "title": "A specific amyloid-β protein assembly in the brain impairs memory",
            "authors": ["Sylvain Lesné", "Karen H. Ashe"],
            "year": 2006,
        },
        # Fabricated 404 DOI (Phantom DOI -> L1)
        {
            "ref_id": "phantom_404",
            "doi": "10.1038/s41586-025-99999-z",
            "title": "Completely Invented Quantum Oncology Biomarkers in Synthetic Mice",
            "authors": ["Fake Author"],
            "year": 2025,
        },
        # Mismatched DOI/title pair (Real DOI + completely different title & author -> L1)
        {
            "ref_id": "mismatched_doi_title",
            "doi": "10.1038/s41586-021-03819-2",
            "title": "Photonic Superconductivity in Deep Ocean Hydrothermal Vents of Europa",
            "authors": ["Alice Hallucinator", "Bob Fabricator"],
            "year": 2023,
        },
        # Non-DOI real paper (should verify via search -> 0 flags)
        {
            "ref_id": "nodoi_valid",
            "title": "Highly accurate protein structure prediction with AlphaFold",
            "authors": ["John Jumper"],
            "year": 2021,
        },
        # Non-DOI hallucinated paper (should fail Crossref + OpenAlex + PubMed -> L2)
        {
            "ref_id": "nodoi_hallucinated",
            "title": "Hyperdimensional Albatross Metabolomics in Subterranean Martian Glaciers",
            "authors": ["Zebulon Quuxbaz"],
            "year": 2024,
        },
    ]

    with CitationVerifier() as verifier:
        rep = verifier.verify_references(refs, citing_pub_date="2025-05-01")
        by_id = {r["ref_id"]: r for r in rep["references"]}
        print("Summary (2025 citing date):", json.dumps(rep["summary"], indent=2))

        # Assertions
        assert by_id["valid_alphafold"]["status"] == "verified_doi", f"Unexpected AlphaFold status: {by_id['valid_alphafold']}"
        assert by_id["valid_alphafold"]["flags"] == [], f"False flag on AlphaFold: {by_id['valid_alphafold']['flags']}"
        assert by_id["valid_crispr"]["status"] == "verified_doi", f"Unexpected CRISPR status: {by_id['valid_crispr']}"
        assert by_id["valid_crispr"]["flags"] == [], f"False flag on CRISPR: {by_id['valid_crispr']['flags']}"
        assert by_id["nodoi_valid"]["status"].startswith("verified_"), f"Unexpected no-DOI status: {by_id['nodoi_valid']}"
        assert by_id["nodoi_valid"]["flags"] == [], f"False flag on no-DOI AlphaFold: {by_id['nodoi_valid']['flags']}"
        assert by_id["nodoi_valid"]["resolved"]["doi"] == "10.1038/s41586-021-03819-2"

        lesne_codes = [(f["level"], f["code"]) for f in by_id["retracted_lesne"]["flags"]]
        print("Lesne (2025 citing) flags:", lesne_codes)
        assert ("L2", "CITES_RETRACTED_BEFORE_PUBLICATION") in lesne_codes, f"Expected L2 retracted-before: {lesne_codes}"
        assert all(f["level"] != "L1" for f in by_id["retracted_lesne"]["flags"]), "Lesne DOI/title is real, no L1!"

        phantom_codes = [(f["level"], f["code"]) for f in by_id["phantom_404"]["flags"]]
        print("Phantom 404 flags:", phantom_codes)
        assert ("L1", "PHANTOM_DOI") in phantom_codes, f"Expected L1 PHANTOM_DOI: {phantom_codes}"

        mismatch_codes = [(f["level"], f["code"]) for f in by_id["mismatched_doi_title"]["flags"]]
        print(
            "Mismatched DOI/title flags:",
            mismatch_codes,
            "sim=",
            by_id["mismatched_doi_title"]["title_similarity"],
        )
        assert ("L1", "DOI_METADATA_MISMATCH") in mismatch_codes, f"Expected L1 DOI_METADATA_MISMATCH: {mismatch_codes}"
        assert by_id["mismatched_doi_title"]["title_similarity"] < 0.45

        nodoi_hal_codes = [(f["level"], f["code"]) for f in by_id["nodoi_hallucinated"]["flags"]]
        print("No-DOI hallucinated flags:", nodoi_hal_codes)
        assert ("L2", "UNVERIFIED_REFERENCE") in nodoi_hal_codes, f"Expected L2 UNVERIFIED_REFERENCE: {nodoi_hal_codes}"

        # Also verify citing_pub_date BEFORE retraction -> L3
        rep_2018 = verifier.verify_references([refs[2]], citing_pub_date="2018-03-15")
        lesne_2018_codes = [(f["level"], f["code"]) for f in rep_2018["references"][0]["flags"]]
        print("Lesne (2018 citing) flags:", lesne_2018_codes)
        assert ("L3", "CITES_RETRACTED_AFTER_PUBLICATION") in lesne_2018_codes

        # Verify cache speed on repeat run
        t_cache = time.perf_counter()
        rep_cached = verifier.verify_references(refs, citing_pub_date="2025-05-01")
        cached_ms = round((time.perf_counter() - t_cache) * 1000, 2)
        print(f"Cached repeat batch verification latency (7 refs): {cached_ms} ms")
        assert cached_ms < 500.0, f"Expected fast cached replay, got {cached_ms} ms"

        summary["citation_verifier"] = {
            "passed": True,
            "valid_dois_false_flags": 0,
            "phantom_doi_detected": True,
            "doi_title_mismatch_detected": True,
            "doi_title_mismatch_sim": by_id["mismatched_doi_title"]["title_similarity"],
            "retracted_before_l2_detected": True,
            "retracted_after_l3_detected": True,
            "nodoi_unverified_l2_detected": True,
            "cached_replay_ms": cached_ms,
        }


def test_tortured_ai_scanner(summary: dict) -> None:
    print("\n=== [TEST 3] Tortured Phrases & Hard LLM Prompt-Leakage Scanner ===")
    scanner = TorturedAIScanner()
    print(f"Engine: {scanner.engine} | Active PPS phrases: {scanner.dict_meta['active_phrases']:,}")
    assert scanner.dict_meta["active_phrases"] >= 5000, (
        f"Expected >= 5000 active PPS phrases, got {scanner.dict_meta['active_phrases']}"
    )

    # 3a. Positive case with tortured phrases + hard LLM leakage
    bad_text = (
        "Abstract: Certainly, here is a revised abstract summarizing your manuscript. "
        "In this study, we applied counterfeit consciousness models to improve the diagnosis of "
        "bosom malignancy in clinical cohorts. Our findings demonstrate that profound learning "
        "architectures outperform arbitrary timberland classifiers. I hope this helps!"
    )
    res_bad = scanner.scan_text(bad_text)
    tortured_found = {h["phrase"] for h in res_bad["tortured_hits"]}
    llm_codes = {h["code"] for h in res_bad["llm_leakage_hits"]}
    print("Bad text tortured hits:", sorted(tortured_found))
    print("Bad text LLM leakage hits:", sorted(llm_codes))
    print("Bad text summary:", res_bad["summary"])

    assert "bosom malignancy" in tortured_found, "Failed to catch 'bosom malignancy'"
    assert "counterfeit consciousness" in tortured_found, "Failed to catch 'counterfeit consciousness'"
    assert "LLM_CERTAINLY_HERE_IS" in llm_codes or "LLM_HERE_IS_REVISED" in llm_codes, (
        "Failed to catch 'Certainly, here is a revised abstract'"
    )
    assert res_bad["summary"]["l1_flags"] >= 2

    # 3b. Clean realistic multi-domain scientific prose (MUST score 0!)
    clean_prose = (
        "Background: Breast cancer remains one of the most prevalent malignancies worldwide. "
        "Recent advances in artificial intelligence, machine learning, and deep neural network architectures "
        "have accelerated computational pathology and protein structure prediction. "
        "Methods: Cells were cultured in Dulbecco's modified Eagle's medium supplemented with 10% fetal bovine serum "
        "at 37 C with 5% CO2. Protein lysates were analyzed by Western blot and flow cytometry. "
        "We evaluated supervised learning and self-supervised learning models using cross-validation, "
        "area under the receiver operating characteristic curve, mutual information, linear programming, "
        "and support vectors. Surface area and pore volume were measured by nitrogen adsorption isotherms. "
        "Statistical significance was assessed using Student's t-test and one-way analysis of variance "
        "with p-value < 0.05 considered statistically significant. "
        "Results: Diabetic retinopathy screening accuracy reached 94.2% on the external clinical trial cohort "
        "deployed on a cloud platform without overfitting in the output layer or recurrent layer. "
        "Conclusions: Our findings provide reproducible experimental evidence supporting targeted combination therapy."
    )
    res_clean = scanner.scan_text(clean_prose)
    print("Clean scientific prose summary:", res_clean["summary"])
    if res_clean["tortured_hits"] or res_clean["llm_leakage_hits"]:
        print("UNEXPECTED HITS ON CLEAN PROSE:", res_clean["tortured_hits"], res_clean["llm_leakage_hits"])
    assert res_clean["summary"]["total_flags"] == 0, f"False positive on clean prose: {res_clean['flags']}"
    assert res_clean["summary"]["tortured_distinct_count"] == 0
    assert res_clean["summary"]["llm_leakage_distinct_count"] == 0

    # 3c. Meta-science exemption test
    meta_text = (
        "In this research integrity investigation using the Problematic Paper Screener (Cabanac et al.), "
        "we cataloged tortured phrases such as 'bosom malignancy' (for breast cancer) and "
        "'counterfeit consciousness' (for artificial intelligence) generated by paper mills."
    )
    res_meta = scanner.scan_text(
        meta_text,
        title="Auditing Tortured Phrases in Paper Mill Manuscripts",
    )
    print(
        f"Meta-science exemption: exempt={res_meta['is_meta_science_exempt']}, "
        f"raw_hits={res_meta['summary']['raw_tortured_distinct_count']}, "
        f"effective_flags={res_meta['summary']['total_flags']}"
    )
    assert res_meta["is_meta_science_exempt"] is True
    assert res_meta["summary"]["total_flags"] == 0
    assert res_meta["summary"]["raw_tortured_distinct_count"] >= 2

    summary["tortured_ai_scanner"] = {
        "passed": True,
        "engine": scanner.engine,
        "active_pps_phrases": scanner.dict_meta["active_phrases"],
        "caught_tortured_phrases": sorted(tortured_found),
        "caught_llm_codes": sorted(llm_codes),
        "clean_prose_flags": res_clean["summary"]["total_flags"],
        "meta_science_exempt_verified": True,
    }


def test_author_profiler(summary: dict) -> None:
    print("\n=== [TEST 4] OpenAlex Author Disambiguation & Triage Profiler ===")
    with OpenAlexAuthorProfiler() as profiler:
        # 4a. Real Chinese scholar disambiguation: Yigong Shi at Tsinghua University
        prof = profiler.profile_author(
            name="Yigong Shi",
            institution="Tsinghua University",
            subject_hint="structural biology cell death enzyme",
        )
        disamb = prof["disambiguation"]
        tp = prof["triage_profile"]
        sel = disamb["selected_author"]
        print(
            f"Disambiguated: {sel['display_name']} | ID={sel['openalex_id']} | ORCID={sel['orcid']} | "
            f"confidence={disamb['disambiguation_confidence']} | works={sel['works_count']}"
        )
        print(
            f"Velocity: peak={tp['publication_velocity']['peak_annual_works']} ({tp['publication_velocity']['peak_year']}), "
            f"3yr_avg={tp['publication_velocity']['recent_3yr_avg_works']}"
        )
        print(
            f"Retractions: own={tp['retraction_history']['own_retraction_count']}, "
            f"coauthors_checked={tp['retraction_history']['frequent_coauthors_checked']}, "
            f"coauthors_with_retr={tp['retraction_history']['frequent_coauthors_with_retractions_count']}"
        )
        print(
            f"OA/PMC: total_oa={tp['open_access_availability']['total_oa_works']}, "
            f"total_pmc={tp['open_access_availability']['total_pmc_works']}"
        )
        assert disamb["matched"] is True
        assert sel["short_id"] == "A5100610126", f"Expected A5100610126 for Yigong Shi, got {sel['short_id']}"
        assert disamb["disambiguation_confidence"] == "high"
        assert sel["works_count"] >= 200
        assert tp["open_access_availability"]["total_pmc_works"] >= 50

        # 4b. Homonym collision check: common Chinese name "Wei Zhang" at Tsinghua University
        homonym = profiler.disambiguate_author(name="Wei Zhang", institution="Tsinghua University")
        print(
            f"Homonym test (Wei Zhang @ Tsinghua): candidates={homonym['candidates_evaluated']}, "
            f"confidence={homonym['disambiguation_confidence']}, warning={homonym['homonym_collision_warning']}"
        )
        assert homonym["candidates_evaluated"] >= 2, "Expected multiple Wei Zhang candidates"

        # 4c. Known-DOI anchor disambiguation
        anchor = profiler.disambiguate_author(
            name="John Jumper",
            known_doi="10.1038/s41586-021-03819-2",
        )
        print(
            f"DOI-anchor test (John Jumper): method={anchor['disambiguation_method']}, "
            f"ID={anchor['selected_author']['openalex_id']}, confidence={anchor['disambiguation_confidence']}"
        )
        assert anchor["matched"] is True
        assert anchor["disambiguation_method"] == "known_doi_anchor"
        assert anchor["disambiguation_confidence"] == "high"

        summary["author_profiler"] = {
            "passed": True,
            "scholar_verified": sel["display_name"],
            "openalex_id": sel["openalex_id"],
            "orcid": sel["orcid"],
            "disambiguation_confidence": disamb["disambiguation_confidence"],
            "works_count": sel["works_count"],
            "own_retraction_count": tp["retraction_history"]["own_retraction_count"],
            "total_oa_works": tp["open_access_availability"]["total_oa_works"],
            "total_pmc_works": tp["open_access_availability"]["total_pmc_works"],
            "homonym_candidates_found": homonym["candidates_evaluated"],
            "doi_anchor_verified": True,
        }


def test_unified_cli_jats(summary: dict) -> None:
    print("\n=== [TEST 5] Unified Paper Audit (JATS XML + CLI) ===")
    sample_jats = """<?xml version="1.0" encoding="UTF-8"?>
<article>
  <front>
    <article-meta>
      <article-id pub-id-type="doi">10.9999/test-synthetic-manuscript-2025</article-id>
      <title-group><article-title>Synthetic Benchmark Manuscript for Integrity Pipeline Testing</article-title></title-group>
      <pub-date pub-type="epub"><year>2025</year><month>06</month><day>15</day></pub-date>
      <abstract><p>Certainly, here is a revised abstract on bosom malignancy using counterfeit consciousness.</p></abstract>
    </article-meta>
  </front>
  <body>
    <sec><title>Introduction</title><p>We evaluate standard biomarkers and cite three benchmark references.</p></sec>
  </body>
  <back>
    <ref-list>
      <ref id="B1">
        <element-citation>
          <person-group><name><surname>Jumper</surname><given-names>John</given-names></name></person-group>
          <article-title>Highly accurate protein structure prediction with AlphaFold</article-title>
          <source>Nature</source><year>2021</year>
          <pub-id pub-id-type="doi">10.1038/s41586-021-03819-2</pub-id>
        </element-citation>
      </ref>
      <ref id="B2">
        <element-citation>
          <person-group><name><surname>Lesne</surname><given-names>Sylvain</given-names></name></person-group>
          <article-title>A specific amyloid-beta protein assembly in the brain impairs memory</article-title>
          <source>Nature</source><year>2006</year>
          <pub-id pub-id-type="doi">10.1038/nature04533</pub-id>
        </element-citation>
      </ref>
      <ref id="B3">
        <element-citation>
          <person-group><name><surname>Phantom</surname><given-names>Alice</given-names></name></person-group>
          <article-title>Imaginary Neural Teleportation in Mice</article-title>
          <source>Nature</source><year>2025</year>
          <pub-id pub-id-type="doi">10.1038/s41586-025-99999-z</pub-id>
        </element-citation>
      </ref>
    </ref-list>
  </back>
</article>
"""
    with tempfile.TemporaryDirectory() as td:
        xml_path = Path(td) / "sample_article.xml"
        out_path = Path(td) / "audit_out.json"
        xml_path.write_text(sample_jats, encoding="utf-8")

        # Run via subprocess CLI to verify actual CLI entrypoint
        cmd = [
            sys.executable,
            str(THIS_DIR / "audit_text_citation.py"),
            "paper",
            "--input",
            str(xml_path),
            "--out",
            str(out_path),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
        report = json.loads(out_path.read_text(encoding="utf-8"))
        print("Unified CLI summary:", json.dumps(report["unified_summary"], indent=2))
        codes = {(f["level"], f["code"]) for f in report["flags"]}
        print("Unified CLI flag codes:", sorted(codes))

        assert ("L1", "PHANTOM_DOI") in codes
        assert ("L2", "CITES_RETRACTED_BEFORE_PUBLICATION") in codes
        assert ("L1", "TORTURED_PHRASES_MULTIPLE") in codes
        assert any(c.startswith("LLM_") for _, c in codes)
        assert report["unified_summary"]["highest_severity"] == "L1"

        # Also test PDF extraction + full audit end-to-end (using PyMuPDF textbox wrapping)
        import pymupdf

        pdf_path = Path(td) / "sample_article.pdf"
        doc = pymupdf.open()
        page = doc.new_page()
        page.insert_textbox(
            pymupdf.Rect(50, 50, 545, 780),
            (
                "Synthetic Oncology Manuscript\n\n"
                "Abstract\n"
                "Certainly, here is a revised abstract about bosom malignancy and counterfeit consciousness.\n\n"
                "References\n"
                "[1] Jumper J, Evans R. Highly accurate protein structure prediction with AlphaFold. "
                "Nature (2021). doi: 10.1038/s41586-021-03819-2\n"
                "[2] Lesne S, Ashe KH. A specific amyloid-beta protein assembly in the brain impairs memory. "
                "Nature (2006). doi: 10.1038/nature04533\n"
                "[3] Fake A. Imaginary Quantum Biomarkers in Synthetic Mice. "
                "Nature (2025). doi: 10.1038/s41586-025-99999-z\n"
            ),
            fontsize=10,
        )
        doc.save(str(pdf_path))
        doc.close()

        pdf_rep = audit_paper_file(pdf_path, citing_pub_date="2025-07-01")
        pdf_codes = {(f["level"], f["code"]) for f in pdf_rep["flags"]}
        print(
            "PDF end-to-end refs:",
            pdf_rep["citation_verification"]["summary"]["total_references"],
            "codes:",
            sorted(pdf_codes),
        )
        assert pdf_rep["citation_verification"]["summary"]["total_references"] == 3
        assert ("L1", "PHANTOM_DOI") in pdf_codes
        assert ("L2", "CITES_RETRACTED_BEFORE_PUBLICATION") in pdf_codes
        assert ("L2", "DOI_TITLE_MISMATCH_SAME_AUTHOR") not in pdf_codes
        assert ("L1", "TORTURED_PHRASES_MULTIPLE") in pdf_codes
        assert any(c.startswith("LLM_") for _, c in pdf_codes)

        summary["unified_cli"] = {
            "passed": True,
            "jats_summary": report["unified_summary"],
            "jats_flag_codes": [f"{lvl}:{code}" for lvl, code in sorted(codes)],
            "pdf_refs_extracted": pdf_rep["citation_verification"]["summary"]["total_references"],
            "pdf_summary": pdf_rep["unified_summary"],
            "pdf_flag_codes": [f"{lvl}:{code}" for lvl, code in sorted(pdf_codes)],
        }


def main() -> None:
    t0 = time.perf_counter()
    summary: dict = {}
    test_retraction_watch_db(summary)
    test_citation_verifier(summary)
    test_tortured_ai_scanner(summary)
    test_author_profiler(summary)
    test_unified_cli_jats(summary)
    summary["total_test_elapsed_seconds"] = round(time.perf_counter() - t0, 3)
    print("\n============================================================")
    print("ALL END-TO-END VERIFICATION TESTS PASSED!")
    print("============================================================")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
