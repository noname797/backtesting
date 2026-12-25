# Phase 2 | Public data verification, 2015–2026

25 December 2026 · Version 8 · Research evidence only

**Decision.** Retain 1 January 2015 through 23 September 2026 as a candidate window. All three TRI copies now agree across the full 2,906-session cash calendar. This closes the comparison gap. Independent validation of the underlying gross series and permission to use the data for simulation remain open. No benchmark returns, portfolio results or trading rules were evaluated.

## 1. NIFTY 200 TRI

| Index | Sessions with a second matching copy in v7 | Sessions with a second matching copy now | Differences |
|---|---:|---:|---:|
| NIFTY 200 | 14 | 2,906 | 0 |
| NIFTY 50 | 2,864 | 2,906 | 0 |
| NIFTY 500 | 2,906 | 2,906 | 0 |

The [Wealth Web snapshot](https://github.com/subscriptionmanager26-png/wealth-web/blob/14089c0e6ecc7c029f661b0249e34d7c201a02b6/assets/benchmark-seed.json) contains 5,705 NIFTY 200 records from 1 January 2004 through 23 December 2026. I converted Unix milliseconds to Asia/Kolkata dates and compared decimal levels with the [v7 candidate](https://github.com/nevervans/Indices-Tracker/tree/0379da14c69cae63137a7f63dbe9096918e5409d/history). Each index had one entry per calendar session and no additional in-window dates. No dates beyond the cash calendar were admitted.

**Correction to v7.** The original 14 matching observations were a comparison with another copy. Their independent provenance was never established. The same caveat applies to the 2,892 additional matches. Both pipelines reference NSE Indices. The second [importer](https://github.com/subscriptionmanager26-png/wealth-web/blob/14089c0e6ecc7c029f661b0249e34d7c201a02b6/scripts/fetch-benchmark-seed.mjs) requests TotalReturnsIndex but can extend levels using price returns. Its [metadata](https://github.com/subscriptionmanager26-png/wealth-web/blob/14089c0e6ecc7c029f661b0249e34d7c201a02b6/assets/benchmark-seed-meta.json) describes a recent merge, leaving historical field lineage unresolved. Use it only as a comparison. The [AmfiBeas file](https://github.com/techmuns/AmfiBeas/blob/6ad26a17217a76a60094977b0b00520ad5ca95c9/public/nav-data/benchmark-tri.json) identifies itself as an estimate based on price returns and yield. It was excluded.

An independent check still needs dated, permitted gross-level records with an identified original field and no price fallback. No inferred dividend adjustment or benchmark substitution was made.

## 2. Corporate actions

I screened the public [Aswin V archive](https://github.com/aswinv90/indian-market-historical-data/tree/c9df03b57263497ff7125e2aa8f61a7a27e457fb/data/CORPORATE_ACTIONS) against the reconstructed NIFTY 500, which contains the two smaller candidate sets. Of 24,861 in-window EQ rows, 8,637 matched a constituent on the reported ex-date by symbol or ISIN. They include 6,908 dividend-labelled rows and 1,176 meetings. The archive also contains actions outside the index. A reported row is neither a unique entitlement nor proof of cash credit.

| Match on reported ex-date | Rows | Treatment |
|---|---:|---|
| Both identifiers | 6,038 | Candidate for action-specific validation |
| Symbol only | 2,096 | Resolve stale ISIN or symbol reuse |
| ISIN only | 503 | Check historical name and effective dates |

This screen misses events after a constituent leaves, events with both identifiers changed and events without an archive date. It cannot establish completeness for dividends, buybacks, rights or delistings. A MASFIN dividend row dated 22 January 2024 fell outside the session calendar. No date was substituted.

**109 of 110 same-symbol ISIN transitions** had one candidate split in the observation session or two preceding sessions. I used the action description as well as the type field. Ten candidates were classified as BONUS or OTHER. Eight had a different source ticker. The search window is a reconciliation rule only.

| First cash row with new ISIN relative to candidate ex-date | Cases |
|---|---:|
| Same session | 34 |
| One session later | 73 |
| Two sessions later | 2 |

The two-session cases were IRCON and FINPIPE. For [FINPIPE](https://nsearchives.nseindia.com/content/circulars/CML47955.pdf), the exchange specifies 15 April 2021 for ex-date trades and 16 April for the ISIN change. The first new identifier in this archive appears on 19 April. [Tata Steel](https://nsearchives.nseindia.com/content/circulars/CML53019.pdf) similarly distinguishes 28 and 29 July 2022. Maintain distinct ex-date, record date, identifier, posting and actual credit dates. Forty sampled exchange notices agreed on ex-date, including 22 from v7. Two more identified the new ISIN without a verified ex-date in the extracted text.

**YESBANK on 16 March 2020** had no matching split. The [reconstruction disclosure](https://nsearchives.nseindia.com/corporate/YESBANK_12032023193441_SE_Intimation_on_March_12_2023_signed.pdf) documents a three-year lock on 75% of covered holdings, with an exemption below 100 shares. Verify which holdings were affected and any rounding, release and depository details. Do not apply this restriction indiscriminately to later purchases or infer a split. A statutory restriction can extend the user's 30-day minimum. It cannot shorten it.

## 3. Trading status and eligibility

Across the 500, 5,308 BE/BZ member observations formed 126 consecutive periods across 94 ISINs. Each period ends when the series, identity or membership changes or an observation disappears. The single BZ period was SHILPI from 31 October through 10 November 2017. Treat series as evidence for settlement review. [Clearing guidance](https://nsearchives.nseindia.com/content/circulars/CMPT44415.pdf) illustrates trade-for-trade settlement without netting. Series alone cannot establish a fill, a specific surveillance stage or free delivery.

On 24 deliberately selected dates from 2020–2025, all 12,013 matched cash symbol/series observations agreed with the [security delivery archive](https://github.com/chartiny/nse-sec-bhavdata-full/tree/c0951d5a8816a0cd6046885b03b95f493bd1dee7). Both files may originate at NSE. The count excludes missing identities. The second archive also lacks MAHSCOOTER on 29–30 October 2025 and RELINFRA on 22 December 2025 in the screened series. This corroborates the gaps without resolving their causes.

[Withdrawal in 2023](https://nsearchives.nseindia.com/content/circulars/CML58560.pdf) and [readmission under NSE/CML/73797](https://www.bseindia.com/xml-data/corpfiling/AttachHis/9405ba01-31d2-4fcc-9f38-01b7d0b5b379.pdf) explain the absence and reappearance of KENNAMET and KIRLFER. Each first reappears in the extension on 20 April 2026 and has 109 screened rows through the cutoff. These are permitted-to-trade records. Require separate proof of NSE listing before admission under the MVP rule. Keep the earlier threshold exceptions intact. Their reappearance does not authorize retrospective exits.

## 4. Public access, licensing and reproducibility

**No simulation clearance.** [NSE website terms](https://www.nseindia.com/static/nse-terms-of-use), clauses 8–9, restrict copying and storage, prohibit automated collection and expressly prohibit use of website content for simulation or virtual trading. The download language does not establish an exception for simulations. The [data policy](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/NSE_DataUsageandSharingPolicy.pdf), sections 8 and 10, addresses agreements, redistribution and research conditions. [NSE Indices terms](https://www.niftyindices.com/terms-of-use), clauses 7, 12 and 20, restrict copying, systematic collection and use. Public access and personal research intent do not settle the rights to use mirrored data. No direct automated extraction from the exchange websites was used for this audit.

The corporate-action repository permits personal non-commercial research with attribution and restricts commercial trading systems. Its notice is included. The [cash archive](https://github.com/Harikrish0406/nse-equity-bhavcopy-archive/tree/23bbe57c6d83855a00e703f46c8d6760b1953f8b) expressly points to NSE ownership. An MIT repository license covers only rights the contributor can grant. For the TRI repositories no applicable grant for the intended use was verified. See [GitHub licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository). These are operational screening conclusions. A final legal interpretation of downstream rights is outside this audit.

Keep raw market files out of the evidence package. No new raw-data retention period is approved. Reproducibility remains conditional on lawful access to the pinned inputs. Retain permitted manifests, provenance, checksums and discrepancies. Require explicit coverage of historical storage, private backtesting, paper trading and any later live use before enabling the respective activity. No contact with providers or paid access was used.

### Evidence package

- The source manifest identifies 26 additional files. The three earlier TRI checksums and all 2,906 v5/v6 cash ZIP checksums were rechecked. See the v5–v7 archives for their initial manifests. Input hashes establish byte identity only.
- TRI comparison contains flags only. Event inventory counts rows by provider label. Event review isolates single-key matches. Identifier dates and notice crosscheck retain the two different date concepts. Blank fields indicate unresolved evidence.
- Series spells and sample checks support the trading-status review. No prices, benchmark levels, cash flows or investment performance are distributed. SHA256SUMS covers the package contents except itself.
