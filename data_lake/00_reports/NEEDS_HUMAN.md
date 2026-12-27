# NEEDS_HUMAN — what only you can do (Phase 2)

## 1. API keys (`.env`, never commit — see `.env.example`)

| key | free? | unlocks |
|---|---|---|
| `FRED_API_KEY` | free, 120 req/min | **ALFRED vintages** (first-release values, exact `available_at_utc`) → `scripts/collect_alfred.py` |
| `BEA_API_KEY` | free | BEA source data (PCE covered via FRED) |
| `EIA_API_KEY` | free | EIA energy series (WTI covered via FRED) |
| `DATABENTO_API_KEY` | $125 signup credits, then usage-based | CME GC futures ticks/order book — **ask before spending** |

## 2. Run the local collectors (hosts blocked from the sandbox)

```bash
cd scripts/local
npm install && python -m pip install -r requirements.txt
python run_all.py --source all --from 2003-05-01 --to 2026-12-27 --ticks
```

That runs **dukascopy-node 1.52.0** (pinned): 1-minute bid and ask for XAUUSD from May 2003, plus tick
files for every CPI/NFP/FOMC release day since 2024; then **HistData** 1-minute zips (fixed UTC−5 applied by
the importer); then `import_local.py` validates and copies everything into `raw/local/` with sha256 in the
manifest. Resumable; a bad file is rejected, never patched.

## 3. Allowlist hosts (an admin adds them to the sandbox egress list)

| host | unlocks |
|---|---|
| `datafeed.dukascopy.com` (not `data.dukascopy.com`), `freeserv.dukascopy.com` | tick backbone straight from the sandbox |
| `histdata.com` | HistData cross-check |
| `www.lbma.org.uk`, `prices.lbma.org.uk` | LBMA AM/PM fix |
| `www.spdrgoldshares.com`, `www.ishares.com` | GLD / IAU holdings |
| `www.gold.org` | WGC central-bank reserves, ETF flows, supply-demand |
| `www.cmegroup.com` | GC volume/OI/settlements, options, FedWatch |
| `home.treasury.gov` | official yield-curve files |
| `www.newyorkfed.org`, `www.atlantafed.org` | repo/SOFR operations, GDPNow |
| `www.forexfactory.com` (or a licensed calendar API) | **historical calendar with consensus and release times** |
| `www.financialjuice.com`, `www.forexlive.com`, `www.reuters.com` | timestamped headlines |
| `api.semanticscholar.org`, `api.openalex.org`, `api.crossref.org` | citation snowballing |
| `www.ssrn.com`, `www.nber.org`, `ideas.repec.org` | working papers |
| `www.matteoiacoviello.com` | GPR index |

## 4. Consensus / surprises (Task 4)

No reachable source offers consensus history. Either give me a licensed calendar (Forex Factory historical,
Trading Economics, Econoday) or fill `data/consensus_template.csv` (1,804 rows: event, metric, ref_period,
release_date, consensus, actual_first_release, revised, source, source_url, retrieved_at_utc) and run
`python scripts/import_consensus.py --file data/consensus_template.csv`.

## 5. Databento estimate (no credits spent)

`python scripts/local/databento_cost_estimate.py` — without a key it prints the published rates (usage-based
$/GB, CME futures from $0.50/GB, $125 signup credits, Standard $199/mo, Plus $1,750/mo, Unlimited $4,500/mo;
CME history from 2010-06-06). With `DATABENTO_API_KEY` it calls `metadata.get_cost` for GC ohlcv-1m 2010→today
and one month of trades and prints the exact USD. Say the word with a cap and I will place the request.

## 6. Re-run

```bash
python scripts/refresh.py --no-net     # rebuild everything from raw/ (no network)
python scripts/refresh.py --intraday   # also rebuild the tick/1m layer (~5 min)
python scripts/refresh.py              # inside the agent: Firecrawl collectors + everything
```
