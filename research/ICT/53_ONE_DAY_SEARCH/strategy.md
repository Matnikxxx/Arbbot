# 53. 90% wins within 24 hours: nothing found [Experimental]

2027-01-02. The user asked for 90% wins or more with every trade closed within 24 hours. Scripts: `results/ict/one-day/code` (they read price files from the session's scratch folder).
34 markets (US100, US500, gold, silver, UK, French, Japanese and Hong Kong indexes, and forex), alone and in groups. One order a day at the market or 0.1 to 1.5 average ranges below the close, stops of 0.5 to 3 and targets of 0.05 to 0.5
average ranges, buys and sells. Closed before weekends. Net of assumed costs and financing. Chosen on 2011-2019, read on 2020 to 2026-11-13. On random walks at zero cost the engine shows no gain (about -0.003R).

550,851 versions trade at least once a month on average. Shuffled means the same signals moved to other days.

| | Real signals | Shuffled |
|---|---|---|
| 90% wins before 2020 | 66,574 | 58,967 |
| of them with a clear gain (t above 2) | 927 | 376 |
| their result since 2020 | 89.1% wins, -0.011R | 88.9% wins, -0.006R |

A 90% win rate is easy to make with a small target and a wide stop. It did not make money. Shuffled signals did as well.

Two rules were good in both periods, found by looking at both, and were tested further:

| | 2011-2019 | 2020-2026 | Entering 15 minutes later |
|---|---|---|---|
| Buy six stock indexes after a close 2 deviations under the 20-day mean, against the 200-day trend; stop 1, target 0.1 | 94.0%, +0.054R | 94.5%, +0.049R | +0.005R, then -0.002R |
| Sell silver after a rise of 0.75 ranges; stop 1, target 0.1 | 91.5%, +0.040R | 90.9%, +0.050R | +0.012R (t 0.7), then +0.034R |

**Both are rejected.** They enter at the first minute of a session and half of the index trades end within about 12 minutes. HistData has bid prices only. When the spread is wide at an open the bid is low or unstable and recovers
by itself, which looks like a profit no trader could take. That is the likely cause, not a proven one. At a cost of 0.1%, plausible for silver, silver earns +0.001R before 2020. Even as tested they made about
+4% and +2.5% a year at 2% risk, and one index loss cost 8 wins.

Lesson for later cards: a rule that enters at a session open must survive an entry 15 minutes later.

Not a strategy. No order has been placed and no forward test has been started for it.
