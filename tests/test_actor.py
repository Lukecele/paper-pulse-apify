"""Tests for Paper Pulse Apify Actor."""

from __future__ import annotations

from unittest.mock import patch

import pytest

from paper_pulse.models import ExtractedMetrics, Paper
from paper_pulse_apify.core import run_search


def test_run_search_returns_enriched_metrics_and_bibtex() -> None:
    fake_paper = Paper(
        title="Osimertinib Resistance Mechanisms in NSCLC",
        authors="Smith J, Doe A",
        journal="Nature Medicine",
        year="2026",
        doi="10.1038/s41591-026-00001-1",
        pmid="40000001",
        url="https://doi.org/10.1038/s41591-026-00001-1",
        abstract="In N=240 patients, HR=0.52 (95% CI 0.35-0.78, p=0.001).",
        is_preprint=False,
        source="PubMed",
        metrics=ExtractedMetrics(
            sample_sizes=["N=240"],
            hazard_ratios=["HR=0.52"],
            p_values=["p=0.001"],
            genes_and_targets=["EGFR"],
        ),
    )
    with patch("paper_pulse_apify.core.search_literature", return_value=[fake_paper]):
        rows = run_search({"query": "osimertinib", "days": 30, "limit": 5})
    assert len(rows) == 1
    assert rows[0]["has_metrics"] is True
    assert rows[0]["metrics"]["hazard_ratios"] == ["HR=0.52"]
    assert rows[0]["abstract"].startswith("In N=240")
    assert "@article{smith2026osimertinib" in rows[0]["bibtex"]


def test_run_search_uses_preset_when_query_empty() -> None:
    with patch("paper_pulse_apify.core.search_literature", return_value=[]) as mock_fn:
        rows = run_search({"query": "", "preset": "egfr-resistance", "source": "preprints"})
    assert rows == []
    assert mock_fn.call_args.kwargs["preprints_only"] is True
    assert "osimertinib" in mock_fn.call_args.kwargs["query"]


def test_run_search_requires_query_or_preset() -> None:
    with pytest.raises(ValueError):
        run_search({"query": "", "preset": "none"})


def test_preset_takes_priority_over_default_prefill_query() -> None:
    with patch("paper_pulse_apify.core.search_literature", return_value=[]) as mock_fn:
        run_search({"query": "osimertinib resistance", "preset": "tau-glymphatics"})
    assert "glymphatic" in mock_fn.call_args.kwargs["query"].lower()


def test_bibtex_escapes_percent_and_ampersand() -> None:
    fake_paper = Paper(
        title="95% Response in EGFR & MET NSCLC",
        authors="Smith J",
        journal="Cancer & Therapy",
        year="2026",
        doi="10.1000/test",
        url="https://doi.org/10.1000/test",
    )
    with patch("paper_pulse_apify.core.search_literature", return_value=[fake_paper]):
        rows = run_search({"query": "egfr", "limit": 1})
    bib = rows[0]["bibtex"]
    assert r"95\% Response in EGFR \& MET NSCLC" in bib
    assert r"Cancer \& Therapy" in bib
