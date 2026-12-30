# Reading TradeIdea data correctly

Fields that are easy to misread, and what to do with each.

## Units

| Field | Meaning |
|---|---|
| Names ending `_cr`, `Cr` | ₹ crore |
| `companyInfo.marketCap` | Plain rupees. Use `valuationMetrics.marketCapCr` instead |
| `*_pp` | Percentage points |
| `change_pct` in annual metrics | Relative change, even for ratios. ROE from 8.65% to 14.83% shows `71.45`. Write "up 6.2 percentage points", not "up 71%" |

## Cash flow

- Indian companies file cash flow for the half year and the full year only.
- Q2 rows hold April to September. Q4 rows hold the second half or the full year. Q1 and Q3 rows repeat the previous figure.
- For cash against profit, use full-year figures, or `ttm_ocf_to_profit_ratio` from the `cash_flow` view.
- Then compare the latest `H1` or second half with the same half a year earlier. A good full year can hide a weak recent half.
- Skip rows with `carried_forward: true`.
- Management's operating cash flow on a call can use its own definition and differ widely from the filed figure. Use the filed one. If you quote the other, or a target set on it, say it is on management's basis.
- If both cash flow and profit are negative, a ratio such as 0.50x does not mean weak conversion. It means the cash outflow was half the loss. Give both amounts.

## Balance sheet

- Filed for September and March only. Check `total_assets_as_of`, `cwip_as_of` and `cwip_carried_forward`.
- Take the latest debt from `totalDebtCr` in the summary, and compare it with March. Debt can fall over the full year and then rise in the next half.
- Total debt includes lease liabilities where they are itemised, which starts with the March 2026 balance sheet. Do not call a rise into FY26 new borrowing unless something else supports it.
- If the two dates differ in whether `lease_liabilities_cr` has an amount, compare without leases: take the amount off the date that has it. Do not list this as a gap.
- The opposite can happen after March 2026: a later total can leave leases out. If debt falls by much more than free cash flow for the half, do not call it repayment or a strength. Compare `lease_liabilities_cr` in the `quarterly` view. If March has an amount and September is blank, leases were left out: compare debt without leases on both dates, and say that debt to EBITDA and EV/EBITDA look better than they are.

## Growth

- `earnings_growth_qoq` of `1000` or `-100` is a cap from a loss or near-zero base, not a real rate. Use the amounts.
- One odd year inside a long history does not spoil the rest. A year with no total assets, far below both neighbours, may be the parent company alone: leave out that year, not the whole period.
- A three- or five-year growth rate depends on its first year. If that year was unusual, say so.
- **Net profit above EBITDA** means income from outside the business. If it happens in one year, treat that year as a one-off and do not use it as a base. If it happens in most years, other income is regular for this company: say that profit rests on it, and give the amount.
- **One-off check for a full year**, from `get_annual_metrics`: one-off = profit before tax − (revenue − total expenses + other income). Example: 65,487 − 70,013 = −4,526, a charge of ₹4,526 Cr. A positive result is a gain. It can also hold a share of associates' profit or loss. Do it for both years. A charge in the first year flatters growth, and a charge in the last year understates it.
- **Banks:** bank revenue before Q4 FY25 may be on a net basis, and gross after that. A sudden jump of three times, or a very high `compoundedGrowth.revenue.ttm`, is a change of definition. Use net profit, net interest income and loan growth instead.
- Look at the quarter that the **next** results will be compared with. If it was unusually weak or strong, warn that next quarter's growth will look better or worse than the trend.
- Indian businesses are seasonal. Compare with the same quarter last year first, then the previous quarter.

## P/E and one unusual quarter

`trailingPE` divides the price by the last four quarters of profit. One large gain, such as a debt waiver, tax credit or asset sale, makes it look low.

1. List net profit for the last four quarters from `quarterlyData`, and add them.
2. If the total is positive only because of one quarter, say that the P/E is not usable, and give the four amounts. Do not call the share cheap, and do not repeat the peers view's "cheapest on earnings".
3. If one quarter is more than half the total, quote the P/E with that quarter's amount beside it. Check first whether the business is seasonal: the same quarter last year will be large too.
4. ROE and ROA use the same four quarters, so give the same warning for them.
5. The reverse also happens. One large charge or one weak quarter makes the P/E look high.
6. Do not name the cause unless a tool result gives it.

## Ratios and scores

