# PHASE 0 — Reconnaissance

Run date: 2026-12-27 (UTC). Sandbox: Debian 12, Python 3.12.16, Node 20.20.2, 63 GB disk (56 GB free),
~1.6 GB RAM, 300 s foreground command limit (background jobs allowed).

## 1. Connector / MCP inventory

| connector | what it can read | write | auth state | used for |
|---|---|---|---|---|
| Firecrawl MCP (`firecrawl_scrape`, `firecrawl_search`, …) | any public URL, incl. CSV/JSON/PDF/xlsx endpoints on hosts **outside** the sandbox allowlist | — | authorised | **primary fetch path** for FRED, CFTC, BLS, Yahoo, federalreserve.gov, Forexfactory, World Bank xlsx |
| GitHub App (`gh`, `git`) | repos, search API | (writes not used) | connected | GitHub repo index (15 searches, 373 repos) |
| Web search / page-fetch tools | web pages | — | built-in | not needed: Firecrawl covered every source |
| Gmail, Google Drive, Google Analytics, Google Maps, LinkedIn, Reddit, Notion, Cloudflare, Figma, Hugging Face, Canva | — | — | connected | not relevant to this mission; none written to |
| Google Calendar / Docs / Sheets / Slides / Meet, Slack, Monday | — | — | **not authorised** | not needed |

Direct network: the sandbox reaches only hosts in `/etc/egress/allowlist.txt` (plus package registries).
Reachable finance/data hosts found: `query1.finance.yahoo.com` (allowed but answers **HTTP 429** from the shared
proxy → fetched through Firecrawl instead), `api.worldbank.org`, `export.arxiv.org`, `github.com`,
`huggingface.co`, `archive.org`, `zenodo.org`, `imf.org`, `wikipedia.org`, `api.duckduckgo.com`,
`www.bing.com`, `search.brave.com`, `lite.duckduckgo.com`.

Everything else in the mission brief (FRED, BLS, BEA, EIA, CFTC, CME, Treasury, Fed, LBMA, Dukascopy, HistData,
Forex Factory, Investing.com, SSRN, Semantic Scholar, OpenAlex, Crossref, NBER, …) is **off the allowlist**.
That is why Firecrawl (a separate service, not subject to the allowlist) is the access ladder rung used for them.

## 2. Host reachability probe (2026-12-27)

| host | direct curl | via Firecrawl | outcome |
|---|---|---|---|
| query1.finance.yahoo.com | 429 | **works** | collected |
| fred.stlouisfed.org (fredgraph.csv) | refused (000) | **works** | collected |
| alfred.stlouisfed.org | refused | 404 on CSV endpoint | needs FRED API key |
| api.bls.gov (v2 GET) | refused | **works** | collected |
| publicreporting.cftc.gov (Socrata JSON) | refused | **works** (JSON API; `.csv` blocked by antibot) | collected |
| www.federalreserve.gov | refused | **works** | collected |
| nfs.faireconomy.media (Forex Factory weekly JSON) | refused | **works** (thisweek only) | collected |
| thedocs.worldbank.org (Pink Sheet xlsx/pdf) | refused | **works** | collected |
| home.treasury.gov CSV | refused | antibot abort | blocked |
| prices.lbma.org.uk (gold JSON) | refused | all engines failed | blocked |
| api.worldbank.org | **works** | — | not needed (Pink Sheet is the gold source) |
| export.arxiv.org | **works** | — | collected |
| api.github.com | **works** (gh auth) | — | collected |
| api.semanticscholar.org, api.openalex.org, api.crossref.org | refused | not tried | blocked |
| dukascopy (data/freeserv) | refused | n/a (binary .bi5) | blocked |

## 3. Storage estimate (before collection)

- Yahoo: 11 symbols × (1 monthly + 2 weekly + 9 daily chunks) ≈ 132 files, ~6 MB raw → 64k clean bars (~3 MB parquet).
- FRED: 22 series × 2 chunks = 44 files, ~1.4 MB raw → 76k rows.
- CFTC: 3 datasets ≈ 4.1k weekly rows, ~1 MB.
- BLS 7 series (1.9k rows), FOMC 193 rows, Pink Sheet 803 rows, FF calendar 37 events, arXiv 205 papers, GitHub 373 repos.
- **Actual total: raw 13 MB, clean 5.3 MB.** Disk is not a constraint. A tick lake from Dukascopy
  (~10 years XAUUSD ticks) would be ~20–40 GB — that is the only part that would need a reduced plan
  (ticks for recent years, 1-minute bars for older years).

## 4. Access ladder decisions

1. No connector exposes market data → rung 2/3 (official API / bulk download) via Firecrawl.
2. Direct HTTP only where the host is allowlisted (arXiv, GitHub).
3. One request at a time per domain; Firecrawl calls capped at 4 in flight; retries ×3 with backoff;
   every response cached by URL (`xau_data/.fcache/<sha1(url)>.txt`) so a re-run never re-fetches.
4. No scraping of pages whose terms forbid it (Investing.com, TradingView, Forex Factory historical,
   Google Scholar): those are recorded as `blocked_egress` / `needs_human` in `state/source_registry.csv`.
5. Nothing was written, posted, signed up for or purchased.
