# BLOCKED — sources that refused access

Every row below was actually attempted on 2026-12-27. "blocked_egress" means the host is not on the sandbox
allowlist and the Firecrawl route also failed (or the payload is binary and cannot be fetched that way).
All of these are recorded in `state/source_registry.csv`.

## A. Blocked by the sandbox egress allowlist (host not listed)

| source | host | what was tried | result |
|---|---|---|---|
| Dukascopy (dukascopy-node, .bi5 ticks) | data.dukascopy.com, freeserv.dukascopy.com | curl | refused (000) — binary .bi5, Firecrawl not applicable |
| HistData 1-minute / tick | histdata.com | curl | refused; download is a POST form |
| LBMA AM/PM fix | lbma.org.uk, prices.lbma.org.uk | curl; Firecrawl on `prices.lbma.org.uk/json/gold_pm.json` | refused; Firecrawl: all engines failed |
| US Treasury daily yield curve CSV | home.treasury.gov | Firecrawl on `daily_treasury_rates.csv/...` | aborted (document_antibot) |
| CME Group (GC volume/OI/options/FedWatch) | cmegroup.com | — | host not allowlisted |
| SPDR GLD / iShares IAU holdings | spdrgoldshares.com, ishares.com | — | host not allowlisted |
| World Gold Council Goldhub | gold.org | — | host not allowlisted |
| New York Fed, Atlanta Fed GDPNow | newyorkfed.org, atlantafed.org | — | host not allowlisted |
| EIA, BEA (need keys too) | eia.gov, apps.bea.gov | — | host not allowlisted |
| EPU index, GPR index | policyuncertainty.com, matteoiacoviello.com | — | host not allowlisted |
| Forex Factory historical calendar | forexfactory.com | — | host not allowlisted; terms forbid scraping |
| Investing.com, FXStreet, Myfxbook, Trading Economics, FinancialJuice, ForexLive, Reuters, Bloomberg, Newsquawk | their hosts | — | host not allowlisted |
| SSRN, Semantic Scholar, OpenAlex, Crossref, NBER, RePEc, MDPI, ScienceDirect, SpringerLink, Wiley, T&F, Quantpedia | their hosts | curl probes (000) | host not allowlisted |
| MQL5 CodeBase, QuantConnect | mql5.com, quantconnect.com | — | host not allowlisted |
| MIT OCW, QuantStart, Quantocracy and the other learning sites | their hosts | — | host not allowlisted |
| Stooq, Kitco, GoldPrice.org, BullionVault, Barchart, TradingView | their hosts | curl probe (stooq 000) | host not allowlisted |
| CoinGlass | coinglass.com | — | host not allowlisted |
| Kaggle, Nasdaq Data Link | their hosts | — | need an account / key as well |

## B. Blocked or limited on the Firecrawl route

| source | URL | result |
|---|---|---|
| CFTC Socrata **CSV** endpoint | `publicreporting.cftc.gov/resource/6dca-aqww.csv` | aborted (document_antibot) — **the JSON endpoint worked**, so CFTC is collected |
| ALFRED vintage CSV | `alfred.stlouisfed.org/graph/fredgraph.csv?vintage_date=...` | 404 (endpoint does not exist in that form) |
| Forex Factory next-week / last-week JSON | `ff_calendar_nextweek.json`, `ff_calendar_lastweek.json` | 404 — only `thisweek` exists |
| Yahoo spot XAUUSD symbol | `XAUUSD=X` | "No data found, symbol may be delisted" — Yahoo has no spot gold series |
| Yahoo direct calls from the sandbox | query1/query2.finance.yahoo.com | HTTP 429 on every retry — worked through Firecrawl |

## C. Data that exists but was refused on terms grounds (not attempted)

Investing.com, TradingView, Google Scholar, Forex Factory historical pages: their terms forbid automated
collection, so no request was made. Alternatives used instead: Yahoo + FRED + BLS + CFTC + Fed + World Bank.

---

# Phase 2 update

| source | Phase 2 status |
|---|---|
| Dukascopy | still unreachable from the sandbox; **local collector shipped** (`scripts/local/dukascopy_download.py`, dukascopy-node 1.52.0 pinned) + importer. Host to allowlist: `datafeed.dukascopy.com` |
| HistData | same — local collector + importer; fixed UTC−5 applied |
| LBMA, SPDR, iShares, WGC, CME, Treasury, NY Fed, Atlanta Fed, GPR, news hosts | still blocked_egress — no local collector written |
| Forex Factory historical, Investing.com, TradingView, Google Scholar | forbidden_by_terms — not scraped |
| FRED vintages (ALFRED) | still needs a key (`scripts/collect_alfred.py` ready) |
| Hugging Face | **not blocked** — the allowlist covers huggingface.co, which is where the Phase 2 ticks (28.97M) and 2009–2026 M1 bars came from |
