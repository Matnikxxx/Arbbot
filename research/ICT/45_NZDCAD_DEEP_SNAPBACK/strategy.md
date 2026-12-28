# 45. NZDCAD: buy or sell a deep stretch beyond a 10-day extreme [Experimental]

2026-12-28. The user asked for 65% wins or more with a loss costing about half a win. Scripts and output: `results/ict/nzdcad-deep` (they read price files from
the session's scratch folder). Net of an assumed 0.02% a trade and 2% a year financing. R is the amount lost at the stop.

## Search

About 1.6 million versions with enough trades (30 markets, dips and strength, buys and sells): fixed targets of 1.6 to 2 times the stop, tight stops with an exit on the first better or first
profitable close, and one or two day holds. **None won 65% with a loss of at most 0.65 of a win both before and after 2022.** Twelve managed it before 2022; they won
33% to 50% later. Shuffled signals gave five.

The nearest group that kept its numbers is NZDCAD.

## Rule, written before any price older than 2011 was read for it

Days run 20:00 to 16:40 New York. "Average range" is the mean high-low range of the last 14 days. Sells are the mirror image.

1. The close is the lowest of 10 days.
2. From 20:00, buy limit one average range below that close, cancelled at 16:39 the next day.
3. Stop two average ranges below the entry. No target.
4. Out at 16:39 on the first day that closes above the day before, or after five days.

2011-2021: 117 trades, 68.4% wins, +0.162R, t 3.82, loss 0.82 of a win. 2022-2026: 43 trades, 74.4%, +0.199R, t 2.87, loss 0.85. The market was picked from 30 with
2022-2026 in view, so those years are not a clean test.

**Clean test.** NZDCAD before 2011, once. HistData has the pair from 2008 (already read for card 39, another rule in the same pair). Before that, NZDCAD is built as NZDUSD times USDCAD minute
by minute, from files never read. It passes if both parts together win 65% or more, gain, and fewer than 5% of random days with the same order and exits do as well.

## Result: failed, rejected (2026-12-28)

| Before 2011 | Trades | Wins | Average trade | t |
|---|---|---|---|---|
| Built from NZDUSD and USDCAD to 2008, then the real file | 46 | 52.2% | -0.066R | -0.84 |
| Any day, same order and exits | 329 | 53.5% | -0.050R | -1.51 |

60% of random sets did as well. Buys and sells both lost. Of the six variants tried, four lost and two were at zero (stop 3: +0.006R, limit 0.75: +0.003R). On 2012-2016 the built
prices gave 49 trades and +0.129R against 48 and +0.138R on the real file, so the building is not the cause. 46 trades is a small sample: it cannot prove the rule
never works, only that nothing supports it outside the years used to pick it.

Not a strategy. No order has been placed and no forward test has been started.
