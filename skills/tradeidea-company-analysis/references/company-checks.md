# Promises, orders, expansion, people and audit

These say whether growth will continue and whether the figures and the people behind them can be relied on. Each part ends in a judgement, not a list.

## Said and done

**Where:** `earnings` view, `sayDo`: promises from earlier calls with a verdict and evidence. `guidance` view with `guidance_detail: "statements"` and `period` set to the current year, such as `FY27`: the targets in each call of the year. If a new year has just begun, ask for the last one too.

The stored verdicts are a start, not the answer. "Restated" is the most common, and only means management repeated the target. So test each numeric target against what has happened:

1. Pick targets with a number and a period that filed results or the call's own totals can test: revenue growth, margin, order inflow, debt, capacity, stores.
2. Work out **progress so far** against **time gone**. Orders of ₹7,334 Cr against a full-year target of ₹25,000 Cr is 29% done with half the year gone.
3. Work out **what is still needed**, and compare it with what the company did in the same part of last year. Many Indian companies earn more in the second half, so a first-half margin below target can still be on track.
4. Give your own verdict:

| Verdict | Use when |
|---|---|
| Delivered | A filed figure or a completed event shows it |
| On track | Progress matches time gone, or last year's pattern closes the gap |
| Behind | What is still needed is well above anything done before, or the figure is moving the wrong way |
| Quietly dropped | On an earlier call and missing from the latest one. Say "not mentioned", not "abandoned" |
| Cannot be checked | No number, no date, or no data |

- **Did the target move?** Compare the same target across calls. Cut, raised, or pushed to a later date is a finding.
- Ignore a stored verdict whose evidence is about something else. A quote that only repeats a promise is not delivery.
- **How do they answer?** `intelligence.pushback_summary` and `analyst_pushback` show which questions were avoided. Name the subject if it matters to the case. Do not repeat the tool's credibility ratings.
- End with one sentence on whether this management's targets can be relied on, and on how many checks that rests. Fewer than four: "too few to judge a record", but still give the ones you have.

## Orders

For companies that work from orders: capital goods, defence, construction, railways, power equipment, IT and some component makers.

**Where:** `earnings` view, `order_book_waterfall` (latest call), `get_company_about` view `annual_report`, `order_book` (usually March), and `get_positioning` view `order_wins` (announced since).

Work out:

- **Cover:** order book ÷ last 12 months' revenue, in years.
- **Replacement:** new orders ÷ revenue for the same months. Below 1 the book is shrinking, and today's growth is using up tomorrow's work.
- **Direction:** the latest book against March or a year earlier.
- **Cross-check:** opening book + new orders − revenue should land near the closing book. If it does not, say the figures do not tie.

Traps:

- `opening_cr` equal to `closing_cr` is a copy, not an unchanged book. Take the opening figure from the annual report.
- Announced wins are part of all orders. Add only wins dated after the latest stated book, and call the total "at least".
- Letters of intent, lowest-bidder positions and pipelines are not orders.
- Revenue growing fast while the book shrinks is a finding. Put it in "What the numbers say".

## Expansion

**Where:** `get_positioning` view `expansions` (projects, yearly capital spending, unfinished projects), `earnings` view `capacity_pipeline`, and unfinished projects and fixed assets in the summary.

Answer four questions:

1. **How big?** Capital spending ÷ depreciation. About 1 only maintains what exists. Above 2 is a large expansion.
2. **How far along?** Unfinished projects as a share of fixed assets, and whether that is rising or turning into finished assets.
3. **Who pays?** Operating cash flow against capital spending, and the change in debt.
4. **When does it earn?** The start date and any capacity figure given, and whether earlier dates have slipped.

No project filings does not mean no expansion: a large company may not announce each project. Then rely on spending and on the call. Never add capacity across filings, because updates repeat the same project. Capacity from the call needs a clear unit and date.

## Management

**Where:** `get_company_about` view `management`. Use `get_management_changes` only when exits are above zero, for names, dates and reasons.

- **Stability:** exits of the managing director, the finance head and other key people. A finance head or auditor leaving mid-term matters most. Give the reason if one was filed.
- **Who runs it:** how long the managing director has served. Long service is stability, and also a succession question.
- **Board:** share of independent directors. Listing rules generally ask for half when the chair is an executive or a promoter, and a third otherwise. Below that, say so. State-run companies often fall short because the government makes the appointments.
- An independent director near ten years is close to the limit.
- Blank start dates and blank pay are gaps, not findings. `coverage` other than "tracked" means changes were not followed: do not write "no exits".
- Do not list the board. One or two names at most.

## Audit and hidden liabilities

**Where:** `get_company_about` view `annual_report`. It holds the audit, the statutory checks, disputed amounts, ratings and fees in one response. It is the last full year: give the year.

| Read | Say |
|---|---|
| `auditor.opinion` | "Unmodified" is a clean opinion. Anything else is a main concern: say what was qualified |
| `auditor.key_audit_matters` | Where the auditor worked hardest. They are not faults. Name one only if it bears on your findings, such as revenue recognition at a company with rising receivables |
| `caro.answers` | Loan default, fraud, unpaid dues, cash losses. Any `true` is a concern. `null` is unknown |
| `contingent_liabilities` | Total and share of net worth, and the largest item. Below 5% is small. Above 25% needs a sentence on what happens if it goes wrong |
| `credit_ratings` | The rating, and above all an upgrade or downgrade |
| `audit_fees` | Only when other services are larger than the audit fee, or the fee jumped |

"Clean opinion for FY26" is a fact. "The accounts are clean" is not something the data can show. If the section is missing, say that the audit report was not available, and suggest reading it.
