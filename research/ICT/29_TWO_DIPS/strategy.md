# 29. Search for few losing months: time-of-day, trend, and the two dip rules [Experimental]

2026-12-27. Aim set by the user: gold, US100 and forex, at least one trade a week, 50% wins or more, at most two losing months in
2026, tested from 2023. **Nothing met it.** Prices are real, trades simulated, costs assumed.

## Round 26, time of day (`arbbot/ict/hours.py`, `configs/ict/hours26.json`): failed

163,800 windows on 15 markets were scanned on 2011-2022; one rule for each of six markets was frozen (commit cd7f7b9) before 2023
on was read. Account of all six: 2012-2022 +17.0% a year, t 5.4; 2023 to 2026-11-13 **-6.9% a year, t -1.69**. No single rule
reached t 1.65. Published time-of-day effects were recalled from memory and
not checked.

## Textbook trend rule, one version, no search (`hours.week_trend`): failed

Signs of the 1, 3 and 12-month change, held for a week. Forex (nine pairs) lost in both periods (-1.6% and -3.1% a year), gold lost
2012-2022 and gained after, US100 gained in both without reaching t 1.65. All were negative or flat in 2026.

## How much "at most two losing months" says about the next year

210,600 time-of-day rules (both directions), each year 2012-2026. A rule qualified in a year with at most two losing months, 50%
wins, 52 trades and a profit. Pooled over 2012-2025, 46,005 qualified: 7.8% qualified again the next year, 47% made money the
next year, with 5.0 losing months on average. In 2026, 4,537 qualify. The rules overlap heavily, so these are not independent.

## The two saved dip rules together on US100

No new choice of rules: card 27 (US100 half) and card 25, bought and sold at the next 09:30 open, half the account in each. Their
years from 2019 had been seen before. The pairing itself was picked here after its results were seen.

| Prices | Period | Trades | Win % | A year | Worst drop | Losing months |
|---|---|---|---|---|---|---|
| US100 CFD | 2012-2022 | 858 | 64 | +7.6% | -16.1% | 38 of 132 |
| US100 CFD | 2023 to 2026-11-13 | 312 | 61 | +11.2% | -4.8% | 2, 2, 3 and 4 (2026) |

On QQQ to 2026-12-24 (315 trades, 59% wins; sum of the two halves, marked to market): 2023 +11.4%, 2024 +7.5%, 2025 +18.9%, 2026
+2.8% with six losing months, three of them under 0.3%. A new trade came in 91% of weeks. No stop; worst trade -5.1% since 2023
and -10.6% before.

Since 2023 random buy days with the same exits made 0.17% a trade against 0.24% for the bounce rule, and the best of 200 random
runs made 0.35%, so much of the gain is the rising market. The three-down-days rule on QQQ alone has t 1.36 since 2023.

## Limits

2023 on is now used for the time-of-day family as well. Family trial count: 198,563 (34,762 + 163,800 + 1). HistData ends 2026-11-13.
