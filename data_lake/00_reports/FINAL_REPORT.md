# FINAL REPORT — Phase 2

Date: 2026-12-27 (UTC) · project: `xau_data/` · all numbers are read off the lake on disk.

## Task scoreboard

| task | verdict | one-line evidence |
|---|---|---|
| 1 · Intraday XAUUSD | **PARTIAL** | 28.97M ticks and 176,713 one-minute bars (Jun–Nov 2025) from a Hugging Face community source; Dukascopy/HistData are unreachable from the sandbox — local collectors + importer shipped, not yet run |
| 2 · Look-ahead audit | **PASS** (for what is collected) | official release calendar → `available_at_utc` for 87,133 rows, as-of joins, automated test: 0 violations in 144,432 cell checks; ALFRED vintages still need your FRED key |
| 3 · Extend + recheck daily | **PASS** | daily bars now 2003-01 → 2026-12 (81,955 rows, 11 symbols); cross-check redone on monthly averages; COT publication timestamps are the real Socrata `:created_at` |
| 4 · Calendar + surprises | **PARTIAL** | 1,997 release rows (CPI, core CPI, NFP, unemployment, AHE, PPI, FOMC) 2008-02 → 2026-12 with official dates/times and actual values; **consensus is NULL** (no source reachable) — template + importer shipped |
| 5 · Event studies | **PARTIAL** | 19 events (CPI 5, NFP 5, FOMC 4, PPI 5) in Jun–Nov 2025, intraday metrics; no consensus → no surprise split; no intraday DXY/yield data |
| 6 · 78 sources accounted | **PASS** | `state/source_account.csv` — 78 rows, counts add to 78 |
| 7 · Remaining data | **PARTIAL** | EPU index collected (FRED, 8,759 rows); GLD/IAU holdings, WGC, LBMA, CME, news still blocked; Databento estimate script ready, no spend |
| 8 · Research + code | **PASS** | 205 papers screened (A 29 / B 46 / C 73 / D 57), 20 paper cards, 373 repos reviewed with licence distribution |

No task is marked PASS where the evidence is missing; the two blocked fronts (ticks from Dukascopy, consensus) are spelled out in `NEEDS_HUMAN.md`.

---

## Task 1 — intraday XAUUSD

**What exists now**

| table | rows | range |
|---|---|---|
| `xau_ticks` (bid, ask, spread, flags) | 28,971,705 | 2025-06-01 22:00 UTC → 2025-11-27 15:34 UTC, 129 days |
| `xau_bars_1m` (bid & ask OHLC, tick_count, spread mean/max) | 176,713 | same window |
| `xau_bars_5m` / `15m` / `1h` / `4h` | 35,419 / 11,807 / 2,953 / 797 | derived from the 1m bars |
| `xau_bars_1m_broker` (MT4 single-sided, tick volume) | 5,889,220 | 2009-03-15 → 2026-01-02 (independent cross-check, 1-minute) |

**Where it came from.** Dukascopy and HistData are off the sandbox allowlist, so the ticks come from a
community upload on Hugging Face (`Snail000/Tickmill-XAUUSD-Ticks`, MIT) and the 1-minute cross-check from
`fokan/xauusd-2009-2026`. Both are unverified community data: they were validated against each other and
against the daily backbone before use.

**Acceptance checks** (`reports/INTRADAY_QUALITY.md`)

- `ask < bid`: **0** rows.
- Gaps: 257,375 minutes in range, 176,713 present. Missing = 73,560 weekend/Friday-close + 6,180 daily
  break (21:00–22:00 UTC summer, 22:00–23:00 UTC winter) + **922 other (0.36%)**, of which 540 are US
  holidays (4 Jul, 19 Jun, 1 Sep) and the rest scattered single minutes. No unexplained block.
- Tick-derived 1m vs the independent broker M1: best alignment **offset 0 h**, median |diff| **0.70 bps**,
  corr(1m returns) **0.907** over 176,417 matched minutes. Every other offset (-3…+3 h) gives corr ≤ 0.10,
  so the timezone conversion is pinned.
- Timezone proof: on the 19 releases in the window the largest 1-minute move lands **within ±1 minute of the
  release minute in 13 of 19 events, median distance 0 minutes** — with 12:30 UTC releases (US summer) and
  13:30 UTC releases (US winter) both landing on the minute.
- Broker timezone proven empirically: server time = UTC+3 during US DST, UTC+2 otherwise (the fokan M1 file
  is New York time, UTC−4/−5 — found by cross-correlation, not assumed).

**What is missing**: May 2003 → May 2025 (Dukascopy) and bid/ask for the older years. The local collector
`scripts/local/run_all.py` (dukascopy-node 1.52.0 pinned, month-by-month, resumable, sha256 manifest) and
the validating importer `import_local.py` are written and tested on a fixture; they cannot run from the sandbox.

## Task 2 — look-ahead audit

- `clean/release_calendar` (870 rows): BLS archive dates for CPI, Employment Situation and PPI
  (2008-02 → 2026-12) at 08:30 ET, FOMC decision dates at 14:00 ET — release times confirmed on the official
  BLS schedule pages.
- `clean/available_at` (87,133 rows, 30 series): one availability timestamp per series-period with the rule
  used: `bls_release` 2,481 · `fred_daily_next_day` 72,761 · `fred_weekly_plus2` 1,251 ·
  `monthly_conservative` 10,002 (PCE, M2, FEDFUNDS, GDP, EPU) · `fallback_pre2008` 638.
- `features_daily` rebuilt (6,018 rows, 2003-01-02 → 2026-12-24) with **as-of joins only** (cutoff D 00:00 UTC)
  plus release-day flags and days-to/since each release from the official calendar.
