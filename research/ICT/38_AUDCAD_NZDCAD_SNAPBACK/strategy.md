# 38. AUDCAD and NZDCAD snap-back [Experimental]: not taken: returns too low, see card 39

2026-12-27. HistData minute bars to 2026-11-13. Net of an assumed 0.02% a trade and 2% a year financing. R is the amount lost at the stop,
before costs. Scripts and output: `results/ict/commodity-cross-fade` (the scripts read price files from the session's scratch folder).

Why it could work: Australia, New Zealand and Canada all export commodities, so these pairs tend to return after a stretch. This is a
reason, not proof.

## Rules (each pair on its own; buys described, sells are the mirror image)

A day runs from 20:00 to 16:39 New York. "Average range" is the mean high-low range of the last 14 days.

1. The day's close is below the 200-day average (sells: above).
2. At least two of the six signs of card 37 are true: RSI(2) below 10; close in the lowest fifth of the day; three down days in a row; lowest
   close of ten days; close more than 1.5 standard deviations below the 20-day average; a fall of more than 0.75 average ranges.
3. From 20:00 place a buy limit one full average range below the close. Cancel at 16:39 the next day.
4. Stop 1.5 average ranges below the entry (1.05% of price on average).
5. Sell at the first 16:39 close that is in profit after costs (0.04% above the entry), or after ten trading days.
6. One position per pair and direction at a time.

## Results

| | 2011-2021 | 2022-2026 |
|---|---|---|
| Trades (18 and 15 a year) | 195 | 73 |
| Wins | 87.2% | 86.3% |
| Average trade | +0.13R | +0.16R |
| t by month | 3.64 | 2.89 |
| Average loss | 3.3 wins | 2.6 wins |
| Years up | 10 of 11 | 5 of 5 |

| | 2022 | 2023 | 2024 | 2025 | 2026 to Nov 13 |
|---|---|---|---|---|---|
| Trades | 14 | 17 | 14 | 15 | 13 |
| Wins | 86% | 94% | 93% | 80% | 77% |
| Account at 1% risk a trade | +3.1% | +4.8% | +1.8% | +1.7% | +0.6% |
| Account at 2% risk a trade | +6.2% | +9.9% | +3.5% | +3.3% | +1.1% |
| Losing months | 1 | 1 (-0.01R) | 1 | 1 | 1 |
| Months with 2 or more entries | 4 | 5 | 4 | 4 | 2 |

Worst drop on closed trades since 2011: -3.1% at 1% risk, -6.2% at 2%.

## Checks

- **Random prices**, only financing charged: 1,015 trades, 77.2% wins, -0.015R, t -1.0. So about 77 points of the win rate come from the
  exit alone; the edge is the other nine or ten.
- **Random days**, same order and exits, either direction: 78% and 79% wins, about 0.00R. Random sets matched the average trade 0.04% of
  the time before 2022 and 0.4% after.
- **Second replay** written separately: the same 268 entries. Seven results differ (by up to 0.25R) because the 16:39 minute is missing in
  the data and each version sold at its next price. The table uses the lower set.
- **Shuffled signals** for this pair group (82% wins, loss at most 3.6 wins, t above 1.65 on old data): 335 real versions, 87% gained later;
  15 and 28 shuffled ones, 20% and 61%.
- **Costs**: at twice the assumed cost +0.09R before and +0.13R after 2021, but only three of five recent years up. Real spreads on these
  pairs must be checked; this rule needs a cheap broker.
- **Price must trade 0.03% through the limit**: 85% wins, +0.13R, t 1.76, four of five years up.
- **Each pair since 2022**: NZDCAD 92% wins, +0.20R; AUDCAD 84%, +0.13R, three of five years up.
- **Buys and sells since 2022**: buys 92% wins, +0.25R; sells 84%, +0.08R.

## More trades, weaker

The same rule with the limit at 0.75 average ranges: 134 trades since 2022 (27 a year), 86% wins, +0.13R, every year up, 2.2 losing months a
year. Before 2022 it won 84%, made +0.08R, lost in two years, and made nothing at three times the costs.

## With card 37 (each at its own risk, results kept separate above)

Monthly results are almost unrelated (correlation 0.05). Side by side at 1% a trade, 2022 to 2026: +8.9, +7.6, +2.7, +10.1, +8.0%; at 2%:
+18.4, +15.8, +5.5, +21.0, +16.5%. Worst drop on closed trades since 2011: -6.3% and -12.2%. Losing months: 3, 1, 3, 1, 3. Months with two or
more entries: 11, 7, 8, 9, 8.

## How it was chosen, and limits

- 14 markets (gold, 13 forex pairs), 385,372 market-level versions before pooling. They overlap heavily.
- The search first passed 441 versions on old data with 85% wins; across all markets those won only 78% later. NZDCAD held up best, and that
  was seen in 2022-2026 results before AUDCAD was added, so the recent numbers flatter the rule. Expect 80 to 85% wins.
- Gold had no version with 85% wins that passed.
- 2026 is thin: +0.58R in all, and January lost 1.48R.
- Both pairs can lose together. A gap can lose more than the stop.
- No order has been placed and no paper or forward test has been started.
