# What matters in each sector

Use this page when `entityType` is `STANDARD`. `companyInfo.sector` and `industry` in the summary say which row applies.

## Where the figures are

`get_company_analysis` view `earnings`, under `earningsCall.intelligence`:

| Field | Holds |
|---|---|
| `sector_metrics` | Operating figures stated on the call, such as bookings, attrition or occupancy |
| `business_growth` | The same kind of figure in words, often with its growth and period |
| `order_book_waterfall` | Opening, inflow, executed and closing orders |
| `segment_matrix`, `geo_matrix` | Split by business line and region |
| `capacity_pipeline` | New capacity, with status and date |

The `sector` view is for lenders and insurers. For other companies it returns nothing.

## Rules for call figures

1. **Management stated them.** Say "on the Q2 FY27 call" once in the section. They are not audited or filed.
2. **Names vary.** The same figure can be `presales`, `presales_cr` or `order_inflow`. Go by meaning, not by the exact key.
3. **Use a figure only if its unit and period are clear** from the key or from `business_growth`. Otherwise leave it out. A lone number such as `capacity_mw: 660` may be one project, not the company.
4. **Skip what does not describe the business now:** population, market forecasts, long-term ambitions, product counts.
5. **Filed results win.** If the call's revenue, margin, profit, cash flow or debtor days differ from the filed figure, use the filed one.
6. **Do not work out growth from two calls** unless both state the same measure on the same basis. A growth rate management gave is fine.
7. `earningsCall` null or empty means no call is held for that company. Many smaller companies hold none. Say so in "What the data does not show", name the two or three measures from the table below that are missing, and use filed figures only.
8. `order_book_waterfall` can hold bookings or a single deal. Read its `note` before calling it an order book.
9. **Check the currency.** Fields ending `_cr` in `segment_matrix` and `geo_matrix` can hold US dollars in millions. The `note` or `business_growth` shows it: "$172 million" is not ₹172 Cr.
10. **Check what the figure counts.** `subscriber_millions: 1.3` can be additions, `churn_rate: 0.6` can be customers lost in millions, `net_debt_cr` can be net cash, and a developer's `revenue_cr` by city can be bookings. If the size does not fit the name, trust the sentence in `business_growth`, or leave it out.
11. **Watch for industry totals.** Fund inflows, market size or total vehicle sales may be the whole industry, not the company.
12. **`executive_summary` can attach a figure to the wrong unit.** Compare it with filed revenue before using it.
13. **Two call figures disagree:** use neither, or give both with the reason if the call explains it. A quarter-on-quarter rate beside a year-on-year one is not a conflict, but label each.
14. **Units:** ₹1 billion is ₹100 Cr. ₹1 trillion or ₹1 lakh crore is ₹1,00,000 Cr.
15. A figure is a fact only with a comparison. If there is none, state the level and do not call it good or bad.

## By sector

| Sector | Look for on the call | Read the filed figures this way |
|---|---|---|
| IT services | Constant-currency growth, deal wins, attrition, utilisation, headcount | Rupee revenue growth includes currency. Constant-currency growth is the cleaner measure |
| Realty | Bookings (pre-sales), collections, area sold, launches, net debt | Revenue and profit are booked when projects complete, years after sale. They lag. Bookings show demand and collections show cash. Inventory days run to thousands because land and unfinished flats are inventory. Not a warning alone |
| Pharma | US sales, India growth, R&D share of revenue, filings, plant inspections | One product can lift a year. Look for it in the call before calling growth steady |
| Hospitals | Occupancy, revenue per occupied bed (ARPOB), beds, length of stay | New hospitals lower margins at first |
| Hotels and restaurants | Occupancy, room rate, revenue per room; for restaurants same-store growth and stores | Strongly seasonal: October to March is the strong half for hotels. Compare only with last year |
| Retail | Same-store sales growth, store count, revenue per sq ft | Growth from new stores is not growth from existing ones |
| Telecom | Revenue per user (ARPU), subscribers, churn, data use | Heavy depreciation and spectrum debt. Read debt against EBITDA and interest cover |
| Metals and mining | Volume, realisation and EBITDA per tonne, production cost | Profit follows commodity prices. A low P/E near a price peak is normal and not a sign of cheapness |
| Cement | Volume, realisation and EBITDA per tonne, capacity, utilisation | Compare with the same quarter: the monsoon quarter is weak |
| Autos and components | Units sold, exports, electric share, order book | Festive timing moves sales between Q2 and Q3 |
| Power and utilities | Capacity, plant load factor, units generated | High debt is normal where returns are regulated. Read interest cover with it |
| Oil and gas | Refining margin, throughput, output | Inventory gains and losses swing profit from quarter to quarter |
| Capital goods and construction | Order book, order inflow, execution | Order book divided by 12-month revenue gives years of work. Check debtor days and cash flow |
| Consumer goods | Volume growth, value growth, gross margin, rural growth | Value growth without volume growth is price |
| Consumer durables | Volume growth, gross margin, dealers | Seasonal, above all for cooling products |
| Chemicals and fertilisers | Volume, utilisation, realisation, exports | Falling prices can hide rising volume. Fertiliser cash flow depends on when subsidy is paid |
| Asset managers, exchanges, brokers, depositories | Assets managed, share of equity assets, market share, fees; for brokers client numbers and funding book | Not lenders, though the sector says "Banking and Finance". Income follows market levels and trading volume. Other income can be gains on their own investments. Client money can distort a broker's cash flow and debt. Filed revenue and EBITDA include other income here, and operating margin and ROCE are blank: show EBITDA margin and net margin instead, and quote revenue from operations if the call gives it |
| Airlines | Fleet, load factor, yield, cost per seat | Debt is mostly aircraft leases. Currency swings pass through profit |
| Holding companies | Value of the stakes held | Profit is mostly a share of other companies. Consolidated revenue can belong to subsidiaries |

If the sector is not listed, use `business_growth`, `segment_matrix` and the filed figures. Do not invent a sector measure.

## In the report

Add a small table called "Business measures" under Results, with two to five rows: the measure, the figure and its period, and the growth management gave. Leave the table out when no call is held.
