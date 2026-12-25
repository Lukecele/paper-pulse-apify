# 🛰️ Paper Pulse — PubMed, bioRxiv & medRxiv Literature Scraper

**Search PubMed, PMC, bioRxiv, medRxiv & Research Square via EBI Europe PMC and automatically extract clinical metrics — sample sizes ($N$), Hazard Ratios ($HR$), Odds Ratios ($OR$), $p$-values, $95\%$ CIs, biomarkers & BibTeX — powered by [`paper-pulse`](https://github.com/Lukecele/paper-pulse).**

No API keys, no headless browser overhead, fast JSON/CSV/Excel output ready for **AI agents, RAG pipelines, pharma competitive intelligence, systematic reviews, and n8n/Make schedules**.

---

## 🎯 Why Paper Pulse instead of a plain PubMed/bioRxiv scraper?

Standard literature scrapers return raw titles and walls of abstract text. Paper Pulse parses every abstract in real time and enriches each article with structured quantitative fields:

- **Unified Sources:** Query **PubMed**, **PubMed Central (PMC)**, **bioRxiv**, **medRxiv**, and **Research Square** in a single run via Europe PMC.
- **Automated Clinical Entity Extraction:** Extracts cohort sizes (`N=...`), Hazard Ratios (`HR=...`), Odds Ratios (`OR=...`), $p$-values (`p<0.001`), $95\%$ Confidence Intervals, and key oncology/molecular targets (`EGFR`, `KRAS`, `MET`, `HER2`, `PD-L1`, `ctDNA`, `PTEN`, `TP53`, etc.).
- **Instant Quantitative Filter (`has_metrics`):** Filter dataset items by `has_metrics: true` to isolate clinical/quantitative studies immediately.
- **Clean Text & Ready-to-Use BibTeX:** Automatically unescapes HTML/XML entities (no broken `<i>` or `<sup>` fragments) and generates valid `@article` / `@misc` BibTeX entries for LaTeX, Overleaf, or Zotero.

---

## 📥 Input Example (JSON)

```json
{
  "query": "osimertinib resistance",
  "preset": "none",
  "days": 30,
  "source": "all",
  "limit": 20,
  "includeAbstract": true,
  "includeBibtex": true
}
```

### Input Options

| Field | Type | Description |
| :--- | :--- | :--- |
| **`query`** | `string` | Free-text or boolean Europe PMC / PubMed query (e.g. `osimertinib resistance`, `("liquid biopsy" OR ctDNA) AND MRD`). Used when `preset` is `none`. |
| **`preset`** | `enum` | Curated research queries (`none`, `egfr-resistance`, `ctdna-mrd`, `spatial-immunology`, `tau-glymphatics`). When set to a preset other than `none`, it takes priority over `query`. |
| **`days`** | `integer` | Recency filter in days (e.g. `7`, `30`, `90`; `0` = all dates). |
| **`source`** | `enum` | `all`, `preprints` (bioRxiv / medRxiv / Research Square), or `peer-reviewed` (PubMed / PMC). |
| **`limit`** | `integer` | Maximum number of articles/preprints to return (`1–100`). |
| **`includeAbstract`** | `boolean` | Include cleaned abstract text in each dataset row (default `true`). |
| **`includeBibtex`** | `boolean` | Include ready-to-use BibTeX citation per paper (default `true`). |

> 💡 **Transparent Pay-per-Event Pricing:** You only pay per paper record returned in the dataset (platform compute included at 256 MB RAM). No API keys or proxy costs required.

---

## 📤 Example Output (JSON)

Each paper or preprint produces one enriched dataset item:

```json
{
  "title": "CAPZA2::MET Fusion and MET Amplification in EGFR-Mutated Advanced NSCLC With Marked Response to Capmatinib Monotherapy: A Case Report.",
  "authors": "Wang X, Li Y, Chen Z.",
  "journal": "Journal of Thoracic Oncology",
  "year": "2026",
  "doi": "10.1016/j.jtho.2026.01.001",
  "pmid": "41000001",
  "url": "https://doi.org/10.1016/j.jtho.2026.01.001",
  "is_preprint": false,
  "source": "Peer-Reviewed",
  "has_metrics": true,
  "metrics": {
    "sample_sizes": ["N=240"],
    "hazard_ratios": ["HR=0.52"],
    "odds_ratios": [],
    "p_values": ["p<0.001"],
    "confidence_intervals": ["95%CI [0.35-0.78]"],
    "genes_and_targets": ["EGFR", "MET"]
  },
  "abstract": "CAPZA2::MET fusion is an exceptionally rare MET rearrangement in NSCLC...",
  "bibtex": "@article{wang2026capza2met,\n  author = {Wang X, Li Y, Chen Z.},\n  title = {CAPZA2::MET Fusion and MET Amplification in EGFR-Mutated Advanced NSCLC With Marked Response to Capmatinib Monotherapy: A Case Report.},\n  year = {2026},\n  journal = {Journal of Thoracic Oncology},\n  doi = {10.1016/j.jtho.2026.01.001},\n  url = {https://doi.org/10.1016/j.jtho.2026.01.001}\n}"
}
```

---

## ⚙️ Common Use Cases

- **Weekly Preprint Alerts (`bioRxiv` & `medRxiv`)** — Schedule daily or weekly runs with `days: 7`, `source: "preprints"` and push structured alerts to Slack, Notion, email, or n8n.
- **Biotech & Pharma Competitive Intelligence** — Track newly published clinical trials, biomarkers, and hazard ratios for specific drugs or targets.
- **AI Agents & Biomedical RAG** — Feed verified abstracts, DOIs, and extracted statistical entities directly into LLM workflows without hallucinated citations.
- **Systematic Reviews & Literature Digests** — Export clean JSON/CSV tables plus BibTeX entries ready for Overleaf or Zotero.

---

## ❓ FAQ

**Does Paper Pulse require a PubMed or Europe PMC API key?**  
No. It queries the official EBI Europe PMC REST API directly with zero setup.

**How fresh are the results?**  
Results are fetched live and sorted by publication date (`P_PDATE_D desc`), covering both newly posted preprints (`bioRxiv`, `medRxiv`, `Research Square`) and peer-reviewed articles (`PubMed`, `PMC`).

**Can I verify citations or check for retractions on the papers I collect?**  
Yes — pair Paper Pulse with **[CiteGuard on Apify](https://apify.com/accessguard-eaa/citeguard-apify)** or **[CiteGuard Web](https://lucacelebrano.me/citeguard/)** to verify DOIs and screen for retractions.

---

## 🔗 Related Actors & Attribution

- **Live Examples on Apify:** [EGFR Resistance — PubMed & Preprints](https://apify.com/accessguard-eaa/paper-pulse-apify/examples/egfr-resistance-pubmed-metrics) · [ctDNA & MRD — bioRxiv & medRxiv Preprints](https://apify.com/accessguard-eaa/paper-pulse-apify/examples/ctdna-mrd-preprints-biorxiv-medrxiv)
- **Upstream Open-Source CLI:** [github.com/Lukecele/paper-pulse](https://github.com/Lukecele/paper-pulse)
- **Related Apify Actors by the Same Author:**
  - **[CiteGuard — Scientific Citation, DOI & Retraction Verifier](https://apify.com/accessguard-eaa/citeguard-apify)** — Pair with Paper Pulse to verify DOIs/PMIDs and screen manuscripts for retracted citations & Chimera mismatches.
  - **[GEO & AEO Audit — AI Search Readiness & `llms.txt` Checker](https://apify.com/accessguard-eaa/geo-aeo-llms-audit)** — Audit websites for 12 AI crawlers, `/llms.txt`, JSON-LD Schema.org, and SSR extractability.
  - **[AccessGuard — EAA & WCAG 2.1 Website & PDF Accessibility](https://apify.com/accessguard-eaa/accessguard-eaa)** — Audit websites and PDFs for EU EAA & WCAG 2.1 AA compliance (EN/IT).
- **Author:** [Luca Celebrano](https://lucacelebrano.me/) (`luca.celebrano1@gmail.com`) · MIT License
