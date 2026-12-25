# Phase 2 | Daily index membership review, 30 April–27 November 2020

**Decision under Q91 — keep the interval quarantined.** The reconstruction is internally consistent. It reproduces both full November vendor rosters starting from the corresponding April rosters for the 200 and 500. Gaps in historical release evidence, source independence and usage rights remain. January 2015 is still the provisional reconstruction start. No performance research or holdout selection was performed.

## What changed

The [7 September release](https://www.niftyindices.com/Press_Release/ind_prs07092020.pdf) has two separate effective dates for the 500. Section A replaced ASAHIINDIA with JTEKTINDIA from 14 September, after the close on 11 September. Section D changed four other pairs on 25 September. The previous MarketCalls-based intervals applied all five changes on the latter date. The alternative community file also places the first change on 14 September.

Version 3 corrects the 500 for **nine sessions, 14–24 September inclusive**, including the existing 24 September checkpoint. The September 25 roster is unchanged. Both the erroneous and corrected paths reach the same November endpoint. This is a concrete example of why an endpoint comparison alone cannot verify daily history.

| Effective session | 50 out / in | 200 out / in | 500 out / in |
|---|---:|---:|---:|
| [26 June](https://www.niftyindices.com/Press_Release/ind_prs10062020.pdf) | 0 / 0 | 10 / 9 | 25 / 25 |
| [9 July](https://www.niftyindices.com/Press_Release/ind_prs02072020_1.pdf) | 1 / 1 | 1 / 1 | 1 / 1 |
| [14 September](https://www.niftyindices.com/Press_Release/ind_prs07092020.pdf) | 0 / 0 | 0 / 0 | 1 / 1 |
| [25 September](https://www.niftyindices.com/Press_Release/ind_prs20082020.pdf) including [section D](https://www.niftyindices.com/Press_Release/ind_prs07092020.pdf) | 2 / 2 | 8 / 8 | 21 / 21 |
| [2 November](https://www.niftyindices.com/Press_Release/ind_prs26102020.pdf) | 0 / 0 | 0 / 0 | 1 / 1 |
| [25 November](https://www.niftyindices.com/Press_Release/ind_prs18112020.pdf) | 0 / 0 | 0 / 0 | 1 / 1 |

These are the actions identified in the reviewed notices. No complete register of revisions or timestamped dissemination log was available. The 200 lost its additional Tata Motors DVR line in June. The 500 kept 501 securities throughout.

## Evidence and controls

- **Calendar** — The [NSE holiday circular](https://nsearchives.nseindia.com/content/circulars/CMTR42877.pdf) excludes 1 and 25 May, 2 October and 16 November within the window. Include the [14 November Muhurat session](https://nsearchives.nseindia.com/content/circulars/CMTR46230.pdf). All 149 expected sessions had a dated [archived cash file](https://github.com/Harikrish0406/nse-equity-bhavcopy-archive/tree/23bbe57c6d83855a00e703f46c8d6760b1953f8b/raw/legacy/2020). Git blob IDs matched. The July 13 copy used a two-digit year and a nested ZIP path. Its 2,001 date fields read 13-Jul-20. Matching archive copies cannot establish original publication timing or authenticity.
- **Forward and reverse replay** — Start from the dated April symbol sets, transact removals and additions at session boundaries and apply same-day ticker changes across all indices before checking nesting. Require removals present and additions absent. Compare daily labels to unique EQ, BE or BZ cash rows. Reverse the events from the calculated terminal sets. All initial sets were recovered. All 447 roster checks passed distinct ISIN, expected count and subset checks. The 50, 200 and 500 designations are index names, not fixed security counts.
- **Identity** — 111,938 repeated member observations include 111,639 EQ and 299 BE. Eleven symbols appeared in BE. No missing ISINs. Series reviews remain open. A trading row does not prove membership or permission to trade. Five ticker renames kept the same ISIN. Three tickers changed ISIN. Repeated events across indices are intentional.
- **Corporate actions** — The [Eicher Motors split](https://nsearchives.nseindia.com/content/circulars/CML45391.pdf) took effect on 24 August. The archive still shows INE066A01013 that day and first shows INE066A01021 on 25 August. Keep those dates separate and verify the ISIN circular before using the transition. LAURUSLABS changed in the archive on 30 September. GAEL changed on 5 October, consistent with [NSE/CML/45865](https://nsearchives.nseindia.com/content/circulars/CML45865.pdf). No price adjustment or entitlement processing is implied.
- **Earlier history** — No supporting re-entry or amendment was established for the 2013 CONCOR and WIPRO conflicts. The [2 July 2013 release](https://www.niftyindices.com/Press_Release/ind_prs02072013.pdf) covers other indices. Previous exclusions stand.

## Endpoint evidence

| Index | 30 April | 27 November | Interpretation |
|---|---:|---:|---|
| 50 | [48/50](https://mintbyte.com/pit/constituents/NIFTY_50/2020-04-30/) | [47/50](https://mintbyte.com/pit/constituents/NIFTY_50/2020-11-27/) | Seeded from the earlier candidate. INFRATEL and ZEEL absent from April extraction. GAIL, IOC and ONGC absent from November extraction. |
| 200 | [201/201](https://mintbyte.com/pit/constituents/NIFTY_200/2020-04-30/) | [200/200](https://mintbyte.com/pit/constituents/NIFTY_200/2020-11-27/) | Full vendor opening set. Exact closing set. |
| 500 | [501/501](https://mintbyte.com/pit/constituents/NIFTY_500/2020-04-30/) | [501/501](https://mintbyte.com/pit/constituents/NIFTY_500/2020-11-27/) | Full vendor opening set. Exact closing set. |

Checks use previously extracted MintByte labels. November’s three unobserved 50 names appear in [Freefincal’s monthly table](https://freefincal.com/nifty-50-stocks-with-weights-for-november-2020/), which lacks a specific session guarantee. It was excluded from the counts. For the 500, JCHAC, MINDTREE, PRSMJOHNSN, PVR and TATAMTRDVR are present at both endpoints and throughout the reviewed replay. The alternative source omitted these five after the earlier alias screen. Use the dated symbols, never later research keys, in point-in-time comparisons.

## Files and limits

The accompanying ZIP is a private research audit. The evidence applies only to the stated period. No historical prices or weights are included.

- daily_members.csv and checks.csv cover all 149 sessions. All rows remain candidates. identity_only and series_review are identifier checks.
- notice_replay.csv contains 143 actions. published_date is the printed notice date. It is insufficient for intraday availability. identity_events.csv records changes observed in membership rows. sessions.csv holds file paths and checksums.
- source_deltas.csv records differences against version 2 of the 500. revised_points.csv and revised_intervals.csv replace the two corresponding version 2 files and retain the March 2025 ISEC correction. Intervals are start-inclusive and end-exclusive. The interval file covers 50 and 500 only. Older research keys may be later aliases.
- endpoint_checks.csv preserves the six earlier comparisons. sources.csv and additional_inputs.csv describe earlier inputs. MC_LICENSE covers the MarketCalls contribution. Upstream usage rights remain open.
- eligible_periods.csv is deliberately empty. Before release, verify independent dated rosters and intervening notice coverage, availability before each decision, identity transitions, series handling and permitted storage and research use. The complete 200 and 500 endpoints strengthen the case for this window. They cannot exclude unobserved round trips.
