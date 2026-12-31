# Earnings and cash evidence

Use the same reporting end, duration, scope and currency for every step of a reconciliation. Keep a separate line for each scope. Reuse responses within a report. Follow only the relevant branch for each issuer.

## Explain the change in profit

Select current and prior-year rows by quarter_end_date from `get_company_analysis` view `quarterly`. Parse numeric strings, preserve signed amounts and zero, and leave missing inputs unknown. For each period:

1. Start at profit_before_tax_cr (PBT). Compare current_tax_cr + deferred_tax_cr with tax_expense_cr where both components exist. Show any difference separately and use signed total tax once. Avoid an effective tax rate on a loss.
2. Subtract tax from PBT. Compare with continuing_profit_cr. Use regulatory_and_other_adjustments_cr if present and reconcile it to the difference. Otherwise disclose the calculated difference as an unexplained post-tax adjustment. Check whether associates or other lines are already included before attributing it. Never infer a regulatory cause or recurring profit from a residual.
3. Compare net_profit_cr (PAT) with continuing profit. Explain the difference with signed associates, discontinued operations and non-controlling interests only where their treatment and scope are verified. Leave any remaining amount unallocated. Confirm the earnings basis for EPS before calling profit attributable to owners.
4. Reconcile **change in PAT = change in PBT − change in tax + change in post-tax adjustment + change in PAT less continuing profit**. Show the largest signed contributions in ₹ Cr and both periods. Split out evidenced components once. A calculated difference closes the arithmetic by construction and leaves the cause open. Explain any rounding. Where inputs are absent show only supported steps. Never infer a zero from an omitted line.
5. For an operating business compare the EBITDA change with the PBT change. Attribute intervening amounts only to disclosed lines. For financial firms start at PBT if available and use the sector evidence below to interpret performance separately.

## Trace operating cash

Use `get_company_analysis` view `cash_flow` for the requested reporting period. Check flow_basis, flow_period_end and carried_forward. Get view `provenance` with metrics ["ocf_cr","free_cash_flow_cr"] for the current and comparable prior snapshot. For annual periods use `get_annual_metrics` view `provenance` with the matching year. For a carried observation show its actual end and seek the original period when needed.

- Match amounts to source_date, scope, months and filing. If filing or published_on is blank inspect inputs[].file, end, scope and published_on. Preserve each dated input for derived values. Use the latest required publication as the earliest possible availability. With an unknown input date leave historical availability unverified.
- Label both periods and cite dated filing references or links. Flag conflicts and missing dates. Compare like durations only. Avoid summing snapshots or dividing H1 cash by quarterly profit. Compare operating cash with free cash using the supplied formula, including asset sales and intangibles where indicated. Explain the change in cash consumed by net investment. Keep TTM ratios separate.
- Skip industrial cash conversion for lenders and insurers. Use funding, asset quality and solvency as appropriate.

## Choose the sector evidence

Use `get_company_analysis` view `sector` with an explicit period for supported financial entities. Inspect available_kpis, scope and each reading's source and comparison bases. Reuse returned readings and request missing relevant keys using kpis from that list. Respect the catalog limit. Compare YoY first and QoQ where meaningful. Use percentage points for ratios. Show a supporting driver and a counterindicator when evidence permits. Never mix a standalone KPI into consolidated profit arithmetic.

- Banks — NII and NIM against advances, deposit growth, gross and net NPA, credit cost and capital. Check CET1, Tier 1 and CRAR together. Require eligible XBRL or earnings-call evidence. Keep conflicts distinct from missing values.
- NBFCs — AUM growth and funding costs alongside NIM, GNPA, NNPA, credit cost and CRAR. Distinguish AUM from loans and NII from margin.
- Life insurance — match APE or new business premium with VNB, VNB margin, persistency by cohort and solvency. Match cumulative and quarterly periods before drawing conclusions.
- General insurance — use matched earned premium, claims, expenses, combined ratio and solvency. Separate underwriting and investment returns.
- Other businesses — use `get_company_analysis` view `earnings` and `get_company_about` view `segments` for dated operating measures such as volume and realization, occupancy and room rate, or capacity commissioned. Check the actual call period. State when evidence is unavailable.

In a full report include a compact current/prior/change table, a dated cash or financial-risk section and the next evidence that could change the interpretation. In a results review compress the same checks to the profit driver, one cash or funding finding and the most relevant KPI comparison within the word limit. Name any material evidence gap.
