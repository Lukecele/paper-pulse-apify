# 🛰️ Paper Pulse — PubMed, bioRxiv & medRxiv Clinical Literature Scraper (Apify Actor)

**Search PubMed, PMC, bioRxiv, medRxiv & Research Square via EBI Europe PMC and automatically extract sample sizes ($N$), Hazard Ratios ($HR$), Odds Ratios ($OR$), $p$-values, $95\%$ CIs, and biomarkers — powered by [`paper-pulse`](https://github.com/Lukecele/paper-pulse).**

## Input Options
- **`query`** — free-text or boolean Europe PMC / PubMed query (e.g. `osimertinib resistance`, `("liquid biopsy" OR ctDNA) AND MRD`).
- **`preset`** — optional curated queries (`egfr-resistance`, `ctdna-mrd`, `spatial-immunology`, `tau-glymphatics`).
- **`days`** — recency filter (e.g. `7` or `30` days; `0` = all dates).
- **`source`** — `all`, `preprints` (`bioRxiv`/`medRxiv`/`Research Square`), or `peer-reviewed` (`PubMed`/`PMC`).
- **`limit`** — `1–100` papers per run.
- **`includeAbstract`** & **`includeBibtex`** — toggle cleaned abstract and ready-to-use BibTeX export.

## Output (1 dataset row per article/preprint)
- `title`, `authors`, `journal`, `year`, `doi`, `pmid`, `url`, `is_preprint`, `source`
- `metrics`: `{ sample_sizes, hazard_ratios, odds_ratios, p_values, confidence_intervals, genes_and_targets }`
- `has_metrics`: boolean flag to filter quantitative/clinical studies instantly
- `abstract` & `bibtex`

## Links
- **Upstream Open-Source CLI:** https://github.com/Lukecele/paper-pulse
- **Verify citations with CiteGuard:** https://lucacelebrano.me/citeguard/
- **Author:** Luca Celebrano (`luca.celebrano1@gmail.com`) · MIT License
