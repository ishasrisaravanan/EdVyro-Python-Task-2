# Problems found in messy-orders-sample.csv

Find them yourself first (value_counts() on every column is a good start). Add rows until you have them all.

| # | Column | Problem | Example | How many rows | Fix | Function |
|---|---|---|---|---|---|---|
| 1 | order_date | Three different date formats | 17/08/2026 | | Parse all three, day first | parse_order_date |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |
| 7 | | | | | | |

## Decisions
- Blank quantities: kept as missing / dropped / filled? Why?
- Ambiguous dates such as 04/10/2026: day first or month first? How do you know?
