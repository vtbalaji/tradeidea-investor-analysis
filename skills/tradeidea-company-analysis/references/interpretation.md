# From figures to meaning

A report that lists correct figures but says nothing about them has failed. The reader can see that profit rose 34%. They need to know whether it will last, what the headline hides, and what the price depends on.

## The test for every finding

A finding has four parts. If you cannot fill in the third, it is a figure, not a finding: put it in a table or leave it out.

1. **Claim:** one sentence that someone could disagree with.
2. **Evidence:** two or three figures with periods, from different parts of the data where possible.
3. **So what:** what it means for the quality, durability or price of the earnings.
4. **What would prove it wrong.** This feeds "What would change this view".

- Figure: "Refining profit rose 77.9% and digital profit rose 18.1%."
- Finding: "Most of this quarter's growth is borrowed from the oil market. Without refining, segment profit rose 10.9%, not 35.5%."

## Questions to work through

Do the sums for each that applies. Keep the three or four with the largest effect on the picture.

| Question | How to work it out |
|---|---|
| **What is growth without the biggest driver?** | Take the segment that moved most out of both periods and work out the growth of the rest. No segments: use profit before other income |
| **What if the unusual part goes back to normal?** | Replace the unusual figure with its average over the previous four quarters. Take tax off the difference at the quarter's tax rate. Compare the result with a year earlier. Say that this is arithmetic, not a forecast |
| **Is the comparison fair?** | Look for an unusual quarter or year in the base. Then give growth with other income taken out of both sides |
| **Where does the money sit, and what does it earn?** | Last four quarters of segment profit divided by segment assets, for each segment. It shows which business holds ROCE down |
| **Is spending turning into profit?** | Compare the rise in unfinished projects, fixed assets and debt with the rise in operating profit |
| **Who keeps the profit?** | EPS growing at a different rate from net profit means the share belonging to minority owners of subsidiaries, or the share count, changed. Earnings per share is what this company's holders get |
| **Is interest eating the growth?** | Compare the rise in finance costs with the rise in operating profit, and with the rise in debt |
| **Does management's story fit the filing?** | Set the explanation on the call beside the filed trend. "Investing for growth" fits falling margins with rising sales. It fits less well when sales are flat too |
| **What does the price need?** | Compare P/E with profit growth and returns. Say what must improve for the multiple to look ordinary. A P/E on normal profit is fine. A price is not |
| **Do two facts disagree?** | Profit up but cash down, foreign holders selling while profit rises, margins up but returns down. The disagreement is often the finding |

## Joining facts

One fact is rarely the finding. Look for a chain, such as: unfinished projects are up, finance costs are up faster than debt, returns are down. Test whether new capacity has begun to earn by checking actual commissioning and utilization.

## Being honest about inference

- Filed figures are facts. Sums on them are "worked out from". A cause nobody stated is "our reading". Mark each one once.
- Give the reading that fits the evidence best, then the strongest case against it. When management and the figures point different ways, say what each says and which one the filed figures support.
- Take a position. "It remains to be seen" and "investors should monitor" say nothing. "The evidence leans towards X, because Y" says something.
- A position is about the business, not about what to do with the shares. No buy, sell or hold, no target price, no predicted profit.
- If the data really is unremarkable, say so in one line. Do not invent drama.

## Profit reconciliation

Compare absolute year-on-year changes for the same reporting basis. Use `get_company_analysis` view `quarterly` and select by end date. Bridge revenue to EBITDA using verified definitions. For each period show **Regulatory and other adjustments** between tax and continuing profit. Read `regulatory_and_other_adjustments_cr` in summary, quarterly or annual. Cross-check it, or calculate it on older responses, as `continuing_profit_cr − (profit_before_tax_cr − tax_expense_cr)` with signed total tax. Require all three values on the same basis. Preserve zero and leave missing inputs unknown. Allow for rounding. Report this as a calculated difference. Name a specific regulatory deferral only with filing evidence. Include it once in the PBT reconciliation. Continuing profit already includes it. Compare the change in adjustments with the change in PAT. Add associates only when excluded from continuing profit. Then check discontinued operations, minority interests and attributable PAT against EPS. Never add current and deferred tax again after total tax. Quantify any remaining unexplained difference after these steps. Check source notes before naming a cause. Similar changes alone cannot establish causation. Never infer interest from a coverage ratio or other income from a margin. Compare core with reported growth as a lead for investigation. Use rupees for loss or tiny bases.

## Before writing "the data does not show"

List a gap only after trying to close it:

- **Other income or finance costs in one quarter:** use disclosed amounts only.
- Compare debt on verified matching lease definitions only.
- **A year that looks out of line in a long history:** one with no total assets, far below the years on both sides, may be the parent company alone. Leave out that year only. The years on either side can still be compared.
- **An owner's stake a year ago:** give the change over the filings that do exist, with dates. That is an answer, not a gap.
- **A sector measure the company does not state:** use the segment margin.

What is left should be things that would change the reading if known. Say in a few words why each matters.
