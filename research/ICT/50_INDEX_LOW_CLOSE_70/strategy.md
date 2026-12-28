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
