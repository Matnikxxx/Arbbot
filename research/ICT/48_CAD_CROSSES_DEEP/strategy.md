# 48. AUDCAD and NZDCAD: deep snap-back [Experimental]

2026-12-28. The user asked for 90% wins or more with a loss of at most three wins. Scripts and output: `results/ict/cad-crosses-deep`. Net of an assumed 0.02% a trade and 2% a year.

## Search

Saved rounds were read against this target, and four-hour and one-hour bars were tried on 30 markets. On four-hour bars 17 versions met it before 2022 (shuffled: 23) and none after;
on one-hour bars none did. In the daily rounds only index dips (cards 37 and 46) and AUDCAD with NZDCAD stood out; the latter is the only group apart from card 37.

## Rule, written before the test below

Both pairs, buys described, sells mirrored. Days run 20:00 to 16:40 New York.

1. At least three of the six oversold signs of card 39, with the close below its 200-day average (above it for sells).
2. From 20:00, buy limit one average day's range (14 days) below the close, cancelled at 16:39 the next day.
3. Stop 1.5 average ranges below the entry.
4. Out at 16:39 on the first day that closes in profit, or after 20 days.

2011-2021: 136 trades, 88.2% wins, +0.15R, t 3.31, loss 3.3 wins. 2022-2026: 51 trades, 88.2%, +0.18R, t 3.15, loss 2.7. It is card 39 with a deeper order and more patience,
without EURGBP, and was picked with 2022-2026 in view.

**Test, once:** both pairs before 2011, built minute by minute from AUDUSD, NZDUSD and USDCAD (2005 to 2010). The NZDCAD part was read for card 45 and part of AUDCAD for card 39, so it is not
fully clean. It passes with 85% wins, a loss of at most 3.5 wins, a gain, and fewer than 5% of random days with the same order and exits as good.

## Result: failed, rejected (2026-12-28)

Before 2011: 65 trades, 80.0% wins, +0.009R, t 0.14, a loss of 3.8 wins. Any day with the same order and exits: 80.5% and +0.001R; 47% of random sets did as well. AUDCAD lost
(-0.039R), NZDCAD gained (+0.068R). The variants tried (RSI below 10, stop 2, limit 0.75, 10 days) were between -0.024R and +0.009R. The prices are built from other pairs, and 65 trades is a small sample.

95% of its trades since 2011 also overlap a trade of card 39 in the same pair, so it would not have been a separate strategy.

Not a strategy. No order has been placed and no forward test has been started.
