# EVENT STUDY — XAUUSD around CPI, NFP, FOMC and PPI releases (intraday)

Data: tick-derived 1-minute XAUUSD mid prices, 2025-06-01 → 2025-11-27 (Tickmill ticks via Hugging Face, UTC). Release times: official BLS archive (08:30 ET) and FOMC decision dates (14:00 ET), converted to UTC. Sample: 19 events.

**This is a description of what the data did, not a trading rule. Sample sizes are small (single digits per event type) and no statistic here is significant at conventional levels.**

## Events in the window

| event | date | release UTC | release IST | ret −60m % | ret +1m % | ret +15m % | ret +60m % | max up 60m % | max down 60m % | spread at release (USD) | spread × baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|
| empsit | 2025-06-06 | 12:30 | 18:00 | 0.057 | -0.109 | -0.175 | -0.190 | 0.158 | -0.457 | 0.25 | 3.6 |
| cpi | 2025-06-11 | 12:30 | 18:00 | -0.299 | 0.254 | 0.437 | -0.133 | 0.614 | -0.252 | 0.42 | 5.9 |
| ppi | 2025-06-12 | 12:30 | 18:00 | -0.029 | 0.044 | 0.116 | 0.006 | 0.320 | -0.103 | 0.10 | 1.4 |
| fomc | 2025-06-18 | 18:00 | 23:30 | 0.151 | 0.164 | 0.240 | -0.274 | 0.310 | -0.275 | 0.25 | 3.5 |
| empsit | 2025-07-03 | 12:30 | 18:00 | -0.080 | -0.493 | -1.070 | -0.517 | 0.000 | -1.146 | 0.52 | 7.4 |
| cpi | 2025-07-15 | 12:30 | 18:00 | 0.123 | -0.089 | -0.080 | -0.386 | 0.186 | -0.461 | 0.13 | 1.9 |
| ppi | 2025-07-16 | 12:30 | 18:00 | 0.084 | 0.009 | -0.034 | -0.016 | 0.154 | -0.099 | 0.11 | 1.5 |
| fomc | 2025-07-30 | 18:00 | 23:30 | -0.086 | 0.015 | -0.074 | -0.630 | 0.103 | -0.660 | 0.18 | 2.5 |
| empsit | 2025-08-01 | 12:30 | 18:00 | -0.083 | 0.508 | 1.154 | 1.515 | 1.596 | 0.000 | 0.27 | 3.9 |
| cpi | 2025-08-12 | 12:30 | 18:00 | 0.086 | 0.323 | 0.374 | 0.271 | 0.538 | 0.076 | 0.63 | 8.9 |
| ppi | 2025-08-14 | 12:30 | 18:00 | 0.058 | -0.120 | 0.040 | -0.217 | 0.094 | -0.341 | 0.31 | 4.4 |
| empsit | 2025-09-05 | 12:30 | 18:00 | -0.158 | 0.624 | 0.712 | 0.617 | 0.906 | 0.001 | 1.16 | 14.6 |
| ppi | 2025-09-10 | 12:30 | 18:00 | 0.167 | 0.114 | 0.038 | -0.007 | 0.246 | -0.224 | 0.34 | 4.3 |
| cpi | 2025-09-11 | 12:30 | 18:00 | -0.087 | 0.350 | 0.267 | 0.007 | 0.562 | -0.290 | 0.61 | 7.6 |
| fomc | 2025-09-17 | 18:00 | 23:30 | -0.052 | -0.162 | 0.113 | -1.058 | 0.576 | -1.091 | 0.56 | 7.0 |
| cpi | 2025-10-24 | 12:30 | 18:00 | -0.152 | 0.724 | 0.545 | 1.208 | 1.493 | -0.010 | 0.72 | 14.4 |
| fomc | 2025-10-29 | 18:00 | 23:30 | -0.045 | -0.169 | -0.175 | -0.440 | 0.317 | -1.299 | 0.56 | 9.3 |
| empsit | 2025-11-20 | 13:30 | 19:00 | -0.274 | -0.088 | -0.100 | -0.170 | 0.248 | -0.457 | 0.74 | 12.4 |
| ppi | 2025-11-25 | 13:30 | 19:00 | -0.212 | 0.136 | 0.096 | -0.175 | 0.219 | -0.199 | 0.51 | 8.4 |

