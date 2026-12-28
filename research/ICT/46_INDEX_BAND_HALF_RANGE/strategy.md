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

## Result: gained on older prices, but missed the pass mark (2026-12-28)

| Yahoo daily bars | Trades | Wins | Average trade | t | Loss in wins | Random sets as good (average) |
|---|---|---|---|---|---|---|
| US100 and US500, 2011-2026 (known) | 113 | 85.8% | +0.238R | 3.78 | 2.2 | under 0.01% |
| **US100 and US500 to 2010-11 (locked test)** | 226 | **73.5%** | **+0.054R** | 1.55 | 2.1 | 3.4% |
| US30, all years | 136 | 66.9% | -0.015R | -0.28 | 2.1 | 58% |
| Eight other indexes, all years | 1,060 | 70.2% | -0.024R | -0.89 | 2.6 | 24% |
| Eight other indexes, 2011-2026 | 514 | 74.7% | +0.035R | 0.97 | 2.6 | 0.8% |

- **It fails the written mark** (82% wins needed). It gained, beat random days and kept the loss near two wins, but expect wins nearer 70-75% than 87%.
- Any day with the same order and exits won 68% on the old prices, so most of the win rate comes from the exits.
- It lost before 1993 (-0.009R) and made +0.122R in 1993-2000 and +0.072R in 2001-2010.

## Checks on HistData minutes (`v46.txt`, `v46r.txt`)

- Random prices, no costs: 444 trades, 69.1% wins, -0.011R, t -0.38. The engine creates no edge.
- Neighbours all gained before and after 2022 (band 1.75 to 2.25, limit 0.25 to 0.75, stop 2 to 4, 5 to 10 days, profit 0.3 to 0.75). A looser band (1.75) fell to 74.2% wins after 2022.
- Three times the cost: 87.2% wins, +0.257R after 2022. The mirrored sells lost and gold made nothing.
- **95% of its trades overlap a trade of card 37 in the same index**, all of them since 2022. It is card 37's dip with a different exit, not a separate strategy; running both doubles that risk.
- At 2% risk: 2022 +5.3%, 2023 +5.2%, 2024 +3.4%, 2025 +0.6%, 2026 +10.0% to 13 November; 6 to 16 trades a year; trades closed in only four months of 2026. The largest loss was
  1.61R, from a gap over a weekend.

No order has been placed and no forward test has been started.
