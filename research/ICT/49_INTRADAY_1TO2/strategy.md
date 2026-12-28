# 49. Targets of two and three times the stop on 4-hour, 1-hour and 15-minute bars: nothing accepted [Experimental]

2026-12-28. The user asked for 65% wins or more at 1:2 or 1:3. Daily bars were searched for cards 44 and 45. Scripts and output: `results/ict/intraday-1to2` (they read price
files from the session's scratch folder). Net of assumed costs. A stop is counted before a target inside one bar.

30 markets on 4-hour and 1-hour bars and eight on 15-minute bars; 32 signs of dips and strength, four filters, buys and sells, three entries, three stops, both targets.

| Bars | Versions | Best win rate before 2022 | Shuffled | 55% or more | Top 50 by win rate, before and after | After, average |
|---|---|---|---|---|---|---|
| 4 hours | 132,932 | 53.8% | 54.0% | 0 | 49.9%, 37.1% | -0.007R |
| 1 hour | 138,240 | 45.5% | 49.2% | 0 | 42.4%, 33.2% | -0.132R |
| 15 minutes | 36,864 | 42.6% | 44.8% | 0 | 40.1%, 37.9% | -0.077R |

**None reached 55%, before 2022.** Shuffled signals did as well or better.

The closest that is not an index dip: buying US100 on 4-hour bars after a sharp rise (mirrored RSI(2) below 10) under the 200-bar average, limit 0.5 and stop 2 average ranges, 1:2. 84 trades,
48.8% wins, +0.383R, then 43 trades, 48.8%, +0.366R, up all five years. Rejected: its neighbours fall apart after 2022 (RSI limit 5: -0.049R, RSI limit 20: -0.033R, 10-bar extreme: -0.140R), gold makes
nothing, and it is one of 132,932. No older 4-hour prices exist to test it on.

Random prices: with 60 steps in a bar the engine showed +0.015R to +0.023R on market entries and -0.040R on limits. It shrinks as the steps get finer (3,000 steps: +0.006R, -0.005R and, at 1:3,
+0.011R, each within about two standard errors), so it comes from the test path jumping over the levels.

Not a strategy. No order has been placed and no forward test has been started.