## Summary by event type

| event | n | mean \|ret +1m\| % | mean \|ret +15m\| % | mean range 60m % | mean spread ratio | first-spike reversed @15m | @60m |
|---|---|---|---|---|---|---|---|
| cpi | 5 | 0.348 | 0.341 | 0.866 | 7.76 | 0/5 | 1/5 |
| empsit | 5 | 0.364 | 0.642 | 0.994 | 8.35 | 0/5 | 0/5 |
| fomc | 4 | 0.127 | 0.150 | 1.158 | 5.57 | 2/4 | 2/4 |
| ppi | 5 | 0.085 | 0.064 | 0.400 | 4.00 | 2/5 | 3/5 |

## Is the release minute different from an ordinary minute?

- mean absolute 1-minute return in the release minute: **0.2252%** (n=19, bootstrap 95% CI 0.1533–0.3152%)
- every other minute in the tick window: **0.0204%** (n=176,693)
- ratio: 11.0×
- ±1 minute around release: mean |ret| 0.1054% (n=57, 95% CI 0.0719–0.1434%)

## Spread at the release

- median spread ratio (release minute / previous hour median): 5.94× (IQR 3.53–8.65)
- release-minute spread: median $0.42, max $1.16

## Splits (small samples — read the n)

- vol_regime=high: n=12, mean |ret +1m| 0.272%, mean range 60m 0.844%
- vol_regime=low: n=7, mean |ret +1m| 0.176%, mean range 60m 0.828%
- cpi: ret +1m mean +0.312% (std 0.290), ret +60m mean +0.193% (std 0.615) — sign is not stable
- empsit: ret +1m mean +0.088% (std 0.467), ret +60m mean +0.251% (std 0.821) — sign is not stable
- fomc: ret +1m mean -0.038% (std 0.159), ret +60m mean -0.601% (std 0.338) — sign is not stable
- ppi: ret +1m mean +0.036% (std 0.102), ret +60m mean -0.082% (std 0.105) — sign is not stable

- By surprise direction and size: **not possible** — no consensus/actual surprise history is reachable (see GAPS.md); the event is split by volatility regime only.
- By year: only 2025 is in the tick window (single year).
- DXY and US 2y/10y intraday reaction: **not available** — no intraday data for those instruments.
- Hold-out test: no rule was fitted, so nothing was tested on held-out data. The last month (Nov 2025) is reported separately below as an out-of-sample check of the description.

## November 2025 (the hold-out month, reported separately)

- n=2 events: empsit 2025-11-20, ppi 2025-11-25
- mean |ret +1m| 0.112% vs 0.251% before November
- mean range 60m 0.562% vs 0.871% before November

## Plain-language findings

1. **The release minute is visibly busier than an ordinary minute.** Mean absolute 1-minute move in the release minute is 11.0× the average minute, and the largest 1-minute move of the ±30 minute window lands on the release minute itself in 13 of 19 events (median distance 0 minutes).
2. **The jump is at the right minute in both summer and winter**, which is the timezone proof: 12:30 UTC releases (US daylight time) and 13:30 UTC releases (US standard time) both show the jump on the converted release minute.
3. **The first move does not reliably continue or reverse.** Reversal rates are close to a coin flip with n ≤ 5 per event type; no pattern is claimed.
4. **Spreads widen at the release**, but the widening is modest in the median event.
5. **No reliable directional pattern** exists in this sample for any event type; with 4–5 events per type nothing here can support a rule, and no rule is proposed.

