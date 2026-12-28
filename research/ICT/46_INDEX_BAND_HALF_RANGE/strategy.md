# 46. US100 and US500: buy far below the 20-day average, wait for half a day's range of profit [Experimental]

2026-12-28. The user asked for 85% wins or more with a loss costing at most two wins. Scripts and output: `results/ict/index-band-far` (the search scripts read price
files from the session's scratch folder). Net of an assumed 0.02% a trade and 6% a year financing. R is the amount lost at the stop.

## Search

All saved rounds were read against the target first: no rule met it before and after 2022 beyond what shuffled signals give. Then 82,485 versions of buying index and gold dips
(limit depth, stop, days, profit needed to leave) were run, and shuffled signals twice. 226 had 85% wins and a loss of at most two wins before 2022; later they won
81.0% with a loss of 2.01 wins (+0.181R). Shuffled: 400 and 16 such versions, later 73.5% and 71.0%.

## Rule, written before any price before 2010-11-14, or any index other than these two, was read for it

Buys only, US100 and US500, each on its own. Days are 09:30 to 16:00 New York. "Average range" is the mean high-low range of the last 14 days.

1. The close is more than two standard deviations below its 20-day average.
2. From 16:05, buy limit half an average range below that close, cancelled at 16:05 the next trading day. No fills from 16:40 to 20:00.
3. Stop three average ranges below the entry.
4. Out at 16:05 on the first day that closes at least half an average range above the entry, or after eight trading days.

2011-2021: 95 trades, 87.4% wins, +0.28R, t 3.72, loss 2.05 wins. 2022-2026: 48 trades, 87.5%, +0.25R, t 3.08, loss 2.10. 2022-2026 was in view when this was picked.

**Clean test, once** (`daily46.py`, Yahoo daily bars): US100 and US500 before 2010-11-14. A relative of this rule, leaving at the first profitable close, already failed on those
years (card 44), so they are not perfectly clean. It passes with 82% wins or more, a loss of at most 2.5 wins, a gain, and fewer than 5% of random sets as good. US30
and eight other stock indexes, never read for this, are reported beside it.
