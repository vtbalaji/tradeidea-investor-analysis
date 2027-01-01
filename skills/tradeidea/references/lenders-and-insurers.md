# Banks, NBFCs and insurers

Ordinary measures mislead for these companies. Use this page when `entityType` is `BANK`, `NBFC` or `INSURANCE`.

First request view `sector` for the requested period without a KPI filter. Intersect the examples below with returned `available_kpis`, then select up to 12. Compare up to four `peers` on matching definitions and source dates. Distinguish calculated and reported values.

## Leave out

EBITDA, operating margin, ROCE, free cash flow, current ratio, debt to equity (banks and insurers), working-capital days, Altman Z and Beneish M. They are blank or meaningless here. Do not list them as missing data.

## Banks

For banks request `get_company_analysis` with `view: "sector"` and an explicit period. For capital comparisons select `cet1_ratio`, `tier1_ratio` and `crar` together. Use only XBRL and earnings-call readings. Translate `source_conflict` as “withheld because the evidence conflicts” and `missing_kpi` as “no eligible value available”. Never substitute figures from validation references, presentations or a different period. Check reasons on each reading and on YoY and QoQ bases. Preserve a valid current value when only its base is blocked. Leave affected differences and rankings blank.

Call `get_company_analysis` with `view: "sector"`, the requested `period`, `limit: 12` (the default returns only 8), and these `kpis`:

```json
["npa_gross_percent", "npa_net_percent", "provision_coverage_ratio",
 "net_interest_margin", "net_interest_income_cr", "casa_ratio",
 "cost_to_income", "cet1_ratio", "credit_cost",
 "advances_growth_yoy", "deposits_growth_yoy", "loan_to_deposit_ratio"]
```

| Question | Measures |
|---|---|
| Is the loan book healthy? | Gross NPA, net NPA, provision coverage, credit cost |
| Is it earning well? | Net interest margin, net interest income, ROA, ROE |
| Is funding strong? | CASA, deposit growth against loan growth, loan-to-deposit |
| Is it efficient? | Cost to income (lower is better) |
| Is it well capitalised? | CET1, Tier 1 and CRAR in a separate capital query |

- Read two together: loans growing much faster than deposits squeezes funding. Falling NPAs with falling provision coverage is weaker than it looks.
- Negative operating cash flow normally means the loan book grew.
- `source: "earnings_call"` means management stated it. Say so.

### Why a bank's profit moved

Compare net profit growth with net interest income growth, then look at cost to income, margin, NPAs and credit cost.

- Profit slower than net interest income: other income, running costs, provisions or tax took the difference. Check quarterly tax and disclosed provisions and other income before attributing the movement. First check the `evidence` in guidance `commitments`: management often gives recoveries, new bad loans or credit cost there. Attribute it to management.
- `get_annual_metrics` has other income, profit before tax and tax for full years. Use it if the user asks about the year.

### Checks

- ROA and ROE come from the `peers` view, with the industry median. They cover 12 months.
- `reason: "nim_basis_mismatch"` means the two margins are measured differently. Do not compare them.
- The peers view can show a margin management stated on the call. The `sector` view's `source` says which.
- Q1 and Q3 results usually carry NPA ratios, coverage and cost to income, but not CET1, loan growth or deposit growth.

## NBFCs

The summary already holds `nbfcMetrics` for the latest quarter. Then call the `sector` view with the latest `period`, `limit: 12`, and these `kpis`, which adds the previous quarter and the source of each figure:

```json
["aum", "aum_growth", "gnpa", "nnpa", "pcr", "impairment_cr",
 "net_interest_income_cr", "cost_of_funds", "nim", "cost_to_income",
 "crar", "disbursements_cr"]
```

