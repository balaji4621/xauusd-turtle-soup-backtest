# LOOK-AHEAD AUDIT

Automated test: `python scripts/test_lookahead.py`

- features_daily rows: 6018 (2003-01-02 → 2026-12-24)
- macro columns tested: 24
- cell checks: 144432
- **violations (value published after the row timestamp): 0**
- mismatches vs an independent brute-force as-of re-derivation: 0
- rows changed vs the Phase-1 1-month-lag file: 6017 of 6018 common rows

## Rule used
Every feature row dated D uses only observations with `available_at_utc <= D 00:00:00Z`.
Availability comes from `clean/available_at` (per series + period):
- BLS series: official archive release date at 08:30 ET (CPI, core CPI, payrolls, unemployment, AHE, PPI)
- FOMC flags: decision date at 14:00 ET
- FRED daily market series: value for date D available D+1 00:00 UTC
- FRED weekly (WALCL): period + 2 days; monthly/quarterly without an official date: month+2 (quarter+3)
- BLS before the archive start (2008-02): month+2 fallback

## What changed vs Phase 1
Phase 1 joined FRED daily values on the same calendar date and shifted monthly series by +1 month, with `available_at_utc = NULL`. The PIT rebuild replaces both: daily values are now used one day later (the value is published after that day's close) and monthly series switch on their real release date.
