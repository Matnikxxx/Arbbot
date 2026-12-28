# 50. US100 and US500: buy a close at the low, 70% wins [Experimental]: candidate for number 4

2026-12-28. The user asked for more return from a strategy with 70% wins or more and at least a trade every two weeks, with no other condition. Scripts and output:
`results/ict/index-low-close-70`. Net of an assumed 0.02% a trade and 6% a year financing. R is the amount lost at the stop.

## Search

Saved rounds were read for 70% wins and 26 trades a year; index dips gained later, most of the rest did not. Then 6,374 versions of buying a weak close in US100, US500 and gold were run:
1,243 won 70% with t above 2 before 2022 and later won 73.8%, +0.072R (shuffled: 498 and 162, -0.024R and +0.015R). On days when card 37 gives no signal, only two of 3,627 passed and both
lost later: **there is no separate edge outside card 37's days.**

## Rule, written before its test on older prices

Buys only, US100 and US500, each on its own. Days are 09:30 to 16:00 New York. "Average range" is the mean high-low range of the last 14 days. The signal is card 44's; the order and exits differ.

1. The close is in the lowest tenth of the day's range.
2. From 16:05, buy limit a quarter of an average range below the close, cancelled at 16:05 the next trading day. No fills from 16:40 to 20:00.
3. Stop 1.5 average ranges below the entry.
4. Out at 16:05 on the first day that closes at least a quarter of an average range above the entry, or after ten trading days.

2011-2021: 326 trades, 72.1% wins, +0.157R, t 3.16, loss 1.7 wins. 2022-2026: 152 trades, 75.7%, +0.218R, t 2.50, up all five years. Stop 2 had a higher t before 2022 (3.53) but less
return a year; its 2022 lost 3.4R. Both had been seen when this was picked.

**Test, once** (`daily50.py`, Yahoo daily bars): US100 and US500 before 2010-11-14. The signal was already read there for card 44 with other exits, so it is not clean. It passes with 70%
wins, a gain, and fewer than 5% of random days with the same order and exits as good.

## Result: just below the mark on older prices (2026-12-28)

| Yahoo daily bars | Trades | Wins | Average trade | t | Random sets as good (average, wins) |
|---|---|---|---|---|---|
| US100 and US500, 2011-2026 (known) | 445 | 71.9% | +0.098R | 2.49 | 0.4%, 8% |
| **US100 and US500 to 2010-11 (locked test)** | 1,131 | **69.2%** | **+0.019R** | 0.78 | 3.2%, 21% |
| 2001-2010 of these | 435 | 73.8% | +0.092R | 2.54 | |
| US30, all years | 545 | 69.4% | +0.012R | 0.40 | 3.7%, 10% |

It misses the 70% needed by 0.8 points. It gained and beat random days, but the gain is small and vanishes at three times the cost; it lost before 1993 (-0.065R). Any day with these exits wins 68%, so the
win rate itself comes from the exits. On Yahoo's 2011-2026 days it makes about half the HistData figure: which days close in the lowest tenth depends on the source.

## Checks on HistData minutes (`v50.txt`, `v50r.txt`)

- Random prices, no costs: 2,291 trades, 61.0% wins, +0.011R, t 0.52. The engine creates no edge.
- All neighbours gained before and after 2022 (lowest 5% to 20%, limit 0.1 to 0.5, stop 1 to 1.75, 5 days, profit 0 to 0.5, cost x3). The mirrored sells lost.
- 44% of its trades overlap a trade of card 37 in the same index. Splitting trades by that overlap would use the future (card 37's order can fill later), so it is not used. By what is known at the signal: with
  card 37's signal 238 trades gained in both periods; without it +0.046R (t 0.69) before 2022 and +0.355R after.

## At 2% risk a trade, 2022 to 2026-11-13

| | 2022 | 2023 | 2024 | 2025 | 2026 | Losing months | Worst drop |
|---|---|---|---|---|---|---|---|
| Card 50 alone | -0.2% | +16.6% | +21.0% | +16.9% | +15.4% | 5, 5, 1, 0, 1 | -12.8% |
| Cards 37, 39, 40 | +25.4% | +24.6% | +21.8% | +32.5% | +28.6% | 2, 3, 0, 2, 3 | -10.0% |
| With card 50 | +25.1% | +45.3% | +47.4% | +54.9% | +48.3% | 3, 3, 1, 0, 3 | -13.5% |
| Cards 37, 39, 40 at 3% risk | +39.6% | +38.6% | +33.7% | +51.7% | +45.0% | 2, 3, 1, 2, 3 | -14.9% |

Most of what it adds could also be had by raising the risk on the first three to 3%.

The user accepted it on 2026-12-28 and it joined the simulated forward test with its own balance (`forward/README.md`). No order has been placed.
