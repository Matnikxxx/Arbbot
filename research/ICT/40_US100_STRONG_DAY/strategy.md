# 40. US100 strong day with the trend [Experimental]: number 3 of 5, accepted by the user 2026-12-27

2026-12-27. Aim: a third strategy that wins when cards 37 and 39 lose, so it goes with a move instead of against it. HistData minute bars to
2026-11-13. Net of an assumed 0.02% a trade and 6% a year financing. R is the amount lost at the stop, before costs. Scripts and output:
`results/ict/us100-strong-day` (the scripts read price files from the session's scratch folder).

## Rules (buys described; sells are the mirror image)

Daily bars are 09:30 to 16:00 New York. "Average range" is the mean high-low range of the last 14 days.

1. Trend: the close is above the 200-day average, and the 50-day average is above the 200-day average.
2. At least four of six signs of strength: highest close of 20 days; close in the top fifth of the day's range; three up days in a row; a rise
   of more than 0.75 average ranges; close more than 1.5 standard deviations above the 20-day average; close above the highest price of
   the five days before.
3. Buy at 16:05. Stop 1.5 average ranges below, target 0.75 above.
4. Out at 16:05 eight trading days later if neither was reached. One position per direction at a time.

## Results

| | 2011-2021 | 2022-2026 |
|---|---|---|
| Trades (25 and 27 a year) | 279 | 135 |
| Wins | 74.2% | 76.3% |
| Average trade | +0.08R | +0.11R |
| t by month | 1.87 | 1.80 |
| Average loss | 2.2 wins | 2.2 wins |
| Years up | 8 of 11 | 5 of 5 |

| | 2022 | 2023 | 2024 | 2025 | 2026 to Nov 13 |
|---|---|---|---|---|---|
| Trades | 22 | 28 | 33 | 24 | 28 |
| Wins | 73% | 82% | 73% | 79% | 75% |
| Account at 2% risk a trade | +3.1% | +11.3% | +4.1% | +6.7% | +5.1% |
| Losing months | 4 | 3 | 6 | 3 | 4 |

By year 2011 to 2021 at 2% risk: -1.0, +3.5, +0.1, +10.9, -9.3, -1.0, +11.3, +1.6, +8.4, +14.7, +6.4%. Worst drop on closed trades: -13.0%.
Trades last 3.3 days on average.

## With cards 37 and 39 (each reported separately above)

| At 2% risk a trade | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| Return | +25.4% | +24.6% | +21.8% | +32.5% | +28.6% |
| Trades | 125 | 88 | 95 | 94 | 94 |
| Wins | 76% | 82% | 77% | 81% | 77% |
| Losing months (without card 40) | 2 (2) | 3 (4) | 0 (3) | 2 (5) | 3 (4) |

Worst drop on closed trades since 2011: -15.6% at 2% risk, -8.1% at 1%. The monthly correlation with the other two is -0.16. **Before 2022 the
losing months did not fall**: 3.5 a year without card 40, 3.8 with it. The drop since 2022 may be luck. Earlier years are in `old123.txt`.

## Checks

- **Random prices**, no costs: 2,897 trades, 67% wins, +0.008R, t 0.71. The exit alone wins 67%; the edge is the other seven to nine points.
- **Random trend days**, same entry and exits: 68% and 66% wins, -0.01R and -0.03R. Random sets matched the average 1.6% of the time before 2022
  and 1.0% after. This does not correct for the number of versions tried.
- **Second replay** written separately: the same 414 trades and results.
- **Three times the costs**: +0.05R before, +0.09R after, all five recent years up.
- **Neighbours**: most stay positive; the average falls to 0.04 to 0.07R with other stops and targets. With two signs, or no trend rule,
  almost nothing is left. Entry at 20:00 instead of 16:05 halves it.
- **Other markets, same rule**: US500 nothing, gold -0.01R then +0.06R, eight forex pairs all about zero or negative. Only US100 works.

## The search behind it

Seven searches, chosen on 2011-2021 and compared with shuffled signals. None beat shuffled signals as a family except where noted:

- going with strength on 11 daily markets (152,592 market-level versions): 111 passed with 70% wins and later made nothing on average. US100 in
  both directions was the exception: 73% wins later, +0.06R;
- 4-hour candles on 16 markets (99,516); weekly candles (65,683); foreign indexes (43,170); one market's panic as a signal for another
  (184,527 scored rows with shuffled ones); limit orders far from the last close (153,031 scored rows with shuffled ones);
- the lists above ranked by how much they helped cards 37 and 39 before 2022 (17,895 rows). This rule's 1.0 stop version came fourth there, the
  1.5 stop version was then preferred for being up in every recent year.

## Limits

- **Clean test on daily prices before 2010-11 (2026-12-28, card 44)**: 583 trades, 69.5% wins, +0.025R, t 0.84. Close to zero, though the daily tester understates
  this rule. The same rule lost on US500 and US30.
- **This is the weakest of the three.** t is below 2 in both periods, it was found among a very large number of versions, it was chosen
  after seeing 2022-2026, and it works in one market only. It could still be luck.
- 2015 lost 9.3% at 2% risk. Expect losing years.
- Sells are rare: 39 of 414 trades.
- No order has been placed. A forward test without money started on 2026-12-28 (`forward/README.md`).
