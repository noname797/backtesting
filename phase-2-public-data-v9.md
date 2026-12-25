# Phase 2 | Data permissions and corporate actions across three indices

25 December 2026 · Q97 D, Q98 A, Q99 Yes · Public evidence only

## Licensing decision

[Upstox’s API Usage Policy](https://upstox.com/developer/api-documentation/api-usage-policy/) gives the clearest published permission for personal use. It explicitly permits local storage of raw and normalised API data with no retention limit, private backtesting and personal paper trading. Upstox says private API use requires no separate exchange market data licence. Its policy prohibits sharing the data or giving third parties access, including through free platforms.

**Scope matters.** This permission applies to data obtained through Upstox APIs by an account holder. It does not cover NSE website downloads, public mirrors, TRI copies, other brokers or third-party processing. The present public-only instruction permits evaluating the published terms. No account was accessed, no token was used and no API data was collected. Current public evidence alone does not establish a complete licensed backtest dataset.

The free [read-only Analytics Token](https://upstox.com/developer/api-documentation/analytics-token/) lists historical and fundamentals access. The [historical guide](https://upstox.com/developer/api-documentation/backtesting/) describes daily data from January 2000. [Corporate actions](https://upstox.com/developer/api-documentation/get-corporate-actions/) are searchable by ISIN and include event details, amounts and ratios. The documented start date is a service-level description. It cannot establish coverage for every delisted security. Earlier owner-run checks found old keys rejected and adjusted pre-event bars. Raw execution prices, inactive identifiers, event completeness, original publication times, point-in-time index membership and gross TRI history remain unverified. Avoid double adjustment. No broker has been selected.

| Other source | What the public evidence establishes | Disposition |
|---|---|---|
| [Groww](https://groww.in/trade-api/docs/curl/backtesting) | Documents cash backtesting. [General terms](https://groww.in/terms-and-conditions) restrict copying and entry into databases. | No verified API-specific exception for a durable archive. |
| [Dhan](https://dhan.co/download-centre-pdf/DhanHQ_terms_and_conditions.pdf) | Section 5 grants a limited, revocable API integration licence. Section 15.3 addresses stopping use and deleting copies on termination. [Support](https://dhan.co/support/platforms/dhanhq-api/what-timeframe-data-is-available-through-dhan-s-historical-data-apis/) describes daily history from inception. | Historical data retention and simulation rights remain unclear. The API deletion language alone does not settle ownership of downloaded candles. |
| [Zenodo 7819848](https://zenodo.org/records/7819848) | CC BY 4.0 label. Selected 50 stocks sourced from Yahoo Finance. | Upstream permissions unresolved. The fixed sample would introduce selection risk. |
| [Mendeley hpspb6dmvp.1](https://data.mendeley.com/datasets/hpspb6dmvp/1) | CC BY 4.0 research deposit concerning NIFTY 50 forecasting. | Insufficient for daily three-universe equities or gross TRI. |
| [Figshare 7796507](https://api.figshare.com/v2/articles/7796507) | NSE 500 prices workbook, 2019 deposit. Public metadata returned null licence fields. | No reuse grant verified. No workbook used. |
| [Aswin V archive](https://github.com/aswinv90/indian-market-historical-data/blob/c9df03b57263497ff7125e2aa8f61a7a27e457fb/LICENSE) | Permits attributed personal, non-commercial research subject to its terms. | Candidate-event screening only. Commercial use and upstream rights remain separate. |
| [BSE website policy §8](https://beta.bseindia.com/static/about/website_policy.html) | Restricts copying and reproduction without permission. | Use public notices as references. No BSE archive or replacement execution prices. |

[NSE website terms](https://www.nseindia.com/static/nse-terms-of-use) restrict simulation and automated collection. [NSE Indices terms](https://www.niftyindices.com/terms-of-use) restrict copying and systematic collection. The v8 public TRI agreement remains cross-copy evidence only. The permissions review is an operational assessment, not legal certification. Recheck terms at the time of intended use.

## Three-universe audit

The window spans 2,906 candidate sessions from 1 January 2015 to 23 September 2026. Each archive EQ row was compared with each index's same-date candidate members by symbol and ISIN. The 500 totals reconcile to v8. Counts overlap across indices. The archive includes meetings and other non-cash entries. They are not counts of credited entitlements.

| Universe | Matched source rows | Both keys matched | Dividend labels | Blank record dates | Rows found after removal |
|---|---:|---:|---:|---:|---:|
| NIFTY 50 | 1,004 | 675 | 872 | 334 | 2 |
| NIFTY 200 | 3,840 | 2,649 | 3,182 | 1,416 | 12 |
| NIFTY 500 | 8,637 | 6,038 | 6,908 | 3,739 | 22 |

**Post-removal test.** Assume a purchase on the preceding session. From index removal through the first archive session at least 30 calendar days after purchase, search for the prior symbol or ISIN outside that index. Exclude meeting labels and rows already captured for a current member. The result is 36 index-level observations across 31 distinct source rows. Both identifiers matched for 27 observations, ISIN alone for five and symbol alone for four. A match is a lead. A corporate action can change both keys, an index member may re-enter and a holding can outlast this window. This is a minimum stress check, not complete lifecycle coverage.

The filing review supports 16 of the 31 candidate record dates. Fifteen remain unresolved. Support means that the dated event is corroborated by a filing or notice. It does not establish individual entitlement, tradability or cash availability. A later annual report can verify history retrospectively but cannot supply an earlier decision timestamp.

- **NIFTY 50.** LTIM exited on 30 September 2024. The [issuer filing](https://www.bseindia.com/xml-data/corpfiling/AttachHis/f5c04f4a-a01f-4cb9-9edb-43940471af00.pdf) declares ₹20 per share with record date 25 October, before the hypothetical threshold session of 28 October. The archive used LTM. The ISIN linked the event.
- **NIFTY 200.** [IRB’s BSE notice](https://www.bseindia.com/downloads/UploadDocs/Notices/20260325-58/20260325-58.pdf) gives 30 March 2026 as the ex-bonus date and 1 April as the record date for a one-for-one bonus. The source ISIN mismatch still requires reconciliation.
- **NIFTY 500.** QUESS exited on 11 April 2025. The [Digitide](https://www.bseindia.com/downloads/ipo/202569181314Annexure%20G%20Digitide%20Information%20Memorandum%20June%202%202025.pdf) and [Bluspring](https://www.bseindia.com/downloads/ipo/202569181410Information%20Memorandum.pdf) memoranda identify 15 April as the record date. One archive entry represents two separate one-for-one share entitlements. Track the parent and each resulting security independently.

## Additional issuer and statutory checks

[IRCON’s report](https://www.bseindia.com/xml-data/corpfiling/AttachHis/67a69ed0-be2c-4fe7-b18a-c03b45750cbb.pdf) confirms the split took effect in exchange prices on 3 April 2020, with a 7 April record date and corporate credit completed on 8 April. The archive first showed the new ISIN on 8 April. [Tech Mahindra](https://www.bseindia.com/bseplus/AnnualReport/532755/5327550316.pdf) and [Avanti Feeds](https://www.bseindia.com/bseplus/AnnualReport/512573/5125730319.pdf) confirm combined splits and bonuses. A single provider label can omit an economically material component.

**Q99 is recorded in the requirements.** Apply both locks to the affected quantity. The personal FIFO rule across all personal accounts remains in force for 30 calendar days with no exceptions. An external exemption cannot shorten it. The [YES BANK issuer disclosure](https://nsearchives.nseindia.com/corporate/YESBANK_12032023193441_SE_Intimation_on_March_12_2023_signed.pdf) identifies a three-year lock on 75% of qualifying holdings and an exemption below 100 shares. The [BSE-hosted discussion](https://www.bseindia.com/xml-data/corpfiling/AttachHis/e81b7c24-cafe-4b01-95e7-e97a7d6a1594.pdf) supports the scheduled release. Verify the affected population, legal aggregation basis, rounding and actual depository release. Do not project the personal FIFO aggregation rule onto a statutory threshold. Block sales with unresolved eligibility.

## Evidence and outstanding work

The CSVs contain audit flags, dates, aggregate counts, source links and source row numbers. Row numbers start at 1 after the header of the [pinned corporate-action file](https://github.com/aswinv90/indian-market-historical-data/blob/c9df03b57263497ff7125e2aa8f61a7a27e457fb/data/CORPORATE_ACTIONS/corporate_actions.csv). The accompanying licence credits Aswin V. The input manifest fingerprints v5 and v6 rosters, removal checks and the action source. Multiple rows per date require inspection. The duplicate-row report excludes meetings and does not detect every compound description. The evidence contains no raw price files, broker responses or return series.

**Phase 2 remains open.** No public-only source reviewed here clears all required rights and coverage. Preserve the holdout. The outstanding checks are public use permissions for membership and TRI, inactive-security and unadjusted price history, unresolved event dates and identity mappings, credited shares and cash, and point-in-time listing eligibility. No backtest, live connection, subscription or external inquiry was initiated.
