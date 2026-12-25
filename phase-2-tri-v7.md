# Phase 2 | Historical TRI and security continuity review

25 December 2026 · Public evidence only · Version 7

**Decision.** Keep January 2015 as the provisional common start. All 2,906 audited sessions through 23 September 2026 have a candidate gross total return index (TRI) observation for each benchmark. The NIFTY 200 coverage gap has narrowed to a verification and usage-rights problem. No period is released. No strategy, investment return or holdout performance was evaluated.

## Benchmark evidence

The [public Indices-Tracker history](https://github.com/nevervans/Indices-Tracker/tree/0379da14c69cae63137a7f63dbe9096918e5409d/history) separates total-return and price files. The [importer](https://github.com/nevervans/Indices-Tracker/blob/0379da14c69cae63137a7f63dbe9096918e5409d/indices_lib.py) calls index_tri_raw and looks for TotalReturnsIndex, TRI or Close. The last fallback means a label alone is insufficient to certify the series. The CSV omits the original response field, revision history and original publication timestamps.

| Index | First date in new copy | Rows through 18 Dec 2026 | Audited sessions covered | Unique dates agreeing with at least one earlier TRI copy |
|---|---|---:|---:|---:|
| NIFTY 200 | 1 Jan 2004 | 5,702 | 2,906 | 14 |
| NIFTY 50 | 1 Jan 2001 | 6,455 | 2,906 | 2,864 |
| NIFTY 500 | 1 Jan 2001 | 6,455 | 2,906 | 2,906 |

All six files matched the pinned Git blobs. Each had unique ascending ISO dates and positive finite numeric fields. Within the audited interval there were no extra or missing index dates. No candidate TRI observation equalled its paired price-index value. This rules out an identical price-file copy in this window. It cannot distinguish gross from net TRI or detect a common upstream error.

Exact decimal comparisons produced zero disagreements across 12,023 overlapping source-date pairs. Multiple copies can share a source. For NIFTY 200, only [1–18 June 2026](https://github.com/raviupadrasta/nifty-indices-tri/blob/2dfdaa8f18126c83d5073f03f2291add2b33bbfa/nifty_tri.csv) supplied overlapping levels. The other 2,892 sessions lack a second level check. The [separate calendar reconciliation](https://github.com/AryanFelix/QuantBacktest/blob/54ece66e131897bdc60e5b5d68af969ff69e3abe/outputs/nifty200_benchmark_calendar_reconciliation_2026-11-01.json) reports 2,183 sessions from 1 January 2018 to 23 October 2026, matching our count. Its public summary cannot validate individual values. A further 59 common TRI dates after the cash cutoff are recorded separately. They do not extend constituent coverage.

**Before acceptance**, verify the NIFTY 200 gross field against dated [NSE Indices exports](https://www.niftyindices.com/reports/historical-data) across earlier years, including discontinuities and special sessions. Verify permissible use, retention and source revisions. The new public repository exposes no explicit license. [NSE Indices terms](https://www.niftyindices.com/terms-of-use) remain relevant. No raw benchmark levels are redistributed. No ETF, price series or synthetic reconstruction was substituted.

## Corporate actions

The v5 and v6 removal stress checks assume a purchase on the last session before index removal. The threshold is the first archive session at least 30 calendar days after that purchase. This is a data-availability test. Acquiring the original stock on that date does not by itself prove entitlement.

Of 22 threshold exceptions across 18 distinct predecessor labels, 17 observations have a cash row for a candidate successor at the threshold. Repeated removals across indices count separately. Three had a later first observation.

| Predecessor | Threshold | First later successor row | Implication |
|---|---|---|---|
| TECHNO | 6 Sep 2018 | TECHNOE, 4 Dec 2018 | 1-for-1 scheme. Verify intervening status and allotment. |
| SUPPETRO | 6 May 2022 | SPLPETRO, 24 May 2022 | [Capital reduction](https://supremepetrochem.com/download/IMORTANT%20NOTICE_shares.pdf) from ₹10 to ₹4 with ₹6 per old share to reconcile separately. |
| PEL | 23 Oct 2025 | PIRAMALFIN, 7 Nov 2025 | 1-for-1 scheme. The first observed series was BE. |

The other two, KENNAMET and KIRLFER, require dated listing evidence. [NSE/CML/58560](https://nsearchives.nseindia.com/content/circulars/CML58560.pdf) withdrew permitted-to-trade status. Do not infer a compulsory sale, a payout or zero value.

The successor register includes published exchange ratios. Blank record dates remain unverified. For GSPL the initial exchange was 10 Gujarat Gas shares per 13 GSPL shares. The [subsequent transmission demerger](https://nsearchives.nseindia.com/corporates/offerdocument/scheme/IM_GSPLTRANS.pdf) involved one GTL share per three eligible shares on 2 July 2026. Trace the second event only for qualifying holdings. For TATAMTRDVR, 7 per 10 is a gross consideration ratio. Confirm eligibility of the differential-voting class, tax withholding, fractional proceeds and actual net credit before use.

**All 29 v6 same-symbol ISIN changes have split evidence.** For 22, the NSE notice explicitly identifies the new ISIN and ex-date. Seven use event evidence alongside the cash-file change. The latter need additional identifier confirmation. Face values describe the split alone. [CGCL](https://nsearchives.nseindia.com/corporate/CGCL_06022024154939_Intimation_of_Record_Date_Bonus_and_Split_Final_signed.pdf) also announced one bonus share per post-split share and [BAJFINANCE](https://nsearchives.nseindia.com/corporate/BAJFINANCE_17062025130639_Clarificationletter.pdf) four. VBL's ₹5 to ₹2 split requires fractional-share handling. Blank bonus fields mean no additional action recorded in this check.

Under Q93–94, preserve source-lot dates only where permitted. Require cross-account FIFO, confirmed credit and tradability before any sell instruction. Public notices cannot establish account-specific delivery or cash receipt.

## Trading status

- **RELINFRA.** [NSE/SURV/70074](https://nsearchives.nseindia.com/content/circulars/SURV70074.pdf) provides for weekly trading under IBC Stage I. The December shortlist and February move to Stage 0 are supported by BSE annexures and public summaries of NSE notices. From 22 December 2025 through 30 January 2026 only 29 December and 5, 12, 19 and 27 January have screened cash rows. Weekly trading is consistent with 21 of the 22 absences. The first missing Monday, 22 December, remains unresolved. Daily observations resume on 1 February. Keep the original gaps.
- **RELINFRA after removal.** The April notice summary gives 10 April as effective. The [issuer](https://www.rinfra.com/documents/1142822/16663423/Representation_ASM_Framework_04062026.pdf) describes weekly trading from 13 April and daily trading again on 1 June. The cash files show seven consecutive Monday observations from 13 April through 25 May and no other screened observations in those weeks. Seven of the eight April gaps through the threshold follow that pattern. Preserve 10 April as a boundary requiring confirmation.
- **MAHSCOOTER.** The public auction notices cover 29 October 2025. [NSE auction rules](https://nsearchives.nseindia.com/content/circulars/CMTR64593.pdf) allow another session if discovery fails. The two absent dates, 29 and 30 October, fit that mechanism. Actual auction outcomes remain unconfirmed. BE appears on 31 October and EQ returns on 17 November as specified in [NSE/CML/71098](https://nsearchives.nseindia.com/content/circulars/CML71098.pdf).
- **Earlier absences.** Searches across all series by symbol found no ESABINDIA on 3 December 2015, KKCL on 25 February 2016 or SEINV on 5 April 2016. Causes remain unresolved. JKIL on 8–10 August 2017 retains the restriction evidence from v4. No missing row was filled.

## Evidence guide

The manifest records repository paths and hashes. Coverage and checks contain only flags and dates. Comparison source keys refer to the earlier pinned files. Successors lists original identifiers, hypothetical purchase dates and candidate successor observations. Splits distinguishes direct new-ISIN evidence from event-only evidence. Surveillance windows and intermediate absences retain missing rows. Status sources separates exchange documents, issuer statements and secondary reports. The v5 and v6 cash manifests supply the underlying dates and checksums. All evidence is provisional.
