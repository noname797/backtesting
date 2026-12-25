# Phase 2 | Bhavcopy dataset and source review

25 December 2026 · Version 10 · 1 January 2015 through 23 September 2026

**Private data-quality review only.** This dataset has no Upstox dependency. It contains unadjusted daily records from a public Bhavcopy mirror. The historical membership flags are research candidates. Neither permanent storage rights nor simulation rights for this mirror have been verified. Do not use this package for backtesting, paper trading or redistribution pending clearance. Holdout prices are present for data-quality work. No returns or strategy performance were evaluated.

## Files and coverage

Extract the two price ZIPs into the same directory to obtain 24 annual CSVs under `bars/`. For an index-only audit the members ZIP suffices. The other ZIP lets you trace securities when they leave an index, change identifiers or spend time outside the candidate universe. The audit ZIP contains the evidence, row counts, and file hashes. Read identifiers as text.

| File group | Rows | What it contains |
|---|---:|---|
| members_YYYY.csv | 1,455,155 | Cash rows matching candidate NIFTY 500 membership, with nested 50 and 200 flags |
| other_YYYY.csv | 3,993,832 | Other EQ, BE and BZ rows, including instruments that may be ineligible |
| Combined | 5,448,987 | 4,929,295 EQ, 452,442 BE and 67,250 BZ |