- **Blank debt to equity:** check `equity_cr` and any `negative_equity` flag in the peers view. If equity is zero or negative, losses have used up the shareholders' money. Say that, give equity and total debt in ₹ crore (the `quarterly` view has `equity_cr` for September), and list it as a concern. It is not missing data and not zero debt. P/B and ROE are blank for the same reason.
- A very high debt to equity can come from very small equity. Give both amounts.
- `trailingPE` null with a negative `eps` means the company made a loss over 12 months.
- ROE of exactly `-50` is a floor. Write "-50% or worse". With negative equity, any ROE means nothing, positive or negative: leave it out.
- ROE can differ slightly between the summary and the peers view. Use the summary for the company, and the peers view inside the peer table.
- Net profit is for the whole group. A profit quoted on a call can be the owners' share only, so the two can differ.
- `investorScore` arrives out of 100. The website shows it out of 10, so write 65 as 6.5/10. `valuationScore` is already out of 10. Scores summarise filed data. They are not forecasts.
- If you call `get_valuation_score`, read `availablePoints`. A score of 2 when only 3 points were available is not 2 out of 10.
- `cost_to_income` in the peers view only means something for lenders.
- `operating_margin` and `opm` mean nothing for lenders and insurers, even when they are filled in.

## Red flags

Always read `detail` and `evidence`, then describe the evidence in your own words.

| Code | Check |
|---|---|
| `AUDIT_QUALIFIED` | Read `evidence.sentence`. "Internal financial controls" means the qualification is about controls, not the accounts themselves. Say which, and which company in the group. Suggest reading the pages listed |
| `AUDIT_CONTROLS_QUALIFIED` | The qualification is about internal controls, not the accounts |
| `EQUITY_DILUTION` | A bonus issue or split also raises the count. Check `get_corporate_actions`. If one explains it, say so and do not count it as dilution |
| `ALTMAN_DISTRESS`, `DIO_RISING` | These use the last full year, so "new" does not mean new this quarter. Compare the year before: the score may have improved |
| `INVENTORY_PILEUP` | It can fire when inventory **fell**, if sales fell faster. Say that |
| `CFQ_LOW` | See "Cash flow" when profit is negative |
| `PROMOTER_PLEDGE` | The percentage is of the promoter's holding, not of the company. Give the direction across every quarter in the shareholding `pattern` view |

- A `new` flag means the check started firing this quarter. The problem may be older.
- `resolved` means the check stopped firing. It does not prove a fix.
- Compare `previous_severity`. A flag that went from high to medium has eased, not cleared.
- No flags is not proof of clean accounts. In particular, no audit flag does not prove a clean audit opinion: the reader can miss one. Suggest checking the auditor's report. Mention any data `issues`.

## Guidance

- For `STANDARD` companies the `earnings` view holds the same guidance and verdicts (`intelligence.guidance`, `sayDo`). `intelligenceAsOf` gives the call's period.
- The view uses the latest call it has, which can be a quarter behind the results. State the call's period.
- One call can hold several targets for the same measure, such as a margin for the next two quarters and another for later. Quote each with its period. If two conflict and the period is not stated, give both and say so. Never call the lower one a warning on its own.
- Compare results with a target on the same basis. A return on assets quoted for one quarter on the call is not the 12-month figure in the data.
- Read the `evidence` for each verdict. "Partly met" can mean the result was better than the range, or that one quarter was judged against a full-year target. Say which.
- Delivery fields appear only when a call has been assessed.
- `say_do_ratio` with `is_reliable: false` rests on few promises. Give the counts: "2 met, 2 partly met, of 4 checked".
- A "met" verdict can rest on management repeating a year-end target. If the evidence is a promise and not a result, say "still to be shown" and do not count it as met.
- Statements are extracts. If one does not say what it measures, leave it out or say that it is unclear.
- Check that the evidence is about the same thing and the same period as the promise. If it is not, leave that verdict out. Do this even when `is_reliable` is true.
- `delivery: null` means not assessed, not failed.
- "Restated" and "dropped" are not misses. Leave out any verdict with empty evidence.
- `promises_total` includes those not yet judged. Quote `promises_evaluated`: "2 of 7 judged so far".

## Ownership

- Compare the newest filing with the **oldest** one returned, not only the last quarter. A pledge of 3% now may have been 78% two quarters ago.
- `pledged` is a percentage of the promoter's holding.
- `mf` (mutual funds) and `insurance` are already inside `dii`. Do not add them to it.
- In the `holders` view only holders of 1% or more are named. A fall to 0 means below 1% or renamed, not necessarily a full exit. Check for the same holder under a slightly different name.
- A higher stake does not prove buying, and a lower one does not prove selling. Reclassification and new shares change it too.
- Some companies, including several banks, have no promoter. Say so once and leave out pledges.
- `government` is a government stake held outside the promoter group. If it is large, name it.
- For mutual funds, `holders` can name a different scheme of the same fund house in each filing. Compare fund houses, not schemes, and do not report a scheme as having left.
- State the period covered. Four filings are not a five-year history.

## Peers

- Peers are matched by industry and size. They may not be direct competitors. Say so, and do not describe their business from memory.
- Ignore `sectorTopPerformers`. It is a different list.
- Use the industry `median` and its `n`, not only the three peers shown.

## Announcements

- Read the `summary`, not the category. A routine trading window closure can be labelled a shareholding change.
- An empty disclosures list does not prove that nothing happened.
