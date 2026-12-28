# 44. US100 and US500: buy a close at the low, target twice the stop [Experimental]: candidate for number 4

2026-12-28. The user asked for 70% wins with a win twice the size of a loss. Scripts and output: `results/ict/index-low-close` (the search scripts
read price files from the session's scratch folder). Net of an assumed 0.02% a trade and 6% a year financing. R is the amount lost at the stop.

## Search

Target fixed at twice the stop; 30 markets, 32 signs of dips and strength, five filters, four entries, 15 stop and time settings, buys and sells: 742,770 versions with
four or more trades a year, and as many with shuffled signals.

- One version in 742,770 won 70% before 2022, against 11 shuffled ones. The top 100 by win rate won 64.5% before 2022 and 46.6% after (-0.003R).
  **70% wins at 1:2 was not found.** Random prices give 33.5%.
- 784 versions had t above 2.5 and ten or more trades a year; 70% gained later (shuffled: 269, 26%). Most are buys of US100 and US500 dips.

## Chosen rule, written before any price before 2010-11-14 was read for it

Buys only, US100 and US500, each on its own. Days are 09:30 to 16:00 New York. "Average range" is the mean high-low range of the last 14 days.

1. The close is in the lowest tenth of the day's range.
2. From 16:05, buy limit half an average range below the close, cancelled at 16:05 the next trading day. No fills from 16:40 to 20:00.
3. Stop 0.75 average ranges below the entry, target 1.5 above.
4. Out at 16:05 ten trading days later if neither was reached. One position per index.

| | 2011-2021 | 2022-2026 |
|---|---|---|
| Trades | 264 | 114 |
| Wins | 46.6% | 45.6% |
| Average trade | +0.331R | +0.321R |
| t by month | 3.10 | 1.94 |
| Average loss in wins | 0.55 | 0.54 |

2022-2026 had been seen when this was picked, so it is not a clean test.

**Clean test.** The rule runs once on Yahoo's daily ^NDX and ^GSPC before 2010-11-14, with `daily.py`. On HistData days of 2011-2026 that tester gives 44.2% wins and
+0.336R. It passes if it gains, and beats random days with the same order and exits (fewer than 5% of random sets as good). The same run
tests cards 37 and 40, and the 90% candidate (close two standard deviations below the 20-day average). An earlier round read SPY and QQQ from 1993 to
2010 once for a different dip rule (card 23), so only the years before 1993 are fully unread.
