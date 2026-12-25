# Upstox daily candle check · revision 7

Use your existing October 2024 reports in the private nse folder. For the dividend comparison run the commands below instead of the default full sample.

```sh
python3 -I -B check.py --reference-dir nse --dividends-only --offline
python3 -I -B check.py --reference-dir nse --dividends-only
```

The first checks the six local instrument/date references. The second uses two read-only requests for LTIM and ELECON. Keep the token local and enter it only at the hidden prompt. Raw equality, subtracting the declared cash amount and proportional adjustment against the prior close are tested independently. A price fit alone cannot establish the dividend payment date. Share only diagnostic labels and counts.

Run `python3 -I -B check.py --reference-dir nse --splits-only` for the four previously supplied split reports. This uses just two GET requests. Only the current identifiers are queried, so two direct observations plus two provisional historical dates are expected. REVIEW remains appropriate for any difference from raw NSE data.

The diagnostic tests each earlier open, high, low and close against exactly one fifth of the original price. It reports mismatching field initials, a bound on the largest absolute discrepancy and which nearest-price increments could explain all four values simultaneously. A tie allows either adjacent grid point. The 1, 5 and 10 paisa grids are exploratory. Agreement does not establish a provider policy or a historical trading tick. No tolerance changes the score.

Volume labels compare Upstox with the same session's NSE traded quantity. `match` means equal, `2x-NSE` means exactly double, `5x-NSE` means exactly five times, and `different` covers other discrepancies. Price and volume checks are independent. A half-scale price with double volume remains REVIEW because it differs from raw trading data. An exact raw score of 1/2 can therefore coexist with a consistent bonus adjustment. No additional dates or requests are required.

For the RELIANCE bonus, put one report per session (25 and 28 October 2024) directly in a private folder. Use either the original ZIP containing a single CSV or the CSV itself for each date. Nested directories are skipped. Inspect the reports without credentials using `python3 -I -B check.py --reference-dir nse --bonus-only --offline`. Once both dates show loaded, omit `--offline` for one historical request. This mode blocks the token prompt if either date is missing. Windows users can replace `python3` with `py -3`.

Revision 3 identifies failed requests by number, sample and error category. An isolated timeout, dropped connection, incomplete read or invalid JSON response is marked REVIEW. The checker skips that request and proceeds to the next sample without retrying. Two consecutive such failures stop the run. DNS, TLS, permission and rate-limit failures stop immediately. An INCOMPLETE summary counts observations only. Do not infer missing market history from interrupted requests. Report only the diagnostic lines and summary.

This one-off Phase 2 check runs in a terminal on your own device. It needs Python 3.10 or newer and uses only the standard library. No packages, trading app, account queries or broker subscriptions are required by the checker.

**Revoke any token previously shared.** Open Upstox Developer Apps → Analytics → Revoke. Generate a fresh [Analytics Token](https://upstox.com/developer/api-documentation/analytics-token/) there only when ready. Use the read-only Analytics Token. Keep it private. The checker cannot verify the token type without additional access.

## Run

Extract the ZIP into a private folder outside cloud sync. Open a terminal in the extracted folder containing `check.py`. Avoid shared terminals, session recordings, clipboard syncing and screen sharing. The first two commands are offline. The last command contacts Upstox.

**Windows**

```powershell
py -3 -I -B check.py --list
py -3 -B test_check.py
py -3 -I -B check.py
```

**macOS or Linux**

```sh
python3 -I -B check.py --list
python3 -B test_check.py
python3 -I -B check.py
```

If your launcher is named `python`, use that in place of `py -3` or `python3` after confirming the version. Run the live check only after all tests pass. Enter your fresh token at the hidden prompt, then press Enter. Clear the clipboard if used. Never put the token into a command, file, chat, screenshot or environment variable. Revoke it afterwards if this is its only use.

The checker makes at most 12 HTTPS GET requests to the daily historical candle endpoint on `api.upstox.com`. It waits between requests and never follows redirects or retries. It uses your system’s trusted certificates. It writes no output files and prints no tokens, raw candles, server bodies or account data. Output includes public sample names, dates, diagnostic labels and counts. No results are uploaded. The process holds the token and responses in memory during the run.

## Optional comparison with NSE

**Highest-priority comparison.** Use [NSE cash-market reports](https://www.nseindia.com/all-reports) you are permitted to use. Select the CM UDiFF Common Bhavcopy Final files for 19 and 22 September 2025 (ADANIPOWER), and 13 and 14 January 2026 (KOTAKBANK). To check the RELIANCE bonus, include 25 and 28 October 2024. These six files cover both sides of all three actions. Partial sets work too.

For a run with those extracts, use `python3 -I -B check.py --reference-dir nse` on macOS/Linux or `py -3 -I -B check.py --reference-dir nse` on Windows. Run this in place of the final command above. Without references, the default command still checks API errors and dates.

Use one permitted, unmodified report per trading day in a separate local folder named `nse`. This option reads top-level ZIP and CSV files regardless of extension case. Keep personal statements and unrelated files elsewhere.

- Both legacy NSE CSV with ISIN and UDiFF CSV are supported. Series must be EQ. Legacy dates use DD-MMM-YYYY, UDiFF dates use YYYY-MM-DD. Older files lacking ISIN require independent identity verification and cannot be used here.
- The key is ISIN plus Indian session date. Duplicate references stop the check. A missing reference remains unverified. The checker does not authenticate your CSVs or determine historical instrument eligibility.
- Comparisons are exact. A half-scale or one-fifth-scale label means that multiplying **all four** returned prices by two or five reproduces the same-day reference prices. Any mismatch warrants review, including rounding, revisions and possible back-adjustments. Never infer a split from adjacent closing prices alone.

## Interpret results

| Output | Meaning |
|---|---|
| structure OK | Expected dates and basic bar checks passed for that request. The dates are test hypotheses. Valid shapes alone cannot establish pricing accuracy. |
| REVIEW | Check missing or additional dates, nonpositive volume, invalid prices, inconsistent overlaps, rejected requests or reference differences. Extra dates on a changed ISIN can indicate linked history. Do not merge both copies. |
| HTTP 400 | Only [documented V3 codes](https://upstox.com/developer/api-documentation/v3/get-historical-candle-data/) are shown when recognized. UDAPI100011 means the key was unrecognized. UDAPI1021 concerns its format. Missing or unknown codes leave the cause unresolved. |
| Additional pre-split dates | Only two specified dates can be linked provisionally. A date returned by both keys counts once in the direct total. Never treat a replacement key as proof of the old security’s price. |
| Direct and replacement reference matches | The denominator counts only comparable unique observations. The replacement comparison uses the original ISIN in the pre-split NSE file. Conflicting overlaps are excluded. Without comparable records the result is “not tested”. |
| Stopped | Check local access, token status, network or files. Permission errors, redirects and rate limits stop the run. Do not disable TLS verification or retry rapidly. |

Exit 0 means all requested structural checks and any supplied comparisons passed. Exit 1 means review is necessary. Exit 2 means the run stopped. A partial run cannot validate coverage. No outcome approves a source for backtesting.

Keep all raw market data and credentials private under the [Upstox usage policy](https://upstox.com/developer/api-documentation/api-usage-policy/). For follow-up, report only which tests need review, aggregate counts and generic error categories. No screenshots, CSVs, HTTP payloads or credentials are needed.