The [pinned public archive](https://github.com/Harikrish0406/nse-equity-bhavcopy-archive/tree/23bbe57c6d83855a00e703f46c8d6760b1953f8b) ends on 23 September 2026. The audit reconciles all 2,906 candidate sessions to the v5 and v6 rosters. Legacy files cover 2015–2023 and UDiFF files cover the remainder. The input contained 6,420,612 records. The export excludes 971,625 records in other series. Coverage therefore does not extend to all possible securities or settlement categories. Index constituents, ETFs and other instruments cannot be reliably distinguished by EQ alone. Do not treat all rows as NSE-listed ordinary shares.

| Candidate index | Matched bars | Member observations without bars |
|---|---:|---:|
| NIFTY 50 | 145,702 | 106 |
| NIFTY 200 | 582,534 | 297 |
| NIFTY 500 | 1,455,155 | 587 |

The indices overlap. The 587 observations in the largest universe comprise 558 pre-listing placeholder rows and 29 unmatched stock dates. They are separate in `missing_members.csv`. No price was imputed. Zero flags mean absence from the reconstructed membership set for that exact cash identity. Membership reconstruction, actual date of dissemination and listing eligibility remain separate checks.

## Data dictionary and checks

- `session` is the exchange trade date in ISO format. `symbol`, `series` and `isin` are the as-reported identity after trimming whitespace. The unique row key is all four fields. Neither ticker nor ISIN alone represents permanent economic continuity.
- `open_inr`, `high_inr`, `low_inr`, `close_inr` are nominal exchange prices. No adjustment for splits, bonus issues, demergers or dividends was applied. The close is the official close field, not the last trade. `volume_shares` is reported traded quantity in units, `traded_value_inr` is reported turnover and `trade_count` is the number of trades.
- `nifty50_candidate`, `nifty200_candidate` and `nifty500_candidate` are binary flags. A value of 1 indicates a date, symbol, series and ISIN match to the retrospective roster. An entry decision would require evidence of earlier availability and a separate eligibility check.
- `source_row` starts at one after the source header. Join on session to `sessions.csv` for the source path and hashes. Source row numbers in the corporate-action evidence instead refer to the [v9 action archive](https://github.com/aswinv90/indian-market-historical-data/blob/c9df03b57263497ff7125e2aa8f61a7a27e457fb/data/CORPORATE_ACTIONS/corporate_actions.csv).
- `qa=pass` means the source date matched, the identifier had the expected shape, prices were positive and internally ordered, and volume, value and trade count were positive. It does not prove liquidity, accuracy of external reporting, full market coverage or trade eligibility.

All 2,906 ZIP inputs matched their SHA-256 and pinned Git blob IDs. No duplicate retained keys or failed row checks were found. A second pass reconciled annual and per-session counts, all 8,718 index-date totals and the traded value bounds implied by volume and the daily range, allowing ₹0.51 for rounding. The two empty review files retain headers. SHA256SUMS covers extracted files, excluding itself. From the extraction directory, run `sha256sum -c SHA256SUMS` on Linux after extracting all three packages.

## Five public-source investigations

### 1. Upstox coverage and discontinuation

Upstox remains a comparison source only. [Historical V3](https://upstox.com/developer/api-documentation/v3/get-historical-candle-data/) and the [backtesting guide](https://upstox.com/developer/api-documentation/backtesting/) describe historical candles. [Instrument documentation](https://upstox.com/developer/api-documentation/instruments/) excludes delisted stocks from the next trading day's instrument file. That alone says nothing conclusive about the availability of individual old candles.

Prior local checks found rejected HDFC, DHFL and two pre-split keys. RELIANCE pre-bonus and two pre-split checks showed transformed data, with rounding in the latter. Six dividend-window bars matched raw data. These examples do not establish a general adjustment rule. [Corporate actions](https://upstox.com/developer/api-documentation/get-corporate-actions/) are ISIN-based and historical completeness remains open. The [API policy](https://upstox.com/developer/api-documentation/api-usage-policy/) permits private long-term retention of API data, but I found no express assurance about post-closure access or surviving rights. It does not license this Bhavcopy package. No login, token, subscription or broker data was used in the build.

### 2. Suspended and delisted securities

- DHFL appears in 1,595 screened rows through 11 June 2021. The [resolution disclosure](https://nsearchives.nseindia.com/corporate/1993_Outcome_of_MC_Meeting_30_June_2021_13082021203542.pdf) addresses extinguishment. The last trade is not liquidation proceeds.
- HDFC appears in 2,112 rows through 12 July 2023, consistent with the [13 July suspension](https://nsearchives.nseindia.com/content/circulars/CML57428.pdf). A successor claim needs separate lot accounting.
- ISEC left the NIFTY 500 on [21 March 2025](https://www.niftyindices.com/Press_Release/ind_prs17032025.pdf). Its EQ row that day remains in the other file. An index deletion is not a trading suspension.
- PEL ends 22 September 2025. PIRAMALFIN first appears 7 November 2025. The absence of a successor bar on 23 October, the hypothetical 30-day threshold, prevents an assumed fill.

### 3. Constituent and TRI licensing alternatives

The [NSE Indices data subscription](https://www.niftyindices.com/offerings/data-subscription) identifies historical and end-of-day constituent products for quantitative research. Public documentation does not establish a free grant, complete point-in-time history or post-termination rights. The [historical portal](https://www.niftyindices.com/reports/historical-data) distinguishes gross TRI from net TRI. The public v8 copies agree on every audited date but lack independent provenance and verified simulation permission. No TRI levels or price-index substitutes are included.

The [NSE research data list](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf) identifies an alternative research channel. It does not by itself license this personal platform. Neither a provider inquiry nor a purchase was made. [NSE website terms](https://www.nseindia.com/static/nse-terms-of-use) expressly restrict simulation and automated collection. [NSE Indices terms](https://www.niftyindices.com/terms-of-use) separately restrict copying and systematic collection. The mirror credits NSE ownership. No public-only permission covering the complete intended workflow was established.

### 4. Corporate actions and payment evidence

Public references support four additional record dates, bringing the post-removal review to 20 of 31 distinct source rows. Eleven remain unresolved. The filing register separates the reported ex-date from record date. The dividend evidence adds dates for ALLCARGO, DALBHARAT and THYROCARE and a dispatch window for EDELWEISS. An issuer payment date does not prove investor receipt. No cash was credited. The two same-symbol split examples ADANIPOWER and KOTAKBANK retain their old and replacement ISINs. The split and successor registers support manual review only.

### 5. Security restrictions

[SRPL circular NSE/CML/75615](https://nsearchives.nseindia.com/content/circulars/CML75615.pdf) discontinues weekly trading from 11 August 2026. In the screened series SRPL appeared on 6, 13, 20 and 27 July and 3 and 10 August, all BZ, with no subsequent row through the cutoff. Keep its absence distinct from zero volume and permanent delisting. The series periods file covers candidate NIFTY 500 members only. BE and BZ require settlement review. The [YES BANK lock-in](https://nsearchives.nseindia.com/corporate/YESBANK_12032023193441_SE_Intimation_on_March_12_2023_signed.pdf) illustrates why a bar cannot prove that a particular holding may be sold. Enforce the 30-calendar-day personal minimum, applicable statutory blocks, FIFO and confirmed delivery separately.

**Phase 2 remains open.** No backtest, execution or strategy evaluation was performed. Keep the data private and outside simulation until usage rights and market-data eligibility are resolved.
