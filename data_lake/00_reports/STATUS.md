# STATUS — XAUUSD data lake (Phase 2)

Updated: 2026-12-27 (UTC). See `FINAL_REPORT.md` for the task-by-task verdicts.

## Phase 2 waves

| wave | scope | status |
|---|---|---|
| 1 Intraday | HF ticks (28.97M) → 1m/5m/15m/1h/4h bars; broker M1 cross-check 2009-2026 | **partial** (Jun–Nov 2025 only; Dukascopy local collector shipped) |
| 2 Point-in-time | release calendar → available_at → as-of features → automated test | **pass** (0 violations) |
| 3 Daily | 2003→2026 daily bars, cross-check on monthly averages, real COT publication timestamps | **pass** |
| 4 Calendar | events_calendar 1,997 rows + consensus template/importer | **partial** (consensus NULL) |
| 5 Event study | 19 releases, intraday metrics → EVENT_STUDY.md | **partial** (no surprise split) |
| 6 Sources | 78 sources, one status each | **pass** |
| 7 Remaining | EPU collected; holdings/WGC/LBMA/CME/news blocked; Databento estimate ready | **partial** |
| 8 Research | 205 screened, 20 cards, 373 repos reviewed | **pass** |

## What is on disk

- raw 789 MB · clean 377 MB · manifest 383 files (sha256 + retrieved_at each)
- yahoo_bars 81,955 · fred_series 85,162 (23 series) · bls_series 1,971 · cftc_cot 4,095 ·
  fomc_meetings 193 · pink_sheet_monthly 803 · ff_calendar 37 · features_daily 6,018 ·
  event_study_fomc 185
- xau_ticks 28,971,705 · xau_bars_1m 176,713 · 5m 35,419 · 15m 11,807 · 1h 2,953 · 4h 797 ·
  xau_bars_1m_broker 5,889,220
- release_calendar 870 · available_at 87,133 · events_calendar 1,997 · event_study_intraday 19
- arxiv_papers 205 · github_repos 373

## Reports

FINAL_REPORT · STATUS · COVERAGE · QUALITY · INTRADAY_QUALITY · LOOKAHEAD · EVENT_STUDY · SOURCES ·
GAPS · BLOCKED · NEEDS_HUMAN · PHASE0_RECON

## Next actions

1. You: FRED key → ALFRED vintages; run `scripts/local/run_all.py`; allowlist hosts; Databento yes/no.
2. Re-run `python scripts/refresh.py --intraday` after any of them.
