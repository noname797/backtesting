# Phase 2 | NIFTY membership and cash-market checks, 2024–2026

**Decision — keep all periods quarantined.** Version 6 extends version 5 by 678 archive sessions from 1 January 2024 through 23 September 2026. Together they cover 2,906 candidate sessions starting in January 2015. This is a reconstruction from public records, with neither complete independent roster validation nor proof of what was published by each decision time. No returns, signals or strategy results were calculated.

## Membership and cash identifiers

| Index | Member observations | Unique identifier matches per session, summed | Of matches, BE or BZ | Unlisted placeholders | Unmatched |
|---|---:|---:|---:|---:|---:|
| NIFTY 50 | 34,003 | 33,918 | 18 | 85 | 0 |
| NIFTY 200 | 136,090 | 135,814 | 224 | 276 | 0 |
| NIFTY 500 | 339,789 | 339,228 | 1,491 | 537 | 24 |

Each stock counts separately for each session and index. Temporary lines and multiple share classes can change the count. Blank identities remain blank. A cash match alone cannot establish NSE listing, ordinary-share eligibility, unrestricted trading or ability to fill an order. BE and BZ require separate review.

The 29 December 2023 closing sets from v5 seed a replay of 238 additions, 239 removals, 23 symbol changes and 26 transitions from placeholders to listed labels. All 678 sessions passed nesting, within-index identifier uniqueness and reverse replay. The 15 distinct cash symbol changes checked retained the same ISIN. Another 29 observations changed ISIN under the same symbol and require corporate-action reconciliation. Mechanical consistency cannot detect every missed or misdated change.

All 49 prior index-date checkpoints agree, including the earlier correction for [ISEC to RAYMONDLSL](https://www.niftyindices.com/Press_Release/ind_prs17032025.pdf) effective 21 March 2025. The underlying public change file uses 28 March. The earlier checkpoints share inputs with this audit. Four additional NIFTY 50 comparisons with MintByte agreed on all extracted symbols, but only October 2025 was complete. No new independent complete NIFTY 200 or 500 snapshot is claimed.

The [pinned cash archive](https://github.com/Harikrish0406/nse-equity-bhavcopy-archive/tree/23bbe57c6d83855a00e703f46c8d6760b1953f8b) supplied the session list. Each ZIP was checked against its Git blob ID, hashed with SHA-256 and checked for a single matching trade date. These tests establish file consistency, leaving exchange completeness and publication times open. Five weekend dates were retained.

- MAHSCOOTER was absent on 29 and 30 October 2025 between EQ on 28 October and BE on 31 October with the same ISIN.
- RELINFRA was absent on 22 sessions between 22 December 2025 and 30 January 2026. Across both securities, searching all series by ticker or ISIN found no matching row on the 24 affected dates. The reason remains unconfirmed. Do not assume a sale, zero value or continuous tradability.

## Mandatory holding period

The availability check assumes a purchase on the session before each index removal. It follows the previous ISIN through the first archive session on or after purchase plus 30 calendar days. Of 239 removals, 230 had continuous EQ, BE or BZ records. RELINFRA appeared on 10 of 18 sessions including the threshold session. Eight removals lacked the original ISIN at threshold, involving TATAMTRDVR twice across indices, IDFC, TV18BRDCST, ISEC, PEL, GSPL and JBCHEPHARM. These observations do not prove a loss or establish an exit date.

Q93–94 preserve each original lot date for successor, bonus and demerger shares where compliance permits. A valid claim, share ratio, source-lot mapping, actual credit and deliverability still need verification. Keep cross-account FIFO and the 30-day restriction intact. A missing identifier or index deletion never authorizes a sale.

## Coverage after September and benchmarks

The separate later_leads file contains 70 [September review](https://www.niftyindices.com/Press_Release/ind_prs10082026.pdf) changes effective 30 September, a symbol-change lead and two [HEGRAPHITE events](https://www.niftyindices.com/Press_Release/ind_prs03122026.pdf). The latter notice confirms listing on 27 November and exclusion on 7 December. Keep HEGAM separate from HEGRAPHITE. These selected records do not establish complete daily membership after 23 September. The replay stops at that cash-data boundary.

Only TRI date keys and duplicate counts were checked. The selected NIFTY 50 file contains 633 of 678 dates through 21 July 2026. NIFTY 500 contains 603 through 8 June 2026. NIFTY 200 has 14 from 1 to 18 June 2026. All three intersect on six dates. This describes the sampled files alone. The required NIFTY 500 TRI and each universe's own TRI remain mandatory. No benchmark was substituted.

## Current delivery tariffs under Q95

Use a frozen current schedule across the entire historical sample when testing is authorized. This answers how trades might fare under present charges. It cannot reproduce actual past expenses. Keep v5 historical rates as evidence only. The attached current_charges file records published individual delivery terms reviewed 25 December 2026. Recheck rates before applying them.

[NSE/FA/73061](https://nsearchives.nseindia.com/content/circulars/FA73061.pdf) sets exchange fees plus IPFT at ₹307 per crore per side from 1 March 2026. Never add another IPFT charge to that combined amount. Groww displays a separate IPFT line inconsistent with that total. Resolve actual pass-through, GST base, minimums, caps, rounding and account plans before certifying net results. DP billing units differ across brokers. No broker was selected. Slippage, market impact, delays and liquidity remain separate. Unknown costs cannot default to zero.

## Reading the files

Use daily_checks for totals and daily_members for individual rows. Missing includes placeholders. The events file uses release IDs, URLs or successor labels. Preserve leading zeroes in IDs. The cash file paths in sessions are relative to the pinned archive above. Sources and additional_sources identify supporting copies, including benchmark inputs tri5, tri0 and tri3 respectively for 50, 200 and 500. See version 5 for earlier provenance. The empty eligible_periods file is deliberate. Keep the material private pending verification of permitted retention and reuse under [NSE terms](https://www.nseindia.com/static/nse-terms-of-use) and [NSE Indices terms](https://niftyindices.com/terms-of-use). Phase 2 remains open.
