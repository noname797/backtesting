# Phase 2 | 2015–2023 constituent, benchmark and trading-cost review

**Research status — quarantined.** January 2015 is the provisional start under Q90. This audit ends on 29 December 2023, the last archive session that year. I chose complete calendar years to include the 2023 merger and demerger examples. These boundaries make no allocation to a final holdout. No strategy or return series was tested.

## Membership evidence

| Universe | Member rows | Matched cash identifiers | BE or BZ | Complete external symbol sets |
|---|---:|---:|---:|---:|
| NIFTY 50 | 111,805 | 111,784 | 10 | 1 of 16 |
| NIFTY 200 | 446,741 | 446,720 | 1,111 | 21 of 27 |
| NIFTY 500 | 1,115,953 | 1,115,927 | 3,817 | 3 of 12 |

The reconstruction covers 2,228 sessions and 6,684 index-date checks. Repeated observations across dates and indices are counted separately. The 2015 starting lists come from the earlier retrospective reconstruction. The replay uses 785 additions and 783 removals across 67 dates. The NIFTY 200 includes the temporary Jio line using the same dated notices as the other two indices. All sampled external symbols agreed, including 15 complete June/December/March NIFTY 200 snapshots from the [additional archive](https://github.com/AKP2009/Pair-Trading-Using-Cointegration/blob/f9bc8e0eb5f019ab45bd721a73cb8afb22df1313/data/nifty200_snapshots_2013_2022.csv). Incomplete public extractions and common upstream sources limit independent validation.

The daily inventories passed nesting, identity uniqueness and reverse replay checks. All 1,041,517 rows overlapping version 4 agreed exactly. Archive dates, payload checksums and Git blobs were checked against the [pinned archive](https://github.com/Harikrish0406/nse-equity-bhavcopy-archive/tree/23bbe57c6d83855a00e703f46c8d6760b1953f8b) and its non-session list. The two complete TRI calendars agree with these dates. A missing round trip or an incorrectly dated change may pass these tests. Original dissemination timestamps remain open.

**Listing eligibility** is separate from index membership. [NSE/CML/58560](https://nsearchives.nseindia.com/content/circulars/CML58560.pdf) withdrew KENNAMET and KIRLFER from the permitted-to-trade category from 26 October 2023. KIRLFER was an EQ row on 25 October. The archive alone cannot prove NSE listing. All 263 historical member rows for those two symbols are flagged for dated listing review, without inferring that the same status applied throughout their histories. The other members also need point-in-time listing verification before the NSE-listed-only rule can be certified.

Five unmatched rows remain blank. ESABINDIA on 3 December 2015 and KKCL on 25 February 2016 were missing from their cash files. JKIL on 8–10 August 2017 coincides with trading restrictions described in version 4. There are also 63 pre-listing placeholders. No fills or exit prices are inferred.

## The 30-calendar-day restriction

For each removal, assume a hypothetical purchase on the preceding session for a data-availability stress check. Follow the same ISIN through the first archive session on or after purchase plus 30 calendar days. Count a security only if observed in EQ, BE or BZ. This checks data continuity. It cannot establish liquidity, a permissible fill, the first legally eligible date for transformed lots or whether the original security survived.

| Outcome | Index removals |
|---|---:|
| Same ISIN observed on every checked session | 768 |
| Intermediate gap, present at threshold | 1 |
| Original ISIN absent on threshold session | 14 |

The 783 rows represent 735 distinct symbol/removal dates. SEINV had the intermittent gap. The 14 threshold exceptions cover 11 distinct cases. Reconcile each successor or payout separately. Never liquidate solely because a member leaves the index.

- [SBBJ, MYSOREBANK and SBT](https://www.niftyindices.com/Press_Release/ind_prs07032017.pdf) faced merger-related suspension. [TECHNO](https://www.niftyindices.com/Press_Release/ind_prs01082018.pdf), [CAPF](https://www.niftyindices.com/Press_Release/ind_prs14122018.pdf), [GRUH](https://nsearchives.nseindia.com/corporate/GRUH_07012019171927_GRUH_SE_intimation_179.pdf) and [INOXLEISUR](https://www.niftyindices.com/Press_Release/ind_prs09022023_1.pdf) require amalgamation accounting. [SUPPETRO](https://www.niftyindices.com/Press_Release/ind_prs06042022.pdf) involved capital reduction. KENNAMET and KIRLFER involve venue access.
- [HDFC Bank's annual report](https://nsearchives.nseindia.com/annual_reports/AR_24576_HDFCBANK_2023_2024_18072024183453.pdf) records allotment on 14 July 2023 at 42 bank shares per 25 HDFC shares. A 12 July hypothetical purchase has a calendar threshold of 11 August. All three indices removed HDFC on 13 July. No original ISIN appears during the following 22 sessions. Account entitlement, fractional cash, credit and restriction treatment for successor lots require separate confirmation.

## Corporate actions

46 ticker transitions retained ISINs. Another 81 transitions changed ISIN under an unchanged ticker. These are observed transitions without inferred adjustment factors. The EICHERMOT split and new ISIN differ by one archive session as documented in version 4.

- [Reliance's filing](https://nsearchives.nseindia.com/corporate/RELIANCE_08072023143329_updateandintimationofrecorddate_signed.pdf) specified one resulting-company share per Reliance share and a 20 July 2023 record date. [DUMMYREL](https://www.niftyindices.com/Press_Release/ind_prs17072023.pdf) is a non-tradable index line for 21 sessions per index. [JIOFIN listed on 21 August and exited the indices on 7 September](https://www.niftyindices.com/Press_Release/ind_prs05092023.pdf). A placeholder creates no purchase or cash receipt.
- [Infosys](https://nsearchives.nseindia.com/corporate/INFY_12102023160158_Infy_BM_12102023.pdf) declared ₹18 per share, record date 25 October 2023, scheduled payout 6 November. Actual account credit remains unverified.
- [Vedanta's 2020 delisting offer failed](https://nsearchives.nseindia.com/corporate/VEDL_16072021140707_VEDLAnnualReport2021AGMNotice.pdf). The [DHFL resolution disclosure](https://nsearchives.nseindia.com/corporate/1993_Outcome_of_MC_Meeting_30_June_2021_13082021203542.pdf) describes extinguishment without payment. An index exit or announcement by itself cannot determine terminal proceeds or their recognition date.

## Benchmarks, costs and rights

Gross NIFTY 50 levels matched across tri5 and tri4 on all 2,228 sessions and tri1 on 1,485 overlapping dates. Gross NIFTY 500 levels in tri3 covered all sessions and matched tri2 on 1,015 overlapping dates. This verifies agreement of copies. The NIFTY 200 sample tri0 is outside this period. Neither [the historical portal](https://www.niftyindices.com/reports/historical-data) nor [the published calendar check](https://github.com/AryanFelix/QuantBacktest/blob/54ece66e131897bdc60e5b5d68af969ff69e3abe/outputs/nifty200_benchmark_calendar_reconciliation_2026-11-01.json) supplied an independently usable in-period daily file for this audit. No price or ETF proxy was used. The ZIP contains date coverage and agreement only.

**Cost evidence is partial.** cost_evidence.csv lists inclusive dates, units and source links. The SEBI turnover levy temporarily halved between June 2020 and March 2021. Uniform delivery stamp duty applies on purchases from July 2020. NSE first-slab fees depend on member turnover, not individual portfolio capital. Confirm actual broker pass-through and whether IPFT is already bundled. Do not apply GST to total trade value. Outstanding items include earlier state duty, historical service-tax bases and cesses, rounding, broker and DP schedules, impact, delays and slippage. Unknown charges must not default to zero.

Under [NSE terms](https://www.nseindia.com/static/nse-terms-of-use), [NSE Indices terms](https://niftyindices.com/terms-of-use) and [data policy](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/NSE_DataUsageandSharingPolicy.pdf), public visibility and repository licensing alone do not establish the intended storage, automated collection and reuse rights. Keep the audit private. No external inquiry or paid service was used. No period is released under Q91.

## Files

daily_members.csv exceeds the Excel worksheet row limit. Read it with a CSV-aware tool or use daily_checks.csv for summaries. The missing count includes placeholders. identity_only means a matching cash identity. It does not confer listing or trading approval. listing_review.csv and exceptions.csv are separate flags. post_removal.csv uses hypothetical purchase dates only. The event source column holds a public URL, notice ID or replacement symbol. Join numerical release IDs as text, splitting combined IDs on plus signs. The three source manifests and sessions.csv identify inputs. eligible_periods.csv is intentionally empty.