- `scripts/test_lookahead.py`: 24 macro columns × 6,018 rows = **144,432 cell checks, 0 violations**;
  independent brute-force re-derivation matches (0 mismatches); **6,017 of 6,018 rows changed** vs the
  Phase-1 1-month-lag file. Report: `reports/LOOKAHEAD.md`.
- Delayed/cancelled releases handled: the 2025 shutdown shows up in the calendar (e.g. the September
  Employment Situation released 2025-11-20, no October CPI); the calendar is event-driven, never "one per month".
- **Still missing**: ALFRED vintages (first-release values) — `scripts/collect_alfred.py` is written and
  exits with instructions until `FRED_API_KEY` is set. Until then `monthly_conservative` is a safe upper bound,
  not the true release time.

## Task 3 — daily data

- Daily bars extended: `yahoo_bars` 63,752 → **81,955 rows**; daily now 2003-01-02 → 2026-12-24 for 10 of 11
  symbols. IAU starts 2005-01 (ETF launched Nov 2004 — the 2003-2004 daily request returns "data doesn't exist",
  recorded); `XAUUSD=X` still does not exist on Yahoo.
- Cross-check redone properly (`scripts/validate.py` → `reports/QUALITY.md`): World Bank monthly gold vs the
  **monthly average of daily GC=F closes**; correlation of monthly returns, percentage differences.
- COT: the latest `as_of_date` 2026-12-21 is a **Monday** because the CFTC moved to a **Wednesday and Friday**
  release schedule (release-schedule page fetched: "released at 3:30 p.m. Eastern … now released on Wednesday
  and Friday … Wednesday report = previous Monday, Friday report = previous Wednesday; federal holidays may
  delay by one or two days"). All 1,949 gold weeks now carry the real `published_at_utc` from Socrata
  `:created_at` (e.g. 2026-12-21 → published 2026-12-23T20:30:07Z), so holidays are handled by construction.
- GC=F stays labelled `futures`, GLD/IAU `etf`, DXY `index`, EURUSD/JPY `fx`.

## Task 4 — calendar and surprises

- `clean/events_calendar`: 1,997 rows across 9 metrics — cpi_mom/yoy, core_cpi_mom/yoy, nfp_change_k,
  unemployment_rate_pct, ahe_mom_pct, ppi_mom_pct, fomc_decision — each with release_date, release_time_et,
  release_utc, available_at_utc, actual, previous, consensus (NULL), revised (NULL), source.
- **Consensus: no reachable source.** Nothing was estimated; `data/consensus_template.csv` (1,804 rows) and
  `scripts/import_consensus.py` (validates keys, numbers, requires source + URL) are shipped.
- `actual` = the currently published value (may include later revisions); the first-release value needs
  ALFRED vintages.

## Task 5 — event study

`reports/EVENT_STUDY.md`, `clean/event_study_intraday` (19 events, Jun–Nov 2025).
Returns at −60, −15, +1, +5, +15, +60, +240 min; max up/down and range in 60 min; spread at release vs the
previous hour; first-spike reversal at 15 and 60 min; split by volatility regime; UTC and IST times.

Findings: release-minute mean |return| **0.225%** vs **0.020%** for every other minute (11×, bootstrap 95% CI
0.153–0.315%, n=19); median spread ratio 5.9×; first-spike reversal ~coin flip; no stable sign of the
post-release drift. **No reliable directional pattern** is claimed. Limits: no consensus → no surprise split;
no intraday DXY/UST data; one year only; no rule was fitted so nothing was tested out-of-sample (November is
reported separately as a descriptive check).

## Task 6 — 78 sources

`state/source_account.csv` + `reports/SOURCES.md`: collected 12, blocked_egress 34, manual 11, needs_key 7,
paid 6, forbidden_by_terms 5, index_only 3 = **78**. Two datasets added in Phase 2 (Hugging Face ticks and
fokan M1) are listed separately as additions, not counted in the 78.

## Task 7 — remaining data

- Collected: US EPU daily index via FRED (`USEPUINDXD`, 2003-01 → 2026-12, 8,759 rows) — the FRED route
  replaced the blocked policyuncertainty.com host.
- Still blocked (all recorded with next action): GLD/IAU holdings, WGC reserves/flows, LBMA fixes, CME
  volume/OI/options, gold news headlines, GPR index.
- Databento: `scripts/local/databento_cost_estimate.py` prints the published rates (usage-based $/GB, CME
  futures from $0.50/GB, $125 signup credits, Standard $199/mo, Plus $1,750/mo, Unlimited $4,500/mo; CME
  history from 2010-06-06) and, with a key, calls `metadata.get_cost` for GC ohlcv-1m 2010→today and one month
  of trades. **No credits were spent.**

## Task 8 — research and code

- `research/papers/arxiv_screened.csv`: 205 → tier A 29, B 46, C 73, D 57 (tier = gold in title + finance
  keywords + q-fin/econ/stat category, bonus for out-of-sample / cost mentions).
- `research/papers/paper_cards.md`: 20 cards (abstract-only, confidence LOW, red flags explicit).
- `research/code/REVIEW.md`: licence distribution over 373 repos + a 25-repo shortlist + 25 gold-specific
  repos; nothing executed.
- `research/learning/learning_resources.csv` (20 entries, index only).

## What I need from you

1. `FRED_API_KEY` → ALFRED vintages (first-release values, exact `available_at_utc`).
2. Run `scripts/local/run_all.py` on your PC → Dukascopy 1m bid/ask from May 2003 + ticks around every release.
3. Allowlist hosts (see `NEEDS_HUMAN.md`) for holdings/WGC/LBMA/CME/news/GPR, or say no.
4. A yes/no on Databento credits (estimate script ready).
5. A consensus source (or fill `data/consensus_template.csv`).
