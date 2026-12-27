<div align="center">

# 📦 XAUUSD Data Lake

**Final research data from the 2026-12-27 data-lake run — point-in-time, sourced, validated.**

![Data](https://img.shields.io/badge/price-2003%20%E2%86%92%202026-gold)
![Intraday](https://img.shields.io/badge/intraday-Jun%20%E2%86%92%20Nov%202025-blue)
![Rows](https://img.shields.io/badge/rows-~460k%20%2B%20176k%20bars-informational)
![Checks](https://img.shields.io/badge/look--ahead%20violations-0-brightgreen)

</div>

---

## 🧭 Reading order

```
00_reports → 01_price_daily → 02_macro → 03_positioning → 04_events → 05_intraday → 06_features → 07_research → 08_quality
```

| step | what you learn |
|---|---|
| **00_reports** | start with `FINAL_REPORT.md` (task-by-task verdicts), then `QUALITY.md`, `INTRADAY_QUALITY.md`, `LOOKAHEAD.md`, `EVENT_STUDY.md` |
| **01_price_daily** | what gold did — 11 symbols, daily/weekly/monthly, plus 1960→2026 monthly gold |
| **02_macro** | the drivers — yields, dollar, inflation, payrolls … with `available_at_utc` |
| **03_positioning** | what traders held — CFTC COT with real publication time |
| **04_events** | when the data landed — official release calendar and actual values |
| **05_intraday** | what happened minute by minute — tick-derived bid/ask bars |
| **06_features** | ready-made point-in-time features + event studies |
| **07_research** | 205 screened papers, 373 repos, learning index |
| **08_quality** | the validation numbers as JSON |

> Every file keeps its `source` column. Nothing here is spot gold: `GC=F` is the COMEX front-month future,
> `GLD`/`IAU` are ETFs, the World Bank series is a monthly average. The intraday bars come from a community tick
> export (Tickmill MT5 via Hugging Face, MIT) converted to UTC and cross-checked against an independent M1 feed
> (0.70 bps median, return correlation 0.907).

---

## 📋 File index

| order | folder | file | rows | date range | what it is |
|---|---|---|---|---|---|
| 00 | 00_reports/ | 12 markdown reports |  |  | FINAL_REPORT first, then QUALITY / INTRADAY_QUALITY / LOOKAHEAD / EVENT_STUDY / SOURCES / GAPS / NEEDS_HUMAN |
| 01 | 01_price_daily/ | yahoo_bars_daily.csv | 65438 | 2003-01-01 → 2026-12-24 | Yahoo chart API, 11 symbols; GC=F is a FUTURE, GLD/IAU are ETFs |
| 01 | 01_price_daily/ | yahoo_bars_weekly.csv | 13521 | 2003-01-01 → 2026-12-25 | Yahoo chart API, 11 symbols; GC=F is a FUTURE, GLD/IAU are ETFs |
| 01 | 01_price_daily/ | yahoo_bars_monthly.csv | 2996 | 2003-01-01 → 2026-12-25 | Yahoo chart API, 11 symbols; GC=F is a FUTURE, GLD/IAU are ETFs |
| 01 | 01_price_daily/ | pink_sheet_monthly_gold.csv | 803 | 1960-01-01 → 2026-11-01 | World Bank Pink Sheet monthly averages (Gold $/troy oz) |
| 02 | 02_macro/ | fred_series.csv | 85162 | 2003-01-01 → 2026-12-24 | 23 FRED series; available_at_utc + rule = point-in-time |
| 02 | 02_macro/ | bls_series.csv | 1971 | 2003-01-01 → 2026-11-01 | 7 BLS series; available_at_utc from official release dates |
| 03 | 03_positioning/ | cftc_cot_legacy_futures_only.csv | 1949 | 1986-01-15 → 2026-12-21 | CFTC gold (088691); report_date = as-of, published_at_utc = real publication time |
| 03 | 03_positioning/ | cftc_cot_disaggregated_futures_only.csv | 1073 | 2006-06-13 → 2026-12-21 | CFTC gold (088691); report_date = as-of, published_at_utc = real publication time |
| 03 | 03_positioning/ | cftc_cot_disaggregated_combined.csv | 1073 | 2006-06-13 → 2026-12-21 | CFTC gold (088691); report_date = as-of, published_at_utc = real publication time |
| 04 | 04_events/ | release_calendar.csv | 870 | 2003-01-29 → 2027-11-17 | official BLS/FOMC release dates + times (UTC) |
| 04 | 04_events/ | events_calendar.csv | 1997 | 2003-01-29 → 2027-11-17 | release calendar with actual + previous; consensus NULL until supplied |
| 04 | 04_events/ | fomc_meetings.csv | 193 | 2003-01-29 → 2027-11-17 | FOMC meeting dates |
| 05 | 05_intraday/ | xau_bars_1m_2025-06_to_2025-11.csv.gz | 176713 | 2025-06-01T22:00 → 2025-11-27T15:34 | tick-derived XAUUSD bars, bid+ask OHLC, spread, UTC |
| 05 | 05_intraday/ | xau_bars_5m.csv.gz | 35419 | 2025-06-01T22:00 → 2025-11-27T15:30 | tick-derived XAUUSD bars, bid+ask OHLC, spread, UTC |
| 05 | 05_intraday/ | xau_bars_15m.csv.gz | 11807 | 2025-06-01T22:00 → 2025-11-27T15:30 | tick-derived XAUUSD bars, bid+ask OHLC, spread, UTC |
| 05 | 05_intraday/ | xau_bars_1h.csv.gz | 2953 | 2025-06-01T22:00 → 2025-11-27T15:00 | tick-derived XAUUSD bars, bid+ask OHLC, spread, UTC |
| 05 | 05_intraday/ | xau_bars_4h.csv.gz | 797 | 2025-06-01T20:00 → 2025-11-27T12:00 | tick-derived XAUUSD bars, bid+ask OHLC, spread, UTC |
| 06 | 06_features/ | features_daily.csv | 6018 | 2003-01-02 → 2026-12-24 | GC=F daily features + point-in-time macro as-of joins + release flags |
| 06 | 06_features/ | available_at.csv | 87133 | 2003-01-01 → 2026-12-24 | availability timestamp per series-period (the point-in-time map) |
| 06 | 06_features/ | event_study_fomc_daily.csv | 185 | 2003-01-29 → 2026-12-09 | daily FOMC event study |
| 06 | 06_features/ | event_study_intraday.csv | 19 | 2025-06-06 → 2025-11-25 | 19 CPI/NFP/FOMC/PPI events, intraday metrics |
| 07 | 07_research/ | arxiv_screened.csv | 205 |  | 205 arXiv papers, relevance tier A-D |
| 07 | 07_research/ | github_repos.csv | 373 |  | 373 repos, licence/stars |
| 07 | 07_research/ | learning_resources.csv | 20 |  | 20 learning links (index only) |
| 08 | 08_quality/ | *.json |  |  | machine-readable validation results |


---

## ⚡ Quick start

```python
import pandas as pd

fd  = pd.read_csv('data_lake/06_features/features_daily.csv')                     # GC=F daily + PIT macro
m1  = pd.read_csv('data_lake/05_intraday/xau_bars_1m_2025-06_to_2025-11.csv.gz')  # bid/ask 1m bars
ev  = pd.read_csv('data_lake/04_events/events_calendar.csv')                     # releases + actuals
cot = pd.read_csv('data_lake/03_positioning/cftc_cot_legacy_futures_only.csv')   # positioning
```

## ✅ Rules that matter for a backtest

- **Point-in-time** — join macro data through `06_features/available_at.csv` (`available_at_utc <= bar time`),
  never on `period_date`. `features_daily` already does this (cutoff D 00:00 UTC; 144,432 automated cell checks,
  0 violations — see `00_reports/LOOKAHEAD.md`).
- **COT** — use `published_at_utc` (real CFTC publication time), not `report_date` (as-of Monday/Tuesday).
- **Event times** — `04_events/release_calendar.csv` gives the official date/time in UTC (BLS 08:30 ET,
  FOMC 14:00 ET).
- **Costs** — the `05_intraday` bars carry the real quoted spread (`spread_mean`, `spread_max`, USD).
- **Not included here** — the 28.97M-row tick table and the 5.89M-row 2009–2026 broker M1 file (too large for
  git); they stay in the full lake archive.
