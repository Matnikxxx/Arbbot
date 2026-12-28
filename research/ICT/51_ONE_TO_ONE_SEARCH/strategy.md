# 51. 90% wins at 1:1: nothing found [Experimental]

2026-12-28. The user asked for a number 5 with 90% wins or more at 1:1 (target as far as the stop). Scripts and output: `results/ict/one-to-one` (they read price files from the
session's scratch folder). Net of assumed costs. A stop is counted before a target inside one bar. Chosen on prices before 2022.

30 markets (US100, US500, gold, silver, forex); signs of dips and strength, buys and sells, several entries and filters. Daily signals are filled on minutes, with stops of 0.25 to 3 average ranges and at
least 33 trades before 2022. Shuffled means the same signals moved to other days.

| Signals | Versions | Best win rate before 2022 | Shuffled |
|---|---|---|---|
| Daily | 890,818 | 84.8% | 84.8% |
| 4 hours | 66,686 | 69.4% | 69.1% |
| 1 hour | 69,120 | 60.0% | 64.9% |
| 15 minutes | 18,432 | 55.6% | 56.3% |

**None reached 90%, or even 85%.** The 16 daily versions with 80% or more won 53.1% after 2022 (best 70.0%): their record was luck in small samples.

Earlier rounds were also read for exits on closes where the average loss is at most 1.2 average wins. On real signals the ones above 85% (27 versions, one round) were sells and buys in forex on small samples; the
best 30 of that round lost afterwards (-0.076R) with losses of six wins.

The closest that held: US100 at a five-day low that closes in the lowest fifth of its day, limit 0.5 and stop 3 average ranges, out at the first close 0.3 of a range in profit or any better close from day two.
107 trades, 76.6% wins, +0.166R, loss 1.2 wins, then 61 trades, 77.0%, +0.119R, loss 1.5 wins, up all five years. Not proposed: 89% of its trades since 2022 overlap card 37 in the same market, so it
would double that risk. With a true fixed 1:1, dips in US100 and US500 win roughly 60% to 65% after 2022.

Not a strategy. No order has been placed and no forward test has been started for it.
