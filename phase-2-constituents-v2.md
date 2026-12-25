# Historical constituent verification | Phase 2, review 2

January 2015 remains the provisional common start under Q90. Under Q91, research may use independently verified periods. **No continuous interval has cleared that test yet.** All three investigations under Q92 remain in Phase 2. This update supersedes the original audit for the ISEC event and the classification of ten unresolved rows.

## Independent roster checks

I compared dated candidates against publicly readable MintByte Time Machine pages, a separate publication citing vendor constituent PDFs. Its upstream independence, original PDF versions and release timestamps are unverified. The public text extraction sometimes omits ranks. I retained only observed symbols and did not fill omissions with our candidates. The table counts repeated date-symbol observations across snapshots.

| Index | Dates | Published rows | Observed symbols matching | Complete sets |
|---|---:|---:|---:|---:|
| [NIFTY 50](https://mintbyte.com/pit/constituents/NIFTY_50/) | 20 | 1,004 | 960 | 2 |
| [NIFTY 200](https://mintbyte.com/pit/constituents/NIFTY_200/) | 12 | 2,409 | 2,401 | 6 |
| [NIFTY 500](https://mintbyte.com/pit/constituents/NIFTY_500/) | 12 | 6,012 | 5,996 | 3 |

All 9,357 extracted symbols matched after mapping one temporary line. 68 expected observations remain unconfirmed. A complete set requires equal counts, distinct symbols and exact set equality. No weights were tested. The vendor provides no ISIN in the rendered tables. Identity checks use same-day cash archive files. One matched label is a placeholder.

| Index | Complete symbol comparisons |
|---|---|
| 50 | 30 Apr 2019 and 31 Oct 2025 |
| 200 | 30 Apr 2018, 30 Nov 2018, 30 Apr 2019, 30 Apr 2020, 27 Nov 2020 and 30 Apr 2021 |
| 500 | 30 Apr 2018, 30 Apr 2020 and 27 Nov 2020 |

There is no date with three complete vendor comparisons. The 200 and 500 histories at this provider stop in November 2021. On 31 October 2025 the 50 included DUMMYTATAM. The [inclusion](https://www.niftyindices.com/Press_Release/ind_prs07102025.pdf) preceded [listing on 12 November](https://www.niftyindices.com/Press_Release/ind_prs13112025.pdf). TMCV is a research key only for that observation.

## NIFTY 500 corrections

The [17 March 2025 notice](https://www.niftyindices.com/Press_Release/ind_prs17032025.pdf) replaced ISEC with RAYMONDLSL from 21 March, after the close on 20 March. MarketCalls recorded 28 March. I moved both interval boundaries to 21 March and corrected the affected original checkpoint on 27 March. Each of the five intervening sessions and both controls has 500 distinct archive ISINs in the corrected candidate set. The circular establishes the replacement, while the archive checks test identifier consistency.

The nine other unmatched observations represent pre-listing index placeholders. The dated releases support [DUMMYRAYMD](https://www.niftyindices.com/Press_Release/ind_prs05072024.pdf), [DUMMYSANOF](https://www.niftyindices.com/Press_Release/ind_prs07062024_2.pdf) and [DUMMYDBRLT](https://www.niftyindices.com/Press_Release/ind_prs15072025.pdf). They remain in the index with no tradable ISIN assigned. The revised 70,635 rows contain 70,422 EQ matches, 204 series reviews and nine placeholders. These counts confer no execution permission.

Across the 12 dated 500 checks, the two community sources had 587 one-sided label observations combined. A diagnostic mapping using dated aliases followed by historical symbol-change links reduced this to 222 research-key differences. Repeated aliases may collapse within a source. These are screening counts, not proven errors. For example, the [September 2022 review](https://www.niftyindices.com/Press_Release/ind_prs01092022.pdf) included MSUMI, and the [September 2024 amendment](https://www.niftyindices.com/Press_Release/ind_prs25092024.pdf) retained IDEA. Both are missing from the alternative reconstruction on 30 September 2025. The alternative also holds both AKZOINDIA and JSWDULUX on that date for a single issuer. Retain the discrepancies for audit.

## Earlier history

I traced 266 additional notice actions from 2013 and 2014, including the [holiday-driven shift to 18 November 2013](https://www.niftyindices.com/Press_Release/ind_prs13112013.pdf). Each action resolves on its prior session. A removed stock can disappear from the effective session. I reversed changes from the 1 January 2015 candidates using dated ticker renames. The 2014 sample covers 16 dates for all three indices. ZODIACLOTH lacks an archive match on 1 and 2 January. All other 2014 sampled identities matched. The tentative NIFTY 50 series extends to 27 September 2012 using the [2012 notice](https://www.niftyindices.com/Press_Release/ind_prs16082012.pdf). The absence of a conflict does not establish a complete event chain.

At the [1 April 2013 boundary](https://www.niftyindices.com/Press_Release/ind_prs13022013.pdf), CONCOR in the 200 and WIPRO in the 500 remain present after announced removals in the backward reconstruction. I stopped those walks at the conflict and withheld all pre-2014 points for both. Search for re-entry notices, revisions or incorrect starting names before extending either series. No earlier start is adopted.

## File guide and release status

- vendor_checks.csv records extracted counts, differences and dated URLs. checkpoint_rows.csv contains candidates with observation flags. A missing vendor observation means unknown.
- revised_points.csv and revised_intervals.csv replace the original candidate tables for this review. Interval starts are inclusive and ends exclusive. Research keys may contain later ticker names. Use index_label for dated display. No file is a trade list.
- exceptions.csv and march_controls.csv document changed rows and controls. n500_alias_screen.csv compares MarketCalls (mc) and aditya-jha (aj). The screen uses original provider sets at vendor dates.
- earlier_actions.csv, pre2015_points.csv, pre2015_checks.csv and boundary_conflicts.csv record the exploratory extension. Earlier symbols are reverse-mapped from January 2015. Blank ISINs stay unresolved.
- additional_inputs.csv supplements the original sources.csv. Git blob IDs were checked before analysis. Consult the original archive for base inputs and notice history. Treat identifiers as text. Keep the audit private pending upstream rights clarification.
- eligible_periods.csv intentionally has only a header. Before adding an interval, confirm independent endpoint rosters, historical security identities, intervening changes and revisions, original public availability, temporary lines and permitted use. Prioritize the 200 and 500 overlap from 30 April to 27 November 2020, including the June, July and September changes. No strategy returns were examined.
