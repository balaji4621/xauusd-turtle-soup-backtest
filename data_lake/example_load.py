#!/usr/bin/env python3
"""Quick check that the data lake loads and show a few numbers.

    python data_lake/example_load.py

Reads the CSVs from this folder (no network, no extra dependencies beyond pandas).
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent


def main():
    fd = pd.read_csv(HERE / "06_features" / "features_daily.csv")
    m1 = pd.read_csv(HERE / "05_intraday" / "xau_bars_1m_2025-06_to_2025-11.csv.gz")
    ev = pd.read_csv(HERE / "04_events" / "events_calendar.csv")
    cot = pd.read_csv(HERE / "03_positioning" / "cftc_cot_legacy_futures_only.csv")
    px = pd.read_csv(HERE / "01_price_daily" / "yahoo_bars_daily.csv")

    print("features_daily :", len(fd), "rows", fd["date"].min(), "->", fd["date"].max())
    print("  macro cols   :", sum(c.startswith("macro_") for c in fd.columns),
          "| FOMC days:", int(fd["is_fomc_release_day"].sum()))
    print("xau_bars_1m    :", len(m1), "bars", m1["bar_open_utc"].min(), "->", m1["bar_open_utc"].max())
    print("  median spread:", round(float(m1["spread_mean"].median()), 3), "USD")
    print("events_calendar:", len(ev), "rows | metrics:", ev["metric"].nunique())
    print("cftc_cot       :", len(cot), "weeks", cot["report_date"].min(), "->", cot["report_date"].max())
    print("yahoo_bars_daily:", len(px), "rows |", px["symbol"].nunique(), "symbols")
    gcf = px[px["symbol"] == "GC=F"]
    print("  GC=F daily   :", len(gcf), "bars", gcf["bar_open_utc"].min()[:10], "->", gcf["bar_open_utc"].max()[:10])

    # point-in-time check: a CPI value must only appear after its release
    cpi = pd.read_csv(HERE / "06_features" / "available_at.csv")
    cpi = cpi[cpi["series_id"] == "CPIAUCSL"].tail(1)
    print("last CPI available_at_utc:", cpi["available_at_utc"].iloc[0],
          "(period", cpi["period_date"].iloc[0] + ") — join on this, not on period_date")


if __name__ == "__main__":
    main()
