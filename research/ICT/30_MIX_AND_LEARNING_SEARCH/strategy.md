# 30. Momentum plus dips, a yearly re-trained model, and month-end [Experimental]

2026-12-27. Same aim as card 29 (at most two losing months in 2026, 50% wins, weekly trades). **Nothing met it.** US100, gold
and 13 forex pairs from HistData to 2026-11-13; assumed costs of 0.01% a round trip (0.015% on crosses, 0.02% on dips and
month-end) plus financing. Exploratory scripts and raw output: `results/ict/round27` (the scripts read price files prepared by
`code/hh.py`; paths point to a temporary folder). 25 further trials, family total 198,588.

| Idea | Old years | 2023 to 2026-11 | 2026 |
|---|---|---|---|
| Long-only momentum (band 1.5) with the two dip rules, chosen on 2012-2022 | +9.3% a year, 56% wins | +7.4% a year, 51% wins | +1.8% a year, 43% wins, 4 losing months |
| Original momentum (band 1.0) with the dips, not the chosen version | +7.8% a year, 45% wins | +10.0% a year, 47% wins, worst drop -3.6% | 41% wins, 4 losing months |
| Model re-trained every year on the past only (ridge and boosted trees, 16 set-ups) | best Sharpe 0.27 (2015-2022) | best Sharpe 1.15, on a set-up at -1.08 before | 3 to 9 losing months |
| US100 from the last day of the month to the fourth day of the next | t 0.64 | t 0.45 | 4 losing months |

Each part is sized to 1% monthly volatility on 2012-2022. The chosen momentum leg alone has t 0.20 since 2023. The momentum and
dip rules had been seen on 2019-2026 before, so the first two rows are not clean tests; the pairing is new.

None of the rules chosen on old data in rounds 23 to 27 kept to two losing months in 2026. Five unchosen versions did (card 28, follow-up).
