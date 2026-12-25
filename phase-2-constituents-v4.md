# Phase 2 | Daily membership and gross TRI evidence

**29 April 2016 through 30 November 2021, inclusive.** Version 4 extends the earlier daily replay to the common external snapshot window. The January 2015 reconstruction target is unchanged. All rows are provisional. No continuous interval has passed Q91. This review covers source feasibility only. No trades, returns, weights or strategy tests were calculated.

## Daily reconstruction

| Index | Sessions | Repeated member rows | Matched cash identifiers | BE or BZ reviews | Complete external comparisons |
|---|---:|---:|---:|---:|---:|
| NIFTY 50 | 1,385 | 69,604 | 69,604 | 0 | 1 of 12 |
| NIFTY 200 | 1,385 | 278,028 | 278,028 | 551 | 17 of 23 |
| NIFTY 500 | 1,385 | 693,885 | 693,882 | 2,494 | 3 of 12 |

Member counts include repeated dates and overlapping indices. The 50 contained 51 securities on 354 dates, the 200 contained 201 on 1,028 dates, and the 500 contained 501 throughout. The additional Tata Motors DVR security explains the extra line in the opening sets. No extra line was discarded to enforce a target count.

- The [pinned archive](https://github.com/Harikrish0406/nse-equity-bhavcopy-archive/tree/23bbe57c6d83855a00e703f46c8d6760b1953f8b) supplies cash records. Dates exclude the archive's [_no_session.txt](https://github.com/Harikrish0406/nse-equity-bhavcopy-archive/blob/23bbe57c6d83855a00e703f46c8d6760b1953f8b/_no_session.txt). All included ZIPs matched their Git blob IDs and internal session dates. Both full benchmark date sets agree with this calendar including four weekend sessions. A publisher 404 alone cannot establish a market holiday.
- The starting sets are the prior candidate rosters dated 29 April 2016. Inputs include [MarketCalls](https://github.com/marketcalls/india-index-pit-universe/tree/10bd1e25f93327b8b2d5f199ffcdc23bfe4c9b97) for the 50 and 500, the previous notice reconstruction for the 200 and the September 2020 correction. We replayed 442 additions and 444 removals across 40 dates. Membership actions precede same-day renames. All removals were present and all additions absent immediately before each action.
- Every session passed nested symbol-set checks. Each matched member had a unique 12-character ISIN within its index. Walking the changes backwards recovered all starting sets. All 111,938 dated symbols, series and ISINs from the earlier 2020 review were reproduced. These are internal consistency checks. A missing change and subsequent reversal could still evade detection.
- [MintByte](https://mintbyte.com/pit/constituents/NIFTY_200/) supplied previously extracted labels. All extracted names matched. Partial rows remain partial. The additional [June and December NIFTY 200 archive](https://github.com/AKP2009/Pair-Trading-Using-Cointegration/blob/f9bc8e0eb5f019ab45bd721a73cb8afb22df1313/data/nifty200_snapshots_2013_2022.csv) agreed exactly on all 11 overlapping dates. The file also lists CONCOR in December 2013. It cannot date its earlier re-entry. Common upstream sources and retrospective publication limit independence. No point was treated as a contemporaneous trading feed.

## Identity and corporate actions

There were 26 ticker changes with unchanged ISINs, counted once across the nested universes. The 51 observed same-symbol ISIN changes involve 48 tickers. New ISIN and first-trading date agree with the historical symbol map in all 51 cases. That map also uses Bhavcopies. An observed change does not establish an adjustment factor, dividend entitlement, tax basis, or when an account received shares.

- **JKIL** was absent from the screened cash rows on 8, 9 and 10 August 2017. INE576I01022 appears on 7 and 11 August. [Contemporaneous reporting](https://indianexpress.com/article/business/companies/sebi-circular-on-shell-companies-sat-stays-trading-restrictions-on-j-kumar-prakash-industries/) and the [BSE reversal notice](https://www.bseindia.com/markets/MarketInfo/DispNewNoticesCirculars.aspx?page=20170810-31) support a temporary trading restriction. The latter is cross-exchange context. Retain membership, leave those three cash observations blank and prohibit simulated fills pending direct NSE evidence. A missing row cannot determine valuation.
- **EICHERMOT** has a [24 August 2020 split](https://nsearchives.nseindia.com/content/circulars/CML45391.pdf) and the archive first shows its new ISIN on 25 August. Keep the economic date separate from the identifier transition. [GAEL](https://nsearchives.nseindia.com/content/circulars/CML45865.pdf) has an effective ISIN date of 5 October 2020 consistent with its archive transition. A complete action and adjustment history still needs independent evidence.
- The 3,036 BE observations and nine BZ observations (all SHILPI, 31 October through 10 November 2017) require separate eligibility and execution review. No EQ row is automatically tradable.

## Benchmark evidence

| Requested gross series | Candidate coverage | Comparison |
|---|---|---|
| [NIFTY 50 TRI](https://github.com/Shyam6056/nifty50-data-sourcing/blob/58cb93a32fe62f0dc8b474b2648845cc66a2812b/data/nifty50_tri.csv) | 1,385 of 1,385 | Exact decimal agreement with tri4 across the window and tri1 on 968 overlapping dates |
| NIFTY 200 TRI | No daily levels verified here | [External calendar reconciliation](https://github.com/AryanFelix/QuantBacktest/blob/54ece66e131897bdc60e5b5d68af969ff69e3abe/outputs/nifty200_benchmark_calendar_reconciliation_2026-11-01.json) reports coverage from 2018. Its raw observations are local to the author. The tri0 sample is outside this window. |
| [NIFTY 500 TRI](https://github.com/Saumi18/BTech_Project/blob/68822302ac98f81388664991e40d4a9156168f94/TRI/NIFTY_500_TRI.csv) | 1,385 of 1,385 | Exact decimal agreement with tri2 over 498 dates from 2 December 2019 |

Both complete files had distinct dates, positive gross levels and no extra session dates in this window. The comparison copies can originate from the same feed. Gross and net fields were kept separate. No ETF, fund, price-index or other benchmark substitution was made. Only coverage and comparison results are included.

## Usage rights and release decision

[NSE Indices offerings](https://www.niftyindices.com/offerings) describes portfolio benchmarking and institutional permissions. Its [terms](https://niftyindices.com/terms-of-use) restrict copying and systematic collection under clauses 7 and 12. Its [IOSCO statement](https://niftyindices.com/docs/default-source/iosco-compliance-document/nifty_indices_iosco_compliance_2026.pdf) states a licensing or subscription requirement. The [NSE market data policy](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/NSE_DataUsageandSharingPolicy.pdf) discusses contractual conditions, including research use. A community software license does not establish upstream data rights. No express permission for this platform's automated historical reuse was verified. No direct exchange scraping, outreach, broker queries or purchases were made. Keep these audit materials private pending rights review.

Before release, establish permitted use from published terms, verify original dissemination and amendment coverage, reconcile corporate actions and series changes, and obtain the required gross benchmarks. If authorization remains unclear under the public-only constraint, leave the affected data excluded. No holdout boundary has been selected.

## Archive guide

- daily_members.csv is ordered by session, index and symbol. All statuses report cash identity checks only. daily_checks.csv, exceptions.csv and identity_changes.csv summarize the validation. sessions.csv records the pinned archive paths and checksums.
- events.csv records effective dates. Numerical notice IDs map to the releases table. A rename row gives its new symbol. In a rename the label changes and ownership history must be preserved. Import identifiers as text.
- comparisons.csv lists all 47 external comparisons. The vendor source URLs appear in vendor_checks.csv. benchmark_availability.csv and benchmark_crosschecks.csv record coverage and agreement. Source aliases are listed in additional_sources.csv.
- The input manifests, opening sets, release links and original license preserve provenance. eligible_periods.csv intentionally contains only its header. The version 3 tables remain available for dates outside this replay.
