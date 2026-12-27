# 35. US100 ten-day low, and a stack of three rare setups [Experimental]

2026-12-27. Aim set by the user: 70 to 75% wins, losses not much larger than wins, two trades a month in most months, a gain in each of the
last five years, at most two losing months a year. HistData to 2026-11-13. Assumed costs 0.02% a trade plus 6% a year
financing. Scripts and output: `results/ict/us100-low`. Percentages are of the account with a position its own size.

## A model on all facts: failed

Boosted trees on the 151 facts of card 31, seven markets, re-trained yearly on the past, taking the most confident setups (1:1, intraday
and held up to five days). At 30 to 150 trades a year 2022-2026 wins were 48 to 54% and the average trade -0.12R to +0.04R. Two of
four planned exit sets were run; the others were stopped.

## Oversold bounces with tighter exits

3,620 versions (seven signs, two trend filters, stops of 0.75 to 2 average days, targets of 0.35 to 1, limits of 2, 5 or 10 days, seven
markets). Of 99 that passed on 2011-2021 (72% wins, a loss at most 3.2 wins, t above 1.65), 74% gained after. The version with the highest
old t on US100:

1. US100 closes (16:00 New York, 09:30-16:00 bars) at its lowest close of ten days, and above its 200-day average.
2. Buy the next 09:30 open. Stop two 14-day average day ranges below, target 0.75 of one above.
3. Out at the 09:30 open two trading days after entry. One position at a time.

| | 2011-2021 | 2022-2026 |
|---|---|---|
| Trades | 181 | 79 |
| Wins | 75% | 73% |
| Average trade | +0.31%, t 3.72 | +0.30%, t 2.07 (by month 1.81) |
| Average loss | 1.5 wins | 1.6 wins |

By year from 2022: -4.4, +1.2, +9.8, +11.9, +5.0%. Random days in the same uptrends win 62% and make -0.01%; the rule beats 98.8% of random sets
since 2022. A second minute walk gave identical results on all 260 trades. At triple costs +0.26% a trade. The same rule on US500 made nothing after 2021, and
the old picks for the other four markets kept only a small part of their gain.

## Stack of three

The rule above, the gold weekly flush (card 31, 1% risk a trade) and USDJPY four down (card 33), each at full size.

| | 2012-2021 | 2022 | 2023 | 2024 | 2025 | 2026 to Nov 13 |
|---|---|---|---|---|---|---|
| Trades | 24 to 38 a year | 16 | 23 | 40 | 35 | 27 |
| Wins | 79% | 75% | 70% | 72% | 86% | 81% |
| Return, % | -3.6 to +18.5 | +0.8 | +6.4 | +14.5 | +19.3 | +9.4 |
| Losing months | 0 to 6 | 1 | 2 | 4 | 2 | 2 |

2022-2026: 141 trades, 77% wins, average loss 1.5 wins, 34 of 59 months with two or more new trades, 13 with none; worst drop on closed trades -5.5%, worst trade
-3.9%. Closed trades only: open losses are not in the drop.

## Limits

- The US100 rule was chosen on old data, but the same years had been read for related dip rules. The stack was put together after
  seeing 2022-2026, and its other two parts were picked with those years in view.
- 2016 lost 3.6% with six losing months, 2024 had four, and 2022 was nearly flat.
- All parts buy. The US100 rule stands aside below the 200-day average, so a bear market brings few trades.
- USDJPY four down has a stop six times its target: a loss there will be large (none since 2022, worst -3.0% before).
