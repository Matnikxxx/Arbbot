# 52. In and out within 4 hours, 85% wins: nothing found [Experimental]

2027-01-02. The user asked for an intraday strategy: 4 or more trades a month, 85% wins or more, out within 4 hours, no losing year since 2020, at most 2 losing months a year, and at least 6% in every other month.
Scripts: `results/ict/four-hours/code` (they read price files from the session's scratch folder). Net of 0.02% a round trip. A stop is counted before a target inside one bar.
Chosen on 2011-2019, read on 2020 to 2026-11-13. US100, US500, gold and nine forex pairs, alone and in groups, buys and sells. Shuffled means the same signals moved to other times.

| Signals | Versions | Passed, even choosing with hindsight on 2020-2026 | Shuffled |
|---|---|---|---|
| 15 minutes | 704,298 | 0 | 0 |
| 1 hour | 506,252 | 0 | 0 |
| One order a day, 0.1 to 1.5 average ranges from the close | 176,232 with 4 trades a month on average | 0 | 0 |

"Passed" here means 85% wins, seven rising years and at most 2 losing months a year. The 6% a month was not even applied. At zero cost the 15-minute versions on US100, US500 and gold also gave 0.

The 541 versions on 15 minutes with 85% wins before 2020 averaged -0.011R afterwards. Closest with hindsight: US100 in the New York morning after a 15-minute close below the previous day's low on a day after a dip, stop 2 and target
0.1 average ranges. 460 trades since 2020, 90.0% wins, +0.012R, or about 0.07R a month (roughly 0.1% a month at 2% risk), up to 4 losing months a year; before 2020 it lost (-0.005R).

**A bug was found and fixed.** With 15-minute signals several limit orders could wait at once. The first version took them in the order of their signals, not of their fills, which uses knowledge of later
prices. It made buying after a 0.7-range rise in 4 hours look good (+0.074R, then +0.057R). On random walks at zero cost the rule also earned +0.050R (t 8.4), which exposed it. With orders taken as they fill,
random walks give +0.004R (t 0.6) and the rule gives +0.039R, then +0.023R (t 1.0). It loses on seven markets that played no part in choosing it (-0.012R, then -0.047R). Rejected. All 15-minute numbers above
are from after the fix. The one-order-a-day engine is slightly pessimistic on random walks (about -0.004 to -0.014R).

Not a strategy. No order has been placed and no forward test has been started for it.
