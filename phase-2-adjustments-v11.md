# Phase 2 | Bhavcopy adjustments and licensing

25 December 2026 · Revision 11 · Private QA window from 1 January 2015 to 23 September 2026

**Keep the raw bars unchanged.** In all 292 sampled events the ex-date Bhavcopy previous-close field equalled the preceding session’s nominal close. Using that field alone to measure a split or bonus gap would treat a change in share units as a price move. This is a field comparison only. No strategy, returns or holdout performance were evaluated.

## 1. Corporate actions

The private action_factors.csv joins the [pinned action archive](https://github.com/aswinv90/indian-market-historical-data/blob/c9df03b57263497ff7125e2aa8f61a7a27e457fb/data/CORPORATE_ACTIONS/corporate_actions.csv) to the [Bhavcopy sample](phase-2-bhavcopy-v10.md). It combines dated identifier transitions from v8 with matched bonus events from v9. It covers a subset of events, without a claim of completeness even for index members. Source rows start at one after the header. A plus sign joins distinct source rows for the same event.

| Candidate event | Unique dates per security, summed |
|---|---:|
| Split alone | 100 |
| Bonus alone | 183 |
| Both on one date | 9 |
| Total | 292 |

For a split from face value A to B and a bonus of X additional shares per Y post-split shares, the theoretical gross quantity multiplier is (A/B) × (1 + X/Y). An absent component contributes one. The price multiplier is its reciprocal. All 292 rational products passed the inverse check and all ex-date and cash ISIN pairs were unique. The arithmetic cannot validate the entitlement terms.

- [BAJAJFINSV](https://nsearchives.nseindia.com/content/circulars/FAOP53644.pdf) illustrates why both components matter. Five shares followed by one bonus per share imply ten shares per original on 13 September 2022. [EASEMYTRIP](https://nsearchives.nseindia.com/corporate/EASEMYTRIP_23112022115357_OutcomeofBoardMeeting23.11.2022.pdf) and [360ONE](https://nsearchives.nseindia.com/corporate/360ONE_03032023161607_AllotmentofBonusSharesFinalsigned.pdf) provide further checks on combined issuance.
- The 8KMILES event on 10 October 2016 appears under SECURKLOUD in the action source. One row describes both components. Its candidate quantity factor is 8/3. The ex-date cash ISIN differs from the archive identifier. Keep it under review.
- excluded_bonus.csv removes three debenture events from equity multiplication, [NTPC in 2015](https://nsearchives.nseindia.com/content/press/27032015.htm) and BRITANNIA in 2019 and 2021. Separate economic entitlements remain unresolved.
- Source identity compares the archive to the ex-date cash row. Both fields agreed for 191 events, eight matched on ISIN alone and 93 require ISIN review. A replacement identifier can first appear after the ex-date. The file carries both session identifiers. Forty split records have matching date evidence from v8 and 29 face-value ratios passed the v7 comparison. These checks can overlap.
- Each candidate requires dated terms and identity confirmation. For research as of a given session, only confirmed actions effective and known by then may change earlier observation units. Preserve nominal execution prices and actual traded volume. Do not infer share delivery, fractional cash, dividend credits, successor tradability or holding-period resets from a factor. Announcement timestamps and entitlement histories remain incomplete.

## 2. Broker-independent rights

| Public evidence | What it supports | Remaining limitation |
|---|---|---|
| [NSE research data list](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf) and [website terms](https://www.nseindia.com/static/nse-terms-of-use) | Separate routes for public reports, large historical EOD requests and security masters | Website restrictions include simulation. Public mirror access does not settle underlying rights. Research eligibility and permanent retention remain open. |
| [Global Datafeeds historical API](https://globaldatafeeds.in/global-datafeeds-apis/global-datafeeds-apis/rest-api-documentation/gethistoryaftermarket-2/) and [terms](https://globaldatafeeds.in/terms-and-conditions/) | Backtesting is described and AdjustSplits can be disabled. Strongest vendor lead here for reproducing nominal prices. | Subscriber restrictions apply. Confirm bonus handling, inactive securities, offline use and retention after termination before reliance. |
| [TrueData API](https://www.truedata.in/market-data-apis) and [IEOD guidance](https://feedback.truedata.in/topic/ieod-data-file) | Backtesting use is described. IEOD guidance describes adjustment for splits and bonuses. | Raw daily equivalence and surviving archive rights unverified. Do not apply a second adjustment to already adjusted bars. |
| [NSE Indices data subscription](https://www.niftyindices.com/offerings/data-subscription) and [terms](https://www.niftyindices.com/terms-of-use) | Separate route for index data | Historical membership, NIFTY 200 gross TRI and the 50 and 500 benchmarks each need coverage and permitted-use evidence. A cash-market licence alone cannot establish these rights. |

No complete free public licence was established for persistent storage and simulation across all inputs. Vendor documentation was reviewed without purchasing data or contacting providers. No broker access is required for this audit. Keep the raw packages private and simulation on hold. Do not substitute price indices or current memberships.

## 3. Listing eligibility

listing_review.csv contains 127 notice-specific ISIN checks. [CML73797](https://nsearchives.nseindia.com/content/circulars/CML73797.pdf) admitted 106 permitted-to-trade securities from 20 April 2026. First observations on or after that boundary numbered 99 on 20 April, five on 21 April and two on 22 April. None matched candidate members from that boundary through the cutoff. First observation can lag permission.

The other checks cover ten withdrawals from 26 October 2023 under [CML58560](https://nsearchives.nseindia.com/content/circulars/CML58560.pdf) and eleven planned for 2 May 2023 under [CML56237](https://nsearchives.nseindia.com/content/circulars/CML56237.pdf). [CML56527](https://nsearchives.nseindia.com/content/circulars/CML56527.pdf) continued three of the eleven. Repeated ISINs across notices must be counted once per session.

listing_flags.csv isolates 951 historical candidate NIFTY 500 rows for listing review. None carried a NIFTY 50 or 200 flag. SPICEJET accounts for 688, KENNAMET 246 and KIRLFER 17. [CML41893 as reproduced](https://noticeblue.com/circulars/05a7caa0-0b14-4f24-8e22-5a9b067a7b26) places SpiceJet’s permitted admission on 19 August 2019, before the flagged December 2019 to September 2022 span. Check intervening status changes before classifying any row. A later withdrawal alone cannot prove earlier status. [Force Motors](https://nsearchives.nseindia.com/annual_reports/AR_24933_FORCEMOT_2023_2024_13082024203241.pdf) reports listing from 14 February 2024, preceding its 243 candidate rows starting in September 2025. This limited screen cannot certify all other rows.

## 4. Post-removal events

filing_review.csv now has date evidence for 21 of 31 candidates. [Vesuvius India](https://www.vesuviusindia.in/en/investors/shareholder-information/dividend-history.html) supports 27 April 2016 as the record or cut-off date. Its 4 May AGM provides no payment confirmation. [Sanofi](https://www.sanofi.com/assets/countries/india/docs/Investors/investor-information/stock-exchange-announcement-and-disclosures/2022/dividend-agm-date-book-closure-date.pdf) gives a 16–26 April 2022 book closure. No single record date was inferred. Ten dates remain open. The v10 successor observations still lack proof of account-level delivery and availability to sell.

## 5. Calendar

calendar.csv partitions 4,284 dates into 2,906 observed sessions including 11 weekend sessions and 1,378 other dates. Through 23 September 2026 the 2026 dates agree with the [scheduled holidays](https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf), [15 January election closure](https://nsearchives.nseindia.com/content/circulars/CMTR72260.pdf) and [1 February Sunday session](https://nsearchives.nseindia.com/content/circulars/CMTR72349.pdf). Earlier years reconcile internally to the [same archive](https://github.com/Harikrish0406/nse-equity-bhavcopy-archive/tree/23bbe57c6d83855a00e703f46c8d6760b1953f8b). Independent exchange reconciliation remains open for 2015–2025. A market session does not establish individual security tradability.
