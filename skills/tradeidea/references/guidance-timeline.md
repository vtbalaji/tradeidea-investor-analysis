# Verify guidance and expansion dates

Full reports must check the latest management guidance and the history of each material capacity target. Use this check before writing the forward cases or the expansion conclusion. Reuse sources already fetched.

## Find the latest outlook

1. Read `get_company_analysis` with views `earnings` and `guidance`, with `guidance_detail: "statements"` for the relevant reporting year. Compare document dates. Page only if needed to find a current or original statement about a material target. Check `get_announcements` for later updates, presentations or transcripts. Record the latest date actually checked. An endpoint may contain extracted statements and may omit Q&A or later updates.
2. Open the latest relevant transcript and check prepared remarks **and Q&A**. Search for the current fiscal year, growth, guidance, outlook, target, shortfall and revised. Read adjacent questions and answers. Attribute the answer to management. A question can cite the old target or propose a downside figure. Confirm what management accepted or rejected. Compare later official statements where available.
3. For each material target give the metric, period and scope, date and source, prior and latest position, and qualifiers. A maintained target with an acknowledged downside is distinct from a formal cut. A downside estimate is not a guaranteed floor. If management confirms the number in its reply, attribute it to management and date that confirmation. Show how much is needed in the remaining period using comparable reported actuals. Keep your own cases separate. If any needed source is unreadable, say “no target found in the available extract” and name the unchecked source. A blank extraction alone cannot support “management gave no guidance.”

## Trace each material expansion

1. Use `get_positioning` view `expansions`, call capacity disclosures and dated company announcements. Identify the same project or phase by asset or location, capacity increment, units and intended total. Check the original announcement or investor presentation first. If the available record covers only recent quarters, search earlier issuer presentations and exchange filings for the original date. The oldest statement retrieved may already be a revision.
2. Build a short timeline with the original target, latest revised target, disclosure dates, sources and actual status. Preserve quarter or half-year precision. Distinguish targeted commissioning, trial production, commercial operation and delivered output. A calendar date to fiscal half-year change is a schedule revision when the same milestone moves later. Balance-sheet movement or an empty project feed leaves actual commissioning unverified.
3. If two lines conflict, compare their as-of dates and check whether they describe different phases. Look for a later explicit commissioning notice or disclosed output. Show the conflict and traceability gap if unresolved. Use a future capacity contribution only as a conditional scenario with ramp-up assumptions.

## Source fallback

Start with MCP references and then use official exchange or issuer documents if the original or latest statement is missing. If a returned link fails, try the archive variant once or search the exact issuer, document type, date and topic on the exchange or company site. If the client cannot open a PDF, use indexed excerpts from the same official document where available. Identify excerpt-only coverage and leave any unsupported conclusion open. Verify the source is the correct issuer and phase. Cite publication links for the original, revised and actual observations separately. Never turn secondary summaries, model assumptions or hypothetical examples into management facts.

| Item and scope | Original target and source date | Latest stance and source date | Actual or next test |
|---|---|---|---|
| Illustrative line of 10,000 units | June, April presentation | Second half, October call | Commercial output unverified |
| Illustrative full-year sales growth | 12%, prior call | 12% maintained with a possible 2-point shortfall, latest Q&A | Show required sales for 12% and downside separately |
