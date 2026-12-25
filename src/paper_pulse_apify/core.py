"""Core runner wrapping Lukecele/paper-pulse for Apify Store."""

from __future__ import annotations

import re
from typing import Any

from paper_pulse.clients import search_literature
from paper_pulse.models import Paper
from paper_pulse.presets import RESEARCH_PRESETS


def _escape_bibtex(value: str) -> str:
    """Escape LaTeX/BibTeX special characters in metadata text fields."""
    text = str(value or "")
    text = re.sub(r"(?<!\\)&", r"\\&", text)
    text = re.sub(r"(?<!\\)%", r"\\%", text)
    return text


def _to_bibtex(paper: Paper) -> str:
    first_author = (paper.authors.split(",")[0].strip() if paper.authors else "unknown")
    surname = first_author.split()[0] if first_author.split() else "ref"
    slug = re.sub(r"[^a-z0-9]+", "", surname.lower()) or "ref"
    year = re.sub(r"[^0-9]", "", str(paper.year or ""))[:4] or "2026"
    first_word = re.sub(r"[^a-z0-9]+", "", (paper.title.split(" ")[0] if paper.title else "paper").lower()) or "paper"
    cite_key = f"{slug}{year}{first_word}"
    entry_type = "misc" if paper.is_preprint else "article"
    fields = [
        f"  author = {{{_escape_bibtex(paper.authors)}}}",
        f"  title = {{{_escape_bibtex(paper.title)}}}",
        f"  year = {{{year}}}",
    ]
    if paper.is_preprint:
        fields.append(f"  howpublished = {{{_escape_bibtex(paper.journal)}}}")
    else:
        fields.append(f"  journal = {{{_escape_bibtex(paper.journal)}}}")
    if paper.doi:
        fields.append(f"  doi = {{{paper.doi}}}")
    if paper.url:
        fields.append(f"  url = {{{paper.url}}}")
    return f"@{entry_type}{{{cite_key},\n" + ",\n".join(fields) + "\n}"


def run_search(actor_input: dict[str, Any]) -> list[dict[str, Any]]:
    raw_query = str(actor_input.get("query") or "").strip()
    preset = str(actor_input.get("preset") or "none").strip()
    if preset and preset != "none":
        if preset in RESEARCH_PRESETS:
            raw_query = RESEARCH_PRESETS[preset]["query"]
        else:
            raise ValueError(f"Unknown preset '{preset}'. Choose 'none' or a supported preset.")
    elif not raw_query:
        raise ValueError("Provide either a 'query' or a valid 'preset'.")

    days_raw = actor_input.get("days")
    days: int | None = int(days_raw) if days_raw not in (None, "", 0, "0") else None
    source = str(actor_input.get("source") or "all").strip().lower()
    limit = max(1, min(int(actor_input.get("limit") or 20), 100))
    include_abstract = bool(actor_input.get("includeAbstract", True))
    include_bibtex = bool(actor_input.get("includeBibtex", True))

    papers = search_literature(
        query=raw_query,
        days=days,
        preprints_only=(source == "preprints"),
        peer_reviewed_only=(source == "peer-reviewed"),
        limit=limit,
    )

    rows: list[dict[str, Any]] = []
    for p in papers:
        item = p.to_dict()
        item["has_metrics"] = bool(p.metrics.has_metrics)
        item["abstract"] = p.abstract if include_abstract else None
        item["bibtex"] = _to_bibtex(p) if include_bibtex else None
        rows.append(item)
    return rows
