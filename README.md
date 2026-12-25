# Indian equity market data research

Phase 2 examines historical identifiers, corporate actions, calendars and data permissions for NSE cash equities. The candidate window is 1 January 2015 through 23 September 2026. No strategy performance has been evaluated.

- [Adjustment factors, listing checks and licensing](phase-2-adjustments-v11.md)
- [Bhavcopy dataset specification and QA](phase-2-bhavcopy-v10.md)
- [Corporate actions and permissions](phase-2-public-data-v9.md)
- [Benchmark and security continuity checks](phase-2-public-data-v8.md)
- [Historical constituents through 2023](phase-2-constituents-v5.md) and [2024–2026 extension](phase-2-constituents-v6.md)
- [Optional local historical candle checker](upstox-check/README.md)

These reports describe a private data-quality audit. References to data packages and CSVs describe the audit inputs and outputs. Market data, personal requirements, credentials and private evidence packages are excluded from this branch. Later reviews supersede earlier conclusions. Raw data use for simulation remains unresolved.

Run the offline tests with Python 3.10 or later using `python3 -B upstox-check/test_check.py`. The tests require no API credentials.
