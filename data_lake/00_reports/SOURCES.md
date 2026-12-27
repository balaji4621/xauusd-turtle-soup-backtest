# SOURCES — accounting for all 78 registry sources

Statuses (one per source, total 78): **blocked_egress** 34, **collected** 12, **manual** 11, **needs_key** 7, **paid** 6, **forbidden_by_terms** 5, **index_only** 3

| # | source | squad | status | reason | next action |
|---|---|---|---|---|---|
| 1 | Dukascopy (dukascopy-node) | A-price | manual | host blocked from the sandbox (datafeed.dukascopy.com not on the allowlist); ticks/1m need a local run | run scripts/local/run_all.py on your PC (dukascopy-node 1.52.0, pinned) -> import_local.py |
| 2 | HistData | A-price | manual | host blocked; download is a POST form | run scripts/local/run_all.py --source histdata (fixed UTC-5 applied by the importer) |
| 3 | Yahoo Finance chart API (GC=F, GLD, IAU, SI=F, DX-Y.NYB, EURUSD=X, JPY=X, CL=F, ^VIX, ^TNX, ^GSPC) | A-price | collected | 11 symbols, daily 2003-2026 (IAU from 2005), weekly/monthly 2003-2026, fetched via Firecrawl | - |
| 4 | Databento | A-price | paid | paid API, needs key + credits; mission rule: ask before spending | say yes with a budget cap; cost estimate in reports/NEEDS_HUMAN.md |
| 5 | QuantConnect LEAN | A-price | manual | needs a QuantConnect account; data licence forbids bulk export | use LEAN inside QuantConnect if needed |
| 6 | MetalCharts | A-price | manual | not probed (host off the allowlist) | add host to the allowlist, then fetch |
| 7 | GoldPrice.dev | A-price | needs_key | API key required for the free tier | sign up, save the key as an API credential |
| 8 | XAUS API | A-price | needs_key | API key required | sign up, save the key |
| 9 | Kaggle | A-price | manual | needs a Kaggle account/API token; community data untrusted until validated | provide a Kaggle token if wanted |
| 10 | Nasdaq Data Link | A-price | needs_key | API key required | sign up, save the key |
| 11 | Crystal Ball Markets | A-price | manual | unverified site, no data pulled; performance claims treated as marketing | manual check |
| 12 | Blue Capital Trading Data Service | A-price | paid | paid data service (Dukascopy-derived) | only if the local Dukascopy run is not possible |
| 13 | LBMA gold price benchmark (AM/PM fix) | A-price | blocked_egress | lbma.org.uk / prices.lbma.org.uk off the allowlist; Firecrawl fetch failed too | add the host to the allowlist (licensed redistribution terms apply) |
| 14 | World Bank Pink Sheet (CMO-Historical-Data-Monthly.xlsx) | A-price | collected | monthly Gold/Silver/Platinum/WTI/Brent 1960-01 -> 2026-11 (803 months) | - |
| 15 | Kitco | A-price | blocked_egress | kitco.com off the allowlist | add host if wanted |
| 16 | GoldPrice.org | A-price | blocked_egress | goldprice.org off the allowlist | add host if wanted |
| 17 | BullionVault | A-price | blocked_egress | bullionvault.com off the allowlist | add host if wanted |
| 18 | Barchart | A-price | blocked_egress | barchart.com off the allowlist | add host if wanted |
| 19 | Investing.com | A-price | forbidden_by_terms | investing.com terms forbid automated collection | none - do not scrape |
| 20 | TradingView | A-price | forbidden_by_terms | tradingview.com terms forbid automated collection | none - do not scrape |
| 21 | Stooq | A-price | blocked_egress | stooq.com off the allowlist | add host if wanted |
| 22 | FRED (fredgraph.csv) | B-macro | collected | 23 series (added USEPUINDXD in Phase 2): 2003-01 -> 2026-12, 85k rows | - |
| 23 | ALFRED vintages | B-macro | needs_key | FRED API key required for realtime_start/realtime_end vintages | provide FRED_API_KEY; the loader is ready (scripts/collect_alfred.py) |
| 24 | BLS public API v2 | B-macro | collected | 7 series 2003-01 -> 2026-11 + official release dates 2008-02 -> 2026-12 and release times | - |
| 25 | BEA API | B-macro | needs_key | BEA API key required | provide BEA_API_KEY (PCE is covered via FRED meanwhile) |
| 26 | US Treasury daily yield curve | B-macro | blocked_egress | home.treasury.gov off the allowlist; Firecrawl scrape aborted (antibot) | covered by FRED DGS2/DGS10/DFII10/DFII5 |
| 27 | Federal Reserve FOMC calendar | B-macro | collected | 193 FOMC meetings 2003-01-29 -> 2027-11-17 | - |
| 28 | Federal Reserve statements/minutes/projections | B-macro | manual | reachable via Firecrawl (used for the calendar) but statements/minutes not fetched | fetch if wanted (Firecrawl) |
| 29 | CME FedWatch | B-macro | blocked_egress | cmegroup.com off the allowlist | add host if wanted |
| 30 | ISM | B-macro | blocked_egress | ismworld.org off the allowlist | add host if wanted |
| 31 | ADP | B-macro | blocked_egress | adpemploymentreport.com off the allowlist | add host if wanted |
| 32 | New York Fed (SOFR, repo, operations) | B-macro | blocked_egress | newyorkfed.org off the allowlist (SOFR/RRP covered via FRED) | add host if wanted |
| 33 | Atlanta Fed GDPNow | B-macro | blocked_egress | atlantafed.org off the allowlist | add host if wanted |
| 34 | EIA API | B-macro | needs_key | EIA API key required | provide EIA_API_KEY (WTI covered via FRED) |
| 35 | Economic Policy Uncertainty index | B-macro | collected | US EPU daily index via FRED USEPUINDXD: 2003-01 -> 2026-12 (8,759 rows) | - |
| 36 | Geopolitical Risk index (Caldara-Iacoviello) | B-macro | blocked_egress | matteoiacoviello.com off the allowlist | add host, or a local download of the GPR xls |
| 37 | CFTC COT - Legacy futures-only (Socrata 6dca-aqww) | C-positioning | collected | legacy futures-only, gold 088691: 1,949 weeks 1986-01-15 -> 2026-12-21, real publication timestamps | - |
| 38 | CFTC COT - Disaggregated futures-only (Socrata 72hh-3qpy) | C-positioning | collected | disaggregated futures-only: 1,073 weeks 2006-06-13 -> 2026-12-21 | - |
| 39 | CFTC COT - Disaggregated combined (Socrata kh3c-gbw2) | C-positioning | collected | disaggregated combined: 1,073 weeks 2006-06-13 -> 2026-12-21 | - |
| 40 | CME Group GC volume/OI/settlements | C-positioning | blocked_egress | cmegroup.com off the allowlist (GC volume is covered by Yahoo GC=F volume as a proxy) | add host if wanted |
| 41 | SPDR GLD holdings | C-positioning | blocked_egress | spdrgoldshares.com off the allowlist | add host or a local downloader |
| 42 | iShares IAU holdings | C-positioning | blocked_egress | ishares.com off the allowlist | add host or a local downloader |
| 43 | World Gold Council Goldhub | C-positioning | blocked_egress | gold.org off the allowlist | add host or a local downloader |
| 44 | ICE Dollar Index contract info | C-positioning | blocked_egress | ice.com off the allowlist (DXY price via Yahoo DX-Y.NYB) | add host if wanted |
| 45 | CoinGlass XAUT/PAXG open interest | C-positioning | blocked_egress | coinglass.com off the allowlist (tokenised-gold proxy only) | add host if wanted |
| 46 | GoCharting / Sierra Chart | C-positioning | paid | paid platforms | subscribe if needed |
| 47 | Heraeus / Metals Focus / CPM Group | C-positioning | manual | public material only, not probed | manual |
| 48 | Forex Factory weekly calendar JSON | D-calendar | collected | current-week calendar JSON: 37 events (2026-12-27 week) | - |
| 49 | Forex Factory historical calendar | D-calendar | forbidden_by_terms | forexfactory.com terms forbid scraping; the weekly JSON does not go back in time | none - use a licensed calendar API |
| 50 | Investing.com economic calendar | D-calendar | forbidden_by_terms | investing.com terms forbid scraping | none |
| 51 | FXStreet | D-calendar | blocked_egress | fxstreet.com off the allowlist | add host if wanted |
| 52 | Myfxbook calendar | D-calendar | blocked_egress | myfxbook.com off the allowlist | add host if wanted |
| 53 | Trading Economics | D-calendar | needs_key | tradingeconomics.com API key required | provide a key |
| 54 | FinancialJuice | D-calendar | blocked_egress | financialjuice.com off the allowlist | add host for a news collector |
| 55 | ForexLive | D-calendar | blocked_egress | forexlive.com off the allowlist | add host for a news collector |
| 56 | Reuters Commodities | D-calendar | blocked_egress | reuters.com off the allowlist | add host |
| 57 | Bloomberg Commodities | D-calendar | paid | bloomberg.com paid | none |
| 58 | Newsquawk | D-calendar | paid | newsquawk paid | none |
| 59 | arXiv API (q-fin / econ) | E-research | collected | 205 unique papers from 28 queries (arXiv API, direct) | - |
| 60 | SSRN | E-research | blocked_egress | ssrn.com off the allowlist | add host |
| 61 | Semantic Scholar API | E-research | blocked_egress | api.semanticscholar.org off the allowlist (curl 000) | add host |
| 62 | OpenAlex API | E-research | blocked_egress | api.openalex.org off the allowlist (curl 000) | add host |
| 63 | Crossref API | E-research | blocked_egress | api.crossref.org off the allowlist | add host |
| 64 | NBER | E-research | blocked_egress | nber.org off the allowlist | add host |
| 65 | IDEAS RePEc | E-research | blocked_egress | ideas.repec.org off the allowlist | add host |
| 66 | MDPI / ScienceDirect / SpringerLink / Wiley / Taylor & Francis | E-research | blocked_egress | publisher hosts off the allowlist | add host |
| 67 | Quantpedia | E-research | blocked_egress | quantpedia.com off the allowlist | add host |
| 68 | ResearchGate / Google Scholar | E-research | forbidden_by_terms | Google Scholar / ResearchGate: manual use only | manual |
| 69 | GoldTrading.AI / QuantXAU / WGC research | E-research | blocked_egress | hosts off the allowlist | add host |
| 70 | GitHub API search (repositories) | F-code | collected | 373 repos from 15 search queries, with licence/stars/last push | - |
| 71 | MQL5 CodeBase | F-code | blocked_egress | mql5.com off the allowlist | add host |
| 72 | QuantConnect community | F-code | manual | needs a QuantConnect account | sign in if wanted |
| 73 | FX Backtest Gold | F-code | manual | unverified site, not probed | manual |
| 74 | GoldLab / StrategyQuant / GoldTracker.ai | F-code | paid | commercial tools | none |
| 75 | MIT OpenCourseWare (18.642, 15.401, 14.384) | G-learning | index_only | indexed by URL only (host off the allowlist) | add host to download |
| 76 | QuantStart / Quantocracy / Quant Memo / Concretum Group | G-learning | index_only | indexed by URL only (host off the allowlist) | add host to download |
| 77 | Quantt / Zetamac / Brainstellar / PuzzledQuant / Jane Street guides | G-learning | index_only | indexed by URL only (host off the allowlist) | add host to download |
| 78 | Wikipedia API | G-learning | manual | reachable (allowlisted) but not pulled | pull if wanted |

## Added in Phase 2 (not in the original 78)
- **Hugging Face datasets** (`Snail000/Tickmill-XAUUSD-Ticks`, `fokan/xauusd-2009-2026`): the sandbox allowlist covers huggingface.co, so these community uploads (MIT / public) were downloaded directly — 28.97M ticks (Jun-Nov 2025) and 5.89M M1 bars (2009-2026). Both are unverified community data and were cross-checked against each other and the daily backbone (see reports/INTRADAY_QUALITY.md).
- **CFTC Socrata system fields** (:created_at): real COT publication timestamps for all 1,949 gold weeks.
- **BLS archive pages**: official release dates (2008-02 -> 2026-12) and release times (08:30 ET).
- **FRED USEPUINDXD**: US economic policy uncertainty, daily 2003-2026.