- `gnpa` and `nnpa` are the bad-loan ratios. `gross_stage3` and `net_stage3` are often empty for the same company. A key listed in `available_kpis` can still have no value.
- Year-earlier figures are often missing. Compare with the previous quarter and say so. Do not call the sector view again for last year.
- Most ratios are `source: "earnings_call"`. Mark them as stated by management.
- Negative operating cash flow normally means the loan book grew, as for banks.

### Debt

`debtToEquity` counts everything an NBFC borrowed: loans, debt securities, deposits and subordinated debt. Use it as given and compare it with the peers. For the change since March, call `get_annual_metrics`, which holds debt and equity at the last two year ends. High debt is normal for a lender: read it with capital adequacy (`crar`) and bad loans. If `crar` is empty, say it is missing and do not judge whether the debt is safe. The industry median includes many small companies that barely lend, so the named peers are the better comparison.

### Why an NBFC's profit moved

Compare net profit growth with net interest income growth, using `quarterlyData` in the summary for last year. Then look at `impairment_cr` (loan-loss charges), fees and costs. Last year's figures for these are often missing: compare with the previous quarter, label the column, and say that the yearly change is not fully explained. Rising loan-loss charges with rising bad loans is a concern even when profit grows.

## Insurers

`companyInfo.industry` in the summary says which kind. Call the `sector` view with the latest `period`, `limit: 12`, and the matching `kpis`.

Life insurers:

```json
["gross_premium_cr", "net_premium_cr", "new_business_premium_cr",
 "renewal_ratio", "persistency_13", "persistency_25", "persistency_37",
 "persistency_49", "persistency_61", "expense_ratio", "solvency_ratio",
 "embedded_value_cr"]
```

General and health insurers:

```json
["gross_premium_cr", "net_premium_cr", "claims_ratio", "expense_ratio",
 "combined_ratio", "net_retention_ratio", "solvency_ratio"]
```

A key the company does not report comes back empty with a `reason`. That is missing data, not an error. `revenue_basis_mismatch` means the accounting changed, so give the figure without a comparison.

| Question | Life | General and health |
|---|---|---|
| Is it growing? | New business premium, net premium | Gross and net premium |
| Is the business good? | Persistency: the share of policies still being paid for after 13, 25, 37, 49 and 61 months | Combined ratio: below 100% means underwriting made money |
| Is it efficient? | Expense ratio (lower is better) | Expense ratio, claims ratio |
| Is it well capitalised? | Solvency, minimum 150% | Solvency, minimum 150% |

- **Also leave out** `cost_to_income` and operating cash flow. For an insurer they do not show efficiency or cash strength.
- **Revenue** is usually net premium. Label it so. Net margin is then profit divided by net premium, not an ordinary margin.
- **Solvency** is 180 (percent) in the `sector` view and 1.8 (times) in the `peers` view. They are the same figure.
- **Persistency** covers different customers each quarter, so compare it with the same quarter last year. Mention a large move from the previous quarter, but do not build a concern on it alone.
- **Embedded value** is held for some insurers only.
- **Value of new business (VNB), its margin and annualised premium (APE)** are not in the `sector` view. Use them only if they appear in guidance, and mark them as stated by management. Otherwise list them as missing.
- **Combined ratio:** quote it as given. Do not add claims and expense ratios to get it.
- **New accounting:** some insurers changed during FY27. Do not compare revenue or claims ratios across that change when the tool leaves them blank.
- **`equity_inconsistent` flag in the peers view:** it can appear only because equity grew by more than 5% since March. Do not write that the filings disagree. Give ROE and P/B with their period, and say the industry median is missing if it is.

### Why an insurer's profit moved

- **Life:** compare profit growth with net premium growth, then look at the expense ratio. New policies cost money at the start, so fast new business can hold profit back. Offer this as a possible cause, not a finding. Investment income, claims and policy reserves are not in these views, so say the data does not split them.
- **General and health:** compare profit with the change in the combined ratio. If the combined ratio is above 100% and the company still made a profit, income from outside underwriting, usually investments, covered the gap.
