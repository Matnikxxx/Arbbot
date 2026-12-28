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

## Result of the clean test (1974 to 2010-11, US500 from 1974, US100 from 1986)

The first run read no trades: Yahoo answered with monthly bars. The rule was not changed before the second run.

| Before 2010-11-14, daily bars | Trades | Wins | Average trade | t | Years up | Random sets as good |
|---|---|---|---|---|---|---|
| **Card 44, 1:2** | 843 | 37.4% | +0.067R | 1.16 | 17 of 34 | 0.3% |
| 90% candidate, US500, US100 and US30 | 397 | 83.6% | -0.006R | -0.27 | 17 of 38 | 50% |
| Card 37 (strategy 1) | 667 | 63.9% | +0.038R | 1.94 | 22 of 38 | under 0.01% |
| Card 40 (strategy 3) | 583 | 69.5% | +0.025R | 0.84 | 17 of 25 | not run |

- **Card 44 passes the written test, but weakly.** It gained and beat random days, yet the average is a fifth of the backtest's and not significant. It lost in 1974-1992
  (-0.147R) and gained in 1993-2000 (+0.222R) and 2001-2010 (+0.123R). US30 lost, before 2010 (-0.014R) and in 2011-2026 (-0.160R).
- **It depends on the price source.** For 2011-2026 the same tester gives 39.3% wins and +0.149R on Yahoo's cash indexes, against 44.2% and +0.336R on HistData. Which days close in the
  lowest tenth depends on the last minutes.
- **The 90% candidate failed.** Random days with the same order and exits win as often (83.3%). Rejected.
- **Card 37 holds up best**, at about a quarter of its backtest average. It lost before 1993 (-0.036R); 2001-2010 gave +0.110R, t 3.37.
- **Card 40 is close to zero**, also on Yahoo's 2011-2026 days (+0.012R). US500 and US30 lost with its rule. This tester understates it: +0.039R on HistData against +0.091R by
  minutes.

Limits of this test: daily bars miss the night; a stop is counted before a target; the assumed cost is today's, and nobody could trade these indexes so cheaply before
the late 1990s; many old opens equal the previous close. SPY and QQQ for 1993-2010 had been read once for another dip rule.

## Limits

- Wins under half the time. Ten losses in a row happened in 2011-2026, and the worst drop on closed trades was -19.8% at 2% risk. 2022 and 2023 were about flat.
- About half of its trades overlap a trade of card 37 in the same index, so both can lose together.
- No order has been placed and no paper or forward test has been started.
