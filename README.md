<div align="center">

# 🥇 XAUUSD Turtle Soup → Institutional FVG Backtesting Suite

**Gold (XAUUSD) strategy research: from a raw Turtle Soup reversal to an institutional Trend-Following Fair Value Gap engine — plus a complete point-in-time XAUUSD data lake.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-data%20engine-150458?logo=pandas&logoColor=white)
![Data](https://img.shields.io/badge/data-2003%20%E2%86%92%202026-gold)
![Timeframes](https://img.shields.io/badge/timeframes-M1%20%E2%86%92%20D1-orange)
![Tests](https://img.shields.io/badge/tests-unittest%20%2F%20pytest-brightgreen)
![Last commit](https://img.shields.io/github/last-commit/balaji4621/xauusd-turtle-soup-backtest)
![Repo size](https://img.shields.io/github/repo-size/balaji4621/xauusd-turtle-soup-backtest)

</div>

---

## 📑 Table of Contents

| | |
|---|---|
| [⚡ TL;DR](#-tldr) | The one-paragraph story |
| [🗂️ Repository layout](#️-repository-layout) | Every file in the repo |
| [📦 Final Data Lake](#-final-data-lake-2026-12-27) | The new point-in-time XAUUSD data |
| [🔬 Strategy evolution](#-strategy-evolution--quantitative-discoveries) | Turtle Soup → FVG → Order Block |
| [📊 Results](#-phase-2-performance-with-15-pips-spread-included) | Every backtest table |
| [🚀 How to run](#-how-to-run-the-backtests--utilities) | Commands for all 7 scripts |
| [⚙️ Configuration](#️-strategy-configuration--risk-management-parameters) | Defaults and recommended settings |
| [⚠️ Honest limits](#️-honest-limits) | What these results do and do not prove |

---

## ⚡ TL;DR

- A pure **Turtle Soup Reversal** looked like **+1,371R** on 15-minute data with no costs — and **−2,798R** once a
  realistic **1.5-pip spread** was added (the *Spread Trap*).
- Rebuilt as an **Institutional Trend-Following FVG** model (EMA 50/200 trend filter + 3-bar Fair Value Gap
  pullback entries + 3R targets), it is profitable on **D1 (+251R, 477 trades, 38.2% win rate)** and
  **H4 (+179R, 1,965 trades)** and loses on every timeframe below that.
- A full **point-in-time data lake** (price, macro, CFTC positioning, official release calendar, tick-derived
  intraday bars, features) now lives in [`data_lake/`](data_lake/) — see the [index](data_lake/README.md).

---

## 🗂️ Repository layout

```text
xauusd-turtle-soup-backtest/
├── 🐢 ICT_Turtle_Soup.pine          TradingView Pine v5 strategy + dynamic breakeven stop
├── 🧪 pnl_backtest.py               main engine: FVG Trend system, JSON/CSV trade logs
├── 🧱 orderblock_backtest.py        Order Block + liquidity sweep + ATR stop engine
├── 📈 backtest_ict.py               single-file visual backtester (chart entries)
├── ⚡ batch_backtest.py             multiprocessing sweep across timeframes
├── 🔍 check_date.py                 dataset integrity / timestamp auditor
├── 🧮 strategy_comparison.py        head-to-head FVG vs Order Block benchmark
├── ⚙️  config.json                   strategy + session + data parameters
├── 📁 csv files/                    XAUUSD M1 · M5 · M15 · M30 · H1 · H4 · D1 CSVs
├── 📁 data_lake/                    ★ final point-in-time XAUUSD data (see below)
│   ├── 00_reports/  01_price_daily/  02_macro/  03_positioning/
│   ├── 04_events/   05_intraday/     06_features/  07_research/  08_quality/
│   └── README.md                    file-by-file index: rows, date range, source
├── 🧪 tests/                        unit tests (indicators, data loader)
└── .github/workflows/               CI
```

---

## 📦 Final Data Lake (2026-12-27)

The [`data_lake/`](data_lake/) folder holds the final XAUUSD research data, in reading order:

`00_reports → 01_price_daily → 02_macro → 03_positioning → 04_events → 05_intraday → 06_features → 07_research → 08_quality`

| folder | contents | rows | range |
|---|---|---|---|
| [`00_reports/`](data_lake/00_reports/) | FINAL_REPORT, QUALITY, INTRADAY_QUALITY, LOOKAHEAD, EVENT_STUDY, SOURCES, GAPS, NEEDS_HUMAN, DATA_DICTIONARY… | 12 reports | — |
| [`01_price_daily/`](data_lake/01_price_daily/) | Yahoo daily/weekly/monthly bars, 11 symbols + World Bank monthly gold | 65,438 / 13,521 / 2,996 + 803 | 2003 → 2026 · 1960 → 2026 |
| [`02_macro/`](data_lake/02_macro/) | 23 FRED series + 7 BLS series, each with `available_at_utc` | 85,162 + 1,971 | 2003 → 2026 |
| [`03_positioning/`](data_lake/03_positioning/) | CFTC gold COT (legacy + disaggregated) with real `published_at_utc` | 1,949 + 1,073 + 1,073 | 1986 → 2026 |
| [`04_events/`](data_lake/04_events/) | official release calendar (UTC times) + events calendar with actual values | 870 + 1,997 | 2003 → 2027 |
| [`05_intraday/`](data_lake/05_intraday/) | tick-derived 1m · 5m · 15m · 1h · 4h bars, bid + ask, spread, UTC | 176,713 (1m) | Jun → Nov 2025 |
| [`06_features/`](data_lake/06_features/) | `features_daily` (point-in-time), `available_at`, FOMC + intraday event studies | 6,018 + 87,133 | 2003 → 2026 |
| [`07_research/`](data_lake/07_research/) | 205 screened arXiv papers, 373 repos, learning index | 205 / 373 / 20 | — |
| [`08_quality/`](data_lake/08_quality/) | machine-readable validation results | — | — |

**Full index (rows, dates, sources): [`data_lake/README.md`](data_lake/README.md).**

### Three rules when you use it in a backtest

1. **Point-in-time** — join macro data through `data_lake/06_features/available_at.csv`
   (`available_at_utc <= bar time`), never on `period_date`. `features_daily` already does this (144,432 automated
   cell checks, 0 look-ahead violations).
2. **COT** — use `published_at_utc` (the real CFTC publication time), not `report_date`.
3. **Labels** — `GC=F` is the COMEX front-month future, `GLD`/`IAU` are ETFs, the World Bank series is a monthly
   average: none of it is spot gold.

```python
import pandas as pd

fd = pd.read_csv('data_lake/06_features/features_daily.csv')                 # GC=F daily + PIT macro
m1 = pd.read_csv('data_lake/05_intraday/xau_bars_1m_2025-06_to_2025-11.csv.gz')  # bid/ask bars
ev = pd.read_csv('data_lake/04_events/events_calendar.csv')                 # releases + actuals
```

---

## 🔬 Strategy Evolution & Quantitative Discoveries

### Phase 1 · The "Turtle Soup Reversal" (theoretical vs. realistic)

Initially we tested a pure counter-trend Turtle Soup Reversal (entering immediately on liquidity sweeps).

- **The Illusion:** a 24/7 backtest with no fees showed a massive **+1,371R** on 15-minute data.
- **The Reality:** with a realistic **1.5-pip spread** the performance crashed to **−2,798R** — the stop-loss was
  too tight relative to the spread cost (the *"Spread Trap"*).

### Phase 2 · The Breakthrough — Institutional Trend-Following FVG

To resolve the Spread Trap and trade alongside institutional momentum, the engine was rebuilt:

1. **Trend definition** — longs only when **Fast 50 EMA > Slow 200 EMA** (and the reverse for shorts).
2. **Fair Value Gaps (FVG)** — instead of buying breakouts, place limit orders to buy/sell when price pulls back
   to fill a 3-bar imbalance.
3. **High-timeframe robustness** — on **H4** and **D1** each trade's range is large enough that a 1.5-pip spread
   is negligible.

### 📊 Phase 2 Performance (with 1.5 pips spread included)

| Timeframe | Trades | Win Rate | Total Net Return (R) | Max Drawdown | Profit Factor | Sharpe Ratio | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **D1 (Daily)** | 477 | **38.2%** | **+251.00R** | **18.00R** | **1.85** | **5.91** | 🟢 **Highly Profitable** |
| **H4 (4-Hour)** | 1,965 | **27.3%** | **+179.00R** | **91.00R** | **1.13** | **2.27** | 🟢 **Highly Profitable** |
| **H1 (1-Hour)** | 6,794 | 22.7% | −626.00R | 763.00R | 0.88 | −4.53 | 🔴 Unprofitable |
| **M30 (30-Min)**| 6,817 | 21.3% | −1,021.00R | 1,277.00R | 0.81 | −7.56 | 🔴 Unprofitable |
| **M15 (15-Min)**| 6,816 | 19.9% | −1,388.00R | 1,450.00R | 0.75 | −10.53 | 🔴 Unprofitable |
| **M5 (5-Min)**  | 7,300 | 20.4% | −1,356.00R | 1,420.00R | 0.77 | −9.85 | 🔴 Unprofitable |
| **M1 (1-Min)**  | 7,335 | 14.4% | −3,111.00R | 3,115.00R | 0.50 | −25.87 | 🔴 Unprofitable |

**Key takeaways**

- **Higher timeframes win** — on H4 and D1, structural imbalances (FVGs) reflect institutional order flow rather
  than intraday noise.
- **Spread immunity** — at a 3.0× reward-to-risk target on Daily charts the average trade gain is hundreds of
  pips, so the 1.5-pip spread is harmless.

### Phase 3 · Institutional Order Block & Liquidity Sweep Engine

Combines **liquidity sweep detection** (Turtle Soup sweeps of 20-period swing highs/lows) with **order-block
mitigation** and **ATR volatility stop** protection:

| Timeframe | Trades Identified | Win Rate | Profit Factor | Net Return (R) | Status |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **D1 (Daily)** | 188 | **25.5%** | **1.03** | **+4.00R** | 🟢 **Profitable** |
| **H4 (4-Hour)** | 981 | 15.5% | 0.55 | −373.00R | 🔴 Unprofitable |
| **H1 (1-Hour)** | 3,315 | 10.9% | 0.37 | −1,871.00R | 🔴 Unprofitable |
| **M30 (30-Min)** | 3,906 | 10.1% | 0.34 | −2,322.00R | 🔴 Unprofitable |
| **M15 (15-Min)** | 4,203 | 10.8% | 0.36 | −2,387.00R | 🔴 Unprofitable |
| **M5 (5-Min)** | 4,342 | 10.9% | 0.37 | −2,442.00R | 🔴 Unprofitable |

---

## 🚀 How to Run the Backtests & Utilities

### 0 · Requirements

```bash
pip install -r requirements.txt
```

### 1 · Main PnL Backtest Engine — `pnl_backtest.py`

```bash
# default analysis (3.0R target, 1.5 pip spread)
python pnl_backtest.py

# custom R:R, spread, risk, export the trade log
python pnl_backtest.py --rr 2.5 --spread 20 --risk-usd 200 --export-json results.json
```

### 2 · Multiprocessing Batch Runner — `batch_backtest.py`

```bash
python batch_backtest.py --swing-period 25 --workers 4
```

### 3 · Single-File Visual Backtester — `backtest_ict.py`

```bash
python backtest_ict.py XAUUSD_D1.csv --rr 2.0 --save-plot chart.png --no-show
```

### 4 · Data Integrity & Timestamp Auditor — `check_date.py`

```bash
python check_date.py XAUUSD_D1.csv --start-date 2020-01-01 --end-date 2026-01-01 --export-summary audit.json
python check_date.py --all-files
```

### 5 · Multi-Strategy Benchmark — `strategy_comparison.py`

```bash
python strategy_comparison.py --rr 3.0 --spread 15
python strategy_comparison.py --rr 3.0 --export-json benchmark.json --export-csv benchmark.csv
```

### 6 · Automated Tests

```bash
python -m unittest discover -s tests
```

---

## ⚙️ Strategy Configuration & Risk Management Parameters

| Parameter | Default | Description |
| :--- | :---: | :--- |
| `rr_ratio` | `3.0` | target reward-to-risk for take-profit |
| `spread_points` | `15` | simulated transaction cost (1.5 pips on XAUUSD) |
| `ema_fast` | `50` | fast EMA, trend direction filter |
| `ema_slow` | `200` | slow EMA, long-term trend baseline |

**Recommended settings**

- **Daily / 4-Hour** — `rr_ratio = 3.0` with `spread_points = 15`.
- **1-Hour** — raise the minimum FVG gap height to filter intraday noise.

---

## ⚠️ Honest limits

- These are **backtests**, not live results. No forward test, no slippage model beyond the fixed spread.
- The Daily and H4 edges come from a single instrument over one long bull market; sample sizes are in the tables
  above and no significance test is claimed here.
- `data_lake/00_reports/QUALITY.md` and `INTRADAY_QUALITY.md` list what was validated (and what was not).
- Nothing in this repository is financial advice.

---

<div align="center">

**⭐ If this research is useful, star the repo — and open an issue with your own results.**

</div>
