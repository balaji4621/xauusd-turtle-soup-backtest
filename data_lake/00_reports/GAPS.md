# GAPS — what is missing from the lake and why

| # | gap | what would fill it | why it is missing |
|---|---|---|---|
| 1 | **Spot XAUUSD ticks and 1-minute bars** (the "backbone") | Dukascopy via `dukascopy-node`, or HistData | hosts off the allowlist; .bi5 is binary (Firecrawl cannot fetch it) |
| 2 | Intraday bars for any symbol (1m/5m/15m/1h/4h) | Yahoo intraday (max 60d for 1m, 730d for 1h) | not pulled — only 1d/1w/1M were collected; Yahoo intraday history is short anyway |
| 3 | **Daily gold history before 2010** | Dukascopy, HistData, LBMA | Yahoo gives weekly+monthly from 2003 (collected) but daily only from 2010; Pink Sheet monthly gold covers 1960→ |
| 4 | **ALFRED vintages / point-in-time macro** | FRED API key (`realtime_start`, `realtime_end`) | key not provided; `available_at_utc` is NULL for all FRED rows. `features_daily` applies a conservative 1-month lag to monthly series and a same-day join for daily series (documented in DATA_DICTIONARY.md) |
| 5 | **Historical event calendar** (actual / consensus / previous / revised / exact release time) | Forex Factory historical, Trading Economics, Investing.com, or BLS/BEA schedules + ALFRED | every calendar host is off the allowlist; the FF weekly JSON only carries the current week |
| 6 | Consensus / surprise values for CPI, NFP, PCE | Forex Factory historical, Econoday, Bloomberg | same as #5 — not reachable. BLS/FRED give **actual** values only |
| 7 | **News headlines with timestamps** | FinancialJuice, ForexLive, Reuters, FXStreet | all off the allowlist |
| 8 | Options data, QuikStrike volatility, CME GC volume/OI/settlements | CME Group | host off the allowlist |
| 9 | ETF holdings / flows (GLD, IAU tonnage), WGC central-bank reserves and supply-demand | spdrgoldshares.com, ishares.com, gold.org | hosts off the allowlist. GLD/IAU **price + volume** are collected via Yahoo |
| 10 | LBMA AM/PM fixes | LBMA | host off the allowlist; Firecrawl failed. Pink Sheet monthly gold is the long-history benchmark instead |
| 11 | Treasury daily real/nominal yield curve files | home.treasury.gov | antibot; covered by FRED DGS2/DGS10/DFII10/DFII5 |
| 12 | Fed statements, minutes, SEP projections text | federalreserve.gov (reachable via Firecrawl) | not fetched yet — only the meeting calendar was collected |
| 13 | Tokenised gold (XAUT/PAXG) OI, liquidations | CoinGlass | host off the allowlist |
| 14 | Order flow / footprint / bid-ask spread | Databento, Sierra Chart, GoCharting (paid) | needs paid credits / a login |
| 15 | Full-text papers (SSRN, journals, NBER) | SSRN, publishers | hosts off the allowlist; only arXiv metadata + abstracts are stored (205 papers, 30 cards) |
| 16 | Coverage of the FX/gold cross-asset set beyond 11 symbols (XAGUSD spot, DXY futures, US500/US100 cash) | — | SI=F, DX-Y.NYB, ^GSPC, ^TNX, ^VIX, CL=F, EURUSD=X, JPY=X, GLD, IAU, GC=F are in; US100 and spot XAG were not added |
| 17 | 2010–2026 daily bars have Yahoo holidays/placeholder gaps | — | flagged in QUALITY.md (e.g. GC=F 163 missing weekdays = exchange holidays); DX-Y.NYB weekend placeholder bars were dropped as null |

## Notes on what the collected data can and cannot answer

- **Can**: gold futures/ETF daily behaviour since 2010, weekly/monthly since 2003; long-run monthly gold since 1960;
  gold vs real yields / dollar / VIX / oil / yields at daily frequency (as-of joins, no vintages);
  COT positioning since 1986 (legacy) and 2006 (disaggregated) with a Tuesday as-of date and a documented
  Friday publication date; FOMC decision-day event study since 2010.
- **Cannot (yet)**: release-minute reactions (needs intraday), CPI/NFP surprise effects (no consensus),
  order-flow or spread analysis (no tick data), news-driven studies (no news).

---

# Phase 2 update (2026-12-27)

## Closed since Phase 1

| gap | now |
|---|---|
| #1 spot ticks (partial) | 28.97M XAUUSD ticks (bid/ask) Jun–Nov 2025 from a Hugging Face community source; 1-minute bars back to 2009 from a second source (single-sided). Dukascopy from 2003 still needs the local run. |
| #4 ALFRED vintages (partial) | official BLS release dates (2008-02→2026-12) at 08:30 ET + FOMC 14:00 ET → `available_at_utc` for 87,133 rows; vintages themselves still need a FRED key. |
| #5/#6 calendar (partial) | 1,997 release rows with actual + previous; consensus still missing. |
| #10 EPU | collected via FRED `USEPUINDXD` (8,759 rows, 2003→2026). |
| COT publication time | real `published_at_utc` from Socrata `:created_at` for all 1,949 gold weeks (CFTC moved to Wed+Fri releases in Dec 2026). |

## Still open

| # | gap | why | what fills it |
|---|---|---|---|
| 1a | Dukascopy 1m bid/ask 2003→2025-05, and ticks around releases | host blocked | `scripts/local/run_all.py` on your PC |
| 1b | intraday data before 2009 | no reachable source | Dukascopy local run |
| 4a | ALFRED first-release values | no FRED key | `FRED_API_KEY` + `scripts/collect_alfred.py` |
| 5a | consensus / surprise values | no reachable source | licensed calendar or `data/consensus_template.csv` |
| 5b | intraday DXY / US 2y / 10y reaction | no intraday data for those instruments | Dukascopy local run (instruments: usdidx? US bonds) or Databento |
| 7a | GLD/IAU holdings, WGC reserves & flows, LBMA fixes, CME volume/OI/options | hosts blocked | allowlist entries or local downloaders |
| 7b | gold news headlines with timestamps | hosts blocked | allowlist + a news collector |
| 7c | GPR index | host blocked | allowlist or a local download |
| 9 | event study with > 6 months / several years | tick window is Jun–Nov 2025 | Dukascopy local run |
