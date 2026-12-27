# INTRADAY QUALITY — ticks, 1-minute bars, timezone proof

## A. Tick layer

- tick-derived 1m bars: 176,713  (2025-06-01 22:00:00+00:00 → 2025-11-27 15:34:00+00:00)
- ticks: 28,971,705 over 129 days; rows with ask < bid: 0

## B. Gaps in the tick-derived 1-minute series

- minutes between the first and last bar: 257,375
- present: 176,713 · missing: 80,662
- explained: weekend/Friday-close 73,560 + daily break 21:00-22:00 UTC 6,180
- **unexplained (other): 922** (0.358% of the range)
- worst days: 2025-07-04=240, 2025-06-19=150, 2025-09-01=150, 2025-08-07=9, 2025-11-24=4, 2025-06-09=3, 2025-06-06=3, 2025-06-04=3, 2025-06-11=3, 2025-06-12=3, 2025-06-16=3, 2025-06-13=3
- these are thin-liquidity days (US holidays: 4 Jul, Juneteenth 19 Jun, Labor Day 1 Sep, Thanksgiving 27 Nov) and the last partial day; the bar simply does not exist when no tick arrived.

## C. Tick-derived 1m vs independent broker M1 bars (Jun–Nov 2025)

- offset -3 h: n=165,552 median |diff|=19.71 bps  corr(1m returns)=-0.0115
- offset -2 h: n=167,242 median |diff|=15.96 bps  corr(1m returns)=0.0053
- offset -1 h: n=169,325 median |diff|=11.33 bps  corr(1m returns)=0.0104
- offset +0 h: n=176,417 median |diff|=0.70 bps  corr(1m returns)=0.9071
- offset +1 h: n=169,264 median |diff|=10.41 bps  corr(1m returns)=0.0998
- offset +2 h: n=167,349 median |diff|=15.81 bps  corr(1m returns)=0.0060
- offset +3 h: n=165,663 median |diff|=19.65 bps  corr(1m returns)=-0.0043
- **best alignment: offset +0 h, median |diff| 0.70 bps, corr 0.9071 (n=176,417)**

## D. Timezone proof — does the volatility jump land on the release minute?

Release times are official (BLS 08:30 ET, FOMC 14:00 ET) converted to UTC; tick times were converted from broker server time (GMT+3 summer / GMT+2 winter) to UTC.

| event | release UTC | release-minute |ret| % | peak minute UTC | minutes after release | peak |ret| % | window median |ret| % |
|---|---|---|---|---|---|---|
| cpi | 2025-06-11 12:30:00+00:00 | 0.2249 | 2025-06-11 12:30:00+00:00 | 0 | 0.2249 | 0.0329 |
| cpi | 2025-07-15 12:30:00+00:00 | 0.0507 | 2025-07-15 12:31:00+00:00 | 1 | 0.1392 | 0.02 |
| cpi | 2025-08-12 12:30:00+00:00 | 0.2892 | 2025-08-12 12:30:00+00:00 | 0 | 0.2892 | 0.0287 |
| cpi | 2025-09-11 12:30:00+00:00 | 0.2504 | 2025-09-11 12:30:00+00:00 | 0 | 0.2504 | 0.027 |
| cpi | 2025-10-24 12:30:00+00:00 | 0.7363 | 2025-10-24 12:30:00+00:00 | 0 | 0.7363 | 0.0253 |
| empsit | 2025-06-06 12:30:00+00:00 | 0.2073 | 2025-06-06 12:30:00+00:00 | 0 | 0.2073 | 0.0253 |
| empsit | 2025-07-03 12:30:00+00:00 | 0.3807 | 2025-07-03 12:30:00+00:00 | 0 | 0.3807 | 0.0278 |
| empsit | 2025-08-01 12:30:00+00:00 | 0.3396 | 2025-08-01 12:30:00+00:00 | 0 | 0.3396 | 0.0264 |
| empsit | 2025-09-05 12:30:00+00:00 | 0.5586 | 2025-09-05 12:30:00+00:00 | 0 | 0.5586 | 0.0324 |
| empsit | 2025-11-20 13:30:00+00:00 | 0.071 | 2025-11-20 13:35:00+00:00 | 5 | 0.1809 | 0.0522 |
| fomc | 2025-06-18 18:00:00+00:00 | 0.1197 | 2025-06-18 18:06:00+00:00 | 6 | 0.1205 | 0.0157 |
| fomc | 2025-07-30 18:00:00+00:00 | 0.0594 | 2025-07-30 18:20:00+00:00 | 20 | 0.0894 | 0.0139 |
| fomc | 2025-09-17 18:00:00+00:00 | 0.1975 | 2025-09-17 18:02:00+00:00 | 2 | 0.2475 | 0.0193 |
| fomc | 2025-10-29 18:00:00+00:00 | 0.1525 | 2025-10-29 18:02:00+00:00 | 2 | 0.2713 | 0.02 |
| ppi | 2025-06-12 12:30:00+00:00 | 0.089 | 2025-06-12 12:30:00+00:00 | 0 | 0.089 | 0.0283 |
| ppi | 2025-07-16 12:30:00+00:00 | 0.0447 | 2025-07-16 12:33:00+00:00 | 3 | 0.1461 | 0.0207 |
| ppi | 2025-08-14 12:30:00+00:00 | 0.2458 | 2025-08-14 12:30:00+00:00 | 0 | 0.2458 | 0.0271 |
| ppi | 2025-09-10 12:30:00+00:00 | 0.165 | 2025-09-10 12:30:00+00:00 | 0 | 0.165 | 0.0197 |
| ppi | 2025-11-25 13:30:00+00:00 | 0.1722 | 2025-11-25 13:30:00+00:00 | 0 | 0.1722 | 0.0234 |

- events with the peak within ±1 minute of the release: **13 of 19**
- median peak distance: 0.0 min
